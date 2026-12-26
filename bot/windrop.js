// Канал WinDrop: личка владельца, слежка за сайтом, расписание, хранилище.
// Тексты и картинки делает GitHub Actions: событие tg_make → .github/workflows/tg-make.yml → scripts/channel_make.py.
import { ghFetch, ghHeaders, startJob } from "./github.js";
const SITE = "https://windrop.pro";
const UA = { headers: { "user-agent": "windrop-farm" } };
const MSK = 3 * 3600e3, MIN = 60e3, DAY = 86400e3;

export const KEY = {
  on: "🟢 Включить пересылку", off: "🔴 Отключить пересылку", stat: "📊 Статус", lim: "⚙️ Пороги",
  calc: "🧮 Калькулятор", pay: "💸 Выплата", promo: "🎟 Промокод", raf: "🎁 Розыгрыш",
  auto: "🤖 Автопубликация", tt: "📈 Статистика TikTok", uq: "🪄 Уникализация", sh: "🩺 Тень и прогноз",
};
const KEYBOARD = {
  keyboard: [[KEY.sh, KEY.uq], [KEY.auto, KEY.tt], [KEY.calc, KEY.pay], [KEY.promo, KEY.raf], [KEY.stat, KEY.lim], [KEY.on, KEY.off]].map((r) => r.map((text) => ({ text }))),
  resize_keyboard: true, is_persistent: true,
};

// Телеграм показывает новые кнопки только вместе с новым сообщением. Меню поменялось — бот обновляет его в личке владельца сам, раз в минуту сверяясь с хранилищем
export async function freshKeyboard(env) {
  const now = KEYBOARD.keyboard.flat().map((b) => b.text), old = await store(env, "get", "kb");
  if (!env.OWNER_ID || (old && old.join() === now.join())) return;
  const add = old ? now.filter((x) => !old.includes(x)) : [KEY.uq, KEY.sh];
  const r = await caller(env)("sendMessage", { chat_id: env.OWNER_ID, text: add.length ? `🆕 Новые кнопки в меню: ${add.join(" и ")}` : `Меню обновлено. Сверху «${KEY.sh}» и «${KEY.uq}». То же командами: /shadow и /uniq.`, reply_markup: KEYBOARD });
  await caller(env)("setMyCommands", { scope: { type: "chat", chat_id: env.OWNER_ID }, commands: [["shadow", "тень и прогноз"], ["uniq", "уникализация по ссылке"], ["auto", "автопубликация"], ["start", "показать меню"]].map(([command, description]) => ({ command, description })) });
  if (r?.result) await store(env, "put", "kb", now);
}

// ── Хранилище (Durable Object): пороги, счётчики по часам, данные постов.
// Репозиторий публичный, поэтому промокоды и посты лежат здесь, а не в файлах.
export class Store {
  constructor(state) { this.s = state.storage; }
  async fetch(req) {
    const { op, key, value } = await req.json();
    const run = {
      get: () => this.s.get(key), put: () => this.s.put(key, value), del: () => this.s.delete(key),
      once: () => this.once(key), claim: () => this.claim(key, value), tick: () => this.tick(value), stats: () => this.stats(value),
      list: async () => Object.fromEntries(await this.s.list({ prefix: key, limit: 100 })), log: () => this.log(key, value),
    }[op];
    return Response.json((await run()) ?? null);
  }
  // Журнал: последние 40 записей
  async log(key, v) { await this.s.put(key, [...((await this.s.get(key)) || []), v].slice(-40)); return true; }
  // true — первый раз; повтор с тем же именем вернёт false
  async once(key) {
    if (await this.s.get(`once:${key}`)) return false;
    await this.s.put(`once:${key}`, { at: Date.now() });
    return true;
  }
  // Сообщение «Публикую…» занимает тот, кто успел первым: кнопка «Отменить» (cancel) или сама публикация (go).
  // Возвращает, чьё оно. По одному за раз, поэтому при одновременном нажатии ответ у обоих одинаковый.
  claim(key, v) {
    const run = async () => {
      const cur = await this.s.get(`gate:${key}`);
      if (!cur) await this.s.put(`gate:${key}`, { v, at: Date.now() });
      return cur ? cur.v : v;
    };
    return (this.turn = (this.turn || Promise.resolve()).then(run, run));
  }
  async tick({ t, ok, ...add }) {
    const h = `h:${Math.floor(t / 3600e3)}`, c = (await this.s.get(h)) || { at: t };
    for (const k in add) c[k] = (c[k] || 0) + add[k];
    await this.s.put(h, c);
    if (ok) await this.s.put("beat", t);
    if (!(await this.s.get("since"))) await this.s.put("since", t);
    if (t - ((await this.s.get("swept")) || 0) < DAY) return;
    await this.s.put("swept", t);
    for (const prefix of ["h:", "once:", "post:", "gate:", "card:"]) {
      for (const [k, v] of await this.s.list({ prefix })) if (t - (v?.at || 0) > 14 * DAY) await this.s.delete(k);
    }
  }
  async stats(t) {
    const sum = { n: 0, real: 0, hr: 0, hb: 0 }, from = Math.floor(t / 3600e3) - 24;
    for (const [k, c] of await this.s.list({ prefix: "h:" })) if (+k.slice(2) > from) for (const f in sum) sum[f] += c[f] || 0;
    return { ...sum, beat: await this.s.get("beat"), since: await this.s.get("since"), last: await this.s.get("last"), known: ((await this.s.get("seen")) || []).length };
  }
}
export const store = async (env, op, key, value) =>
  (await env.STORE.get(env.STORE.idFromName("main")).fetch("https://store/", { method: "POST", body: JSON.stringify({ op, key, value }) })).json();

