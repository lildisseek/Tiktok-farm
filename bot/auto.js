// Автопубликация: раз в день на аккаунт бот сам выкладывает следующую серию из очереди.
// Включает и выключает владелец в личке, по умолчанию выключена. За 15 минут до выхода приходит предупреждение с кнопкой «Не публиковать».
// Сама публикация — та же, что по кнопке «Опубликовать» на панели (launch в worker.js), с кнопкой «Отменить».
import { store, gate, isOwner, caller, KEY } from "./windrop.js";

const MSK = 3 * 3600e3, MIN = 60e3, WARN = 15, LATE = 180;      // LATE — на сколько минут можно опоздать, дальше ждём завтра

// Очередь: [id серии, номер карточки в «Описании», название]. from — с какого дня (МСК); null — аккаунт ещё не подключён.
// key — как в PANEL_ACC. banner — на этом аккаунте кнопкой в личке включается баннер V2.
// Серию, которую уже выложили руками или удалили, бот пропустит сам.
export const PLAN = [
  { key: "main", name: "SHM_PROJECT", at: "10:30", from: "2026-12-26", banner: true, queue: [
    ["svid_09", 205, "Свидетель 9, «Диспетчер»"], ["svid_10", 207, "Свидетель 10, «Красный зонт»"], ["svid_11", 209, "Свидетель 11, «Пять теней»"],
    ["svid_12", 211, "Свидетель 12, «Крыша»"], ["svid_13", 213, "Свидетель 13, «Пуговица»"]] },
  { key: "bit8", name: "8BitAnim", at: "11:00", from: "2026-12-26", queue: [
    ["bit8_px06", 167, "Как наушники глушат шум?"], ["bit8_px07", 169, "Почему Луна не падает?"], ["bit8_px08", 171, "Как микроволновка греет еду?"],
    ["bit8_px09", 173, "Почему кот падает на лапы?"], ["bit8_px10", 175, "Как экран чувствует палец?"], ["bit8_px11", 177, "Откуда берётся молния?"],
    ["bit8_px12", 179, "Как GPS находит тебя?"], ["bit8_px13", 181, "Почему в чипсах полпачки воздуха?"], ["bit8_px14", 183, "Как холодильник делает холод?"],
    ["bit8_px15", 185, "Что держит самолёт в небе?"]] },
  { key: "town", name: "Mogg City", at: "11:30", from: "2026-12-30", queue: [["town_e12", 119, "Соседний робот"]] },
];

const dayOf = (now) => new Date(now + MSK).toISOString().slice(0, 10);
const atMs = (day, hhmm) => Date.parse(`${day}T${hhmm}:00Z`) - MSK;
const clock = (ms) => new Date(ms + MSK).toISOString().slice(11, 16);
const conf = async (env) => ({ on: false, banner: true, ...(await store(env, "get", "auto:cfg")) });
// Автопубликацией управляют владелец и люди из AUTO_IDS (wrangler.toml); предупреждения приходят всем
const people = (env) => [String(env.OWNER_ID || ""), ...String(env.AUTO_IDS || "").split(",").map((x) => x.trim())].filter(Boolean);
const allowed = (chat, from, env) => chat?.type === "private" && people(env).includes(String(from?.id));
const claimKey = (key, day) => `auto:${key}:${day}`;

// Ручная публикация в этот аккаунт: автопубликация сегодня его не трогает
export const manualPost = (env, key, now = Date.now()) => store(env, "put", `auto:man:${key}`, { d: dayOf(now) });

// Следующая серия: { item, card }, { stuck: item }, { empty: true } или null, если GitHub не ответил
async function pick(env, p, cards) {
  for (const item of p.queue) {
    const [id, mid] = item;
    if (await store(env, "get", `auto:skip:${id}`)) continue;
    const card = await cards(mid);
    if (card === null) return null;
    if (card === undefined || card.posted) { await store(env, "put", `auto:skip:${id}`, { at: Date.now() }); continue; }
    return (await store(env, "get", `auto:fired:${id}`)) ? { stuck: item } : { item, card };
  }
  return { empty: true };
}

// Состояние кнопок панели для этой серии: баннер, субтитры, аккаунт, ИИ, реклама
export function stateFor(p, card, cfg, acc) {
  const b = card.has_banner === true ? "2" : card.has_banner === false ? (p.banner && cfg.banner ? "5" : "0") : "3";
  return b + (card.nosub_asset ? "1" : "2") + acc.findIndex((a) => a.key === p.key) + acc.find((a) => a.key === p.key).ai + (b === "0" ? "0" : "1");
}

