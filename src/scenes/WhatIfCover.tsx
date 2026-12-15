import { useEffect, useState } from "react";
import { AbsoluteFill, cancelRender, continueRender, delayRender, staticFile } from "remotion";
import { coverBeat, type BeatView, type WhatIf } from "../whatif";
import { StageView } from "./Stage";

/**
 * Обложка ролика «Что если…»: чистый кадр самого жуткого момента (без субтитров, плашек и баннера),
 * сверху короткая крупная надпись. Всё важное — внутри зоны 3:4 (y 240–1680): так её режет сетка профиля TikTok.
 */
export type WhatIfCoverProps = { story: WhatIf };

const FONT = "CoverFont";

function useCoverFont() {
  const [handle] = useState(() => delayRender("cover font"));
  useEffect(() => {
    const face = new FontFace(FONT, `url(${staticFile("fonts/Montserrat.ttf")})`, { weight: "100 900" });
    face.load().then((f) => {
      document.fonts.add(f);
      continueRender(handle);
    }).catch((e) => cancelRender(e));
  }, [handle]);
}

function coverLines(story: WhatIf): string[] {
  const raw = (story.cover || story.hook).toUpperCase();
  if (raw.includes("|")) return raw.split("|").map((s) => s.trim()).filter(Boolean);
  // запасной вариант: делим крючок по многоточию/запятой на две строки
  const parts = raw.split(/…|\.\.\.|,|—/).map((s) => s.trim()).filter(Boolean);
  return parts.length > 1 ? [parts[0] + "…", parts.slice(1).join(" ")] : [raw];
}

export const WhatIfCover: React.FC<WhatIfCoverProps> = ({ story }) => {
  useCoverFont();
  const b = story.beats[coverBeat(story)];
  const view: BeatView = {
    scene: b.scene, hero: b.hero, dog: b.dog, light: b.light, xray: b.xray, shot: "close", screen: b.screen,
  } as BeatView;
  const lines = coverLines(story);
  // каждая строка — ровно в одну строку шириной ≤ 980 px (Montserrat Black капсом ≈ 0,7 em на букву)
  const size = Math.round(Math.min(150, ...lines.map((l) => 980 / (Math.max(l.length, 4) * 0.7))));

  return (
    <AbsoluteFill style={{ background: "#000" }}>
      {/* сцена чуть крупнее и выше: персонаж в центре зоны 3:4, под ним место для надписи */}
      <AbsoluteFill style={{ transform: "translateY(-150px) scale(1.3)", transformOrigin: "50% 45%", filter: "brightness(1.25) contrast(1.08)" }}>
        <StageView view={view} durFrames={1} />
      </AbsoluteFill>
      {b.light === "red" && (
        <AbsoluteFill style={{ background: "radial-gradient(circle at 50% 42%, rgba(255,40,50,.35) 0%, transparent 45%)", mixBlendMode: "screen" }} />
      )}
      <AbsoluteFill
        style={{
          background:
            "linear-gradient(180deg, rgba(0,0,0,.55) 0%, rgba(0,0,0,0) 22%, rgba(0,0,0,0) 52%, rgba(0,0,0,.82) 74%, rgba(0,0,0,.92) 100%)",
        }}
      />
      <AbsoluteFill style={{ background: "radial-gradient(ellipse at 50% 42%, transparent 40%, rgba(0,0,0,.6) 100%)" }} />

      <div
        style={{
          position: "absolute", top: 300, width: "100%", textAlign: "center", fontFamily: FONT, fontWeight: 900,
          fontSize: 52, letterSpacing: 3, color: "#ff3145",
          textShadow: "0 0 24px rgba(255,40,60,.8), 0 4px 0 #000",
        }}
      >
        ⚠ НЕ СМОТРИТЕ НОЧЬЮ
      </div>

      <div
        style={{
          position: "absolute", left: 40, right: 40, top: 1210, display: "flex", flexDirection: "column",
          alignItems: "center", gap: 4,
        }}
      >
        {lines.map((l, i) => {
          const last = i === lines.length - 1 && lines.length > 1;
          return (
            <div
              key={i}
              style={{
                fontFamily: FONT, fontWeight: 900, fontSize: size, lineHeight: 1.04, textAlign: "center",
                color: last ? "#ffd54a" : "#ffffff", letterSpacing: -1, whiteSpace: "nowrap",
                textShadow: "0 6px 0 #000, 0 0 40px rgba(0,0,0,.9)",
              }}
            >
              {l}
            </div>
          );
        })}
      </div>

      <div
        style={{
          position: "absolute", top: 180, left: "50%", transform: "translateX(-50%)", padding: "8px 26px",
          borderRadius: 40, background: "rgba(255,213,74,.95)", color: "#111", fontFamily: FONT, fontWeight: 900,
          fontSize: 38, letterSpacing: 1,
        }}
      >
        ЧТО ЕСЛИ…
      </div>
    </AbsoluteFill>
  );
};
