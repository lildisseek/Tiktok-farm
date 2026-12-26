// Автопубликация: предупреждение за 15 минут, выход по времени, отмена, защита от двойного выхода
import test from "node:test";
import assert from "node:assert/strict";
import { readFileSync } from "node:fs";
import { autoTick, PLAN, stateFor } from "../bot/auto.js";
import worker from "../bot/worker.js";
import { KEY } from "../bot/windrop.js";
import { cardReader } from "../bot/github.js";
import { makeEnv, net as base, say, press, cron } from "./fake.mjs";

const at = (s) => Date.parse(`2026-12-${s}:00+03:00`);
const all = Object.fromEntries(PLAN.flatMap((p) => p.queue.map(([id, mid, title]) => [mid, { id, title, has_banner: false }])));
// GitHub с карточками поверх общей подмены сети
function net(cards = all, { gh = 204, down = false } = {}) {
  const n = base(), inner = globalThis.fetch;
  globalThis.fetch = async (url, opt) => {
    url = String(url);
    const mid = url.match(/voice-staging\/msg_(\d+)\.json$/)?.[1];
    if (down && /github\.com/.test(url)) { if (down === "cut") throw new TypeError("связь"); return new Response("", { status: 502 }); }
    if (url.includes("/releases/tags/voice-staging")) return Response.json({ id: 1, assets: Object.keys(cards).map((m) => ({ name: `msg_${m}.json`, id: +m })) });
    if (mid) return cards[mid] ? Response.json(cards[mid]) : new Response("", { status: 404 });
    const r = await inner(url, opt);
    return url.endsWith("/dispatches") && gh !== 204 ? new Response("", { status: gh }) : r;
  };
  return n;
}
// Таймер с подставным запуском: что и когда ушло бы в публикацию
const run = async (env, when) => {
  const jobs = [];
  await autoTick(at(when), env, {
    acc: [{ key: "main", ai: "1" }, { key: "town", ai: "0" }, { key: "bit8", ai: "0" }], words: (st) => st, cards: cardReader,
    launch: async (e, j) => { jobs.push(j); return env.fail ? { ok: false, status: "GitHub ответил 401", ack: 900 } : { ok: true, ack: 900 }; },
  });
  return jobs;
};
// То же настоящим воркером: вся минута cron вместе с очередью заданий и обновлением меню
const minute = (env, when) => cron(worker, env, at(when));
const at0 = async (when, f) => { const RealNow = Date.now; Date.now = () => at(when); try { return await f(); } finally { Date.now = RealNow; } };
const on = async (over = {}) => { const env = Object.assign(makeEnv(), over); net(); await press(worker, env, "au:on:1"); return env; };

