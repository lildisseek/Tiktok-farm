import path from "node:path";
import { bundle } from "@remotion/bundler";
import { renderStill, selectComposition } from "@remotion/renderer";
const run = async () => {
  const serveUrl = await bundle({ entryPoint: path.resolve("src/index.ts"), publicDir: path.resolve("public") });
  const comp = await selectComposition({ serveUrl, id: "WhatIfCover", inputProps: {} });
  await renderStill({ composition: comp, serveUrl, output: "/tmp/cover_v2.jpg", imageFormat: "jpeg", jpegQuality: 92 });
  console.log("ok");
};
run();
