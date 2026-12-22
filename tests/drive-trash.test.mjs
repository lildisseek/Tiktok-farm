// Apps Script для Диска: проверка удаления в корзину на поддельном DriveApp
import test from "node:test";
import assert from "node:assert/strict";
import { readFileSync } from "node:fs";

const src = readFileSync(new URL("../scripts/gdrive_appscript.gs", import.meta.url), "utf8");
const iter = (a) => { let i = 0; return { hasNext: () => i < a.length, next: () => a[i++] }; };
const file = (id, name, o = {}) => ({
  trashed: false, getId: () => id, getName: () => name, getUrl: () => "u/" + id, getMimeType: () => o.mime || "video/mp4",
  isTrashed() { return this.trashed; }, setTrashed(v) { if (o.locked) throw new Error("нет доступа"); this.trashed = v; },
  getSize: () => 1, getLastUpdated: () => new Date(0), getDateCreated: () => new Date(0),
});
const folder = (name, files, subs = []) => ({
  getName: () => name, getId: () => name, getUrl: () => "f/" + name, isTrashed: () => false,
  getFiles: () => iter(files), getFolders: () => iter(subs), getFoldersByName: (n) => iter(subs.filter((x) => x.getName() === n)),
  getFilesByName: (n) => iter(files.filter((x) => x.getName() === n)),
});
function make(files, extra = []) {
  const root = folder("TikTok", extra, [folder("В этом городе", files)]);
  const g = new Function("DriveApp", "ContentService", "UrlFetchApp", "ScriptApp", src + "\nreturn { doPost, doGet };")(
    { getFolderById: () => root },
    { MimeType: { JSON: 1 }, createTextOutput: (t) => ({ setMimeType: () => JSON.parse(t) }) },
    { fetch: () => ({ getResponseCode: () => 200, getAllHeaders: () => ({ Location: "up" }) }) }, { getOAuthToken: () => "x" });
  return { post: (p) => g.doPost({ postData: { contents: JSON.stringify(p) } }), get: (p) => g.doGet({ parameter: p || {} }) };
}
const set = () => [
  file("a", "2026-12-22 town_e07 Не танцуй.mp4"), file("b", "2026-12-22 town_e07 Не танцуй обложка.jpg", { mime: "image/jpeg" }),
  file("c", "2026-12-22 town_e071 Другая.mp4"), file("d", "town_e07 без даты.mp4"), file("z", "2026-12-20 town_e08 Восьмая.mp4"),
];

test("в корзину уходят видео и обложка только этой серии", () => {
  const f = set(), r = make(f).post({ action: "trash", id: "town_e07" });
  assert.deepEqual(r.files.map((x) => [x.id, x.trashed]), [["a", true], ["b", true]]);
  assert.deepEqual(f.map((x) => x.trashed), [true, true, false, false, false]);
});
test("dry ничего не трогает", () => {
  const f = set(), r = make(f).post({ action: "trash", id: "town_e07", dry: true });
  assert.equal(r.files.length, 2);
  assert.ok(f.every((x) => !x.trashed));
});
test("исходник с Диска — по точному id файла", () => {
  const s = file("1CfAJH1F1vq2XYZ", "Свидетель — 1 серия.mp4"), f = set();
  const r = make(f, [s]).post({ action: "trash", id: "gd_1CfAJH1F1vq2", fileId: "1CfAJH1F1vq2XYZ" });
  assert.deepEqual(r.files.map((x) => x.id), ["1CfAJH1F1vq2XYZ"]);
  assert.ok(s.trashed && f.every((x) => !x.trashed));
});
test("без id серии и при слишком многих совпадениях — отказ", () => {
  assert.equal(make(set()).post({ action: "trash", id: "" }).ok, false);
  assert.equal(make(set()).post({ action: "trash", id: "town" }).ok, false);
  const many = Array.from({ length: 13 }, (_, i) => file("m" + i, `2026-12-22 town_e07 ${i}.mp4`));
  assert.equal(make(many).post({ action: "trash", id: "town_e07" }).ok, false);
  assert.ok(many.every((x) => !x.trashed));
});
test("чужой файл — ошибка по файлу, остальные удалены", () => {
  const f = [file("a", "2026-12-22 town_e07 A.mp4", { locked: true }), file("b", "2026-12-22 town_e07 B.mp4")];
  const r = make(f).post({ action: "trash", id: "town_e07" });
  assert.equal(r.files[0].trashed, false);
  assert.match(r.files[0].error, /нет доступа/);
  assert.equal(r.files[1].trashed, true);
});
test("загрузка и список работают как раньше, файлы из корзины не видны", () => {
  const f = set(), g = make(f);
  g.post({ action: "trash", id: "town_e07" });
  assert.deepEqual(g.get({ action: "list" }).files.map((x) => x.id), ["c", "d", "z"]);
  const up = { path: "В этом городе", mime: "video/mp4", size: 1 };
  assert.equal(g.post({ ...up, name: "2026-12-22 town_e07 Не танцуй.mp4" }).uploadUrl, "up"); // удалённую можно залить заново
  assert.equal(g.post({ ...up, name: "2026-12-20 town_e08 Восьмая.mp4" }).exists, true);
  assert.equal(g.get().version, 3);
});
