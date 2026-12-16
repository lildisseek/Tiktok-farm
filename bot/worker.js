// Реле Телеграм → GitHub Actions на Cloudflare Workers (бесплатный тариф).
// Telegram шлёт сюда каждое сообщение группы, воркер за доли секунды отвечает «смотрю»
// и запускает нужный воркфлоу через repository_dispatch. Вся работа — в GitHub Actions.
//
// Секреты воркера (их ставит воркфлоу deploy-bot, руками ничего не надо):
//   TG_BOT_TOKEN, TG_WEBHOOK_SECRET, GH_PAT
// Переменные: GH_REPO ("owner/repo"), TG_CHAT_ID ("none", пока группа не привязана)

const MAX_BYTES = 20 * 1024 * 1024; // больше Bot API скачать не даёт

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
  async fetch(req, env) {
    if (new URL(req.url).pathname === "/tiktok-code") return tiktokCode(req, env);
    if (req.method !== "POST") return new Response("tiktok-farm bot relay: ok");
    if (req.headers.get("X-Telegram-Bot-Api-Secret-Token") !== env.TG_WEBHOOK_SECRET) {
      return new Response("forbidden", { status: 403 });
    }
    const update = await req.json().catch(() => ({}));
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
        "• пришли видео (до 20 МБ) — пришлю описание, хештеги и обложку в «Описание»"
      );
      return new Response("ok");
    }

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
    } else {
      const doc = m.document && /^video\//.test(m.document.mime_type || "") ? m.document : null;
      const media = m.video || doc || m.animation;
      if (!media || m.from?.is_bot) return new Response("ok");
      if ((media.file_size || 0) > MAX_BYTES) {
        await reply("Видео больше 20 МБ — Телеграм не даст боту его скачать. Пришли сжатым (обычной отправкой, не «файлом»).");
        return new Response("ok");
      }
      const ack = await reply("⏳ Смотрю видео. Описание и обложка придут в тему «Описание» примерно через 2 минуты.");
      event = "tg_video";
      payload = {
        ...base, file_id: media.file_id, file_size: media.file_size || 0,
        note: (m.caption || "").slice(0, 300), ack_id: ack?.result?.message_id ?? null,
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
