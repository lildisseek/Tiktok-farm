// Автопубликация: раз в день на аккаунт бот сам выкладывает следующую серию из очереди.
// Включается в личке, по умолчанию выключена. До выхода приходят предупреждения с кнопкой «Не публиковать»: сколько и за сколько минут, выбирают в настройках.
// «Полная автоматизация»: ни предупреждений, ни вопросов, бот пишет только о сбоях.
// Сама публикация — та же, что по кнопке «Опубликовать» на панели (launch в worker.js), с кнопкой «Отменить».
import { store, gate, isOwner, caller, KEY, FARM_KEYBOARD } from "./windrop.js";

const MSK = 3 * 3600e3, MIN = 60e3, LATE = 180;      // LATE — на сколько минут можно опоздать, дальше ждём завтра
const HUNG = 20;                                     // запуск молчит столько минут (предел воркфлоу — 12): считаем, что он завис
const AGAIN = 15, TRIES = 3;                         // сбой до отправки ролика: ещё раз через AGAIN минут, всего не больше TRIES попыток в день

// Очередь: [id серии, номер карточки в «Описании», название]. from — с какого дня (МСК); null — аккаунт ещё не подключён.
// key — как в PANEL_ACC. banner — баннер V2 по умолчанию (true/false), переключается в настройках. Нет поля — баннер на этот канал не ставим:
// «В этом городе» сделан в стиле Roblox, его смотрят дети, рекламе кейсов там не место.
// Серию, которую уже выложили руками или удалили, бот пропустит сам.
export const PLAN = [
  { key: "main", name: "SHM_PROJECT", at: "10:30", from: "2026-12-26", banner: true, queue: [
    ["svid_09", 205, "Свидетель 9, «Диспетчер»"], ["svid_10", 207, "Свидетель 10, «Красный зонт»"], ["svid_11", 209, "Свидетель 11, «Пять теней»"],
    ["svid_12", 211, "Свидетель 12, «Крыша»"], ["svid_13", 213, "Свидетель 13, «Пуговица»"]] },
  { key: "bit8", name: "8BitAnim", at: "11:00", from: "2026-12-26", banner: false, queue: [
    ["bit8_px06", 167, "Как наушники глушат шум?"], ["bit8_px07", 169, "Почему Луна не падает?"], ["bit8_px08", 171, "Как микроволновка греет еду?"],
    ["bit8_px09", 173, "Почему кот падает на лапы?"], ["bit8_px10", 175, "Как экран чувствует палец?"], ["bit8_px11", 177, "Откуда берётся молния?"],
    ["bit8_px12", 179, "Как GPS находит тебя?"], ["bit8_px13", 181, "Почему в чипсах полпачки воздуха?"], ["bit8_px14", 183, "Как холодильник делает холод?"],
    ["bit8_px15", 185, "Что держит самолёт в небе?"]] },
  { key: "town", name: "Mogg City", at: "11:30", from: "2026-12-30", queue: [["town_e12", 119, "Соседний робот"]] },
];

const dayOf = (now) => new Date(now + MSK).toISOString().slice(0, 10);
const atMs = (day, hhmm) => Date.parse(`${day}T${hhmm}:00Z`) - MSK;
const clock = (ms) => new Date(ms + MSK).toISOString().slice(11, 16);
const LEAD = [5, 15, 30, 60, 120], TIMES = [1, 2, 3];                    // за сколько минут предупреждать и сколько раз
async function conf(env) {
  const { banner, ...c } = (await store(env, "get", "auto:cfg")) || {};     // banner — переключатель SHM_PROJECT до появления настроек по каналам
  const ban = Object.fromEntries(PLAN.filter((p) => "banner" in p).map((p) => [p.key, p.banner]));
  return { on: false, full: false, warn: true, lead: 15, times: 1, chk: true, ai: {}, ...c, ban: { ...ban, ...(banner === false ? { main: false } : {}), ...c.ban } };
}
const warns = (cfg) => cfg.warn && !cfg.full;
export const checksOn = async (env) => (await conf(env)).chk;             // проверять ли посты на тень (bot/shadow.js)
const mins = (n) => (n < 60 ? `${n} мин` : `${n / 60} ч`);
// Сколько предупреждений уже должно было уйти: они делят время до выхода поровну (15 минут, 3 раза → за 15, 10 и 5)
const dueWarns = (cfg, at, now) => Array.from({ length: cfg.times }, (_, i) => at - (cfg.lead * MIN * (cfg.times - i)) / cfg.times).filter((x) => now >= x).length;
// Автопубликацией управляют владелец и люди из AUTO_IDS (wrangler.toml); предупреждения приходят всем
export const people = (env) => [String(env.OWNER_ID || ""), ...String(env.AUTO_IDS || "").split(",").map((x) => x.trim())].filter(Boolean);
export const allowed = (chat, from, env) => chat?.type === "private" && people(env).includes(String(from?.id));
// Кому бот пишет сам: людям из AUTO_IDS (сейчас это рабочий аккаунт владельца, решение от 26.12), а если список пуст — OWNER_ID
export const notify = (env) => { const x = people(env).slice(1); return x.length ? x : people(env); };
const claimKey = (key, day) => `auto:${key}:${day}`;

