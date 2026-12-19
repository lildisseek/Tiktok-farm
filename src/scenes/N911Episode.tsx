// «911» — экранизация реального звонка. Кадр 1080×1920: сверху HUD звонка, диспетчерская, снизу дом звонящей,
// субтитры на стыке панелей, внизу «волна» голоса. Звук целиком сводится отдельно (scripts/n911_build.py) и
// подкладывается ffmpeg'ом, здесь только картинка. Всё нарисовано кодом, без сгенерированных картинок.
import { AbsoluteFill, interpolate, random, useCurrentFrame, useVideoConfig } from "remotion";

export type N911Word = { text: string; startMs: number; endMs: number };
export type N911Seg = { file: string; role: "dispatcher" | "caller" | "narrator"; start: number; dur: number; words: N911Word[] };
export type N911Timeline = {
  id: string;
  title: string; // «ЗВОНОК №1»
  place: string; // «ОКЛАХОМА · 31 ДЕКАБРЯ»
  total: number;
  hookEnd: number; // до этого времени — крупный план звонящей
  finale: number; // дверь выбита
  shot: number; // вспышка
  endCard: number; // чёрный экран с итогом
  bangs: number[]; // удары в дверь
  rattles: number[]; // дёргают ручку
  passes: number[]; // силуэт проходит за окном
  clock: [number, number][]; // [время видео, секунды звонка] — опорные точки таймера
  segs: N911Seg[];
  outro: string[]; // строки итогового экрана
};

const W = 1080;
const TOP = 170; // высота HUD
const PH = 720; // высота панели
const P1 = TOP; // диспетчерская
const P2 = TOP + PH; // дом
const COLOR = { dispatcher: "#7FE3FF", caller: "#FFD54A", narrator: "#ffffff" } as const;

const useT = () => {
  const f = useCurrentFrame();
  const { fps } = useVideoConfig();
  return { f, t: f / fps, fps };
};

const activeSeg = (segs: N911Seg[], t: number) => segs.find((s) => t >= s.start && t < s.start + s.dur);

/** Рот открыт, пока звучит слово; лёгкая «болтанка» внутри слова. */
const mouthOf = (segs: N911Seg[], role: N911Seg["role"], t: number) => {
  const s = activeSeg(segs, t);
  if (!s || s.role !== role) return 0;
  const ms = (t - s.start) * 1000;
  const w = s.words.find((x) => ms >= x.startMs && ms < x.endMs + 40);
  if (!w) return 0;
  return 0.35 + 0.65 * Math.abs(Math.sin(ms / 55));
};

const callClock = (clock: [number, number][], t: number) => {
  const xs = clock.map((c) => c[0]);
  const ys = clock.map((c) => c[1]);
  const s = Math.max(0, interpolate(t, xs, ys, { extrapolateLeft: "clamp", extrapolateRight: "clamp" }));
  const m = Math.floor(s / 60);
  return `${String(m).padStart(2, "0")}:${String(Math.floor(s % 60)).padStart(2, "0")}`;
};

/* ───────────────────────── HUD ───────────────────────── */

const Hud: React.FC<{ tl: N911Timeline }> = ({ tl }) => {
  const { t } = useT();
  const blink = Math.floor(t * 2) % 2 === 0;
  return (
    <div style={{ position: "absolute", left: 0, top: 0, width: W, height: TOP, background: "linear-gradient(#05070c, #0b1220)", borderBottom: "3px solid #1e2b44" }}>
      <div style={{ position: "absolute", left: 48, top: 34, display: "flex", alignItems: "center", gap: 18 }}>
        <div style={{ width: 30, height: 30, borderRadius: 15, background: blink ? "#ff2a2a" : "#5a0f0f", boxShadow: blink ? "0 0 24px #ff2a2a" : "none" }} />
        <div style={{ fontFamily: "Arial Black, Arial", fontSize: 50, color: "#fff", letterSpacing: 2 }}>911 · ВЫЗОВ</div>
      </div>
      <div style={{ position: "absolute", right: 48, top: 26, fontFamily: "Courier New, monospace", fontWeight: 700, fontSize: 64, color: "#ff4d4d", textShadow: "0 0 18px #ff2a2a" }}>
        {callClock(tl.clock, t)}
      </div>
      <div style={{ position: "absolute", left: 50, top: 106, fontFamily: "Arial, sans-serif", fontSize: 34, color: "#9fb3d1", letterSpacing: 3 }}>
        {tl.title} · {tl.place}
      </div>
    </div>
  );
};