test("по умолчанию выключена: ничего не пишет и не публикует", async () => {
  const env = makeEnv(), n = net();
  assert.deepEqual([...(await run(env, "26T10:15")), ...(await run(env, "26T10:30"))], []);
  assert.equal(n.calls.length, 0);
});
test("за 15 минут предупреждает, в срок выкладывает один раз, завтра — следующую", async () => {
  const env = await on(); let n = net();
  assert.deepEqual(await run(env, "26T10:14"), []); assert.equal(n.said().length, 0);
  await run(env, "26T10:15"); await run(env, "26T10:16");
  assert.equal(n.said().length, 1); assert.match(n.said()[0].text, /В 10:30 выложу в SHM_PROJECT: «Свидетель 9/); assert.equal(n.said()[0].chat_id, "42");
  assert.deepEqual(await run(env, "26T10:29"), []);
  const j = await run(env, "26T10:30"); assert.deepEqual(j.map((x) => [x.mid, x.st]), [[205, "52011"]]);
  assert.deepEqual(await run(env, "26T10:31"), []);
  const cards = structuredClone(all); cards[205].posted = true; n = net(cards);
  await run(env, "27T10:15"); assert.match(n.said()[0].text, /Свидетель 10/);
  assert.deepEqual((await run(env, "27T10:30")).map((x) => x.mid), [207]);
});
test("«Не публиковать сегодня»: не выходит, завтра предлагает ту же серию", async () => {
  const env = await on(); const n = net(); await run(env, "26T10:15");
  const RealNow = Date.now; Date.now = () => at("26T10:20");
  try { await press(worker, env, n.said()[0].reply_markup.inline_keyboard[0][0].callback_data); } finally { Date.now = RealNow; }
  assert.match(n.tg("editMessageText").at(-1).text, /сегодня не выйдет/);
  assert.deepEqual(await run(env, "26T10:30"), []);
  const m = net(); await run(env, "27T10:15"); assert.match(m.said()[0].text, /Свидетель 9/);
});
test("включили поздно: сначала те же 15 минут, после окна — только завтра", async () => {
  const env = await on(); let n = net();
  await run(env, "26T12:00"); assert.match(n.said()[0].text, /В 12:15 выложу/); assert.deepEqual((await run(env, "26T12:15")).map((x) => x.mid), [205, 167]);
  const e2 = await on(); n = net(); await run(e2, "26T20:00"); assert.equal(n.said().length, 0);
});
test("выключили после предупреждения — не выходит, даже если включить снова", async () => {
  const env = await on(); net(); await run(env, "26T10:15"); await press(worker, env, "au:on:0"); assert.deepEqual(await run(env, "26T10:30"), []);
  await press(worker, env, "au:on:1"); assert.deepEqual(await run(env, "26T10:31"), []);
});
test("серия запущена, но не вышла: второй раз сама не выкладывается, ждёт решения", async () => {
  const env = await on(); net(); await run(env, "26T10:15"); await run(env, "26T10:30");
  const n = net(); await run(env, "27T10:15"); assert.match(n.said()[0].text, /не отмечена как вышедшая/); assert.deepEqual(await run(env, "27T10:30"), []);
  const [[re], [sk]] = n.said()[0].reply_markup.inline_keyboard;
  await press(worker, env, sk.callback_data); const m = net(); await run(env, "27T10:40"); assert.match(m.said()[0].text, /В 10:55 .*Свидетель 10/);
  assert.match(re.callback_data, /^au:re:main:svid_09$/);
});
test("выложил руками сегодня — бот второй раз в этот аккаунт не публикует", async () => {
  const env = await on(); net(); await run(env, "26T10:15");
  await env.STORE.get().fetch("https://s/", { method: "POST", body: JSON.stringify({ op: "put", key: "auto:man:main", value: { d: "2026-12-26" } }) });
  assert.deepEqual(await run(env, "26T10:30"), []);
});
test("GitHub молчит при выборе — молча повторяет через минуту; пропавшую карточку проверяет дважды, потом берёт следующую", async () => {
  const env = await on(); let n = net(all, { down: true }); await run(env, "26T10:15"); assert.equal(n.said().length, 0);
  n = net(); await run(env, "26T10:16"); assert.match(n.said()[0].text, /В 10:31 .*Свидетель 9/);
  const cards = structuredClone(all); delete cards[205]; const e2 = await on(); n = net(cards);
  await run(e2, "26T10:15"); await run(e2, "26T10:16"); assert.equal(n.said().length, 0); await run(e2, "26T10:18"); assert.match(n.said()[0].text, /Свидетель 10/);
  const e3 = await on(); net(cards); await run(e3, "26T10:15"); n = net(); await run(e3, "26T10:16"); assert.match(n.said()[0].text, /Свидетель 9/);      // файл просто обновляли
});
test("GitHub лёг в момент выхода — серия всё равно запускается по тому, что узнали заранее", async () => {
  const env = await on(); net(); await run(env, "26T10:15"); const n = net(all, { down: "cut" });
  assert.deepEqual((await run(env, "26T10:30")).map((x) => [x.mid, x.st]), [[205, "52011"]]); assert.equal(n.said().filter((x) => /SHM/.test(x.text)).length, 0);
  const e2 = await on(); net(); await run(e2, "26T10:15"); const cards = structuredClone(all); delete cards[205]; const m = net(cards);
  assert.deepEqual(await run(e2, "26T10:30"), []); assert.deepEqual(await run(e2, "26T10:31"), []); assert.match(m.said().at(-1).text, /карточку удалили/);
});
test("запуск не приняли — пробует раз в минуту в том же сообщении; через час говорит, завтра снова", async () => {
  const env = await on({ fail: true }); const n = net(); await run(env, "26T10:15");
  assert.deepEqual((await run(env, "26T10:30")).map((x) => x.ack), [undefined]); assert.deepEqual((await run(env, "26T10:31")).map((x) => x.ack), [900]);
  env.fail = false; assert.equal((await run(env, "26T10:32")).length, 1); assert.deepEqual(await run(env, "26T10:33"), []); assert.equal(n.said().filter((x) => /SHM/.test(x.text)).length, 1);
  const e2 = await on({ fail: true }); const m = net(); await run(e2, "26T10:15"); await run(e2, "26T10:30"); await run(e2, "26T11:31"); assert.ok(m.said().some((x) => /SHM_PROJECT.*за час так и не запустилась \(GitHub ответил 401\)/.test(x.text)));
  assert.deepEqual(await run(e2, "26T11:40"), []); const k = net(); await run(e2, "27T10:15"); assert.match(k.said()[0].text, /выложу в SHM_PROJECT: «Свидетель 9/);
});
test("настоящий воркер: GitHub лежит в 10:30 — задание уходит само, когда он ожил, и только один раз", async () => {
  const env = await on(); net(); await minute(env, "26T10:15"); let n = net(all, { down: true });
  await minute(env, "26T10:30"); assert.equal(n.said().filter((x) => /^⏳ Публикую/.test(x.text)).length, 1);
  await minute(env, "26T10:31"); await minute(env, "26T10:34"); await minute(env, "26T10:35"); assert.equal(n.said().filter((x) => /запущу сам/.test(x.text)).length, 1);
  n = net(); await minute(env, "26T10:36"); await minute(env, "26T10:37"); const j = n.jobs().filter((x) => x.event_type === "tg_voice_post");
  assert.equal(j.length, 1); assert.equal(j[0].client_payload.reply_to_id, 205); assert.equal(n.said().filter((x) => /Публикую/.test(x.text)).length, 0);
});
test("сорвалось до отправки ролика — таймер повторяет через 15 минут, не больше трёх попыток; чужое сообщение не трогает", async () => {
  const env = await on(); net(); await run(env, "26T10:15"); await run(env, "26T10:30");
  const fail = (when, key = "-100:900", secret = "s") => at0(when, async () => { const r = await worker.fetch(new Request("https://x/gate", { method: "POST", headers: { "X-Telegram-Bot-Api-Secret-Token": secret }, body: JSON.stringify({ key, act: "fail" }) }), env, {}); return r.ok ? (await r.json()).again : r.status; });
  assert.equal(await fail("26T10:33", "-100:901"), null); assert.equal(await fail("26T10:33", "-100:900", "x"), 403);
  assert.equal(await fail("26T10:33"), "10:48"); assert.equal(await fail("26T10:34"), null); assert.deepEqual(await run(env, "26T10:47"), []);
  assert.deepEqual((await run(env, "26T10:48")).map((x) => [x.mid, x.ack]), [[205, null]]); assert.equal(await fail("26T10:50"), "11:05");
  assert.equal((await run(env, "26T11:05")).filter((x) => x.mid === 205).length, 1); assert.equal(await fail("26T11:07"), null);
});
test("меню: «Обновить» есть, GitHub лежит — вместо ошибки последние данные, и бот обновит их сам", async () => {
  const env = await on(); let n = net(all, { down: true }); await say(worker, env, KEY.auto); let [m] = n.said();
  assert.ok(!/не ответил/.test(m.text)); assert.match(m.text, /Свидетель 9[\s\S]*Как наушники[\s\S]*Соседний робот[\s\S]*Обновлю сам/); assert.ok(m.reply_markup.inline_keyboard.flat().some((x) => x.callback_data === "au:ref"));
  n = net(all, { down: true }); await minute(env, "26T06:20"); assert.equal(n.tg("editMessageText").length, 0);
  n = net(); await minute(env, "26T06:21"); assert.match(n.tg("editMessageText")[0].text, /Проверено в 06:2/); n = net(); await minute(env, "26T06:22"); assert.equal(n.tg("editMessageText").length, 0);
  n = net(all, { down: true }); await press(worker, env, "au:ref"); assert.match(n.tg("answerCallbackQuery")[0].text, /Обновлю сам/);
  n = net(); await press(worker, env, "au:set"); await minute(env, "26T06:30"); assert.equal(n.tg("editMessageText").length, 1);      // ушёл в настройки — меню поверх них не вылезет
  n = net(); await press(worker, env, "au:ref"); assert.match(n.tg("answerCallbackQuery")[0].text, /^Обновил$/); assert.ok(!n.tg("editMessageText")[0].old);
});
test("Mogg City молчит до 30.12", async () => {
  const env = await on(); let n = net(); await run(env, "29T11:15"); assert.ok(!n.said().some((x) => /Mogg/.test(x.text)));
  n = net(); await run(env, "30T11:15"); assert.ok(n.said().some((x) => /Mogg City: «Соседний робот»/.test(x.text)));
});
test("меню только у владельца; баннер выключается, и реклама вместе с ним", async () => {
  const env = makeEnv(); let n = net(); await say(worker, env, KEY.auto, { id: 7 }); assert.ok(!n.said().some((x) => /Автопубликация:/.test(x.text)));
  n = net(); await press(worker, env, "au:on:1", { id: 7 }); assert.equal(n.tg("editMessageText").length, 0);
  n = net(); await say(worker, env, KEY.auto); assert.match(n.said()[0].text, /ВЫКЛ 🔴[\s\S]*SHM_PROJECT, 10:30[\s\S]*30\.12: Соседний робот/);
  const acc = [{ key: "main", ai: "1" }], p = PLAN[0], c = { has_banner: false };
  assert.equal(stateFor(p, c, { ban: { main: true } }, acc), "52011"); assert.equal(stateFor(p, c, { ban: { main: false } }, acc), "02010");
});
test("настоящий запуск из worker: сообщение с «Отменить» и не больше 10 полей", async () => {
  const env = await on(); const n = net();
  for (const t of ["26T10:15", "26T10:30"]) await minute(env, t);
  const [job] = n.jobs().filter((j) => j.event_type === "tg_voice_post");
  assert.equal(job.client_payload.reply_to_id, 205); assert.equal(job.client_payload.banner, "v2"); assert.equal(job.client_payload.ad_label, true);
  assert.ok(Object.keys(job.client_payload).length <= 10);
  const ack = n.said().find((x) => /^⏳ Публикую/.test(x.text)); assert.equal(ack.reply_markup.inline_keyboard[0][0].callback_data, "cx"); assert.equal(ack.chat_id, -100);
});
test("аккаунты и номера карточек в очереди без повторов", () => {
  const cfg = JSON.parse(readFileSync(new URL("../config/tiktok-accounts.json", import.meta.url), "utf8")), ids = PLAN.flatMap((p) => p.queue.map((q) => q[0]));
  assert.equal(new Set(ids).size, ids.length); for (const p of PLAN) assert.equal(cfg[p.key].name, p.name);
});
test("рабочий аккаунт из AUTO_IDS: инструменты фермы без меню канала, предупреждения только ему, решение одно на двоих", async () => {
  const env = await on({ AUTO_IDS: "77" }); let n = net();
  await say(worker, env, "/start", { id: 77 }); assert.deepEqual(n.said()[0].reply_markup.keyboard, [[{ text: KEY.sh }, { text: KEY.uq }], [{ text: KEY.auto }, { text: KEY.tt }]]);
  n = net(); await say(worker, env, KEY.auto, { id: 77 }); assert.match(n.said()[0].text, /Автопубликация: ВКЛ/);
  n = net(); await say(worker, env, KEY.pay, { id: 77 }); await say(worker, env, KEY.on, { id: 77 }); assert.equal(n.said().length, 0); assert.equal(n.puts().length, 0);
  n = net(); await press(worker, env, "lim:real:10", { id: 77 }); assert.equal(n.tg("editMessageText").length, 0);
  n = net(); await run(env, "26T10:15"); assert.deepEqual(n.said().map((x) => x.chat_id), ["77"]);
  await run(env, "26T10:30"); n = net(); await run(env, "27T10:15"); const [[re]] = n.said()[0].reply_markup.inline_keyboard;
  n = net(); await press(worker, env, re.callback_data, { id: 77 }); assert.match(n.tg("editMessageText")[0].text, /ещё раз/);
  n = net(); await press(worker, env, re.callback_data); assert.match(n.tg("answerCallbackQuery")[0].text, /уже решили/);
});
const rows = (n) => n.tg("editMessageText").at(-1).reply_markup.inline_keyboard.flat();
const set = async (env, ...acts) => { let n; for (const a of acts) { n = net(); await press(worker, env, `au:${a}`); } return n; };
test("предупреждения: время и количество, делят срок поровну", async () => {
  const env = await on(); await set(env, "lead:60", "times:3"); const n = net();
  for (const t of ["26T09:29", "26T09:30", "26T09:31", "26T09:50", "26T10:10", "26T10:20"]) await run(env, t);
  assert.equal(n.said().filter((x) => /SHM_PROJECT/.test(x.text)).length, 3);
  assert.ok(n.said().every((x) => /В (10:30|11:00) выложу/.test(x.text)));
  assert.equal((await run(env, "26T10:30")).length, 1);
});
test("предупреждения выключены: выходит вовремя и молча", async () => {
  const env = await on(); await set(env, "warn:0"); const n = net(); await run(env, "26T10:15"); const j = await run(env, "26T10:30");
  assert.equal(n.said().length, 0); assert.deepEqual(j.map((x) => x.mid), [205]);
});
test("полная автоматизация: ни вопросов, ни кнопок; зависшую серию не повторяет, берёт следующую", async () => {
  const env = await on(); await set(env, "full:1"); let n = net(); await run(env, "26T10:15"); await run(env, "26T10:30"); assert.equal(n.said().length, 0);
  n = net(); await run(env, "27T10:15"); assert.equal(n.said().length, 1); assert.ok(!n.said()[0].reply_markup); assert.match(n.said()[0].text, /беру следующую/);
  assert.deepEqual((await run(env, "27T10:30")).map((x) => x.mid), [207]);
});
test("баннер по каналам; у Mogg City переключателя нет; прежний выбор сохраняется", async () => {
  const env = await on(); const n = await set(env, "set"); const b = rows(n).map((x) => x.text).filter((x) => /Баннер/.test(x));
  assert.deepEqual(b, ["🟩 Баннер V2, SHM_PROJECT: ВКЛ", "⬜️ Баннер V2, 8BitAnim: ВЫКЛ"]);
  await set(env, "ban:main:0", "ban:bit8:1", "ban:town:1"); net(); await run(env, "26T10:45"); assert.deepEqual((await run(env, "26T11:00")).map((x) => x.st), ["02010", "52201"]);
  const old = makeEnv(); old.STORE.m.set("auto:cfg", { on: true, banner: false }); assert.ok(rows(await set(old, "set")).some((x) => /SHM_PROJECT: ВЫКЛ/.test(x.text)));
});
test("лишние строки настроек прячутся, данные кнопок влезают в 64 байта", async () => {
  const env = await on(); assert.equal(rows(await set(env, "set")).length, 17); assert.equal(rows(await set(env, "warn:0")).length, 9); assert.equal(rows(await set(env, "full:1")).length, 8);
  assert.ok(rows(await set(env, "full:0", "warn:1")).every((x) => Buffer.byteLength(x.callback_data) <= 64));
  assert.match((await set(env, "back")).tg("editMessageText")[0].text, /Автопубликация: ВКЛ/);
  assert.equal((await set(env, "lead:7")).tg("editMessageText").length, 0);
});
test("статистика кнопкой: ответ в эту же личку, чужим недоступна", async () => {
  const env = makeEnv(); env.AUTO_IDS = "77"; let n = net(); await say(worker, env, KEY.tt, { id: 77 });
  assert.deepEqual(n.jobs(), [{ event_type: "tg_statvideo", client_payload: { chat_id: 77, ack_id: 1, private: true } }]);
  n = net(); await say(worker, env, KEY.tt, { id: 5 }); assert.equal(n.jobs().length, 0);
});
test("запуск завис на GitHub и до ролика не дошёл — бот сам запускает ещё раз; ушедший и отменённый не повторяет", async () => {
  const launched = async () => { const env = await on(); net(); await minute(env, "26T10:15"); const n = net(); await minute(env, "26T10:30"); return [env, n.jobs().filter((j) => j.event_type === "tg_voice_post")[0].client_payload.ack_id]; };
  const pub = async (env, when) => { const n = net(); await minute(env, when); return n.jobs().filter((j) => j.event_type === "tg_voice_post" && j.client_payload.reply_to_id === 205); };
  let [env] = await launched(); assert.equal((await pub(env, "26T10:45")).length, 0); assert.equal((await pub(env, "26T10:51")).length, 0);
  assert.equal(env.STORE.m.get("gate:-100:1").v, "cancel"); assert.equal((await pub(env, "26T10:52")).length, 1);
  for (const v of ["go:7", "cancel"]) { const [e2, ack] = await launched(); e2.STORE.m.set(`gate:-100:${ack}`, { v, at: 0 }); await pub(e2, "26T10:51"); assert.equal((await pub(e2, "26T10:52")).length, 0); }
});
test("пометка ИИ по каналам: сначала как у аккаунта, выбор уходит в публикацию", async () => {
  const env = await on(), marks = (n) => rows(n).map((x) => x.text).filter((x) => /Пометка ИИ/.test(x));
  assert.deepEqual(marks(await set(env, "set")), ["🤖 Пометка ИИ, SHM_PROJECT: ВКЛ", "⬜️ Пометка ИИ, 8BitAnim: ВЫКЛ", "⬜️ Пометка ИИ, Mogg City: ВЫКЛ"]);
  assert.deepEqual(marks(await set(env, "ai:main:0", "ai:bit8:1")).slice(0, 2), ["⬜️ Пометка ИИ, SHM_PROJECT: ВЫКЛ", "🤖 Пометка ИИ, 8BitAnim: ВКЛ"]);
  net(); await run(env, "26T10:45"); assert.deepEqual((await run(env, "26T11:00")).map((x) => x.st), ["52001", "02210"]);
});
