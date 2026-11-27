// main.ts — v3 entry for news-image-20261126.
// Writes the pre-rendered front page (entry.png, drawn by draw_v3.py)
// into the output directory the harness provides. The image is a
// deterministic 1024x1024 PNG (re-running draw_v3.py reproduces it
// byte-for-byte), so copying it here is a pure, repeatable step.
import { copyFileSync, existsSync, mkdirSync, statSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

const here = dirname(fileURLToPath(import.meta.url));
const outDir = process.env.MAKEFUN_OUTPUT_DIR || "out";
const src = join(here, "entry.png");
if (!existsSync(src)) {
  throw new Error("entry.png is missing next to main.ts");
}
const size = statSync(src).size;
if (size === 0 || size > 1048576) {
  throw new Error(`entry.png has unexpected size ${size} bytes (want 1..1048576)`);
}
mkdirSync(outDir, { recursive: true });
copyFileSync(src, join(outDir, "entry.png"));
console.log(`wrote entry.png (${size} bytes) to ${outDir}`);
