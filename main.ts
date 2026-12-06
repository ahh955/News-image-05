import { copyFileSync, mkdirSync, readFileSync, statSync } from 'node:fs';
import { dirname, join, resolve } from 'node:path';
import { fileURLToPath } from 'node:url';

const source = join(dirname(fileURLToPath(import.meta.url)), 'entry.png');
const bytes = readFileSync(source);
if (bytes.length < 45 || bytes.length >= 1048576 || bytes.subarray(0, 8).toString('hex') !== '89504e470d0a1a0a') {
  throw new Error('Expected a complete PNG below 1 MiB');
}
if (bytes.readUInt32BE(16) !== 1024 || bytes.readUInt32BE(20) !== 1024) {
  throw new Error('Expected a 1024 by 1024 image');
}
if (bytes[25] !== 2 || bytes.subarray(-8, -4).toString('ascii') !== 'IEND') {
  throw new Error('Expected an RGB PNG with its final IEND marker');
}
const folder = resolve(process.env.MAKEFUN_OUTPUT_DIR || '/output');
mkdirSync(folder, { recursive: true });
const destination = join(folder, 'entry.png');
if (source !== destination) copyFileSync(source, destination);
if (statSync(destination).size !== statSync(source).size) {
  throw new Error('Image copy size differs');
}
if (!readFileSync(source).equals(readFileSync(destination))) {
  throw new Error('Image copy bytes differ');
}
console.log(`Wrote ${statSync(destination).size} bytes to ${destination}`);
