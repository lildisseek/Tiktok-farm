import { createTikTokStyleCaptions, type Caption } from "@remotion/captions";
import { AbsoluteFill, Sequence, useCurrentFrame, useVideoConfig } from "remotion";
import type { Seg } from "../timeline";

const COLORS = { left: "#FFD54A", right: "#7FE3FF" };

/** Вшитые субтитры: страницы по 2–4 слова, текущее слово подсвечено. Страница не переходит между репликами. */
export const Captions: React.FC<{ segments: Seg[]; leftWho: string; top?: number; fontSize?: number }> = ({
  segments, leftWho, top = 640, fontSize = 84,
}) => {
  const { fps } = useVideoConfig();
  return (
    <>
      {segments.flatMap((seg) => {
        const captions: Caption[] = seg.words.map((w, i) => ({
          text: (i === 0 ? "" : " ") + w.text,
          startMs: w.startMs,
          endMs: w.endMs,
          timestampMs: w.startMs,
          confidence: 1,
        }));
        const { pages } = createTikTokStyleCaptions({ captions, combineTokensWithinMilliseconds: 900 });
        const color = seg.who === leftWho ? COLORS.left : COLORS.right;
        const segEndMs = (seg.start + seg.dur) * 1000;
        return pages.map((p, pi) => {
          const next = pages[pi + 1];
          const endMs = next ? next.startMs : segEndMs;
          const from = Math.round((p.startMs / 1000) * fps);
          const dur = Math.max(1, Math.round(((endMs - p.startMs) / 1000) * fps));
          return (
            <Sequence key={`${seg.idx}-${pi}`} from={from} durationInFrames={dur} layout="none">
              <Page tokens={p.tokens} startMs={p.startMs} color={color} top={top} fontSize={fontSize} />
            </Sequence>
          );
        });
      })}
    </>
  );
};

const Page: React.FC<{
  tokens: { text: string; fromMs: number; toMs: number }[];
  startMs: number;
  color: string;
  top: number;
  fontSize: number;
}> = ({ tokens, startMs, color, top, fontSize }) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const ms = startMs + (frame / fps) * 1000;
  return (
    <AbsoluteFill style={{ top, height: 400, alignItems: "center", justifyContent: "center", padding: "0 90px" }}>
      <div
        style={{
          fontFamily: "Arial Black, Arial, sans-serif",
          fontSize,
          fontWeight: 900,
          lineHeight: 1.15,
          textAlign: "center",
          
          WebkitTextStroke: "14px #000",
          paintOrder: "stroke fill",
          textTransform: "uppercase",
        }}
      >
        {tokens.map((tk, i) => {
          const on = ms >= tk.fromMs && ms < tk.toMs;
          return (
            <span
              key={i}
              style={{
                color: on ? color : "#fff",
                display: "inline-block",
                margin: "0 0.17em", // пробел обводкой съедается, поэтому отступ, а не символ
                transform: on ? "scale(1.08)" : "none",
              }}
            >
              {tk.text.trim()}
            </span>
          );
        })}
      </div>
    </AbsoluteFill>
  );
};
