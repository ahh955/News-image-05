// main.ts — News-image-05 v3 entry program (Node 22, stdlib only).
//
// Copies the pre-rendered entry.png (built by build_image.py) into the
// output directory make.fun grades from, then verifies the copy is
// byte-identical and within the competition limits (1024x1024, < 1 MiB).

import { copyFileSync, mkdirSync, readFileSync, statSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

const here = dirname(fileURLToPath(import.meta.url));
const source = join(here, "entry.png");
const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? "/output";
const target = join(outDir, "entry.png");

mkdirSync(outDir, { recursive: true });
copyFileSync(source, target);

const srcBytes = readFileSync(source);
const dstBytes = readFileSync(target);
if (!srcBytes.equals(dstBytes)) {
  throw new Error("copy mismatch: out/entry.png differs from entry.png");
}
const size = statSync(target).size;
if (size >= 1048576) {
  throw new Error(`entry.png is ${size} bytes, over the 1 MiB limit`);
}
// PNG signature + IHDR: bytes 0-7 are the signature, 16-19 width, 20-23
// height (big-endian). Reject anything that is not a 1024x1024 PNG.
const PNG_SIGNATURE = Buffer.from([0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a]);
if (!srcBytes.subarray(0, 8).equals(PNG_SIGNATURE)) {
  throw new Error("entry.png is not a PNG file");
}
const width = srcBytes.readUInt32BE(16);
const height = srcBytes.readUInt32BE(20);
if (width !== 1024 || height !== 1024) {
  throw new Error(`entry.png is ${width}x${height}, not 1024x1024`);
}
console.log(`wrote ${target} (${size} bytes, 1024x1024, copy verified)`);
