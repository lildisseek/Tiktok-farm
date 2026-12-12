import { Composition, getRemotionEnvironment, staticFile, type CalculateMetadataFunction } from "remotion";
import { Episode, type EpisodeProps } from "./scenes/Episode";
import { audioName, buildTimeline, estimateAudio, FPS, isVideoAsset, type LineAudio } from "./timeline";
import type { Script } from "./schema";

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
);
