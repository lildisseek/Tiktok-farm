// npx tsx scripts/dev/covers.mts queue/pending/wi_003.json … — перерендер только обложек в out/<id>.cover.jpg
import path from "node:path";
import { readFileSync } from "node:fs";
import { bundle } from "@remotion/bundler";
import { renderStill, selectComposition } from "@remotion/renderer";
import { WhatIf } from "../../src/whatif";
const run = async () => {
  const serveUrl = await bundle({ entryPoint: path.resolve("src/index.ts"), publicDir: path.resolve("public") });
  for (const file of process.argv.slice(2)) {
    const story = WhatIf.parse(JSON.parse(readFileSync(file, "utf8")));
    const comp = await selectComposition({ serveUrl, id: "WhatIfCover", inputProps: { story } });
    await renderStill({ composition: comp, serveUrl, inputProps: { story }, output: path.resolve("out", `${story.id}.cover.jpg`), imageFormat: "jpeg", jpegQuality: 92 });
    console.log("cover", story.id);
  }
};
run();
