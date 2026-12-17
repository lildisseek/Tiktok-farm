// Конвейер: claim из queue/pending -> TTS -> bundle -> render (CLI-рендерер) -> TikTok -> index.json.
// Запуск: npx tsx scripts/render.ts [--max 1] [--no-post]
import { access, appendFile, mkdir, readdir, readFile, stat, writeFile } from "node:fs/promises";
import path from "node:path";
import { bundle } from "@remotion/bundler";
import { renderMedia, renderStill, selectComposition } from "@remotion/renderer";
import type { Script } from "../src/schema";
import { WhatIf, whatIfLines } from "../src/whatif";
import { isVideoAsset, type Timeline } from "../src/timeline";
import { loadVoices, ttsEpisode, ttsLines } from "../src/tts";
import { durationOf } from "../src/timing";
import { codedBackgrounds, bgKey } from "../src/scenes/Backgrounds";
import { claim, finish, parseScript, readIndex, recoverStale, updateIndex } from "../src/queue";
import { postWithFallback } from "../src/post";

const args = process.argv.slice(2);
const argVal = (k: string, d: string) => {
  const i = args.indexOf(k);
  return i >= 0 && args[i + 1] ? args[i + 1] : d;
};
const MAX = parseInt(argVal("--max", process.env.FARM_MAX ?? "1"), 10);
const NO_POST = args.includes("--no-post");
const STALE_MIN = parseInt(process.env.STALE_MIN ?? "120", 10);
const REQUIRED_TAGS = ["#shm_project", "#WinDrop"];

const exists = (p: string) => access(p).then(() => true, () => false);
const log = (...a: unknown[]) => console.log(new Date().toISOString(), ...a);

/**
 * В режиме черновиков TikTok не принимает текст от приложения — подпись вставляешь сам.
 * Поэтому готовые подписи складываются в docs/captions.json, а страница captions.html
 * показывает их с кнопкой «Копировать» (удобно с телефона).
 */
async function saveCaption(id: string, text: string) {
  const file = path.resolve("docs/captions.json");
  let list: { id: string; caption: string; at: string }[] = [];
  try {
    list = JSON.parse(await readFile(file, "utf8"));
  } catch {}
  list = [{ id, caption: text, at: new Date().toISOString() }, ...list.filter((c) => c.id !== id)].slice(0, 50);
  await writeFile(file, JSON.stringify(list, null, 2));
}

/** Журнал этапов: out/stages.log. Шаг "Где застряло" в workflow печатает последний этап каждого эпизода. */
async function stage(id: string, name: string, note = "") {
  await mkdir("out", { recursive: true });
  await appendFile("out/stages.log", `${new Date().toISOString()}\t${id}\t${name}\t${note}\n`);
  log(`[stage] ${id}: ${name}${note ? ` — ${note}` : ""}`);
}

type Item = { kind: "dialog"; id: string; script: Script } | { kind: "whatif"; id: string; story: WhatIf };
const sponsorOf = (it: Item) => (it.kind === "dialog" ? it.script.sponsor : it.story.sponsor);

// Хештеги: 8–12, смесь нишевых и общих. Свои — в переменной HASHTAGS, они идут первыми.
const FORMAT_TAGS: Record<Item["kind"], string[]> = {
  dialog: ["#мультик", "#юмор"],
  whatif: ["#чтоесли", "#страшилки", "#мистика", "#истории", "#анимация", "#мультик", "#жуть", "#fyp"],
};

function caption(it: Item): string {
  // || а не ??: пустая переменная HASHTAGS приходит из workflow как "", и тогда нужны теги по умолчанию
  const own = (process.env.HASHTAGS || "").split(/\s+/).filter((t) => t.startsWith("#"));
  const tags: string[] = [];
  // без дублей с учётом регистра: #SHM_PROJECT и #shm_project — один тег
  for (const t of [...REQUIRED_TAGS, ...own, ...FORMAT_TAGS[it.kind]]) {
    if (!tags.some((x) => x.toLowerCase() === t.toLowerCase())) tags.push(t);
  }
  const hook = it.kind === "dialog" ? it.script.lines[0].text : it.story.hook;
  const tail = it.kind === "whatif" ? "\nА ты бы что сделал? Пиши в комментах 👇" : "";
  return `${hook}${tail}\n\n${tags.slice(0, 12).join(" ")}`.slice(0, 2200);
}

/**
 * "windrop/" (папка) -> конкретный баннер из неё, который выходил реже всех (по index.json).
 * Так баннеры чередуются сами, а сценарии не надо править.
 */
