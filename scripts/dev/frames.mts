// npx tsx scripts/dev/frames.mts queue/pending/wi_003.json /tmp/out 120 340 …  — отдельные кадры для проверки
import path from "node:path";
import { readFileSync } from "node:fs";
import { bundle } from "@remotion/bundler";
import { renderStill, selectComposition } from "@remotion/renderer";
import { WhatIf } from "../../src/whatif";
const [file, out, ...fr] = process.argv.slice(2);
const story = WhatIf.parse({ ...JSON.parse(readFileSync(file, "utf8")), sponsor: { asset: "windrop/banner_two.webm" } });
const run = async () => {
  const serveUrl = await bundle({ entryPoint: path.resolve("src/index.ts"), publicDir: path.resolve("public") });
  const inputProps = { story, timeline: null };
  const comp = await selectComposition({ serveUrl, id: "WhatIf", inputProps });
  const tl = (comp.props as any).timeline;
  if (fr[0] === "beats") {
    fr.length = 0;
    for (const s of tl.segments) fr.push(String(Math.round((s.start + s.dur * 0.55) * 30)));
  }
  for (const f of fr.map(Number)) {
    await renderStill({ composition: comp, serveUrl, inputProps, frame: f, output: `${out}/f${String(f).padStart(4, "0")}.jpeg`, imageFormat: "jpeg", scale: 0.33 });
  }
  console.log("segments", tl.segments.map((s: any) => `${s.idx}:${Math.round(s.start * 30)}-${Math.round((s.start + s.dur) * 30)}`).join(" "));
};
run();
