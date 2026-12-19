import { Composition, getRemotionEnvironment, staticFile, type CalculateMetadataFunction } from "remotion";
import { Episode, type EpisodeProps } from "./scenes/Episode";
import { audioName, buildTimeline, estimateAudio, FPS, isVideoAsset, type LineAudio } from "./timeline";
import type { Script } from "./schema";
import { WhatIfEpisode, type WhatIfProps } from "./scenes/WhatIfEpisode";
import { buildWhatIfTimeline, whatIfLines, WhatIf as WhatIfSchema, type WhatIf } from "./whatif";

/** Общая загрузка озвучки из public/audio/<name>.json; в Studio без неё — примерные длительности. */
async function loadAudios(id: string, lines: { who: string; text: string }[], abortSignal: AbortSignal) {
  const rendering = getRemotionEnvironment().isRendering;
  return Promise.all(
    lines.map(async (line, i) => {
      const name = audioName(id, i, line.who);
      try {
        const res = await fetch(staticFile(`audio/${name}.json`), { signal: abortSignal });
        if (!res.ok) throw new Error(String(res.status));
        const a = (await res.json()) as LineAudio;
        return { ...a, file: `audio/${name}.mp3` };
      } catch (e) {
        if (rendering) throw new Error(`Нет озвучки ${name}: ${(e as Error).message}`);
        return { ...estimateAudio(line.text), file: null };
      }
    }),
  );
}

async function loadBannerDur(asset: string | undefined, abortSignal: AbortSignal) {
  if (!asset || !isVideoAsset(asset)) return undefined;
  try {
    const r = await fetch(staticFile(`brands/${asset}.json`), { signal: abortSignal });
    return ((await r.json()) as { dur: number }).dur;
  } catch {
    if (getRemotionEnvironment().isRendering) throw new Error(`Нет длительности баннера ${asset}`);
    return undefined;
  }
}

const calcWhatIf: CalculateMetadataFunction<WhatIfProps> = async ({ props, abortSignal }) => {
  const { story } = props;
  const lines = whatIfLines(story).map((text) => ({ who: "narrator", text }));
  const audios = await loadAudios(story.id, lines, abortSignal);
  const timeline = buildWhatIfTimeline(story, audios, await loadBannerDur(story.sponsor?.asset, abortSignal));
  return { durationInFrames: Math.max(1, Math.ceil(timeline.total * FPS)), props: { ...props, timeline } };
};

import { WhatIfCover } from "./scenes/WhatIfCover";
import { N911Episode, type N911Timeline } from "./scenes/N911Episode";

/** «911»: таймлайн целиком приходит в props.tl (scripts/n911_build.py → episodes/911/<серия>/build/tl.json). */
const calcN911: CalculateMetadataFunction<{ tl: N911Timeline }> = async ({ props }) => ({
  durationInFrames: Math.max(1, Math.ceil(props.tl.total * FPS)),
});
const emptyN911: N911Timeline = {
  id: "n911_00", title: "ЗВОНОК №0", place: "", total: 3, hookEnd: 1, finale: 99, shot: 99, endCard: 99,
  bangs: [], rattles: [], passes: [], clock: [[0, 0]], segs: [], outro: [],
};
import sampleJson from "./sample-whatif.json";
const sampleWhatIf: WhatIf = WhatIfSchema.parse({ ...sampleJson, sponsor: { asset: "windrop/banner_two.webm" } });

/**
 * Таймлайн считается здесь, а не в компоненте:
 * на вход приходит только сценарий (inputProps.script), а длительности и таймкоды слов
 * читаются из public/audio/<name>.json, которые заранее записал tts.ts.
 * Результат уходит в props.timeline, длительность — в durationInFrames.
 */
const calculateMetadata: CalculateMetadataFunction<EpisodeProps> = async ({ props, abortSignal }) => {
  const { script } = props;
  const rendering = getRemotionEnvironment().isRendering;

  const audios = await Promise.all(
    script.lines.map(async (line, i) => {
      const name = audioName(script.id, i, line.who);
      try {
        const res = await fetch(staticFile(`audio/${name}.json`), { signal: abortSignal });
        if (!res.ok) throw new Error(String(res.status));
        const a = (await res.json()) as LineAudio;
        return { ...a, file: `audio/${name}.mp3` };
      } catch (e) {
        // При рендере тихий ролик недопустим — падаем. В Studio показываем превью без звука.
        if (rendering) throw new Error(`Нет озвучки ${name}: ${(e as Error).message}`);
        return { ...estimateAudio(line.text), file: null };
      }
    }),
  );

  // Длина видео-баннера — из public/brands/<asset>.json, который пишет render.ts (ffprobe).
  let sponsorDur: number | undefined;
  if (script.sponsor && isVideoAsset(script.sponsor.asset)) {
    try {
      const r = await fetch(staticFile(`brands/${script.sponsor.asset}.json`), { signal: abortSignal });
      sponsorDur = ((await r.json()) as { dur: number }).dur;
    } catch (e) {
      if (rendering) throw new Error(`Нет длительности баннера ${script.sponsor.asset}`);
    }
  }

  const timeline = buildTimeline(script, audios, sponsorDur);
  return {
    durationInFrames: Math.max(1, Math.ceil(timeline.total * FPS)),
    props: { ...props, timeline },
  };
};

const sample: Script = {
  id: "ep_001",
  chars: ["cat", "dog"],
  bg: "bgs/kitchen.png",
  lines: [
    { who: "cat", text: "Ты опять сервер положил?", react: "smug" },
    { who: "dog", text: "В третий раз за неделю.", react: "sad" },
    { who: "cat", text: "А бэкап?", react: "angry" },
    { who: "dog", text: "Бэкап лежал на том же сервере.", react: "neutral" },
  ],
  sponsor: { asset: "windrop/banner_two.webm", slot: "midroll", seconds: 4 },
};

export const Root: React.FC = () => (
  <>
  <Composition
    id="WhatIfCover"
    component={WhatIfCover}
    fps={FPS}
    width={1080}
    height={1920}
    durationInFrames={1}
    defaultProps={{ story: { ...sampleWhatIf, cover: "ОН ВЕРНУЛСЯ|НО ЭТО НЕ ОН" } }}
  />
  <Composition
    id="WhatIf"
    component={WhatIfEpisode}
    fps={FPS}
    width={1080}
    height={1920}
    durationInFrames={1}
    defaultProps={{ story: sampleWhatIf, timeline: null }}
    calculateMetadata={calcWhatIf}
  />
  <Composition
    id="N911"
    component={N911Episode}
    fps={FPS}
    width={1080}
    height={1920}
    durationInFrames={1}
    defaultProps={{ tl: emptyN911 }}
    calculateMetadata={calcN911}
  />
  <Composition
    id="Episode"
    component={Episode}
    fps={FPS}
    width={1080}
    height={1920}
    durationInFrames={1}
    defaultProps={{ script: sample, timeline: null }}
    calculateMetadata={calculateMetadata}
  />
  </>
);