// Отмена публикации: key — «чат:сообщение», act — peek (посмотреть), go (публикую), cancel (отменяю). Ответ: go, cancel или null
export const gate = async (env, key, act) => (act === "peek" ? (await store(env, "get", `gate:${key}`))?.v ?? null : store(env, "claim", key, act));

// ── Настройки. bot: 0 — демо-посты выключены
export const LIMITS = { real: 25, bot: 50 };
const CHOICE = { real: [10, 25, 50, 100], bot: [25, 50, 100, 0] };
const settings = async (env) => ({ ...LIMITS, ...(await store(env, "get", "cfg")) });

// ── GitHub: включена ли пересылка (channel/state.json) и запуск задач
const stateUrl = (env) => `https://api.github.com/repos/${env.GH_REPO}/contents/channel/state.json`;
async function readForward(env) {
  const r = await ghFetch(env, stateUrl(env), { headers: ghHeaders(env) });
  if (r?.status === 404) return { on: false, sha: null };
  if (!r?.ok) return null;
  const j = await r.json();
  try { return { on: JSON.parse(atob(String(j.content || "").replace(/\n/g, ""))).on === true, sha: j.sha }; } catch { return { on: false, sha: j.sha }; }
}
async function writeForward(env, on) {
  for (let i = 0; i < 3; i++) { // 409 — файл успели поменять, перечитываем
    const cur = await readForward(env);
    if (!cur) return false;
    if (cur.on === on && cur.sha) return true;
    const r = await ghFetch(env, stateUrl(env), {
      method: "PUT", headers: ghHeaders(env),
      body: JSON.stringify({ message: `bot: пересылка постов ${on ? "включена" : "отключена"}`, content: btoa(JSON.stringify({ on }) + "\n"), ...(cur.sha ? { sha: cur.sha } : {}) }),
    });
    if (r?.ok) return true;
    if (r?.status !== 409) return false;
  }
  return false;
}
// Новый пост: данные — в хранилище (нужны кнопкам «Другой текст» и «Сторис») и в задачу
async function make(env, spec, pid = Date.now().toString(36) + Math.random().toString(36).slice(2, 5)) {
  await store(env, "put", `post:${pid}`, { ...spec, at: Date.now() });
  return startJob(env, "tg_make", { act: "new", pid, spec });
}

// ── Разбор сообщений
const NUM = String.raw`\d{1,3}(?: \d{3})+(?!\d)|\d+(?:[.,]\d+)?`;
const toNum = (x, k) => Math.round(parseFloat(x.replace(/ /g, "").replace(",", ".")) * (k ? 1000 : 1));
// «выплата @ник 817 ₽ 9400 просмотров», «@ник 817 9400», строка из панели выплат
export function parsePay(text) {
  const s = String(text).replace(/\s+/g, " ");
  const nick = s.match(/@[\w.]{2,24}/)?.[0];
  let rub, views, rest = s.replace(/^\s*выплат\S*/i, " ").replace(/@[\w.]+/g, " ").replace(/№\s*\d+/g, " ").replace(/\d{1,2}:\d{2}/g, " ");
  rest = rest.replace(new RegExp(`(${NUM})\\s*(?:₽|руб[а-я]*|р(?![а-яё]))`, "i"), (_, x) => { rub = toNum(x); return " | "; });
  rest = rest.replace(new RegExp(`(${NUM})\\s*(к|k|тыс\\.?)?\\s*(?:просм\\S*|views?)`, "i"), (_, x, k) => { views = toNum(x, k); return " | "; });
  const left = [...rest.matchAll(new RegExp(`(${NUM})\\s*(к|k|тыс)?(?![а-яёa-z])`, "gi"))].map(([, x, k]) => toNum(x, k));
  rub ??= left.shift();
  views ??= left.shift();
  return nick && rub > 0 && rub <= 5e6 && views > 0 && views <= 1e9 ? { t: "pay", nick, rub, views } : null;
}
// Сводка за неделю: «60 891 ₽ 627 000 просмотров». loose — ответ на напоминание, тогда хватит и двух чисел: «60 891, 627 000»
export function parseSum(text, loose = false) {
  let s = String(text).replace(/[\n;/|]+|,\s/g, " | ").replace(/\s+/g, " "), rub, views;
  if (/@|^\s*(?:выплата(?![а-яё])|промо)/i.test(s)) return null; // это выплата одному автору или промокод
  s = s.replace(new RegExp(`(${NUM})\\s*(к|k|тыс\\.?|млн\\.?)?\\s*(?:₽|руб[а-я]*|р(?![а-яё]))`, "i"), (_, x, k) => { rub = big(x, k); return " | "; });
  s = s.replace(new RegExp(`(${NUM})\\s*(к|k|тыс\\.?|млн\\.?)?\\s*(?:просм\\S*|views?)`, "i"), (_, x, k) => { views = big(x, k); return " | "; });
  if (loose) {
    const left = [...s.matchAll(new RegExp(`(${NUM})\\s*(к|k|тыс|млн)?(?![а-яёa-z])`, "gi"))].map(([, x, k]) => big(x, k));
    rub ??= left.shift();
    views ??= left.shift();
  }
  return rub > 0 && rub <= 1e9 && views > 0 && views <= 1e11 ? { t: "sum", rub, views } : null;
}
const big = (x, k = "") => Math.round(parseFloat(x.replace(/ /g, "").replace(",", ".")) * (/^млн/i.test(k) ? 1e6 : k ? 1e3 : 1));
// «промокод NY2027 50 ₽ на баланс, до 2 января, первым 100»
export function parsePromo(text) {
  const s = String(text).replace(/^\s*промо[а-я]*\s*:?\s*/i, "").trim();
  const [, code, rest] = s.match(/^([A-Za-zА-Яа-яЁё0-9_-]{3,24})[\s,:—-]+([\s\S]+)$/) || [];
  const [what, ...cond] = (rest || "").split(/[,;\n]+/).map((x) => x.replace(/\s+/g, " ").trim()).filter(Boolean);
  return code && what && what.length <= 40 ? { t: "promo", code, what, cond: cond.slice(0, 3).map((x) => x.slice(0, 60)) } : null;
}