// Ручная публикация в этот аккаунт: автопубликация сегодня его не трогает
export const manualPost = (env, key, now = Date.now()) => store(env, "put", `auto:man:${key}`, { d: dayOf(now) });

// Следующая серия: { item, card }, { stuck: item }, { empty: true } или null, если узнать не вышло.
// strict — выбор для публикации: только свежие данные, а пропавшую карточку проверяем дважды, с перерывом в три минуты:
// когда карточку обновляют, её файл на секунду исчезает, и без этого серии вышли бы не по порядку.
async function pick(env, p, cards, strict = 0) {
  for (const item of p.queue) {
    const [id, mid] = item, gone = `auto:gone:${id}`;
    if (await store(env, "get", `auto:skip:${id}`)) continue;
    const card = await cards(mid);
    if (card === null || (strict && cards.old)) return null;
    if (card === undefined) {
      const g = strict && (await store(env, "get", gone));
      if (strict && !g) await store(env, "put", gone, { at: strict });
      if (strict && !(g && strict - g.at >= 3 * MIN)) return null;
      continue;
    }
    if (strict) await store(env, "del", gone);
    if (card.posted) { await store(env, "put", `auto:skip:${id}`, { at: Date.now() }); continue; }
    return (await store(env, "get", `auto:fired:${id}`)) ? { stuck: item } : { item, card };
  }
  return { empty: true };
}

// Пометка «создано ИИ» по каналам: выбор в настройках, а пока его нет — как у аккаунта на панели
const aiOf = (p, cfg, acc) => (cfg.ai?.[p.key] ?? acc.find((a) => a.key === p.key)?.ai === "1" ? "1" : "0");
// Состояние кнопок панели для этой серии: баннер, субтитры, аккаунт, ИИ, реклама
export function stateFor(p, card, cfg, acc) {
  const b = card.has_banner === true ? "2" : card.has_banner === false ? ("banner" in p && cfg.ban[p.key] ? "5" : "0") : "3";
  return b + (card.nosub_asset ? "1" : "2") + acc.findIndex((a) => a.key === p.key) + aiOf(p, cfg, acc) + (b === "0" ? "0" : "1");
}

