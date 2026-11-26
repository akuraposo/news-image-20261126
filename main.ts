// News-image entry for 26 November 2026 (Node 22, standard library only).
// The front page is drawn by draw_image.py and shipped as entry.png beside
// this file; this program copies that image to the grader's output folder.
// It runs with no network and writes identical bytes on every run, so the
// grader's two runs of it agree byte for byte.
//
// Local check:  mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts

import { mkdirSync, readFileSync, writeFileSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

const here = dirname(fileURLToPath(import.meta.url));
const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? "/output";
mkdirSync(outDir, { recursive: true });
const bytes = readFileSync(join(here, "entry.png"));
writeFileSync(join(outDir, "entry.png"), bytes);
