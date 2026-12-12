// Чистые функции без node-импортов: используются и в render.ts (Node), и в calculateMetadata (браузер).
import type { Script } from "./schema";

export type Reaction = "neutral" | "angry" | "sad" | "smug";

/** Слово с абсолютным временем от начала ролика, мс. */
export type Word = { text: string; startMs: number; endMs: number };

/** То, что tts.ts кладёт рядом с mp3 в public/audio/<name>.json. Время слов — от начала реплики. */
export type LineAudio = {
  text: string;
  voice: string;
  dur: number; // секунды, ffprobe
  words: { text: string; start: number; end: number }[];
};

export type Seg = {
  idx: number;
  who: string;
  text: string;
  react: Reaction;
  audio: string | null; // путь внутри public/, null = превью без звука
  start: number; // сек
  dur: number; // сек
  words: Word[];
};

export type SponsorSeg = { asset: string; start: number; dur: number; video: boolean };

/** Видео-баннер (webm с прозрачностью или mp4) или картинка. */
export const isVideoAsset = (asset: string) => /\.(webm|mp4|mov)$/i.test(asset);

export type Timeline = { segments: Seg[]; sponsor: SponsorSeg | null; total: number };

export const FPS = 30;
const HEAD = 0.3; // тишина в начале
const GAP = 0.25; // пауза между репликами
const TAIL = 0.8; // хвост в конце

/** Имя файла озвучки. Индекс обязателен: один персонаж говорит несколько раз. */
export const audioName = (id: string, idx: number, who: string) =>
  `${id}_${String(idx).padStart(2, "0")}_${who}`;

/** Грубая оценка для превью в Studio, когда озвучки ещё нет. */
export function estimateAudio(text: string): LineAudio {
  const tokens = text.split(/\s+/).filter(Boolean);
  const per = 0.32;
  return {
    text,
    voice: "",
    dur: Math.max(0.8, tokens.length * per),
    words: tokens.map((t, i) => ({ text: t, start: i * per, end: (i + 1) * per - 0.04 })),
  };
}

/**
 * Склеивает реплики в таймлайн. Баннер спонсора не перекрывает реплики,
 * а вставляется паузой: start — перед первой, midroll — после середины, end — после последней.
 */
export function buildTimeline(
  script: Script,
  audios: (LineAudio & { file: string | null })[],
  sponsorDur?: number, // реальная длина видео-баннера; для картинки — sponsor.seconds
): Timeline {
  if (audios.length !== script.lines.length) {
    throw new Error(`audios (${audios.length}) != lines (${script.lines.length})`);
  }
  const sp = script.sponsor;
  const midAfter = Math.floor(script.lines.length / 2) - 1; // индекс реплики, после которой midroll
  let cursor = HEAD;
  let sponsor: SponsorSeg | null = null;

  const placeSponsor = () => {
    if (!sp) return;
    const dur = sponsorDur ?? sp.seconds;
    sponsor = { asset: sp.asset, start: cursor, dur, video: isVideoAsset(sp.asset) };
    cursor += dur + GAP;
  };

  if (sp?.slot === "start") placeSponsor();

  const segments: Seg[] = script.lines.map((line, idx) => {
    const a = audios[idx];
    const start = cursor;
    const seg: Seg = {
      idx,
      who: line.who,
      text: line.text,
      react: line.react ?? "neutral",
      audio: a.file,
      start,
      dur: a.dur,
      words: a.words.map((w) => ({
        text: w.text,
        startMs: Math.round((start + w.start) * 1000),
        endMs: Math.round((start + w.end) * 1000),
      })),
    };
    cursor += a.dur + GAP;
    if (sp?.slot === "midroll" && idx === midAfter) placeSponsor();
    return seg;
  });

  if (sp?.slot === "end") placeSponsor();

  const total = cursor - GAP + TAIL;
  return { segments, sponsor, total: Math.round(total * 1000) / 1000 };
}

/** Разбивка выравнивания ElevenLabs по символам на слова. */
export function charsToWords(
  chars: string[],
  starts: number[],
  ends: number[],
): LineAudio["words"] {
  const words: LineAudio["words"] = [];
  let cur: { text: string; start: number; end: number } | null = null;
  chars.forEach((c, i) => {
    if (/\s/.test(c)) {
      if (cur) words.push(cur);
      cur = null;
      return;
    }
    if (!cur) cur = { text: c, start: starts[i], end: ends[i] };
    else {
      cur.text += c;
      cur.end = ends[i];
    }
  });
  if (cur) words.push(cur);
  return words;
}
