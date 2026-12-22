// Загрузчик видео в папку «TikTok» на Google Диске (Apps Script, веб-приложение).
// Разворачивается в аккаунте владельца Диска: Deploy → Web app, Execute as: Me, Who has access: Anyone.
// Адрес веб-приложения хранится только в секрете GitHub GDRIVE_WEBAPP_URL.
//
// Запрос (POST JSON): {path: "Что если/2026-12", name: "файл.mp4", mime: "video/mp4", size: 123, description: "..."}
// Ответ: {ok, uploadUrl, folder} — дальше клиент сам кладёт файл PUT-запросом на uploadUrl (возобновляемая
// загрузка Google Drive, без ограничения размера). Если файл с таким именем уже есть — {ok, exists, url}.
// Пишет только внутрь корневой папки.
//
// Удаление серии (реакция 👎 в Телеграме): {action: "trash", id: "town_e07", fileId: "", dry: false} → {ok, files: [...]}.
// Файлы уходят в корзину Диска (30 дней можно вернуть), насовсем скрипт ничего не стирает. Ищет только внутри корневой
// папки: готовые файлы — по началу имени «ГГГГ-ММ-ДД <id> », исходник — по точному id файла. dry: true — только показать.
//
// После правки: Deploy → Manage deployments → карандаш → Version: New version → Deploy (адрес остаётся прежним).

const ROOT_ID = '1H9-aq0H0gJKuCORK123FWt6PwNR8kIz0';
const ALLOWED_MIME = /^(video|image)\//;
const VERSION = 3;
const MAX_TRASH = 12; // больше совпадений — значит, id слишком общий: ничего не трогаем

function doPost(e) {
  try {
    const p = JSON.parse(e.postData.contents);
    if (p.action === 'trash') return trash(p);
    if (!p.name || !ALLOWED_MIME.test(p.mime || '')) return out({ ok: false, error: 'нужны name и mime video/* или image/*' });
    let folder = DriveApp.getFolderById(ROOT_ID);
    const parts = String(p.path || '').split('/').map(function (s) { return s.trim(); }).filter(String);
    for (let i = 0; i < parts.length; i++) {
      const it = folder.getFoldersByName(parts[i]);
      folder = it.hasNext() ? it.next() : folder.createFolder(parts[i]);
    }
    const same = folder.getFilesByName(p.name);
    while (same.hasNext()) {
      const f = same.next();
      if (f.isTrashed()) continue;
      return out({ ok: true, exists: true, id: f.getId(), url: f.getUrl(), folder: folder.getUrl() });
    }
    const meta = { name: p.name, parents: [folder.getId()], description: String(p.description || '').slice(0, 4000) };
    const headers = { Authorization: 'Bearer ' + ScriptApp.getOAuthToken(), 'X-Upload-Content-Type': p.mime };
    if (p.size) headers['X-Upload-Content-Length'] = String(p.size);
    const r = UrlFetchApp.fetch('https://www.googleapis.com/upload/drive/v3/files?uploadType=resumable&fields=id,webViewLink', {
      method: 'post', contentType: 'application/json; charset=UTF-8', payload: JSON.stringify(meta),
      headers: headers, muteHttpExceptions: true,
    });
    if (r.getResponseCode() !== 200) return out({ ok: false, error: 'drive ' + r.getResponseCode() + ': ' + r.getContentText().slice(0, 300) });
    const h = r.getAllHeaders();
    return out({ ok: true, uploadUrl: h['Location'] || h['location'], folder: folder.getUrl() });
  } catch (err) {
    return out({ ok: false, error: String(err) });
  }
}

function trash(p) {
  const id = String(p.id || ''), fileId = String(p.fileId || '');
  if (!/^[a-z]+\d*_[\w-]+$/.test(id)) return out({ ok: false, error: 'нужен id серии' });
  const found = [];
  walk(DriveApp.getFolderById(ROOT_ID), '', 0, function (f, path) {
    const n = f.getName();
    const ready = /^\d{4}-\d{2}-\d{2} /.test(n) && n.slice(11, 12 + id.length) === id + ' ';
    if (ready || (fileId && f.getId() === fileId)) found.push({ file: f, folder: path });
  });
  if (found.length > MAX_TRASH) return out({ ok: false, error: 'слишком много совпадений (' + found.length + '), ничего не удалено' });
  const files = found.map(function (x) {
    const r = { id: x.file.getId(), name: x.file.getName(), folder: x.folder, url: x.file.getUrl(), trashed: false };
    if (!p.dry) {
      try { x.file.setTrashed(true); r.trashed = true; } catch (err) { r.error = String(err); }
    }
    return r;
  });
  return out({ ok: true, dry: !!p.dry, files: files });
}

// GET ?action=list — все видео в папке и подпапках: id, имя, путь, размер, дата изменения (для поиска заменённых файлов).
function doGet(e) {
  const root = DriveApp.getFolderById(ROOT_ID);
  if (!e || !e.parameter || e.parameter.action !== 'list') {
    return out({ ok: true, service: 'SHM Drive Uploader', folder: root.getName(), version: VERSION, actions: ['list', 'trash'] });
  }
  const files = [];
  walk(root, '', 0, function (f, path) {
    if (!/^video\//.test(f.getMimeType()) && !/\.(mp4|mov|m4v|webm|mkv)$/i.test(f.getName())) return;
    files.push({ id: f.getId(), name: f.getName(), folder: path, size: f.getSize(),
                 modified: f.getLastUpdated().toISOString(), created: f.getDateCreated().toISOString() });
  });
  return out({ ok: true, files: files });
}

// Обход папки и подпапок; файлы и папки из корзины пропускает.
function walk(folder, path, depth, each) {
  const it = folder.getFiles();
  while (it.hasNext()) {
    const f = it.next();
    if (!f.isTrashed()) each(f, path);
  }
  if (depth >= 4) return;
  const sub = folder.getFolders();
  while (sub.hasNext()) {
    const d = sub.next();
    if (!d.isTrashed()) walk(d, path ? path + '/' + d.getName() : d.getName(), depth + 1, each);
  }
}

function out(o) {
  return ContentService.createTextOutput(JSON.stringify(o)).setMimeType(ContentService.MimeType.JSON);
}
