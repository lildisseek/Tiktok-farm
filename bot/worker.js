// Реле Телеграм → GitHub Actions на Cloudflare Workers (бесплатный тариф).
// Telegram шлёт сюда каждое сообщение группы, воркер за доли секунды отвечает «смотрю»
// и запускает нужный воркфлоу через repository_dispatch. Вся работа — в GitHub Actions.
//
// Секреты воркера (их ставит воркфлоу deploy-bot, руками ничего не надо):
//   TG_BOT_TOKEN, TG_WEBHOOK_SECRET, GH_PAT
// Переменные: GH_REPO ("owner/repo"), TG_CHAT_ID ("none", пока группа не привязана),
//   BIG_FILES ("1", если в GitHub есть TG_API_ID/TG_API_HASH — тогда файлы >20 МБ качаются через MTProto)

import { ownerChat, ownerButton, OWNER_DATA, watchWins, schedule, health, gate, caller, store, freshKeyboard } from "./windrop.js";
import { autoTick, autoChat, autoButton, autoFail, autoDone, autoHeal, menu, manualPost, notify, checksOn } from "./auto.js";
import { shadowChat, shadowButton, shadowLater, shadowTick } from "./shadow.js";
import { uniqChat, uniqButton } from "./uniq.js";
import { ghFetch, ghHeaders, cardReader, startJob, runJobs } from "./github.js";
export { Store } from "./windrop.js";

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

// Внешние темы (другие группы): видео оттуда можно кнопкой отправить в ферму.
// Список хранится в репозитории: bot/sources.json — [{chat_id, thread_id, forum, title, topic, auto, account}]. Подключение — /farmhere.
// auto — видео идут в ферму сразу, без вопроса; account — аккаунт для них. «/farmhere 8bit» включает и то и другое.
// Тема «Maker.GPT analytics» и видео, присланные или пересланные от него, — 8-бит истории: тоже сразу и в аккаунт 8BitAnim.
const AUTO_NAME = /maker[\s._-]*(dot)?[\s._-]*gpt|gpt[\s._-]*(analyt|аналит)/i;
const topicName = (m) => m.reply_to_message?.forum_topic_created?.name || m.forum_topic_created?.name || "";
function cameFrom(m) {
  const o = m.forward_origin || {};
  const who = (x) => (x ? [x.title, x.first_name, x.last_name, x.username].filter(Boolean).join(" ") : "");
  return [topicName(m), who(m.sender_chat), who(m.from), who(o.sender_user), o.sender_user_name, who(o.sender_chat), who(o.chat)].filter(Boolean).join(" | ");
}
let SRC_CACHE = { at: 0, list: null, sha: null };
async function loadSources(env, fresh = false) {
  if (!fresh && SRC_CACHE.list && Date.now() - SRC_CACHE.at < 60000) return SRC_CACHE;
  const r = await ghFetch(env, `https://api.github.com/repos/${env.GH_REPO}/contents/bot/sources.json`, { headers: ghHeaders(env) });
  if (r?.status === 404) return (SRC_CACHE = { at: Date.now(), list: [], sha: null });
  if (!r?.ok) return SRC_CACHE.list ? SRC_CACHE : { at: 0, list: [], sha: null };
  const j = await r.json();
  const bytes = Uint8Array.from(atob(String(j.content || "").replace(/\n/g, "")), (c) => c.charCodeAt(0));
  let list = [];
  try { list = JSON.parse(new TextDecoder().decode(bytes)); } catch {}
  return (SRC_CACHE = { at: Date.now(), list: Array.isArray(list) ? list : [], sha: j.sha });
}
async function saveSources(env, list, sha, message) {
  const bytes = new TextEncoder().encode(JSON.stringify(list, null, 1) + "\n");
  let bin = "";
  for (const b of bytes) bin += String.fromCharCode(b);
  const r = await ghFetch(env, `https://api.github.com/repos/${env.GH_REPO}/contents/bot/sources.json`, {
    method: "PUT", headers: ghHeaders(env),
    body: JSON.stringify({ message, content: btoa(bin), ...(sha ? { sha } : {}) }),
  });
  SRC_CACHE = { at: 0, list: null, sha: null };
  return Boolean(r?.ok);
}
function isSource(list, chatId, threadId) {
  return list.some((x) => String(x.chat_id) === String(chatId) &&
    (!x.forum || String(x.thread_id ?? "") === String(threadId ?? "")));
}
const FARM_BUTTONS = { inline_keyboard: [[{ text: "✅ В ферму", callback_data: "farm:yes" }, { text: "✖️ Не надо", callback_data: "farm:no" }]] };

