// Сцены «Что если…» v2: слоистые плоские иллюстрации с мягким светом, туманом и живыми персонажами.
// Кадр 1080×1920. Пол на y=FLOOR, персонажи стоят на нём; ниже — зона субтитров и интерфейса TikTok.
import { AbsoluteFill, interpolate, random, useCurrentFrame, useVideoConfig } from "remotion";
import type { BeatView } from "../whatif";

export const FLOOR = 1090;
const W = 1080;
const H = 1920;

/* ───────────────────────── палитра и общие слои ───────────────────────── */

const P = {
  skin: "#e7c2a0",
  hair: "#1c1a1f",
  jacket: "#2f5745",
  jacketDark: "#22412f",
  pants: "#262a33",
  shoe: "#121317",
  dog: "#b6652f",
  dogDark: "#8f4b21",
  collar: "#3b5bd6",
  bone: "#f6d9d2",
  warm: "#ffcf8a",
  cool: "#b9c7d8",
};

const useT = () => {
  const f = useCurrentFrame();
  const { fps } = useVideoConfig();
  return { f, t: f / fps, fps };
};

/** Мягкое пятно света: размытый радиальный градиент. */
const Glow: React.FC<{ x: number; y: number; r: number; color: string; o?: number }> = ({ x, y, r, color, o = 1 }) => (
  <circle cx={x} cy={y} r={r} fill={`url(#glow-${color.replace("#", "")})`} opacity={o} />
);

/** Конус света сверху вниз (от лампы/фонаря), с мягкими краями. */
const Cone: React.FC<{ x: number; y: number; top: number; bottom: number; h: number; color: string; o?: number }> = ({
  x, y, top, bottom, h, color, o = 0.35,
}) => (
  <polygon
    points={`${x - top / 2},${y} ${x + top / 2},${y} ${x + bottom / 2},${y + h} ${x - bottom / 2},${y + h}`}
    fill={`url(#cone-${color.replace("#", "")})`}
    opacity={o}
    filter="url(#soft)"
  />
);

/** Общие defs: градиенты для свечений и конусов + фильтры размытия. */
const Defs: React.FC<{ colors: string[] }> = ({ colors }) => (
  <defs>
    {colors.map((c) => {
      const id = c.replace("#", "");
      return (
        <g key={id}>
          <radialGradient id={`glow-${id}`}>
            <stop offset="0%" stopColor={c} stopOpacity={0.9} />
            <stop offset="35%" stopColor={c} stopOpacity={0.35} />
            <stop offset="100%" stopColor={c} stopOpacity={0} />
          </radialGradient>
          <linearGradient id={`cone-${id}`} x1="0" y1="0" x2="0" y2="1">
            <stop offset="0%" stopColor={c} stopOpacity={0.9} />
            <stop offset="100%" stopColor={c} stopOpacity={0} />
          </linearGradient>
        </g>
      );
    })}
    <filter id="soft" x="-30%" y="-30%" width="160%" height="160%"><feGaussianBlur stdDeviation="14" /></filter>
    <filter id="fog" x="-30%" y="-30%" width="160%" height="160%"><feGaussianBlur stdDeviation="45" /></filter>
    <filter id="far" x="-20%" y="-20%" width="140%" height="140%"><feGaussianBlur stdDeviation="6" /></filter>
  </defs>
);

/** Дрейфующий туман: крупные размытые пятна. */
const Fog: React.FC<{ y: number; o?: number; color?: string; n?: number }> = ({ y, o = 0.25, color = "#e8edf2", n = 6 }) => {
  const { t } = useT();
  return (
    <g filter="url(#fog)" opacity={o}>
      {Array.from({ length: n }).map((_, i) => {
        const x = ((random(`fx${i}`) * 1400 + t * (12 + i * 4)) % 1600) - 260;
        return <ellipse key={i} cx={x} cy={y + (random(`fy${i}`) - 0.5) * 160} rx={260 + random(`fr${i}`) * 160} ry={90} fill={color} />;
      })}
    </g>
  );
};

/** Пыль в луче света. */
const Dust: React.FC<{ x: number; y: number; w: number; h: number; color?: string }> = ({ x, y, w, h, color = "#fff" }) => {
  const { t } = useT();
  return (
    <g>
      {Array.from({ length: 18 }).map((_, i) => {
        const px = x + random(`dx${i}`) * w + Math.sin(t * 0.7 + i) * 12;
        const py = y + ((random(`dy${i}`) * h + t * 14) % h);
        return <circle key={i} cx={px} cy={py} r={1.5 + random(`dr${i}`) * 2} fill={color} opacity={0.25 + 0.25 * Math.sin(t * 2 + i)} />;
      })}
    </g>
  );
};

/* ───────────────────────── персонажи ───────────────────────── */

/** Сегмент конечности: rotate в градусах, 0 = вниз. */
const Limb: React.FC<{
  x: number; y: number; a1: number; a2: number; l1: number; l2: number; w: number; c1: string; c2?: string; end?: React.ReactNode;
}> = ({ x, y, a1, a2, l1, l2, w, c1, c2, end }) => (
  <g transform={`translate(${x} ${y}) rotate(${a1})`}>
    <rect x={-w / 2} y={-w / 2} width={w} height={l1 + w / 2} rx={w / 2} fill={c1} />
    <g transform={`translate(0 ${l1}) rotate(${a2})`}>
      <rect x={-w / 2 + 1} y={-w / 2} width={w - 2} height={l2 + w / 2} rx={(w - 2) / 2} fill={c2 ?? c1} />
      <g transform={`translate(0 ${l2})`}>{end}</g>
    </g>
  </g>
);