// ── Калькулятор выплат: просмотры сообщением → кнопка категории → сумма.
// Расценки владельца (24.12.2026), $ за 1000 просмотров. key уходит в кнопки, у существующих категорий его не менять.
// btn — короткое имя для кнопки: вместе с суммами до 36 знаков, длиннее на телефоне обрежется.
export const RATES = [
  { key: "game", name: "Геймплей в WinDrop", btn: "Геймплей WinDrop", usd: 3.5 },
  { key: "gift", name: "Подарки Telegram", usd: 1 },
  { key: "chat", name: "Переписки", usd: 1 },
  { key: "cs2", name: "CS2", usd: 1 },
  { key: "ai", name: "ИИ-ролики", usd: 0.6 },
  { key: "strm", name: "Нарезки стримеров", usd: 0.3 },
  { key: "film", name: "Нарезки фильмов и сериалов", btn: "Фильмы и сериалы", usd: 0.2 },
];
const MIN_VIEWS = 6000; // порог из условий выплат
// «9400», «9 400», «9.4к», «1,2 млн», «9400 просмотров» → число; 0 — похоже на число, но непонятно; null — не про просмотры
export function parseViews(text) {
  const [, num, unit] = String(text).trim().match(/^(?:просм\S*\s+)?(\d[\d\s.,]*?)\s*(к|k|тыс\.?|м|m|млн\.?)?\s*(?:просм\S*|views?)?$/i) || [];
  if (!num) return null;
  const s = num.replace(/\s+/g, " "), k = !unit ? 1 : /^[кkт]/i.test(unit) ? 1e3 : 1e6;
  const n = unit
    ? /^\d+(?:[.,]\d+)?$/.test(s) ? Math.round(parseFloat(s.replace(",", ".")) * k) : 0
    : /^\d+$|^\d{1,3}(?:([ .,])\d{3})(?:\1\d{3})*$/.test(s) ? Number(s.replace(/\D/g, "")) : 0;
  return n <= 1e9 ? n : 0;
}
// Скидки из условий выплат. Включены обе — перемножаются (0.5 × 0.7 = 0.35), как в ТЗ. Маска off в кнопках: 1 — Shorts, 2 — по частям
const CUTS = [{ bit: 1, left: 5, name: "Shorts −50%" }, { bit: 2, left: 7, name: "По частям −30%" }];
const left = (off) => CUTS.reduce((k, c) => k * (off & c.bit ? c.left : 10), 1); // сколько процентов остаётся: 100, 50, 70, 35
// Считаем в центах и целыми числами: 9437 × 3.5 $ / 1000 = 33.03 $
export const payCents = (views, usd, off = 0) => Math.round((views * Math.round(usd * 100) * left(off)) / 1e5);
const money = (cents) => String(cents / 100);
const inRub = (cents, x) => Math.round((cents / 100) * x);
// Курс доллара. Сайт показывает верхнюю ставку в рублях (earn.top_rub), в долларах мы её знаем — отсюда его курс.
// Не ответил или странное число — курс ЦБ, нет и его — последний известный. Держим час.
async function rubRate(env) {
  const old = await store(env, "get", "fx");
  if (old && Date.now() - old.at < 3600e3) return old.x;
  const ask = async (url, pick) => {
    try {
      const x = pick(await (await fetch(url, { ...UA, signal: AbortSignal.timeout(3000) })).json());
      return x > 50 && x < 200 ? x : null;
    } catch { return null; }
  };
  const x = (await ask(`${SITE}/api/bonuses`, (j) => j.earn.top_rub / Math.max(...RATES.map((c) => c.usd))))
    ?? (await ask("https://www.cbr-xml-daily.ru/daily_json.js", (j) => j.Valute.USD.Value));
  if (x) await store(env, "put", "fx", { x, at: Date.now() });
  return x ?? old?.x ?? null;
}
const many = (n) => (n % 10 === 1 && n % 100 !== 11 ? "просмотр" : [2, 3, 4].includes(n % 10) && ![12, 13, 14].includes(n % 100) ? "просмотра" : "просмотров");
function calcCard(views, key, rub, off = 0) {
  const c = RATES.find((x) => x.key === key), v = `${fmt(views)} ${many(views)}`, cents = c && payCents(views, c.usd, off);
  const cuts = CUTS.filter((x) => off & x.bit).map((x, i) => (i || x.bit === 2 ? x.name.replace(/^П/, "п") : x.name));
  const cut = cuts.length ? [`Скидка: ${cuts.join(" и ")}${cuts.length > 1 ? `, вместе −${100 - left(off)}%` : ""}`] : [];
  return {
    parse_mode: "HTML",
    text: !c ? [`🧮 ${v}`, ...cut, "", "Какая категория?"].join("\n") : [
      `🧮 <b>${c.name}</b>, ${v}`, "",
      `Выплата: <code>${money(cents)}</code> $${rub ? ` ≈ <code>${inRub(cents, rub)}</code> ₽` : ""}`,
      `Ставка: ${c.usd} $ за 1 000 просмотров${rub ? `, курс ${+rub.toFixed(2)} ₽` : ""}`,
      ...cut,
      ...(views < MIN_VIEWS ? ["", `⚠️ Меньше ${fmt(MIN_VIEWS)} просмотров, по условиям не платим`] : []),
    ].join("\n"),
    reply_markup: { inline_keyboard: [...RATES.map((x) => {
      const sum = payCents(views, x.usd, off);
      return [{ text: `${x.key === key ? "✅ " : ""}${x.btn || x.name} · ${fmt(money(sum))} $${rub ? ` · ${fmt(inRub(sum, rub))} ₽` : ""}`, callback_data: `calc:${views}:${x.key}:${off}` }];
    }), CUTS.map((x) => ({ text: `${off & x.bit ? "✅" : "⬜️"} ${x.name}`, callback_data: `calc:${views}:${key || ""}:${off ^ x.bit}` }))] },
  };
}