/* ───────────────────────── диспетчерская ───────────────────────── */

const Dispatcher: React.FC<{ tl: N911Timeline; active: boolean }> = ({ tl, active }) => {
  const { t, f } = useT();
  const mouth = mouthOf(tl.segs, "dispatcher", t);
  const lines = ["ВЗЛОМ · 2 НАРУШИТЕЛЯ", "ЗВОНЯЩАЯ: ЖЕНЩИНА, 18", "В ДОМЕ РЕБЁНОК 3 МЕС.", "ПАТРУЛЬ: В ПУТИ"];
  const typed = Math.floor(Math.max(0, t - tl.hookEnd) * 14);
  let left = typed;
  const pin = 0.6 + 0.4 * Math.sin(t * 5);
  const breathe = Math.sin(t * 1.6) * 3;
  return (
    <svg width={W} height={PH} viewBox={`0 0 ${W} ${PH}`} style={{ position: "absolute", left: 0, top: P1, filter: `brightness(${active ? 1 : 0.62})` }}>
      <defs>
        <radialGradient id="mon"><stop offset="0%" stopColor="#3fd0ff" stopOpacity={0.45} /><stop offset="100%" stopColor="#3fd0ff" stopOpacity={0} /></radialGradient>
        <linearGradient id="wall1" x1="0" y1="0" x2="0" y2="1"><stop offset="0%" stopColor="#0c1424" /><stop offset="100%" stopColor="#060a12" /></linearGradient>
      </defs>
      <rect width={W} height={PH} fill="url(#wall1)" />
      {/* жалюзи */}
      {Array.from({ length: 9 }).map((_, i) => (
        <rect key={i} x={70} y={60 + i * 26} width={300} height={10} fill="#16233a" />
      ))}
      <circle cx={600} cy={330} r={520} fill="url(#mon)" opacity={0.9} />
      {/* стол */}
      <rect x={0} y={560} width={W} height={160} fill="#111a2a" />
      <rect x={0} y={556} width={W} height={10} fill="#22324d" />
      {/* монитор с картой */}
      <g transform="translate(460 40)">
        <rect width={560} height={340} rx={14} fill="#0a0f18" stroke="#2a3b5c" strokeWidth={6} />
        <rect x={16} y={16} width={528} height={308} fill="#06202b" />
        {Array.from({ length: 10 }).map((_, i) => (
          <line key={`h${i}`} x1={16} x2={544} y1={16 + i * 34} y2={16 + i * 34} stroke="#0f4152" strokeWidth={2} />
        ))}
        {Array.from({ length: 16 }).map((_, i) => (
          <line key={`v${i}`} y1={16} y2={324} x1={16 + i * 35} x2={16 + i * 35} stroke="#0f4152" strokeWidth={2} />
        ))}
        <path d="M30 250 Q160 200 260 220 T540 120" stroke="#1d7a8c" strokeWidth={10} fill="none" />
        <circle cx={392} cy={170} r={14 + 22 * pin} fill="#ff2a2a" opacity={0.25} />
        <circle cx={392} cy={170} r={12} fill="#ff2a2a" />
      </g>
      {/* карточка вызова */}
      <g transform="translate(500 396)">
        <rect width={500} height={176} rx={10} fill="#0d1a12" stroke="#1f5a34" strokeWidth={4} />
        {lines.map((s, i) => {
          const show = s.slice(0, Math.max(0, Math.min(s.length, left)));
          left -= s.length;
          return (
            <text key={i} x={18} y={40 + i * 38} fontFamily="Courier New, monospace" fontWeight={700} fontSize={27} fill={i === 3 ? "#ffcc33" : "#4dff88"}>
              {show}
              {left < 0 && left > -s.length && Math.floor(f / 8) % 2 === 0 ? "▌" : ""}
            </text>
          );
        })}
      </g>
      {/* клавиатура */}
      <rect x={560} y={600} width={360} height={36} rx={8} fill="#1c2638" />
      {/* диспетчер: вид в три четверти, гарнитура */}
      <g transform={`translate(230 ${250 + breathe})`}>
        <path d="M-150 470 Q-140 300 0 280 Q140 300 150 470 Z" fill="#1f3554" />
        <path d="M-40 282 L0 340 L40 282 Z" fill="#dfe6f2" />
        <rect x={-34} y={232} width={68} height={60} fill="#d9a888" />
        <ellipse cx={0} cy={160} rx={96} ry={112} fill="#e7b896" />
        <path d="M-100 150 Q-90 40 0 40 Q100 40 104 150 Q80 90 0 92 Q-70 92 -100 150 Z" fill="#2a1a14" />
        <circle cx={0} cy={44} r={44} fill="#2a1a14" />
        <ellipse cx={-34} cy={160} rx={11} ry={active ? 13 : 11} fill="#1b1b1b" />
        <ellipse cx={34} cy={160} rx={11} ry={active ? 13 : 11} fill="#1b1b1b" />
        <rect x={-56} y={126} width={40} height={7} rx={3} fill="#2a1a14" />
        <rect x={16} y={126} width={40} height={7} rx={3} fill="#2a1a14" />
        <path d="M-6 180 Q0 196 8 182" stroke="#b07a5c" strokeWidth={5} fill="none" />
        <ellipse cx={0} cy={226} rx={20} ry={3 + 16 * mouth} fill="#5b1f1f" />
        {/* гарнитура */}
        <path d="M-104 150 Q-110 30 0 26 Q110 30 104 150" stroke="#111" strokeWidth={12} fill="none" />
        <rect x={-122} y={130} width={30} height={56} rx={12} fill="#111" />
        <path d="M-106 180 Q-90 240 -20 236" stroke="#111" strokeWidth={8} fill="none" />
        <circle cx={-18} cy={236} r={10} fill="#333" />
        {active && <circle cx={-18} cy={236} r={16} fill="#7FE3FF" opacity={0.35} />}
      </g>
    </svg>
  );
};

