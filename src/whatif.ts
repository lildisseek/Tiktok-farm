// Формат «Что если…»: рассказчик, сцены кодом, баннер на клиффхэнгере.
// Без node-импортов: используется и в render.ts, и в calculateMetadata (браузер).
import { z } from "zod";
import { isVideoAsset, type LineAudio, type Seg, type SponsorSeg } from "./timeline";

export const SCENES = [
  "city-night", // ночной город, окна
  "kitchen-night", // тёмная кухня, луна в окне
  "fridge", // холодильник
  "fridge-eyes", // холодильник с глазами в щели
  "door", // приоткрытая дверь со светом
  "eye", // огромный глаз
  "phone", // телефон с уведомлением
  "cctv", // запись камеры с шумом и таймкодом
  "clock", // часы, стрелки крутятся
  "heart", // бьющееся сердце
  "crowd", // толпа силуэтов
  "space", // космос, планета
  "glitch", // помехи, сбой
  "question", // финал: большой знак вопроса
] as const;
export type SceneKey = (typeof SCENES)[number];

export const Beat = z.object({
  text: z.string().min(1),
  scene: z.enum(SCENES),
  /** Слово/фраза, на которой трясёт кадр и вспышка — один удар на бит, по желанию. */
  emph: z.string().optional(),
});

export const WhatIf = z.object({
  id: z.string(),
  format: z.literal("whatif"),
  /** Вопрос-крючок. Первые 2 секунды: крупно на экране + голос. */
  hook: z.string().min(10).max(90),
  hookScene: z.enum(SCENES),
  beats: z.array(Beat).min(5).max(12),
  /** Индекс бита, ПОСЛЕ которого идёт баннер (самый напряжённый момент). */
  cliff: z.number().int().min(1),
  sponsor: z.object({ asset: z.string() }).optional(),
  publishAt: z.string().optional(),
});
export type WhatIf = z.infer<typeof WhatIf>;
export type Beat = z.infer<typeof Beat>;

/** Все фразы для озвучки: [0] — крючок, дальше биты. */
export const whatIfLines = (w: WhatIf) => [w.hook, ...w.beats.map((b) => b.text)];

export type WISeg = Seg & { scene: SceneKey; emph?: string; isHook: boolean };
export type WITimeline = { segments: WISeg[]; sponsor: SponsorSeg | null; total: number };

const HEAD = 0.15; // крючок почти сразу
const GAP = 0.18; // плотный темп
const TAIL = 1.2; // финальный вопрос висит дольше

export function buildWhatIfTimeline(
  w: WhatIf,
  audios: (LineAudio & { file: string | null })[],
  sponsorDur?: number,
): WITimeline {
  const texts = whatIfLines(w);
  if (audios.length !== texts.length) throw new Error(`audios ${audios.length} != lines ${texts.length}`);
  if (w.cliff >= w.beats.length - 1) throw new Error("cliff должен стоять до последнего бита");

  let cursor = HEAD;
  let sponsor: SponsorSeg | null = null;
  const segments: WISeg[] = texts.map((text, i) => {
    const a = audios[i];
    const start = cursor;
    const beat = i === 0 ? null : w.beats[i - 1];
    const seg: WISeg = {
      idx: i,
      who: "narrator",
      text,
      react: "neutral",
      audio: a.file,
      start,
      dur: a.dur,
      words: a.words.map((x) => ({
        text: x.text,
        startMs: Math.round((start + x.start) * 1000),
        endMs: Math.round((start + x.end) * 1000),
      })),
      scene: i === 0 ? w.hookScene : beat!.scene,
      emph: beat?.emph,
      isHook: i === 0,
    };
    cursor += a.dur + GAP;
    if (w.sponsor && i - 1 === w.cliff) {
      const dur = sponsorDur ?? 5;
      sponsor = { asset: w.sponsor.asset, start: cursor, dur, video: isVideoAsset(w.sponsor.asset) };
      cursor += dur + GAP;
    }
    return seg;
  });
  return { segments, sponsor, total: Math.round((cursor - GAP + TAIL) * 1000) / 1000 };
}
