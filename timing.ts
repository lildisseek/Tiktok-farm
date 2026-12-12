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
