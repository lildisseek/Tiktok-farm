// Постинг в TikTok через Content Posting API или Zernio API (бесплатный тариф с одобренным приложением TikTok).
// TT_MODE=zernio — публичный автопостинг через Zernio (zernio.com, $0/мес до 2 аккаунтов).
// TT_MODE=direct — сразу в профиль через свой TikTok API (до аудита приложения — только SELF_ONLY).
// TT_MODE=inbox  — в черновики/входящие приложения TikTok (scope video.upload), публикуешь руками.
import { readFile, writeFile } from "node:fs/promises";
import path from "node:path";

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
  // До 64 МБ — одним куском (chunk_size = размер файла). Иначе куски по 10 МБ, последний добирает остаток.
  // 16.12: файл 8,7 МБ кусками по 5 МБ TikTok отклонил на init: «The chunk size is invalid».
  if (size <= 64 * MB) return { chunk_size: size, total_chunk_count: 1 };
  const chunk = 10 * MB;
  return { chunk_size: chunk, total_chunk_count: Math.min(1000, Math.floor(size / chunk)) };
}

export type PostOptions = {
  caption: string;
  durationSec: number;
  branded: boolean; // в ролике есть баннер спонсора
  coverMs: number; // кадр обложки (мс). Content Posting API отдельную картинку не принимает, Zernio — принимает
  coverFile?: string; // путь к отдельной обложке .jpg (используется в TT_MODE=zernio)
};

export type PostResult = {
  publishId: string;
  status: string;
  postId?: string;
  postUrl?: string;
  mode: "direct" | "inbox" | "zernio";
  fallbackError?: string;
};

/**
 * TT_MODE=zernio: публичный пост через Zernio API (одобренное TikTok-приложение, бесплатный план).
 * TT_MODE=direct: сразу в профиль. Если не вышло — пишет в лог "fallback to draft" и отправляет в черновики.
 * TT_MODE=inbox: сразу в черновики. Ошибка черновика пробрасывается — её обработает render.ts.
 */
