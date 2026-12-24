// Калькулятор выплат в личке: просмотры сообщением → кнопки категорий → сумма
import test from "node:test";
import assert from "node:assert/strict";
import worker from "../bot/worker.js";
import { KEY, RATES, parseViews, payCents } from "../bot/windrop.js";
import { makeEnv, net, say, press } from "./fake.mjs";

const EARN = { site: { "/api/bonuses": { earn: { top_rub: 305 } } } };
const labels = (msg) => msg.reply_markup.inline_keyboard.map((r) => r.map((b) => b.text).join("|"));

test("разбор просмотров", () => {
  const ok = { 9400: ["9400", " 9 400 ", "9\u00a0400", "9.400", "9,400", "9.4к", "9,4 К", "9.4k", "9,4 тыс", "9.4 тыс.", "9400 просмотров", "просмотры 9400", "просмотров: 9 400", "9400 views"],
    1200000: ["1 200 000", "1.200.000", "1,2 млн", "1.2м", "1.2M", "1200к"], 5: ["5"], 12345: ["12345", "12.345к"] };
  for (const [want, list] of Object.entries(ok)) for (const s of list) assert.equal(parseViews(s), Number(want), s);
  for (const s of ["9.4", "12 50", "817 9400", "0", "1.23.456", "99999999999"]) assert.equal(parseViews(s), 0, s);      // похоже на число, но непонятно
  for (const s of ["", "ну", "@a_b 817 9400", "выплата 9400", "NY2027 50 ₽", "9400 ₽", "x25", "/stats", "2 серия"]) assert.equal(parseViews(s), null, s);
});
test("суммы по расценкам: без округления до тысяч, до цента", () => {
  const sums = (v) => RATES.map((r) => payCents(v, r.usd) / 100);
  assert.deepEqual(RATES.map((r) => r.usd), [3.5, 1, 1, 1, 0.6, 0.3, 0.2]);
  assert.deepEqual(sums(9400), [32.9, 9.4, 9.4, 9.4, 5.64, 2.82, 1.88]);
  assert.deepEqual(sums(1e6), [3500, 1000, 1000, 1000, 600, 300, 200]);
  assert.equal(payCents(9437, 3.5), 3303); assert.equal(payCents(12345, 0.6), 741);
});
test("число → семь кнопок с суммами, задач не запускает; кнопка категории → выплата в $ и ₽", async () => {
  const env = makeEnv(); let n = net(EARN); await say(worker, env, "9 400");
  const [msg] = n.said(); assert.equal(n.said().length, 1); assert.equal(n.jobs().length, 0);
  assert.match(msg.text, /9 400 просмотров/);
  assert.deepEqual(labels(msg), ["Геймплей WinDrop · 32.9 $ · 2 867 ₽", "Подарки Telegram · 9.4 $ · 819 ₽", "Переписки · 9.4 $ · 819 ₽", "CS2 · 9.4 $ · 819 ₽", "ИИ-ролики · 5.64 $ · 491 ₽", "Нарезки стримеров · 2.82 $ · 246 ₽", "Фильмы и сериалы · 1.88 $ · 164 ₽", "⬜️ Shorts −50%|⬜️ По частям −30%"]);
  assert.ok(labels(msg).every((x) => x.length <= 36));      // длиннее на телефоне обрежется
  const cs2 = msg.reply_markup.inline_keyboard[3][0].callback_data; assert.ok(Buffer.byteLength(cs2) <= 64);
  n = net(EARN); await press(worker, env, cs2);
  const [e] = n.tg("editMessageText");
  assert.equal(e.message_id, 16); assert.equal(e.parse_mode, "HTML");
  assert.match(e.text, /<b>CS2<\/b>, 9 400 просмотров/); assert.match(e.text, /<code>9\.4<\/code> \$ ≈ <code>819<\/code> ₽/); assert.match(e.text, /1 \$ за 1 000 просмотров, курс 87\.14 ₽/); assert.doesNotMatch(e.text, /⚠️/);
  assert.deepEqual(labels(e).filter((x) => x.startsWith("✅")), ["✅ CS2 · 9.4 $ · 819 ₽"]);
  assert.equal(n.tg("answerCallbackQuery").length, 1);
});
const BAD = [{}, { site: { "/api/bonuses": {} } }, { site: { "/api/bonuses": { earn: { top_rub: 9 } } } }];
test("сайт не ответил или отдал странное — курс ЦБ; нет и его — только доллары", async () => {
  for (const o of BAD) {
    let n = net({ ...o, usd: 90 }); await press(worker, makeEnv(), "calc:9400:game");
    assert.match(n.tg("editMessageText")[0].text, /<code>32\.9<\/code> \$ ≈ <code>2961<\/code> ₽[\s\S]*курс 90 ₽/);
    n = net(o); await press(worker, makeEnv(), "calc:9400:game");
    const e = n.tg("editMessageText")[0]; assert.match(e.text, /<code>32\.9<\/code> \$/); assert.doesNotMatch(e.text + labels(e).join(), /₽/);
  }
});
test("курс держим час; старый лучше, чем никакого", async () => {
  const env = makeEnv(), real = Date.now, asked = (n) => n.calls.filter((c) => /bonuses|cbr/.test(c.url)).length;
  try {
    let n = net(EARN); await say(worker, env, "9400"); await say(worker, env, "9400"); assert.equal(asked(n), 1);
    Date.now = () => real() + 2 * 3600e3;
    n = net({ usd: 90 }); await say(worker, env, "9400"); assert.equal(asked(n), 2); assert.match(labels(n.said()[0])[3], /846 ₽/);
    Date.now = () => real() + 4 * 3600e3;
    n = net(); await say(worker, env, "9400"); assert.match(labels(n.said()[0])[3], /846 ₽/);
  } finally { Date.now = real; }
});
test("скидки: Shorts −50%, по частям −30%, вместе −65%; переключаются до и после выбора категории", async () => {
  assert.deepEqual([0, 1, 2, 3].map((m) => payCents(9400, 1, m)), [940, 470, 658, 329]);
  assert.equal(payCents(9437, 3.5, 3), 1156);                                  // 33.0295 × 0.35
  const env = makeEnv(); let n = net(EARN); await say(worker, env, "9400");
  const row = (m) => m.reply_markup.inline_keyboard.at(-1), cs2 = (m) => m.reply_markup.inline_keyboard[3][0];
  const first = row(n.said()[0])[0].callback_data; assert.equal(first, "calc:9400::1");
  n = net(EARN); await press(worker, env, first); let e = n.tg("editMessageText")[0];
  assert.match(e.text, /Какая категория\?/); assert.match(e.text, /Скидка: Shorts −50%/); assert.equal(cs2(e).text, "CS2 · 4.7 $ · 410 ₽"); assert.equal(row(e)[0].text, "✅ Shorts −50%");
  n = net(EARN); await press(worker, env, cs2(e).callback_data); e = n.tg("editMessageText")[0];
  assert.match(e.text, /<code>4\.7<\/code> \$ ≈ <code>410<\/code> ₽/); assert.match(e.text, /Скидка: Shorts −50%/);
  n = net(EARN); await press(worker, env, row(e)[1].callback_data); e = n.tg("editMessageText")[0];      // добавили вторую
  assert.match(e.text, /<b>CS2<\/b>/); assert.match(e.text, /<code>3\.29<\/code> \$/); assert.match(e.text, /Скидка: Shorts −50% и по частям −30%, вместе −65%/);
  n = net(EARN); await press(worker, env, row(e)[0].callback_data); e = n.tg("editMessageText")[0];      // сняли первую
  assert.match(e.text, /<code>6\.58<\/code> \$/); assert.match(e.text, /Скидка: по частям −30%/); assert.deepEqual(row(e).map((b) => b.text), ["⬜️ Shorts −50%", "✅ По частям −30%"]);
  assert.ok([...labels(e)].slice(0, 7).every((x) => x.length <= 38));
});
test("меньше 6 000 — считаю, но предупреждаю", async () => {
  let n = net(EARN); await press(worker, makeEnv(), "calc:5999:cs2"); assert.match(n.tg("editMessageText")[0].text, /<code>6<\/code> \$[\s\S]*⚠️ Меньше 6 000/);
  n = net(EARN); await press(worker, makeEnv(), "calc:6000:cs2"); assert.doesNotMatch(n.tg("editMessageText")[0].text, /⚠️/);
});
test("кнопка «Калькулятор» объясняет; непонятное число — подсказка; чужим, группе и битым кнопкам — ничего", async () => {
  const env = makeEnv(); let n = net(); await say(worker, env, KEY.calc); assert.match(n.said()[0].text, /просмотры/i);
  n = net(); await say(worker, env, "9.4"); assert.match(n.said()[0].text, /Не понял число/);
  for (const o of [{ id: 7 }, { type: "supergroup" }]) { n = net(); await say(worker, env, "9400", o); assert.equal(n.said().length, 0); }
  n = net(); await press(worker, env, "calc:9400:cs2", { id: 7 }); assert.equal(n.tg("editMessageText").length, 0);
  for (const d of ["calc:0:cs2", "calc:abc:cs2", "calc:9400:dota", "calc:9400", "calc:9400:cs2:4", "calc:9400::x"]) { n = net(); await press(worker, env, d); assert.equal(n.tg("editMessageText").length, 0, d); }
});
test("ждём выплату: число считает калькулятор, а строка с ником всё ещё делает пост", async () => {
  const env = makeEnv(); let n = net(); await say(worker, env, KEY.pay);
  n = net(); await say(worker, env, "9400"); assert.equal(n.said()[0].reply_markup.inline_keyboard.length, 8); assert.equal(n.jobs().length, 0);
  n = net(); await say(worker, env, "817 9400"); assert.match(n.said()[0].text, /Не разобрал выплату/);
  n = net(); await say(worker, env, "@bablobizon 817 9400"); assert.equal(n.jobs()[0].client_payload.spec.rub, 817);
});
