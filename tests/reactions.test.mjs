import { readFileSync } from "node:fs";
// node --test tests/  — реакции на карточку серии: 👎 удаляет, 👍 публикует, остальное не трогаем
import test from "node:test";
import assert from "node:assert/strict";
import worker from "../bot/worker.js";
import { fakeStore, cron } from "./fake.mjs";

const env = { GH_REPO: "o/r", TG_CHAT_ID: "-100", TG_WEBHOOK_SECRET: "s", TG_BOT_TOKEN: "t", GH_PAT: "p" };
const e = (...x) => x.map((emoji) => ({ type: "emoji", emoji }));

const CARD = { id: "town_e06", title: "Ворота — серия 6", nosub_asset: "town_e06.nosub.mp4", has_banner: false };
function net(calls, { status = "creator", gh = 204, card = CARD } = {}) {
  globalThis.fetch = async (url, opt = {}) => {
    const body = opt.body ? JSON.parse(opt.body) : null;
    calls.push({ url: String(url), body });
    const ok = (j, s = 200) => new Response(s === 204 ? null : JSON.stringify(j), { status: s });
    if (String(url).includes("/releases/tags/")) return ok({ assets: [121, 122].map((n) => ({ name: `msg_${n}.json`, id: n })) });
    const mid = String(url).match(/voice-staging\/msg_(\d+)\.json$/)?.[1] || String(url).match(/releases\/assets\/(\d+)$/)?.[1];
    if (mid) return !["121", "122"].includes(mid) ? ok({}, 404) : card ? ok(card) : ok({}, 500);
    if (String(url).endsWith("/getChatMember")) return ok({ ok: true, result: { status } });
    if (String(url).endsWith("/sendMessage")) return ok({ ok: true, result: { message_id: 500, message_thread_id: 4 } });
    if (String(url).endsWith("/dispatches")) return ok({}, gh);
    return ok({ ok: true, result: {} });
  };
}
const send = async (update) => {
  const r = await worker.fetch(new Request("https://x/", {
    method: "POST", headers: { "X-Telegram-Bot-Api-Secret-Token": "s" }, body: JSON.stringify(update),
  }), env, {});
  assert.equal(r.status, 200);
};
async function react({ mid = 121, old = [], now = [], chat = -100, user = { id: 7 }, actor_chat, ...o }) {
  const calls = [];
  net(calls, o);
  await send({ message_reaction: { chat: { id: chat }, message_id: mid, user, actor_chat, old_reaction: old, new_reaction: now } });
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

// ——— панель перед публикацией ———
const panel = async (o = {}) => {
  const { calls, sent } = await react({ now: e("👍"), ...o });
  const m = calls.find((c) => c.url.endsWith("/sendMessage"));
  return { sent, body: m?.body, text: m?.body.text || "", kb: (m?.body.reply_markup?.inline_keyboard || []).flat() };
};
// нажатие кнопки панели: возвращает новое состояние сообщения и то, что ушло в GitHub
async function press(data, o = {}) {
  const calls = [];
  net(calls, o);
  await send({ callback_query: { id: "q", data, from: { first_name: "Влад" }, message: { message_id: 500, message_thread_id: 4, chat: { id: o.chat ?? -100 }, text: "🎬 Ворота — серия 6\nЕщё не опубликована." } } });
  const ed = calls.filter((c) => c.url.endsWith("/editMessageText")).map((c) => c.body);
  return { calls, sent: calls.filter((c) => c.url.endsWith("/dispatches")).map((c) => c.body), text: ed.at(-1)?.text || "", kb: (ed.at(-1)?.reply_markup?.inline_keyboard || []).flat(),
           alert: calls.find((c) => c.url.endsWith("/answerCallbackQuery"))?.body };
}
const btn = (kb, re) => kb.find((x) => re.test(x.text));

test("👍 ничего не публикует, а присылает панель с тремя баннерами и субтитрами", async () => {
  const p = await panel();
  assert.equal(p.sent.length, 0);
  assert.equal(p.body.reply_parameters.message_id, 121);
  assert.match(p.text, /Ворота — серия 6/);
  assert.match(p.text, /[Ее]щё не опубликована/);
  assert.match(p.text, /без баннера, с субтитрами/);
  assert.match(p.text, /без пометки «рекламный контент»/);
  assert.deepEqual(p.kb.map((b) => b.text).filter((t) => /аннер/.test(t)), ["⬜️ Новый баннер V2: ВЫКЛ", "⬜️ Новый баннер: ВЫКЛ", "⬜️ Старый баннер: ВЫКЛ"]);
  assert.ok(btn(p.kb, /Субтитры: ВКЛ/) && btn(p.kb, /Аккаунт: Mogg City/) && btn(p.kb, /Опубликовать/) && btn(p.kb, /Отмена/));
  for (const b of p.kb) assert.ok(new TextEncoder().encode(b.callback_data).length <= 64);
});
test("в панели — свой аккаунт и свой хештег: Mogg City без упоминаний SHM и наоборот", async () => {
  const cfg = JSON.parse(readFileSync(new URL("../config/tiktok-accounts.json", import.meta.url), "utf8"));
  const src = readFileSync(new URL("../bot/worker.js", import.meta.url), "utf8");
  const PANEL_ACC = new Function("return " + src.match(/const PANEL_ACC = (\[[\s\S]*?\n\]);/)[1])();
  assert.deepEqual(PANEL_ACC.map((a) => [a.key, a.name, a.tag, a.clean, a.ai === "1"]), Object.entries(cfg).filter(([, v]) => v.username).map(([k, v]) => [k, v.name, "#" + (v.tag || v.username), v.clean, v.ai]));
  const town = (await panel()).text, main = (await panel({ card: { id: "gd_1", title: "Свидетель", has_banner: false } })).text;
  assert.ok(town.includes(cfg.town.name) && town.includes("#" + cfg.town.username) && town.includes("без #WinDrop"));
  assert.doesNotMatch(town, /shm/i);
  assert.ok(main.includes(cfg.main.name) && main.includes("#" + cfg.main.username + " #WinDrop"));
  assert.doesNotMatch(main, /mogg/i);
});
test("кнопки переключают баннер и субтитры туда и обратно, не публикуя", async () => {
  let kb = (await panel()).kb, r = await press(btn(kb, /Старый баннер/).callback_data);
  assert.ok(btn(r.kb, /Старый баннер: ВКЛ/) && btn(r.kb, /Субтитры: ВКЛ/));
  assert.match(r.text, /старый баннер в середине, с субтитрами, без пометки «создано ИИ»\. Хештеги #mogglox #WinDrop, с пометкой «рекламный контент»/);
  assert.match(r.text, /Ворота — серия 6/);
  r = await press(btn(r.kb, /Субтитры/).callback_data);
  assert.ok(btn(r.kb, /Старый баннер: ВКЛ/) && btn(r.kb, /Субтитры: ВЫКЛ/));
  r = await press(btn(r.kb, /Старый баннер/).callback_data);
  assert.ok(btn(r.kb, /Старый баннер: ВЫКЛ/) && btn(r.kb, /Субтитры: ВЫКЛ/));
  assert.match(r.text, /без баннера, без субтитров/);
  assert.equal(r.sent.length, 0);
});
test("баннер включён только один: второй выключает первый; в публикацию уходит выбранный", async () => {
  const { kb } = await panel();
  for (const [re, kind, words] of [[/Новый баннер V2/, "v2", /новый баннер V2 в середине/], [/Новый баннер:/, "new", /новый баннер в середине/], [/Старый баннер/, "old", /старый баннер в середине/]]) {
    let r = await press(btn(kb, re).callback_data);
    assert.match(r.text, words);
    assert.equal((await press(btn(r.kb, /Опубликовать/).callback_data)).sent[0].client_payload.banner, kind);
    for (const other of [/Новый баннер V2/, /Новый баннер:/, /Старый баннер/]) {
      const q = await press(btn(r.kb, other).callback_data);
      assert.equal(q.kb.filter((b) => /аннер.*: ВКЛ/.test(b.text)).length, String(other) === String(re) ? 0 : 1);
    }
  }
  // панель, присланная до трёх баннеров: её кнопка включает старый
  assert.match((await press("pn:b:121:0110")).text, /старый баннер в середине/);
});
test("аккаунт меняется кнопкой по кругу вместе с хештегом и пометками и уходит в публикацию", async () => {
  const cfg = Object.entries(JSON.parse(readFileSync(new URL("../config/tiktok-accounts.json", import.meta.url), "utf8"))).filter(([, v]) => v.username);
  let r = await panel();
  assert.ok(btn(r.kb, /Аккаунт: Mogg City/));
  for (let i = 1; i <= cfg.length; i++) {
    r = await press(btn(r.kb, /Аккаунт/).callback_data);
    const [key, a] = cfg[(cfg.findIndex(([k]) => k === "town") + i) % cfg.length], tag = "#" + (a.tag || a.username);
    assert.ok(r.text.includes(`Выйдет в <b>${a.name}</b>`), key);
    assert.ok(r.text.includes(`${a.ai ? "с пометкой" : "без пометки"} «создано ИИ»`), key);
    assert.ok(r.text.includes(a.clean ? `Хештег ${tag}, без #WinDrop` : `Хештеги ${tag} #WinDrop`), key);
    assert.equal((await press(btn(r.kb, /Опубликовать/).callback_data)).sent[0].client_payload.account, key);
  }
  assert.match(r.text, /Mogg City/);
  const surv = cfg.find(([k]) => k === "surv");                  // «Дожить до утра»: свой аккаунт, как только в config появится ник
  assert.ok((await panel({ card: { id: "surv_08", title: "Машина в метель", has_banner: false } })).text.includes(`<b>${surv ? surv[1].name : "SHM_PROJECT"}</b>`));
  const p = await panel({ card: { id: "tg_77", title: "Последний уровень", account: "bit8", has_banner: false } });
  assert.match(p.text, /8BitAnim/);
  assert.match((await panel({ card: { id: "bit8_x15", title: "Дракон", has_banner: false } })).text, /8BitAnim/);
  assert.match(p.text, /без пометки «создано ИИ»/);
});
test("«Опубликовать» отправляет выбранное, из кнопок остаётся «Отменить»", async () => {
  let kb = (await panel()).kb;
  kb = (await press(btn(kb, /Субтитры/).callback_data)).kb;
  const r = await press(btn(kb, /Опубликовать/).callback_data);
  assert.deepEqual(r.sent, [{ event_type: "tg_voice_post", client_payload: { panel: true, chat_id: -100, thread_id: 4, reply_to_id: 121, ack_id: 500, banner: "skip", subs: false, ai_label: false, account: "town", ad_label: false } }]);
  assert.deepEqual(r.kb.map((b) => b.text), ["✖️ Отменить"]);
  assert.match(r.text, /Публикую/);
  const on = await press(btn((await press(btn((await panel()).kb, /Старый баннер/).callback_data)).kb, /Опубликовать/).callback_data);
  assert.deepEqual([on.sent[0].client_payload.banner, on.sent[0].client_payload.subs], ["old", true]);
  assert.ok(Object.keys(on.sent[0].client_payload).length <= 10);
});
test("пометка «создано ИИ»: у «В этом городе» снята, у остальных стоит, переключается и уходит в публикацию", async () => {
  let p = await panel(), r;
  assert.match(p.text, /без пометки «создано ИИ»/);
  r = await press(btn(p.kb, /Пометка ИИ: ВЫКЛ/).callback_data);
  assert.ok(btn(r.kb, /Пометка ИИ: ВКЛ/) && btn(r.kb, /Старый баннер: ВЫКЛ/) && btn(r.kb, /Субтитры: ВКЛ/));
  assert.match(r.text, /с пометкой «создано ИИ»/);
  assert.equal((await press(btn(r.kb, /Опубликовать/).callback_data)).sent[0].client_payload.ai_label, true);
  p = await panel({ card: { id: "gd_1", title: "Свидетель", has_banner: false } });
  assert.match(p.text, /с пометкой «создано ИИ»/);
  assert.equal((await press(btn((await press(btn(p.kb, /Пометка ИИ: ВКЛ/).callback_data)).kb, /Опубликовать/).callback_data)).sent[0].client_payload.ai_label, false);
  // панель, присланная до появления кнопки: состояние из трёх цифр
  r = await press("pn:go:121:011");
  assert.deepEqual([r.sent[0].client_payload.ai_label, r.sent[0].client_payload.subs], [false, true]);
  assert.ok(Object.keys(r.sent[0].client_payload).length <= 10);
});
test("отмена ничего не публикует", async () => {
  const r = await press(btn((await panel()).kb, /Отмена/).callback_data);
  assert.equal(r.sent.length, 0);
  assert.equal(r.kb.length, 0);
  assert.match(r.text, /не опубликована/);
});
test("баннер уже вшит, версии без субтитров нет — переключать нечего", async () => {
  const p = await panel({ card: { id: "gd_1", title: "Свидетель", has_banner: true } });
  for (const b of [btn(p.kb, /Баннер/), btn(p.kb, /Субтитры/)]) {
    const r = await press(b.callback_data);
    assert.equal(r.text, "");
    assert.ok(r.alert.show_alert && r.alert.text);
  }
  assert.equal((await press(btn(p.kb, /Опубликовать/).callback_data)).sent[0].client_payload.banner, "skip");
});
test("не наша серия и неизвестно, есть ли баннер: предупреждает, что вшитый останется, пометка на месте", async () => {
  const p = await panel({ card: { id: "gd_1", title: "Свидетель" } });
  assert.match(p.text, /если он уже вшит, останется/);
  assert.match(p.text, /с пометкой «рекламный контент»/);
});
test("уже опубликованная серия — панели нет; карточка не прочиталась — панель всё равно есть", async () => {
  const p = await panel({ card: { ...CARD, posted: true } });
  assert.equal(p.kb.length, 0);
  assert.match(p.text, /уже/);
});
test("карточка не прочиталась — панель приходит сама, как только GitHub ответит; на обычное сообщение ничего", async () => {
  env.STORE = fakeStore();
  try {
    assert.equal((await panel({ card: null })).text, ""); const calls = []; net(calls); await cron(worker, env, Date.parse("2026-12-26T06:20:00+03:00"));
    assert.ok(calls.some((c) => /Ещё не опубликована/.test(c.body?.text || ""))); assert.ok(![...env.STORE.m.keys()].some((k) => k.startsWith("late:")));
  } finally { delete env.STORE; }
});
test("кнопки из чужого чата и отказ GitHub", async () => {
  const go = btn((await panel()).kb, /Опубликовать/).callback_data;
  assert.equal((await press(go, { chat: -200 })).sent.length, 0);
  assert.match((await press(go, { gh: 403 })).text, /не принял/);
});

test("«Рекламный контент»: без баннера включается и выключается, с баннером заперт; уходит в публикацию", async () => {
  const pl = async (r) => (await press(btn(r.kb, /Опубликовать/).callback_data)).sent[0].client_payload;
  let r = await panel({ card: { id: "ep_1", title: "Свидетель", has_banner: false } });      // основной аккаунт: по умолчанию стоит
  assert.ok(btn(r.kb, /Рекламный контент: ВКЛ/));
  assert.equal((await pl(r)).ad_label, true);
  r = await press(btn(r.kb, /Рекламный контент/).callback_data);
  assert.ok(btn(r.kb, /Рекламный контент: ВЫКЛ/));
  assert.match(r.text, /без #WinDrop и без пометки «рекламный контент»/);
  assert.equal((await pl(r)).ad_label, false);
  assert.ok(Object.keys(await pl(r)).length <= 10);                                          // предел GitHub
  r = await press(btn(r.kb, /Новый баннер V2/).callback_data);                               // баннер возвращает пометку
  assert.ok(btn(r.kb, /Рекламный контент: ВКЛ/));
  assert.ok(!(await press(btn(r.kb, /Рекламный контент/).callback_data)).text);              // и снять её нельзя
  r = await panel();                                                                        // Mogg City: по умолчанию снята
  assert.ok(btn(r.kb, /Рекламный контент: ВЫКЛ/));
  assert.ok(btn((await press(btn(r.kb, /Рекламный контент/).callback_data)).kb, /Рекламный контент: ВКЛ/));
});
