// Канал WinDrop: личка владельца, пороги, статус, расписание, новинки, отметки под постами
import test from "node:test";
import assert from "node:assert/strict";
import { runJobs } from "../bot/github.js";
import { freshKeyboard } from "../bot/windrop.js";
import worker from "../bot/worker.js";
import { KEY, parsePay, parsePromo, parseSum, watchWins, schedule, health } from "../bot/windrop.js";
import { makeEnv, net, say, press } from "./fake.mjs";

test("/start: все кнопки и состояние; чужому и группе — ничего", async () => {
  const env = makeEnv(), n = net();
  await say(worker, env, "/start");
  assert.deepEqual(n.said()[0].reply_markup.keyboard.flat().map((b) => b.text).sort(), Object.values(KEY).sort());
  assert.match(n.said()[0].text, /включена 🟢/);
  for (const o of [{ id: 7 }, { type: "supergroup" }]) for (const t of ["/start", KEY.on, KEY.stat, KEY.lim, "выплата @a_b 1 ₽ 2 просмотра"]) {
    const x = net(); await say(worker, env, t, o);
    assert.equal(x.puts().length + x.jobs().length, 0); assert.ok(x.said().every((s) => !s.reply_markup));
  }
});
test("включить: сохраняет с повтором при 409 и забирает очередь; отключить: ничего не запускает; ошибка — честно", async () => {
  let n = net({ on: false, put: [409, 200] }); await say(worker, makeEnv(), KEY.on);
  assert.equal(n.puts().length, 2); assert.deepEqual(JSON.parse(atob(n.puts()[1].body.content)), { on: true }); assert.deepEqual(n.jobs().map((j) => j.event_type), ["tg_channel"]);
  n = net({ on: true }); await say(worker, makeEnv(), KEY.off);
  assert.deepEqual(JSON.parse(atob(n.puts()[0].body.content)), { on: false }); assert.equal(n.jobs().length, 0);
  n = net({ on: false, put: [500] }); await say(worker, makeEnv(), KEY.on);
  assert.match(n.said()[0].text, /Не смог сохранить/); assert.equal(n.jobs().length, 0);
});
test("разбор выплаты", () => {
  const want = { t: "pay", nick: "@bablobizon", rub: 817, views: 9400 };
  for (const s of ["выплата @bablobizon 817 ₽ 9400 просмотров", "Выплата @bablobizon 817 ₽, 9 400 просмотров", "@bablobizon 817 9400", "выплата @bablobizon 817р 9.4к просмотров", "выплата @bablobizon 9400 просмотров 817 руб",
    "№10 · @bablobizon 817 ₽\nsw · @bablobizon · 21 дек., 20:55 9 400 просм.", "выплата @bablobizon 817 9,4к"]) assert.deepEqual(parsePay(s), want, s);
  assert.deepEqual(parsePay("@a.b_c 1 250 ₽ 14 000 просмотров"), { t: "pay", nick: "@a.b_c", rub: 1250, views: 14000 });
  for (const s of ["выплата", "выплата @bablobizon", "выплата @bablobizon 817", "выплата 817 9400", "@bablobizon 0 ₽ 100 просмотров"]) assert.equal(parsePay(s), null, s);
});
test("разбор промокода", () => {
  assert.deepEqual(parsePromo("промокод NY2027 50 ₽ на баланс, до 2 января, первым 100"), { t: "promo", code: "NY2027", what: "50 ₽ на баланс", cond: ["до 2 января", "первым 100"] });
  assert.deepEqual(parsePromo("Промо: ЁЛКА +10% к пополнению"), { t: "promo", code: "ЁЛКА", what: "+10% к пополнению", cond: [] });
  for (const s of ["промокод", "промокод NY2027", "промокод NY2027, ", "промокод A 50 ₽"]) assert.equal(parsePromo(s), null, s);
});
test("выплата сообщением: задание с данными, данные в хранилище", async () => {
  const env = makeEnv(), n = net(); await say(worker, env, "выплата @bablobizon 817 ₽ 9400 просмотров");
  const [j] = n.jobs(); assert.equal(j.event_type, "tg_make"); assert.equal(j.client_payload.act, "new"); assert.equal(j.client_payload.spec.rub, 817);
  assert.equal(env.STORE.m.get("post:" + j.client_payload.pid).nick, "@bablobizon"); assert.match(n.said()[0].text, /817 ₽, 9 400 просмотров/);
});
test("кнопка «Выплата», потом строка без слова; ошибка разбора не сбрасывает ожидание; обычный текст без кнопки не трогаем", async () => {
  const env = makeEnv(); let n = net();
  await say(worker, env, KEY.pay); assert.match(n.said()[0].text, /@ник 817/);
  n = net(); await say(worker, env, "ну"); assert.match(n.said()[0].text, /Не разобрал выплату/);
  n = net(); await say(worker, env, "@bablobizon 817 9400"); assert.equal(n.jobs().length, 1);
  n = net(); await say(worker, env, "@bablobizon 817 9400"); assert.equal(n.jobs().length, 0);
  n = net(); await say(worker, env, KEY.promo); await say(worker, env, "NY2027 50 ₽, до 2 января"); assert.equal(n.jobs()[0].client_payload.spec.code, "NY2027");
  n = net(); await say(worker, env, null, { photo: [{ file_id: "x" }] }); assert.match(n.said()[0].text, /Скрин я прочитать не могу/);
});
test("розыгрыш по кнопке работает и при выключенной пересылке", async () => {
  const env = makeEnv(), n = net({ on: false }); await say(worker, env, KEY.raf); await press(worker, env, "raf:week", { text: "🎁" });
  assert.deepEqual(n.jobs()[0].client_payload.spec, { t: "raf", per: "week", stage: "new", ask: true });
});