// deps: cards(env) → функция «номер карточки → её данные | undefined (удалена) | null (узнать не вышло)» (cardReader в github.js), launch, words, acc
export async function autoTick(now, env, deps) {
  const cfg = await conf(env);
  if (!cfg.on) return;
  const day = dayOf(now), tg = caller(env);
  let cards;
  for (const p of PLAN) {
    if (!p.from || day < p.from) continue;
    const slot = `auto:day:${p.key}`, cur = await store(env, "get", slot), t = atMs(day, p.at);
    const say = async (text, reply_markup) => {                            // хватит, если дошло хотя бы одному
      const got = await Promise.all(notify(env).map((chat_id) => tg("sendMessage", { chat_id, text, ...(reply_markup ? { reply_markup } : {}) })));
      return got.find((r) => r?.result);
    };
    const warn = (at, title, card) => say(`⏰ В ${clock(at)} выложу в ${p.name}: «${title}», ${deps.words(stateFor(p, card, cfg, deps.acc))}.`,
      { inline_keyboard: [[{ text: "✖️ Не публиковать сегодня", callback_data: `au:no:${p.key}:${day}` }]] });
    if (cur?.d === day) {
      if (cur.st === "gone") await hung(env, p, cur, now, cfg, tg);
      if (cur.st !== "wait") continue;
      if (now < cur.at) {
        const k = warns(cfg) ? dueWarns(cfg, cur.at, now) : 0;
        if (k <= (cur.sent || 0)) continue;
        if ((await warn(cur.at, cur.title, cur.card || {}))?.result) await store(env, "put", slot, { ...cur, sent: k });
        continue;
      }
      await store(env, "put", slot, { ...cur, st: "gone" });               // сначала запись, потом публикация: лучше не выложить, чем выложить дважды
      if (now > cur.at + 60 * MIN) {
        await say(cur.err ? `❌ ${p.name}: «${cur.title}» сегодня не вышла, за час так и не запустилась (${cur.err}). Завтра в ${p.at} попробую снова.` : `⚠️ ${p.name}: бот проспал ${clock(cur.at)}, сегодня не выкладываю.`);
        continue;
      }
      if ((await store(env, "get", `auto:man:${p.key}`))?.d === day) { await say(`ℹ️ ${p.name}: сегодня ты уже выложил ролик сам, второй не выкладываю.`); continue; }
      cards ||= deps.cards(env);
      const fresh = await cards(cur.mid);
      if (fresh === undefined && !cur.miss) { await store(env, "put", slot, { ...cur, miss: 1 }); continue; }      // файл карточки могли обновлять: проверим через минуту
      if (fresh === undefined || fresh?.posted) { await say(`⚠️ ${p.name}: «${cur.title}» не выложил: ${fresh ? "она уже опубликована" : "карточку удалили"}.`); continue; }
      const card = fresh || cur.card || {};                                       // GitHub молчит: хватает того, что узнали заранее
      if ((await gate(env, claimKey(p.key, day), "go")) !== "go") continue;
      await store(env, "put", `auto:fired:${cur.id}`, { d: day });
      const r = await deps.launch(env, { mid: cur.mid, title: card.title || cur.title, st: stateFor(p, card, cfg, deps.acc), ack: cur.ack });
      if (r.ok) { await store(env, "put", slot, { ...cur, st: "gone", ack: r.ack, went: now }); continue; }
      await store(env, "del", `auto:fired:${cur.id}`);                      // точно не ушло: пробуем раз в минуту, пока не пройдёт час
      await store(env, "put", slot, { ...cur, ack: r.ack ?? cur.ack, err: r.status });
      continue;
    }
    if (now < t - Math.max(15, warns(cfg) ? cfg.lead : 0) * MIN || now >= t + LATE * MIN) continue;
    if ((await store(env, "get", `auto:man:${p.key}`))?.d === day) continue;
    cards ||= deps.cards(env);
    let next = await pick(env, p, cards, now);
    if (next?.stuck && cfg.full) {                                          // спрашивать нельзя, выкладывать второй раз опасно: идём дальше
      const [id, , title] = next.stuck;
      await store(env, "put", `auto:skip:${id}`, { at: now });
      await say(`ℹ️ ${p.name}: «${title}» запускал, но она не отмечена как вышедшая. Повторять не стал, беру следующую. Если её нет в TikTok, выложи сам через 👍.`);
      next = await pick(env, p, cards, now);
    }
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
    const [id, mid, title] = next.item, w = warns(cfg);
    const at = w ? Math.max(t, now + Math.min(cfg.lead, 15) * MIN) : now > t ? now + 5 * MIN : t;      // включили поздно — всё равно есть время передумать
    if (w && !(await warn(at, title, next.card))?.result) continue;
    const card = { title: next.card.title, has_banner: next.card.has_banner, nosub_asset: Boolean(next.card.nosub_asset) };
    await store(env, "put", slot, { d: day, at, id, mid, title, card, st: "wait", sent: w ? dueWarns(cfg, at, now) : 0 });
  }
}

