// The World Today -- 28 November 2026 (news-image-20261128).
//
// Copies the pre-drawn front page (entry.png, in this repository) to the
// output directory as entry.png, then checks it is a whole PNG within the
// competition's 1 MiB limit and prints its size and sha256.
//
// Node 22 standard library only; no network, no dependencies.

import { createHash } from "node:crypto";
import { copyFileSync, mkdirSync, readFileSync, statSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

const MAX_BYTES = 1048576;
const PNG_MAGIC = Buffer.from([0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a]);

const here = dirname(fileURLToPath(import.meta.url));
const source = join(here, "entry.png");
const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? "/output";
const target = join(outDir, "entry.png");

mkdirSync(outDir, { recursive: true });
copyFileSync(source, target);

const bytes = readFileSync(target);
if (bytes.length > MAX_BYTES) {
  throw new Error(`entry.png is ${bytes.length} bytes, over the 1048576 limit`);
}
if (!bytes.subarray(0, 8).equals(PNG_MAGIC)) {
  throw new Error("entry.png does not start with the PNG magic bytes");
}

const sha256 = createHash("sha256").update(bytes).digest("hex");
const size = statSync(target).size;
console.log(`wrote ${target}: ${size} bytes, sha256 ${sha256}`);
