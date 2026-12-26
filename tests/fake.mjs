// Общие заглушки для тестов бота: хранилище в памяти и подмена сети
import { Store } from "../bot/windrop.js";
const wait = globalThis.setTimeout; globalThis.setTimeout = (f, ms, ...a) => wait(f, Math.min(ms, 1), ...a);      // паузы между повторами в тестах не ждём
export function fakeStore() {
  const m = new Map(), copy = (v) => (v === undefined ? v : structuredClone(v));
  const s = new Store({ storage: {
    get: async (k) => copy(m.get(k)), put: async (k, v) => void m.set(k, copy(v)), delete: async (k) => m.delete(k),
    list: async ({ prefix = "" } = {}) => new Map([...m].filter(([k]) => k.startsWith(prefix))),
  } });
  return { m, idFromName: () => "id", get: () => ({ fetch: (u, o) => s.fetch(new Request(u, o)) }) };
}
export const makeEnv = () => ({ GH_REPO: "o/r", TG_CHAT_ID: "-100", TG_WEBHOOK_SECRET: "s", TG_BOT_TOKEN: "t", GH_PAT: "p", OWNER_ID: "42", STORE: fakeStore() });
export function net({ on = true, put = [200], site = {}, gone = true, usd } = {}) {
  const calls = []; let n = 0;
  globalThis.fetch = async (url, opt = {}) => {
    url = String(url); const body = opt.body ? JSON.parse(opt.body) : null; calls.push({ url, body, method: opt.method });
    if (url.includes("/contents/channel/state.json")) {
      if (opt.method === "PUT") return new Response("{}", { status: put[Math.min(n++, put.length - 1)] });
      return on === null ? new Response("{}", { status: 404 }) : new Response(JSON.stringify({ sha: "x", content: btoa(JSON.stringify({ on })) }));
    }
    if (url.endsWith("/dispatches")) return new Response(null, { status: 204 });
    if (url.includes("cbr-xml-daily.ru")) return usd ? new Response(JSON.stringify({ Valute: { USD: { Value: usd } } })) : new Response("", { status: 503 });
    if (url.startsWith("https://windrop.pro")) { const v = site[url.slice(19)]; return v === undefined ? new Response("{}", { status: 503 }) : new Response(JSON.stringify(v)); }
    return new Response(JSON.stringify({ ok: url.endsWith("/deleteMessage") ? gone : true, result: { message_id: 1 } }));
  };
  const tg = (m) => calls.filter((c) => c.url.endsWith("/" + m)).map((c) => c.body);
  return { calls, tg, said: () => tg("sendMessage"), jobs: () => calls.filter((c) => c.url.endsWith("/dispatches")).map((c) => c.body), puts: () => calls.filter((c) => c.method === "PUT") };
}
export const update = (worker, env, body) => worker.fetch(new Request("https://x/", { method: "POST", headers: { "X-Telegram-Bot-Api-Secret-Token": "s" }, body: JSON.stringify(body) }), env, {});
export const say = (worker, env, text, { id = 42, type = "private", ...more } = {}) =>
  update(worker, env, { message: { message_id: 5, chat: { id: type === "private" ? id : -100, type }, from: { id }, ...(text === null ? {} : { text }), ...more } });
export const press = (worker, env, data, { id = 42, text = "☝️ ЗАНОС" } = {}) =>
  update(worker, env, { callback_query: { id: "q", from: { id }, data, message: { message_id: 16, chat: { id, type: "private" }, text } } });
// Одна минута таймера настоящим воркером: часы идут по пять секунд за взгляд, паузы пропускаем
export const cron = async (worker, env, t) => {
  const set = globalThis.setTimeout, now = Date.now, w = []; let k = t; globalThis.setTimeout = (f) => (f(), 0); Date.now = () => (k += 5000);
  try { await worker.scheduled({ cron: "* * * * *", scheduledTime: t }, env, { waitUntil: (p) => w.push(p) }); await Promise.all(w); } finally { globalThis.setTimeout = set; Date.now = now; }
};
