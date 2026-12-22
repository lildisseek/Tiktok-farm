// Кнопки пересылки постов в личке: только владелец, состояние сохраняется, включение запускает отправку
import test from "node:test";
import assert from "node:assert/strict";
import worker from "../bot/worker.js";
const env = { GH_REPO: "o/r", TG_CHAT_ID: "-100", TG_WEBHOOK_SECRET: "s", TG_BOT_TOKEN: "t", GH_PAT: "p", OWNER_ID: "42" };
async function say(text, { id = 42, type = "private", on = null, put = [200] } = {}) {
  const calls = []; let n = 0;
  globalThis.fetch = async (url, opt = {}) => {
    const body = opt.body ? JSON.parse(opt.body) : null; url = String(url); calls.push({ url, body, method: opt.method });
    if (url.includes("/contents/channel/state.json")) {
      if (opt.method === "PUT") return new Response("{}", { status: put[Math.min(n++, put.length - 1)] });
      return on === null ? new Response("{}", { status: 404 }) : new Response(JSON.stringify({ sha: "x", content: btoa(JSON.stringify({ on })) }));
    }
    if (url.endsWith("/dispatches")) return new Response(null, { status: 204 });
    return new Response(JSON.stringify({ ok: true, result: { message_id: 1 } }));
  };
  await worker.fetch(new Request("https://x/", { method: "POST", headers: { "X-Telegram-Bot-Api-Secret-Token": "s" },
    body: JSON.stringify({ message: { message_id: 5, chat: { id: type === "private" ? id : -100, type }, from: { id }, text } }) }), env, {});
  return { said: calls.filter((c) => c.url.endsWith("/sendMessage")).map((c) => c.body), puts: calls.filter((c) => c.method === "PUT"),
    events: calls.filter((c) => c.url.endsWith("/dispatches")).map((c) => c.body.event_type) };
}
test("/start владельца — две кнопки и состояние", async () => {
  const r = await say("/start", { on: true });
  assert.deepEqual(r.said[0].reply_markup.keyboard.flat().map((b) => b.text), ["🟢 Включить пересылку", "🔴 Отключить пересылку"]);
  assert.match(r.said[0].text, /включена 🟢/);
});
test("включение сохраняет и запускает отправку, с повтором при 409", async () => {
  const r = await say("🟢 Включить пересылку", { on: false, put: [409, 200] });
  assert.equal(r.puts.length, 2);
  assert.deepEqual(JSON.parse(atob(r.puts[1].body.content)), { on: true });
  assert.deepEqual(r.events, ["tg_channel"]);
});
test("отключение ничего не запускает", async () => {
  const r = await say("🔴 Отключить пересылку", { on: true });
  assert.deepEqual(JSON.parse(atob(r.puts[0].body.content)), { on: false });
  assert.deepEqual(r.events, []);
});
test("ошибка GitHub — честный ответ", async () => {
  const r = await say("🟢 Включить пересылку", { on: false, put: [500] });
  assert.match(r.said[0].text, /Не смог сохранить/); assert.deepEqual(r.events, []);
});
test("чужой человек и группа кнопок не получают", async () => {
  for (const o of [{ id: 7 }, { type: "supergroup" }]) {
    const r = await say("🟢 Включить пересылку", o); assert.equal(r.puts.length + r.events.length + r.said.length, 0);
    assert.ok((await say("/start", o)).said.every((x) => !x.reply_markup));
  }
});

test("отметка поста: владелец — удаляет и помечает, чужой — ничего", async () => {
  for (const [id, want] of [[42, ["deleteMessage", "editMessageText", "answerCallbackQuery"]], [7, ["answerCallbackQuery"]]]) {
    const calls = [];
    globalThis.fetch = async (u, o) => { calls.push([String(u).split("/").pop(), JSON.parse(o.body)]); return new Response(JSON.stringify({ ok: true })); };
    await worker.fetch(new Request("https://x/", { method: "POST", headers: { "X-Telegram-Bot-Api-Secret-Token": "s" }, body: JSON.stringify({ callback_query: {
      id: "q", from: { id }, data: "fwd:ok:15", message: { message_id: 16, chat: { id, type: "private" }, text: "☝️ ЗАНОС" } } }) }), env, {});
    assert.deepEqual(calls.map((c) => c[0]), want);
    if (id === 42) { assert.equal(calls[0][1].message_id, 15); assert.equal(calls[1][1].text, "✅ Опубликован: ЗАНОС"); }
  }
});
