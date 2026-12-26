// Автопубликация: предупреждение за 15 минут, выход по времени, отмена, защита от двойного выхода
import test from "node:test";
import assert from "node:assert/strict";
import { readFileSync } from "node:fs";
import { autoTick, PLAN, stateFor } from "../bot/auto.js";
import worker from "../bot/worker.js";
import { KEY } from "../bot/windrop.js";
import { makeEnv, net as base, say, press } from "./fake.mjs";

const at = (s) => Date.parse(`2026-12-${s}:00+03:00`);
const all = Object.fromEntries(PLAN.flatMap((p) => p.queue.map(([id, mid, title]) => [mid, { id, title, has_banner: false }])));
// GitHub с карточками поверх общей подмены сети
function net(cards = all, { gh = 204, down = false } = {}) {
  const n = base(), inner = globalThis.fetch;
  globalThis.fetch = async (url, opt) => {
    url = String(url);
    if (url.includes("/releases/tags/voice-staging")) return down ? new Response("", { status: 502 }) : Response.json({ id: 1, assets: Object.keys(cards).map((m) => ({ name: `msg_${m}.json`, browser_download_url: `https://dl/${m}` })) });
    if (url.startsWith("https://dl/")) return Response.json(cards[url.slice(11)]);
    const r = await inner(url, opt);
    return url.endsWith("/dispatches") && gh !== 204 ? new Response("", { status: gh }) : r;
  };
  return n;
}
// Таймер с подставным запуском: что и когда ушло бы в публикацию
const run = async (env, when) => {
  const jobs = [];
  await autoTick(at(when), env, {
    acc: [{ key: "main", ai: "1" }, { key: "town", ai: "0" }, { key: "bit8", ai: "0" }], words: (st) => st,
    cards: async () => { const r = await fetch("https://api.github.com/repos/o/r/releases/tags/voice-staging"); const a = r.ok ? (await r.json()).assets.map((x) => x.name) : [];
      return async (mid) => (!a.length ? null : a.includes(`msg_${mid}.json`) ? (await fetch(`https://dl/${mid}`)).json() : undefined); },
    launch: async (e, j) => { jobs.push(j); return env.fail ? { ok: false, status: 500 } : { ok: true }; },
  });
  return jobs;
};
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
test("GitHub молчит — очередь не теряется; удалённая карточка пропускается", async () => {
  const env = await on(); net(all, { down: true }); await run(env, "26T10:15");
  let n = net(); await run(env, "26T10:16"); assert.match(n.said()[0].text, /В 10:31 .*Свидетель 9/);
  const cards = structuredClone(all); delete cards[205]; const e2 = await on(); n = net(cards); await run(e2, "26T10:15"); assert.match(n.said()[0].text, /Свидетель 10/);
});
test("публикацию не приняли — говорит об этом и завтра пробует снова", async () => {
  const env = await on({ fail: true }); const n = net(); await run(env, "26T10:15"); await run(env, "26T10:30"); assert.match(n.said().at(-1).text, /не запустилась/);
  const m = net(); await run(env, "27T10:15"); assert.match(m.said()[0].text, /выложу в SHM_PROJECT: «Свидетель 9/);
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
  const env = await on(), RealSet = globalThis.setTimeout; const n = net();
  for (const t of ["26T10:15", "26T10:30"]) {
    const w = []; globalThis.setTimeout = (f) => (f(), 0); const now = Date.now; let k = at(t); Date.now = () => (k += 30000);
    try { await worker.scheduled({ cron: "* * * * *", scheduledTime: at(t) }, env, { waitUntil: (p) => w.push(p) }); await Promise.all(w); } finally { globalThis.setTimeout = RealSet; Date.now = now; }
  }
  const [job] = n.jobs().filter((j) => j.event_type === "tg_voice_post");
  assert.equal(job.client_payload.reply_to_id, 205); assert.equal(job.client_payload.banner, "v2"); assert.equal(job.client_payload.ad_label, true);
  assert.ok(Object.keys(job.client_payload).length <= 10);
  const ack = n.said().find((x) => /^⏳ Публикую/.test(x.text)); assert.equal(ack.reply_markup.inline_keyboard[0][0].callback_data, "cx"); assert.equal(ack.chat_id, -100);
});
test("аккаунты и номера карточек в очереди без повторов", () => {
  const cfg = JSON.parse(readFileSync(new URL("../config/tiktok-accounts.json", import.meta.url), "utf8")), ids = PLAN.flatMap((p) => p.queue.map((q) => q[0]));
  assert.equal(new Set(ids).size, ids.length); for (const p of PLAN) assert.equal(cfg[p.key].name, p.name);
});
test("второй человек: только автопубликация, предупреждения приходят обоим, решение одно на двоих", async () => {
  const env = await on({ AUTO_IDS: "77" }); let n = net();
  await say(worker, env, "/start", { id: 77 }); assert.deepEqual(n.said()[0].reply_markup.keyboard, [[{ text: KEY.auto }], [{ text: KEY.tt }]]);
  n = net(); await say(worker, env, KEY.auto, { id: 77 }); assert.match(n.said()[0].text, /Автопубликация: ВКЛ/);
  n = net(); await say(worker, env, KEY.pay, { id: 77 }); await say(worker, env, KEY.on, { id: 77 }); assert.equal(n.said().length, 0); assert.equal(n.puts().length, 0);
  n = net(); await press(worker, env, "lim:real:10", { id: 77 }); assert.equal(n.tg("editMessageText").length, 0);
  n = net(); await run(env, "26T10:15"); assert.deepEqual(n.said().map((x) => x.chat_id), ["42", "77"]);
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
  const env = await on(); assert.equal(rows(await set(env, "set")).length, 13); assert.equal(rows(await set(env, "warn:0")).length, 5); assert.equal(rows(await set(env, "full:1")).length, 4);
  assert.ok(rows(await set(env, "full:0", "warn:1")).every((x) => Buffer.byteLength(x.callback_data) <= 64));
  assert.match((await set(env, "back")).tg("editMessageText")[0].text, /Автопубликация: ВКЛ/);
  assert.equal((await set(env, "lead:7")).tg("editMessageText").length, 0);
});
test("статистика кнопкой: ответ в эту же личку, чужим недоступна", async () => {
  const env = makeEnv(); env.AUTO_IDS = "77"; let n = net(); await say(worker, env, KEY.tt, { id: 77 });
  assert.deepEqual(n.jobs(), [{ event_type: "tg_statvideo", client_payload: { chat_id: 77, ack_id: 1, private: true } }]);
  n = net(); await say(worker, env, KEY.tt, { id: 5 }); assert.equal(n.jobs().length, 0);
});
