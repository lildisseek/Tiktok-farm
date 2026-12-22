// node --test tests/  — реакции на карточку серии: 👎 удаляет, 👍 публикует, остальное не трогаем
import test from "node:test";
import assert from "node:assert/strict";
import worker from "../bot/worker.js";

const env = { GH_REPO: "o/r", TG_CHAT_ID: "-100", TG_WEBHOOK_SECRET: "s", TG_BOT_TOKEN: "t", GH_PAT: "p" };
const e = (...x) => x.map((emoji) => ({ type: "emoji", emoji }));

async function react({ mid = 121, old = [], now = [], status = "creator", chat = -100, user = { id: 7 }, actor_chat, gh = 204 }) {
  const calls = [];
  globalThis.fetch = async (url, opt = {}) => {
    const body = opt.body ? JSON.parse(opt.body) : null;
    calls.push({ url: String(url), body });
    const ok = (j, s = 200) => new Response(s === 204 ? null : JSON.stringify(j), { status: s });
    if (String(url).includes("/releases/tags/")) return ok({ assets: [{ name: "msg_121.json" }, { name: "msg_122.json" }] });
    if (String(url).endsWith("/getChatMember")) return ok({ ok: true, result: { status } });
    if (String(url).endsWith("/sendMessage")) return ok({ ok: true, result: { message_id: 500, message_thread_id: 4 } });
    if (String(url).endsWith("/dispatches")) return ok({}, gh);
    return ok({ ok: true, result: {} });
  };
  const req = new Request("https://x/", {
    method: "POST", headers: { "X-Telegram-Bot-Api-Secret-Token": "s" },
    body: JSON.stringify({ message_reaction: { chat: { id: chat }, message_id: mid, user, actor_chat, old_reaction: old, new_reaction: now } }),
  });
  const r = await worker.fetch(req, env, {});
  assert.equal(r.status, 200);
  return { calls, sent: calls.filter((c) => c.url.endsWith("/dispatches")).map((c) => c.body), said: calls.filter((c) => /sendMessage|editMessageText/.test(c.url)).map((c) => c.body.text) };
}

test("👎 от админа на карточку — запускает удаление", async () => {
  const { sent } = await react({ now: e("👎") });
  assert.deepEqual(sent, [{ event_type: "tg_delete", client_payload: { chat_id: -100, message_id: 121, ack_id: 500 } }]);
});
test("👍 сменили на 👎 — удаление, а не публикация", async () => {
  const { sent } = await react({ old: e("👍"), now: e("👎") });
  assert.deepEqual(sent.map((x) => x.event_type), ["tg_delete"]);
});
test("👍 по-прежнему публикует", async () => {
  const { sent } = await react({ now: e("👍") });
  assert.deepEqual(sent.map((x) => x.event_type), ["tg_voice_post"]);
});
test("👎 сменили на 👍 или сняли — ничего", async () => {
  assert.equal((await react({ old: e("👎"), now: e("👍") })).sent.length, 0);
  assert.equal((await react({ old: e("👎"), now: [] })).sent.length, 0);
});
test("👎 на обычное сообщение рядом с карточкой — ничего", async () => {
  for (const mid of [120, 123]) {
    const r = await react({ mid, now: e("👎") });
    assert.equal(r.sent.length, 0);
    assert.equal(r.said.length, 0);
  }
});
test("👎 не от админа — отказ", async () => {
  const r = await react({ now: e("👎"), status: "member" });
  assert.equal(r.sent.length, 0);
  assert.match(r.said[0], /только админы/);
});
test("👎 от анонимного админа — удаляет", async () => {
  const r = await react({ now: e("👎"), user: undefined, actor_chat: { id: -100 }, status: "left" });
  assert.deepEqual(r.sent.map((x) => x.event_type), ["tg_delete"]);
});
test("👎 в чужом чате и реакция бота — ничего", async () => {
  assert.equal((await react({ now: e("👎"), chat: -200 })).calls.length, 0);
  assert.equal((await react({ now: e("👎"), user: { id: 1, is_bot: true } })).sent.length, 0);
});
test("GitHub не принял — пишет, что ничего не удалено", async () => {
  assert.match((await react({ now: e("👎"), gh: 403 })).said[1], /ничего не удалено/);
});
test("👍: сразу не обещает публикацию — предупреждает про вопрос о баннере", async () => {
  const { said } = await react({ now: e("👍") });
  assert.match(said[0], /баннер/);
  assert.doesNotMatch(said[0], /Публикую/);
});
