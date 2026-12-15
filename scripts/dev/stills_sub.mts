import path from "node:path";
import { readFileSync } from "node:fs";
import { bundle } from "@remotion/bundler";
import { renderStill, selectComposition } from "@remotion/renderer";
import { WhatIf, whatIfLines } from "../../src/whatif";
import { ttsLines } from "../../src/tts";
const story = WhatIf.parse({ ...JSON.parse(readFileSync(process.argv[2], "utf8")), sponsor: { asset: "windrop/banner_two.webm" } });
const run = async () => { await ttsLines(story.id, whatIfLines(story).map((text) => ({ who: "narrator", text })));
const serveUrl = await bundle({ entryPoint: path.resolve("src/index.ts"), publicDir: path.resolve("public") });
const inputProps = { story, timeline: null };
const comp = await selectComposition({ serveUrl, id: "WhatIf", inputProps });
const tl = (comp.props as any).timeline;
console.log("dur", comp.durationInFrames / 30, "sponsor", tl.sponsor?.start);
const frames: number[] = [];
for (const s of tl.segments.filter((x: any) => [4,5,8,10].includes(x.idx))) frames.push(Math.round((s.start + s.dur * 0.55) * 30));
for (const fr of frames) {
  await renderStill({ composition: comp, serveUrl, inputProps, frame: fr, output: `/tmp/st/f${String(fr).padStart(4, "0")}.jpeg`, imageFormat: "jpeg", scale: 0.33 });
}
console.log("ok", frames.join(","));
};
run();
