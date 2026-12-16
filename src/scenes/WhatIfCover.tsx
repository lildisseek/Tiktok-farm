import { useEffect, useState } from "react";
import { AbsoluteFill, cancelRender, continueRender, delayRender, staticFile } from "remotion";
import { coverBeat, type BeatView, type WhatIf } from "../whatif";
import { StageView, thingXFor } from "./Stage";

/**
 * Обложка ролика «Что если…»: чистый кадр самого жуткого момента (без субтитров, плашек и баннера),
 * сверху короткая крупная надпись. Всё важное — внутри зоны 3:4 (y 240–1680): так её режет сетка профиля TikTok.
 */
export type WhatIfCoverProps = { story: WhatIf };

const FONT = "CoverFont";

/** Грузит шрифт и подбирает кегль по реальной ширине строк: самая широкая = 980 px, но не больше 150. */
function useCoverFont(lines: string[]): number {
  const [handle] = useState(() => delayRender("cover font"));
  const [size, setSize] = useState(120);
  const key = lines.join("|");
  useEffect(() => {
    const face = new FontFace(FONT, `url(${staticFile("fonts/Montserrat.ttf")})`, { weight: "100 900" });
    face.load().then((f) => {
      document.fonts.add(f);
      const ctx = document.createElement("canvas").getContext("2d")!;
      ctx.font = `900 100px ${FONT}`;
      const widest = Math.max(...key.split("|").map((l) => ctx.measureText(l).width - l.length));
      setSize(Math.floor(Math.min(150, (980 * 100) / Math.max(widest, 1))));
      continueRender(handle);
    }).catch((e) => cancelRender(e));
  }, [handle, key]);
  return size;
}

function coverLines(story: WhatIf): string[] {
  const raw = (story.cover || story.hook).toUpperCase();
  if (raw.includes("|")) return raw.split("|").map((s) => s.trim()).filter(Boolean);
  // запасной вариант: делим крючок по многоточию/запятой на две строки
  const parts = raw.split(/…|\.\.\.|,|—/).map((s) => s.trim()).filter(Boolean);
  return parts.length > 1 ? [parts[0] + "…", parts.slice(1).join(" ")] : [raw];
}

export const WhatIfCover: React.FC<WhatIfCoverProps> = ({ story }) => {
  const lines = coverLines(story);
  const size = useCoverFont(lines);
  const b = story.beats[coverBeat(story)];
  // мигание на обложке = темнота, иначе нечто может попасть в «светлый» кадр и пропасть
  const view: BeatView = {
    scene: b.scene, hero: b.hero, dog: b.dog, thing: b.thing, open: b.open, light: b.light === "flicker" ? "dark" : b.light,
    xray: b.xray, shot: b.thing === "shadow" ? "wide" : "close", screen: b.screen,
  } as BeatView;
  // кадрирование под героя кадра: высокая тень — общий план, двойник — крупный без доп. зума, пёс — крупно
  const frame = b.thing === "shadow"
    ? { scale: 1.15, ty: 20, tx: Math.max(-81, Math.min(81, -(thingXFor(b.scene, b.thing, b.hero) - 540) * 1.15)) }
    : b.thing === "double" ? { scale: 1, ty: 40, tx: 0 } : { scale: 1.3, ty: -150, tx: 0 };

  return (
    <AbsoluteFill style={{ background: "#000" }}>
      {/* сцена чуть крупнее и выше: персонаж в центре зоны 3:4, под ним место для надписи */}
      <AbsoluteFill style={{ transform: `translate(${frame.tx}px, ${frame.ty}px) scale(${frame.scale})`, transformOrigin: "50% 45%", filter: "brightness(1.25) contrast(1.08)" }}>
        <StageView view={view} durFrames={1} />
      </AbsoluteFill>
      {view.light === "red" && (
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
