// Entry program for the 4 December 2026 news-image contest.
// The picture lives beside this file as entry.png (drawn by draw_news.py);
// this program copies it to the output directory and warns on stderr if
// the file would fall outside the contest's picture limits.

import { copyFileSync, statSync, readFileSync } from 'node:fs';
import { join } from 'node:path';

const here = new URL('./entry.png', import.meta.url);
const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? '/output';
copyFileSync(here, join(outDir, 'entry.png'));

const size = statSync(here).size;
const head = readFileSync(here).subarray(0, 24);
const isPng = head.length >= 24 && head[0] === 0x89 && head[1] === 0x50;
if (!isPng) {
  console.error('entry.png is not a PNG');
} else {
  const width = head.readUInt32BE(16);
  const height = head.readUInt32BE(20);
  if (size > 1048576) console.error(`entry.png is ${size} bytes, over the 1 MiB cap`);
  if (width > 1024 || height > 1024) console.error(`entry.png is ${width}x${height}, over 1024x1024`);
  console.error(`entry.png: ${size} bytes, ${width}x${height} pixels`);
}