// Запуск ушёл, а до отправки ролика так и не дошёл (раннер завис, задание отменили). Занимаем место публикации первыми:
// опоздавший запуск увидит отмену и не выложит, поэтому повтор безопасен. Место уже занято — ролик ушёл или его отменил человек, не трогаем.
async function hung(env, p, cur, now, cfg, tg) {
  if (!cfg.on || !cur.ack || cur.seen || now < (cur.went || cur.at) + HUNG * MIN) return;
  const slot = `auto:day:${p.key}`, chat_id = Number(env.TG_CHAT_ID), tries = cur.tries || 1;
  if ((await gate(env, `${chat_id}:${cur.ack}`, "peek")) || (await gate(env, `${chat_id}:${cur.ack}`, "cancel")) !== "cancel") return store(env, "put", slot, { ...cur, seen: 1 });
  const more = tries < TRIES && dayOf(now + MIN) === cur.d;
  await tg("editMessageText", { chat_id, message_id: cur.ack, text: `🔁 «${cur.title}»: запуск на GitHub завис, ролик не ушёл. ${more ? "Запускаю ещё раз сам." : "Попытки на сегодня кончились, завтра попробую снова."}` });
  await store(env, "del", `auto:fired:${cur.id}`);
  await store(env, "put", slot, more ? { ...cur, st: "wait", at: now, ack: null, err: null, went: null, tries: tries + 1, sent: 99 } : { ...cur, seen: 1 });
}
// Ролик вышел: запоминаем сами, чтобы завтра не переспрашивать, если отметка в черновиках не сохранилась
export async function autoDone(env, ack) {
  for (const p of PLAN) {
    const cur = await store(env, "get", `auto:day:${p.key}`);
    if (ack && cur?.ack === ack) await store(env, "put", `auto:skip:${cur.id}`, { at: Date.now() });
  }
}
// Публикация сорвалась до отправки ролика (scripts/voice_post.py → /gate, act: fail). Если её запускал таймер, ставим повтор.
// Ответ: «ЧЧ:ММ», когда повторим, или null
export async function autoFail(env, ack, now = Date.now()) {
  const day = dayOf(now);
  for (const p of PLAN) {
    const slot = `auto:day:${p.key}`, cur = await store(env, "get", slot);
    if (cur?.d !== day || cur.st !== "gone" || cur.ack !== ack || !ack) continue;
    if (!(await conf(env)).on || (cur.tries || 1) >= TRIES || dayOf(now + AGAIN * MIN) !== day) return null;
    const at = now + AGAIN * MIN;
    await store(env, "del", `auto:fired:${cur.id}`);
    await store(env, "put", slot, { ...cur, st: "wait", at, ack: null, err: null, tries: (cur.tries || 1) + 1, sent: 99 });
    return clock(at);
  }
  return null;
}

const how = (cfg) => (cfg.full ? "Полная автоматизация: перед выходом ничего не спрашиваю и не пишу." : !cfg.warn ? "Предупреждения выключены."
  : `Предупрежу за ${mins(cfg.lead)}${cfg.times > 1 ? `, всего ${cfg.times} раза` : ""}, там же можно отменить.`);