/* ───────────────────────── дом звонящей ───────────────────────── */

const Home: React.FC<{ tl: N911Timeline; active: boolean; close?: boolean }> = ({ tl, active, close }) => {
  const { t, fps, f } = useT();
  const mouth = mouthOf(tl.segs, "caller", t);
  // дверь: удары (сильно) и подёргивание ручки (слабо)
  const hit = tl.bangs.reduce((a, b) => (t >= b && t < b + 0.35 ? Math.max(a, 1 - (t - b) / 0.35) : a), 0);
  const rat = tl.rattles.reduce((a, b) => (t >= b && t < b + 0.6 ? Math.max(a, 0.5) : a), 0);
  const shake = (hit * 14 + rat * 3) * Math.sin(f * 2.3);
  const broken = t >= tl.finale;
  const doorOpen = broken ? Math.min(1, (t - tl.finale) / 0.25) : 0;
  // силуэт за окном
  const pass = tl.passes.find((p) => t >= p && t < p + 2.2);
  const px = pass !== undefined ? interpolate(t - pass, [0, 2.2], [-140, 520]) : -999;
  const shiver = Math.sin(f * 1.9) * (1.5 + hit * 4);
  const breathe = Math.sin(t * 3.2) * 4;
  const phoneGlow = 0.65 + 0.1 * Math.sin(t * 7);
  const lamp = random(`lamp${Math.floor(f / 4)}`) > 0.93 ? 0.55 : 1;
  const scale = close ? 1.7 : 1;
  return (
    <svg width={W} height={PH} viewBox={`0 0 ${W} ${PH}`} style={{ position: "absolute", left: 0, top: close ? 560 : P2, filter: `brightness(${(active ? 1 : 0.62) * lamp})`, transform: `scale(${scale})`, transformOrigin: "72% 50%" }}>
      <defs>
        <linearGradient id="wall2" x1="0" y1="0" x2="0" y2="1"><stop offset="0%" stopColor="#1a1626" /><stop offset="100%" stopColor="#0c0a12" /></linearGradient>
        <radialGradient id="phone"><stop offset="0%" stopColor="#cfe8ff" stopOpacity={0.55} /><stop offset="100%" stopColor="#cfe8ff" stopOpacity={0} /></radialGradient>
        <radialGradient id="porch"><stop offset="0%" stopColor="#ffd48a" stopOpacity={0.6} /><stop offset="100%" stopColor="#ffd48a" stopOpacity={0} /></radialGradient>
        <clipPath id="win"><rect x={400} y={90} width={300} height={230} /></clipPath>
      </defs>
      <rect width={W} height={PH} fill="url(#wall2)" />
      {/* обшивка трейлера */}
      {Array.from({ length: 14 }).map((_, i) => (
        <rect key={i} x={i * 80} y={0} width={4} height={560} fill="#221d30" />
      ))}
      {/* окно: ночь, фонарь на крыльце, силуэт */}
      <rect x={392} y={82} width={316} height={246} fill="#2a2338" />
      <g clipPath="url(#win)">
        <rect x={400} y={90} width={300} height={230} fill="#0b1430" />
        <circle cx={640} cy={130} r={28} fill="#e9edf7" opacity={0.85} />
        <circle cx={470} cy={300} r={160} fill="url(#porch)" />
        <rect x={400} y={270} width={300} height={50} fill="#05070d" />
        {pass !== undefined && (
          <g transform={`translate(${400 + px} 120)`}>
            <ellipse cx={0} cy={40} rx={34} ry={40} fill="#020204" />
            <path d="M-60 90 Q0 60 60 90 L70 260 L-70 260 Z" fill="#020204" />
          </g>
        )}
      </g>
      <rect x={548} y={90} width={6} height={230} fill="#2a2338" />
      <rect x={400} y={202} width={300} height={6} fill="#2a2338" />
      {/* входная дверь слева */}
      <g transform={`translate(${70 + shake} 120)`}>
        <rect x={-10} y={-10} width={250} height={460} fill="#120f18" />
        {broken && <rect x={0} y={0} width={230} height={440} fill="#ffd48a" opacity={0.55 * doorOpen} />}
        <g transform={`translate(${doorOpen * -120} 0) skewY(${doorOpen * -8})`} opacity={1 - doorOpen * 0.4}>
          <rect width={230} height={440} fill="#3b2a22" />
          <rect x={22} y={24} width={186} height={170} fill="#33241d" />
          <rect x={22} y={230} width={186} height={180} fill="#33241d" />
          <circle cx={196} cy={240} r={11} fill="#c9a25a" />
        </g>
        {/* полоса света под дверью */}
        <rect x={0} y={436} width={230} height={6} fill="#ffd48a" opacity={0.5 + hit * 0.4} />
      </g>
      {/* диван, придвинутый к двери */}
      <g transform={`translate(${30 + shake * 0.4} 400)`}>
        <rect width={330} height={130} rx={18} fill="#4a2f3e" />
        <rect y={-60} width={330} height={80} rx={20} fill="#5a3a4c" />
        <rect x={-14} y={-30} width={46} height={160} rx={16} fill="#5a3a4c" />
        <rect x={298} y={-30} width={46} height={160} rx={16} fill="#5a3a4c" />
      </g>
      {/* пол */}
      <rect x={0} y={560} width={W} height={160} fill="#0f0c14" />
      {/* героиня: сидит у стены, младенец, телефон */}
      <g transform={`translate(${770 + shiver} ${300 + breathe * 0.3})`}>
        <circle cx={40} cy={120} r={190} fill="url(#phone)" opacity={phoneGlow} />
        {/* ноги */}
        <path d="M-90 360 Q-20 300 90 330 L120 380 L-110 400 Z" fill="#2c3346" />
        {/* тело */}
        <path d="M-110 380 Q-120 190 0 170 Q110 180 120 380 Z" fill="#6b3b4b" />
        {/* младенец в одеяле */}
        <g transform="translate(-30 270)">
          <ellipse cx={0} cy={0} rx={78} ry={46} fill="#cfd8e8" />
          <circle cx={-48} cy={-14} r={30} fill="#f0c9a8" />
          <path d="M-60 -18 Q-48 -10 -36 -18" stroke="#7a5040" strokeWidth={3} fill="none" />
        </g>
        {/* рука с телефоном */}
        <path d="M70 200 Q120 170 100 90" stroke="#6b3b4b" strokeWidth={42} strokeLinecap="round" fill="none" />
        {/* голова */}
        <rect x={-22} y={130} width={44} height={50} fill="#e0b293" />
        <ellipse cx={0} cy={70} rx={78} ry={90} fill="#e9bf9f" />
        <path d="M-84 80 Q-90 -30 4 -26 Q96 -22 86 84 Q70 20 0 18 Q-62 20 -84 80 Z" fill="#7a4a2a" />
        <path d="M-84 80 Q-96 170 -60 210 L-50 120 Z" fill="#7a4a2a" />
        {/* глаза: широко открыты */}
        <ellipse cx={-28} cy={70} rx={16} ry={19} fill="#fff" />
        <ellipse cx={28} cy={70} rx={16} ry={19} fill="#fff" />
        <circle cx={-24 + Math.sin(t * 0.7) * 4} cy={72} r={8} fill="#1b1b1b" />
        <circle cx={32 + Math.sin(t * 0.7) * 4} cy={72} r={8} fill="#1b1b1b" />
        <path d="M-48 50 L-12 38" stroke="#4a2a1a" strokeWidth={6} strokeLinecap="round" />
        <path d="M48 50 L12 38" stroke="#4a2a1a" strokeWidth={6} strokeLinecap="round" />
        <ellipse cx={0} cy={124} rx={14} ry={3 + 12 * mouth} fill="#5b1f1f" />
        {/* телефон у уха */}
        <rect x={72} y={40} width={34} height={74} rx={8} fill="#101418" transform="rotate(-12 89 77)" />
        <rect x={76} y={46} width={26} height={60} rx={5} fill="#bfe3ff" opacity={phoneGlow} transform="rotate(-12 89 77)" />
      </g>
      {/* виньетка */}
      <rect width={W} height={PH} fill="url(#wall2)" opacity={0.15} />
    </svg>
  );
};