const T = Date.parse("2026-12-23T00:00:00Z");
const win = (key, sec, multiplier, extra = {}) => ({ key, at: new Date(T + sec * 1000).toISOString(), multiplier, stake: 10, link: "/slot", kind: "game", is_bot: true, ...extra });
const FEED = [win("a", 5, 60), win("a", 5, 60), win("b", 59, 50), win("c", 61, 90), win("d", -1, 90), win("e", 9, 49.9), win("f", 9, 80, { stake: null }),
  win("g", 10, 25, { is_bot: false }), win("h", 10, 24.99, { is_bot: false }), win("i", 10, 30), win("j", 10, 30, { is_bot: undefined })];
async function watch(env, o = {}) {
  let clock = T + 1000; const n = net({ site: { "/api/live": FEED }, ...o });
  await watchWins(T, env, { now: () => clock, sleep: async (ms) => { clock += ms; } });
  return n.jobs().map((j) => j.client_payload.spec.key);
}
test("лента: своя минута, боты от x50, живые от x25, без повторов; выключено — ничего", async () => {
  const env = makeEnv(); assert.deepEqual(await watch(env), ["a", "b", "g"]);
  assert.equal(env.STORE.m.get("post:g").is_bot, false);
  assert.deepEqual(await watch(makeEnv(), { on: false }), []);
});
test("пороги из меню сразу действуют на ленту; «выкл» убирает демо-посты", async () => {
  const env = makeEnv(); let n = net(); await say(worker, env, KEY.lim);
  assert.deepEqual(n.said()[0].reply_markup.inline_keyboard.map((r) => r.map((b) => b.text)), [["x10", "✅ x25", "x50", "x100"], ["x25", "✅ x50", "x100", "выкл"]]);
  n = net(); await press(worker, env, "lim:bot:0"); await press(worker, env, "lim:real:10"); await press(worker, env, "lim:real:7");
  assert.equal(n.tg("editMessageText").length, 2); assert.deepEqual(env.STORE.m.get("cfg"), { real: 10, bot: 0 });
  assert.deepEqual(await watch(env), ["g", "h"]);
});
test("статус: счётчики, последняя проверка, молчащая лента", async () => {
  const env = makeEnv(); await watch(env); const real = Date.now;
  try {
    Date.now = () => T + 3 * 60e3; let n = net(); await say(worker, env, KEY.stat); let t = n.said()[0].text;
    assert.match(t, /Пересылка включена/); assert.match(t, /последняя проверка в 03:01/); assert.match(t, /записей в ленте: 8, из них живых игроков: 2/); assert.match(t, /живых 1, ботов 2/); assert.match(t, /живые от x25, боты от x50/);
    Date.now = () => T + 30 * 60e3; n = net({ on: false }); await say(worker, env, KEY.stat); t = n.said()[0].text;
    assert.match(t, /отключена/); assert.match(t, /не отвечает/);
    await watch(env, { site: {} }); // сайт лежит: проверка не засчитана, но и не упала
    assert.equal((await (await health(env)).json()).n, 8);
  } finally { Date.now = real; }
});

