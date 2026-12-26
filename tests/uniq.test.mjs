// «🪄 Уникализация»: панель, выключатели, откуда можно брать ролик, запуск и кнопки под готовым
import test from "node:test";
import assert from "node:assert/strict";
import worker from "../bot/worker.js";
import { KEY } from "../bot/windrop.js";
import { makeEnv, net, say, update } from "./fake.mjs";

const VIDEO = { video: { file_id: "F", file_size: 5e6 } }, SRC = { message_id: 5, chat: { id: 42, type: "private" }, ...VIDEO };
const press = (env, data, { id = 42, src = SRC, ...more } = {}) => update(worker, env, { callback_query: { id: "q", from: { id }, data, message: { message_id: 16, chat: { id, type: "private" }, text: "🪄", reply_to_message: src, ...more } } });
const kb = (b) => b.reply_markup.inline_keyboard.flat().map((x) => x.text);

test("видео в личке владельца — панель под ним; чужому и в группе ничего не меняется", async () => {
  const env = makeEnv(); let n = net(); await say(worker, env, null, VIDEO);
  const [m] = n.said(); assert.match(m.text, /Уникализация/); assert.equal(m.reply_parameters.message_id, 5); assert.equal(n.jobs().length, 0);
  assert.deepEqual(kb(m), ["💬 Субтитры: ВКЛ", "🎵 Музыка: спокойная", "🌀 Залипалка: ВКЛ", "🎲 Вид: кольца", "🔍 Картинка: крупно", "🚀 Собрать", "✖️ Отмена"]);
  n = net(); await say(worker, { ...env, AUTO_IDS: "77" }, null, { ...VIDEO, id: 77 }); assert.equal(n.said().length, 0);
  n = net(); await say(worker, env, null, { ...VIDEO, type: "supergroup" }); assert.ok(!n.said().some((x) => /Уникализация/.test(x.text)));
  n = net(); await press(env, "ux:go:s1m1z1k1", { id: 77 }); assert.equal(n.jobs().length, 0);
});
test("ссылки: облако и свой TikTok берём, чужой TikTok и YouTube — нет, прочий текст идёт дальше", async () => {
  const env = makeEnv(), ask = async (t) => { const n = net(); await say(worker, env, t); return n.said()[0]?.text || ""; };
  for (const u of ["https://drive.google.com/file/d/abc/view", "https://disk.yandex.ru/i/abc", "https://site.ru/a.mp4", "https://www.tiktok.com/@shm_project/video/7712340079728921889", "https://vm.tiktok.com/ZM123/"]) assert.match(await ask(u), /Нажми|нажми «Собрать»/, u);
  assert.match(await ask("https://www.tiktok.com/@someone/video/7712340079728921889"), /@someone[\s\S]*только ролики своих аккаунтов: @shm_project, @mogglox, @8bitanim/);
  assert.match(await ask("https://youtu.be/abc"), /не беру/); assert.match(await ask("9400"), /просмотр|₽|\$/); assert.match(await ask(KEY.uq), /Пришли видео/);
  const big = { video: { file_id: "F", file_size: 5e7 } }; let n = net(); await say(worker, env, null, big); assert.match(n.said()[0].text, /больше 20 МБ/);
  n = net(); await say(worker, { ...env, BIG_FILES: "1" }, null, big); assert.match(n.said()[0].text, /Собрать/);
});
test("каждый выключатель меняет своё и ничего не запускает", async () => {
  const env = makeEnv(), go = async (d) => { const n = net(); await press(env, d); assert.equal(n.jobs().length, 0); const b = n.tg("editMessageText")[0]; return b.reply_markup.inline_keyboard.flat().at(-2).callback_data.split(":")[2]; };
  assert.equal(await go("ux:s:s1m1z1k1"), "s0m1z1k1"); assert.equal(await go("ux:m:s1m3z1k1"), "s1m0z1k1"); assert.equal(await go("ux:z:s1m1z3k1"), "s1m1z0k1"); assert.equal(await go("ux:z:s1m1z0k1"), "s1m1z1k1");
  assert.equal(await go("ux:v:s1m1z4k1"), "s1m1z1k1"); assert.equal(await go("ux:k:s1m1z1k1"), "s1m1z1k0");
  const n = net(); await press(env, "ux:z:s1m1z1k1"); assert.ok(!kb(n.tg("editMessageText")[0]).some((x) => /Вид|Картинка/.test(x)));
  const bad = net(); await press(env, "ux:go:s9m9"); assert.equal(bad.jobs().length, 0);
});
test("«Собрать»: до десяти полей, исходник из ответа; под готовым роликом — новый вариант и «В ферму»", async () => {
  const env = makeEnv(); let n = net(); await press(env, "ux:go:s1m0z2k0");
  assert.deepEqual(n.jobs(), [{ event_type: "tg_uniq", client_payload: { chat_id: 42, message_id: 5, ack_id: 16, opts: "s1m0z2k0", file_id: "F", file_size: 5e6 } }]); assert.match(n.tg("editMessageText")[0].text, /^⏳ Собираю/);
  n = net(); await press(env, "ux:go:s1m1z1k1", { src: { message_id: 5, chat: { id: 42 }, text: "вот https://disk.yandex.ru/i/abc" } }); assert.equal(n.jobs()[0].client_payload.url, "https://disk.yandex.ru/i/abc");
  n = net(); await press(env, "ux:go:s1m1z1k1", { src: null }); assert.equal(n.jobs().length, 0); assert.match(n.tg("answerCallbackQuery")[0].text, /удалено/);
  const ready = { video: { file_id: "OUT", file_size: 9e6 }, text: undefined }; n = net(); await press(env, "ux:go:s1m1z1k1", ready); assert.equal(n.tg("editMessageText").length, 0); assert.equal(n.jobs()[0].client_payload.ack_id, 1);
  n = net(); await press(env, "ux:farm:0", ready); const [j] = n.jobs(); assert.equal(j.event_type, "tg_video");
  assert.deepEqual(j.client_payload, { chat_id: -100, message_id: 16, note: "", file_id: "OUT", file_size: 9e6, ack_id: 1, ack_chat: 42, album: true });
});
