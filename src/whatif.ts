// Формат «Что если…»: рассказчик, сцены кодом, баннер на клиффхэнгере.
// Без node-импортов: используется и в render.ts, и в calculateMetadata (браузер).
import { z } from "zod";
import { isVideoAsset, type LineAudio, type Seg, type SponsorSeg } from "./timeline";

export const SCENES = [
  "street-fog", // двор в тумане, фонарь, забор
  "stairwell", // подъезд: зелёная стена, окно, лампочка, дверь квартиры
  "apartment", // комната ночью: кровать, окно с луной, лампа
  "kitchen", // кухня ночью: холодильник, окно, свет из холодильника
  "elevator", // кабина лифта, мигающая лампа
  "corridor", // тёмный коридор, дверь со светом из-под неё
  "phone", // телефон в руке крупно, на экране текст из поля screen
  "question", // финал: тьма, светящиеся глаза, знак вопроса
] as const;
export type SceneKey = (typeof SCENES)[number];

export const SFX = [
  "wind_fog", "door_knocks", "door_knock_creak", "monster_howl", "running_steps", "distant_scream",
  "sirens", "cat_yowl_door", "fridge_open_hum", "plug_pull_fridge_off", "icy_gust", "whoosh",
] as const;

export const Beat = z.object({
  text: z.string().min(1),
  scene: z.enum(SCENES),
  /** Что делает герой («ты»). none — героя нет в кадре. */
  hero: z.enum(["walk", "idle", "look", "scared", "none"]).default("idle"),
  /** Собака/существо в кадре. */
  dog: z.enum(["walk", "sit", "stand", "none"]).default("none"),
  /** Свет: normal — мягкий обычный, flicker — мигает, dark — почти темно, red — красный (поворот). */
  light: z.enum(["normal", "flicker", "dark", "red"]).default("normal"),
  /** Рентген: в красном свете у собаки видны кости — главный приём твиста. */
  xray: z.boolean().default(false),
  /** Нечто в кадре: shadow — высокая тень со светящимися глазами, double — твой двойник с жуткой улыбкой.
   *  При light: "flicker" видно только в моменты, когда свет гаснет. */
  thing: z.enum(["none", "shadow", "double"]).default("none"),
  /** Открыто: на кухне — холодильник распахнут, внутри свет. */
  open: z.boolean().default(false),
  /** Крупный план на персонаже. */
  shot: z.enum(["wide", "close"]).default("wide"),
  /** Текст на экране телефона (scene: "phone") или цифры на табло лифта (scene: "elevator"). */
  screen: z.string().max(80).optional(),
  /** Звук из библиотеки в начале бита. */
  sfx: z.enum(SFX).optional(),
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
  /** Надпись на обложку: 2–6 слов, строки через «|», последняя строка выделяется цветом. Пример: "ОН ВЕРНУЛСЯ|НО ЭТО НЕ ОН". */
  cover: z.string().max(48).optional(),
  /** Номер бита для кадра обложки (если автоматический выбор не тот). */
  coverBeat: z.number().int().min(0).optional(),
});
export type WhatIf = z.infer<typeof WhatIf>;

/** Кадр для обложки: самый жуткий бит (рентген в красном свете → красный свет → бит перед баннером). */
export function coverBeat(w: WhatIf): number {
  if (w.coverBeat !== undefined && w.coverBeat < w.beats.length) return w.coverBeat;
  const i = w.beats.findIndex((b) => b.xray && b.light === "red");
  if (i >= 0) return i;
  const th = w.beats.findIndex((b) => b.thing !== "none" && b.light === "red");
  if (th >= 0) return th;
  const darkThing = w.beats.findIndex((b) => b.thing !== "none" && (b.light === "dark" || b.light === "flicker"));
  if (darkThing >= 0) return darkThing;
  const anyThing = w.beats.findIndex((b) => b.thing !== "none");
  if (anyThing >= 0) return anyThing;
  const r = w.beats.findIndex((b) => b.light === "red");
  if (r >= 0) return r;
  return Math.min(w.cliff, w.beats.length - 1);
}
export type Beat = z.infer<typeof Beat>;

/** Все фразы для озвучки: [0] — крючок, дальше биты. */
export const whatIfLines = (w: WhatIf) => [w.hook, ...w.beats.map((b) => b.text)];

export type BeatView = Omit<z.infer<typeof Beat>, "text">;
export type WISeg = Seg & { view: BeatView; emph?: string; sfx?: string; isHook: boolean };
export type WITimeline = { segments: WISeg[]; sponsor: SponsorSeg | null; total: number };

const HEAD = 0.75; // первые 0,7 с — плашка «Не смотрите ночью», голос вступает к её концу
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
      view: i === 0
        ? { scene: w.hookScene, hero: "walk", dog: "none", thing: "none", open: false, light: "normal", xray: false, shot: "wide" }
        : (({ text: _t, ...rest }) => rest)(beat!),
      emph: beat?.emph,
      sfx: beat?.sfx,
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