// deps: cards() → функция «номер карточки → её данные | undefined (удалена) | null (GitHub не ответил)», launch, words, acc
export async function autoTick(now, env, deps) {
  const cfg = await conf(env);
  if (!cfg.on) return;
  const day = dayOf(now), tg = caller(env);
  let cards;
  for (const p of PLAN) {
    if (!p.from || day < p.from) continue;
    const slot = `auto:day:${p.key}`, cur = await store(env, "get", slot), t = atMs(day, p.at);
    const say = async (text, reply_markup) => {                            // хватит, если дошло хотя бы одному
      const got = await Promise.all(people(env).map((chat_id) => tg("sendMessage", { chat_id, text, ...(reply_markup ? { reply_markup } : {}) })));
      return got.find((r) => r?.result);
    };
    if (cur?.d === day) {
      if (cur.st !== "wait" || now < cur.at) continue;
      await store(env, "put", slot, { ...cur, st: "gone" });               // сначала запись, потом публикация: лучше не выложить, чем выложить дважды
      if (now > cur.at + 60 * MIN) { await say(`⚠️ ${p.name}: бот проспал ${clock(cur.at)}, сегодня не выкладываю.`); continue; }
      if ((await store(env, "get", `auto:man:${p.key}`))?.d === day) { await say(`ℹ️ ${p.name}: сегодня ты уже выложил ролик сам, второй не выкладываю.`); continue; }
      cards ||= await deps.cards(env);
      const card = await cards(cur.mid);
      if (!card || card.posted) { await say(`⚠️ ${p.name}: «${cur.title}» не выложил: ${card?.posted ? "она уже опубликована" : "карточка недоступна"}.`); continue; }
      if ((await gate(env, claimKey(p.key, day), "go")) !== "go") continue;
      await store(env, "put", `auto:fired:${cur.id}`, { d: day });
      const r = await deps.launch(env, { mid: cur.mid, title: card.title || cur.title, st: stateFor(p, card, cfg, deps.acc) });
      if (!r.ok) {
        await store(env, "del", `auto:fired:${cur.id}`);
        await say(`❌ ${p.name}: «${cur.title}» не запустилась (${r.status}). Попробую завтра, или выложи сам через 👍.`);
      }
      continue;
    }
    if (now < t - WARN * MIN || now >= t + LATE * MIN) continue;
    if ((await store(env, "get", `auto:man:${p.key}`))?.d === day) continue;
    cards ||= await deps.cards(env);
    const next = await pick(env, p, cards);
    if (!next) continue;                                                    // GitHub молчит: повтор через минуту
    if (next.empty) {
      if (await store(env, "once", `auto:empty:${p.key}:${p.queue.at(-1)[0]}`)) await say(`📭 ${p.name}: очередь автопубликации кончилась.`);
      await store(env, "put", slot, { d: day, st: "empty" });
      continue;
    }
    if (next.stuck) {
      const [id, , title] = next.stuck;
      const m = await say(`⚠️ ${p.name}: «${title}» я уже запускал, но она не отмечена как вышедшая. Посмотри в TikTok. Пока не решишь, в этот аккаунт ничего не выкладываю.`,
        { inline_keyboard: [[{ text: "🔁 Её там нет, выложить", callback_data: `au:re:${p.key}:${id}` }], [{ text: "⏭ Она вышла, дальше", callback_data: `au:sk:${p.key}:${id}` }]] });
      if (m?.result) await store(env, "put", slot, { d: day, st: "ask" });
      continue;
    }
    const [id, mid, title] = next.item, at = Math.max(t, now + WARN * MIN);
    const m = await say(`⏰ В ${clock(at)} выложу в ${p.name}: «${title}», ${deps.words(stateFor(p, next.card, cfg, deps.acc))}.`,
      { inline_keyboard: [[{ text: "✖️ Не публиковать сегодня", callback_data: `au:no:${p.key}:${day}` }]] });
    if (m?.result) await store(env, "put", slot, { d: day, at, id, mid, title, st: "wait" });
  }
}

