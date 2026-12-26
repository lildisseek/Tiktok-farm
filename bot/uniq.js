// «🪄 Уникализация» в личке (владелец и AUTO_IDS): прислал ССЫЛКУ на ролик → панель с выключателями → воркфлоу tg-uniq (scripts/uniq.py) → готовый ролик ответом.
// Только ролики, которые владелец сам прислал ссылкой (его требование от 26.12). Серии фермы, автопубликацию и карточки она не трогает:
// tg_uniq запускается только отсюда.
// Настройки хранятся в самих кнопках: ux:<действие>:s<субтитры>m<музыка>z<залипалка>k<кадр>, те же опции понимает uniq.py.
// Сама ничего не публикует. Исходник — сообщение, на которое отвечает панель.
import { caller, KEY } from "./windrop.js";
import { startJob } from "./github.js";
import { allowed } from "./auto.js";
import { ttLink } from "./shadow.js";

const MUSIC = ["выкл", "спокойная", "напряжённая", "весёлая"], KIND = ["", "кольца", "дуги", "шарики", "каждый раз разная"];
export const UNIQ_DEFAULT = "s1m1z1k1";
const read = (st) => Object.fromEntries([...String(st).matchAll(/([smzk])(\d)/g)].map(([, k, v]) => [k, Number(v)]));
const write = (o) => `s${o.s}m${o.m}z${o.z}k${o.k}`;
const valid = (st) => /^s[01]m[0-3]z[0-4]k[01]$/.test(st || "");
const what = (o) => ["новые метаданные", o.s ? "субтитры по голосу" : "без субтитров", o.m ? `музыка «${MUSIC[o.m]}», на 26 дБ тише голоса` : "без музыки",
  o.z ? `залипалка «${KIND[o.z]}» на нижние 35% кадра, картинка ${o.k ? "крупно" : "целиком"}` : "без залипалки"].join(", ");

export function uniqPanel(st) {
  const o = read(st), b = (text, act) => ({ text, callback_data: `ux:${act}:${st}` });
  return {
    text: `🪄 Уникализация\n\nСоберу: ${what(o)}.\n\nНастрой кнопками и нажми «Собрать». Ролик придёт сюда, в TikTok отсюда ничего не уходит.`,
    reply_markup: { inline_keyboard: [
      [b(o.s ? "💬 Субтитры: ВКЛ" : "🔇 Субтитры: ВЫКЛ", "s"), b(`🎵 Музыка: ${MUSIC[o.m]}`, "m")],
      [b(o.z ? "🌀 Залипалка: ВКЛ" : "⬜️ Залипалка: ВЫКЛ", "z")],
      ...(o.z ? [[b(`🎲 Вид: ${KIND[o.z]}`, "v")], [b(o.k ? "🔍 Картинка: крупно" : "🖼 Картинка: целиком", "k")]] : []),
      [b("🚀 Собрать", "go"), b("✖️ Отмена", "no")],
    ] },
  };
}

