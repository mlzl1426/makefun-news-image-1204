// Entry program for the 4 December 2026 news-image contest.
// The picture lives beside this file as entry.png; the program copies it
// to the output directory (MAKEFUN_OUTPUT_DIR locally, /output in the
// grader) and warns on stderr if the picture breaks the gate limits:
// a whole PNG or JPEG, at most 1024x1024 pixels and 1 MiB.

import { copyFileSync, readFileSync, statSync } from 'node:fs';
import { join } from 'node:path';

const here = new URL('./entry.png', import.meta.url);
const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? '/output';
copyFileSync(here, join(outDir, 'entry.png'));

const bytes = statSync(here).size;
const head = readFileSync(here).subarray(0, 32);
const isPng = head.length >= 24 && head[0] === 0x89 && head[1] === 0x50;
const isJpeg = head.length >= 3 && head[0] === 0xff && head[1] === 0xd8;

if (bytes > 1048576) {
  console.error(`entry.png is ${bytes} bytes, over the 1048576-byte cap`);
}
if (isPng) {
  const width = head.readUInt32BE(16);
  const height = head.readUInt32BE(20);
  if (width > 1024 || height > 1024) {
    console.error(`entry.png is ${width}x${height}, over the 1024x1024 cap`);
  }
} else if (!isJpeg) {
  console.error('entry.png is neither a PNG nor a JPEG');
}
