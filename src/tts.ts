// Озвучка эпизода локально: scripts/tts_local.py (Piper + Whisper). Платных API нет.
import { execFile } from "node:child_process";
import { readFile, writeFile, access, mkdtemp } from "node:fs/promises";
import { tmpdir } from "node:os";
import path from "node:path";
import { promisify } from "node:util";
import { audioName, type LineAudio } from "./timeline";
import type { Script } from "./schema";

const run = promisify(execFile);
const PY = process.env.PYTHON ?? "python3";

export type Voice = { engine?: "piper" | "vosk"; model: string; speaker?: number; pitch?: number; speed?: number };

let voicesCache: Record<string, Voice> | null = null;
export async function loadVoices(): Promise<Record<string, Voice>> {
  if (voicesCache) return voicesCache;
  voicesCache = JSON.parse(await readFile("voices.json", "utf8")) as Record<string, Voice>;
  return voicesCache;
}

const voiceKey = (v: Voice) => `${v.engine ?? "piper"}|${v.model}|${v.speaker ?? ""}|${v.pitch ?? 1}|${v.speed ?? 1}`;
const exists = (p: string) => access(p).then(() => true, () => false);

/** Озвучивает все реплики. Уже озвученные (тот же текст и голос) пропускает. */
export async function ttsEpisode(script: Script): Promise<void> {
  return ttsLines(script.id, script.lines);
}

export async function ttsLines(id: string, lines: { who: string; text: string }[]): Promise<void> {
  const voices = await loadVoices();
  const jobs: (Voice & { name: string; text: string; voiceKey: string })[] = [];

  for (const [i, l] of lines.entries()) {
    const v = voices[l.who];
    if (!v) throw new Error(`Нет голоса для "${l.who}" в voices.json`);
    const name = audioName(id, i, l.who);
    const meta = path.resolve("public/audio", `${name}.json`);
    if ((await exists(meta)) && (await exists(meta.replace(/\.json$/, ".mp3")))) {
      const old = JSON.parse(await readFile(meta, "utf8")) as LineAudio;
      if (old.text === l.text && old.voice === voiceKey(v)) continue;
    }
    jobs.push({ ...v, name, text: l.text, voiceKey: voiceKey(v) });
  }
  if (!jobs.length) return;

  const dir = await mkdtemp(path.join(tmpdir(), "tts-"));
  const file = path.join(dir, "jobs.json");
  await writeFile(file, JSON.stringify(jobs));
  try {
    const { stdout } = await run(PY, ["scripts/tts_local.py", file], { maxBuffer: 16 * 1024 * 1024 });
    process.stdout.write(stdout);
  } catch (e) {
    const err = e as { stderr?: string; message: string };
    throw new Error(`Озвучка упала: ${err.stderr?.slice(-2000) || err.message}`);
  }
}
