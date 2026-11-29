// News image for Saturday 28 November 2026. The finished picture ships in
// this repository as entry.png beside this file, and this program is the
// only thing that runs at grading time. It checks the picture against the
// gate first (a PNG, exactly 1024 by 1024, at most 1 MiB) and only then
// writes it out as /output/entry.png, byte for byte. Nothing here is random
// or time-based, so two runs produce the same bytes.
//
// Local run: mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts

import { mkdirSync, readFileSync, writeFileSync } from 'node:fs';

const ENTRY_NAME = 'entry.png';
const OUT_DIR = process.env.MAKEFUN_OUTPUT_DIR ?? '/output';
const MAX_BYTES = 1024 * 1024;
const WANTED_WIDTH = 1024;
const WANTED_HEIGHT = 1024;
const PNG_MAGIC = [0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a];

const source = new URL(`./${ENTRY_NAME}`, import.meta.url);
const picture = readFileSync(source);

if (picture.length > MAX_BYTES) {
  throw new Error(
    `${ENTRY_NAME} is ${picture.length} bytes, over the ${MAX_BYTES} byte cap; refusing to write it`,
  );
}
if (picture.length < 33 || !PNG_MAGIC.every((byte, i) => picture[i] === byte)) {
  throw new Error(`${ENTRY_NAME} is not a PNG file; refusing to write it`);
}
// The width and height below live in the IHDR chunk, so confirm bytes
// 12-15 actually name that chunk before trusting them.
if (picture.subarray(12, 16).toString('latin1') !== 'IHDR') {
  throw new Error(`${ENTRY_NAME} has no IHDR chunk where a PNG must; refusing to write it`);
}
const width = picture.readUInt32BE(16);
const height = picture.readUInt32BE(20);
if (width !== WANTED_WIDTH || height !== WANTED_HEIGHT) {
  throw new Error(
    `${ENTRY_NAME} is ${width}x${height}, not ${WANTED_WIDTH}x${WANTED_HEIGHT}; refusing to write it`,
  );
}

const dest = OUT_DIR.endsWith('/') ? `${OUT_DIR}${ENTRY_NAME}` : `${OUT_DIR}/${ENTRY_NAME}`;
mkdirSync(OUT_DIR, { recursive: true });
writeFileSync(dest, picture);

const writtenBack = readFileSync(dest);
if (!writtenBack.equals(picture)) {
  throw new Error(`${dest} does not match ${ENTRY_NAME} after writing; refusing to report success`);
}
console.error(`wrote ${dest}: ${picture.length} bytes, ${width}x${height} PNG`);
