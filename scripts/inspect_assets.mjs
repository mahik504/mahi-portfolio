#!/usr/bin/env node
/**
 * Inspect dimensions, format, channels/alpha, and file size of all media under
 * portfolio-inputs/ and public/ (once created), and optionally generate a
 * contact sheet preview via sharp.
 *
 * Usage:
 *   node scripts/inspect_assets.mjs [dir]
 */

import fs from 'node:fs/promises';
import path from 'node:path';
import sharp from 'sharp';

const TARGET_DIR = path.resolve(process.argv[2] || 'portfolio-inputs');
const EXTS = new Set(['.png', '.webp', '.jpg', '.jpeg', '.gif', '.avif', '.svg']);

async function walk(dir) {
  let entries;
  try {
    entries = await fs.readdir(dir, { withFileTypes: true });
  } catch {
    return [];
  }
  const files = [];
  for (const entry of entries) {
    const full = path.join(dir, entry.name);
    if (entry.isDirectory()) {
      files.push(...(await walk(full)));
    } else if (EXTS.has(path.extname(entry.name).toLowerCase())) {
      files.push(full);
    }
  }
  return files;
}

const files = await walk(TARGET_DIR);
if (!files.length) {
  console.log(`No image files found in ${TARGET_DIR}`);
  process.exit(0);
}

for (const file of files.sort()) {
  const rel = path.relative(process.cwd(), file);
  const stat = await fs.stat(file);
  const ext = path.extname(file).toLowerCase();
  if (ext === '.svg') {
    console.log(`${rel.padEnd(72)} | SVG          | ${String(stat.size).padStart(9)} B`);
    continue;
  }
  try {
    const meta = await sharp(file).metadata();
    const dims = `${meta.width ?? '?'}x${meta.height ?? '?'}`;
    const alpha = meta.hasAlpha ? 'alpha' : 'opaque';
    console.log(`${rel.padEnd(72)} | ${dims.padEnd(12)} | ${alpha.padEnd(6)} | ${String(stat.size).padStart(9)} B`);
  } catch (err) {
    console.log(`${rel.padEnd(72)} | ERROR: ${err.message}`);
  }
}