const at = (s) => Date.parse(s + "+03:00");
const CASES = Array.from({ length: 40 }, (_, i) => ({ slug: "c" + i }));
const full = (extra = [], games = ["slot"]) => ({ "/api/cases": [...CASES, ...extra], "/api/games/lobby": { order: [...games, "mansion"], disabled: ["mansion"] } });
async function tick(env, when, o) { const n = net(o); await schedule(at(when), env); return n.jobs().map((j) => j.client_payload.spec); }
test("розыгрыши по расписанию: один раз, вовремя, при выключенной пересылке молчим", async () => {
  const env = makeEnv(), day = (s) => ({ t: "raf", per: "day", stage: s }), week = (s) => ({ t: "raf", per: "week", stage: s });
  assert.deepEqual(await tick(env, "2026-12-23T12:00", { on: false }), []);
  assert.deepEqual(await tick(env, "2026-12-23T12:03"), [day("new")]); assert.deepEqual(await tick(env, "2026-12-23T12:04"), []);
  assert.deepEqual(await tick(env, "2026-12-23T12:20"), []); assert.deepEqual(await tick(env, "2026-12-23T21:01"), [day("last")]);
  assert.deepEqual(await tick(env, "2026-12-24T12:00"), [day("new")]);
  assert.deepEqual(await tick(env, "2026-12-27T15:00"), [week("last")]); assert.deepEqual(await tick(env, "2026-12-28T13:00"), [week("new")]); assert.deepEqual(await tick(env, "2026-12-29T13:00"), []);
});
test("новинки: первый раз запоминаем, потом сообщаем один раз; обрезанному списку не верим", async () => {
  const env = makeEnv(), fresh = [{ slug: "new1" }];
  assert.deepEqual(await tick(env, "2026-12-23T10:05", { site: full() }), []);
  assert.deepEqual(await tick(env, "2026-12-23T10:35", { site: { "/api/cases": [{ slug: "zzz" }], "/api/games/lobby": { order: [] } } }), []);
  assert.deepEqual(await tick(env, "2026-12-23T11:05", { site: full(fresh, ["slot", "duel"]) }), [{ t: "new", cases: ["new1"], games: ["duel"] }]);
  assert.deepEqual(await tick(env, "2026-12-23T11:35", { site: full(fresh, ["slot", "duel"]) }), []);
  assert.deepEqual(await tick(env, "2026-12-23T12:35", { on: false, site: full([...fresh, { slug: "new2" }]) }), []); // пересылка выключена: запомнили молча
  assert.deepEqual(await tick(env, "2026-12-23T13:05", { site: full([...fresh, { slug: "new2" }]) }), []);
});

