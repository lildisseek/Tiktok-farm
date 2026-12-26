// «🩺 Тень и прогноз»: выбор аккаунта, ник и ссылка, проверка каждого поста через час и через четыре
import test from "node:test";
import assert from "node:assert/strict";
import worker from "../bot/worker.js";
import { KEY } from "../bot/windrop.js";
import { makeEnv, net, say, press, cron } from "./fake.mjs";

const at = (s) => Date.parse(`2026-12-${s}:00+03:00`);
const atTime = async (when, f) => { const now = Date.now; Date.now = () => at(when); try { return await f(); } finally { Date.now = now; } };
const jobs = (n) => n.jobs().filter((j) => j.event_type === "tg_shadow").map((j) => j.client_payload);

test("кнопка: все наши аккаунты на выбор, каждый запускает проверку с ответом в эту же личку", async () => {
  const env = makeEnv(); let n = net(); await say(worker, env, KEY.sh); const b = n.said()[0].reply_markup.inline_keyboard.flat();
  assert.deepEqual(b.map((x) => x.text), ["👤 SHM_PROJECT", "👤 Mogg City", "👤 8BitAnim", "📋 Все мои аккаунты"]);
  n = net(); await press(worker, env, b[0].callback_data); assert.deepEqual(jobs(n), [{ chat_id: 42, ack_id: 1, who: "shm_project" }]); assert.match(n.said()[0].text, /Проверяю @shm_project/);
  n = net(); await press(worker, env, b[3].callback_data); assert.equal(jobs(n)[0].who, "all");
  n = net(); await press(worker, { ...env, AUTO_IDS: "77" }, b[0].callback_data, { id: 77 }); assert.equal(jobs(n)[0].chat_id, 77);
  n = net(); await press(worker, env, b[0].callback_data, { id: 77 }); assert.equal(n.jobs().length, 0); await press(worker, env, "sh:a:a b;c"); assert.equal(n.jobs().length, 0);
  n = net(); await say(worker, { ...env, AUTO_IDS: "77" }, KEY.sh, { id: 77 }); assert.match(n.said()[0].text, /Кого проверить/);
  n = net(); await say(worker, { ...env, AUTO_IDS: "77" }, KEY.sh, { id: 78 }); assert.equal(n.said().length, 0);
});
test("ник или ссылка сразу после кнопки — проверка; без кнопки выплата, калькулятор и уникализация работают как раньше", async () => {
  const env = makeEnv(), ask = async (t) => { net(); await say(worker, env, KEY.sh); const n = net(); await say(worker, env, t); return jobs(n)[0]; };
  assert.equal((await ask("@some_user")).who, "some_user"); assert.equal((await ask("mogglox")).who, "mogglox");
  assert.deepEqual(await ask("https://www.tiktok.com/@someone/video/7722943027840355623?lang=ru"), { chat_id: 42, ack_id: 1, who: "someone", video: "7722943027840355623" });
  assert.equal((await ask("https://www.tiktok.com/@someone")).who, "someone");
  net(); await say(worker, env, KEY.sh); let n = net(); await say(worker, env, "9400"); assert.equal(jobs(n).length, 0); assert.ok(n.said().length);
  env.STORE.m.delete("sh:await:42"); n = net(); await say(worker, env, "@ник 817 9400"); assert.equal(jobs(n).length, 0);
  n = net(); await say(worker, env, "https://www.tiktok.com/@shm_project/video/7722943027840355623"); assert.equal(jobs(n).length, 0);
  const b = n.said()[0].reply_markup.inline_keyboard.flat().at(-1); assert.match(b.text, /Проверить на тень/); assert.ok(Buffer.byteLength(b.callback_data) <= 64);
  n = net(); await press(worker, env, b.callback_data); assert.deepEqual(jobs(n)[0], { chat_id: 42, ack_id: 1, who: "shm_project", video: "7722943027840355623" });
  n = net(); await say(worker, env, "https://www.tiktok.com/@someone/video/7722943027840355623"); assert.match(n.said()[0].text, /только ролики своих/); assert.match(n.said()[0].reply_markup.inline_keyboard[0][0].text, /тень/);
});
test("пост вышел — проверка через час и через четыре, один раз каждая; выключатель в настройках", async () => {
  const done = (env, acc) => worker.fetch(new Request("https://x/gate", { method: "POST", headers: { "X-Telegram-Bot-Api-Secret-Token": "s" }, body: JSON.stringify({ key: "-100:900", act: "done", acc }) }), env, {});
  const env = { ...makeEnv(), AUTO_IDS: "77" }; net(); await atTime("26T10:33", () => done(env, "main"));
  let n = net(); await cron(worker, env, at("26T11:30")); assert.equal(jobs(n).length, 0);
  n = net(); await cron(worker, env, at("26T11:33")); const [j] = jobs(n); assert.deepEqual([j.who, j.n, j.auto, j.chats], ["shm_project", 1, 1, "77"]); assert.equal(j.since, at("26T10:18") / 1000);
  n = net(); await cron(worker, env, at("26T11:34")); assert.equal(jobs(n).length, 0);
  n = net(); await cron(worker, env, at("26T14:33")); assert.equal(jobs(n)[0].n, 2); n = net(); await cron(worker, env, at("26T14:34")); assert.equal(jobs(n).length, 0);
  net(); await press(worker, env, "au:chk:0"); await atTime("26T15:00", () => done(env, "main")); n = net(); await cron(worker, env, at("26T16:01")); assert.equal(jobs(n).length, 0);
  net(); await press(worker, env, "au:chk:1"); await atTime("26T15:00", () => done(env, "чужой")); n = net(); await cron(worker, env, at("26T16:01")); assert.equal(jobs(n).length, 0);
});
test("команды /shadow и /uniq делают то же, что кнопки", async () => {
  const env = makeEnv(); let n = net(); await say(worker, env, "/shadow"); assert.match(n.said()[0].text, /Кого проверить/); n = net(); await say(worker, env, "/uniq"); assert.match(n.said()[0].text, /Пришли ссылку/);
});
