import { AbsoluteFill, Img, staticFile } from "remotion";

/** "bgs/kitchen.png" -> "kitchen". Если для ключа есть фон, нарисованный кодом, используется он, иначе файл из public/. */
export const bgKey = (bg: string) => bg.split("/").pop()!.replace(/\.[a-z0-9]+$/i, "");

const Kitchen: React.FC = () => (
  <AbsoluteFill style={{ background: "linear-gradient(#F6E7C8 0 58%, #C98C55 58% 100%)" }}>
    <svg width={1080} height={1920} style={{ position: "absolute" }}>
      {Array.from({ length: 9 }).map((_, i) =>
        Array.from({ length: 6 }).map((__, j) => (
          <rect key={`${i}-${j}`} x={i * 120 + 4} y={700 + j * 70} width={112} height={62} fill="#EFDCB4" />
        )),
      )}
      <rect x={300} y={220} width={480} height={380} rx={16} fill="#9FD3F0" stroke="#fff" strokeWidth={24} />
      <line x1={540} y1={220} x2={540} y2={600} stroke="#fff" strokeWidth={18} />
      <rect x={0} y={1100} width={1080} height={40} fill="#8A5A33" />
    </svg>
  </AbsoluteFill>
);

const Office: React.FC = () => (
  <AbsoluteFill style={{ background: "linear-gradient(#DDE6EE 0 60%, #7A8794 60% 100%)" }}>
    <svg width={1080} height={1920} style={{ position: "absolute" }}>
      <rect x={120} y={260} width={360} height={240} rx={12} fill="#2B3440" />
      <rect x={140} y={280} width={320} height={200} fill="#3E8EDE" opacity={0.6} />
      <rect x={620} y={200} width={320} height={420} rx={10} fill="#C6D3DE" />
      {[0, 1, 2, 3].map((i) => <rect key={i} x={650} y={230 + i * 95} width={260} height={70} fill="#E9EFF4" />)}
      <rect x={0} y={1110} width={1080} height={30} fill="#5D6873" />
    </svg>
  </AbsoluteFill>
);

const Night: React.FC = () => (
  <AbsoluteFill style={{ background: "linear-gradient(#0B1330, #27305A 70%, #1A1F33 70%)" }}>
    <svg width={1080} height={1920} style={{ position: "absolute" }}>
      <circle cx={820} cy={300} r={90} fill="#FFF3C4" />
      {Array.from({ length: 40 }).map((_, i) => (
        <circle key={i} cx={(i * 263) % 1080} cy={(i * 137) % 1100} r={(i % 3) + 1.5} fill="#fff" opacity={0.7} />
      ))}
    </svg>
  </AbsoluteFill>
);

const CODED: Record<string, React.FC> = { kitchen: Kitchen, office: Office, night: Night };
export const codedBackgrounds = Object.keys(CODED);

export const Background: React.FC<{ bg: string }> = ({ bg }) => {
  const C = CODED[bgKey(bg)];
  if (C) return <C />;
  return <Img src={staticFile(bg)} style={{ width: "100%", height: "100%", objectFit: "cover" }} />;
};