/* ───────────────────────── субтитры ───────────────────────── */

const Subs: React.FC<{ tl: N911Timeline; y: number }> = ({ tl, y }) => {
  const { t } = useT();
  const s = activeSeg(tl.segs, t);
  if (!s) return null;
  const ms = (t - s.start) * 1000;
  // страница — до 4 слов; новая страница при паузе > 350 мс
  const pages: N911Word[][] = [];
  for (const w of s.words) {
    const cur = pages[pages.length - 1];
    if (!cur || cur.length >= 4 || w.startMs - cur[cur.length - 1].endMs > 350) pages.push([w]);
    else cur.push(w);
  }
  const page = [...pages].reverse().find((p) => ms >= p[0].startMs - 80) ?? pages[0];
  if (!page) return null;
  const color = COLOR[s.role];
  return (
    <AbsoluteFill style={{ top: y - 130, height: 260, alignItems: "center", justifyContent: "center", padding: "0 70px" }}>
      <div style={{ fontFamily: "Arial Black, Arial, sans-serif", fontSize: s.role === "narrator" ? 70 : 82, fontWeight: 900, lineHeight: 1.12, textAlign: "center", WebkitTextStroke: "14px #000", paintOrder: "stroke fill", textTransform: "uppercase" }}>
        {page.map((w, i) => {
          const on = ms >= w.startMs && ms < w.endMs + 60;
          return (
            <span key={i} style={{ color: on ? color : "#fff", display: "inline-block", margin: "0 0.3em", transform: on ? "scale(1.08)" : "none" }}>
              {w.text}
            </span>
          );
        })}
      </div>
    </AbsoluteFill>
  );
};

