// Сцены «Что если…», нарисованные кодом. Кадр 1080×1920, главное — в зоне y 250…1100:
// ниже идут субтитры, а низ кадра закрывает интерфейс TikTok.
import { AbsoluteFill, interpolate, random, useCurrentFrame, useVideoConfig } from "remotion";
import type { SceneKey } from "../whatif";

const C = {
  bg1: "#070b1a",
  bg2: "#141c3a",
  ink: "#0b0f1e",
  steel: "#c9d3e6",
  dim: "#3a4566",
  glow: "#ffd54a",
  red: "#ff3b4e",
  teal: "#46e0c8",
};

/** svg поверх фона: без position:absolute фон (AbsoluteFill) рисуется поверх обычного svg. */
const ABS: React.CSSProperties = { position: "absolute", top: 0, left: 0 };

const Sky: React.FC<{ top?: string; bottom?: string }> = ({ top = C.bg1, bottom = C.bg2 }) => (
  <AbsoluteFill style={{ background: `linear-gradient(${top}, ${bottom})` }} />
);

const useT = () => {
  const f = useCurrentFrame();
  const { fps } = useVideoConfig();
  return { f, t: f / fps };
};

const CityNight: React.FC = () => {
  const { f } = useT();
  return (
    <AbsoluteFill>
      <Sky />
      <svg width={1080} height={1920} style={ABS}>
        <circle cx={800} cy={330} r={110} fill="#f3e9c6" opacity={0.9} />
        {Array.from({ length: 9 }).map((_, i) => {
          const w = 100 + random(`w${i}`) * 80;
          const h = 380 + random(`h${i}`) * 420;
          const x = i * 125 - 20;
          return (
            <g key={i}>
              <rect x={x} y={1150 - h} width={w} height={h + 200} fill={i % 2 ? "#0e1530" : "#121b3d"} />
              {Array.from({ length: Math.floor(h / 70) }).map((__, j) =>
                [0, 1].map((k) => {
                  const on = random(`l${i}-${j}-${k}-${Math.floor(f / 45)}`) > 0.62;
                  return (
                    <rect key={`${j}${k}`} x={x + 18 + k * (w / 2 - 8)} y={1150 - h + 30 + j * 70} width={w / 2 - 30} height={34}
                      fill={on ? C.glow : "#1d2850"} opacity={on ? 0.85 : 1} />
                  );
                }),
              )}
            </g>
          );
        })}
      </svg>
    </AbsoluteFill>
  );
};

const KitchenNight: React.FC = () => {
  const { t } = useT();
  return (
    <AbsoluteFill>
      <Sky top="#0a1024" bottom="#0f1730" />
      <svg width={1080} height={1920} style={ABS}>
        <rect x={120} y={260} width={380} height={420} rx={10} fill="#1b2a55" stroke="#2c3b6b" strokeWidth={18} />
        <circle cx={380} cy={380} r={70} fill="#f3e9c6" opacity={0.85} />
        <line x1={310} y1={260} x2={310} y2={680} stroke="#2c3b6b" strokeWidth={14} />
        <rect x={0} y={1000} width={1080} height={50} fill="#1a2140" />
        <rect x={0} y={1050} width={1080} height={900} fill="#0c1124" />
        {/* полоса лунного света на полу */}
        <polygon points="250,1050 520,1050 760,1900 300,1900" fill="#f3e9c6" opacity={0.05 + 0.02 * Math.sin(t * 2)} />
        <Fridge x={640} y={420} glow={0.15} />
      </svg>
    </AbsoluteFill>
  );
};

/** Холодильник как SVG-группа, чтобы использовать в нескольких сценах. */
const Fridge: React.FC<{ x: number; y: number; glow?: number; gap?: number; eyes?: boolean; mouth?: number }> = ({
  x, y, glow = 0, gap = 0, eyes = false, mouth = 0,
}) => (
  <g transform={`translate(${x} ${y})`}>
    <rect x={0} y={0} width={340} height={620} rx={26} fill="#d7deec" />
    <rect x={0} y={0} width={340} height={620} rx={26} fill={C.ink} opacity={0.35} />
    <line x1={0} y1={210} x2={340} y2={210} stroke="#9aa6c0" strokeWidth={6} />
    <rect x={290} y={60} width={14} height={110} rx={7} fill="#8a96b2" />
    <rect x={290} y={260} width={14} height={160} rx={7} fill="#8a96b2" />
    {gap > 0 && <rect x={0} y={212} width={gap} height={408} fill={C.glow} opacity={0.75} />}
    {glow > 0 && <rect x={-30} y={-30} width={400} height={680} rx={40} fill={C.glow} opacity={glow * 0.25} />}
    {eyes && (
      <g>
        <ellipse cx={gap / 2} cy={330} rx={Math.max(6, gap / 3)} ry={20} fill="#fff" />
        <ellipse cx={gap / 2} cy={392} rx={Math.max(6, gap / 3)} ry={20} fill="#fff" />
        <circle cx={gap / 2} cy={334} r={7} fill={C.red} />
        <circle cx={gap / 2} cy={396} r={7} fill={C.red} />
      </g>
    )}
    {mouth > 0 && <rect x={70} y={480 - mouth * 30} width={200} height={10 + mouth * 60} rx={20} fill="#120a0a" />}
  </g>
);

