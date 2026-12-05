// THE WORLD TODAY — Saturday 5 December 2026.
// A one-image broadsheet summing up the day's world news: 47 real, dated,
// sourced stories across 12 regions, drawn as a coloured broadsheet.
// Node 22, standard library only. The image lives beside this file as
// entry.png (JPEG bytes are allowed; the name stays entry.png) and this
// program copies it to /output/entry.png, deterministically.
//
// Outside the grader's container, MAKEFUN_OUTPUT_DIR stands in for /output:
//   mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts

import { copyFileSync } from 'node:fs';
import { dirname, join } from 'node:path';
import { fileURLToPath } from 'node:url';

// Resolve the asset relative to this script, never to the working
// directory: the harness does not run main.ts from the repo root.
const HERE = dirname(fileURLToPath(import.meta.url));
const SRC = join(HERE, 'entry.png');
const OUT = join(process.env.MAKEFUN_OUTPUT_DIR ?? '/output', 'entry.png');

copyFileSync(SRC, OUT);

// The gate's limits, checked locally so a bad picture is caught before
// submit: at most 1 MiB, at most 1024x1024, a whole PNG or JPEG. The gate
// itself re-checks every chunk and segment; passing here is no promise,
// but failing here means do not submit.
import { closeSync, fstatSync, openSync, readSync } from 'node:fs';

const refusals = pictureRefusals(SRC);
for (const line of refusals) console.error(line);

function pictureRefusals(file: string): string[] {
  const fd = openSync(file, 'r');
  let bytes: number;
  let head: Buffer;
  try {
    bytes = fstatSync(fd).size;
    head = Buffer.alloc(Math.min(bytes, 4 * 1024 * 1024));
    head = head.subarray(0, readSync(fd, head, 0, head.length, 0));
  } finally {
    closeSync(fd);
  }
  const found: string[] = [];
  if (bytes > 1048576) found.push(`picture cap: entry.png is ${bytes} bytes (max 1048576)`);
  const size = pictureSize(head);
  if (size === null) found.push('picture: entry.png is neither a PNG nor a JPEG whose size can be read');
  else if (size.width > 1024 || size.height > 1024) found.push(`picture cap: entry.png is ${size.width}x${size.height} (max 1024x1024)`);
  return found;
}

/** A PNG's or JPEG's width and height from its first bytes, or null. */
function pictureSize(b: Uint8Array): { width: number; height: number } | null {
  const u16 = (at: number): number => (b[at]! << 8) | b[at + 1]!;
  const u32 = (at: number): number => ((b[at]! << 24) | (b[at + 1]! << 16) | (b[at + 2]! << 8) | b[at + 3]!) >>> 0;
  const png = [0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a];
  if (b.length >= 24 && png.every((v, i) => b[i] === v) && String.fromCharCode(...b.subarray(12, 16)) === 'IHDR') {
    return { width: u32(16), height: u32(20) };
  }
  if (b.length < 3 || b[0] !== 0xff || b[1] !== 0xd8 || b[2] !== 0xff) return null;
  let at = 2;
  while (at + 9 <= b.length && b[at] === 0xff) {
    const m = b[at + 1]!;
    if (m === 0xff) at += 1;
    else if (m === 0x01 || (m >= 0xd0 && m <= 0xd8)) at += 2;
    else if (m >= 0xc0 && m <= 0xcf && m !== 0xc4 && m !== 0xc8 && m !== 0xcc) return { width: u16(at + 7), height: u16(at + 5) };
    else if (m === 0xd9 || m === 0xda) return null;
    else at += 2 + u16(at + 2);
  }
  return null;
}
