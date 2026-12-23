import test from "node:test";
import assert from "node:assert/strict";
import { watchWins } from "../bot/worker.js";
const T = Date.parse("2026-12-23T00:00:00Z");
const win = (key, sec, multiplier, extra = {}) => ({ key, at: new Date(T + sec * 1000).toISOString(), multiplier, stake: 10, link: "/slot", kind: "game", is_bot: true, ...extra });
async function run(on) {
  let clock = T + 1000; const sent = [];
  globalThis.fetch = async (u, o) => {
    if (String(u).includes("/api/live")) return new Response(JSON.stringify([win("a", 5, 60), win("a", 5, 60), win("b", 59, 50), win("c", 61, 90), win("d", -1, 90), win("e", 9, 49.9), win("f", 9, 80, { stake: null }), win("g", 10, 25, { is_bot: false }), win("h", 10, 24.99, { is_bot: false }), win("i", 10, 30), win("j", 10, 30, { is_bot: undefined })]));
    if (String(u).includes("state.json")) return new Response(JSON.stringify({ sha: "x", content: btoa(JSON.stringify({ on })) }));
    sent.push(JSON.parse(o.body)); return new Response(null, { status: 204 });
  };
  await watchWins(T, { GH_REPO: "o/r", GH_PAT: "p" }, { now: () => clock, sleep: async (ms) => { clock += ms; } });
  return sent;
}
test("своя минута, боты от x50, живые от x25, без повторов", async () => {
  const s = await run(true);
  assert.deepEqual(s.map((x) => x.client_payload.win.key), ["a", "b", "g"]);
  assert.equal(s[0].event_type, "tg_win"); assert.equal(s[0].client_payload.win.is_bot, true);
});
test("пересылка выключена — ничего не шлём", async () => assert.equal((await run(false)).length, 0));
