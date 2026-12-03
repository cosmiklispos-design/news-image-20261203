// THE WORLD TODAY — 3 December 2026. One image, entry.png, copied to /output.
// The image is a newspaper front page drawn fresh for this entry: nine real
// stories from 3 December 2026 (masthead, lead obituary, six more, ticker).
// Run locally: mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts

import { copyFileSync, existsSync, mkdirSync, readFileSync, statSync } from 'node:fs';
import { join } from 'node:path';

const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? '/output';
if (!existsSync(outDir)) mkdirSync(outDir, { recursive: true });

const src = new URL('./entry.png', import.meta.url);
copyFileSync(src, join(outDir, 'entry.png'));

// Sanity check for the local run: PNG magic, pixel size and byte count.
const bytes = readFileSync(src);
const isPng = bytes[0] === 0x89 && bytes[1] === 0x50 && bytes[2] === 0x4e && bytes[3] === 0x47;
const width = bytes.readUInt32BE(16);
const height = bytes.readUInt32BE(20);
console.log(`entry.png: ${isPng ? 'PNG' : 'not a PNG'} ${width}x${height}, ${statSync(src).size} bytes`);