async function resolveSponsor<T extends { sponsor?: { asset: string } }>(s: T): Promise<T> {
  if (!s.sponsor || !s.sponsor.asset.endsWith("/")) return s;
  const dir = s.sponsor.asset;
  const files = (await readdir(path.resolve("public/brands", dir)))
    .filter((f) => /\.(webm|mp4|mov|png|jpe?g)$/i.test(f))
    .sort();
  if (!files.length) throw new Error(`В public/brands/${dir} нет баннеров`);
  const used = new Map<string, number>();
  for (const r of await readIndex()) if (r.sponsorAsset) used.set(r.sponsorAsset, (used.get(r.sponsorAsset) ?? 0) + 1);
  const pick = files.map((f) => dir + f).sort((a, b) => (used.get(a) ?? 0) - (used.get(b) ?? 0))[0];
  return { ...s, sponsor: { ...s.sponsor, asset: pick } };
}

/** Для видео-баннера пишет рядом <файл>.json с длительностью — её читает calculateMetadata. */
async function ensureBannerMeta(asset: string) {
  if (!isVideoAsset(asset)) return;
  const file = path.resolve("public/brands", asset);
  const meta = `${file}.json`;
  if (await exists(meta)) return;
  await writeFile(meta, JSON.stringify({ dur: await durationOf(file) }));
}

async function preflightWhatIf(w: WhatIf) {
  const voices = await loadVoices();
  if (!voices.narrator) throw new Error('Нет голоса "narrator" в voices.json');
  if (w.cliff >= w.beats.length - 1) throw new Error("cliff должен стоять до последнего бита");
  if (w.sponsor && !(await exists(path.resolve("public/brands", w.sponsor.asset)))) {
    throw new Error(`Баннер public/brands/${w.sponsor.asset} не найден`);
  }
}

/** Всё, что может сломать рендер, проверяем до озвучки. */
async function preflight(s: Script) {
  const voices = await loadVoices();
  for (const who of new Set([...s.chars, ...s.lines.map((l) => l.who)])) {
    if (!voices[who]) throw new Error(`Нет голоса для "${who}" в voices.json`);
  }
  for (const l of s.lines) {
    if (!s.chars.includes(l.who)) throw new Error(`Реплика от "${l.who}", которого нет в chars`);
    if (!l.text.trim()) throw new Error("Пустая реплика");
  }
  if (!codedBackgrounds.includes(bgKey(s.bg)) && !(await exists(path.resolve("public", s.bg)))) {
    throw new Error(`Фон "${s.bg}": нет ни нарисованного кодом (${codedBackgrounds.join(", ")}), ни файла public/${s.bg}`);
  }
  if (s.sponsor && !(await exists(path.resolve("public/brands", s.sponsor.asset)))) {
    throw new Error(`Баннер public/brands/${s.sponsor.asset} не найден`);
  }
}

type Job = { file: string; item: Item };

/** --notify id1,id2: только обложка и текст в Телеграм для уже загруженных серий (без TTS, рендера и TikTok). */
async function notifyOnly(ids: string[]) {
  if (!ids.length) return;
  const serveUrl = await bundle({ entryPoint: path.resolve("src/index.ts"), publicDir: path.resolve("public") });
  for (const id of ids) {
    try {
      const raw = JSON.parse(await readFile(path.resolve("queue", "done", `${id}.json`), "utf8"));
      const story = WhatIf.parse(raw);
      const item: Item = { kind: "whatif", id, story };
      const coverFile = path.resolve("out", `${id}.cover.jpg`);
      const comp = await selectComposition({ serveUrl, id: "WhatIfCover", inputProps: { story } });
      await renderStill({ composition: comp, serveUrl, inputProps: { story }, output: coverFile, imageFormat: "jpeg", jpegQuality: 92 });
      await writeFile(
        path.resolve("out", `${id}.tg.json`),
        JSON.stringify({ id, mode: "inbox", coverSec: 1, cover: coverFile, caption: caption(item), title: story.hook }),
      );
      log(`notify: ${id} готов к отправке в Телеграм`);
    } catch (e) {
      log(`notify ${id}: ${e instanceof Error ? e.message : e}`);
    }
  }
}

