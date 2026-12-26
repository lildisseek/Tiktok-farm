// «🩺 Тень и прогноз»: проверка аккаунтов TikTok и роликов. Считает воркфлоу tg-shadow (scripts/tt_shadow.py), ответ приходит таблицей в личку.
// Кнопка — у владельца и людей из AUTO_IDS. Кроме неё, бот сам проверяет каждый пост фермы через час и через четыре после выхода и пишет, только если ролик в тени.
import { store, caller, KEY } from "./windrop.js";
import { startJob } from "./github.js";
import { allowed } from "./auto.js";

const MIN = 60e3, TT = /https?:\/\/(?:www\.|m\.)?tiktok\.com\/@([\w.]{2,24})(?:\/(?:video|photo)\/(\d{8,25}))?/i;
// Кнопка «Проверить на тень» под ссылкой на ролик: { user, id } или null
export const ttLink = (text) => { const m = String(text || "").match(TT); return m ? { user: m[1], id: m[2] || "" } : null; };

function menu(accs) {
  const b = accs.map((a) => ({ text: `👤 ${a.name}`, callback_data: `sh:a:${a.user}` })), rows = [];
  for (let i = 0; i < b.length; i += 2) rows.push(b.slice(i, i + 2));
  return {
    text: "🩺 Кого проверить?\n\nВыбери аккаунт или пришли ник, например @shm_project, либо ссылку на ролик.\n\nПришлю таблицу: 👻 есть ли тень, 🔮 сколько ролик наберёт за три дня, 🛡 риск для следующего поста.",
    reply_markup: { inline_keyboard: [...rows, [{ text: "📋 Все мои аккаунты", callback_data: "sh:a:all" }]] },
  };
}
async function ask(env, chat_id, who, video = "") {
  const tg = caller(env), name = who === "all" ? "все аккаунты" : `@${who}`;
  const ack = (await tg("sendMessage", { chat_id, text: `⏳ Проверяю ${name}${video ? " и этот ролик" : ""}. Обычно около минуты.` }))?.result?.message_id ?? null;
  const gh = await startJob(env, "tg_shadow", { chat_id, ack_id: ack, who, ...(video ? { video } : {}) });
  if (!gh.ok && ack) await tg("editMessageText", { chat_id, message_id: ack, text: `❌ GitHub отказал в запуске (${gh.status}).` });
}
// true — сообщение обработано. Ник и ссылку ждём десять минут после кнопки: в остальное время «@ник …» — это выплата, а ссылка — уникализация
export async function shadowChat(m, text, env, accs) {
  if (!allowed(m.chat, m.from, env)) return false;
  const tg = caller(env);
  if (text === KEY.sh || /^\/shadow(@\w+)?$/i.test(text || "")) {
    await store(env, "put", `sh:await:${m.chat.id}`, { at: Date.now() });
    await tg("sendMessage", { chat_id: m.chat.id, ...menu(accs) });
    return true;
  }
  if (!text || text.startsWith("/") || Object.values(KEY).includes(text)) return false;
  const link = ttLink(text), nick = text.match(/^@?([\w.]{2,24})$/)?.[1];
  if (!link && !(nick && /[a-z]/i.test(nick))) return false;
  const w = await store(env, "get", `sh:await:${m.chat.id}`);
  if (!w || Date.now() - w.at > 10 * MIN) return false;
  await store(env, "del", `sh:await:${m.chat.id}`);
  await ask(env, m.chat.id, link?.user || nick, link?.id);
  return true;
}
export async function shadowButton(cq, env) {
  const tg = caller(env), pm = cq.message, [, act, user, id] = String(cq.data).split(":");
  const ok = allowed(pm?.chat, cq.from, env) && ["a", "v"].includes(act) && /^[\w.]{2,24}$/.test(user || "") && /^\d*$/.test(id || "");
  await tg("answerCallbackQuery", { callback_query_id: cq.id, ...(ok ? { text: "Проверяю" } : {}) });
  if (!ok) return;
  await store(env, "del", `sh:await:${pm.chat.id}`);
  await ask(env, pm.chat.id, user, id);
}

// Пост вышел: проверить через час и через четыре. who — ник аккаунта
export async function shadowLater(env, who, now = Date.now()) {
  for (const [n, min] of [[1, 60], [2, 240]]) await store(env, "put", `due:sh:${who}:${now}:${n}`, { at: now + min * MIN, who, n, since: Math.floor(now / 1000) - 900 });
}
export async function shadowTick(env, chats, now = Date.now()) {
  for (const [key, d] of Object.entries((await store(env, "list", "due:sh:")) || {})) {
    if (now < d.at) continue;
    await store(env, "del", key);
    if (now - d.at < 6 * 60 * MIN) await startJob(env, "tg_shadow", { auto: 1, who: d.who, n: d.n, since: d.since, chats: chats.join(",") });
  }
}
