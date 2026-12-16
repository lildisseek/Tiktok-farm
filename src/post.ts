// Постинг в TikTok через Content Posting API.
// TT_MODE=direct — сразу в профиль (scope video.publish). Публично — только после аудита приложения,
//                  до аудита TikTok принудительно делает пост SELF_ONLY.
// TT_MODE=inbox  — в черновики/входящие приложения TikTok (scope video.upload), публикуешь руками.
import { readFile, writeFile } from "node:fs/promises";

const API = "https://open.tiktokapis.com/v2";
const MB = 1024 * 1024;

type TokenResp = { access_token: string; refresh_token: string; expires_in: number; error?: string; error_description?: string };

/** Получает свежий access_token по refresh_token. Новый refresh_token пишется в .tt_refresh для ротации секрета. */
export async function getAccessToken(): Promise<string> {
  const t = (v?: string) => v?.trim() || undefined; // лишние пробелы/переносы из секретов
  const [ck, cs, rt, at] = [process.env.TIKTOK_CLIENT_KEY, process.env.TIKTOK_CLIENT_SECRET, process.env.TT_REFRESH_TOKEN, process.env.TT_ACCESS_TOKEN].map(t);
  if (!rt) {
    if (at) return at;
    throw new Error("Нет ни TT_REFRESH_TOKEN, ни TT_ACCESS_TOKEN");
  }
  if (!ck || !cs) throw new Error("TIKTOK_CLIENT_KEY / TIKTOK_CLIENT_SECRET не заданы");
  const res = await fetch(`${API}/oauth/token/`, {
    method: "POST",
    headers: { "content-type": "application/x-www-form-urlencoded" },
    body: new URLSearchParams({ client_key: ck, client_secret: cs, grant_type: "refresh_token", refresh_token: rt }),
  });
  const j = (await res.json()) as TokenResp;
  if (!res.ok || !j.access_token) throw new Error(`TikTok refresh: ${res.status} ${j.error ?? ""} ${j.error_description ?? ""}`);
  if (j.refresh_token && j.refresh_token !== rt) await writeFile(".tt_refresh", j.refresh_token);
  return j.access_token;
}

async function api<T>(token: string, path: string, body: unknown): Promise<T> {
  const res = await fetch(`${API}${path}`, {
    method: "POST",
    headers: { authorization: `Bearer ${token}`, "content-type": "application/json; charset=UTF-8" },
    body: JSON.stringify(body ?? {}),
  });
  const j = (await res.json()) as { data: T; error: { code: string; message: string; log_id?: string } };
  if (!res.ok || (j.error && j.error.code !== "ok")) {
    throw new Error(`TikTok ${path}: ${res.status} ${j.error?.code} ${j.error?.message} log_id=${j.error?.log_id}`);
  }
  return j.data;
}

type CreatorInfo = {
  privacy_level_options: string[];
  max_video_post_duration_sec: number;
  comment_disabled: boolean;
  duet_disabled: boolean;
  stitch_disabled: boolean;
};

function chunking(size: number) {
  // По правилам TikTok: меньше 5 МБ — одним куском; иначе куски по 5 МБ, хвост доливается в последний.
  // Раньше файлы 8–10 МБ уходили одним куском, и TikTok застревал в PROCESSING_UPLOAD с недогруженными байтами.
  if (size < 5 * MB) return { chunk_size: size, total_chunk_count: 1 };
  const chunk = 5 * MB;
  return { chunk_size: chunk, total_chunk_count: Math.min(1000, Math.floor(size / chunk)) };
}

export type PostOptions = {
  caption: string;
  durationSec: number;
  branded: boolean; // в ролике есть баннер спонсора
  coverMs: number; // кадр обложки. Отдельную картинку-обложку Content Posting API не принимает
};

export type PostResult = { publishId: string; status: string; postId?: string; mode: "direct" | "inbox"; fallbackError?: string };

/**
 * TT_MODE=direct: сразу в профиль. Если не вышло — пишет в лог "fallback to draft" и отправляет в черновики.
 * TT_MODE=inbox: сразу в черновики. Ошибка черновика пробрасывается — её обработает render.ts.
 */
export async function postWithFallback(file: string, o: PostOptions, log: (m: string) => void): Promise<PostResult> {
  const mode = process.env.TT_MODE === "direct" ? "direct" : "inbox";
  if (mode === "direct") {
    try {
      return await postToTikTok(file, o, "direct");
    } catch (e) {
      const msg = e instanceof Error ? e.message : String(e);
      log(`direct post failed: ${msg}`);
      log("fallback to draft");
      const r = await postToTikTok(file, o, "inbox");
      return { ...r, fallbackError: msg };
    }
  }
  return postToTikTok(file, o, "inbox");
}