const FridgeScene: React.FC<{ eyes?: boolean; talk?: boolean }> = ({ eyes, talk }) => {
  const { f, t } = useT();
  const gap = eyes ? interpolate(f, [0, 40], [0, 64], { extrapolateRight: "clamp" }) : 0;
  const mouth = talk ? Math.abs(Math.sin(t * 9)) : 0;
  return (
    <AbsoluteFill>
      <Sky top="#05070f" bottom="#0d1328" />
      <svg width={1080} height={1920} style={ABS}>
        <ellipse cx={540} cy={1060} rx={300} ry={40} fill="#000" opacity={0.5} />
        <Fridge x={370} y={420} gap={gap} eyes={eyes} mouth={mouth} glow={eyes ? 0.4 : 0.1} />
      </svg>
    </AbsoluteFill>
  );
};

const Door: React.FC = () => {
  const { f } = useT();
  const open = interpolate(f, [0, 60], [0.05, 0.35], { extrapolateRight: "clamp" });
  return (
    <AbsoluteFill>
      <Sky top="#05070f" bottom="#0b1022" />
      <svg width={1080} height={1920} style={ABS}>
        <rect x={340} y={300} width={400} height={760} fill="#0a0d18" stroke="#1d2440" strokeWidth={20} />
        <rect x={350} y={310} width={380 * open} height={740} fill={C.glow} opacity={0.9} />
        <polygon points={`${350 + 380 * open},1050 350,1050 120,1900 ${700 + 600 * open},1900`} fill={C.glow} opacity={0.12} />
        <rect x={350 + 380 * open} y={310} width={380 * (1 - open)} height={740} fill="#202842" />
      </svg>
    </AbsoluteFill>
  );
};

const Eye: React.FC = () => {
  const { f, t } = useT();
  const blink = f % 70 > 64 ? 0.1 : 1;
  const look = Math.sin(t * 1.3) * 60;
  return (
    <AbsoluteFill>
      <Sky top="#030409" bottom="#0b0f1e" />
      <svg width={1080} height={1920} style={ABS}>
        <ellipse cx={540} cy={680} rx={420} ry={230 * blink} fill="#eef2fa" />
        <circle cx={540 + look} cy={680} r={150 * Math.min(1, blink * 1.5)} fill="#1f6f8b" />
        <circle cx={540 + look} cy={680} r={70 * Math.min(1, blink * 1.5)} fill="#05070f" />
        <circle cx={500 + look} cy={640} r={22 * blink} fill="#fff" />
        {[...Array(6)].map((_, i) => (
          <path key={i} d={`M${200 + i * 45} ${560 - i * 8} q60 120 ${120 + i * 10} 130`} stroke={C.red} strokeWidth={4} fill="none" opacity={0.35} />
        ))}
      </svg>
    </AbsoluteFill>
  );
};

const Phone: React.FC = () => {
  const { f } = useT();
  const pop = interpolate(f, [8, 20], [0, 1], { extrapolateLeft: "clamp", extrapolateRight: "clamp" });
  const buzz = f % 20 < 6 ? Math.sin(f * 3) * 6 : 0;
  return (
    <AbsoluteFill>
      <Sky top="#05070f" bottom="#121a36" />
      <svg width={1080} height={1920} style={ABS}>
        <g transform={`translate(${buzz} 0)`}>
          <rect x={330} y={260} width={420} height={840} rx={60} fill="#0c0f1c" stroke="#2b3456" strokeWidth={12} />
          <rect x={355} y={300} width={370} height={760} rx={36} fill="#16204a" />
          <g opacity={pop} transform={`translate(0 ${(1 - pop) * -40})`}>
            <rect x={375} y={360} width={330} height={150} rx={24} fill="#eef2fa" />
            <circle cx={425} cy={435} r={28} fill={C.red} />
            <rect x={470} y={405} width={200} height={20} rx={10} fill="#5a6488" />
            <rect x={470} y={445} width={150} height={18} rx={9} fill="#9aa3c0" />
          </g>
        </g>
      </svg>
    </AbsoluteFill>
  );
};