export type HeroPose = "walk" | "idle" | "look" | "scared";

/** Герой («ты»): вид сбоку, тёмные волосы, зелёная куртка. Origin — точка между ступнями. */
export const Hero: React.FC<{ pose: HeroPose; x: number; dir?: 1 | -1; dark?: boolean; eerie?: boolean; glowOnly?: boolean }> = ({
  pose, x, dir = 1, dark, eerie, glowOnly,
}) => {
  const { t } = useT();
  const ph = t * Math.PI * 2 * 1.35;
  const walk = pose === "walk";
  const s = Math.sin(ph);
  const bob = walk ? Math.abs(Math.cos(ph)) * 7 : Math.sin(t * 2.2) * 1.5;
  const thighL = walk ? s * 26 : 2;
  const thighR = walk ? -s * 26 : -2;
  const shinL = walk ? Math.max(0, -s) * 38 : 0;
  const shinR = walk ? Math.max(0, s) * 38 : 0;
  let armF = walk ? -s * 24 : 6, armB = walk ? s * 24 : -4, elbF = 18, elbB = 14;
  let lean = walk ? 4 : 0, headTurn = 0;
  if (pose === "scared") {
    armF = -150 + Math.sin(t * 30) * 2; elbF = -40; armB = -130; elbB = -50; lean = -7;
  }
  if (pose === "look") headTurn = Math.sin(t * 1.4) * 10;
  const tremble = pose === "scared" ? Math.sin(t * 40) * 1.6 : 0;
  const col = (c: string) => (dark ? "#07080c" : c);

  if (glowOnly) {
    // только светящиеся глаза двойника — рисуются поверх затемнения
    return (
      <g transform={`translate(${x} ${FLOOR}) scale(${dir} 1)`}>
        <g transform={`translate(0 ${-bob}) translate(4 -372)`}>
          <circle cx={24} cy={-2} r={34} fill="url(#glow-ffef9a)" opacity={0.9} />
          <circle cx={24} cy={-2} r={6.5} fill="#fffbe6" />
        </g>
      </g>
    );
  }

  return (
    <g transform={`translate(${x + tremble} ${FLOOR}) scale(${dir} 1)`}>
      <ellipse cx={0} cy={4} rx={70} ry={10} fill="#000" opacity={dark ? 0.15 : 0.28} />
      <g transform={`translate(0 ${-bob}) rotate(${lean} 0 -180)`}>
        {/* задняя рука и нога */}
        <Limb x={-4} y={-300} a1={armB} a2={elbB} l1={78} l2={70} w={26} c1={col(P.jacketDark)}
          end={<circle r={13} fill={col("#cfa889")} />} />
        <Limb x={-6} y={-172} a1={thighR} a2={shinR} l1={88} l2={84} w={30} c1={col("#1d2028")}
          end={<rect x={-14} y={-6} width={44} height={16} rx={7} fill={col(P.shoe)} />} />
        {/* передняя нога */}
        <Limb x={6} y={-172} a1={thighL} a2={shinL} l1={88} l2={84} w={30} c1={col(P.pants)}
          end={<rect x={-14} y={-6} width={44} height={16} rx={7} fill={col(P.shoe)} />} />
        {/* корпус */}
        <rect x={-48} y={-335} width={96} height={178} rx={34} fill={col(P.jacket)} />
        <rect x={-48} y={-200} width={96} height={30} rx={12} fill={col(P.jacketDark)} />
        <line x1={14} y1={-325} x2={14} y2={-170} stroke={col(P.jacketDark)} strokeWidth={4} />
        {/* голова */}
        <g transform={`translate(4 -372) rotate(${headTurn})`}>
          <rect x={-12} y={20} width={24} height={22} fill={col("#cfa889")} />
          <circle cx={0} cy={0} r={38} fill={col(P.skin)} />
          <path d="M-40 6 C-44 -34 -6 -52 26 -38 C40 -30 42 -14 38 -6 C20 -18 2 -14 -10 -2 C-18 8 -26 16 -40 6 Z" fill={col(P.hair)} />
          {!dark && !eerie && <circle cx={24} cy={-2} r={4.2} fill="#1b1b1b" />}
          {!dark && !eerie && pose === "scared" && <ellipse cx={30} cy={20} rx={5} ry={7} fill="#3a1b1b" />}
          {eerie && <circle cx={24} cy={-2} r={6.5} fill="#fffbe6" />}
          {eerie && <path d="M4 16 C14 30 30 30 40 12" stroke={dark ? "#d9d2c0" : "#2a0d0d"} strokeWidth={4} fill="none" strokeLinecap="round" />}
        </g>
        {/* передняя рука */}
        <Limb x={8} y={-300} a1={armF} a2={elbF} l1={78} l2={70} w={28} c1={col(P.jacket)}
          end={<circle r={14} fill={col(P.skin)} />} />
      </g>
    </g>
  );
};

export type DogPose = "walk" | "sit" | "stand";