// Панель перед публикацией: 👍 на карточке → баннеры, субтитры, пометка ИИ, аккаунт, «Опубликовать». Пока не нажато «Опубликовать», ничего не выходит.
// Выбор хранится в самих кнопках: pn:<действие>:<id сообщения карточки>:<баннер><субтитры><аккаунт><пометка ИИ><рекламный контент>
//   баннер:   0 — нет, 1 — старый, 4 — новый, 5 — новый V2, 2 — уже вшит в ролик, 3 — не добавлять (есть ли вшитый, неизвестно)
//             включён всегда не больше чем один: второй выключает первый
//   субтитры: 1 — есть, 0 — убрать, 2 — вшиты, версии без них нет
//   аккаунт:  номер в PANEL_ACC; clean — без баннера по умолчанию выходит без #WinDrop и без пометки «рекламный контент»
//   рекламный контент: 1 — пометка и #WinDrop, 0 — ни того ни другого. С баннером всегда 1: скрыть рекламу кнопкой нельзя
const PANEL_ACC = [                                                        // как в config/tiktok-accounts.json
  { key: "main", name: "SHM_PROJECT", user: "shm_project", tag: "#shm_project", clean: false, ai: "1" },
  { key: "town", name: "Mogg City", user: "mogglox", tag: "#mogglox", clean: true, ai: "0" },
  { key: "bit8", name: "8BitAnim", user: "8bitanim", tag: "#8BitStories", clean: true, ai: "0" },
];
const UNIQ = { videoLink, users: PANEL_ACC.map((a) => a.user) };
const PANEL_BAN = { 5: { act: "v", kind: "v2", name: "Новый баннер V2" }, 4: { act: "n", kind: "new", name: "Новый баннер" }, 1: { act: "o", kind: "old", name: "Старый баннер" } };
function bannerWords(b) {
  if (PANEL_BAN[b]) return `${PANEL_BAN[b].name.replace(/^./u, (c) => c.toLowerCase())} в середине`;
  return { 0: "без баннера", 2: "баннер уже в ролике", 3: "баннер не добавляю (если он уже вшит, останется)" }[b];
}
const adLocked = (b) => b === "2" || !!PANEL_BAN[b];                       // в ролике есть баннер
const adDefault = (b, t) => (adLocked(b) || !PANEL_ACC[t].clean ? "1" : "0");
function panelText(title, st) {
  const [b, s, t, ai, ad] = st;
  const subs = { 0: "без субтитров", 1: "с субтитрами", 2: "субтитры вшиты в ролик" }[s];
  const acc = PANEL_ACC[t];
  return `🎬 <b>${title}</b>\nЕщё не опубликована. Настрой кнопками и нажми «Опубликовать».\n\nВыйдет в <b>${acc.name}</b>: ${bannerWords(b)}, ${subs}, ${ai === "1" ? "с пометкой" : "без пометки"} «создано ИИ». ` +
    (ad === "0" ? `Хештег ${acc.tag}, без #WinDrop и без пометки «рекламный контент».` : `Хештеги ${acc.tag} #WinDrop, с пометкой «рекламный контент».`);
}
function panelKeyboard(mid, st) {
  const [b, s, t, ai, ad] = st;
  const d = (a) => `pn:${a}:${mid}:${st}`;
  const banners = b === "2" ? [[{ text: "🟩 Баннер уже в ролике", callback_data: d("v") }]]
    : [5, 4, 1].map((k) => [{ text: b === String(k) ? `🟩 ${PANEL_BAN[k].name}: ВКЛ` : `⬜️ ${PANEL_BAN[k].name}: ВЫКЛ`, callback_data: d(PANEL_BAN[k].act) }]);
  return { inline_keyboard: [
    ...banners,
    [{ text: s === "2" ? "💬 Субтитры вшиты" : s === "1" ? "💬 Субтитры: ВКЛ" : "🔇 Субтитры: ВЫКЛ", callback_data: d("s") },
     { text: ai === "1" ? "🤖 Пометка ИИ: ВКЛ" : "⬜️ Пометка ИИ: ВЫКЛ", callback_data: d("a") }],
    [{ text: ad === "1" ? "📢 Рекламный контент: ВКЛ" : "⬜️ Рекламный контент: ВЫКЛ", callback_data: d("r") }],
    [{ text: `👤 Аккаунт: ${PANEL_ACC[t].name}`, callback_data: d("t") }],
    [{ text: "🚀 Опубликовать", callback_data: d("go") }],
    [{ text: "✖️ Отмена", callback_data: d("no") }],
  ] };
}
const escHtml = (x) => String(x ?? "").replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;");

async function openPanel(chatId, mid, card, env) {
  const tg = (method, body) =>
    fetch(`https://api.telegram.org/bot${env.TG_BOT_TOKEN}/${method}`, {
      method: "POST", headers: { "content-type": "application/json" }, body: JSON.stringify(body),
    }).then((r) => r.json()).catch(() => ({}));
  const say = (text, reply_markup) => tg("sendMessage", {
    chat_id: chatId, text, parse_mode: "HTML", reply_markup, reply_parameters: { message_id: mid, allow_sending_without_reply: true },
  });
  if (card.posted) {
    const link = card.post_url ? ` (<a href="${escHtml(card.post_url)}">открыть</a>)` : "";
    return say(`ℹ️ «${escHtml(card.title || card.id)}» уже опубликована в TikTok${link}.`);
  }
  // Аккаунт: записанный в карточке или по id серии. Пометка ИИ: у «В этом городе» и 8-бит историй (рисованное) по умолчанию снята, у основного стоит
  const byKey = PANEL_ACC.findIndex((a) => a.key === card.account);
  const byId = PANEL_ACC.findIndex((a) => String(card.id || "").startsWith(a.key + "_"));      // town_e06, bit8_px07, surv_08
  const t = byKey >= 0 ? byKey : Math.max(0, byId);
  const b = card.has_banner === true ? "2" : card.has_banner === false ? "0" : "3";
  const st = b + (card.nosub_asset ? "1" : "2") + t + PANEL_ACC[t].ai + adDefault(b, t);
  return say(panelText(escHtml(card.title || card.id || "Серия"), st), panelKeyboard(mid, st));
}

