import { AbsoluteFill, Audio, Sequence, interpolate, random, spring, staticFile, useCurrentFrame, useVideoConfig } from "remotion";
import type { WhatIf, WISeg, WITimeline } from "../whatif";

/** Фоновая музыка (ElevenLabs, инструментал). Трек выбирается по id эпизода, чтобы ролики звучали по-разному. */
const MUSIC = ["music/horror_ambient_1.mp3", "music/horror_ambient_2.mp3", "music/horror_ambient_3.mp3", "music/horror_ambient_4.mp3"];
const pickMusic = (id: string) => MUSIC[[...id].reduce((a, c) => a + c.charCodeAt(0), 0) % MUSIC.length];
import { Captions } from "./Captions";
import { SponsorVideo } from "./Episode";
import { StageView } from "./Stage";

export type WhatIfProps = { story: WhatIf; timeline: WITimeline | null };

const norm = (s: string) => s.toLowerCase().replace(/[^a-zа-яё0-9 ]/gi, "").trim();

/** Сцена бита: медленный наезд камеры, вспышка на склейке, тряска на ударном слове. */
const Shot: React.FC<{ seg: WISeg; durFrames: number; first: boolean }> = ({ seg, durFrames, first }) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const zoom = interpolate(frame, [0, durFrames], [1.0, 1.09]);
  const flash = first ? 0 : interpolate(frame, [0, 4], [0.85, 0], { extrapolateRight: "clamp" });

  // ударное слово: первые 0,35 с его звучания
  let hit = 0;
  if (seg.emph) {
    const target = norm(seg.emph).split(" ")[0];
    const w = seg.words.find((x) => norm(x.text).startsWith(target));
    if (w) {
      const local = (w.startMs / 1000 - seg.start) * fps;
      hit = interpolate(frame, [local, local + 3, local + 11], [0, 1, 0], { extrapolateLeft: "clamp", extrapolateRight: "clamp" });
    }
  }
  const dx = hit ? (random(`sx${frame}`) - 0.5) * 34 * hit : 0;
  const dy = hit ? (random(`sy${frame}`) - 0.5) * 34 * hit : 0;

  return (
    <AbsoluteFill>
      <AbsoluteFill style={{ transform: `translate(${dx}px, ${dy}px) scale(${zoom + hit * 0.04})` }}>
        <StageView view={seg.view} durFrames={durFrames} />
      </AbsoluteFill>
      <AbsoluteFill style={{ background: "#ff2b3d", opacity: hit * 0.22, mixBlendMode: "screen" }} />
      <AbsoluteFill style={{ background: "#fff", opacity: flash }} />
    </AbsoluteFill>
  );
};

/** Крючок: вопрос крупно, влетает с ударом. */
const HookTitle: React.FC<{ text: string }> = ({ text }) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  // с кадра 0 текст уже на месте (TikTok в черновиках часто берёт обложкой первый кадр), удар — лёгкий «пульс»
  const s = spring({ frame: frame + 6, fps, config: { damping: 11, mass: 0.7 } });
  return (
    <AbsoluteFill style={{ background: "rgba(3,4,10,.45)", alignItems: "center", justifyContent: "flex-start", paddingTop: 980 }}>
      <div
        style={{
          width: 940, textAlign: "center", fontFamily: "Arial Black, Arial, sans-serif", fontWeight: 900,
          fontSize: text.length > 45 ? 82 : 96, lineHeight: 1.08, color: "#fff", textTransform: "uppercase",
          WebkitTextStroke: "12px #000", paintOrder: "stroke fill",
          transform: `scale(${0.6 + 0.4 * s}) translateY(${(1 - s) * 80}px)`, opacity: Math.min(1, s * 1.4),
        }}
      >
        {text}
      </div>
    </AbsoluteFill>
  );
};

/** «НЕ СМОТРИТЕ НОЧЬЮ»: первые ~0,8 с на весь экран, потом уезжает вверх плашкой и держится до конца крючка. */
const NightWarning: React.FC<{ hookEnd: number }> = ({ hookEnd }) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const t = frame / fps;
  const flick = t < 0.8 && random(`w${Math.floor(frame / 2)}`) > 0.85 ? 0.35 : 1;
  const k = interpolate(t, [0.6, 0.95], [0, 1], { extrapolateLeft: "clamp", extrapolateRight: "clamp" });
  const fade = interpolate(t, [hookEnd - 0.3, hookEnd], [1, 0], { extrapolateLeft: "clamp", extrapolateRight: "clamp" });
  return (
    <>
      <AbsoluteFill style={{ background: "#05050a", opacity: (1 - k) * 0.88 }} />
      <AbsoluteFill style={{ alignItems: "center" }}>
        <div
          style={{
            marginTop: interpolate(k, [0, 1], [780, 300]), opacity: flick * fade,
            transform: `scale(${interpolate(k, [0, 1], [1.25, 0.62])})`,
            fontFamily: "Arial Black, Arial, sans-serif", fontWeight: 900, fontSize: 96, lineHeight: 1.02,
            color: "#ff2d3f", textAlign: "center", letterSpacing: 2,
            textShadow: "0 0 30px rgba(255,30,50,.65), 0 6px 0 #000", WebkitTextStroke: "3px #200",
          }}
        >
          ⚠ НЕ СМОТРИТЕ<br />НОЧЬЮ
        </div>
      </AbsoluteFill>
    </>
  );
};