const Cctv: React.FC = () => {
  const { f, t } = useT();
  const sec = Math.floor(t);
  return (
    <AbsoluteFill style={{ background: "#0d120f" }}>
      <svg width={1080} height={1920} style={ABS}>
        <defs>
          <filter id="cctvNoise">
            <feTurbulence type="fractalNoise" baseFrequency="0.9" numOctaves={1} seed={f % 30} />
            <feColorMatrix type="saturate" values="0" />
          </filter>
        </defs>
        <rect x={0} y={0} width={1080} height={1920} filter="url(#cctvNoise)" opacity={0.18} />
        <rect x={60} y={260} width={960} height={840} fill="none" stroke="#a8d8b0" strokeWidth={4} opacity={0.6} />
        <g opacity={0.75}>
          <rect x={600} y={480} width={220} height={420} rx={14} fill="#7f9a86" />
          <ellipse cx={420} cy={600} rx={42} ry={50} fill="#5e7865" />
          <rect x={372} y={650} width={96} height={250} rx={40} fill="#5e7865" />
        </g>
        <circle cx={130} cy={330} r={14} fill={C.red} opacity={f % 30 < 15 ? 1 : 0.2} />
        <text x={160} y={342} fill="#cfe8d3" fontFamily="monospace" fontSize={40}>REC</text>
        <text x={640} y={342} fill="#cfe8d3" fontFamily="monospace" fontSize={40}>
          03:{String(12 + Math.floor(sec / 60)).padStart(2, "0")}:{String(sec % 60).padStart(2, "0")}
        </text>
        {Array.from({ length: 40 }).map((_, i) => (
          <rect key={i} x={0} y={(i * 48 + f * 6) % 1920} width={1080} height={3} fill="#000" opacity={0.25} />
        ))}
      </svg>
    </AbsoluteFill>
  );
};

const Clock: React.FC = () => {
  const { t } = useT();
  const a = t * 360 * 0.6;
  return (
    <AbsoluteFill>
      <Sky />
      <svg width={1080} height={1920} style={ABS}>
        <circle cx={540} cy={680} r={330} fill="#eef2fa" stroke={C.dim} strokeWidth={24} />
        {Array.from({ length: 12 }).map((_, i) => (
          <rect key={i} x={533} y={385} width={14} height={44} fill={C.ink} transform={`rotate(${i * 30} 540 680)`} />
        ))}
        <rect x={530} y={480} width={20} height={210} rx={10} fill={C.ink} transform={`rotate(${a / 12} 540 680)`} />
        <rect x={535} y={400} width={10} height={290} rx={5} fill={C.red} transform={`rotate(${a} 540 680)`} />
        <circle cx={540} cy={680} r={22} fill={C.ink} />
      </svg>
    </AbsoluteFill>
  );
};

const Heart: React.FC = () => {
  const { t } = useT();
  const beat = 1 + 0.12 * Math.max(0, Math.sin(t * Math.PI * 4.4)) ** 6;
  return (
    <AbsoluteFill>
      <Sky top="#12030a" bottom="#2a0712" />
      <svg width={1080} height={1920} style={ABS}>
        <g transform={`translate(540 680) scale(${beat}) translate(-540 -680)`}>
          <path d="M540 900 C 200 680, 260 380, 440 420 C 500 432, 530 480, 540 520 C 550 480, 580 432, 640 420 C 820 380, 880 680, 540 900 Z" fill={C.red} />
        </g>
        <polyline
          points={Array.from({ length: 60 }).map((_, i) => {
            const x = i * 18;
            const ph = (i - t * 40) % 20;
            const y = 1080 + (Math.abs(ph) < 1 ? -120 : Math.abs(ph - 1) < 1 ? 90 : 0);
            return `${x},${y}`;
          }).join(" ")}
          fill="none" stroke={C.teal} strokeWidth={8}
        />
      </svg>
    </AbsoluteFill>
  );
};

