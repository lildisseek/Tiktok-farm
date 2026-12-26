// Кнопка «Отменить» под «Публикую…»: кто первым занял сообщение — отмена или публикация, тот и прав
import test from "node:test";
import assert from "node:assert/strict";
import worker from "../bot/worker.js";
import { runJobs } from "../bot/github.js";
import { makeEnv, net, update } from "./fake.mjs";

const MSG = { message_id: 500, chat: { id: -100, type: "supergroup" }, message_thread_id: 4 };
const press = (env, data, text, chat = -100) =>
  update(worker, env, { callback_query: { id: "q", from: { id: 7, first_name: "Ш" }, data, message: { ...MSG, chat: { id: chat, type: "supergroup" }, text } } });
const gate = async (env, act, { key = "-100:500", secret = "s" } = {}) => {
  const r = await worker.fetch(new Request("https://x/gate", { method: "POST", headers: { "X-Telegram-Bot-Api-Secret-Token": secret }, body: JSON.stringify({ key, act }) }), env, {});
  return r.ok ? (await r.json()).v : r.status;
};
const PANEL = "🎬 Свидетель — серия 8, «Под кроватью»\nЕщё не опубликована.";

test("«Опубликовать» ставит кнопку «Отменить»; нажали — серия не выйдет, и публикация это видит", async () => {
  const env = makeEnv(); let n = net();
  await press(env, "pn:go:121:0100", PANEL);
  assert.equal(n.jobs().length, 1);
  const wait = n.tg("editMessageText")[0], b = wait.reply_markup.inline_keyboard.flat();
  assert.match(wait.text, /^⏳ Публикую/); assert.deepEqual(b.map((x) => x.text), ["✖️ Отменить"]);
  assert.equal(await gate(env, "peek"), null);
  n = net(); await press(env, b[0].callback_data, wait.text);
  const [e] = n.tg("editMessageText");
  assert.match(e.text, /Отменено.*«Свидетель — серия 8, «Под кроватью»» не опубликована/s); assert.match(e.text, /сними 👍/); assert.ok(!e.reply_markup);
  assert.equal(n.tg("answerCallbackQuery").length, 1); assert.equal(n.jobs().length, 0);
  assert.equal(await gate(env, "peek"), "cancel"); assert.equal(await gate(env, "go"), "cancel");
});
test("ролик уже ушёл — отмена честно говорит, что поздно", async () => {
  const env = makeEnv(); assert.equal(await gate(env, "go"), "go"); assert.equal(await gate(env, "go"), "go");
  const n = net(); await press(env, "cx", "⏳ Публикую «Серия» в TikTok (SHM_PROJECT): …");
  assert.equal(n.tg("editMessageText").length, 0); const [a] = n.tg("answerCallbackQuery"); assert.match(a.text, /Поздно/); assert.equal(a.show_alert, true);
});
test("нажали одновременно — выигрывает кто-то один", async () => {
  for (let i = 0; i < 20; i++) {
    const env = makeEnv(), n = net();
    const [, v] = await Promise.all([press(env, "cx", "⏳ Публикую «Серия» в TikTok (SHM_PROJECT): …"), gate(env, "go")]);
    assert.equal(n.tg("editMessageText").length, v === "cancel" ? 1 : 0);
  }
});
test("ответ на вопрос про баннер тоже можно отменить", async () => {
  const env = makeEnv(); let n = net(); await press(env, "bn:v2", "❗️ Серия ещё не опубликована");
  assert.deepEqual(n.tg("editMessageText")[0].reply_markup.inline_keyboard.flat().map((x) => x.callback_data), ["cx"]);
  n = net(); await press(env, "cx", n.tg("editMessageText")[0]?.text || "⏳ Вставляю новый баннер V2 в середину и публикую в TikTok…");
  assert.match(n.tg("editMessageText")[0].text, /Отменено.*Серия не опубликована/s);
});
test("чужая группа, чужой секрет и битые запросы ничего не меняют; GitHub отказал — кнопки нет", async () => {
  const env = makeEnv(); let n = net(); await press(env, "cx", "⏳", -200); assert.equal(n.tg("editMessageText").length, 0); assert.equal(await gate(env, "peek", { key: "-200:500" }), null);
  assert.equal(await gate(env, "go", { secret: "x" }), 403); assert.equal(await gate(env, "go", { key: "a:b" }), 400); assert.equal(await gate(env, "cancel"), 400);
  n = net(); const f = globalThis.fetch;
  globalThis.fetch = async (u, o) => (String(u).endsWith("/dispatches") ? new Response("{}", { status: 403 }) : f(u, o));
  await press(env, "pn:go:121:0100", PANEL);
  const last = n.tg("editMessageText").at(-1); assert.match(last.text, /не принял запуск/); const [b] = last.reply_markup.inline_keyboard.flat(); assert.match(b.text, /Повторить/);
  assert.equal(await gate(env, "go"), "go"); n = net(); await press(env, b.callback_data, last.text);                               // место занял прошлый запуск, повтор его освобождает
  assert.equal(n.jobs().length, 1); assert.match(n.tg("editMessageText")[0].text, /^⏳ Публикую «Свидетель — серия 8, «Под кроватью»»/); assert.equal(await gate(env, "peek"), null);
});
test("GitHub лежит — нажатие не пропадает: задание уходит само, когда он ожил", async () => {
  const env = makeEnv(); let n = net(); const f = globalThis.fetch;
  globalThis.fetch = async (u, o) => (String(u).endsWith("/dispatches") ? new Response("{}", { status: 503 }) : f(u, o));
  await press(env, "pn:go:121:0100", PANEL); assert.ok(!n.tg("editMessageText").some((x) => /❌/.test(x.text)));
  n = net(); await runJobs(env); assert.deepEqual(n.jobs().map((j) => [j.event_type, j.client_payload.reply_to_id]), [["tg_voice_post", 121]]); n = net(); await runJobs(env); assert.equal(n.jobs().length, 0);
  const e2 = makeEnv(); globalThis.fetch = async (u, o) => (String(u).endsWith("/dispatches") ? new Response("{}", { status: 503 }) : f(u, o)); await press(e2, "pn:go:121:0100", PANEL);
  n = net(); await runJobs(e2, Date.now() + 4 * 3600e3); assert.equal(n.jobs().length, 0); assert.match(n.said()[0].text, /три часа/);
});
test("GitHub принял задание дважды — публикует только первый запуск", async () => {
  const env = makeEnv(), go = async (run) => (await (await worker.fetch(new Request("https://x/gate", { method: "POST", headers: { "X-Telegram-Bot-Api-Secret-Token": "s" }, body: JSON.stringify({ key: "-100:500", act: "go", run }) }), env, {})).json()).v;
  assert.equal(await go("11"), "go:11"); assert.equal(await go("12"), "go:11"); assert.equal(await go("11"), "go:11"); assert.equal(await gate(env, "peek"), "go:11");
  const n = net(); await press(env, "cx", "⏳ Публикую «Серия» в TikTok (SHM_PROJECT): …"); assert.match(n.tg("answerCallbackQuery")[0].text, /Поздно/);
});