/* ───────────────────────── низ: волна голоса ───────────────────────── */

const Wave: React.FC<{ tl: N911Timeline }> = ({ tl }) => {
  const { t } = useT();
  const s = activeSeg(tl.segs, t);
  const ms = s ? (t - s.start) * 1000 : 0;
  const speaking = s ? s.words.some((w) => ms >= w.startMs && ms < w.endMs + 40) : false;
  const color = s ? COLOR[s.role] : "#3a4a66";
  return (
    <svg width={W} height={1920 - P2 - PH} style={{ position: "absolute", left: 0, top: P2 + PH, background: "#05070c" }}>
      {Array.from({ length: 48 }).map((_, i) => {
        const h = speaking ? 10 + 70 * Math.abs(Math.sin(t * 9 + i * 0.7) * Math.sin(t * 3.1 + i * 0.23)) : 6;
        return <rect key={i} x={60 + i * 20} y={70 - h / 2} width={10} height={h} rx={5} fill={color} opacity={0.85} />;
      })}
      <text x={W / 2} y={160} textAnchor="middle" fontFamily="Arial, sans-serif" fontSize={30} fill="#6f7f99" letterSpacing={2}>
        ПО РЕАЛЬНОМУ ЗВОНКУ · ИМЕНА НЕ НАЗЫВАЮТСЯ
      </text>
    </svg>
  );
};