/** Пёс (или то, что им притворяется). xray — кости в красном свете; monster — лишние рёбра и длинная пасть. */
export const Dog: React.FC<{ pose: DogPose; x: number; dir?: 1 | -1; xray?: boolean; dark?: boolean; eyes?: boolean }> = ({
  pose, x, dir = 1, xray, dark, eyes,
}) => {
  const { t } = useT();
  const ph = t * Math.PI * 2 * 1.8;
  const walk = pose === "walk";
  const sit = pose === "sit";
  const s = Math.sin(ph);
  const breathe = Math.sin(t * 2.4) * 2;
  const tail = walk ? Math.sin(t * 6) * 8 : 0; // хвост живёт только на ходу: «он» не виляет
  const legs = [
    { x: -62, a: walk ? s * 22 : 0, back: true },
    { x: -38, a: walk ? -s * 22 : 0, back: false },
    { x: 48, a: walk ? -s * 22 : 0, back: true },
    { x: 70, a: walk ? s * 22 : 0, back: false },
  ];
  const fur = dark ? "#07080c" : P.dog;
  const furD = dark ? "#07080c" : P.dogDark;
  const bodyRot = sit ? -17 : 0; // поворот вокруг плеча: зад опускается
  const PIV = "70 -112";

  if (xray) {
    const bone = P.bone;
    const st = { stroke: bone, strokeWidth: 7, strokeLinecap: "round" as const, fill: "none" };
    const jaw = 1 + 0.12 * Math.max(0, Math.sin(t * 2.6));
    return (
      <g transform={`translate(${x} ${FLOOR}) scale(${dir} 1)`}>
        <g transform={`rotate(${bodyRot} ${PIV})`}>
          {/* призрачный контур шерсти */}
          <ellipse cx={0} cy={-115} rx={110} ry={48} fill="#ff5a5a" opacity={0.12} />
          {/* позвоночник длиннее тела */}
          <path d="M-125 -118 C-60 -150 40 -150 120 -128" {...st} />
          {/* рёбра — слишком много */}
          {Array.from({ length: 11 }).map((_, i) => {
            const rx = -80 + i * 17;
            return <path key={i} d={`M${rx} -138 C${rx - 14} -110 ${rx - 6} -86 ${rx + 4} -76`} {...st} strokeWidth={4.5} opacity={0.9} />;
          })}
          {/* ноги-кости */}
          {legs.map((l, i) => (
            <g key={i} transform={`translate(${l.x} -96) rotate(${sit && l.x < 0 ? -55 : l.a})`}>
              <line x1={0} y1={0} x2={0} y2={52} {...st} strokeWidth={6} />
              <circle cx={0} cy={52} r={6} fill={bone} />
              <line x1={0} y1={52} x2={sit && l.x < 0 ? 40 : 4} y2={sit && l.x < 0 ? 70 : 96} {...st} strokeWidth={5} />
            </g>
          ))}
          {/* хвост — прямой, мёртвый */}
          <path d="M-125 -118 L-175 -100" {...st} strokeWidth={4} />
        </g>
        {/* череп с вытянутой пастью */}
        <g transform={`translate(120 ${sit ? -166 : -150})`}>
          <path d="M-10 -26 C20 -44 60 -34 76 -14 L120 -4 C126 4 118 10 108 10 L60 12 C40 20 4 20 -12 6 Z" fill="none" stroke={bone} strokeWidth={5} />
          <g transform={`rotate(${6 * jaw} 40 10)`}>
            <path d="M30 12 L116 16 C110 30 80 34 40 26 Z" fill="none" stroke={bone} strokeWidth={4} />
            {Array.from({ length: 7 }).map((_, i) => (
              <path key={i} d={`M${46 + i * 10} 14 l4 9 l4 -9`} stroke={bone} strokeWidth={2.5} fill="none" />
            ))}
          </g>
          <circle cx={30} cy={-12} r={10} fill="#ff2b2b" />
          <circle cx={30} cy={-12} r={22} fill="url(#glow-ff2b2b)" />
        </g>
      </g>
    );
  }

  return (
    <g transform={`translate(${x} ${FLOOR}) scale(${dir} 1)`}>
      <ellipse cx={0} cy={4} rx={110} ry={10} fill="#000" opacity={dark ? 0.12 : 0.25} />
      {/* дальние ноги */}
      {legs.filter((l) => l.back).map((l, i) => (
        sit && l.x < 0
          ? <Limb key={i} x={l.x + 6} y={-62} a1={-70} a2={115} l1={40} l2={40} w={20} c1={furD} />
          : <Limb key={i} x={l.x} y={-92} a1={l.a} a2={walk ? Math.max(0, -l.a) * 0.8 : 0} l1={46} l2={44} w={18} c1={furD} />
      ))}
      <g transform={`rotate(${bodyRot} ${PIV}) translate(0 ${breathe * 0.4})`}>
        <path d={`M-${10} -145 C${35} -${160 + breathe} 105 -150 110 -112 C114 -82 70 -72 0 -74 C-70 -72 -110 -82 -112 -112 C-114 -140 -70 -${152 + breathe} -10 -145 Z`} fill={fur} />
        <path d={`M-112 -116 C-${140 + tail} -${130 + tail} -${150 + tail} -${150 + tail * 2} -${160} -${170 + tail}`} stroke={fur} strokeWidth={14} strokeLinecap="round" fill="none" />
        {!dark && <rect x={72} y={-150} width={20} height={44} rx={8} fill={P.collar} transform="rotate(-14 82 -128)" />}
      </g>
      {/* ближние ноги */}
      {legs.filter((l) => !l.back).map((l, i) => (
        sit && l.x < 0
          ? <Limb key={i} x={l.x} y={-60} a1={-72} a2={118} l1={42} l2={42} w={22} c1={fur} />
          : <Limb key={i} x={l.x} y={-92} a1={l.a} a2={walk ? Math.max(0, l.a) * 0.8 : 0} l1={46} l2={44} w={20} c1={fur} />
      ))}
      {/* голова */}
      <g transform={`translate(${104} ${sit ? -168 : -150}) rotate(${Math.sin(t * 1.3) * 3})`}>
        <path d="M-26 -30 L-10 -78 L10 -34 Z" fill={furD} />
        <ellipse cx={0} cy={0} rx={42} ry={36} fill={fur} />
        <path d="M20 -8 C50 -12 76 -2 78 12 C78 24 56 28 30 24 Z" fill={fur} />
        <circle cx={76} cy={10} r={7} fill="#1a1110" />
        {!dark && <circle cx={18} cy={-8} r={5} fill="#1a1110" />}
        {(dark || eyes) && (
          <g>
            <circle cx={18} cy={-8} r={6} fill="#ffef9a" />
            <circle cx={18} cy={-8} r={26} fill="url(#glow-ffef9a)" />
          </g>
        )}
      </g>
    </g>
  );
};

