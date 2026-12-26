// «🪄 Уникализация»: панель, выключатели, откуда можно брать ролик, запуск и кнопки под готовым
import test from "node:test";
import assert from "node:assert/strict";
import worker from "../bot/worker.js";
import { readFileSync, readdirSync } from "node:fs";
import { KEY } from "../bot/windrop.js";
import { makeEnv, net, say, update } from "./fake.mjs";

const LINK = "https://drive.google.com/file/d/abc/view", SRC = { message_id: 5, chat: { id: 42, type: "private" }, text: `вот ${LINK}` };
const press = (env, data, { id = 42, src = SRC, ...more } = {}) => update(worker, env, { callback_query: { id: "q", from: { id }, data, message: { message_id: 16, chat: { id, type: "private" }, text: "🪄", reply_to_message: src, ...more } } });
const kb = (b) => b.reply_markup.inline_keyboard.flat().map((x) => x.text);

test("ссылка в личке владельца — панель под ней; файл, чужой человек и группа уникализацию не включают", async () => {
  const env = makeEnv(); let n = net(); await say(worker, env, LINK);
  const [m] = n.said(); assert.match(m.text, /Уникализация/); assert.equal(m.reply_parameters.message_id, 5); assert.equal(n.jobs().length, 0);
  assert.deepEqual(kb(m), ["💬 Субтитры: ВКЛ", "🎵 Музыка: спокойная", "🌀 Залипалка: ВКЛ", "🎲 Вид: кольца", "🔍 Картинка: крупно", "🚀 Собрать", "✖️ Отмена"]);
  n = net(); await say(worker, env, null, { video: { file_id: "F", file_size: 5e6 } }); assert.match(n.said()[0].text, /только по ссылке/); assert.ok(!n.said()[0].reply_markup);
  n = net(); await say(worker, { ...env, AUTO_IDS: "77" }, LINK, { id: 77 }); assert.match(n.said()[0].text, /Собрать/);
  n = net(); await say(worker, { ...env, AUTO_IDS: "77" }, LINK, { id: 78 }); assert.equal(n.said().length, 0);
  n = net(); await say(worker, env, LINK, { type: "supergroup" }); assert.ok(!n.said().some((x) => /Уникализация/.test(x.text))); assert.deepEqual(n.jobs().map((x) => x.event_type), ["tg_video"]);
  n = net(); await press(env, "ux:go:s1m1z1k1", { id: 77 }); assert.equal(n.jobs().length, 0);
});
test("запускается только с панели под ссылкой: ни автопубликация, ни карточки, ни Диск её не зовут", () => {
  const root = new URL("..", import.meta.url), all = ["bot", "scripts", ".github/workflows"].flatMap((d) => readdirSync(new URL(d + "/", root)).filter((f) => /\.(js|py|yml)$/.test(f)).map((f) => [f, readFileSync(new URL(`${d}/${f}`, root), "utf8")]));
  assert.deepEqual(all.filter(([, t]) => /["[]tg_uniq/.test(t)).map(([f]) => f).sort(), ["tg-uniq.yml", "uniq.js"]);
  assert.deepEqual(all.filter(([, t]) => /uniq\.py|import uniq/.test(t)).map(([f]) => f).sort(), ["tg-uniq.yml", "uniq.js", "uniq.py"]);
});
test("ссылки: облако и свой TikTok берём, чужой TikTok и YouTube — нет, прочий текст идёт дальше", async () => {
  const env = makeEnv(), ask = async (t) => { const n = net(); await say(worker, env, t); return n.said()[0]?.text || ""; };
  for (const u of ["https://drive.google.com/file/d/abc/view", "https://disk.yandex.ru/i/abc", "https://site.ru/a.mp4", "https://www.tiktok.com/@shm_project/video/7712340079728921889", "https://vm.tiktok.com/ZM123/"]) assert.match(await ask(u), /Нажми|нажми «Собрать»/, u);
  assert.match(await ask("https://www.tiktok.com/@someone/video/7712340079728921889"), /@someone[\s\S]*только ролики своих аккаунтов: @shm_project, @mogglox, @8bitanim/);
  assert.match(await ask("https://youtu.be/abc"), /не беру/); assert.match(await ask("9400"), /просмотр|₽|\$/); assert.match(await ask(KEY.uq), /Пришли ссылку[\s\S]*только с роликами, которые ты прислал ссылкой/);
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
  assert.deepEqual(n.jobs(), [{ event_type: "tg_uniq", client_payload: { chat_id: 42, message_id: 5, ack_id: 16, opts: "s1m0z2k0", url: LINK } }]); assert.match(n.tg("editMessageText")[0].text, /^⏳ Собираю/);
  n = net(); await press(env, "ux:go:s1m1z1k1", { src: { message_id: 5, chat: { id: 42 }, text: "вот https://disk.yandex.ru/i/abc" } }); assert.equal(n.jobs()[0].client_payload.url, "https://disk.yandex.ru/i/abc");
  n = net(); await press(env, "ux:go:s1m1z1k1", { src: null }); assert.equal(n.jobs().length, 0); assert.match(n.tg("answerCallbackQuery")[0].text, /удалено/);
  const ready = { video: { file_id: "OUT", file_size: 9e6 }, text: undefined }; n = net(); await press(env, "ux:go:s1m1z1k1", ready); assert.equal(n.tg("editMessageText").length, 0); assert.equal(n.jobs()[0].client_payload.ack_id, 1);
  n = net(); await press(env, "ux:farm:0", ready); const [j] = n.jobs(); assert.equal(j.event_type, "tg_video");
  assert.deepEqual(j.client_payload, { chat_id: -100, message_id: 16, note: "", file_id: "OUT", file_size: 9e6, ack_id: 1, ack_chat: 42, album: true });
  const big = { ...ready, video: { file_id: "OUT", file_size: 4e7 } }; n = net(); await press(env, "ux:farm:0", big); assert.equal(n.jobs().length, 0); assert.match(n.tg("answerCallbackQuery")[0].text, /20 МБ/);
  n = net(); await press(env, "ux:farm:0", { ...big, caption: "Готово. Google Диск", caption_entities: [{ type: "text_link", offset: 8, length: 11, url: "https://drive.google.com/file/d/xyz/view" }] });
  assert.equal(n.jobs()[0].client_payload.url, "https://drive.google.com/file/d/xyz/view"); assert.ok(!("file_id" in n.jobs()[0].client_payload));
});