test("отметка: пост удаляется, строка остаётся; старый вид кнопок и чужие нажатия", async () => {
  const env = makeEnv(); env.STORE.m.set("post:k1", { t: "pay" });
  let n = net(); await press(worker, env, "p:ok:15:k1");
  assert.equal(n.tg("deleteMessage")[0].message_id, 15); assert.equal(n.tg("editMessageText")[0].text, "✅ Опубликован: ЗАНОС"); assert.ok(!env.STORE.m.has("post:k1"));
  n = net({ gone: false }); await press(worker, env, "fwd:no:15"); assert.match(n.tg("editMessageText")[0].text, /🗑 Не нужен: ЗАНОС\n.*вручную/);
  n = net(); await press(worker, env, "p:ok:15:k1", { id: 7 }); assert.deepEqual(n.calls.map((c) => c.url.split("/").pop()), ["answerCallbackQuery"]);
  n = net(); await press(worker, env, "p:del"); assert.equal(n.tg("deleteMessage")[0].message_id, 16);
});
test("другой текст и сторис", async () => {
  const env = makeEnv(); env.STORE.m.set("post:k1", { t: "pay", rub: 5 }); env.STORE.m.set("post:b", { t: "win", is_bot: true }); env.STORE.m.set("post:r", { t: "win", is_bot: false });
  let n = net(); await press(worker, env, "p:alt:15:k1"); await press(worker, env, "p:alt:15:k1");
  assert.deepEqual(n.jobs().map((j) => [j.client_payload.act, j.client_payload.spec.v, j.client_payload.mid, j.client_payload.ctl]), [["alt", 1, 15, 16], ["alt", 2, 15, 16]]);
  n = net(); await press(worker, env, "p:sto:15:r"); assert.equal(n.jobs()[0].client_payload.act, "story");
  n = net(); await press(worker, env, "p:sto:15:b"); assert.equal(n.jobs().length, 0); assert.match(n.tg("answerCallbackQuery")[0].text, /демо/);
  n = net(); await press(worker, env, "p:alt:15:gone"); assert.equal(n.jobs().length, 0); assert.match(n.tg("answerCallbackQuery")[0].text, /не храню/);
});