function settings(cfg, acc) {
  const onoff = (v) => (v ? "ВКЛ" : "ВЫКЛ"), pick1 = (act, xs, cur, name) => xs.map((x) => ({ text: (x === cur ? "✅ " : "") + name(x), callback_data: `au:${act}:${x}` }));
  return {
    text: `⚙️ Настройки автопубликации\n\n${how(cfg)}\n\n` + (cfg.full ? "О сбоях всё равно напишу. Остановить ролик можно кнопкой «Отменить» в группе, пока он не ушёл."
      : cfg.warn ? "Первый ряд с галочкой: за сколько до выхода. Второй: сколько раз. Несколько предупреждений делят это время поровну." : "Ролики выходят по расписанию молча. Если серия не вышла, на другой день спрошу, что с ней делать.")
      + (cfg.chk ? "\n\n🩺 Каждый пост проверяю на тень через час и через четыре. Пишу, только если она есть." : ""),
    reply_markup: { inline_keyboard: [
      [{ text: `${cfg.full ? "🟢" : "⬜️"} Полная автоматизация: ${onoff(cfg.full)}`, callback_data: `au:full:${cfg.full ? 0 : 1}` }],
      ...(cfg.full ? [] : [[{ text: `${cfg.warn ? "🔔" : "🔕"} Предупреждения: ${onoff(cfg.warn)}`, callback_data: `au:warn:${cfg.warn ? 0 : 1}` }]]),
      ...(warns(cfg) ? [pick1("lead", LEAD, cfg.lead, mins), pick1("times", TIMES, cfg.times, (x) => (x === 1 ? "1 раз" : `${x} раза`))] : []),
      ...PLAN.filter((p) => "banner" in p).map((p) => [{ text: `${cfg.ban[p.key] ? "🟩" : "⬜️"} Баннер V2, ${p.name}: ${onoff(cfg.ban[p.key])}`, callback_data: `au:ban:${p.key}:${cfg.ban[p.key] ? 0 : 1}` }]),
      ...PLAN.map((p) => [p, aiOf(p, cfg, acc) === "1"]).map(([p, on]) => [{ text: `${on ? "🤖" : "⬜️"} Пометка ИИ, ${p.name}: ${onoff(on)}`, callback_data: `au:ai:${p.key}:${on ? 0 : 1}` }]),
      [{ text: `${cfg.chk ? "🩺" : "⬜️"} Проверка на тень: ${onoff(cfg.chk)}`, callback_data: `au:chk:${cfg.chk ? 0 : 1}` }],
      [{ text: "‹ Назад", callback_data: "au:back" }],
    ] },
  };
}

// old: true — GitHub не ответил и меню собрано по копиям; такое сообщение бот обновит сам (autoHeal)
export async function menu(env, deps, now = Date.now()) {
  const cfg = await conf(env), day = dayOf(now), cards = deps.cards(env), lines = [];
  let old = false;
  for (const p of PLAN) {
    let next = await pick(env, p, cards);
    if (!next || cards.old) old = true;
    if (!next) for (const q of p.queue) if (!next && !(await store(env, "get", `auto:skip:${q[0]}`))) next = { item: q };      // и копии нет: показываем по плану
    next ||= { empty: true };
    const cur = await store(env, "get", `auto:day:${p.key}`);
    const man = (await store(env, "get", `auto:man:${p.key}`))?.d === day, busy = cur?.d === day && ["gone", "off"].includes(cur.st);
    const first = p.from > day ? p.from : man || busy || now >= atMs(day, p.at) + LATE * MIN ? dayOf(now + 86400e3) : day;
    const when = first === day ? "сегодня" : first === dayOf(now + 86400e3) ? "завтра" : first.split("-").reverse().slice(0, 2).join(".");
    lines.push(`${p.name}, ${p.at} МСК\n` + (next.empty ? "очередь пуста" : next.stuck ? `ждёт решения: ${next.stuck[2]}` : `${when}: ${next.item[2]}`));
  }
  return {
    old,
    text: `🤖 Автопубликация: ${cfg.on ? "ВКЛ 🟢" : "ВЫКЛ 🔴"}\n\n${lines.join("\n\n")}\n\nОдин ролик в день на аккаунт. ${how(cfg)}\n\n`
      + (old ? `🔄 GitHub сейчас молчит, показываю последние данные. Обновлю сам, как ответит.` : `🔄 Проверено в ${clock(now)}`),
    reply_markup: { inline_keyboard: [
      [{ text: cfg.on ? "🔴 Выключить" : "🟢 Включить", callback_data: `au:on:${cfg.on ? 0 : 1}` }],
      [{ text: "⚙️ Настройки", callback_data: "au:set" }, { text: "🔄 Обновить", callback_data: "au:ref" }],
    ] },
  };
}
const healKey = (chat, mid) => `heal:${chat}:${mid}`;
// Показать меню: новым сообщением или на месте прежнего. Собрано по копиям — запоминаем, где оно висит
async function showMenu(env, deps, now, chat_id, message_id) {
  const { old, ...body } = await menu(env, deps, now);
  const r = await caller(env)(message_id ? "editMessageText" : "sendMessage", { chat_id, ...(message_id ? { message_id } : {}), ...body });
  const mid = message_id || r?.result?.message_id;
  if (old && mid) await store(env, "put", healKey(chat_id, mid), { chat_id, mid, at: now });
  return old;
}
// Раз в минуту: GitHub ожил — обновить меню, которые показали по старым данным
export async function autoHeal(env, deps, now = Date.now()) {
  const list = Object.entries((await store(env, "list", "heal:")) || {});
  if (!list.length) return;
  const { old, ...body } = await menu(env, deps, now);
  for (const [key, v] of list) {
    if (old && now - v.at < 6 * 60 * MIN) continue;
    if (!old) await caller(env)("editMessageText", { chat_id: v.chat_id, message_id: v.mid, ...body });
    await store(env, "del", key);
  }
}

