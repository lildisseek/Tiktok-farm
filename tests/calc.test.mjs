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
  assert.deepEqual(labels(msg), ["Геймплей в WinDrop · 32.9 $", "Подарки Telegram · 9.4 $", "Переписки · 9.4 $", "CS2 · 9.4 $", "ИИ-ролики · 5.64 $", "Нарезки стримеров · 2.82 $", "Нарезки фильмов и сериалов · 1.88 $"]);
  const cs2 = msg.reply_markup.inline_keyboard[3][0].callback_data; assert.ok(Buffer.byteLength(cs2) <= 64);
  n = net(EARN); await press(worker, env, cs2);
  const [e] = n.tg("editMessageText");
  assert.equal(e.message_id, 16); assert.equal(e.parse_mode, "HTML");
  assert.match(e.text, /<b>CS2<\/b>, 9 400 просмотров/); assert.match(e.text, /<code>9\.4<\/code> \$ ≈ 819 ₽/); assert.match(e.text, /1 \$ за 1 000 просмотров/); assert.doesNotMatch(e.text, /⚠️/);
  assert.deepEqual(labels(e).filter((x) => x.startsWith("✅")), ["✅ CS2 · 9.4 $"]);
  assert.equal(n.tg("answerCallbackQuery").length, 1);
});
test("сайт не ответил или отдал странное — считаю только в $", async () => {
  for (const o of [{}, { site: { "/api/bonuses": {} } }, { site: { "/api/bonuses": { earn: { top_rub: 9 } } } }]) {
    const n = net(o); await press(worker, makeEnv(), "calc:9400:game");
    const t = n.tg("editMessageText")[0].text; assert.match(t, /<code>32\.9<\/code> \$/); assert.doesNotMatch(t, /₽/);
  }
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
  for (const d of ["calc:0:cs2", "calc:abc:cs2", "calc:9400:dota", "calc:9400"]) { n = net(); await press(worker, env, d); assert.equal(n.tg("editMessageText").length, 0, d); }
});
test("ждём выплату: число считает калькулятор, а строка с ником всё ещё делает пост", async () => {
  const env = makeEnv(); let n = net(); await say(worker, env, KEY.pay);
  n = net(); await say(worker, env, "9400"); assert.equal(n.said()[0].reply_markup.inline_keyboard.length, 7); assert.equal(n.jobs().length, 0);
  n = net(); await say(worker, env, "817 9400"); assert.match(n.said()[0].text, /Не разобрал выплату/);
  n = net(); await say(worker, env, "@bablobizon 817 9400"); assert.equal(n.jobs()[0].client_payload.spec.rub, 817);
});