/** Тень: высокая худая фигура с длинными руками и светящимися глазами. Origin — точка между ступнями. */
export const Shadow: React.FC<{ x: number; glowOnly?: boolean; red?: boolean }> = ({ x, glowOnly, red }) => {
  const { t } = useT();
  const sway = Math.sin(t * 0.9) * 1.6;
  const breathe = 1 + Math.sin(t * 1.7) * 0.012;
  const eye = red ? "#ffd2d2" : "#fff3c4";
  const eyes = (
    <g>
      {[-17, 17].map((dx) => (
        <g key={dx}>
          <circle cx={dx} cy={-566} r={30} fill={red ? "url(#glow-ff2b2b)" : "url(#glow-ffef9a)"} opacity={0.9} />
          <ellipse cx={dx} cy={-566} rx={7} ry={4.5} fill={eye} />
        </g>
      ))}
    </g>
  );
  return (
    <g transform={`translate(${x} ${FLOOR}) rotate(${sway} 0 0) scale(1 ${breathe})`}>
      {glowOnly ? eyes : (
        <>
          <ellipse cx={0} cy={4} rx={80} ry={12} fill="#000" opacity={0.35} />
          {/* дымка по краю силуэта */}
          <g filter="url(#soft)" opacity={0.55}>
            <path d="M-80 -480 C-60 -520 60 -520 80 -480 L60 -250 L40 0 L-40 0 L-60 -250 Z" fill="#05060a" />
          </g>
          <g fill="#040509">
            <ellipse cx={0} cy={-560} rx={40} ry={54} />
            <rect x={-12} y={-515} width={24} height={40} />
            <path d="M-74 -478 C-50 -500 50 -500 74 -478 L52 -250 L-52 -250 Z" />
            <path d="M-46 -260 L-34 0 L-16 0 L-6 -250 Z" />
            <path d="M46 -260 L34 0 L16 0 L6 -250 Z" />
            {/* длинные руки до колен и пальцы */}
            <path d="M-70 -472 C-96 -380 -102 -260 -98 -150 L-84 -150 C-82 -260 -72 -380 -54 -460 Z" />
            <path d="M70 -472 C96 -380 102 -260 98 -150 L84 -150 C82 -260 72 -380 54 -460 Z" />
            {[-104, -97, -90, -83].map((fx, i) => <rect key={`l${i}`} x={fx} y={-152} width={5} height={58 - i * 6} rx={2.5} />)}
            {[79, 86, 93, 100].map((fx, i) => <rect key={`r${i}`} x={fx} y={-152} width={5} height={40 + i * 6} rx={2.5} />)}
          </g>
          {eyes}
        </>
      )}
    </g>
  );
};

/* ───────────────────────── окружения ───────────────────────── */

type EnvProps = { light: BeatView["light"]; screen?: string; open?: boolean };

const StreetFog: React.FC<EnvProps> = () => {
  const { t } = useT();
  return (
    <svg width={W} height={H} style={{ position: "absolute" }}>
      <Defs colors={["#ffffff", P.warm, "#ffef9a", "#ff2b2b"]} />
      <rect width={W} height={H} fill="url(#skyFog)" />
      <defs>
        <linearGradient id="skyFog" x1="0" y1="0" x2="0" y2="1">
          <stop offset="0%" stopColor="#cdd3d6" />
          <stop offset="55%" stopColor="#a3adb4" />
          <stop offset="100%" stopColor="#6f7a80" />
        </linearGradient>
      </defs>
      <Glow x={300} y={430} r={420} color="#ffffff" o={0.55} />
      {/* дальние деревья и дома */}
      <g filter="url(#far)" opacity={0.55}>
        {Array.from({ length: 7 }).map((_, i) => (
          <ellipse key={i} cx={i * 170 + 40} cy={760 + (i % 2) * 30} rx={130} ry={90} fill="#5f7466" />
        ))}
        <rect x={60} y={700} width={220} height={400} fill="#7d8790" />
        <rect x={700} y={650} width={260} height={450} fill="#77818a" />
      </g>
      <Fog y={830} o={0.5} />
      {/* забор-перила */}
      <rect x={0} y={FLOOR - 150} width={W} height={12} fill="#6b5238" />
      <rect x={0} y={FLOOR - 95} width={W} height={10} fill="#6b5238" />
      {Array.from({ length: 8 }).map((_, i) => <rect key={i} x={i * 150 + 20} y={FLOOR - 165} width={14} height={165} fill="#5a4430" />)}
      {/* земля/настил */}
      <rect x={0} y={FLOOR} width={W} height={H - FLOOR} fill="#3d3f3c" />
      {Array.from({ length: 12 }).map((_, i) => <rect key={i} x={0} y={FLOOR + 16 + i * 26} width={W} height={3} fill="#2f312e" />)}
      {/* фонарь */}
      <rect x={900} y={420} width={14} height={FLOOR - 420} fill="#2a2c30" />
      <rect x={866} y={404} width={70} height={22} rx={8} fill="#2a2c30" />
      <Cone x={900} y={426} top={40} bottom={520} h={FLOOR - 426} color={P.warm} o={0.3 + 0.03 * Math.sin(t * 3)} />
      <Glow x={900} y={430} r={150} color={P.warm} o={0.85} />
      <Fog y={1000} o={0.35} n={5} />
    </svg>
  );
};