// ── Сводка выплат. Четверг, 18:00 — напоминание с закрепом; владелец присылает два числа; пятница, к 18:00 — пост.
// ask = {mid} — закреплённое напоминание без ответа; plan — цифры, которые ждут пятницы;
// late — пятница наступила, а цифр не было: следующие пойдут в работу сразу; done — день последней сводки
const SUM = "сумму и просмотры одной строкой:\n\n60 891 ₽ 627 000 просмотров";
const SUM_AT = 17 * 60 + 55; // видео рисуется пару минут, к 18:00 пост уже в личке
const mskDay = (t) => new Date(t + MSK).toISOString().slice(0, 10);
const both = (x) => `${fmt(x.rub)} ₽, ${fmt(x.views)} ${many(x.views)}`;
const dayName = new Intl.DateTimeFormat("ru-RU", { day: "numeric", month: "long", timeZone: "UTC" });
// ближайшая пятница, 18:00; soon=false — в эту пятницу пост уже должен был выйти
function nextFriday(now) {
  const d = new Date(now + MSK), left = (5 - d.getUTCDay() + 7) % 7;
  const date = dayName.format(new Date(now + MSK + left * DAY));
  return { soon: left > 0 || d.getUTCHours() * 60 + d.getUTCMinutes() < SUM_AT, text: left === 0 ? "сегодня" : left === 1 ? "завтра" : `в пятницу, ${date},` };
}
async function remindSum(env, tg) {
  const chat_id = env.OWNER_ID, [old, plan] = await Promise.all([store(env, "get", "ask"), store(env, "get", "plan")]);
  await store(env, "del", "late");
  if (plan) return Boolean((await tg("sendMessage", { chat_id, text: `📅 Сводка выйдет в пятницу в 18:00: ${both(plan)}.\n\nЕсли цифры изменились, пришлите новую строку.` }))?.result);
  const r = await tg("sendMessage", { chat_id, text: `📌 Посчитайте, сколько вы выплатили за эту неделю\n\nСводка выходит в пятницу в 18:00. Пришлите ${SUM}` });
  const mid = r?.result?.message_id;
  if (!mid) return false;
  if (old) await tg("unpinChatMessage", { chat_id, message_id: old.mid });
  await store(env, "put", "ask", { mid });
  await tg("pinChatMessage", { chat_id, message_id: mid });
  return true;
}
// Цифры пришли: ждут пятницы, а если срок уже прошёл — сразу в работу
async function takeSum(env, tg, spec, { ask, late }) {
  if (ask) {
    await tg("unpinChatMessage", { chat_id: env.OWNER_ID, message_id: ask.mid });
    await store(env, "del", "ask");
  }
  // суммы перепутаны или лишний ноль: средняя выплата не бывает выше верхней ставки
  const per = (spec.rub / spec.views) * 1000, fx = await rubRate(env), top = fx && fx * Math.max(...RATES.map((c) => c.usd));
  const warn = top && per > top * 1.1 ? `\n\n⚠️ Выходит ${fmt(Math.round(per))} ₽ за 1 000 просмотров, это больше верхней ставки. Если опечатка, пришли строку заново.` : "";
  const fri = nextFriday(Date.now());
  if (late || !fri.soon) return [(await makeSum(env, spec)) + warn];
  await store(env, "put", "plan", spec);
  return [`📅 Записал: ${both(spec)}. Пост придёт ${fri.text} к 18:00.\n\nОшибся — пришли строку заново.${warn}`,
    { inline_keyboard: [[{ text: "▶️ Сделать сейчас", callback_data: "sum:now" }, { text: "🗑 Отменить", callback_data: "sum:del" }]] }];
}
async function makeSum(env, spec) {
  const r = await make(env, spec);
  if (!r.ok) return `❌ GitHub не принял задание (${r.status}). Отправь ещё раз.`;
  await store(env, "put", "done", mskDay(Date.now()));
  await store(env, "del", "plan");
  await store(env, "del", "late");
  return `📅 Делаю сводку: ${both(spec)}. Минуты две: рисую анимацию.`;
}
// Пятница, 17:55. false — не вышло, попробуем через минуту
async function fridaySum(env, tg, now) {
  const plan = await store(env, "get", "plan");
  if (plan) return !(await makeSum(env, plan)).startsWith("❌");
  if ((await store(env, "get", "done")) >= mskDay(now - DAY)) return true; // уже сделали вчера или сегодня
  const r = await tg("sendMessage", { chat_id: env.OWNER_ID, text: `⏰ Сводка должна выйти в 18:00, а цифр за неделю нет.\n\nПришлите ${SUM}\n\nСделаю сразу, это минуты две.` });
  if (!r?.result) return false;
  await store(env, "put", "late", { at: now });
  return true;
}
export const caller = (env) => (method, body) => fetch(`https://api.telegram.org/bot${env.TG_BOT_TOKEN}/${method}`, {
  method: "POST", headers: { "content-type": "application/json" }, body: JSON.stringify(body),
}).then((r) => r.json()).catch(() => ({}));