// «Отменить» под «Публикую…» работает, пока ролик не ушёл в TikTok. Перед самой отправкой scripts/voice_post.py занимает
// это сообщение через /gate: если отмена успела первой, публикации не будет, если нет — кнопка пропадает.
const CANCEL = { inline_keyboard: [[{ text: "✖️ Отменить", callback_data: "cx" }]] };
async function cancelButton(cq, env, tgc) {
  const pm = cq.message;
  const toast = (text, show_alert = false) => tgc("answerCallbackQuery", { callback_query_id: cq.id, ...(text ? { text, show_alert } : {}) });
  const bound = env.TG_CHAT_ID && env.TG_CHAT_ID !== "none" ? String(env.TG_CHAT_ID) : "";
  if (bound && bound !== String(pm.chat.id)) return toast();
  if ((await gate(env, `${pm.chat.id}:${pm.message_id}`, "cancel")) !== "cancel") return toast("Поздно: ролик уже ушёл в TikTok. Убрать его можно только в приложении TikTok.", true);
  const title = String(pm.text || "").match(/«([\s\S]*)» в TikTok/)?.[1];
  await toast("Отменил");
  return tgc("editMessageText", {
    chat_id: pm.chat.id, message_id: pm.message_id,
    text: `✖️ Отменено: ${title ? `«${title}»` : "Серия"} не опубликована. Чтобы выложить, сними 👍 с карточки и поставь заново.`,
  });
}
// run — номер запуска воркфлоу: если GitHub принял задание дважды, публикует только первый запуск, второй видит чужой номер.
// act: done — ролик вышел; fail — не вышел, и точно не ушёл. Ответ again: «ЧЧ:ММ», если это автопубликация и бот повторит её сам.
async function gateRoute(req, env) {
  if (req.headers.get("X-Telegram-Bot-Api-Secret-Token") !== env.TG_WEBHOOK_SECRET) return new Response("forbidden", { status: 403 });
  const { key, act, run, acc } = await req.json().catch(() => ({}));
  if (!/^-?\d+:\d+$/.test(key || "") || !["peek", "go", "fail", "done"].includes(act) || !/^\d{0,20}$/.test(run ?? "")) return new Response("bad request", { status: 400 });
  const ack = Number(key.split(":")[1]);
  if (act === "fail") return Response.json({ v: act, again: await autoFail(env, ack) });
  if (act === "done") {
    await autoDone(env, ack);
    const a = PANEL_ACC.find((x) => x.key === acc);
    if (a && (await checksOn(env))) await shadowLater(env, a.user);        // через час посмотрим, не в тени ли ролик
    return Response.json({ v: act });
  }
  return Response.json({ v: await gate(env, key, act === "go" && run ? `go:${run}` : act) });
}

