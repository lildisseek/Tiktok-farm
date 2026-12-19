# AGENTS.md — техническая памятка по ферме

Для любого ИИ-агента (Antigravity, Codex, Cursor, Claude), который работает в этом репозитории. Состояние проекта и открытые задачи — в папке передачи дел (`docs/HANDOFF.md` рядом с этим репозиторием) или у пользователя.

## Стек
- Node 22+, TypeScript, Remotion 4 (`src/`), zod-схемы. Python 3.12 для ботов и озвучки (`scripts/*.py`).
- Всё запускается в GitHub Actions (`.github/workflows/`). Локально нужно только для проверок.

## Команды
- `npm ci` — зависимости.
- `npm run validate` — проверка сценариев в `queue/pending`.
- `npm run typecheck` — TypeScript.
- `npm run studio` — Remotion Studio для просмотра сцен.
- `npx tsx scripts/render.ts --max 1 --no-post` — собрать одну серию без отправки (нужны голоса: `bash scripts/fetch_voices.sh`).
- `npx tsx scripts/dev/covers.mts` — только обложки серий из очереди.
- `npm run post -- <видео.mp4> --caption "Текст" [--cover cover.jpg]` — прямая бесплатная публикация готового ролика (например, «Васи») в TikTok через Zernio API.

## Как устроено
- Очередь — файлы: `queue/pending → rendering → done | failed`, `queue/hold` — отложенные. Статусы — `index.json`.
- Серия «Что если…» — схема `WhatIf` в `src/whatif.ts`. Пример — любой `queue/done/wi_*.json`.
- Доставка — `TT_MODE` в `farm.yml`: `telegram` (по умолчанию до теста), `zernio` (бесплатный публичный автопостинг через zernio.com, включается для расписания переменной `TT_DEFAULT_MODE=zernio`), `inbox`, `direct`. Загрузка — `src/post.ts`.
- Телеграм-бот: `bot/worker.js` (Cloudflare Worker) → `repository_dispatch` → воркфлоу `tg-*`.

## Правила
- Секреты только через `secrets.*` в воркфлоу. Никогда не коммитить токены, не печатать их в логи.
- Ферма сама коммитит состояние очереди — перед push делай `git pull --rebase`.
- Изменение в конвейере проверяй прогоном воркфлоу `farm` с `max=1` и чтением лога.
- TikTok: файл ≤64 МБ шлётся одним куском (`chunk_size` = размер файла). Публиковать только через официальный API или сервис с одобренным TikTok приложением (zernio.com / upload-post.com), не через автоматизацию сайта TikTok.
- Vosk TTS не читает цифры — `scripts/tts_local.py` переводит их в слова; новые символы в тексте проверяй на озвучке.
- Тексты к видео: обязательные хештеги `#shm_project #WinDrop`.

## Google Диск (папка «TikTok»)
- Папка одновременно вход и выход. Вход: исходники, которые кладут руками, разбирает `gdrive_sync.py` (cron, /drive). Выход: готовые видео кладёт `gdrive.py` через Apps Script (секрет `GDRIVE_WEBAPP_URL`): ферма в `Что если/ГГГГ-ММ`, озвученные серии с Диска в ту же подпапку, откуда пришёл исходник.
- Готовые файлы всегда называются `ГГГГ-ММ-ДД <id> <название>.mp4`, где id — латиница с `_` (`wi_009`, `gd_…`, `n911_01`), см. `gdrive.output_name`. `gdrive_sync.py` пропускает такие имена, всё с «(озвучено)» и целиком папки «Креативы» и «911» (`gdrive.is_output`, `is_output_folder`), иначе петля Диск → Телеграм → Диск. Просто дата в начале имени — это исходник, его разбираем. Не меняй эту схему без правки обоих скриптов.
- Ролики, сделанные вне фермы, на Диск — через временную ветку `drop/<имя>` с файлами в `drop/` (workflow `drive-drop`); имя по той же схеме, иначе синк возьмёт их в разбор.
- Проверка связи без загрузки: workflow `gdrive-check` (`python3 scripts/gdrive.py --ping`).

## ElevenLabs (озвучка, музыка, звуки)
- Ключ — секрет `ELEVENLABS_API_KEY`. С дек 2026 у него доступ к Text to Speech, Music и Sound Effects. Речь — `scripts/tts_eleven.py` (воркфлоу `tts-911`, `tts-lines`), музыка и звуки — `scripts/eleven_audio.py` (воркфлоу `eleven-audio`). Картинки и видео в ElevenLabs не заказываем, визуал рисуем кодом (Remotion).
- Файл реплик: JSON `[{"file":"<сцена>-<роль>","voice":"<voice_id>","text":"..."}]`, выход `<outdir>/<file>.mp3`; готовые файлы не перегенерируются. `--dry` считает символы ≈ кредиты.
- Проверка ключа без трат: workflow `eleven-check` (`npx @elevenlabs/cli onboard check`). Ключ не печатать и не класть в код.