// ── Личка владельца
const HELP = {
  calc: "Напиши просмотры числом, потом выбери категорию кнопкой:\n\n9400, 9 400, 9.4к или 1.2 млн\n\nКнопку «🧮 Калькулятор» каждый раз нажимать не надо, хватит числа.",
  pay: "Напиши одной строкой ник, сумму и просмотры:\n\n@ник 817 ₽ 9400 просмотров",
  promo: "Напиши одной строкой код, что он даёт, а дальше условия через запятую:\n\nNY2027 50 ₽ на баланс, до 2 января, первым 100\n\nСначала заведи код на сайте: проверить его я не могу.",
};
export const isOwner = (chat, from, env) => chat?.type === "private" && Boolean(env.OWNER_ID) && String(from?.id) === String(env.OWNER_ID);
const fmt = (n) => String(n).replace(/\B(?=(\d{3})+(?!\d))/g, " ");
const limitsMenu = (cfg) => ({
  text: "⚙️ С какого икса присылать заносы\n\nВерхний ряд — живые игроки, пост с ником.\nНижний ряд — боты, демо-пост.",
  reply_markup: { inline_keyboard: Object.entries(CHOICE).map(([who, xs]) => xs.map((x) => ({ text: (cfg[who] === x ? "✅ " : "") + (x ? `x${x}` : "выкл"), callback_data: `lim:${who}:${x}` }))) },
});

async function statusText(env, now = Date.now()) {
  const [fw, st, cfg, plan] = await Promise.all([readForward(env), store(env, "stats", null, now), settings(env), store(env, "get", "plan")]);
  const at = (t) => { const d = new Date(t + MSK).toISOString(); return (now - t > 12 * 3600e3 ? `${d.slice(8, 10)}.${d.slice(5, 7)} ` : "") + d.slice(11, 16); };
  return [
    !fw ? "⚠️ Не знаю, включена ли пересылка: GitHub не ответил" : fw.on ? "🟢 Пересылка включена" : "🔴 Пересылка отключена",
    !st.beat ? "⏳ Слежка за лентой только запускается" : now - st.beat > 5 * MIN ? `⚠️ Лента сайта не отвечает, последняя проверка в ${at(st.beat)}` : `👀 Слежу за лентой, последняя проверка в ${at(st.beat)}`,
    "",
    !st.since || now - st.since > DAY ? "За сутки:" : `С ${at(st.since)}:`,
    `• записей в ленте: ${fmt(st.n)}, из них живых игроков: ${fmt(st.real)}`,
    `• прошли порог: живых ${st.hr}, ботов ${st.hb}`,
    `• последний занос прислал: ${st.last ? at(st.last) : "ещё не было"}`,
    "",
    `Пороги: живые от x${cfg.real}, боты ${cfg.bot ? `от x${cfg.bot}` : "выключены"}`,
    plan ? `📅 Сводка ${nextFriday(now).text} к 18:00: ${both(plan)}` : "📅 Сводка: цифр к пятнице пока нет",
  ].join("\n");
}

