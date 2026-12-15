// Проверка новых сценариев до постановки в очередь: npx tsx scripts/validate.ts [файл...]
// Без аргументов проверяет всё в queue/pending.
import { readdir, readFile, access } from "node:fs/promises";
import path from "node:path";
import { Script } from "../src/schema";
import { WhatIf } from "../src/whatif";
import { codedBackgrounds, bgKey } from "../src/scenes/Backgrounds";

const exists = (p: string) => access(p).then(() => true, () => false);

async function main() {
  const voices = JSON.parse(await readFile("voices.json", "utf8")) as Record<string, unknown>;
  const files = process.argv.slice(2).length
    ? process.argv.slice(2)
    : (await readdir("queue/pending")).filter((f) => f.endsWith(".json")).map((f) => path.join("queue/pending", f));

  let bad = 0;
  const ids = new Set<string>();
  for (const f of files) {
    const errs: string[] = [];
    try {
      const raw = JSON.parse(await readFile(f, "utf8"));
      if (raw?.format === "whatif") {
        const w = WhatIf.parse(raw);
        if (ids.has(w.id)) errs.push(`дубль id ${w.id}`);
        ids.add(w.id);
        if (path.basename(f, ".json") !== w.id) errs.push(`имя файла должно быть ${w.id}.json`);
        if (!voices.narrator) errs.push('нет голоса "narrator"');
        if (w.cliff >= w.beats.length - 1) errs.push("cliff должен стоять до последнего бита");
        if (w.hook.length > 60) errs.push(`крючок длинный (${w.hook.length} симв.), лучше до 60`);
        for (const b of w.beats) if (b.text.split(/\s+/).length > 14) errs.push(`длинный бит: «${b.text}»`);
        if (w.sponsor && !(await exists(path.join("public/brands", w.sponsor.asset)))) errs.push(`баннер/папка ${w.sponsor.asset} не найдены`);
        throw { soft: true };
      }
      const s = Script.parse(raw);
      if (ids.has(s.id)) errs.push(`дубль id ${s.id}`);
      ids.add(s.id);
      if (path.basename(f, ".json") !== s.id) errs.push(`имя файла должно быть ${s.id}.json`);
      if (s.lines.length < 4 || s.lines.length > 8) errs.push(`реплик ${s.lines.length}, нужно 4–8`);
      for (const c of s.chars) if (!voices[c]) errs.push(`нет голоса "${c}"`);
      for (const l of s.lines) if (!s.chars.includes(l.who)) errs.push(`"${l.who}" не в chars`);
      if (!codedBackgrounds.includes(bgKey(s.bg)) && !(await exists(path.join("public", s.bg)))) errs.push(`фон ${s.bg} не найден`);
      if (s.sponsor && !(await exists(path.join("public/brands", s.sponsor.asset)))) errs.push(`баннер/папка ${s.sponsor.asset} не найдены`);
      if (s.publishAt && Number.isNaN(Date.parse(s.publishAt))) errs.push("publishAt не ISO-дата");
    } catch (e) {
      if (!(e as { soft?: boolean })?.soft) errs.push(e instanceof Error ? e.message : String(e));
    }
    if (errs.length) {
      bad++;
      console.log(`✗ ${f}\n  - ${errs.join("\n  - ")}`);
    } else console.log(`✓ ${f}`);
  }
  process.exit(bad ? 1 : 0);
}
main();
