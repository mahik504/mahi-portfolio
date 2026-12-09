#!/usr/bin/env node
/**
 * Colour token & legacy reference leak audit.
 * Scans CSS, JS, HTML, and SVG files in src/ and root HTML entries once created
 * to confirm zero leaked reference blue (#1a52d4) or un-tokenised colour literals.
 */

import fs from 'node:fs/promises';
import path from 'node:path';

const LEGACY_RE = /1a52d4|153fb0|4a7ae8|1a2744|c8001e|26,\s*82,\s*212|74,\s*122,\s*232|200,\s*0,\s*30|elaine/i;
const LITERAL_RE = /#[0-9a-fA-F]{3,8}\b|rgba?\(/g;

async function collectFiles(dir) {
  let out = [];
  let entries = [];
  try {
    entries = await fs.readdir(dir, { withFileTypes: true });
  } catch {
    return out;
  }
  for (const e of entries) {
    if (['node_modules', 'dist', 'reference', '.git', '.venv', 'agent-docs', 'mahi-docs', 'portfolio-inputs'].includes(e.name)) continue;
    const p = path.join(dir, e.name);
    if (e.isDirectory()) out.push(...(await collectFiles(p)));
    else if (/\.(css|js|mjs|html|svg)$/i.test(e.name)) out.push(p);
  }
  return out;
}

const files = await collectFiles(process.cwd());
let legacyHits = 0;
let literalHits = 0;

for (const file of files) {
  const rel = path.relative(process.cwd(), file).replace(/\\/g, '/');
  if (rel.startsWith('scripts/')) continue;
  const text = await fs.readFile(file, 'utf8');
  const lines = text.split(/\r?\n/);
  lines.forEach((line, idx) => {
    if (LEGACY_RE.test(line)) {
      console.error(`[LEGACY/REFERENCE HIT] ${rel}:${idx + 1}: ${line.trim()}`);
      legacyHits++;
    }
    if (rel !== 'src/css/tokens.css' && LITERAL_RE.test(line)) {
      console.warn(`[COLOUR LITERAL] ${rel}:${idx + 1}: ${line.trim()}`);
      literalHits++;
    }
  });
}

console.log(`Audit complete across ${files.length} file(s): ${legacyHits} legacy/reference hits, ${literalHits} non-token colour literals.`);
if (legacyHits > 0) process.exit(1);
