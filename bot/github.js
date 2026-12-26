// GitHub для бота. Разовый отказ GitHub человек видеть не должен:
//   чтение повторяем до трёх раз, потом берём последнюю удачную копию карточки из хранилища;
//   запуск, который GitHub не принял, записываем и отправляем сами раз в минуту, до трёх часов (runJobs).
// Каждый сбой попадает в журнал gh:fails: его показывает /auto-health.
import { store, caller } from "./windrop.js";

const MIN = 60e3, KEEP = 180 * MIN, WAIT = [0, 300, 1200];
const api = (env) => `https://api.github.com/repos/${env.GH_REPO}`;
export const ghHeaders = (env) => ({
  authorization: `Bearer ${env.GH_PAT}`, accept: "application/vnd.github+json", "user-agent": "tiktok-farm-bot", "content-type": "application/json",
});

// Ответ GitHub или null, если он не отвечает. Повторяем обрыв связи, 5xx, 429 и «слишком часто» (403 с лимитом);
// 401, 404, 409, 422 — настоящий ответ, его отдаём сразу.
export async function ghFetch(env, url, opt = {}, { tries = 3, ms = 7000 } = {}) {
  for (let i = 0; i < tries; i++) {
    if (WAIT[i]) await new Promise((r) => setTimeout(r, WAIT[i]));
    let why;
    try {
      const r = await fetch(url, { ...opt, signal: AbortSignal.timeout(ms) });
      const limit = r.status === 403 && (r.headers.get("retry-after") || r.headers.get("x-ratelimit-remaining") === "0");
      if (r.status < 500 && r.status !== 429 && !limit) return r;
      why = `HTTP ${r.status}`;
      await r.body?.cancel();
    } catch (e) { why = `${e?.name || "сеть"}: ${String(e?.message || "").slice(0, 80)}`; }
    console.log("GitHub", why);
    await store(env, "log", "gh:fails", { at: new Date().toISOString(), url: String(url).replace(/^https:\/\/[^/]+/, "").slice(0, 110), why }).catch(() => {});
  }
  return null;
}
const json = async (r) => (r?.ok ? r.json().catch(() => null) : null);

// Файлы черновиков (релиз voice-staging): имя → запись. null — GitHub не ответил.
export async function listAssets(env) {
  const rel = await json(await ghFetch(env, `${api(env)}/releases/tags/voice-staging`, { headers: ghHeaders(env) }));
  if (!rel) return null;
  let list = rel.assets || [];
  if (list.length && list.length % 100 === 0 && rel.id) {                  // ровно сотня похожа на обрезанный список: дочитываем постранично
    list = [];
    for (let page = 1; page <= 10; page++) {
      const part = await json(await ghFetch(env, `${api(env)}/releases/${rel.id}/assets?per_page=100&page=${page}`, { headers: ghHeaders(env) }));
      if (!part) return null;
      list.push(...part);
      if (part.length < 100) break;
    }
  }
  return new Map(list.map((a) => [a.name, a]));
}

// Карточки серий. Возвращает функцию: номер сообщения → данные | undefined (карточки нет) | null (узнать не вышло, и копии нет).
// read.old — время копии, если GitHub не ответил и пришлось взять её; 0 — всё свежее.
export function cardReader(env) {
  let list;
  const read = async (mid) => {
    const key = `card:${mid}`, name = `msg_${mid}.json`;
    const keep = async (card) => { await store(env, "put", key, { at: Date.now(), card }).catch(() => {}); return card; };
    const card = await json(await ghFetch(env, `https://github.com/${env.GH_REPO}/releases/download/voice-staging/${name}`, { cache: "no-store" }, { tries: 2 }));
    if (card) return keep(card);
    list = list || (await listAssets(env));                                // прямой ссылки нет: карточку удалили или github.com не ответил — спрашиваем API
    if (list) {
      const a = list.get(name);
      if (!a) return undefined;
      const again = await json(await ghFetch(env, `${api(env)}/releases/assets/${a.id}`, { headers: { ...ghHeaders(env), accept: "application/octet-stream" }, cache: "no-store" }));
      if (again) return keep(again);
    }
    const old = await store(env, "get", key).catch(() => null);
    if (!old) return null;
    read.old = Math.min(read.old || Infinity, old.at);
    return old.card;
  };
  read.old = 0;
  return read;
}

const post = (env, j, tries) => ghFetch(env, `${api(env)}/dispatches`, {
  method: "POST", headers: ghHeaders(env), body: JSON.stringify({ event_type: j.event_type, ...(j.client_payload ? { client_payload: j.client_payload } : {}) }),
}, { tries });
// Запуск воркфлоу. { ok, status } как у fetch; later — GitHub лежит, задание записано и уйдёт само. keep: false — не записывать (повторять потом нет смысла).
export async function startJob(env, event_type, client_payload, { keep = true } = {}) {
  const j = { event_type, client_payload, at: Date.now() }, r = await post(env, j, 3);
  if (r) return { ok: r.ok, status: r.status, text: r.ok ? "" : await r.text().catch(() => "") };
  if (!keep) return { ok: false, status: "не отвечает", text: "" };
  await store(env, "put", `job:${j.at}:${Math.random().toString(36).slice(2, 6)}`, j);
  return { ok: true, later: true, status: 0, text: "" };
}
const tell = (env, j, text) => {
  const p = j.client_payload || {}, id = p.ack_id || p.message_id;
  return caller(env)("sendMessage", { chat_id: p.chat_id || env.OWNER_ID, message_thread_id: p.thread_id || undefined, text, ...(id ? { reply_parameters: { message_id: Number(id), allow_sending_without_reply: true } } : {}) });
};
// Раз в минуту: отправить то, что GitHub не принял. Дважды одно и то же не выйдет: публикацию защищает /gate, остальные задания повтор не портит.
export async function runJobs(env, now = Date.now()) {
  for (const [key, j] of Object.entries((await store(env, "list", "job:")) || {})) {
    if (now - j.at > KEEP) {
      await store(env, "del", key);
      await tell(env, j, "❌ GitHub не отвечал три часа, это задание я снял. Отправь его ещё раз.");
      continue;
    }
    const r = await post(env, j, 1);
    if (r) {
      await store(env, "del", key);
      if (!r.ok) await tell(env, j, `❌ GitHub отказал в запуске (${r.status}).`);
      continue;
    }
    if (!j.told && now - j.at > 3 * MIN) {
      await tell(env, j, "⏳ GitHub сейчас не отвечает. Задание записал и запущу сам, как ответит. Нажимать ничего не нужно.");
      await store(env, "put", key, { ...j, told: true });
    }
    break;                                                                 // всё ещё лежит: остальные ждут следующей минуты
  }
}
