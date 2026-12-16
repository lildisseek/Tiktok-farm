import { execFile } from "node:child_process";
import { promisify } from "node:util";
const run = promisify(execFile);

export async function durationOf(file: string): Promise<number> {
  const { stdout } = await run("ffprobe", [
    "-v", "error", "-show_entries", "format=duration",
    "-of", "csv=p=0", file,
  ]);
  const d = parseFloat(stdout.trim());
  if (!Number.isFinite(d) || d <= 0) throw new Error(`ffprobe: нет длительности у ${file}`);
  return d;
}

/** moov-атом в начало файла (+faststart) без перекодирования — так видео принимают все площадки. */
export async function faststart(file: string): Promise<void> {
  const tmp = file.replace(/\.mp4$/, ".fs.mp4");
  await run("ffmpeg", ["-v", "error", "-y", "-i", file, "-c", "copy", "-movflags", "+faststart", tmp]);
  const { rename } = await import("node:fs/promises");
  await rename(tmp, file);
}
