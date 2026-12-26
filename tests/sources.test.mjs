// Видео из других групп: «Maker.GPT analytics» — сразу в ферму (8BitAnim), остальное — с вопросом
import test from "node:test";
import assert from "node:assert/strict";
import worker from "../bot/worker.js";
const env = { GH_REPO: "o/r", TG_CHAT_ID: "-100", TG_WEBHOOK_SECRET: "s", TG_BOT_TOKEN: "t", GH_PAT: "p", OWNER_ID: "42", BIG_FILES: "0" };
const b64 = (x) => btoa(String.fromCharCode(...new TextEncoder().encode(JSON.stringify(x))));
let chat = -900;
async function say(msg, { list = null, gh = 204, big = "0" } = {}) {
  const calls = [], id = --chat;                       // новый чат на каждый случай: список источников воркер помнит минуту
  const src = (list || [{ thread_id: 5, forum: true, title: "сборник" }]).map((x) => ({ chat_id: id, ...x }));
  globalThis.fetch = async (url, opt = {}) => {
    url = String(url);
    const body = opt.body ? JSON.parse(opt.body) : null;
    calls.push({ url, body, method: opt.method });
    if (url.includes("/contents/bot/sources.json")) return opt.method === "PUT" ? new Response("{}") : new Response(JSON.stringify({ sha: "x", content: b64(src) }));
    if (url.endsWith("/dispatches")) return new Response(null, { status: gh });
    if (url.endsWith("/getChatMember")) return new Response(JSON.stringify({ ok: true, result: { status: "administrator" } }));
    return new Response(JSON.stringify({ ok: true, result: { message_id: 77 } }));
  };
  const now = Date.now; Date.now = () => now() + 1e6 * -chat;      // кэш списка протух
  try {
    await worker.fetch(new Request("https://x/", { method: "POST", headers: { "X-Telegram-Bot-Api-Secret-Token": "s" },
      body: JSON.stringify({ message: { message_id: 9, message_thread_id: 5, chat: { id, type: "supergroup", title: "сборник", is_forum: true }, from: { id: 1, first_name: "Влад" }, ...msg } }) }), { ...env, BIG_FILES: big }, {});
  } finally { Date.now = now; }
  return { said: calls.filter((c) => c.url.endsWith("/sendMessage")).map((c) => c.body), sent: calls.filter((c) => c.url.endsWith("/dispatches")).map((c) => c.body),
    saved: calls.filter((c) => c.method === "PUT").map((c) => JSON.parse(new TextDecoder().decode(Uint8Array.from(atob(c.body.content), (q) => q.charCodeAt(0)))))[0] };
}
const video = { video: { file_id: "F", file_size: 5e6 }, caption: "Рыцарь и дракон" };
const topic = (name) => ({ reply_to_message: { message_id: 5, forum_topic_created: { name } } });

test("обычная подключённая тема — вопрос, в ферму ничего не ушло", async () => {
  const r = await say(video);
  assert.equal(r.sent.length, 0);
  assert.deepEqual(r.said[0].reply_markup.inline_keyboard[0].map((b) => b.callback_data), ["farm:yes", "farm:no"]);
});
test("тема «Maker.GPT analytics» — сразу в ферму, без вопроса, аккаунт 8BitAnim", async () => {
  for (const name of ["Maker.GPT Analytics", "maker gpt", "MakerGPT аналитика"]) {
    const r = await say({ ...video, ...topic(name), message_thread_id: 6 });      // тема может быть и не подключена сама — группа уже наша
    assert.equal(r.said.length, 1);
    assert.ok(!r.said[0].reply_markup && /8BitAnim/.test(r.said[0].text), name);
    const p = r.sent[0].client_payload;
    assert.deepEqual([r.sent[0].event_type, p.account, p.quiet, p.external, p.file_id, p.message_id, p.ack_id, p.note], ["tg_video", "bit8", true, true, "F", 9, 77, "Рыцарь и дракон"]);
    assert.ok(Object.keys(p).length <= 10);
  }
});
test("в той же теме чужое видео — вопрос, а присланное или пересланное от Maker.GPT — сразу", async () => {
  assert.equal((await say({ ...video, ...topic("Разное") })).sent.length, 0);
  for (const m of [{ forward_origin: { type: "channel", chat: { title: "Maker.GPT analytics" } } }, { forward_origin: { type: "hidden_user", sender_user_name: "maker.gpt" } }, { from: { id: 5, first_name: "Maker GPT", is_bot: true } }])
    assert.equal((await say({ ...video, ...topic("Разное"), ...m })).sent[0].client_payload.account, "bit8");
});
test("чужая группа с таким именем темы бота не трогает", async () => {
  const r = await say({ ...video, ...topic("Maker.GPT analytics") }, { list: [{ chat_id: -5, thread_id: 5, forum: true }] });
  assert.equal(r.sent.length + r.said.length, 0);
});
test("/farmhere 8bit — тема забирается сразу; просто /farmhere — с вопросом", async () => {
  let r = await say({ text: "/farmhere 8bit", ...topic("Ролики") }, { list: [] });
  assert.deepEqual([r.saved[0].auto, r.saved[0].account, r.saved[0].topic], [true, "bit8", "Ролики"]);
  assert.match(r.said[0].text, /сразу, без вопроса/);
  r = await say({ text: "/farmhere", ...topic("Ролики") }, { list: [] });
  assert.deepEqual([r.saved[0].auto, r.saved[0].account], [undefined, undefined]);
  r = await say(video, { list: [{ thread_id: 5, forum: true, auto: true, account: "bit8" }] });
  assert.equal(r.sent[0].client_payload.account, "bit8");
});
test("больше 20 МБ без ключей Телеграма — честно говорит; с ключами — забирает; отказ GitHub виден", async () => {
  const big = { video: { file_id: "F", file_size: 5e7 }, ...topic("Maker.GPT") };
  let r = await say(big);
  assert.equal(r.sent.length, 0);
  assert.match(r.said[0].text, /20 МБ/);
  assert.equal((await say(big, { big: "1" })).sent.length, 1);
  r = await say({ ...video, ...topic("Maker.GPT") }, { gh: 403 });
  assert.match(r.said[1].text, /не ушло/);
});
