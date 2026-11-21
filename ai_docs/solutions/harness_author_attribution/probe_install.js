#!/usr/bin/env node
// F-103 probe: does each distribution's install step show who made the skill?
// Runs every scripts/postinstall.js in a throwaway home and looks for the author's
// name in its stdout. Exit 0 when all four show it, 1 otherwise.
// Baseline (2026-11-20, before F-103): all four MISSING -> red.
// Run from the repository root: node ai_docs/solutions/harness_author_attribution/probe_install.js
'use strict';
const fs = require('fs');
const os = require('os');
const path = require('path');
const { execFileSync } = require('child_process');

const ROOT = path.resolve(__dirname, '..', '..', '..');
const PACKAGES = ['.', 'distributions/kb-agentic-skill',
  'distributions/mkt-agentic-sdlc', 'distributions/course-creator'];
const NEEDLE = 'created by Antonio Pinto';

let missing = 0;
for (const rel of PACKAGES) {
  const home = fs.mkdtempSync(path.join(os.tmpdir(), 'f103-'));
  const env = { ...process.env, HOME: home, USERPROFILE: home,
    CLAUDE_CONFIG_DIR: path.join(home, '.claude'), AGENTIC_SDLC_KB_ROOT: path.join(home, 'kbroot') };
  for (const k of ['GEMINI_HOME', 'CODEX_HOME', 'ANTIGRAVITY_HOME']) delete env[k];
  let out = '';
  try {
    out = execFileSync(process.execPath, [path.join(ROOT, rel, 'scripts', 'postinstall.js')],
      { env, stdio: 'pipe', encoding: 'utf8' });
  } catch (e) { out = String(e.stdout || ''); }
  finally { fs.rmSync(home, { recursive: true, force: true }); }
  const ok = out.includes(NEEDLE);
  if (!ok) missing += 1;
  console.log(`${ok ? 'SHOWN  ' : 'MISSING'} ${rel}`);
}
process.exit(missing ? 1 : 0);