const Crowd: React.FC = () => {
  const { t } = useT();
  return (
    <AbsoluteFill>
      <Sky top="#1b0d2a" bottom="#3a1530" />
      <svg width={1080} height={1920} style={ABS}>
        {Array.from({ length: 18 }).map((_, i) => {
          const row = Math.floor(i / 6);
          const x = (i % 6) * 190 + (row % 2) * 90 - 40;
          const y = 620 + row * 170;
          const s = 0.8 + row * 0.25;
          const sway = Math.sin(t * 2 + i) * 6;
          return (
            <g key={i} transform={`translate(${x + sway} ${y}) scale(${s})`} opacity={0.6 + row * 0.15}>
              <circle cx={60} cy={0} r={48} fill="#07050c" />
              <rect x={10} y={50} width={100} height={260} rx={45} fill="#07050c" />
              <circle cx={45} cy={-5} r={6} fill={C.glow} opacity={row === 2 ? 1 : 0} />
              <circle cx={75} cy={-5} r={6} fill={C.glow} opacity={row === 2 ? 1 : 0} />
            </g>
          );
        })}
      </svg>
    </AbsoluteFill>
  );
};

const Space: React.FC = () => {
  const { f, t } = useT();
  return (
    <AbsoluteFill style={{ background: "radial-gradient(circle at 50% 35%, #1a2458, #03040a 70%)" }}>
      <svg width={1080} height={1920} style={ABS}>
        {Array.from({ length: 90 }).map((_, i) => (
          <circle key={i} cx={random(`x${i}`) * 1080} cy={random(`y${i}`) * 1920} r={random(`r${i}`) * 3 + 0.5}
            fill="#fff" opacity={0.4 + 0.6 * Math.abs(Math.sin(f / 20 + i))} />
        ))}
        <circle cx={540} cy={700} r={260} fill="#2f7bd6" />
        <path d="M330 620 q120 -80 220 10 t230 -20" stroke="#5fd18a" strokeWidth={60} fill="none" opacity={0.9} />
        <ellipse cx={540} cy={700} rx={420} ry={70} fill="none" stroke={C.glow} strokeWidth={10} opacity={0.6}
          transform={`rotate(${-15 + Math.sin(t) * 3} 540 700)`} />
      </svg>
    </AbsoluteFill>
  );
};

const Glitch: React.FC = () => {
  const { f } = useT();
  return (
    <AbsoluteFill style={{ background: "#05060c" }}>
      <svg width={1080} height={1920} style={ABS}>
        {Array.from({ length: 26 }).map((_, i) => {
          const y = random(`gy${i}-${Math.floor(f / 3)}`) * 1300 + 200;
          const h = random(`gh${i}-${Math.floor(f / 3)}`) * 50 + 6;
          const dx = (random(`gx${i}-${Math.floor(f / 2)}`) - 0.5) * 300;
          const col = [C.red, C.teal, "#ffffff", C.glow][i % 4];
          return <rect key={i} x={dx} y={y} width={1080} height={h} fill={col} opacity={0.25 + random(`go${i}${f}`) * 0.4} />;
        })}
      </svg>
    </AbsoluteFill>
  );
};

const Question: React.FC = () => {
  const { f } = useT();
  const s = interpolate(f, [0, 12], [0.6, 1], { extrapolateRight: "clamp" });
  return (
    <AbsoluteFill style={{ background: `radial-gradient(circle at 50% 40%, #2a1b52, ${C.bg1} 70%)`, alignItems: "center" }}>
      <div style={{ marginTop: 260, fontSize: 620, fontWeight: 900, color: C.glow, fontFamily: "Arial Black, Arial, sans-serif",
        transform: `scale(${s}) rotate(${Math.sin(f / 10) * 4}deg)`, textShadow: "0 0 60px rgba(255,213,74,.5)" }}>
        ?
      </div>
    </AbsoluteFill>
  );
};

export const SceneView: React.FC<{ scene: SceneKey }> = ({ scene }) => {
  switch (scene) {
    case "city-night": return <CityNight />;
    case "kitchen-night": return <KitchenNight />;
    case "fridge": return <FridgeScene />;
    case "fridge-eyes": return <FridgeScene eyes />;
    case "door": return <Door />;
    case "eye": return <Eye />;
    case "phone": return <Phone />;
    case "cctv": return <Cctv />;
    case "clock": return <Clock />;
    case "heart": return <Heart />;
    case "crowd": return <Crowd />;
    case "space": return <Space />;
    case "glitch": return <Glitch />;
    case "question": return <Question />;
  }
};
