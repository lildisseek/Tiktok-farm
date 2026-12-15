# Настройка с нуля (без программирования)

На свой компьютер ничего ставить не нужно: видео собирается и отправляется на серверах GitHub.

## 1. GitHub: репозиторий
1. Зарегистрироваться на github.com.
2. Справа вверху **+** → **New repository**.
   - Repository name: `tiktok-farm`
   - **Public** (нужно для бесплатных страниц GitHub Pages: их адреса требует TikTok). Секреты и токены в публичном репозитории не видны.
   - Остальное не трогать → **Create repository**.
3. На странице пустого репозитория нажать ссылку **uploading an existing file**.
4. Распаковать архив `tiktok-farm.zip`, открыть папку `farm` и перетащить **всё её содержимое** (не саму папку `farm`) в окно браузера.
   - На Mac скрытые папки `.github` и `.gitignore` по умолчанию не видны: в Finder нажми **Cmd + Shift + .** (точка), чтобы они появились, и перетащи их тоже.
5. Внизу **Commit changes**.
6. Проверка: в списке файлов должна быть папка `.github`. Если её нет — **Add file → Create new file**, в имя вписать `.github/workflows/farm.yml`, вставить содержимое файла из архива, **Commit**. То же для `.github/workflows/tiktok-auth.yml`.

## 2. GitHub: страницы для TikTok
1. В репозитории: **Settings → Pages**.
2. Source: **Deploy from a branch**, Branch: **main**, папка **/docs** → **Save**.
3. Через 1–2 минуты появятся адреса (подставь свой логин GitHub вместо `ЛОГИН`):
   - `https://ЛОГИН.github.io/tiktok-farm/` — сайт приложения
   - `https://ЛОГИН.github.io/tiktok-farm/privacy.html` — Privacy Policy
   - `https://ЛОГИН.github.io/tiktok-farm/terms.html` — Terms of Service
   - `https://ЛОГИН.github.io/tiktok-farm/callback.html` — Redirect URI

## 3. TikTok for Developers
1. developers.tiktok.com → **Manage apps** → **Connect an app** (тип — Individual/Personal, если спросит).
2. Заполнить **App details**: иконка (любая квадратная картинка 1024×1024), название, категория, описание («Uploads my own animated videos to my TikTok account»), Terms of Service URL и Privacy Policy URL — адреса из шага 2. Platforms: **Web**, адрес сайта — первый адрес из шага 2.
3. **Add products**: **Login Kit** и **Content Posting API**.
   - Login Kit → Redirect URI: адрес `callback.html` из шага 2 (точно, со `https://` и `.html`).
   - Content Posting API → включить **Direct Post**.
4. **Scopes**: `user.info.basic`, `video.upload`, `video.publish`.
5. Слева **Sandbox** → создать песочницу → **Target users → Add account** → войти своим TikTok-аккаунтом (тем, куда будут уходить ролики). В песочнице всё работает без проверки приложения, но посты только приватные/в черновики. Если портал просит подтвердить URL (URL properties) — выбрать проверку через файл и прислать мне скачанный файл, положу в `docs/`.
6. Страница **Credentials** (в песочнице): скопировать **Client key** и **Client secret** — понадобятся в шаге 4.
7. Позже, когда формат роликов подтвердится: **Submit for review**, а затем аудит Direct Post — только после него посты могут быть публичными.

## 4. GitHub: секреты
**Settings → Secrets and variables → Actions → вкладка Secrets → New repository secret** (имя — точно как в таблице):

| Name | Что вставить |
|---|---|
| `TIKTOK_CLIENT_KEY` | Client key из шага 3.6 |
| `TIKTOK_CLIENT_SECRET` | Client secret из шага 3.6 |
| `GH_PAT` | токен GitHub, см. ниже |

Как получить `GH_PAT`: аватарка справа вверху → **Settings → Developer settings → Personal access tokens → Fine-grained tokens → Generate new token**.
- Token name: `farm`, Expiration: 1 год.
- Repository access: **Only select repositories** → `tiktok-farm`.
- Permissions → Repository permissions → **Secrets: Read and write**.
- **Generate token**, скопировать (показывается один раз) и вставить в секрет `GH_PAT`.

`TT_REFRESH_TOKEN` вручную не создаётся — его запишет шаг 6.

## 5. GitHub: переменные (это настройки, их не надо нигде доставать)
Там же, вкладка **Variables → New repository variable**:

| Name | Значение | Зачем |
|---|---|---|
| `TT_MODE` | `inbox` | ролик падает в уведомления/черновики TikTok, публикуешь сам одной кнопкой. `direct` — сразу в профиль (до аудита только «Только я») |
| `TT_PRIVACY` | `SELF_ONLY` | приватность для режима direct; до аудита другие значения не работают |
| `HASHTAGS` | например `#мультики #юмор #кот` | твои хештеги; `#shm_project #WinDrop` добавятся сами |
| `SPONSOR_THIRD_PARTY` | `0` | баннер — свой бренд (WinDrop). `1` — если баннер чужого рекламодателя |

## 6. Подключить TikTok-аккаунт
1. Открыть `https://ЛОГИН.github.io/tiktok-farm/callback.html`.
2. Вставить Client key → **Войти через TikTok** → разрешить доступ.
3. Страница покажет код → **Скопировать код**.
4. Сразу (код живёт несколько минут): репозиторий → **Actions** → слева **tiktok-auth** → **Run workflow** → вставить код → **Run workflow**.
5. Зелёная галочка = секрет `TT_REFRESH_TOKEN` сохранён. Красный крестик — открыть запуск, там написана причина; повторить с шага 1.

## 7. Пробный запуск без отправки
1. **Actions → farm → Run workflow** → снять галочку **post** → **Run workflow**.
2. Через ~5–8 минут открыть запуск → внизу **Artifacts → videos-…** → скачается zip с mp4.
3. Если ролик ок — запустить ещё раз с галочкой **post**. Ролик придёт в TikTok (inbox) — опубликовать из приложения.
4. Дальше всё само: 2 запуска в день (12:37 и 19:37 МСК).

## Новые эпизоды
Промпт — `prompts/new-episode.md`. Готовый JSON: репозиторий → папка `queue/pending` → **Add file → Create new file** → имя `ep_002.json` → вставить → **Commit**.
Голоса персонажей — `voices.json` (голос Piper, `pitch` — высота, `speed` — скорость).
Баннеры — `public/brands/windrop/`, чередуются сами.

## Телеграм-бот
Описание, обложки и статистика в Телеграме: см. [SETUP-BOT.md](SETUP-BOT.md).