const Stairwell: React.FC<EnvProps> = () => (
  <svg width={W} height={H} style={{ position: "absolute" }}>
    <Defs colors={["#ffffff", P.warm, "#ffef9a", "#ff2b2b", P.cool]} />
    {/* советская покраска: беж сверху, зелень снизу */}
    <rect width={W} height={H} fill="#b8af93" />
    <rect x={0} y={560} width={W} height={FLOOR - 560} fill="#3e6a58" />
    <rect x={0} y={556} width={W} height={8} fill="#2c4d40" />
    {/* окно с серым светом */}
    <rect x={80} y={170} width={300} height={330} fill="#c9d3dc" stroke="#7d7462" strokeWidth={16} />
    <line x1={230} y1={170} x2={230} y2={500} stroke="#7d7462" strokeWidth={10} />
    <polygon points="80,500 380,500 620,1090 160,1090" fill={P.cool} opacity={0.18} filter="url(#soft)" />
    <Dust x={160} y={520} w={380} h={540} />
    {/* дверь квартиры */}
    <rect x={640} y={470} width={250} height={FLOOR - 470} fill="#5a3c28" />
    <rect x={654} y={484} width={222} height={FLOOR - 498} fill="#6b4831" />
    <circle cx={850} cy={800} r={10} fill="#c9a65c" />
    <rect x={720} y={540} width={90} height={44} rx={6} fill="#c9b89a" />
    <text x={765} y={574} fontFamily="Arial Black, Arial" fontSize={30} fill="#3a2a1e" textAnchor="middle">47</text>
    {/* лестница вверх справа */}
    {Array.from({ length: 6 }).map((_, i) => (
      <rect key={i} x={900 + i * 30} y={FLOOR - 60 - i * 60} width={200} height={60} fill={i % 2 ? "#8a8070" : "#958a78"} />
    ))}
    {/* лампочка */}
    <line x1={500} y1={0} x2={500} y2={120} stroke="#222" strokeWidth={3} />
    <Glow x={500} y={132} r={260} color={P.warm} o={0.85} />
    <circle cx={500} cy={132} r={16} fill="#fff4d6" />
    {/* пол */}
    <rect x={0} y={FLOOR} width={W} height={H - FLOOR} fill="#6a5a49" />
    {Array.from({ length: 9 }).map((_, i) => <rect key={i} x={i * 130} y={FLOOR} width={4} height={H - FLOOR} fill="#5a4b3c" />)}
  </svg>
);

const Apartment: React.FC<EnvProps> = ({ light }) => (
  <svg width={W} height={H} style={{ position: "absolute" }}>
    <Defs colors={["#ffffff", P.warm, "#ffef9a", "#ff2b2b", P.cool]} />
    <rect width={W} height={H} fill="#1e2538" />
    <rect x={0} y={0} width={W} height={FLOOR} fill="url(#wallA)" />
    <defs>
      <linearGradient id="wallA" x1="0" y1="0" x2="0" y2="1">
        <stop offset="0%" stopColor="#141a2b" />
        <stop offset="100%" stopColor="#273049" />
      </linearGradient>
    </defs>
    {/* окно с луной / вывеской */}
    <rect x={600} y={220} width={340} height={420} fill={light === "red" ? "#3a0b12" : "#2b3a5c"} stroke="#0f1320" strokeWidth={18} />
    <circle cx={840} cy={320} r={48} fill={light === "red" ? "#ff3b3b" : "#e9ecef"} opacity={0.9} />
    <line x1={770} y1={220} x2={770} y2={640} stroke="#0f1320" strokeWidth={12} />
    <path d="M590 210 C620 380 600 520 580 660 L560 660 L560 210 Z" fill="#3b2f4a" />
    <polygon points="600,640 940,640 1080,1090 520,1090" fill={light === "red" ? "#ff2b2b" : P.cool} opacity={0.16} filter="url(#soft)" />
    {/* кровать */}
    <rect x={30} y={FLOOR - 170} width={430} height={120} rx={20} fill="#2c3450" />
    <rect x={30} y={FLOOR - 200} width={140} height={70} rx={24} fill="#d9dde6" opacity={0.85} />
    <rect x={150} y={FLOOR - 190} width={310} height={90} rx={30} fill="#4a5a86" />
    <rect x={30} y={FLOOR - 60} width={20} height={60} fill="#1a1f30" />
    <rect x={440} y={FLOOR - 60} width={20} height={60} fill="#1a1f30" />
    {/* тумбочка и лампа */}
    <rect x={470} y={FLOOR - 150} width={100} height={150} fill="#3a2c22" />
    {light === "normal" && <Glow x={520} y={FLOOR - 230} r={240} color={P.warm} o={0.8} />}
    <polygon points={`495,${FLOOR - 260} 545,${FLOOR - 260} 560,${FLOOR - 205} 480,${FLOOR - 205}`} fill={light === "normal" ? "#f3d9a4" : "#3a3a44"} />
    <rect x={515} y={FLOOR - 205} width={10} height={55} fill="#2a2a2a" />
    {/* пол */}
    <rect x={0} y={FLOOR} width={W} height={H - FLOOR} fill="#191d2b" />
    <ellipse cx={560} cy={FLOOR + 60} rx={380} ry={50} fill="#2a2140" opacity={0.8} />
  </svg>
);