export async function postToTikTok(file: string, o: PostOptions, mode: "direct" | "inbox"): Promise<PostResult> {
  const token = await getAccessToken();
  const video = await readFile(file);
  const size = video.length;
  const { chunk_size, total_chunk_count } = chunking(size);
  const source_info = { source: "FILE_UPLOAD", video_size: size, chunk_size, total_chunk_count };

  let init: { publish_id: string; upload_url: string };
  if (mode === "direct") {
    const ci = await api<CreatorInfo>(token, "/post/publish/creator_info/query/", {});
    const privacy = process.env.TT_PRIVACY ?? "SELF_ONLY";
    if (!ci.privacy_level_options.includes(privacy)) {
      throw new Error(`privacy ${privacy} недоступен, есть: ${ci.privacy_level_options.join(", ")}`);
    }
    if (o.durationSec > ci.max_video_post_duration_sec) {
      throw new Error(`Ролик ${o.durationSec}s длиннее лимита ${ci.max_video_post_duration_sec}s`);
    }
    // Чей бренд в баннере: свой (WinDrop) -> brand_organic, сторонний рекламодатель -> brand_content.
    const third = process.env.SPONSOR_THIRD_PARTY === "1";
    const brand_content_toggle = o.branded && third;
    if (brand_content_toggle && privacy === "SELF_ONLY") {
      throw new Error("Брендированный контент (brand_content_toggle) нельзя публиковать как SELF_ONLY");
    }
    init = await api(token, "/post/publish/video/init/", {
      post_info: {
        title: o.caption,
        privacy_level: privacy,
        disable_duet: ci.duet_disabled,
        disable_stitch: ci.stitch_disabled,
        disable_comment: ci.comment_disabled,
        video_cover_timestamp_ms: o.coverMs,
        brand_content_toggle,
        brand_organic_toggle: o.branded && !third,
        is_aigc: true, // озвучка ИИ-голосом
      },
      source_info,
    });
  } else {
    init = await api(token, "/post/publish/inbox/video/init/", { source_info });
  }

  for (let i = 0; i < total_chunk_count; i++) {
    const first = i * chunk_size;
    const last = i === total_chunk_count - 1 ? size - 1 : first + chunk_size - 1;
    const body = video.subarray(first, last + 1);
    const res = await fetch(init.upload_url, {
      method: "PUT",
      headers: {
        "content-type": "video/mp4",
        "content-length": String(body.length),
        "content-range": `bytes ${first}-${last}/${size}`,
      },
      body,
    });
    const lastChunk = i === total_chunk_count - 1;
    console.log(`${new Date().toISOString()} upload ${i + 1}/${total_chunk_count}: HTTP ${res.status} ${res.headers.get("content-range") ?? ""}`);
    if (!res.ok) throw new Error(`Upload chunk ${i + 1}/${total_chunk_count}: ${res.status} ${await res.text()}`);
    // Промежуточные куски — 206, последний — 201 «все части загружены». Иначе TikTok получил не всё.
    if (lastChunk && res.status !== 201) {
      throw new Error(`Upload: TikTok не подтвердил загрузку целиком (HTTP ${res.status}, ${res.headers.get("content-range")})`);
    }
  }

  // Лимит 6 запросов/мин на токен — опрашиваем раз в 12 с, максимум ~15 мин.
  let last = "";
  // Файл уже у TikTok. В черновики подтверждение часто висит в PROCESSING_UPLOAD дольше, чем стоит ждать:
  // ждём до TT_POLL_SEC (по умолчанию 3 минуты), дальше считаем отправленным и идём к следующей серии.
  const polls = Math.max(1, Math.ceil(Number(process.env.TT_POLL_SEC || 180) / 12));
  for (let i = 0; i < polls; i++) {
    await new Promise((r) => setTimeout(r, 12_000));
    const s = await api<{ status: string; fail_reason?: string; publicaly_available_post_id?: (string | number)[] }>(
      token, "/post/publish/status/fetch/", { publish_id: init.publish_id },
    );
    if (s.status !== last) {
      console.log(`${new Date().toISOString()} TikTok status: ${s.status}`);
      last = s.status;
    }
    if (s.status === "FAILED") throw new Error(`TikTok publish FAILED: ${s.fail_reason}`);
    if (s.status === "PUBLISH_COMPLETE" || s.status === "SEND_TO_USER_INBOX") {
      return { publishId: init.publish_id, status: s.status, postId: s.publicaly_available_post_id?.[0]?.toString(), mode };
    }
  }
  // Видео загружено, TikTok ещё обрабатывает: обычно оно всё равно приходит позже.
  return { publishId: init.publish_id, status: `TIMEOUT_POLLING (последний статус ${last})`, mode };
}