export async function autoChat(m, text, cmd, env, deps, now = Date.now()) {
  if (!allowed(m.chat, m.from, env)) return false;
  if (!isOwner(m.chat, m.from, env) && ["/start", "/help"].includes(cmd)) {
    await caller(env)("sendMessage", { chat_id: m.chat.id, text: `«${KEY.sh}»: проверка аккаунтов и роликов. «${KEY.uq}»: пришли ссылку на ролик. «${KEY.auto}»: расписание, выключатель и настройки. «${KEY.tt}»: таблица по каналам и роликам.`,
      reply_markup: FARM_KEYBOARD });
    return true;
  }
  if (text === KEY.tt) {
    const tg = caller(env), ack = (await tg("sendMessage", { chat_id: m.chat.id, text: "⏳ Собираю статистику, 1–2 минуты…" }))?.result?.message_id ?? null;
    const gh = await deps.stats(env, m.chat.id, ack).catch(() => ({ ok: false, status: "сеть" }));
    if (!gh.ok) await tg("sendMessage", { chat_id: m.chat.id, text: `❌ GitHub отказал в запуске (${gh.status}).` });
    return true;
  }
  if (text !== KEY.auto && cmd !== "/auto") return false;
  await showMenu(env, deps, now, m.chat.id);
  return true;
}

export async function autoButton(cq, env, deps, now = Date.now()) {
  const tg = caller(env), pm = cq.message, [, act, a, b] = String(cq.data).split(":");
  const toast = (text, show_alert = false) => tg("answerCallbackQuery", { callback_query_id: cq.id, ...(text ? { text, show_alert } : {}) });
  if (!allowed(pm?.chat, cq.from, env)) return toast();
  const edit = (body) => tg("editMessageText", { chat_id: pm.chat.id, message_id: pm.message_id, ...body });
  const show = () => showMenu(env, deps, now, pm.chat.id, pm.message_id);
  await store(env, "del", healKey(pm.chat.id, pm.message_id));              // сообщение сейчас сменится: старую пометку «обновить» убираем
  if (act === "set") { await toast(); return edit(settings(await conf(env), deps.acc)); }
  if (act === "back") { await toast(); return show(); }
  if (act === "ref") return toast((await show()) ? "GitHub пока молчит. Обновлю сам, как ответит." : "Обновил");
  if (["on", "full", "warn", "lead", "times", "ban", "chk", "ai"].includes(act)) {
    const cfg = await conf(env), n = Number(a);
    if (act === "ban" ? !(a in cfg.ban) : act === "ai" ? !PLAN.some((p) => p.key === a) || !["0", "1"].includes(b) : act === "lead" ? !LEAD.includes(n) : act === "times" ? !TIMES.includes(n) : !["0", "1"].includes(a)) return toast("Это старое меню, открой заново.");
    const next = { ...cfg, ...(act === "ai" ? { ai: { ...cfg.ai, [a]: b === "1" } } : act === "ban" ? { ban: { ...cfg.ban, [a]: b === "1" } } : { [act]: act === "lead" || act === "times" ? n : a === "1" }) };
    await store(env, "put", "auto:cfg", next);
    if (act === "on" && !next.on) for (const p of PLAN) if ((await store(env, "get", `auto:day:${p.key}`))?.st === "wait") await store(env, "del", `auto:day:${p.key}`);
    await toast(act === "on" ? (next.on ? "Включил" : "Выключил") : "Сохранил");
    return act === "on" ? show() : edit(settings(next, deps.acc));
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
  return edit({ text: act === "re" ? `🔁 ${p.name}: «${item[2]}» выложу ещё раз, в ближайшее окно по расписанию.` : `⏭ ${p.name}: «${item[2]}» пропускаю, дальше следующая.` });
}
