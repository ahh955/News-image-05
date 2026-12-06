import { copyFileSync, mkdirSync, readFileSync, statSync } from 'node:fs';
import { dirname, resolve } from 'node:path';
import { fileURLToPath } from 'node:url';

const repository = dirname(fileURLToPath(import.meta.url));
const original = resolve(repository, 'entry.png');
const output = resolve(process.env.MAKEFUN_OUTPUT_DIR ?? '/output');
mkdirSync(output, { recursive: true });
const delivered = resolve(output, 'entry.png');
copyFileSync(original, delivered);

function validatePng(path: string): void {
  const bytes = readFileSync(path);
  const signature = Buffer.from([137, 80, 78, 71, 13, 10, 26, 10]);
  if (!bytes.subarray(0, 8).equals(signature)) {
    throw new Error(`Not a PNG file: ${path}`);
  }
  if (bytes.toString('ascii', 12, 16) !== 'IHDR') {
    throw new Error(`PNG header is missing: ${path}`);
  }
  const width = bytes.readUInt32BE(16);
  const height = bytes.readUInt32BE(20);
  if (width !== 1024 || height !== 1024) {
    throw new Error(`Unexpected image dimensions: ${width}x${height}`);
  }
}

validatePng(original);
validatePng(delivered);
const expected = statSync(original).size;
const actual = statSync(delivered).size;
if (actual !== expected || actual > 1048576) {
  throw new Error(`Image copy failed validation: ${actual} bytes, expected ${expected}`);
}
console.log(`Wrote ${delivered} (${actual} bytes)`);