const Kitchen: React.FC<EnvProps> = ({ light, open }) => (
  <svg width={W} height={H} style={{ position: "absolute" }}>
    <Defs colors={["#ffffff", P.warm, "#ffef9a", "#ff2b2b", P.cool]} />
    <rect width={W} height={H} fill="#1a2132" />
    <rect x={0} y={420} width={W} height={FLOOR - 420} fill="#20293d" />
    {Array.from({ length: 9 }).map((_, i) => Array.from({ length: 6 }).map((__, j) => (
      <rect key={`${i}-${j}`} x={i * 120 + 6} y={440 + j * 70} width={108} height={60} fill="#253049" />
    )))}
    <rect x={90} y={170} width={330} height={330} fill="#2b3a5c" stroke="#0f1320" strokeWidth={16} />
    <circle cx={330} cy={270} r={44} fill="#e9ecef" opacity={0.9} />
    <polygon points="90,500 420,500 640,1090 120,1090" fill={P.cool} opacity={0.15} filter="url(#soft)" />
    {/* столешница */}
    <rect x={0} y={FLOOR - 230} width={520} height={30} fill="#5b4a3a" />
    <rect x={0} y={FLOOR - 200} width={520} height={200} fill="#3a2f27" />
    {/* холодильник со светом из щели */}
    <rect x={700} y={420} width={300} height={FLOOR - 420} rx={22} fill="#c8cfdb" />
    <rect x={700} y={420} width={300} height={FLOOR - 420} rx={22} fill="#0b0f1a" opacity={0.35} />
    <line x1={700} y1={620} x2={1000} y2={620} stroke="#8a93a6" strokeWidth={6} />
    {!open && light !== "dark" && <rect x={700} y={624} width={10} height={FLOOR - 630} fill="#fff1c9" />}
    {!open && light !== "dark" && <Glow x={700} y={850} r={220} color={P.warm} o={0.5} />}
    {open && (
      <g>
        {/* распахнутый холодильник: внутри пусто, только свет */}
        <rect x={712} y={432} width={276} height={FLOOR - 444} rx={14} fill="#fff4dc" />
        <rect x={712} y={432} width={276} height={FLOOR - 444} rx={14} fill="url(#glow-ffcf8a)" />
        <Glow x={850} y={760} r={520} color={P.warm} o={0.9} />
        <polygon points={`1000,420 1080,370 1080,${FLOOR + 40} 1000,${FLOOR}`} fill="#aab2c0" />
        <polygon points={`700,${FLOOR} 1000,${FLOOR} 1080,${FLOOR + 260} 560,${FLOOR + 260}`} fill="#ffe2b0" opacity={0.25} filter="url(#soft)" />
      </g>
    )}
    <rect x={0} y={FLOOR} width={W} height={H - FLOOR} fill="#171b27" />
  </svg>
);

const Elevator: React.FC<EnvProps> = ({ screen }) => (
  <svg width={W} height={H} style={{ position: "absolute" }}>
    <Defs colors={["#ffffff", P.warm, "#ffef9a", "#ff2b2b", "#d7f0ff"]} />
    <rect width={W} height={H} fill="#3a3f45" />
    {Array.from({ length: 4 }).map((_, i) => (
      <rect key={i} x={40 + i * 255} y={200} width={235} height={FLOOR - 200} fill={i % 2 ? "#4a5058" : "#454b53"} />
    ))}
    <rect x={0} y={150} width={W} height={50} fill="#2a2e33" />
    <rect x={240} y={160} width={600} height={30} rx={8} fill="#e8f6ff" />
    <Glow x={540} y={180} r={420} color="#d7f0ff" o={0.45} />
    <rect x={880} y={560} width={110} height={300} rx={10} fill="#2c3036" />
    {Array.from({ length: 8 }).map((_, i) => (
      <circle key={i} cx={910 + (i % 2) * 50} cy={600 + Math.floor(i / 2) * 60} r={16} fill={i === 6 ? "#ff3b3b" : "#9aa3ad"} />
    ))}
    {/* табло этажа */}
    <rect x={420} y={240} width={240} height={130} rx={14} fill="#120507" stroke="#24272c" strokeWidth={10} />
    {screen && <Glow x={540} y={305} r={170} color="#ff2b2b" o={0.55} />}
    {screen && (
      <text x={540} y={340} fontFamily="Arial Black, Arial" fontWeight={900} fontSize={92} fill="#ff4a4a" textAnchor="middle">{screen}</text>
    )}
    <rect x={0} y={FLOOR} width={W} height={H - FLOOR} fill="#2b2d30" />
  </svg>
);