async function menu(env, deps, now) {
  const cfg = await conf(env), day = dayOf(now), cards = await deps.cards(env), lines = [];
  for (const p of PLAN) {
    const next = await pick(env, p, cards), cur = await store(env, "get", `auto:day:${p.key}`);
    const man = (await store(env, "get", `auto:man:${p.key}`))?.d === day, busy = cur?.d === day && ["gone", "off"].includes(cur.st);
    const first = p.from > day ? p.from : man || busy || now >= atMs(day, p.at) + LATE * MIN ? dayOf(now + 86400e3) : day;
    const when = first === day ? "сегодня" : first === dayOf(now + 86400e3) ? "завтра" : first.split("-").reverse().slice(0, 2).join(".");
    lines.push(`${p.name}, ${p.at} МСК\n` + (!next ? "GitHub не ответил, открой ещё раз" : next.empty ? "очередь пуста" : next.stuck ? `ждёт решения: ${next.stuck[2]}` : `${when}: ${next.item[2]}`));
  }
  return {
    text: `🤖 Автопубликация: ${cfg.on ? "ВКЛ 🟢" : "ВЫКЛ 🔴"}\n\n${lines.join("\n\n")}\n\nОдин ролик в день на аккаунт. За ${WARN} минут до выхода напишу сюда, там же можно отменить.`,
    reply_markup: { inline_keyboard: [
      [{ text: cfg.on ? "🔴 Выключить" : "🟢 Включить", callback_data: `au:on:${cfg.on ? 0 : 1}` }],
      [{ text: `${cfg.banner ? "🟩" : "⬜️"} Баннер V2 в SHM_PROJECT: ${cfg.banner ? "ВКЛ" : "ВЫКЛ"}`, callback_data: `au:ban:${cfg.banner ? 0 : 1}` }],
    ] },
  };
}

export async function autoChat(m, text, cmd, env, deps, now = Date.now()) {
  if (!allowed(m.chat, m.from, env)) return false;
  if (!isOwner(m.chat, m.from, env) && ["/start", "/help"].includes(cmd)) {
    await caller(env)("sendMessage", { chat_id: m.chat.id, text: `Здесь управление автопубликацией в TikTok. Кнопка «${KEY.auto}» покажет расписание и выключатель. За ${WARN} минут до выхода ролика напишу сюда, там же можно отменить.`,
      reply_markup: { keyboard: [[{ text: KEY.auto }]], resize_keyboard: true, is_persistent: true } });
    return true;
  }
  if (text !== KEY.auto && cmd !== "/auto") return false;
  await caller(env)("sendMessage", { chat_id: m.chat.id, ...(await menu(env, deps, now)) });
  return true;
}

export async function autoButton(cq, env, deps, now = Date.now()) {
  const tg = caller(env), pm = cq.message, [, act, a, b] = String(cq.data).split(":");
  const toast = (text, show_alert = false) => tg("answerCallbackQuery", { callback_query_id: cq.id, ...(text ? { text, show_alert } : {}) });
  if (!allowed(pm?.chat, cq.from, env)) return toast();
  const edit = (body) => tg("editMessageText", { chat_id: pm.chat.id, message_id: pm.message_id, ...body });
  if (act === "on" || act === "ban") {
    const cfg = await conf(env), v = a === "1";
    await store(env, "put", "auto:cfg", act === "on" ? { ...cfg, on: v } : { ...cfg, banner: v });
    if (act === "on" && !v) for (const p of PLAN) if ((await store(env, "get", `auto:day:${p.key}`))?.st === "wait") await store(env, "del", `auto:day:${p.key}`);
    await toast(act === "on" ? (v ? "Включил" : "Выключил") : "Сохранил");
    return edit(await menu(env, deps, now));
  }
  const p = PLAN.find((x) => x.key === a);
  if (!p) return toast();
  if (act === "no") {
    const slot = `auto:day:${a}`, cur = await store(env, "get", slot);
    if (b !== dayOf(now) || cur?.d !== b) return toast("Это старое сообщение.");
    if ((await gate(env, claimKey(a, b), "cancel")) !== "cancel") return toast("Поздно, публикация уже запущена. Ещё можно успеть кнопкой «Отменить» в группе, под «Публикую…».", true);
    await store(env, "put", slot, { ...cur, st: "off" });
    await toast("Отменил");
    return edit({ text: `✖️ ${p.name}: «${cur.title}» сегодня не выйдет. Завтра в ${p.at} предложу её снова.` });
  }
  const item = p.queue.find((q) => q[0] === b);
  if (!item || !["re", "sk"].includes(act)) return toast();
  if ((await store(env, "get", `auto:day:${a}`))?.st !== "ask") return toast("По этой серии уже решили.");
  if (act === "re") await store(env, "del", `auto:fired:${b}`);
  else await store(env, "put", `auto:skip:${b}`, { at: now });
  await store(env, "del", `auto:day:${a}`);
  await toast("Принял");
  return edit({ text: act === "re" ? `🔁 ${p.name}: «${item[2]}» выложу ещё раз. Предупрежу за ${WARN} минут.` : `⏭ ${p.name}: «${item[2]}» пропускаю, дальше следующая.` });
}
