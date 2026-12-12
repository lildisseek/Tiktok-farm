import type { Reaction } from "../timeline";

type Props = {
  who: string;
  side: "left" | "right";
  react: Reaction;
  mouth: number; // 0..1
  active: boolean;
  pop: number; // 0..1 пружина в начале реплики
};

type Look = { fur: string; dark: string; belly: string; kind: "cat" | "dog" | "blob" };

const LOOKS: Record<string, Look> = {
  cat: { fur: "#F2A541", dark: "#B86B1B", belly: "#FFE2B8", kind: "cat" },
  dog: { fur: "#A9744F", dark: "#6B4329", belly: "#F1D9BE", kind: "dog" },
};

function lookFor(who: string): Look {
  if (LOOKS[who]) return LOOKS[who];
  let h = 0;
  for (const c of who) h = (h * 31 + c.charCodeAt(0)) % 360;
  return { fur: `hsl(${h} 60% 60%)`, dark: `hsl(${h} 50% 35%)`, belly: `hsl(${h} 70% 88%)`, kind: "blob" };
}

/** Персонаж нарисован кодом (SVG). Новый персонаж = новая запись в LOOKS + ветка рисования. */
export const Character: React.FC<Props> = ({ who, side, react, mouth, active, pop }) => {
  const L = lookFor(who);
  const flip = side === "right" ? -1 : 1;
  const scale = 1 + 0.06 * pop * (1 - pop) * 4; // короткий «подпрыг» в начале реплики
  const dim = active ? 1 : 0.82;

  // брови и глаза по реакции
  const brow = {
    neutral: { l: 0, r: 0, y: 0 },
    angry: { l: 18, r: -18, y: 6 },
    sad: { l: -16, r: 16, y: 2 },
    smug: { l: -6, r: 10, y: -4 },
  }[react];
  const eyeH = react === "smug" ? 9 : react === "sad" ? 16 : 22;

  const mouthOpen = 6 + mouth * 34;
  const mouthPath =
    react === "sad" && mouth < 0.1
      ? "M200 318 Q230 300 260 318"
      : react === "smug" && mouth < 0.1
        ? "M205 310 Q240 324 262 302"
        : null;

  return (
    <svg
      width={500}
      height={609}
      viewBox="0 0 460 560"
      style={{ transform: `scaleX(${flip}) scale(${scale})`, transformOrigin: "50% 100%", filter: `brightness(${dim})` }}
    >
      {/* тень */}
      <ellipse cx={230} cy={548} rx={150} ry={12} fill="rgba(0,0,0,.25)" />
      {/* тело */}
      <rect x={120} y={330} width={220} height={220} rx={100} fill={L.fur} />
      <ellipse cx={230} cy={460} rx={70} ry={80} fill={L.belly} />

      {/* уши */}
      {L.kind === "cat" && (
        <>
          <path d="M120 150 L140 40 L210 110 Z" fill={L.fur} />
          <path d="M340 150 L320 40 L250 110 Z" fill={L.fur} />
          <path d="M142 128 L150 72 L190 110 Z" fill={L.belly} />
          <path d="M318 128 L310 72 L270 110 Z" fill={L.belly} />
        </>
      )}
      {L.kind === "dog" && (
        <>
          <ellipse cx={110} cy={200} rx={42} ry={95} fill={L.dark} transform="rotate(18 110 200)" />
          <ellipse cx={350} cy={200} rx={42} ry={95} fill={L.dark} transform="rotate(-18 350 200)" />
        </>
      )}

      {/* голова */}
      <ellipse cx={230} cy={230} rx={135} ry={125} fill={L.fur} />
      {L.kind === "dog" && <ellipse cx={230} cy={290} rx={75} ry={55} fill={L.belly} />}
      {L.kind === "cat" && <ellipse cx={230} cy={285} rx={62} ry={42} fill={L.belly} />}

      {/* глаза */}
      <ellipse cx={180} cy={215} rx={20} ry={eyeH} fill="#1b1b1b" />
      <ellipse cx={280} cy={215} rx={20} ry={eyeH} fill="#1b1b1b" />
      <circle cx={186} cy={208} r={5} fill="#fff" />
      <circle cx={286} cy={208} r={5} fill="#fff" />

      {/* брови */}
      <rect x={155} y={170 + brow.y} width={50} height={9} rx={4} fill={L.dark}
        transform={`rotate(${brow.l} 180 ${174 + brow.y})`} />
      <rect x={255} y={170 + brow.y} width={50} height={9} rx={4} fill={L.dark}
        transform={`rotate(${brow.r} 280 ${174 + brow.y})`} />

      {/* нос */}
      <ellipse cx={230} cy={268} rx={L.kind === "dog" ? 22 : 13} ry={L.kind === "dog" ? 15 : 9} fill="#2a1a14" />

      {/* усы кота */}
      {L.kind === "cat" &&
        [-1, 1].map((s) =>
          [0, 14].map((dy) => (
            <line key={`${s}${dy}`} x1={230 + s * 40} y1={282 + dy} x2={230 + s * 120} y2={272 + dy * 1.6}
              stroke="#5a3a1a" strokeWidth={3} strokeLinecap="round" />
          )),
        )}

      {/* рот */}
      {mouthPath ? (
        <path d={mouthPath} stroke="#2a1a14" strokeWidth={7} fill="none" strokeLinecap="round" />
      ) : (
        <ellipse cx={230} cy={306 + mouthOpen / 3} rx={26} ry={mouthOpen / 2} fill="#5b1f1f" stroke="#2a1a14" strokeWidth={5} />
      )}
    </svg>
  );
};