/* ───────────────────────── итоговый экран ───────────────────────── */

const Outro: React.FC<{ tl: N911Timeline }> = ({ tl }) => {
  const { t } = useT();
  const k = interpolate(t, [tl.endCard, tl.endCard + 0.6], [0, 1], { extrapolateLeft: "clamp", extrapolateRight: "clamp" });
  return (
    <AbsoluteFill style={{ background: "#000", opacity: k, alignItems: "center", justifyContent: "flex-start", paddingTop: 330 }}>
      <div style={{ fontFamily: "Arial Black, Arial", fontSize: 64, color: "#ff3b3b", letterSpacing: 4, marginBottom: 40 }}>911 · {tl.title}</div>
      {tl.outro.map((s, i) => {
        const o = interpolate(t, [tl.endCard + 0.5 + i * 1.6, tl.endCard + 1.1 + i * 1.6], [0, 1], { extrapolateLeft: "clamp", extrapolateRight: "clamp" });
        return (
          <div key={i} style={{ opacity: o, fontFamily: "Arial, sans-serif", fontWeight: 700, fontSize: 52, color: "#e9eef7", textAlign: "center", padding: "0 90px", marginBottom: 34, lineHeight: 1.25 }}>
            {s}
          </div>
        );
      })}
    </AbsoluteFill>
  );
};

/* ───────────────────────── серия ───────────────────────── */

export const N911Episode: React.FC<{ tl: N911Timeline }> = ({ tl }) => {
  const { t } = useT();
  const s = activeSeg(tl.segs, t);
  const role = s?.role;
  const hook = t < tl.hookEnd;
  const flash = interpolate(t, [tl.shot, tl.shot + 0.08, tl.shot + 0.9], [0, 1, 0], { extrapolateLeft: "clamp", extrapolateRight: "clamp" });
  const intro = interpolate(t, [tl.hookEnd - 0.3, tl.hookEnd + 0.3], [1, 0], { extrapolateLeft: "clamp", extrapolateRight: "clamp" });
  return (
    <AbsoluteFill style={{ background: "#000" }}>
      {hook ? (
        <>
          <Home tl={tl} active close />
          <AbsoluteFill style={{ background: "linear-gradient(#000 0%, rgba(0,0,0,0) 28%, rgba(0,0,0,0) 70%, #000 100%)" }} />
          <div style={{ position: "absolute", top: 120, width: W, textAlign: "center", fontFamily: "Arial Black, Arial", fontSize: 76, color: "#ff3b3b", letterSpacing: 3, textShadow: "0 0 30px #ff0000" }}>
            РЕАЛЬНЫЙ ЗВОНОК В 911
          </div>
          <div style={{ position: "absolute", top: 220, width: W, textAlign: "center", fontFamily: "Courier New, monospace", fontWeight: 700, fontSize: 60, color: "#fff" }}>
            {callClock(tl.clock, t)}
          </div>
          <Subs tl={tl} y={1580} />
        </>
      ) : (
        <>
          <Dispatcher tl={tl} active={role === "dispatcher"} />
          <Home tl={tl} active={role === "caller" || role === "narrator"} />
          <div style={{ position: "absolute", left: 0, top: P2 - 3, width: W, height: 6, background: "#1e2b44" }} />
          <Hud tl={tl} />
          <Wave tl={tl} />
          <Subs tl={tl} y={P2} />
          <AbsoluteFill style={{ background: "#000", opacity: intro }} />
        </>
      )}
      <AbsoluteFill style={{ background: "#fff", opacity: flash }} />
      {t >= tl.endCard && <Outro tl={tl} />}
      {t >= tl.endCard && <Subs tl={tl} y={1020} />}
    </AbsoluteFill>
  );
};