// Откуда можно взять ролик: ссылка на облако или на сам файл, ролик своего аккаунта TikTok. Чужие ролики по ссылке не берём:
// переделывать и выкладывать чужое без прав нельзя, а TikTok такие копии в рекомендации не пускает.
const FOREIGN = /(^|\.)(youtube\.com|youtu\.be|instagram\.com|vk\.com|vkvideo\.ru|likee\.video|pinterest\.[a-z.]+|x\.com|twitter\.com)$/i;
function source(m, { videoLink, users }) {
  const cloud = videoLink(m);
  if (cloud) return { url: cloud.url };
  for (const raw of (m.text || m.caption || "").match(/https?:\/\/[^\s<>"']+/gi) || []) {
    let u; try { u = new URL(raw); } catch { continue; }
    if (/(^|\.)tiktok\.com$/i.test(u.hostname)) {
      const who = u.pathname.match(/^\/@([\w.]+)/)?.[1]?.toLowerCase();
      return who && !users.includes(who) ? { no: `Это ролик @${who}. По ссылке TikTok беру только ролики своих аккаунтов: ${users.map((x) => "@" + x).join(", ")}.\n\nЕсли права на видео у тебя есть, загрузи его на Google или Яндекс Диск и пришли ту ссылку.` } : { url: u.toString() };
    }
    if (FOREIGN.test(u.hostname)) return { no: "По этой ссылке ролик не беру.\n\nПодойдёт ссылка на Google Диск, Яндекс Диск, Dropbox, прямая ссылка на файл или на ролик своего аккаунта TikTok." };
  }
  return null;
}

// true — сообщение обработано
export async function uniqChat(m, text, env, deps) {
  if (!allowed(m.chat, m.from, env)) return false;
  const tg = caller(env), say = (t, more = {}) => tg("sendMessage", { chat_id: m.chat.id, text: t, reply_parameters: { message_id: m.message_id, allow_sending_without_reply: true }, ...more });
  if (text === KEY.uq || /^\/uniq(@\w+)?$/i.test(text || "")) {
    await say("🪄 Пришли ссылку на ролик: Google Диск, Яндекс Диск, Dropbox или свой аккаунт TikTok. До пяти минут.\n\nПоявится панель: субтитры, тихая музыка, залипалка снизу. Каждую кнопку можно выключить.\n\nРаботает только с роликами, которые ты прислал ссылкой. Серии фермы и автопубликацию не трогает.");
    return true;
  }
  if (m.video || m.animation || /^video\//.test(m.document?.mime_type || "")) {
    await say("🪄 Уникализация работает только по ссылке. Загрузи ролик на Google или Яндекс Диск и пришли ссылку.");
    return true;
  }
  const src = source(m, deps);
  if (!src) return false;
  const tt = ttLink(text), shadow = tt?.id ? [[{ text: "🩺 Проверить на тень", callback_data: `sh:v:${tt.user}:${tt.id}` }]] : [];
  if (src.no) { await say(src.no, shadow.length ? { reply_markup: { inline_keyboard: shadow } } : {}); return true; }
  const p = uniqPanel(UNIQ_DEFAULT);
  await say(p.text, { reply_markup: { inline_keyboard: [...p.reply_markup.inline_keyboard, ...shadow] } });
  return true;
}

export async function uniqButton(cq, env, deps) {
  const tg = caller(env), pm = cq.message, [, act, st] = String(cq.data).split(":");
  const toast = (text, show_alert = false) => tg("answerCallbackQuery", { callback_query_id: cq.id, ...(text ? { text, show_alert } : {}) });
  if (!allowed(pm?.chat, cq.from, env)) return toast();
  const chat_id = pm.chat.id, edit = (body) => tg("editMessageText", { chat_id, message_id: pm.message_id, ...body });
  if (act === "farm") {                                                    // готовый ролик → карточка в «Описании» группы фермы
    // Файл берём по ссылке на Диск из подписи: больше 20 МБ Телеграм ботам не отдаёт
    const link = deps.videoLink(pm), small = pm.video && (pm.video.file_size || 0) <= 20 * 1024 * 1024;
    if (!link && !small) return toast(pm.video ? "Ролик больше 20 МБ, а на Диск он не загрузился. Нажми «Другой вариант»." : "Не вижу здесь ролика.", true);
    await toast("Отправляю в ферму");
    const ack = (await tg("sendMessage", { chat_id, text: "⏳ Отправил в ферму. Карточка с текстом и обложкой появится в «Описании» через 2–4 минуты.", reply_parameters: { message_id: pm.message_id, allow_sending_without_reply: true } }))?.result?.message_id;
    const gh = await startJob(env, "tg_video", { chat_id: Number(env.TG_CHAT_ID), message_id: pm.message_id, note: "", ...(link ? { url: link.url } : { file_id: pm.video.file_id, file_size: pm.video.file_size || 0 }), ack_id: ack ?? null, ack_chat: chat_id, album: true });
    if (!gh.ok && ack) await tg("editMessageText", { chat_id, message_id: ack, text: `❌ GitHub отказал в запуске (${gh.status}), в ферму ролик не ушёл.` });
    return;
  }
  if (!valid(st)) return toast();
  const o = read(st);
  if (act === "no") { await toast("Отменил"); return edit({ text: "✖️ Отменено. Понадобится — пришли ссылку ещё раз." }); }
  if (["s", "m", "z", "v", "k"].includes(act)) {
    const next = { ...o, ...{ s: { s: 1 - o.s }, m: { m: (o.m + 1) % MUSIC.length }, z: { z: o.z ? 0 : 1 }, v: { z: (o.z % 4) + 1 }, k: { k: 1 - o.k } }[act] };
    await toast();
    return edit(uniqPanel(write(next)));
  }
  if (act !== "go") return toast();
  const src = pm.reply_to_message && source(pm.reply_to_message, deps);
  if (!src || src.no) return toast("Сообщение со ссылкой удалено. Пришли её ещё раз.", true);
  await toast("Собираю");
  const text = `⏳ Собираю: ${what(o)}. Обычно 3–6 минут.`;
  // под готовым роликом («Другой вариант») текста нет: ответ отдельным сообщением
  const ack = pm.video ? (await tg("sendMessage", { chat_id, text, reply_parameters: { message_id: pm.reply_to_message.message_id, allow_sending_without_reply: true } }))?.result?.message_id : (await edit({ text }), pm.message_id);
  const gh = await startJob(env, "tg_uniq", { chat_id, message_id: pm.reply_to_message.message_id, ack_id: ack ?? null, opts: st, ...src });
  if (!gh.ok && ack) await tg("editMessageText", { chat_id, message_id: ack, text: `❌ GitHub отказал в запуске (${gh.status}).` });
}
