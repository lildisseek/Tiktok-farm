import {
  AbsoluteFill, Audio, Img, OffthreadVideo, Sequence, spring, staticFile, useCurrentFrame, useVideoConfig, interpolate,
} from "remotion";
import type { Script } from "../schema";
import type { Seg, Timeline } from "../timeline";
import { Background } from "./Backgrounds";
import { Character } from "./Character";
import { Captions } from "./Captions";

export type EpisodeProps = { script: Script; timeline: Timeline | null };

/** Открытие рта 0..1: только когда в текущий момент звучит слово. */
function mouthAt(seg: Seg | undefined, ms: number, frame: number): number {
  if (!seg) return 0;
  const speaking = seg.words.some((w) => ms >= w.startMs && ms <= w.endMs);
  return speaking ? 0.35 + 0.65 * Math.abs(Math.sin(frame * 0.85)) : 0;
}

export const Episode: React.FC<EpisodeProps> = ({ script, timeline }) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  if (!timeline) return null; // заполняется в calculateMetadata

  const t = frame / fps;
  const ms = t * 1000;
  const active = timeline.segments.find((s) => t >= s.start && t < s.start + s.dur);
  const [left, right] = script.chars;

  const charState = (who: string) => {
    const isActive = active?.who === who;
    // последняя реакция этого персонажа до текущего момента
    const last = [...timeline.segments].reverse().find((s) => s.who === who && s.start <= t);
    const pop = isActive
      ? spring({ frame: frame - Math.round(active!.start * fps), fps, config: { damping: 12, mass: 0.6 } })
      : 0;
    return {
      react: last?.react ?? "neutral",
      mouth: isActive ? mouthAt(active, ms, frame) : 0,
      active: isActive,
      pop,
    };
  };

  const sp = timeline.sponsor;
  // Пока играет видео-баннер, сцена стоит (реплик нет) и размывается — как в сериях с баннером WinDrop.
  const blur = sp?.video
    ? interpolate(t, [sp.start - 0.15, sp.start, sp.start + sp.dur, sp.start + sp.dur + 0.15], [0, 1, 1, 0], {
        extrapolateLeft: "clamp", extrapolateRight: "clamp",
      })
    : 0;

  return (
    <AbsoluteFill style={{ background: "#111" }}>
      <AbsoluteFill
        style={
          blur
            ? { filter: `blur(${18 * blur}px) brightness(${1 - 0.12 * blur})`, transform: `scale(${1 + 0.06 * blur})` }
            : undefined
        }
      >
      <Background bg={script.bg} />

      {/* Персонажи: низ кадра выше зоны интерфейса TikTok (~400px снизу) */}
      <AbsoluteFill>
        <div style={{ position: "absolute", left: 20, bottom: 400 }}>
          <Character who={left} side="left" {...charState(left)} />
        </div>
        <div style={{ position: "absolute", right: 20, bottom: 400 }}>
          <Character who={right} side="right" {...charState(right)} />
        </div>
      </AbsoluteFill>

      {timeline.segments.map((s) => (
        <Sequence
          key={s.idx}
          from={Math.round(s.start * fps)}
          durationInFrames={Math.max(1, Math.ceil(s.dur * fps))}
          name={`${s.idx} ${s.who}`}
        >
          {s.audio && <Audio src={staticFile(s.audio)} />}
        </Sequence>
      ))}

      <Captions segments={timeline.segments} leftWho={left} />
      </AbsoluteFill>

      {sp && (
        <Sequence from={Math.round(sp.start * fps)} durationInFrames={Math.ceil(sp.dur * fps)} name="sponsor">
          {sp.video ? <SponsorVideo asset={sp.asset} /> : <SponsorCard asset={sp.asset} />}
        </Sequence>
      )}
    </AbsoluteFill>
  );
};

const SponsorCard: React.FC<{ asset: string }> = ({ asset }) => {
  const frame = useCurrentFrame();
  const { fps, durationInFrames } = useVideoConfig();
  const inS = spring({ frame, fps, config: { damping: 14 } });
  const out = interpolate(frame, [durationInFrames - 8, durationInFrames], [1, 0], {
    extrapolateLeft: "clamp", extrapolateRight: "clamp",
  });
  return (
    <AbsoluteFill
      style={{
        justifyContent: "center", alignItems: "center",
        background: `rgba(0,0,0,${0.55 * inS * out})`,
      }}
    >
      <Img
        src={staticFile(`brands/${asset}`)}
        style={{ width: 900, transform: `scale(${0.85 + 0.15 * inS})`, opacity: inS * out, borderRadius: 32 }}
      />
    </AbsoluteFill>
  );
};

/** Видео-баннер по центру, ~92% ширины кадра, со своим звуком. Фон баннера уже прозрачный (webm с альфой). */
export const SponsorVideo: React.FC<{ asset: string }> = ({ asset }) => (
  <AbsoluteFill style={{ justifyContent: "center", alignItems: "center" }}>
    <OffthreadVideo
      src={staticFile(`brands/${asset}`)}
      transparent={/\.webm$/i.test(asset)}
      style={{ width: 994 }}
    />
  </AbsoluteFill>
);