export async function postWithFallback(file: string, o: PostOptions, log: (m: string) => void): Promise<PostResult> {
  if (process.env.TT_MODE === "zernio") {
    return postViaZernio(file, o, log);
  }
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

type ZernioAccount = { _id?: string; id?: string; platform?: string; username?: string; name?: string };
type ZernioPlatformStatus = {
  platform?: string;
  accountId?: string;
  status?: string;
  platformPostId?: string | null;
  platformPostUrl?: string | null;
  errorMessage?: string;
  error?: { code?: string; message?: string };
};
type ZernioPostObj = {
  _id?: string;
  id?: string;
  status?: string;
  platforms?: ZernioPlatformStatus[];
};

async function zernioReq<T>(apiKey: string, baseUrl: string, method: string, endpoint: string, body?: unknown): Promise<T> {
  const res = await fetch(`${baseUrl}${endpoint}`, {
    method,
    headers: {
      authorization: `Bearer ${apiKey}`,
      ...(body !== undefined ? { "content-type": "application/json" } : {}),
    },
    ...(body !== undefined ? { body: JSON.stringify(body) } : {}),
  });
  const text = await res.text();
  let json: Record<string, unknown> = {};
  try {
    json = text ? (JSON.parse(text) as Record<string, unknown>) : {};
  } catch {
    if (!res.ok) throw new Error(`Zernio ${method} ${endpoint}: HTTP ${res.status} ${text.slice(0, 200)}`);
  }
  if (!res.ok) {
    const err = json.error ?? json.message ?? text.slice(0, 200);
    const code = json.code ? ` (${String(json.code)})` : "";
    throw new Error(`Zernio ${method} ${endpoint}: HTTP ${res.status}${code} ${typeof err === "string" ? err : JSON.stringify(err)}`);
  }
  return json as T;
}

/** Какой аккаунт: серии «В этом городе» (town_ в имени файла) → town, остальное → main. Никогда не «первый попавшийся». */
async function resolveZernioTikTokAccount(file: string, log: (m: string) => void): Promise<string> {
  const town = /(^|[^a-z])town_/i.test(path.basename(file));
  const cfg = JSON.parse(await readFile(path.join(process.cwd(), "config/tiktok-accounts.json"), "utf8"));
  const pick = town ? cfg.town : cfg.main;
  const id = (town ? process.env.ZERNIO_ACCOUNT_ID_TOWN : process.env.ZERNIO_ACCOUNT_ID)?.trim() || pick?.id;
  if (!id) throw new Error(`Не задан аккаунт TikTok для ${town ? "«В этом городе»" : "фермы"} (config/tiktok-accounts.json)`);
  log(`Zernio: аккаунт ${town ? "«В этом городе»" : "основной"} ${pick?.username ?? ""} (${id})`);
  return id;
}

async function uploadToZernio(apiKey: string, baseUrl: string, localFile: string, contentType: string): Promise<string> {
  const buf = await readFile(localFile);
  const presign = await zernioReq<{
    uploadUrl?: string;
    publicUrl?: string;
    data?: { uploadUrl?: string; publicUrl?: string };
  }>(apiKey, baseUrl, "POST", "/media/presign", {
    filename: path.basename(localFile),
    contentType,
  });
  const uploadUrl = presign.uploadUrl ?? presign.data?.uploadUrl;
  const publicUrl = presign.publicUrl ?? presign.data?.publicUrl;
  if (!uploadUrl || !publicUrl) {
    throw new Error("Zernio /media/presign не вернул uploadUrl/publicUrl");
  }
  // На presigned URL облачного хранилища заголовок Authorization передавать нельзя.
  const put = await fetch(uploadUrl, {
    method: "PUT",
    headers: {
      "content-type": contentType,
      "content-length": String(buf.length),
    },
    body: buf,
  });
  if (!put.ok) {
    throw new Error(`Zernio upload PUT (${path.basename(localFile)}): HTTP ${put.status} ${(await put.text()).slice(0, 200)}`);
  }
  return publicUrl;
}

function inspectZernioPost(raw: { post?: ZernioPostObj } & ZernioPostObj) {
  const p = raw.post ?? raw;
  const pl = p.platforms?.find((x) => String(x.platform ?? "").toLowerCase() === "tiktok") ?? p.platforms?.[0];
  const status = String(pl?.status ?? p.status ?? "unknown").toLowerCase();
  const errMsg = pl?.error?.message ?? pl?.errorMessage;
  return {
    publishId: String(p._id ?? p.id ?? ""),
    status,
    postId: pl?.platformPostId ? String(pl.platformPostId) : undefined,
    postUrl: pl?.platformPostUrl ? String(pl.platformPostUrl) : undefined,
    errMsg,
  };
}

/** Публикация в TikTok через Zernio API (тариф Free: до 2 аккаунтов, без лимита постов). */
export async function postViaZernio(file: string, o: PostOptions, log: (m: string) => void): Promise<PostResult> {
  const apiKey = process.env.ZERNIO_API_KEY?.trim();
  if (!apiKey) throw new Error("ZERNIO_API_KEY не задан");
  const baseUrl = (process.env.ZERNIO_API_URL?.trim() || "https://zernio.com/api/v1").replace(/\/+$/, "");

  const accountId = await resolveZernioTikTokAccount(file, log);
  log(`Zernio: загружаю видео ${path.basename(file)}…`);
  const videoUrl = await uploadToZernio(apiKey, baseUrl, file, "video/mp4");

  let coverUrl: string | undefined;
  if (o.coverFile) {
    try {
      coverUrl = await uploadToZernio(apiKey, baseUrl, o.coverFile, "image/jpeg");
      log("Zernio: обложка загружена");
    } catch (e) {
      log(`Zernio: отдельная обложка не загрузилась (${e instanceof Error ? e.message : e}), использую кадр ${o.coverMs} мс`);
    }
  }

  const privacy = process.env.ZERNIO_PRIVACY?.trim() || "PUBLIC_TO_EVERYONE";
  const third = process.env.SPONSOR_THIRD_PARTY === "1";
  const commercialContentType = o.branded ? (third ? "brand_content" : "brand_organic") : "none";

  const created = await zernioReq<{ post?: ZernioPostObj } & ZernioPostObj>(apiKey, baseUrl, "POST", "/posts", {
    content: o.caption,
    mediaItems: [{ type: "video", url: videoUrl }],
    platforms: [{ platform: "tiktok", accountId }],
    tiktokSettings: {
      privacy_level: privacy,
      allow_comment: true,
      allow_duet: true,
      allow_stitch: true,
      video_cover_timestamp_ms: o.coverMs,
      ...(coverUrl ? { video_cover_image_url: coverUrl } : {}),
      video_made_with_ai: true,
      commercialContentType,
      content_preview_confirmed: true,
      express_consent_given: true,
    },
    publishNow: true,
  });

  let info = inspectZernioPost(created);
  if (!info.publishId) throw new Error("Zernio /posts не вернул id созданного поста");
  if (info.status === "failed") {
    throw new Error(`Zernio TikTok FAILED: ${info.errMsg ?? "причина не указана"}`);
  }
  if (info.status === "published") {
    return { publishId: info.publishId, status: "PUBLISHED", postId: info.postId, postUrl: info.postUrl, mode: "zernio" };
  }

  const polls = Math.max(1, Math.ceil(Number(process.env.ZERNIO_POLL_SEC || 120) / 6));
  let last = info.status;
  for (let i = 0; i < polls; i++) {
    await new Promise((r) => setTimeout(r, 6_000));
    const check = await zernioReq<{ post?: ZernioPostObj } & ZernioPostObj>(
      apiKey, baseUrl, "GET", `/posts/${encodeURIComponent(info.publishId)}`,
    );
    info = inspectZernioPost(check);
    if (info.status !== last) {
      log(`Zernio статус: ${info.status}`);
      last = info.status;
    }
    if (info.status === "failed") {
      throw new Error(`Zernio TikTok FAILED: ${info.errMsg ?? "причина не указана"}`);
    }
    if (info.status === "published") {
      return { publishId: info.publishId, status: "PUBLISHED", postId: info.postId, postUrl: info.postUrl, mode: "zernio" };
    }
  }
  return {
    publishId: info.publishId,
    status: `PROCESSING (${last})`,
    postId: info.postId,
    postUrl: info.postUrl,
    mode: "zernio",
  };
}