const Corridor: React.FC<EnvProps> = () => {
  const { t } = useT();
  return (
    <svg width={W} height={H} style={{ position: "absolute" }}>
      <Defs colors={["#ffffff", P.warm, "#ffef9a", "#ff2b2b"]} />
      <rect width={W} height={H} fill="#0b0d14" />
      <polygon points={`0,0 1080,0 760,520 320,520`} fill="#11141d" />
      <polygon points={`0,${FLOOR + 300} 1080,${FLOOR + 300} 760,${FLOOR - 60} 320,${FLOOR - 60}`} fill="#151925" />
      <rect x={380} y={300} width={320} height={FLOOR - 360} fill="#07080c" stroke="#1d2233" strokeWidth={14} />
      {/* свет из-под двери */}
      <rect x={390} y={FLOOR - 74} width={300} height={8} fill="#ffd79a" opacity={0.9 + 0.1 * Math.sin(t * 5)} />
      <Glow x={540} y={FLOOR - 70} r={260} color={P.warm} o={0.55} />
      <Cone x={540} y={FLOOR - 70} top={300} bottom={700} h={320} color={P.warm} o={0.25} />
    </svg>
  );
};

const PhoneScene: React.FC<{ screen?: string } & EnvProps> = ({ screen }) => {
  const { f } = useT();
  const pop = interpolate(f, [6, 16], [0, 1], { extrapolateLeft: "clamp", extrapolateRight: "clamp" });
  const buzz = f < 20 && f % 4 < 2 ? 4 : 0;
  return (
    <AbsoluteFill style={{ background: "radial-gradient(circle at 50% 40%, #1d2740, #05070d 70%)" }}>
      <svg width={W} height={H} style={{ position: "absolute" }}>
        <Defs colors={["#bcd4ff"]} />
        <Glow x={540} y={640} r={620} color="#bcd4ff" o={0.35} />
        <g transform={`translate(${buzz} 0) rotate(-4 540 640)`}>
          {/* рука */}
          <path d="M360 1100 C330 900 360 760 420 700 L700 700 C760 760 780 900 740 1100 Z" fill="#c9a183" />
          <rect x={360} y={230} width={360} height={760} rx={54} fill="#0b0d14" />
          <rect x={378} y={262} width={324} height={696} rx={40} fill="#16203d" />
          <rect x={470} y={250} width={140} height={22} rx={11} fill="#0b0d14" />
          {/* пальцы поверх */}
          <rect x={340} y={760} width={90} height={46} rx={23} fill="#d8b294" />
          <rect x={650} y={720} width={90} height={46} rx={23} fill="#d8b294" />
        </g>
      </svg>
      {screen && (
        <div style={{
          position: "absolute", left: 400, top: 380, width: 290, opacity: pop, transform: `translateY(${(1 - pop) * -30}px) rotate(-4deg)`,
          background: "#eef2fa", borderRadius: 26, padding: "18px 22px", fontFamily: "Arial, sans-serif", color: "#111",
          boxShadow: "0 10px 40px rgba(0,0,0,.4)",
        }}>
          <div style={{ fontSize: 22, color: "#6a7392", fontWeight: 700, marginBottom: 6 }}>Сообщение</div>
          <div style={{ fontSize: 30, lineHeight: 1.25, fontWeight: 600 }}>{screen}</div>
        </div>
      )}
    </AbsoluteFill>
  );
};

const Question: React.FC = () => {
  const { f, t } = useT();
  const blink = f % 80 > 74 ? 0.1 : 1;
  return (
    <AbsoluteFill style={{ background: "radial-gradient(circle at 50% 45%, #1a0a10, #030305 70%)" }}>
      <svg width={W} height={H} style={{ position: "absolute" }}>
        <Defs colors={["#ffef9a", "#ff2b2b"]} />
        {[430, 650].map((x) => (
          <g key={x}>
            <ellipse cx={x} cy={720} rx={34} ry={34 * blink} fill="#ffef9a" />
            <circle cx={x} cy={720} r={110} fill="url(#glow-ffef9a)" opacity={0.8} />
          </g>
        ))}
        <Fog y={900} o={0.12} color="#3a1a22" />
      </svg>
      <div style={{
        position: "absolute", top: 200, width: "100%", textAlign: "center", fontSize: 260, fontWeight: 900,
        fontFamily: "Arial Black, Arial", color: "rgba(255,213,74,.9)", textShadow: "0 0 60px rgba(255,140,40,.5)",
        transform: `rotate(${Math.sin(t * 1.5) * 3}deg)`,
      }}>?</div>
    </AbsoluteFill>
  );
};

/* ───────────────────────── сборка кадра ───────────────────────── */

/** Где стоит нечто в сцене (по x). */
export const thingXFor = (scene: BeatView["scene"], thing: BeatView["thing"], hero: BeatView["hero"]): number =>
  thing === "double"
    ? (hero !== "none" ? 770 : 600)
    : ({ kitchen: 850, corridor: 540, elevator: 700, stairwell: 765, apartment: 760, "street-fog": 800, phone: 540, question: 540 } as const)[scene];

/** Мигающий свет: true — лампа погасла (в эти моменты и видно нечто). */
export const flickerOff = (f: number) => random(`fl${Math.floor(f / 3)}`) > 0.72;

/** Свет поверх окружения: мигание, темнота, красный. Персонажи рисуются ниже этого слоя и тоже окрашиваются. */
const LightGrade: React.FC<{ light: BeatView["light"] }> = ({ light }) => {
  const { f } = useT();
  if (light === "normal") return null;
  if (light === "dark") return <AbsoluteFill style={{ background: "rgba(3,5,12,.62)" }} />;
  if (light === "flicker") {
    const off = flickerOff(f);
    return <AbsoluteFill style={{ background: off ? "rgba(2,3,8,.82)" : "rgba(2,3,8,.15)" }} />;
  }
  // red: монохромный красный, как от аварийной лампы
  return (
    <>
      <AbsoluteFill style={{ background: "#c4001c", mixBlendMode: "multiply" }} />
      <AbsoluteFill style={{ background: "radial-gradient(ellipse at 50% 10%, rgba(255,40,60,.55), rgba(40,0,6,.0) 60%)", mixBlendMode: "screen" }} />
      <AbsoluteFill style={{ background: "rgba(20,0,4,.35)" }} />
    </>
  );
};