const SeriesTag: React.FC = () => (
  <div
    style={{
      position: "absolute", top: 210, left: 60, padding: "10px 26px", borderRadius: 40,
      background: "rgba(255,213,74,.95)", color: "#111", fontFamily: "Arial Black, Arial, sans-serif",
      fontWeight: 900, fontSize: 40, letterSpacing: 1,
    }}
  >
    ЧТО ЕСЛИ…
  </div>
);

const Grain: React.FC = () => {
  const frame = useCurrentFrame();
  return (
    <AbsoluteFill style={{ pointerEvents: "none" }}>
      <svg width={1080} height={1920}>
        <filter id="grain">
          <feTurbulence type="fractalNoise" baseFrequency="0.85" numOctaves={1} seed={Math.floor(frame / 2) % 50} />
          <feColorMatrix type="saturate" values="0" />
        </filter>
        <rect width={1080} height={1920} filter="url(#grain)" opacity={0.07} />
      </svg>
      <AbsoluteFill style={{ background: "radial-gradient(ellipse at 50% 40%, transparent 45%, rgba(0,0,0,.65) 100%)" }} />
    </AbsoluteFill>
  );
};

export const WhatIfEpisode: React.FC<WhatIfProps> = ({ story, timeline }) => {
  const frame = useCurrentFrame();
  const { fps, durationInFrames } = useVideoConfig();
  if (!timeline) return null;
  const t = frame / fps;
  const segs = timeline.segments;
  const sp = timeline.sponsor;
  const blur = sp?.video
    ? interpolate(t, [sp.start - 0.12, sp.start, sp.start + sp.dur, sp.start + sp.dur + 0.12], [0, 1, 1, 0], {
        extrapolateLeft: "clamp", extrapolateRight: "clamp",
      })
    : 0;

  return (
    <AbsoluteFill style={{ background: "#000" }}>
      <AbsoluteFill
        style={blur ? { filter: `blur(${18 * blur}px) brightness(${1 - 0.25 * blur})`, transform: `scale(${1 + 0.06 * blur})` } : undefined}
      >
        {segs.map((s, i) => {
          const from = i === 0 ? 0 : Math.round(s.start * fps);
          const to = i + 1 < segs.length ? Math.round(segs[i + 1].start * fps) : durationInFrames;
          const dur = Math.max(1, to - from);
          return (
            <Sequence key={s.idx} from={from} durationInFrames={dur} name={`${s.idx} ${s.view.scene}`}>
              <Shot seg={s} durFrames={dur} first={i === 0} />
            </Sequence>
          );
        })}
        <Grain />
        <SeriesTag />
        <Captions segments={segs.filter((s) => !s.isHook)} leftWho="narrator" top={1130} fontSize={80} />
        <Sequence from={Math.round((segs[0].start - 0.05) * fps)} durationInFrames={Math.round((segs[0].dur + 0.2) * fps)} name="hook">
          <HookTitle text={story.hook} />
        </Sequence>
        <NightWarning hookEnd={segs[0].start + segs[0].dur + 0.2} />
      </AbsoluteFill>

      {/* музыка тихо под голосом (~-18 dB), на время баннера уходит в ноль: у баннера свой звук */}
      <Audio
        src={staticFile(pickMusic(story.id))}
        loop
        volume={(f) => {
          const tt = f / fps;
          const fadeIn = Math.min(1, tt / 1.2);
          const fadeOut = Math.min(1, (durationInFrames / fps - tt) / 1.5);
          const duck = sp ? interpolate(tt, [sp.start - 0.3, sp.start, sp.start + sp.dur, sp.start + sp.dur + 0.4], [1, 0, 0, 1], {
            extrapolateLeft: "clamp", extrapolateRight: "clamp",
          }) : 1;
          return 0.13 * Math.max(0, fadeIn) * Math.max(0, fadeOut) * duck;
        }}
      />
      {segs.map((s) =>
        s.audio ? (
          <Sequence key={`a${s.idx}`} from={Math.round(s.start * fps)} durationInFrames={Math.max(1, Math.ceil(s.dur * fps))}>
            <Audio src={staticFile(s.audio)} />
          </Sequence>
        ) : null,
      )}

      {segs.map((s) =>
        s.sfx ? (
          <Sequence key={`fx${s.idx}`} from={Math.round(s.start * fps)} name={`sfx ${s.sfx}`}>
            <Audio src={staticFile(`sfx/${s.sfx}_${1 + ([...story.id].reduce((a, c) => a + c.charCodeAt(0), 0) + s.idx) % 4}.mp3`)} volume={0.45} />
          </Sequence>
        ) : null,
      )}

      {sp && (
        <Sequence from={Math.round(sp.start * fps)} durationInFrames={Math.ceil(sp.dur * fps)} name="sponsor">
          <SponsorVideo asset={sp.asset} />
        </Sequence>
      )}
    </AbsoluteFill>
  );
};
