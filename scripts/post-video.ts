// Прямая публикация любого готового MP4 (например, серии «Васи») в TikTok через Zernio ($0/мес).
// Запуск: npm run post -- out/vasya_07.mp4 --caption "Вася и домовой" [--cover out/vasya_07.cover.jpg] [--cover-ms 1500]
import { access } from "node:fs/promises";
import path from "node:path";
import { postViaZernio } from "../src/post";
import { durationOf } from "../src/timing";

const REQUIRED_TAGS = ["#shm_project", "#WinDrop"];

function argVal(args: string[], flag: string): string | undefined {
  const i = args.indexOf(flag);
  return i >= 0 && args[i + 1] ? args[i + 1] : undefined;
}

function ensureRequiredTags(rawCaption: string): string {
  const extra = (process.env.HASHTAGS || "").split(/\s+/).filter((t) => t.startsWith("#"));
  const lower = rawCaption.toLowerCase();
  const missing: string[] = [];
  for (const tag of [...REQUIRED_TAGS, ...extra]) {
    if (!lower.includes(tag.toLowerCase()) && !missing.some((x) => x.toLowerCase() === tag.toLowerCase())) {
      missing.push(tag);
    }
  }
  const base = rawCaption.trim();
  return (missing.length ? `${base}\n\n${missing.join(" ")}` : base).slice(0, 2200);
}

async function main() {
  const args = process.argv.slice(2);
  const videoArg = args.find((a) => !a.startsWith("--") && a !== args[args.indexOf("--caption") + 1] && a !== args[args.indexOf("--cover") + 1] && a !== args[args.indexOf("--cover-ms") + 1]);
  const rawCaption = argVal(args, "--caption");
  const coverArg = argVal(args, "--cover");
  const coverMs = parseInt(argVal(args, "--cover-ms") ?? "1500", 10);
  const branded = !args.includes("--unbranded");

  if (!videoArg || !rawCaption) {
    console.error('Использование: npm run post -- <видео.mp4> --caption "Текст поста" [--cover cover.jpg] [--cover-ms 1500] [--unbranded]');
    process.exit(1);
  }

  const videoPath = path.resolve(videoArg);
  await access(videoPath);
  const coverFile = coverArg ? path.resolve(coverArg) : undefined;
  if (coverFile) await access(coverFile);

  let durationSec = 55;
  try {
    durationSec = await durationOf(videoPath);
  } catch {
    // если ffprobe локально не установлен — Zernio сам проверит длительность файла на сервере
  }

  const caption = ensureRequiredTags(rawCaption);
  const log = (m: string) => console.log(new Date().toISOString(), m);

  const res = await postViaZernio(videoPath, { caption, durationSec, branded, coverMs, coverFile }, log);
  log(`Готово: status=${res.status}, publishId=${res.publishId}${res.postUrl ? `, url=${res.postUrl}` : ""}`);
}

main().catch((e) => {
  console.error(e instanceof Error ? e.message : e);
  process.exit(1);
});