// true — сообщение обработано
export async function ownerChat(m, text, cmd, env, tg) {
  if (!isOwner(m.chat, m.from, env)) return false;
  const say = async (t, reply_markup = KEYBOARD) => { await tg("sendMessage", { chat_id: m.chat.id, text: t, reply_markup }); return true; };
  if (cmd === "/start" || cmd === "/help") {
    const st = await readForward(env);
    return say("Сюда приходят готовые посты для канала WinDrop. Перешли пост в канал и нажми под ним «✅ Опубликовал».\n\n" +
      "🔁 Другой текст — заменю заголовок и подпись\n📱 Сторис — та же карточка для истории\n" +
      "🧮 Калькулятор — напиши просмотры и выбери категорию, посчитаю выплату\n💸 Выплата, 🎟 Промокод, 🎁 Розыгрыш — сделаю пост по кнопке\n📊 Статус, ⚙️ Пороги — что происходит и с какого икса слать\n\n" +
      "О розыгрышах и новых кейсах напишу сам. По четвергам в 18:00 напомню про сводку выплат: пришлёшь сумму и просмотры, в пятницу к 18:00 будет пост.\n\n" +
      (!st ? "⚠️ Не смог узнать состояние пересылки, GitHub не ответил." : st.on ? "Сейчас пересылка включена 🟢" : "Сейчас пересылка отключена 🔴"));
  }
  if (text === KEY.on || text === KEY.off) {
    const on = text === KEY.on;
    if (!(await writeForward(env, on))) return say("❌ Не смог сохранить настройку (GitHub). Нажми ещё раз.");
    if (!on) return say("🔴 Пересылка отключена. Заносы, розыгрыши и новинки приходить не будут, пропущенное потом не пришлю. Посты по кнопкам делаю как обычно.");
    const gh = await startJob(env, "tg_channel"); // посты, которые ждали в channel/queue
    return say(gh.ok ? "🟢 Пересылка включена. Новые посты придут сами." : `🟢 Пересылка включена, но GitHub не ответил (${gh.status}). Нажми ещё раз.`);
  }
  if (text === KEY.stat) return say(await statusText(env));
  if (text === KEY.lim) { const menu = limitsMenu(await settings(env)); return say(menu.text, menu.reply_markup); }
  if (text === KEY.raf) return say("🎁 Какой розыгрыш?", { inline_keyboard: [[{ text: "Дневной", callback_data: "raf:day" }, { text: "Недельный", callback_data: "raf:week" }]] });
  if (text === KEY.calc) return say(HELP.calc);
  if (text === KEY.pay || text === KEY.promo) {
    const k = text === KEY.pay ? "pay" : "promo";
    await store(env, "put", "await", { k, at: Date.now() });
    return say(HELP[k]);
  }
  if (cmd === "/week") return (await remindSum(env, caller(env))) || say("❌ Не смог отправить напоминание, попробуй ещё раз.");
  const [ask, late, plan] = await Promise.all(["ask", "late", "plan"].map((k) => store(env, "get", k)));
  const answer = Boolean(ask) && m.reply_to_message?.message_id === ask.mid;
  if (m.photo && !text) return say("Скрин я прочитать не могу. " + (ask || late ? `Для сводки пришли ${SUM}` : HELP.pay));
  if (!text || text.startsWith("/")) return false;
  const wait = await store(env, "get", "await"), waiting = Boolean(wait) && Date.now() - wait.at < 10 * MIN;
  if (answer || !waiting) {
    const sum = parseSum(text, Boolean(ask || late || plan));
    if (sum) return say(...(await takeSum(env, caller(env), sum, { ask, late })));
    if (answer) return say(`Нужны два числа. Пришли ${SUM}`);
  }
  const views = parseViews(text);
  if (views) { await tg("sendMessage", { chat_id: m.chat.id, ...calcCard(views, null, await rubRate(env)) }); return true; }
  // выплата или промокод: по слову в начале, по строке из панели или в ответ на подсказку после кнопки
  let kind = /^\s*выплат/i.test(text) || (/@[\w.]+/.test(text) && /просм/i.test(text)) ? "pay" : /^\s*промо/i.test(text) ? "promo" : null;
  if (!kind) {
    if (!waiting) return views === 0 ? say("Не понял число. " + HELP.calc) : false;
    kind = wait.k;
  }
  const spec = kind === "pay" ? parsePay(text) : parsePromo(text);
  if (!spec) return say(`Не разобрал ${kind === "pay" ? "выплату" : "промокод"}. ${HELP[kind]}`);
  await store(env, "del", "await");
  const r = await make(env, spec);
  if (!r.ok) return say(`❌ GitHub не принял задание (${r.status}). Отправь ещё раз.`);
  return say(kind === "pay" ? `💸 Делаю пост: ${spec.nick}, ${fmt(spec.rub)} ₽, ${fmt(spec.views)} просмотров. Около минуты.` : `🎟 Делаю пост с кодом ${spec.code}. Около минуты.`);
}