test("разбор сводки за неделю", () => {
  const want = { t: "sum", rub: 60891, views: 627000 };
  for (const t of ["60 891 ₽ 627 000 просмотров", "60891₽, 627000 просм.", "Выплатили 60 891 руб за 627к просмотров", "627 000 просмотров\n60 891 ₽", "за неделю 60 891 ₽ и 0.627 млн просмотров"]) assert.deepEqual(parseSum(t), want, t);
  for (const t of ["60 891, 627 000", "60891 627000", "60 891\n627 000", "60 891 ₽ 627 000"]) { assert.deepEqual(parseSum(t, true), want, t); assert.equal(parseSum(t), null, t); }
  for (const t of ["9400", "60 891 ₽", "60 891 627 000", "выплата 817 ₽ 9400 просмотров", "@ник 817 ₽ 9400 просмотров", "@bablobizon 817 ₽ 9400 просмотров", "промокод NY 50 ₽ 100 просмотров", "0 ₽ 5 просмотров", "привет"]) assert.equal(parseSum(t, true), null, t);
});
const thu = async (env, when, o) => { const n = net(o); await schedule(at(when), env); return n; };
test("четверг, 18:00: одно напоминание с закрепом, даже при выключенной пересылке", async () => {
  const env = makeEnv();
  for (const t of ["2026-12-30T18:00", "2026-12-31T17:59", "2026-12-31T18:20"]) assert.equal((await thu(env, t)).said().length, 0, t);
  let n = await thu(env, "2026-12-31T18:01", { on: false });
  assert.match(n.said()[0].text, /^📌 Посчитайте, сколько вы выплатили за эту неделю/); assert.equal(n.said()[0].chat_id, "42");
  assert.deepEqual(n.tg("pinChatMessage"), [{ chat_id: "42", message_id: 1 }]);
  assert.equal((await thu(env, "2026-12-31T18:02")).said().length, 0);
  n = await thu(env, "2027-01-07T18:00"); assert.equal(n.said().length, 1); assert.equal(n.tg("unpinChatMessage").length, 1); // на прошлое так и не ответили
});
test("сводку уже сделали в этот четверг — не напоминаем", async () => {
  const env = makeEnv(); env.STORE.m.set("done", "2026-12-31"); assert.equal((await thu(env, "2026-12-31T18:00")).said().length, 0);
});
const clock = async (t, fn) => { const real = Date.now; Date.now = () => at(t); try { return await fn(); } finally { Date.now = real; } };
const SUM1 = { t: "sum", rub: 60891, views: 627000 }, specs = (n) => n.jobs().map((j) => j.client_payload.spec);
test("цифры в четверг ждут пятницы: закреп снят, в 17:55 выходит пост, один раз, и при выключенной пересылке", async () => {
  const env = makeEnv(); await thu(env, "2026-12-31T18:00"); let n;
  await clock("2026-12-31T19:00", async () => {
    n = net(); await say(worker, env, "9400"); assert.match(n.said()[0].text, /🧮/);
    n = net(); await say(worker, env, "72 400", { reply_to_message: { message_id: 1 } }); assert.match(n.said()[0].text, /Нужны два числа/);
    n = net(); await say(worker, env, null, { photo: [{ file_id: "x" }] }); assert.match(n.said()[0].text, /Для сводки пришли сумму и просмотры/);
    n = net(); await say(worker, env, "60 000, 627 000"); assert.equal(n.jobs().length, 0); assert.equal(n.tg("unpinChatMessage").length, 1);
    assert.match(n.said()[0].text, /Записал: 60 000 ₽, 627 000 просмотров\. Пост придёт завтра к 18:00/); assert.doesNotMatch(n.said()[0].text, /⚠️/);
    n = net(); await say(worker, env, "60 891, 627 000"); assert.match(n.said()[0].text, /60 891 ₽/); // исправил цифры
    n = net(); await say(worker, env, KEY.stat); assert.match(n.said()[0].text, /Сводка завтра к 18:00: 60 891 ₽/);
  });
  assert.equal((await thu(env, "2027-01-01T17:54")).jobs().length, 0);
  assert.deepEqual(specs(await thu(env, "2027-01-01T17:56", { on: false })), [SUM1]);
  n = await thu(env, "2027-01-01T17:57"); assert.equal(n.jobs().length + n.said().length, 0);
  await clock("2027-01-01T18:20", async () => { n = net(); await say(worker, env, "60 900 ₽ 627 000 просмотров"); assert.equal(specs(n)[0].rub, 60900); }); // опечатка нашлась после выхода — переделываем сразу
});
test("пятница без цифр: предупреждение, потом пост сразу; сделали вчера — тишина", async () => {
  const env = makeEnv(); let n = await thu(env, "2027-01-01T17:55"); assert.match(n.said()[0].text, /цифр за неделю нет/); assert.equal(n.jobs().length, 0);
  assert.equal((await thu(env, "2027-01-01T17:56")).said().length, 0);
  await clock("2027-01-02T11:00", async () => { n = net(); await say(worker, env, "60 891, 627 000"); assert.deepEqual(specs(n), [SUM1]); });
  const e2 = makeEnv(); e2.STORE.m.set("done", "2026-12-31"); n = await thu(e2, "2027-01-01T17:55"); assert.equal(n.said().length + n.jobs().length, 0);
});
test("GitHub не принял задание в пятницу — пробуем через минуту, цифры целы", async () => {
  const env = makeEnv(); env.STORE.m.set("plan", SUM1); const n = net(), ok = globalThis.fetch;
  globalThis.fetch = async (u, o) => (String(u).endsWith("/dispatches") ? new Response("", { status: 403 }) : ok(u, o)); await schedule(at("2027-01-01T17:55"), env);
  assert.deepEqual(env.STORE.m.get("plan"), SUM1); assert.deepEqual(specs(await thu(env, "2027-01-01T17:56")), [SUM1]);
  const e2 = makeEnv(); e2.STORE.m.set("plan", SUM1); net(); const f = globalThis.fetch;                                              // не отказал, а лежит: задание записано и уйдёт само
  globalThis.fetch = async (u, o) => (String(u).endsWith("/dispatches") ? new Response("", { status: 502 }) : f(u, o)); await schedule(at("2027-01-01T17:55"), e2);
  const m = net(); await runJobs(e2); assert.deepEqual(specs(m), [SUM1]);
});
test("кнопки под записанными цифрами: сделать сейчас, отменить; напоминание, когда цифры уже есть, без закрепа", async () => {
  await clock("2026-12-28T10:00", async () => {
    const env = makeEnv(); let n = net(); await say(worker, env, "60 891 ₽ 627 000 просмотров");
    assert.match(n.said()[0].text, /Пост придёт в пятницу, 1 января, к 18:00/); assert.deepEqual(n.said()[0].reply_markup.inline_keyboard[0].map((b) => b.callback_data), ["sum:now", "sum:del"]);
    n = await thu(env, "2026-12-31T18:00"); assert.match(n.said()[0].text, /60 891 ₽, 627 000 просмотров.*\n\nЕсли цифры изменились/); assert.equal(n.tg("pinChatMessage").length, 0);
    n = net(); await press(worker, env, "sum:del"); assert.match(n.tg("editMessageText")[0].text, /Отменил/); assert.equal(n.jobs().length, 0);
    n = net(); await press(worker, env, "sum:now"); assert.equal(n.jobs().length, 0); assert.match(n.tg("answerCallbackQuery")[0].text, /не ждут/);
    await say(worker, env, "60 891 ₽ 627 000 просмотров"); n = net(); await press(worker, env, "sum:now", { id: 7 }); assert.equal(n.jobs().length, 0);
    n = net(); await press(worker, env, "sum:now"); assert.deepEqual(specs(n), [SUM1]); assert.ok(!env.STORE.m.has("plan"));
  });
});
test("/week присылает напоминание сразу; чужому — ничего", async () => {
  const env = makeEnv(); let n = net(); await say(worker, env, "/week"); assert.equal(n.tg("pinChatMessage").length, 1);
  n = net(); await say(worker, env, "/week", { id: 7 }); await say(worker, env, "60 891 ₽ 627 000 просмотров", { id: 7 }); assert.equal(n.tg("pinChatMessage").length + n.jobs().length, 0); assert.ok(!env.STORE.m.has("plan"));
});
test("после кнопки «Выплата» строка без ника — не сводка; сумма выше верхней ставки — предупреждение", async () => {
  const env = makeEnv(); let n = net(); await say(worker, env, KEY.pay); await say(worker, env, "817 ₽ 9400 просмотров");
  assert.equal(n.jobs().length, 0); assert.match(n.said()[1].text, /Не разобрал выплату/); assert.ok(!env.STORE.m.has("plan"));
  const e2 = makeEnv(); e2.STORE.m.set("fx", { x: 86, at: Date.now() }); n = net(); await say(worker, e2, "627 000 ₽ 60 891 просмотров"); assert.match(n.said()[0].text, /⚠️ Выходит 10 297 ₽/);
});
test("меню поменялось — бот сам присылает новые кнопки, один раз", async () => {
  const env = makeEnv(); let n = net(); await freshKeyboard(env); const [m] = n.said(); assert.equal(m.chat_id, "42"); assert.match(m.text, /Уникализация и 🩺 Тень/); assert.ok(m.reply_markup.keyboard.flat().some((b) => b.text === KEY.sh));
  n = net(); await freshKeyboard(env); assert.equal(n.said().length, 0);
  env.STORE.m.set("kb", env.STORE.m.get("kb").filter((x) => x !== KEY.sh)); n = net(); await freshKeyboard(env); assert.equal(n.said()[0].text, `🆕 Новые кнопки в меню: ${KEY.sh}`);
});