const stateWords = ([b, s, , ai, ad]) => `${b === "3" ? "без вставки баннера" : bannerWords(b)}, ${s === "0" ? "без субтитров" : "с субтитрами"}, ${ai === "1" ? "с пометкой" : "без пометки"} «создано ИИ», ${ad === "1" ? "с пометкой" : "без пометки"} «рекламный контент»`;
const launchText = (title, st, by = "") => `⏳ Публикую «${title}» в TikTok (${PANEL_ACC[st[2]].name}): ${stateWords(st)}. Обычно 1–3 минуты.${by ? ` (${by})` : ""}`;
const launchJob = (env, { chat_id, thread_id, mid, ack_id, st }) => startJob(env, "tg_voice_post", {
  panel: true, chat_id, thread_id, reply_to_id: Number(mid), ack_id,
  banner: PANEL_BAN[st[0]] ? PANEL_BAN[st[0]].kind : "skip",               // не больше 10 полей: предел GitHub для client_payload
  subs: st[1] !== "0", ai_label: st[3] === "1", account: PANEL_ACC[st[2]].key, ad_label: st[4] === "1",
});
// Автопубликация (bot/auto.js) выкладывает той же дорогой, что и панель
const AUTO = {
  acc: PANEL_ACC, words: stateWords, cards: cardReader,
  stats: (env, chat_id, ack_id) => startJob(env, "tg_statvideo", { chat_id, ack_id, private: true }),
  // ack — сообщение прошлой попытки: повторяем в нём же, а не шлём новое. Ответ: { ok, status, ack }
  async launch(env, { mid, title, st, ack }) {
    const chat_id = Number(env.TG_CHAT_ID), tg = caller(env), text = launchText(escHtml(title), st, "автопубликация");
    if (ack && (await gate(env, `${chat_id}:${ack}`, "peek")) === "cancel") return { ok: true, ack };      // между попытками нажали «Отменить»
    const sent = ack ? null : (await tg("sendMessage", { chat_id, text, parse_mode: "HTML", reply_markup: CANCEL, reply_parameters: { message_id: Number(mid) } }))?.result;
    if (!ack && !sent) return { ok: false, status: "Telegram не ответил" };                                 // без сообщения не будет кнопки «Отменить»
    ack ||= sent.message_id;
    const gh = await launchJob(env, { chat_id, thread_id: sent?.message_thread_id ?? null, mid, ack_id: ack, st });
    if (!gh.ok) await tg("editMessageText", { chat_id, message_id: ack, reply_markup: CANCEL, text: `⏳ «${title}»: GitHub отказал в запуске (${gh.status}). Пробую сам раз в минуту, ещё час.` });
    return { ok: gh.ok, status: `GitHub ответил ${gh.status}`, ack };
  },
};
// Состояние связи с GitHub изнутри бота (ручной запуск tg-voice-post показывает его в журнале). Ничего не публикует и в чат не пишет.
async function autoHealth(req, env) {
  if (req.headers.get("X-Telegram-Bot-Api-Secret-Token") !== env.TG_WEBHOOK_SECRET) return new Response("forbidden", { status: 403 });
  const t = Date.now(), cards = cardReader(env), out = {};
  for (const mid of String(new URL(req.url).searchParams.get("cards") || "").split(",").filter((x) => /^\d+$/.test(x)).slice(0, 5)) {
    const c = await cards(Number(mid)); out[mid] = c ? { id: c.id, posted: !!c.posted } : c === undefined ? "нет карточки" : "не ответил";
  }
  return Response.json({ cards: out, ms: Date.now() - t, copies: cards.old ? new Date(cards.old).toISOString() : null, menu: (await menu(env, AUTO)).text,
    waiting: Object.values((await store(env, "list", "job:")) || {}).map((j) => j.event_type), fails: (await store(env, "get", "gh:fails")) || [], keyboard: await Promise.all(notify(env).map((x) => store(env, "get", `kb:${x}`))) });
}

async function panelButton(cq, env, tgc) {
  const pm = cq.message;
  let [, act, mid, st] = String(cq.data).split(":");
  if (/^\d{3}$/.test(st || "")) st += st[2] === "1" ? "0" : "1";      // панель, присланная до появления кнопки «Пометка ИИ»
  const toast = (text, show_alert = false) => tgc("answerCallbackQuery", { callback_query_id: cq.id, ...(text ? { text, show_alert } : {}) });
  const bound = env.TG_CHAT_ID && env.TG_CHAT_ID !== "none" ? String(env.TG_CHAT_ID) : "";
  if ((bound && bound !== String(pm.chat.id)) || !/^\d+$/.test(mid || "") || !/^[0-5][0-2]\d[01]{1,2}$/.test(st || "") || !PANEL_ACC[st[2]]) return toast();
  if (st.length === 4) st += adDefault(st[0], st[2]);                  // панель, присланная до кнопки «Рекламный контент»
  const [b, s, t, ai, ad] = st;
  const title = escHtml((String(pm.text || "").split("\n")[0] || "").replace(/^🎬\s*/u, "") || "Серия");
  const edit = (text, reply_markup) => tgc("editMessageText", { chat_id: pm.chat.id, message_id: pm.message_id, parse_mode: "HTML", text, ...(reply_markup ? { reply_markup } : {}) });
  if (/^[bvnosatr]$/.test(act)) {
    const ban = { b: "1", o: "1", n: "4", v: "5" }[act];                    // b — кнопка «Баннер» на панелях до появления трёх баннеров
    if (ban && b === "2") return toast("Баннер уже вшит в этот ролик, убрать его кнопкой нельзя.", true);
    if (act === "s" && s === "2") return toast("У этой серии субтитры вшиты: версии без них нет.", true);
    if (act === "r" && adLocked(b)) return toast("В ролике баннер WinDrop, это реклама: пометку TikTok требует. Чтобы снять её, выключи баннер.", true);
    const t2 = act === "t" ? String((Number(t) + 1) % PANEL_ACC.length) : t;
    const b2 = ban ? (b === ban ? (PANEL_ACC[t].clean ? "0" : "3") : ban) : b;
    const next = b2 + (act === "s" ? (s === "1" ? "0" : "1") : s) + t2 +
      (act === "a" ? (ai === "1" ? "0" : "1") : act === "t" ? PANEL_ACC[t2].ai : ai) +
      (act === "r" ? (ad === "1" ? "0" : "1") : ban || act === "t" ? adDefault(b2, t2) : ad);
    await toast();
    return edit(panelText(title, next), panelKeyboard(mid, next));
  }
  if (act === "no") {
    await toast("Отменил");
    return edit(`✖️ «${title}» не опубликована. Чтобы вернуться, сними 👍 и поставь заново.`);
  }
  if (act !== "go") return toast();
  const who = escHtml([cq.from?.first_name, cq.from?.last_name].filter(Boolean).join(" ") || cq.from?.username || "");
  await store(env, "del", `gate:${pm.chat.id}:${pm.message_id}`).catch(() => {});      // «🔁 Повторить» под неудачей: место прошлого запуска свободно
  await toast("Публикую");
  await edit(launchText(title, st, who ? `нажал ${who}` : ""), CANCEL);
  const gh = await launchJob(env, { chat_id: pm.chat.id, thread_id: pm.message_thread_id ?? null, mid, ack_id: pm.message_id, st });
  if (gh.ok) await manualPost(env, PANEL_ACC[t].key).catch(() => {});     // сегодня автопубликация этот аккаунт не трогает
  if (!gh.ok) await edit(`🎬 ${title}\n❌ GitHub не принял запуск (${gh.status}), серия не опубликована.`, { inline_keyboard: [[{ text: "🔁 Повторить", callback_data: `pn:go:${mid}:${st}` }]] });
}