// Нажатия кнопок в личке: p:<действие>:<id поста>:<id данных>, lim — пороги, raf — розыгрыш, calc:<просмотры>:<категория>:<скидки>, fwd — старый вид отметки
export const OWNER_DATA = /^(p|fwd|lim|raf|calc|sum):/;
export async function ownerButton(cq, env) {
  const tg = caller(env);
  const toast = (text, show_alert = false) => tg("answerCallbackQuery", { callback_query_id: cq.id, ...(text ? { text, show_alert } : {}) });
  const pm = cq.message, [kind, a, b, pid] = String(cq.data).split(":");
  if (!isOwner(pm?.chat, cq.from, env)) return toast();
  const chat_id = pm.chat.id;
  const edit = (text, reply_markup) => tg("editMessageText", { chat_id, message_id: pm.message_id, text, ...(reply_markup ? { reply_markup } : {}) });

  if (kind === "lim") {
    const x = Number(b);
    if (!CHOICE[a]?.includes(x)) return toast();
    const cfg = { ...(await settings(env)), [a]: x };
    await store(env, "put", "cfg", cfg);
    const menu = limitsMenu(cfg);
    await edit(menu.text, menu.reply_markup);
    return toast(a === "real" ? `Живые игроки: от x${x}` : x ? `Боты: от x${x}` : "Демо-посты выключены");
  }
  if (kind === "calc") {
    const views = Number(a), off = pid === undefined ? 0 : Number(pid); // у сообщений без скидок четвёртого поля нет
    if (!(views > 0) || ![0, 1, 2, 3].includes(off) || !(RATES.some((c) => c.key === b) || (b === "" && pid !== undefined))) return toast();
    const [rub] = await Promise.all([rubRate(env), toast()]);
    return tg("editMessageText", { chat_id, message_id: pm.message_id, ...calcCard(views, b, rub, off) });
  }
  if (kind === "sum") {
    const plan = await store(env, "get", "plan");
    if (!plan) return toast("Эти цифры уже не ждут пятницы.", true);
    if (a === "now") await edit(await makeSum(env, plan));
    if (a === "del") { await store(env, "del", "plan"); await edit(`🗑 Отменил: ${both(plan)}. Пришлёшь новую строку — запишу.`); }
    return toast();
  }
  if (kind === "raf") {
    if (a !== "day" && a !== "week") return toast();
    const r = await make(env, { t: "raf", per: a, stage: "new", ask: true });
    await edit(r.ok ? `🎁 Делаю пост про ${a === "day" ? "дневной" : "недельный"} розыгрыш. Около минуты.` : `❌ GitHub не принял задание (${r.status}). Нажми «${KEY.raf}» ещё раз.`);
    return toast();
  }
  if (a === "del") { await tg("deleteMessage", { chat_id, message_id: pm.message_id }); return toast(); }
  const mid = Number(b);
  if (!mid) return toast();
  if (a === "ok" || a === "no") { // пост убираем, остаётся строка-отметка
    const gone = await tg("deleteMessage", { chat_id, message_id: mid }); // старше 48 часов Телеграм не удаляет
    const title = String(pm.text || "").replace(/^☝️\s*/u, "");
    await edit(`${a === "ok" ? "✅ Опубликован" : "🗑 Не нужен"}: ${title}${gone.ok ? "" : "\n(сам пост удалить не смог, удали вручную)"}`);
    if (pid) await store(env, "del", `post:${pid}`);
    return toast();
  }
  if (a !== "alt" && a !== "sto") return toast();
  const spec = pid && (await store(env, "get", `post:${pid}`));
  if (!spec) return toast("Данные этого поста я уже не храню.", true);
  if (a === "sto" && spec.t === "win" && spec.is_bot !== false) return toast("Для демо-поста сторис нет: в истории не видно пометки «демо».", true);
  const next = a === "alt" ? { ...spec, v: (spec.v || 0) + 1 } : spec;
  if (a === "alt") await store(env, "put", `post:${pid}`, next);
  const r = await startJob(env, "tg_make", { act: a === "alt" ? "alt" : "story", pid, spec: next, mid, ctl: pm.message_id });
  return r.ok ? toast(a !== "alt" ? "Рисую картинку, полминуты" : spec.t === "sum" ? "Меняю текст, минуты две" : "Меняю текст, полминуты") : toast("GitHub не ответил, нажми ещё раз.", true);
}

