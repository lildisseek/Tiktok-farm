// Реле Телеграм → GitHub Actions на Cloudflare Workers (бесплатный тариф).
// Telegram шлёт сюда каждое сообщение группы, воркер за доли секунды отвечает «смотрю»
// и запускает нужный воркфлоу через repository_dispatch. Вся работа — в GitHub Actions.
//
// Секреты воркера (их ставит воркфлоу deploy-bot, руками ничего не надо):
//   TG_BOT_TOKEN, TG_WEBHOOK_SECRET, GH_PAT
// Переменные: GH_REPO ("owner/repo"), TG_CHAT_ID ("none", пока группа не привязана),
//   BIG_FILES ("1", если в GitHub есть TG_API_ID/TG_API_HASH — тогда файлы >20 МБ качаются через MTProto)

const MAX_BYTES = 2000 * 1024 * 1024;
const BOT_API_LIMIT = 20 * 1024 * 1024; // больше — только через MTProto (BIG_FILES=1) или по ссылке

// Ссылка на видео в облаке: Яндекс Диск, Google Диск, Dropbox или прямая ссылка на файл.
const VIDEO_HOSTS = /(^|\.)(disk\.yandex\.[a-z]+|yadi\.sk|drive\.google\.com|dropbox\.com|dropboxusercontent\.com)$/i;
function videoLink(m) {
  const text = m.text || m.caption || "";
  const urls = [];
  for (const e of m.entities || m.caption_entities || []) {
    if (e.type === "text_link" && e.url) urls.push(e.url);
    if (e.type === "url") urls.push(text.slice(e.offset, e.offset + e.length));
  }
  urls.push(...(text.match(/https?:\/\/[^\s<>"']+/gi) || []));
  for (const u of urls) {
    try {
      const x = new URL(/^https?:/i.test(u) ? u : "https://" + u);
      if (VIDEO_HOSTS.test(x.hostname) || /\.(mp4|mov|m4v|webm|mkv)$/i.test(x.pathname)) return { url: x.toString(), raw: u };
    } catch {}
  }
  return null;
}

const PAGES_ORIGIN = "https://lildisseek.github.io";
const cors = { "access-control-allow-origin": PAGES_ORIGIN, "access-control-allow-methods": "POST, OPTIONS", "access-control-allow-headers": "content-type" };

// Страница входа TikTok (GitHub Pages) присылает сюда разовый код — воркер запускает tiktok-auth.
async function tiktokCode(req, env) {
  if (req.method === "OPTIONS") return new Response(null, { headers: cors });
  const body = await req.json().catch(() => ({}));
  const code = String(body.code || "");
  const slot = String(body.slot || "1");
  if (code.length < 10 || code.length > 1000 || !/^[1-5]$/.test(slot)) {
    return new Response(JSON.stringify({ ok: false, error: "bad request" }), { status: 400, headers: cors });
  }
  const gh = await fetch(`https://api.github.com/repos/${env.GH_REPO}/dispatches`, {
    method: "POST",
    headers: {
      authorization: `Bearer ${env.GH_PAT}`, accept: "application/vnd.github+json",
      "user-agent": "tiktok-farm-bot", "content-type": "application/json",
    },
    body: JSON.stringify({ event_type: "tt_auth", client_payload: { code, slot } }),
  });
  return new Response(JSON.stringify({ ok: gh.ok, status: gh.status }), { status: gh.ok ? 200 : 502, headers: cors });
}

export default {
  // Таймер (bot/wrangler.toml → [triggers]): плановая проверка папки Google Диска.
  // + в 00:00 МСК (21:00 UTC) — ежедневная таблица статистики по видео в тему «Статистика».
  async scheduled(event, env, ctx) {
    const dispatch = (event_type, client_payload) =>
      fetch(`https://api.github.com/repos/${env.GH_REPO}/dispatches`, {
        method: "POST",
        headers: {
          authorization: `Bearer ${env.GH_PAT}`, accept: "application/vnd.github+json",
          "user-agent": "tiktok-farm-bot", "content-type": "application/json",
        },
        body: JSON.stringify({ event_type, client_payload }),
      });
    ctx.waitUntil(dispatch("tg_drive", { auto: true }));
    if (new Date(event.scheduledTime).getUTCHours() === 21) {
      ctx.waitUntil(dispatch("tg_statvideo", { auto: true, daily: true }));
    }
  },

  async fetch(req, env) {
    if (new URL(req.url).pathname === "/tiktok-code") return tiktokCode(req, env);
    if (req.method !== "POST") return new Response("tiktok-farm bot relay: ok");
    if (req.headers.get("X-Telegram-Bot-Api-Secret-Token") !== env.TG_WEBHOOK_SECRET) {
      return new Response("forbidden", { status: 403 });
    }
    const update = await req.json().catch(() => ({}));

    // Реакция на карточку серии в «Описании» (👍 / 🔥 / ❤ и др.) = выложить как есть со своей озвучкой
    const mr = update.message_reaction;
    if (mr && mr.chat && mr.message_id && !mr.user?.is_bot) {
      const bound = env.TG_CHAT_ID && env.TG_CHAT_ID !== "none" ? String(env.TG_CHAT_ID) : "";
      if (bound && bound !== String(mr.chat.id)) return new Response("ok");
      const oldList = Array.isArray(mr.old_reaction) ? mr.old_reaction : [];
      const newList = Array.isArray(mr.new_reaction) ? mr.new_reaction : [];
      if (newList.length <= oldList.length || newList.length === 0) return new Response("ok");
      const added = newList[newList.length - 1];
      const neg = new Set(["👎", "❌", "💩", "🤬", "🤮"]);
      if (added?.type === "emoji" && neg.has(added.emoji)) return new Response("ok");

      // Проверяем за доли секунды, что реакция поставлена именно на карточку серии из voice-staging
      const rel = await fetch(`https://api.github.com/repos/${env.GH_REPO}/releases/tags/voice-staging`, {
        headers: {
          authorization: `Bearer ${env.GH_PAT}`,
          accept: "application/vnd.github+json",
          "user-agent": "tiktok-farm-bot",
        },
      }).then((r) => (r.ok ? r.json() : null)).catch(() => null);
      const names = new Set((rel?.assets || []).map((a) => a.name));
      const mid = Number(mr.message_id);
      if (!names.has(`msg_${mid}.json`) && !names.has(`msg_${mid - 1}.json`) && !names.has(`msg_${mid + 1}.json`)) {
        return new Response("ok"); // обычное сообщение чата, не карточка серии
      }

      const tgCall = (method, body) =>
        fetch(`https://api.telegram.org/bot${env.TG_BOT_TOKEN}/${method}`, {
          method: "POST",
          headers: { "content-type": "application/json" },
          body: JSON.stringify(body),
        }).then((r) => r.json()).catch(() => ({}));

      const ack = await tgCall("sendMessage", {
        chat_id: mr.chat.id,
        text: "⏳ Принял реакцию! Публикую серию в TikTok через Zernio (со своей озвучкой)…",
        parse_mode: "HTML",
        reply_parameters: { message_id: mid, allow_sending_without_reply: true },
      });

      const gh = await fetch(`https://api.github.com/repos/${env.GH_REPO}/dispatches`, {
        method: "POST",
        headers: {
          authorization: `Bearer ${env.GH_PAT}`,
          accept: "application/vnd.github+json",
          "user-agent": "tiktok-farm-bot",
          "content-type": "application/json",
        },
        body: JSON.stringify({
          event_type: "tg_voice_post",
          client_payload: {
            chat_id: mr.chat.id,
            thread_id: ack?.result?.message_thread_id ?? null,
            message_id: null,
            ack_id: ack?.result?.message_id ?? null,
            reply_to_id: mid,
            audio_file_id: null,
            audio_size: 0,
            from_reaction: true,
            note: "",
          },
        }),
      });
      if (!gh.ok && ack?.result?.message_id) {
        const t = await gh.text();
        await tgCall("editMessageText", {
          chat_id: mr.chat.id,
          message_id: ack.result.message_id,
          text: `❌ GitHub не принял запуск (${gh.status}): <code>${t.slice(0, 180).replace(/</g, "&lt;")}</code>`,
          parse_mode: "HTML",
        });
      }
      return new Response("ok");
    }

    const m = update.message;
    if (!m || !m.chat) return new Response("ok");

    const bound = env.TG_CHAT_ID && env.TG_CHAT_ID !== "none" ? String(env.TG_CHAT_ID) : "";
    const chatId = String(m.chat.id);
    const text = (m.text || "").trim();
    const cmd = text.split(/[\s@]/)[0].toLowerCase();
    const tg = (method, body) =>
      fetch(`https://api.telegram.org/bot${env.TG_BOT_TOKEN}/${method}`, {
        method: "POST",
        headers: { "content-type": "application/json" },
        body: JSON.stringify(body),
      }).then((r) => r.json()).catch(() => ({}));
    const reply = (t) =>
      tg("sendMessage", {
        chat_id: m.chat.id, message_thread_id: m.message_thread_id, text: t, parse_mode: "HTML",
        reply_parameters: { message_id: m.message_id, allow_sending_without_reply: true },
      });

    const base = { chat_id: m.chat.id, thread_id: m.message_thread_id ?? null, message_id: m.message_id };
    let event = null;
    let payload = base;

    if (cmd === "/start" || cmd === "/help") {
      await reply(
        "Я бот фермы.\n" +
        "• /setup — в группе с темами: создам темы «Статистика» и «Описание»\n" +
        "• /here статистика или /here описание — сделать текущую тему нужной\n" +
        "• /stats — статистика аккаунтов прямо сейчас\n" +
        "• /statvideo — таблица по последним видео: просмотры, лайки, комменты, репосты\n" +
        "• /recheck — заменил видео на Диске? разберу новую версию; /recheck Свидетель 1 — переслать заново\n" +
        "• /drive — проверить папку Google Диска и разобрать новые серии\n" +
        "• пришли видео до 20 МБ (или ссылку с Яндекс/Google Диска, Dropbox) — пришлю описание, хештеги и обложку в «Описание»\n" +
        "• поставь реакцию (👍 / 🔥 / ❤) на карточку серии в «Описании» — сразу выложу в TikTok как есть (если озвучка уже внутри)\n" +
        "• или ответь (Reply) голосовым/аудиофайлом — вклею говорящую обложку в начало и опубликую в TikTok"
      );
      return new Response("ok");
    }

    const audioDoc = m.document && (/^audio\//i.test(m.document.mime_type || "") || /\.(mp3|wav|ogg|oga|opus|m4a|aac|flac)$/i.test(m.document.file_name || "")) ? m.document : null;
    const audioMedia = m.voice || m.audio || audioDoc;
    const hasVideoAttachment = !!(m.video || m.animation || (m.document && /^video\//i.test(m.document.mime_type || "")));
    const replyPostNoVoice = !audioMedia && !hasVideoAttachment && /^(\/post|пост|опубликовать)\b/i.test(text);

    if (cmd === "/setup" || cmd === "/here") {
      if (bound && bound !== chatId) {
        await reply("Я уже привязан к другой группе.");
        return new Response("ok");
      }
      event = "tg_setup";
      payload = { ...base, text, is_forum: !!m.chat.is_forum, title: m.chat.title || "" };
    } else if (bound && bound !== chatId) {
      return new Response("ok"); // чужие чаты игнорируем
    } else if (cmd === "/stats") {
      event = "tg_stats";
    } else if (cmd === "/statvideo") {
      const ack = await reply("⏳ Собираю статистику по последним видео (~1 мин)…");
      event = "tg_statvideo";
      payload = { ...base, ack_id: ack?.result?.message_id ?? null };
    } else if (cmd === "/recheck") {
      // /recheck — найти заменённые на Диске видео (новая дата и размер) и разобрать заново;
      // /recheck <часть имени или папки> — принудительно перепроверить и переслать такие видео.
      const q = (text.split(/\s+/).slice(1).join(" ") || "").replace(/[<>&]/g, "").trim().slice(0, 80);
      const ack = await reply(q
        ? `⏳ Перепроверяю на Google Диске видео «${q}» и пришлю заново (1–3 мин)…`
        : "⏳ Ищу на Google Диске заменённые видео (новая версия файла) и разберу их заново (1–3 мин)…");
      event = "tg_drive";
      payload = { ...base, ack_id: ack?.result?.message_id ?? null, recheck: q || " " };
    } else if (cmd === "/drive") {
      const ack = await reply("⏳ Проверяю папку Google Диска на новые серии (1–3 мин)…");
      event = "tg_drive";
      payload = { ...base, ack_id: ack?.result?.message_id ?? null };
    } else if (m.reply_to_message && (audioMedia || replyPostNoVoice) && !m.from?.is_bot) {
      const aSize = audioMedia ? audioMedia.file_size || 0 : 0;
      if (aSize > BOT_API_LIMIT) {
        await reply("Аудиофайл больше 20 МБ — пришли короткую запись озвучки обложки (до 20 МБ).");
        return new Response("ok");
      }
      const ack = await reply(
        audioMedia
          ? "⏳ Принял озвучку! Вшиваю обложку со звуком в начало видео и публикую в TikTok через Zernio (1–2 мин)…"
          : "⏳ Публикую видео в TikTok через Zernio без озвучки обложки (1 мин)…"
      );
      const r = m.reply_to_message;
      const rDoc = r.document && /^video\//i.test(r.document.mime_type || "") ? r.document : null;
      const rVid = r.video || rDoc;
      const rPhoto = Array.isArray(r.photo) && r.photo.length ? r.photo[r.photo.length - 1] : null;
      const rRaw = r.caption || r.text || "";
      const rEnts = r.caption_entities || r.entities || [];
      const codeEnt = rEnts.find((e) => e.type === "code" || e.type === "pre");
      const rCode = codeEnt ? rRaw.slice(codeEnt.offset, codeEnt.offset + codeEnt.length) : "";
      event = "tg_voice_post";
      payload = {
        ...base,
        ack_id: ack?.result?.message_id ?? null,
        reply_to_id: r.message_id,
        audio_file_id: audioMedia ? audioMedia.file_id : null,
        audio_size: aSize,
        note: (m.text || m.caption || "").trim().slice(0, 400),
        reply_video_id: rVid ? rVid.file_id : null,
        reply_video_size: rVid ? rVid.file_size || 0 : 0,
        reply_photo_id: rPhoto ? rPhoto.file_id : null,
        reply_code: rCode.slice(0, 2200),
        reply_text: rRaw.slice(0, 2200),
      };
    } else {
      const doc = m.document && /^video\//.test(m.document.mime_type || "") ? m.document : null;
      const media = m.video || doc || m.animation;
      const link = media ? null : videoLink(m);
      if ((!media && !link) || m.from?.is_bot) return new Response("ok");
      const size = media ? media.file_size || 0 : 0;
      if (size > MAX_BYTES) {
        await reply("Видео больше 2 ГБ — такое бот не скачает.");
        return new Response("ok");
      }
      if (size > BOT_API_LIMIT && env.BIG_FILES !== "1") {
        await reply(
          "Видео больше 20 МБ — Телеграм не даёт ботам скачивать такие файлы.\n" +
          "Загрузи его на Яндекс Диск, Google Диск или Dropbox, открой доступ по ссылке и пришли ссылку сюда (подпись можно в том же сообщении) — разберу так же."
        );
        return new Response("ok");
      }
      const ack = await reply("⏳ Смотрю видео. Описание и обложка придут в тему «Описание» через 2–4 минуты.");
      event = "tg_video";
      const note = media ? m.caption || "" : (m.text || m.caption || "").replace(link.raw, " ").replace(/\s+/g, " ").trim();
      payload = {
        ...base, note: note.slice(0, 300), ack_id: ack?.result?.message_id ?? null,
        ...(media ? { file_id: media.file_id, file_size: size } : { url: link.url }),
      };
    }
    if (!event) return new Response("ok");

    const gh = await fetch(`https://api.github.com/repos/${env.GH_REPO}/dispatches`, {
      method: "POST",
      headers: {
        authorization: `Bearer ${env.GH_PAT}`,
        accept: "application/vnd.github+json",
        "user-agent": "tiktok-farm-bot",
        "content-type": "application/json",
      },
      body: JSON.stringify({ event_type: event, client_payload: payload }),
    });
    if (!gh.ok) {
      const t = await gh.text();
      await reply(`❌ GitHub не принял запуск (${gh.status}). Проверь у токена GH_PAT права Contents: Read and write.\n<code>${t.slice(0, 200).replace(/</g, "&lt;")}</code>`);
    }
    return new Response("ok");
  },
};
