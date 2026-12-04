// Friday 4 December 2026 world front page (news-image-20261204).
// Copies the pre-drawn entry.png to the output directory and reports any
// gate limit the picture is past. Node 22, standard library only.
//
// Local run: mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts

import { copyFileSync, readFileSync, statSync } from 'node:fs';
import { join } from 'node:path';

const src = new URL('./entry.png', import.meta.url);
const dest = join(process.env.MAKEFUN_OUTPUT_DIR ?? '/output', 'entry.png');
copyFileSync(src, dest);

// Gate limits for this bounty: PNG or JPEG, at most 1 MiB, at most 1024x1024.
const MAX_BYTES = 1048576;
const MAX_DIM = 1024;
const bytes = statSync(src).size;
if (bytes > MAX_BYTES) console.error(`picture cap: entry.png is ${bytes} bytes, over ${MAX_BYTES}`);

const head = readFileSync(src).subarray(0, 24);
const isPng = head[0] === 0x89 && head[1] === 0x50 && head[2] === 0x4e && head[3] === 0x47;
if (isPng) {
  const width = head.readUInt32BE(16);
  const height = head.readUInt32BE(20);
  if (width > MAX_DIM || height > MAX_DIM) {
    console.error(`picture cap: entry.png is ${width}x${height}, over ${MAX_DIM}x${MAX_DIM}`);
  }
} else if (!(head[0] === 0xff && head[1] === 0xd8)) {
  console.error('picture: entry.png is neither PNG nor JPEG');
}