// ── Лента выигрышей сайта: каждую минуту берём свою минуту по полю at.
// В ответе только 20 последних записей, отсюда опрос каждые step мс. is_bot === false — живой игрок, остальное — демо-пост.
export async function watchWins(start, env, { step = 8000, span = 76000, now = Date.now, sleep = (ms) => new Promise((r) => setTimeout(r, ms)) } = {}) {
  const lim = await settings(env), hits = new Map(), seen = new Set();
  let real = 0, ok = false;
  for (;;) {
    try {
      const r = await fetch(`${SITE}/api/live`, UA);
      if (r.ok) {
        for (const w of await r.json()) {
          const at = Date.parse(w.at), live = w.is_bot === false;
          if (!(at >= start && at < start + MIN) || seen.has(w.key)) continue;
          seen.add(w.key);
          if (live) real++;
          if (w.multiplier >= (live ? lim.real : lim.bot || Infinity) && w.stake > 0 && w.link) hits.set(w.key, w);
        }
        ok = true;
      } else console.log("лента", r.status);
    } catch (e) { console.log("лента", e.name); }
    if (now() + step > start + span) break;
    await sleep(step);
  }
  const hr = [...hits.values()].filter((w) => w.is_bot === false).length;
  await store(env, "tick", null, { t: now(), ok, n: seen.size, real, hr, hb: hits.size - hr });
  if (!hits.size || !(await readForward(env))?.on) return;
  for (const w of hits.values()) {
    const { key, kind, player, is_bot, game, game_key, link, title, amount, multiplier, stake } = w;
    const r = await make(env, { t: "win", key, kind, player, is_bot, game, game_key, link, title, amount, multiplier, stake, lim }, key);
    if (r.ok) await store(env, "put", "last", now()); else console.log("tg_make", r.status);
  }
}

// ── Расписание (МСК): дневной розыгрыш в 12:00 и за три часа до итогов, недельный — в понедельник в 13:00 и в воскресенье в 15:00;
// новые кейсы и игры — каждые полчаса; напоминание о сводке — в четверг в 18:00, сама сводка — в пятницу к 18:00, при выключенной пересылке тоже.
// Запас 15 минут на случай, если Cloudflare пропустит минуту.
export async function schedule(start, env) {
  const d = new Date(start + MSK), h = d.getUTCHours(), m = d.getUTCMinutes(), dow = d.getUTCDay(), day = d.toISOString().slice(0, 10);
  const due = m >= 15 ? [] : [
    [h === 12, "day", "new"], [h === 21, "day", "last"], [h === 13 && dow === 1, "week", "new"], [h === 15 && dow === 0, "week", "last"],
  ].filter(([yes]) => yes);
  if (dow === 4 && h === 18 && m < 15 && (await store(env, "get", "done")) !== day && (await store(env, "once", `sum:${day}`))) {
    if (!(await remindSum(env, caller(env)))) await store(env, "del", `once:sum:${day}`);
  }
  const min = h * 60 + m;
  if (dow === 5 && min >= SUM_AT && min < SUM_AT + 15 && (await store(env, "once", `friday:${day}`))) {
    if (!(await fridaySum(env, caller(env), start))) await store(env, "del", `once:friday:${day}`);
  }
  const fresh = m % 30 === 5;
  if ((!due.length && !fresh)) return;
  const on = (await readForward(env))?.on;
  for (const [, per, stage] of on ? due : []) {
    const key = `raf:${day}:${per}:${stage}`;
    if (!(await store(env, "once", key))) continue;
    if (!(await make(env, { t: "raf", per, stage })).ok) await store(env, "del", `once:${key}`);
  }
  if (fresh) await checkNew(env, on);
}
// Новинки ищем и при выключенной пересылке, чтобы потом не прислать разом всё, что накопилось
async function checkNew(env, on) {
  const [c, l] = await Promise.all([fetch(`${SITE}/api/cases`, UA), fetch(`${SITE}/api/games/lobby`, UA)]);
  if (!c.ok || !l.ok) return;
  const cases = await c.json(), lobby = await l.json();
  const ids = [...cases.map((x) => `c:${x.slug}`), ...(lobby.order || []).filter((g) => !(lobby.disabled || []).includes(g)).map((g) => `g:${g}`)];
  if (ids.length < 30) return; // сайт отдал обрезанный список — не верим
  const seen = await store(env, "get", "seen"), add = ids.filter((x) => !seen?.includes(x));
  if (!add.length) return;
  await store(env, "put", "seen", [...(seen || []), ...add]);
  if (!seen || !on) return; // первый запуск: просто запоминаем, что уже есть
  const of = (p) => add.filter((x) => x.startsWith(p)).map((x) => x.slice(2));
  await make(env, { t: "new", cases: of("c:"), games: of("g:") });
}

// Жива ли слежка: GET /windrop-health. Только счётчики, без данных постов
export async function health(env) {
  const { beat, since, n, real, known } = await store(env, "stats", null, Date.now());
  const iso = (t) => (t ? new Date(t).toISOString() : null);
  return Response.json({ beat: iso(beat), since: iso(since), n, real, known });
}