export const StageView: React.FC<{ view: BeatView; durFrames: number }> = ({ view, durFrames }) => {
  const { f } = useT();
  const { scene, hero, dog, light, xray, shot, screen } = view;
  const thing = view.thing ?? "none";

  if (scene === "phone") return <PhoneScene screen={screen} light={light} />;
  if (scene === "question") return <Question />;

  const Env = { "street-fog": StreetFog, stairwell: Stairwell, apartment: Apartment, kitchen: Kitchen, elevator: Elevator, corridor: Corridor }[scene];

  // позиции: герой идёт слева направо, пёс справа и смотрит на героя
  const p = durFrames > 1 ? f / durFrames : 0;
  const heroX = hero === "walk" ? interpolate(p, [0, 1], [180, 470]) : 330;
  const dogX = dog === "walk" ? interpolate(p, [0, 1], [880, 640]) : 720;
  const heroDark = light === "dark" || light === "red";
  const thingX = thingXFor(scene, thing, hero);
  // при мигающем свете нечто видно только в темноте
  const thingOn = thing !== "none" && (light !== "flicker" || flickerOff(f));
  const focusX = thing !== "none" && dog === "none"
    ? (hero !== "none" ? (heroX + thingX) / 2 : thingX)
    : hero !== "none" && dog === "none" ? heroX : dog !== "none" && hero === "none" ? dogX - 30 : (heroX + dogX) / 2;
  const zoom = shot === "close" ? 1.6 : 1;
  const ox = shot === "close" ? Math.min(0, Math.max(W - W * zoom, W / 2 - focusX * zoom)) : 0;
  const oy = shot === "close" ? 820 - (FLOOR - 200) * zoom : 0;

  return (
    <AbsoluteFill>
      <AbsoluteFill style={{ transform: `translate(${ox}px, ${oy}px) scale(${zoom})`, transformOrigin: "0 0" }}>
        <Env light={light} screen={screen} open={view.open} />
        <svg width={W} height={H} style={{ position: "absolute" }}>
          <Defs colors={["#ffef9a", "#ff2b2b"]} />
          {dog !== "none" && (
            <Dog pose={dog} x={dogX} dir={-1} xray={xray && light === "red"} dark={heroDark && !xray} eyes={light === "dark"} />
          )}
          {thingOn && thing === "shadow" && <Shadow x={thingX} red={light === "red"} />}
          {thingOn && thing === "double" && <Hero pose="idle" x={thingX} dir={-1} dark={heroDark} eerie />}
          {hero !== "none" && <Hero pose={hero} x={heroX} dir={1} dark={heroDark} />}
        </svg>
        {/* передний туман в уличной сцене поверх персонажей */}
        {scene === "street-fog" && (
          <svg width={W} height={H} style={{ position: "absolute" }}><Defs colors={[]} /><Fog y={FLOOR - 40} o={0.28} n={4} /></svg>
        )}
      </AbsoluteFill>
      <LightGrade light={light} />
      {/* табло лифта светится и в темноте */}
      {scene === "elevator" && screen && light !== "normal" && (
        <AbsoluteFill style={{ transform: `translate(${ox}px, ${oy}px) scale(${zoom})`, transformOrigin: "0 0" }}>
          <svg width={W} height={H} style={{ position: "absolute" }}>
            <Defs colors={["#ff2b2b"]} />
            <Glow x={540} y={305} r={190} color="#ff2b2b" o={0.6} />
            <text x={540} y={340} fontFamily="Arial Black, Arial" fontWeight={900} fontSize={92} fill="#ff5a5a" textAnchor="middle">{screen}</text>
          </svg>
        </AbsoluteFill>
      )}
      {/* нечто поверх затемнения: силуэт проступает в темноте, глаза светятся всегда */}
      {thingOn && (
        <AbsoluteFill style={{ transform: `translate(${ox}px, ${oy}px) scale(${zoom})`, transformOrigin: "0 0" }}>
          <svg width={W} height={H} style={{ position: "absolute" }}>
            <Defs colors={["#ffef9a", "#ff2b2b"]} />
            {light === "flicker" && (
              <g opacity={0.6}>
                {thing === "shadow" ? <Shadow x={thingX} /> : <Hero pose="idle" x={thingX} dir={-1} dark eerie />}
              </g>
            )}
            {thing === "shadow" ? <Shadow x={thingX} glowOnly red={light === "red"} /> : light !== "normal" && <Hero pose="idle" x={thingX} dir={-1} glowOnly />}
          </svg>
        </AbsoluteFill>
      )}
      {/* в красном свете кости видны поверх грейда — рисуем их ещё раз без окрашивания */}
      {xray && light === "red" && dog !== "none" && (
        <AbsoluteFill style={{ transform: `translate(${ox}px, ${oy}px) scale(${zoom})`, transformOrigin: "0 0", mixBlendMode: "screen" }}>
          <svg width={W} height={H} style={{ position: "absolute" }}>
            <Defs colors={["#ff2b2b"]} />
            <Dog pose={dog} x={dogX} dir={-1} xray />
          </svg>
        </AbsoluteFill>
      )}
    </AbsoluteFill>
  );
};