// 👎 на карточке серии в «Описании» = убрать серию: карточку и черновик — из фермы, файлы — в корзину Google Диска.
// Саму работу делает воркфлоу tg-delete. Срабатывает только на точное сообщение карточки (соседние не трогаем)
// и только от админа группы.
async function removeByReaction(mr, env) {                                  // карточка ли это, уже проверил onReaction
  const mid = Number(mr.message_id);
  const tg = (method, body) =>
    fetch(`https://api.telegram.org/bot${env.TG_BOT_TOKEN}/${method}`, {
      method: "POST", headers: { "content-type": "application/json" }, body: JSON.stringify(body),
    }).then((r) => r.json()).catch(() => ({}));
  const say = (text) => tg("sendMessage", {
    chat_id: mr.chat.id, text, parse_mode: "HTML",
    reply_parameters: { message_id: mid, allow_sending_without_reply: true },
  });
  const anonAdmin = mr.actor_chat && String(mr.actor_chat.id) === String(mr.chat.id);
  if (!anonAdmin) {
    const mem = await tg("getChatMember", { chat_id: mr.chat.id, user_id: mr.user?.id });
    if (!["creator", "administrator"].includes(mem?.result?.status)) {
      await say("🔒 Удалять серии реакцией 👎 могут только админы группы.");
      return;
    }
  }
  const ack = await say("⏳ Принял 👎 — удаляю серию из фермы и с Google Диска…");
  const gh = await startJob(env, "tg_delete", { chat_id: mr.chat.id, message_id: mid, ack_id: ack?.result?.message_id ?? null });
  if (!gh.ok && ack?.result?.message_id) {
    await tg("editMessageText", { chat_id: mr.chat.id, message_id: ack.result.message_id, text: `❌ GitHub не принял запуск (${gh.status}) — ничего не удалено.` });
  }
}

// Реакция на карточку серии в «Описании»: 👎 = удалить, 👍 / 🔥 / ❤ и др. = панель публикации. Только точное сообщение карточки:
// обычные сообщения чата и соседние карточки не трогаем. false — GitHub не ответил, карточка ли это, неизвестно: повторит таймер.
async function onReaction(mr, env) {
  const oldList = Array.isArray(mr.old_reaction) ? mr.old_reaction : [], newList = Array.isArray(mr.new_reaction) ? mr.new_reaction : [];
  const down = (l) => l.some((x) => x?.type === "emoji" && x.emoji === "👎"), kill = down(newList) && !down(oldList);      // в том числе когда 👍 сменили на 👎
  const added = newList[newList.length - 1], neg = new Set(["👎", "❌", "💩", "🤬", "🤮"]);
  if (!kill && (newList.length <= oldList.length || !newList.length || (added?.type === "emoji" && neg.has(added.emoji)))) return true;
  const mid = Number(mr.message_id), card = await cardReader(env)(mid);
  if (card === null) return false;
  if (card) await (kill ? removeByReaction(mr, env) : openPanel(mr.chat.id, mid, card, env));
  return true;
}
async function lateReactions(env, now) {
  for (const [key, v] of Object.entries((await store(env, "list", "late:")) || {})) {
    if (now - v.at > 30 * 60e3 || (await onReaction(v.mr, env))) await store(env, "del", key);
    else break;
  }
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
  const gh = await startJob(env, "tt_auth", { code, slot }, { keep: false });      // код живёт минуты, потом он бесполезен
  return new Response(JSON.stringify({ ok: gh.ok, status: gh.status }), { status: gh.ok ? 200 : 502, headers: cors });
}

