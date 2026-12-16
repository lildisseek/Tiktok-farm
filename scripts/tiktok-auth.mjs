// Обмен разового кода авторизации TikTok на refresh_token. Без зависимостей (Node 22).
import { writeFileSync } from "node:fs";

const { CODE, REDIRECT_URI } = process.env;
// trim: при вставке в секрет легко захватить пробел или перенос строки
const key = process.env.TIKTOK_CLIENT_KEY?.trim();
const secret = process.env.TIKTOK_CLIENT_SECRET?.trim();
if (!key || !secret) throw new Error("Не заданы секреты TIKTOK_CLIENT_KEY / TIKTOK_CLIENT_SECRET");
if (!CODE) throw new Error("Нет кода");

const res = await fetch("https://open.tiktokapis.com/v2/oauth/token/", {
  method: "POST",
  headers: { "content-type": "application/x-www-form-urlencoded" },
  body: new URLSearchParams({
    client_key: key,
    client_secret: secret,
    code: (() => {
      try {
        return decodeURIComponent(CODE.trim()); // на случай, если код скопирован из адресной строки
      } catch {
        return CODE.trim();
      }
    })(),
    grant_type: "authorization_code",
    redirect_uri: REDIRECT_URI,
  }),
});
const j = await res.json();
if (!res.ok || !j.refresh_token) {
  console.error(`Ошибка ${res.status}: ${j.error ?? ""} ${j.error_description ?? ""}`);
  console.error(`redirect_uri, который отправили: ${REDIRECT_URI} — он должен 1-в-1 совпадать с указанным в Login Kit.`);
  console.error("Код одноразовый и живёт несколько минут: получи новый на callback.html и запусти ещё раз.");
  process.exit(1);
}
writeFileSync(".tt_refresh", j.refresh_token);
const who = await fetch("https://open.tiktokapis.com/v2/user/info/?fields=display_name", {
  headers: { authorization: `Bearer ${j.access_token}` },
}).then((r) => r.json()).catch(() => ({}));
const name = who?.data?.user?.display_name ?? "(имя не получено)";
console.log(`Аккаунт: ${name}`);
writeFileSync(".tt_result", `«${name}» (разрешения: ${j.scope})`);
console.log(`OK. Разрешения: ${j.scope}. refresh_token действует ${Math.round(j.refresh_expires_in / 86400)} дн.`);
