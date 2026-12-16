// Sofa Fluff Denial — delivers the 1024x1024 cartoon to
// /output/entry.png. The picture is drawn by draw_sofa.py
// (shipped alongside, seeded and deterministic); this
// entrypoint simply hands over the finished PNG.

import { copyFileSync, mkdirSync, statSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

const here = dirname(fileURLToPath(import.meta.url));
const source = join(here, "entry.png");

const size = statSync(source).size;
if (size > 1024 * 1024) {
  throw new Error(`entry.png is ${size} bytes, over the 1 MiB gate`);
}
const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? "/output";
mkdirSync(outDir, { recursive: true });
copyFileSync(source, join(outDir, "entry.png"));
console.log(`entry.png written (${size} bytes)`);