export default {
  // Таймер (bot/wrangler.toml → [triggers]): плановая проверка папки Google Диска.
  // + в 00:00 МСК (21:00 UTC) — ежедневная таблица статистики по видео в тему «Статистика».
  async scheduled(event, env, ctx) {
    if (event.cron === "* * * * *") { // канал WinDrop: bot/windrop.js
      ctx.waitUntil(watchWins(event.scheduledTime, env));
      ctx.waitUntil(schedule(event.scheduledTime, env));
      ctx.waitUntil(autoTick(event.scheduledTime, env, AUTO));
      ctx.waitUntil(runJobs(env, event.scheduledTime));                    // то, что GitHub не принял
      ctx.waitUntil(autoHeal(env, AUTO, event.scheduledTime));             // меню, показанные по старым данным
      ctx.waitUntil(lateReactions(env, event.scheduledTime));
      ctx.waitUntil(shadowTick(env, notify(env), event.scheduledTime));
      ctx.waitUntil(freshKeyboard(env, notify(env)));
      return;
    }
    ctx.waitUntil(startJob(env, "tg_drive", { auto: true }, { keep: false }));      // через час проверит снова
    if (new Date(event.scheduledTime).getUTCHours() === 21) {
      ctx.waitUntil(startJob(env, "tg_statvideo", { auto: true, daily: true }));
      ctx.waitUntil(startJob(env, "tg_shadow", { daily: 1, who: "all" }));      // молча: журнал тени и сверка прогнозов
    }
  },

  async fetch(req, env) {
    if (new URL(req.url).pathname === "/tiktok-code") return tiktokCode(req, env);
    if (new URL(req.url).pathname === "/windrop-health") return health(env);
    if (new URL(req.url).pathname === "/gate") return gateRoute(req, env);
    if (new URL(req.url).pathname === "/auto-health") return autoHealth(req, env);
    if (req.method !== "POST") return new Response("tiktok-farm bot relay: ok");
    if (req.headers.get("X-Telegram-Bot-Api-Secret-Token") !== env.TG_WEBHOOK_SECRET) {
      return new Response("forbidden", { status: 403 });
    }
    const update = await req.json().catch(() => ({}));

    const mr = update.message_reaction;
    if (mr && mr.chat && mr.message_id && !mr.user?.is_bot) {
      const bound = env.TG_CHAT_ID && env.TG_CHAT_ID !== "none" ? String(env.TG_CHAT_ID) : "";
      if (bound && bound !== String(mr.chat.id)) return new Response("ok");
      if (!(await onReaction(mr, env))) await store(env, "put", `late:${mr.chat.id}:${mr.message_id}`, { at: Date.now(), mr });
      return new Response("ok");
    }

    // Кнопки «В ферму / Не надо» под видео из внешней темы
    const cq = update.callback_query;
    if (cq && OWNER_DATA.test(String(cq.data || ""))) { await ownerButton(cq, env); return new Response("ok"); }
    if (cq && /^au:/.test(String(cq.data || ""))) { await autoButton(cq, env, AUTO); return new Response("ok"); }
    if (cq && /^sh:/.test(String(cq.data || ""))) { await shadowButton(cq, env); return new Response("ok"); }
    if (cq && /^ux:/.test(String(cq.data || ""))) { await uniqButton(cq, env, UNIQ); return new Response("ok"); }
    if (cq) {
      const tgc = (method, body) =>
        fetch(`https://api.telegram.org/bot${env.TG_BOT_TOKEN}/${method}`, {
          method: "POST", headers: { "content-type": "application/json" }, body: JSON.stringify(body),
        }).then((r) => r.json()).catch(() => ({}));
      const data = String(cq.data || "");
      const pm = cq.message;
      if (data === "cx" && pm) {
        await cancelButton(cq, env, tgc);
        return new Response("ok");
      }
      if (data.startsWith("pn:") && pm) {
        await panelButton(cq, env, tgc);
        return new Response("ok");
      }
      // Кнопки «какой баннер / без баннера» — вопрос после ответа голосовым или словом «пост» (bn:add — старый вид вопроса)
      if (data.startsWith("bn:") && pm) {
        const bound = env.TG_CHAT_ID && env.TG_CHAT_ID !== "none" ? String(env.TG_CHAT_ID) : "";
        if (bound && bound !== String(pm.chat.id)) {
          await tgc("answerCallbackQuery", { callback_query_id: cq.id });
          return new Response("ok");
        }
        const kind = { "bn:add": "old", "bn:old": "old", "bn:new": "new", "bn:v2": "v2" }[data];
        const add = Boolean(kind);
        const who = ([cq.from?.first_name, cq.from?.last_name].filter(Boolean).join(" ") || cq.from?.username || "").replace(/[<>&]/g, "");
        await tgc("answerCallbackQuery", { callback_query_id: cq.id, text: add ? "Вставляю баннер и публикую" : "Публикую без баннера" });
        await tgc("editMessageText", {
          chat_id: pm.chat.id, message_id: pm.message_id, parse_mode: "HTML", reply_markup: CANCEL,
          text: (add ? `⏳ Вставляю ${{ old: "старый баннер", new: "новый баннер", v2: "новый баннер V2" }[kind]} в середину и публикую в TikTok…` : "⏳ Публикую в TikTok без баннера…") + (who ? ` (выбрал ${who})` : ""),
        });
        const gh = await startJob(env, "tg_voice_post", { banner_q: pm.message_id, banner: kind || "skip", chat_id: pm.chat.id });
        if (!gh.ok) await tgc("editMessageText", { chat_id: pm.chat.id, message_id: pm.message_id, text: `❌ GitHub не принял запуск (${gh.status}).` });
        return new Response("ok");
      }
      if (!data.startsWith("farm:") || !pm) {
        await tgc("answerCallbackQuery", { callback_query_id: cq.id });
        return new Response("ok");
      }
      if (data === "farm:no") {
        await tgc("answerCallbackQuery", { callback_query_id: cq.id, text: "Ок, не отправляю" });
        await tgc("deleteMessage", { chat_id: pm.chat.id, message_id: pm.message_id });
        return new Response("ok");
      }
      const srcList = (await loadSources(env)).list;
      const src = pm.reply_to_message;
      if (!isSource(srcList, pm.chat.id, pm.message_thread_id) || !src) {
        await tgc("answerCallbackQuery", { callback_query_id: cq.id, text: "Эта тема не подключена к ферме (/farmhere)", show_alert: true });
        return new Response("ok");
      }
      const sdoc = src.document && /^video\//.test(src.document.mime_type || "") ? src.document : null;
      const smedia = src.video || sdoc || src.animation;
      const slink = smedia ? null : videoLink(src);
      const ssize = smedia ? smedia.file_size || 0 : 0;
      const who = [cq.from?.first_name, cq.from?.last_name].filter(Boolean).join(" ") || cq.from?.username || "кто-то";
      const edit = (t) => tgc("editMessageText", { chat_id: pm.chat.id, message_id: pm.message_id, text: t, parse_mode: "HTML" });
      if (!smedia && !slink) {
        await tgc("answerCallbackQuery", { callback_query_id: cq.id, text: "Не нашёл видео в сообщении" });
        await edit("Не нашёл видео в исходном сообщении.");
        return new Response("ok");
      }
      if (ssize > BOT_API_LIMIT && env.BIG_FILES !== "1") {
        await tgc("answerCallbackQuery", { callback_query_id: cq.id, text: "Видео больше 20 МБ", show_alert: true });
        await edit("Видео больше 20 МБ — Телеграм не даёт ботам скачивать такие файлы. Загрузи его на Google/Яндекс Диск или Dropbox и пришли сюда ссылку — предложу отправить в ферму.");
        return new Response("ok");
      }
      await tgc("answerCallbackQuery", { callback_query_id: cq.id, text: "Отправляю в ферму" });
      await edit(`⏳ В ферме (отправил ${who.replace(/[<>&]/g, "")}). Текст, хештеги и обложка придут сюда через 2–4 минуты.`);
      const snote = smedia ? src.caption || "" : (src.text || src.caption || "").replace(slink.raw, " ").replace(/\s+/g, " ").trim();
      const gh = await startJob(env, "tg_video", {
        chat_id: pm.chat.id, thread_id: pm.message_thread_id ?? null, message_id: src.message_id,
        note: snote.slice(0, 300), ack_id: pm.message_id, external: true,
        ...(smedia ? { file_id: smedia.file_id, file_size: ssize } : { url: slink.url }),
      });
      if (!gh.ok) await edit(`❌ GitHub не принял запуск (${gh.status}).`);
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

    if (await autoChat(m, text, cmd, env, AUTO)) return new Response("ok");
    if (await shadowChat(m, text, env, PANEL_ACC)) return new Response("ok");      // раньше уникализации: ссылка после кнопки «🩺» — на проверку
    if (await uniqChat(m, text, env, UNIQ)) return new Response("ok");
    if (await ownerChat(m, text, cmd, env, tg)) return new Response("ok");

    if (cmd === "/start" || cmd === "/help") {
      await reply(
        "Я бот фермы.\n" +
        "• /setup — в группе с темами: создам темы «Статистика» и «Описание»\n" +
        "• /here статистика или /here описание — сделать текущую тему нужной\n" +
        "• /stats — статистика аккаунтов прямо сейчас\n" +
        "• /statvideo — таблица по последним видео: просмотры, лайки, комменты, репосты\n" +
        "• /recheck — заменил видео на Диске? разберу новую версию; /recheck Свидетель 1 — переслать заново\n" +
        "• /drive — проверить папку Google Диска и разобрать новые серии\n" +
        "• /farmhere — в теме другой группы: под видео оттуда спрошу «отправить в ферму?»; /farmhere 8bit — забирать сразу в 8BitAnim; /farmoff — отключить\n" +
        "• пришли видео до 20 МБ (или ссылку с Яндекс/Google Диска, Dropbox) — пришлю описание, хештеги и обложку в «Описание»\n" +
        "• поставь 👍 на карточку серии в «Описании» — пришлю кнопки: три баннера, субтитры, пометка «создано ИИ», аккаунт, «Опубликовать»\n" +
        "• 👎 на карточку — удалю серию из фермы и с Google Диска (файлы 30 дней лежат в корзине Диска)\n" +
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
    } else if (cmd === "/farmhere" || cmd === "/farmoff") {
      // Подключить/отключить тему другой группы: видео из неё бот предложит отправить в ферму кнопкой.
      if (!bound || bound === chatId) {
        await reply("Это команда для темы в другой группе: добавь меня туда и напиши /farmhere в нужной теме.");
        return new Response("ok");
      }
      const mem = await tg("getChatMember", { chat_id: bound, user_id: m.from?.id });
      if (!["creator", "administrator", "member"].includes(mem?.result?.status)) {
        await reply("Подключать темы может только участник группы фермы.");
        return new Response("ok");
      }
      const cur = await loadSources(env, true);
      const thread = m.message_thread_id ?? null;
      const rest = cur.list.filter((x) => !(String(x.chat_id) === chatId && String(x.thread_id ?? "") === String(thread ?? "")));
      const on = cmd === "/farmhere";
      const arg = text.split(/\s+/).slice(1).join(" "), topic = topicName(m);
      const bit8 = /8[\s_-]*(бит|bit)/i.test(arg) || AUTO_NAME.test(topic);
      const auto = bit8 || /сразу|auto|без вопрос/i.test(arg);
      const list = on ? [...rest, { chat_id: m.chat.id, thread_id: thread, forum: !!m.chat.is_forum, title: m.chat.title || "", ...(topic ? { topic } : {}),
        ...(auto ? { auto } : {}), ...(bit8 ? { account: "bit8" } : {}) }] : rest;
      const ok = await saveSources(env, list, cur.sha, `bot: ${on ? "подключена" : "отключена"} тема ${m.chat.title || chatId}${thread ? "/" + thread : ""}`);
      await reply(!ok ? "❌ Не смог сохранить настройку (GitHub)." : on && auto
        ? `✅ Тема подключена. Видео отсюда идут в ферму сразу, без вопроса${bit8 ? ": это 8-бит истории, аккаунт 8BitAnim, папка 8BitStories" : ""}.\nВажно: сделай меня админом группы, иначе Телеграм не показывает мне чужие сообщения. Отключить — /farmoff.`
        : on ? "✅ Тема подключена к ферме. Под каждым видео здесь я спрошу «отправить в ферму?» — по «✅» сделаю текст, хештеги и обложку.\nВажно: сделай меня админом группы, иначе Телеграм не показывает мне чужие сообщения. Отключить — /farmoff."
        : "Тема отключена от фермы.");
      return new Response("ok");
    } else if (bound && bound !== chatId) {
      // Внешняя тема: на видео — вопрос с кнопками, а из «Maker.GPT analytics» — сразу в ферму. Остальное в чужих чатах игнорируем.
      const doc = m.document && /^video\//.test(m.document.mime_type || "") ? m.document : null;
      const media = m.video || doc || m.animation, link = media ? null : videoLink(m);
      if (!media && !link) return new Response("ok");
      const list = (await loadSources(env)).list;
      const src = list.find((x) => isSource([x], chatId, m.message_thread_id));
      const named = list.some((x) => String(x.chat_id) === chatId) && AUTO_NAME.test(cameFrom(m));
      if (src?.auto || named) {
        const size = media ? media.file_size || 0 : 0;
        if (size > BOT_API_LIMIT && env.BIG_FILES !== "1") {
          await reply("⚠️ Видео больше 20 МБ, такое Телеграм ботам скачивать не даёт. Пришли сюда ссылку на него с Google или Яндекс Диска — заберу так же, без вопроса.");
          return new Response("ok");
        }
        const account = named ? "bit8" : src.account;
        const ack = await reply(`⏳ Забрал в ферму${account === "bit8" ? " (8BitAnim)" : ""}.`);
        const note = media ? m.caption || "" : (m.text || m.caption || "").replace(link.raw, " ").replace(/\s+/g, " ").trim();
        const gh = await startJob(env, "tg_video", {                                       // не больше 10 полей
          ...base, note: note.slice(0, 300), ack_id: ack?.result?.message_id ?? null, external: true, quiet: true, ...(account ? { account } : {}),
          ...(media ? { file_id: media.file_id, file_size: size } : { url: link.url }),
        });
        if (!gh.ok) await reply(`❌ GitHub не принял запуск (${gh.status}), видео в ферму не ушло.`);
        return new Response("ok");
      }
      if (m.from?.is_bot || !src) return new Response("ok");
      await tg("sendMessage", {
        chat_id: m.chat.id, message_thread_id: m.message_thread_id,
        text: "🎬 Отправить это видео в ферму? Сделаю текст для TikTok, хештеги и обложку.",
        reply_parameters: { message_id: m.message_id, allow_sending_without_reply: false },
        reply_markup: FARM_BUTTONS,
      });
      return new Response("ok");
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
          ? "⏳ Принял озвучку. Вшиваю обложку со звуком и проверяю баннер WinDrop (1–2 мин). Если баннер есть, опубликую сразу, если нет — спрошу отдельным сообщением."
          : "⏳ Принял. Проверяю баннер WinDrop, около минуты. Если он есть, опубликую сразу без озвучки обложки, если нет — спрошу отдельным сообщением."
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

    const gh = await startJob(env, event, payload);
    if (!gh.ok) {
      await reply(`❌ GitHub не принял запуск (${gh.status}). Проверь у токена GH_PAT права Contents: Read and write.\n<code>${gh.text.slice(0, 200).replace(/</g, "&lt;")}</code>`);
    }
    return new Response("ok");
  },
};
