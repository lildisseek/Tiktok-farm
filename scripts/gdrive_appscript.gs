// Загрузчик видео в папку «TikTok» на Google Диске (Apps Script, веб-приложение).
// Разворачивается в аккаунте владельца Диска: Deploy → Web app, Execute as: Me, Who has access: Anyone.
// Адрес веб-приложения хранится только в секрете GitHub GDRIVE_WEBAPP_URL.
//
// Запрос (POST JSON): {path: "Что если/2026-12", name: "файл.mp4", mime: "video/mp4", size: 123, description: "..."}
// Ответ: {ok, uploadUrl, folder} — дальше клиент сам кладёт файл PUT-запросом на uploadUrl (возобновляемая
// загрузка Google Drive, без ограничения размера). Если файл с таким именем уже есть — {ok, exists, url}.
// Ничего не удаляет и пишет только внутрь корневой папки.

const ROOT_ID = '1H9-aq0H0gJKuCORK123FWt6PwNR8kIz0';
const ALLOWED_MIME = /^(video|image)\//;

function doPost(e) {
  try {
    const p = JSON.parse(e.postData.contents);
    if (!p.name || !ALLOWED_MIME.test(p.mime || '')) return out({ ok: false, error: 'нужны name и mime video/* или image/*' });
    let folder = DriveApp.getFolderById(ROOT_ID);
    const parts = String(p.path || '').split('/').map(function (s) { return s.trim(); }).filter(String);
    for (let i = 0; i < parts.length; i++) {
      const it = folder.getFoldersByName(parts[i]);
      folder = it.hasNext() ? it.next() : folder.createFolder(parts[i]);
    }
    const same = folder.getFilesByName(p.name);
    if (same.hasNext()) {
      const f = same.next();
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

// GET ?action=list — все видео в папке и подпапках: id, имя, путь, размер, дата изменения (для поиска заменённых файлов).
function doGet(e) {
  const root = DriveApp.getFolderById(ROOT_ID);
  if (!e || !e.parameter || e.parameter.action !== 'list') {
    return out({ ok: true, service: 'SHM Drive Uploader', folder: root.getName() });
  }
  const files = [];
  const walk = function (folder, path, depth) {
    const it = folder.getFiles();
    while (it.hasNext()) {
      const f = it.next();
      if (!/^video\//.test(f.getMimeType()) && !/\.(mp4|mov|m4v|webm|mkv)$/i.test(f.getName())) continue;
      files.push({ id: f.getId(), name: f.getName(), folder: path, size: f.getSize(),
                   modified: f.getLastUpdated().toISOString(), created: f.getDateCreated().toISOString() });
    }
    if (depth >= 4) return;
    const sub = folder.getFolders();
    while (sub.hasNext()) {
      const d = sub.next();
      walk(d, path ? path + '/' + d.getName() : d.getName(), depth + 1);
    }
  };
  walk(root, '', 0);
  return out({ ok: true, files: files });
}

function out(o) {
  return ContentService.createTextOutput(JSON.stringify(o)).setMimeType(ContentService.MimeType.JSON);
}
