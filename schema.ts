import { z } from "zod";

export const Line = z.object({
  who: z.string(),
  text: z.string(),
  react: z.enum(["neutral", "angry", "sad", "smug"]).default("neutral"),
});

export const Sponsor = z.object({
  asset: z.string(),
  slot: z.enum(["start", "midroll", "end"]),
  seconds: z.number().min(1).max(4),
});

export const Script = z.object({
  id: z.string(),
  chars: z.tuple([z.string(), z.string()]),
  bg: z.string(),
  lines: z.array(Line).min(2),
  sponsor: Sponsor.optional(),
  publishAt: z.string().optional(),
});

export type Script = z.infer<typeof Script>;
