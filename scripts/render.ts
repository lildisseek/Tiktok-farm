// Конвейер: claim из queue/pending -> TTS -> bundle -> render (CLI-рендерер) -> TikTok -> index.json.
// Запуск: npx tsx scripts/render.ts [--max 1] [--no-post]
import { access, appendFile, mkdir, readdir, readFile, writeFile } from "node:fs/promises";
import path from "node:path";
import { bundle } from "@remotion/bundler";
import { renderMedia, selectComposition } from "@remotion/renderer";
import type { Script } from "../src/schema";
import { isVideoAsset, type Timeline } from "../src/timeline";
import { loadVoices, ttsEpisode } from "../src/tts";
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

function caption(s: Script): string {
  // || а не ??: пустая переменная HASHTAGS приходит из workflow как "", и тогда нужны теги по умолчанию
  const tags = (process.env.HASHTAGS || "#мультик #юмор").split(/\s+/).filter(Boolean);
  for (const t of REQUIRED_TAGS) if (!tags.includes(t)) tags.push(t);
  const hook = s.lines[0].text;
  return `${hook}\n\n${tags.join(" ")}`.slice(0, 2200);
}

/**
 * "windrop/" (папка) -> конкретный баннер из неё, который выходил реже всех (по index.json).
 * Так баннеры чередуются сами, а сценарии не надо править.
 */
async function resolveSponsor(s: Script): Promise<Script> {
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

type Job = { file: string; script: Script };

async function main() {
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
      const parsed = parseScript(c.raw);
      if (parsed.id !== id) throw new Error("id в файле не совпадает");
      const script = await resolveSponsor(parsed);
      await preflight(script);
      if (script.sponsor) {
        await ensureBannerMeta(script.sponsor.asset);
        await updateIndex(id, { sponsorAsset: script.sponsor.asset });
      }
      await stage(id, "tts");
      await ttsEpisode(script);
      log(`TTS ok: ${script.id} (${script.lines.length} реплик)${script.sponsor ? `, баннер ${script.sponsor.asset}` : ""}`);
      jobs.push({ file: c.file, script });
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
  for (const j of jobs) await stage(j.script.id, "bundle");
  const serveUrl = await bundle({ entryPoint: path.resolve("src/index.ts"), publicDir: path.resolve("public") });
  await mkdir("out", { recursive: true });

  // 3. Рендер + постинг.
  for (const { file, script } of jobs) {
    const id = script.id;
    try {
      await stage(id, "render");
      const inputProps = { script, timeline: null };
      const composition = await selectComposition({ serveUrl, id: "Episode", inputProps });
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
      await updateIndex(id, { status: "rendered", renderedAt: new Date().toISOString(), durationSec });
      log(`render ok: ${out} (${durationSec}s)`);

      if (NO_POST) {
        await stage(id, "done", "пробный прогон, эпизод возвращён в очередь");
        await finish(file, "pending");
        continue;
      }

      // Обложка = кадр, где на экране субтитр первой реплики (хук), а не пустой первый кадр.
      const tl = (composition.props as { timeline: Timeline }).timeline;
      const first = tl.segments[0];
      const coverMs = Math.round((first.start + first.dur * 0.6) * 1000);
      await stage(id, "post", process.env.TT_MODE === "direct" ? "direct" : "inbox");
      try {
        const r = await postWithFallback(
          out,
          { caption: caption(script), durationSec, branded: !!script.sponsor, coverMs },
          (m) => log(`${id}: ${m}`),
        );
        await updateIndex(id, {
          status: "posted", postedAt: new Date().toISOString(),
          publishId: r.publishId, postStatus: r.status, postId: r.postId,
          error: r.fallbackError ? `direct не удался, ушло в черновик: ${r.fallbackError}` : undefined,
        });
        if (r.mode === "inbox") await saveCaption(id, caption(script));
        await stage(id, "done", `${r.mode}${r.fallbackError ? " (fallback to draft)" : ""}, ${r.status}`);
        await finish(file, "done");
      } catch (e) {
        // Даже черновик не ушёл: ролик собран, джоб не роняем, эпизод вернётся в очередь (до 3 попыток).
        const msg = e instanceof Error ? e.message : String(e);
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
