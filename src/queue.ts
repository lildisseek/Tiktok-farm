// Очередь на файловой системе: queue/pending -> rendering -> done | failed.
// Захват = rename(pending/x, rendering/x): атомарен в пределах одной ФС, второй процесс получит ENOENT.
// Состояние и время захвата — в index.json (mtime не годится: git checkout его не сохраняет).
import { mkdir, readdir, readFile, rename, writeFile } from "node:fs/promises";
import path from "node:path";
import { Script } from "./schema";

const Q = path.resolve("queue");
const dir = (d: "pending" | "rendering" | "done" | "failed") => path.join(Q, d);
const INDEX = path.resolve("index.json");
const MAX_ATTEMPTS = 3;

export type Status = "rendering" | "rendered" | "posted" | "delivered" | "failed";
export type IndexRec = {
  id: string;
  file: string;
  status: Status;
  attempts: number;
  claimedAt?: string;
  renderedAt?: string;
  postedAt?: string;
  durationSec?: number;
  sponsorAsset?: string;
  publishId?: string;
  postStatus?: string;
  postId?: string;
  error?: string;
};

export async function readIndex(): Promise<IndexRec[]> {
  try {
    return JSON.parse(await readFile(INDEX, "utf8")) as IndexRec[];
  } catch {
    return [];
  }
}

/** Upsert по id с атомарной записью (tmp + rename). */
export async function updateIndex(id: string, patch: Partial<IndexRec>): Promise<IndexRec> {
  const all = await readIndex();
  const i = all.findIndex((r) => r.id === id);
  const rec = { ...(i >= 0 ? all[i] : { id, file: "", status: "rendering", attempts: 0 }), ...patch } as IndexRec;
  if (i >= 0) all[i] = rec;
  else all.push(rec);
  const tmp = `${INDEX}.${process.pid}.tmp`;
  await writeFile(tmp, JSON.stringify(all, null, 2));
  await rename(tmp, INDEX);
  return rec;
}

// Пустые папки git не хранит — создаём их сами, чтобы не зависеть от файлов .gitkeep.
const ensureDirs = () =>
  Promise.all((["pending", "rendering", "done", "failed"] as const).map((d) => mkdir(dir(d), { recursive: true })));

const jsonFiles = async (d: string) => {
  await ensureDirs();
  return (await readdir(d)).filter((f) => f.endsWith(".json")).sort();
};

/** Возвращает зависшие захваты (упавший процесс) обратно в pending или в failed после MAX_ATTEMPTS. */
export async function recoverStale(staleMin: number): Promise<string[]> {
  const idx = await readIndex();
  const moved: string[] = [];
  for (const f of await jsonFiles(dir("rendering"))) {
    const rec = idx.find((r) => r.file === f);
    const age = rec?.claimedAt ? (Date.now() - Date.parse(rec.claimedAt)) / 60000 : Infinity;
    if (age < staleMin) continue;
    const target = (rec?.attempts ?? 0) >= MAX_ATTEMPTS ? "failed" : "pending";
    await rename(path.join(dir("rendering"), f), path.join(dir(target), f));
    if (rec && target === "failed") await updateIndex(rec.id, { status: "failed", error: "превышено число попыток" });
    moved.push(`${f} -> ${target}`);
  }
  return moved;
}

export type Claimed = { file: string; path: string; raw: unknown };

/** Берёт первый сценарий, у которого publishAt не в будущем. null — очередь пуста. */
export async function claim(now = new Date()): Promise<Claimed | null> {
  for (const f of await jsonFiles(dir("pending"))) {
    const src = path.join(dir("pending"), f);
    let raw: unknown;
    try {
      raw = JSON.parse(await readFile(src, "utf8"));
    } catch {
      raw = null; // битый JSON тоже забираем — упадёт на валидации и уйдёт в failed
    }
    const at = (raw as { publishAt?: string } | null)?.publishAt;
    if (at && Date.parse(at) > now.getTime()) continue;
    const dst = path.join(dir("rendering"), f);
    try {
      await rename(src, dst);
    } catch (e) {
      if ((e as NodeJS.ErrnoException).code === "ENOENT") continue; // забрал другой процесс
      throw e;
    }
    return { file: f, path: dst, raw };
  }
  return null;
}

export async function finish(file: string, to: "done" | "failed" | "pending") {
  await ensureDirs();
  await rename(path.join(dir("rendering"), file), path.join(dir(to), file));
}

export function parseScript(raw: unknown): Script {
  return Script.parse(raw);
}