async function main() {
  await mkdir(path.resolve("out"), { recursive: true });
  await notifyOnly(argVal("--notify", "").split(",").map((x) => x.trim()).filter(Boolean));
  if (MAX <= 0) return;
  const recovered = await recoverStale(STALE_MIN);
  if (recovered.length) log("recovered:", recovered.join("; "));

  // 1. Захват + TTS. Бандл собирается после, потому что он копирует public/ (вместе со свежей озвучкой).
  const jobs: Job[] = [];
  while (jobs.length < MAX) {
    const c = await claim();
    if (!c) break;
    const prev = (await readIndex()).find((r) => r.file === c.file);
    const id = (c.raw as { id?: string } | null)?.id ?? c.file.replace(/\.json$/, "");
    await updateIndex(id, {
      file: c.file, status: "rendering", claimedAt: new Date().toISOString(),
      attempts: (prev?.attempts ?? 0) + 1, error: undefined,
    });
    await stage(id, "claimed");
    try {
      let item: Item;
      if ((c.raw as { format?: string } | null)?.format === "whatif") {
        const story = await resolveSponsor(WhatIf.parse(c.raw));
        if (story.id !== id) throw new Error("id в файле не совпадает");
        await preflightWhatIf(story);
        item = { kind: "whatif", id, story };
      } else {
        const parsed = parseScript(c.raw);
        if (parsed.id !== id) throw new Error("id в файле не совпадает");
        const script = await resolveSponsor(parsed);
        await preflight(script);
        item = { kind: "dialog", id, script };
      }
      const sp = sponsorOf(item);
      if (sp) {
        await ensureBannerMeta(sp.asset);
        await updateIndex(id, { sponsorAsset: sp.asset });
      }
      await stage(id, "tts");
      if (item.kind === "dialog") await ttsEpisode(item.script);
      else await ttsLines(id, whatIfLines(item.story).map((text) => ({ who: "narrator", text })));
      log(`TTS ok: ${id}${sp ? `, баннер ${sp.asset}` : ""}`);
      jobs.push({ file: c.file, item });
    } catch (e) {
      const msg = e instanceof Error ? e.message : String(e);
      log(`FAIL ${c.file}: ${msg}`);
      await stage(id, "FAILED", msg.slice(0, 300));
      await updateIndex(id, { status: "failed", error: msg });
      await finish(c.file, "failed");
    }
  }
  if (!jobs.length) {
    log("Очередь пуста или нечего рендерить");
    return;
  }

  // 2. Бандл один на запуск.
  for (const j of jobs) await stage(j.item.id, "bundle");
  const serveUrl = await bundle({ entryPoint: path.resolve("src/index.ts"), publicDir: path.resolve("public") });
  await mkdir("out", { recursive: true });

  // 3. Рендер + постинг.
  for (const { file, item } of jobs) {
    const id = item.id;
    try {
      await stage(id, "render");
      const [compId, inputProps] =
        item.kind === "dialog"
          ? (["Episode", { script: item.script, timeline: null }] as const)
          : (["WhatIf", { story: item.story, timeline: null }] as const);
      const composition = await selectComposition({ serveUrl, id: compId, inputProps });
      const out = path.resolve("out", `${id}.mp4`);
      let lastBucket = -1;
      await renderMedia({
        composition, serveUrl, codec: "h264", crf: 20, outputLocation: out, inputProps,
        onProgress: ({ progress }) => {
          const b = Math.floor(progress * 4);
          if (b !== lastBucket) {
            lastBucket = b;
            log(`${id} render ${b * 25}%`);
          }
        },
      });
      const durationSec = Math.round((composition.durationInFrames / composition.fps) * 10) / 10;
      // Отдельная обложка: чистый кадр самого жуткого момента + крупная надпись (для бота и ручной загрузки в TikTok).
      let coverFile: string | undefined;
      if (item.kind === "whatif") {
        try {
          const coverComp = await selectComposition({ serveUrl, id: "WhatIfCover", inputProps: { story: item.story } });
          coverFile = path.resolve("out", `${id}.cover.jpg`);
          await renderStill({ composition: coverComp, serveUrl, inputProps: { story: item.story }, output: coverFile, imageFormat: "jpeg", jpegQuality: 92 });
        } catch (e) {
          log(`${id}: обложка не собралась: ${e instanceof Error ? e.message : e}`);
          coverFile = undefined;
        }
      }
      await updateIndex(id, { status: "rendered", renderedAt: new Date().toISOString(), durationSec });
      log(`render ok: ${out} (${durationSec}s, ${(await stat(out)).size} байт)`);

      if (NO_POST) {
        await stage(id, "done", "пробный прогон, эпизод возвращён в очередь");
        await finish(file, "pending");
        continue;
      }

      // Обложка = кадр, где на экране субтитр первой реплики (хук), а не пустой первый кадр.
      const tl = (composition.props as { timeline: Timeline }).timeline;
      const first = tl.segments[0];
      const coverMs = Math.round((first.start + first.dur * 0.6) * 1000);

      // TT_MODE=telegram: в TikTok API не идём, готовое видео + обложка + текст уходят в Телеграм (шаг «Описание в Телеграм»).
      if (process.env.TT_MODE === "telegram") {
        await writeFile(
          path.resolve("out", `${id}.tg.json`),
          JSON.stringify({
            id, mode: "telegram", coverSec: coverMs / 1000, cover: coverFile, caption: caption(item),
            title: item.kind === "whatif" ? item.story.hook : id,
          }),
        );
        await updateIndex(id, { status: "delivered", postedAt: new Date().toISOString(), error: undefined });
        await stage(id, "done", "готовое видео — в Телеграм");
        await finish(file, "done");
        continue;
      }
      const postMode = process.env.TT_MODE === "zernio" ? "zernio" : process.env.TT_MODE === "direct" ? "direct" : "inbox";
      await stage(id, "post", postMode);
      try {
        const r = await postWithFallback(
          out,
          { caption: caption(item), durationSec, branded: !!sponsorOf(item), coverMs, coverFile },
          (m) => log(`${id}: ${m}`),
        );
        await updateIndex(id, {
          status: "posted", postedAt: new Date().toISOString(),
          publishId: r.publishId, postStatus: r.status, postId: r.postId,
          error: r.fallbackError ? `direct не удался, ушло в черновик: ${r.fallbackError}` : undefined,
        });
        if (r.mode === "inbox") await saveCaption(id, caption(item));
        // TikTok принял файл, но не довёл до черновика за отведённое время — серия не теряется: видео идёт в Телеграм.
        const stuck = r.mode === "inbox" && r.status !== "SEND_TO_USER_INBOX";
        if (stuck) log(`${id}: TikTok не обработал загрузку (${r.status}) — отправляю видео в Телеграм`);
        // Для бота: шаг «Описание в Телеграм» в farm.yml пришлёт текст и обложку (или видео целиком) в тему «Описание».
        await writeFile(
          path.resolve("out", `${id}.tg.json`),
          JSON.stringify({
            id, mode: stuck ? "telegram" : r.mode, coverSec: coverMs / 1000, cover: coverFile, caption: caption(item),
            title: item.kind === "whatif" ? item.story.hook : id, postUrl: r.postUrl,
          }),
        );
        await stage(id, "done", `${r.mode}${r.fallbackError ? " (fallback to draft)" : ""}, ${r.status}`);
        await finish(file, "done");
      } catch (e) {
        const msg = e instanceof Error ? e.message : String(e);
        // Если Zernio не сработал (ключ истёк / сервис недоступен) — серия не пропадает, отправляем видео в Телеграм как раньше.
        if (process.env.TT_MODE === "zernio") {
          log(`${id}: Zernio не сработал (${msg}) — отправляю готовое видео в Телеграм`);
          await writeFile(
            path.resolve("out", `${id}.tg.json`),
            JSON.stringify({
              id, mode: "telegram", coverSec: coverMs / 1000, cover: coverFile, caption: caption(item),
              title: item.kind === "whatif" ? item.story.hook : id, postError: msg.slice(0, 220),
            }),
          );
          await updateIndex(id, { status: "delivered", postedAt: new Date().toISOString(), error: `zernio fallback: ${msg}` });
          await stage(id, "done", `zernio не прошёл → отправлено в Телеграм: ${msg.slice(0, 180)}`);
          await finish(file, "done");
          continue;
        }
        // Даже черновик не ушёл: ролик собран, джоб не роняем, эпизод вернётся в очередь (до 3 попыток).
        const attempts = (await readIndex()).find((r) => r.id === id)?.attempts ?? 1;
        const giveUp = attempts >= 3;
        await updateIndex(id, { status: giveUp ? "failed" : "rendered", error: `post: ${msg}` });
        await stage(id, "POST FAILED", `${msg.slice(0, 300)}${giveUp ? " — попытки кончились" : " — вернётся в очередь"}`);
        await finish(file, giveUp ? "failed" : "pending");
      }
    } catch (e) {
      const msg = e instanceof Error ? e.message : String(e);
      log(`FAIL ${id}: ${msg}`);
      await stage(id, "FAILED", msg.slice(0, 300));
      await updateIndex(id, { status: "failed", error: msg });
      await finish(file, "failed");
    }
  }
}

main().catch((e) => {
  console.error(e);
  process.exit(1);
});
