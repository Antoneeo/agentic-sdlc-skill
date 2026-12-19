#!/usr/bin/env node
// Dev-only Node test battery for the CLIENTS registry (lib.js) and the
// install/uninstall lifecycle (postinstall.js / preuninstall.js).
//
// NOT shipped: this file is deliberately absent from package.json `files`
// (same precedent as the Python test_*.py batteries). Run it with:
//   node scripts/test_clients.js
//
// It guards the Antigravity 2.0 client unit against the P-TM threats:
//   T1 shared-home double-install, T2 wrong-path uninstall,
//   T3 detection false-pos/neg, T7 regression of the existing three clients.
//
// `lib.js` resolves each client's `home` from process.env / os.homedir() at
// module-load time, so the pure-function cases stub the env and re-require a
// fresh module instance; the install/uninstall round-trip runs postinstall and
// preuninstall as child processes with a stubbed HOME so the real filesystem
// side effects land inside a throwaway temp dir.

const { test } = require('node:test');
const assert = require('node:assert');
const fs = require('fs');
const os = require('os');
const path = require('path');
const { execFileSync } = require('child_process');

const LIB_PATH = require.resolve('./lib');
// Distribution-specific expectations are DERIVED, never written here: three
// distributions share this file, and a literal is how a copy-fork starts asserting
// its sibling's identity instead of its own.
const SKILL_SOURCE = require('./lib').SKILL_SOURCE;
const { INSTALLED_SKILL_NAME, SELF_LENS } = require('./lib');
const EXPECTED_DEFAULT_DOMAIN = (() => {
  const tpl = require('fs').readFileSync(require('path').join(SKILL_SOURCE, 'templates.md'), 'utf8');
  const m = tpl.match(/^default_domain:\s*(\S+)/m);
  if (!m) throw new Error('templates.md seeds no default_domain: the README template is incomplete');
  return m[1];
})();
// The docs root this distribution seeds, and the validator entry point it ships:
// both differ per distribution (mkt seeds mkt_docs and ships mkt_check.py), so a
// shared test must read them rather than name one distribution's answer.
const DOCS_DIR = (() => {
  const init = require('fs').readFileSync(require('path').join(__dirname, 'init.js'), 'utf8');
  const m = init.match(/'(\w*_?docs)\/README\.md'/);
  return m ? m[1] : 'ai_docs';
})();
const ENTRY_POINT_FILE = (() => {
  const dir = require('path').join(SKILL_SOURCE, 'scripts');
  for (const n of ['sdlc_check.py', 'mkt_check.py']) {
    if (require('fs').existsSync(require('path').join(dir, n))) return n;
  }
  throw new Error('no validator entry point in ' + dir);
})();
const A_SIBLING = (() => {
  // Derived from the shared routing.md table via lib, NOT from a literal in init.js:
  // reading the value under test out of the file under test is how a wrong lens word
  // stayed untestable.
  const names = Object.keys(require('./lib').SIBLING_LENSES);
  if (!names.length) throw new Error('the lens table names no sibling for this distribution');
  return names[0];
})();
const POSTINSTALL = path.join(__dirname, 'postinstall.js');
const PREUNINSTALL = path.join(__dirname, 'preuninstall.js');
const INIT = path.join(__dirname, 'init.js');

// --- TS11 helpers: run init.js in a throwaway project dir with a stubbed home.
// `siblingDirs` are created under <home>/.claude/skills/ so the sibling-lens probe
// sees exactly what the test intends, independent of what is installed for real.
function runInit(projectDir, { siblingDirs = [] } = {}) {
  const home = fs.mkdtempSync(path.join(os.tmpdir(), 'sdlc-init-home-'));
  const claudeHome = path.join(home, '.claude');
  fs.mkdirSync(path.join(claudeHome, 'skills'), { recursive: true });
  for (const d of siblingDirs) fs.mkdirSync(path.join(claudeHome, 'skills', d), { recursive: true });
  const env = { ...process.env, HOME: home, USERPROFILE: home, CLAUDE_CONFIG_DIR: claudeHome };
  delete env.GEMINI_HOME;
  delete env.CODEX_HOME;
  delete env.ANTIGRAVITY_HOME;
  try {
    execFileSync(process.execPath, [INIT], { cwd: projectDir, env, stdio: 'ignore' });
  } finally {
    fs.rmSync(home, { recursive: true, force: true });
  }
}

// --- TS11: init seeds default_domain once, stays create-only, sibling path additive ---
test('TS11 init seeds default_domain in the docs root README and never overwrites it', () => {
  const proj = fs.mkdtempSync(path.join(os.tmpdir(), 'sdlc-init-proj-'));
  try {
    runInit(proj);
    const readme = path.join(proj, DOCS_DIR, 'README.md');
    const first = fs.readFileSync(readme, 'utf8');
    assert.match(first, new RegExp('^---\r?\ndefault_domain: ' + EXPECTED_DEFAULT_DOMAIN + '\r?\n---'),
      `README frontmatter must open with default_domain: ${EXPECTED_DEFAULT_DOMAIN}`);

    // A project that edited its own default must survive a second init (create-only).
    fs.writeFileSync(readme, first.replace(`default_domain: ${EXPECTED_DEFAULT_DOMAIN}`,
      'default_domain: edited-by-hand'), 'utf8');
    runInit(proj);
    assert.match(fs.readFileSync(readme, 'utf8'), /default_domain: edited-by-hand/,
      'a second init must not overwrite an existing README (T1: create-only)');
  } finally {
    fs.rmSync(proj, { recursive: true, force: true });
  }
});

test('TS11 no sibling lens installed: no multi-lens note is written', () => {
  const proj = fs.mkdtempSync(path.join(os.tmpdir(), 'sdlc-init-solo-'));
  try {
    runInit(proj);
    assert.ok(!fs.existsSync(path.join(proj, 'AGENTIC_MULTI_LENS.md')),
      'single-lens install must cost nothing: no note, no ceremony');
  } finally {
    fs.rmSync(proj, { recursive: true, force: true });
  }
});

test('TS11 sibling lens installed: the note is additive and the protocol pointer is untouched', () => {
  const proj = fs.mkdtempSync(path.join(os.tmpdir(), 'sdlc-init-multi-'));
  try {
    // A protocol pointer written by the OTHER lens's init, carrying its own ladder.
    const sentinel = '# Written by the knowledge lens — do not touch\n';
    fs.writeFileSync(path.join(proj, 'CLAUDE.md'), sentinel, 'utf8');

    runInit(proj, { siblingDirs: [A_SIBLING] });

    assert.strictEqual(fs.readFileSync(path.join(proj, 'CLAUDE.md'), 'utf8'), sentinel,
      'init must never overwrite a user/sibling-authored protocol pointer (T1)');
    const note = fs.readFileSync(path.join(proj, 'AGENTIC_MULTI_LENS.md'), 'utf8');
    assert.match(note, new RegExp(A_SIBLING), 'the note names the detected sibling');
    assert.match(note, /routing\.md/, 'the note points at the domain router');
    assert.match(note, /memory\.md/, 'the integration note points to shared memory');
    // The note must name THIS lens. The self row used to be the literal
    // "`agentic-sdlc` — the **code** lens", copied verbatim into every distribution:
    // kb and mkt announced themselves as their sibling and never named themselves,
    // and this test passed because it only ever checked the DETECTED sibling.
    // (Found by the cold-agent field test, 2026-08-02.)
    const LENS_ROW = /^- `([a-z0-9-]+)` — the \*\*([a-z]+)\*\* lens$/;
    const rows = note.split(/\r?\n/).map((l) => l.match(LENS_ROW)).filter(Boolean);
    assert.ok(rows.some((m) => m[1] === INSTALLED_SKILL_NAME && m[2] === SELF_LENS),
      `the note must name THIS lens (\`${INSTALLED_SKILL_NAME}\` — the **${SELF_LENS}** lens); it listed: ` +
      rows.map((m) => `${m[1]}/${m[2]}`).join(', '));
    assert.strictEqual(new Set(rows.map((m) => m[1])).size, rows.length,
      'no lens may be listed twice in the note');
  } finally {
    fs.rmSync(proj, { recursive: true, force: true });
  }
});

// Load a fresh copy of lib.js under a given env override. lib.js reads env +
// os.homedir() at require time, so we clear the require cache and (optionally)
// stub os.homedir()/env for the duration of the load.
function freshLib(env = {}) {
  const savedEnv = {};
  const managedKeys = ['CLAUDE_CONFIG_DIR', 'GEMINI_HOME', 'CODEX_HOME', 'ANTIGRAVITY_HOME', 'HOME', 'USERPROFILE'];
  for (const k of managedKeys) {
    savedEnv[k] = process.env[k];
    if (k in env) {
      if (env[k] === undefined) delete process.env[k];
      else process.env[k] = env[k];
    } else {
      // Clear per-client overrides by default so the home resolves to homedir().
      delete process.env[k];
    }
  }
  const savedHomedir = os.homedir;
  if (env.__homedir) os.homedir = () => env.__homedir;
  delete require.cache[LIB_PATH];
  let lib;
  try {
    lib = require('./lib');
  } finally {
    os.homedir = savedHomedir;
    for (const k of managedKeys) {
      if (savedEnv[k] === undefined) delete process.env[k];
      else process.env[k] = savedEnv[k];
    }
    delete require.cache[LIB_PATH];
  }
  return lib;
}

function clientByKey(lib, key) {
  const c = lib.CLIENTS.find((x) => x.key === key);
  assert.ok(c, `CLIENTS must contain a '${key}' entry`);
  return c;
}

// --- T4/TS7 (file-list half): what the package actually ships ---------------
// Run in EVERY phase that edits `files[]`, not only at release: an unlisted
// support file reaches no consumer, and a listed-but-absent one breaks the pack.
test('TS7 package files[] lists exactly the shipped skill files, and they all exist', () => {
  const pkgRoot = path.resolve(__dirname, '..');
  const pkg = JSON.parse(fs.readFileSync(path.join(pkgRoot, 'package.json'), 'utf8'));
  for (const rel of pkg.files) {
    assert.ok(fs.existsSync(path.join(pkgRoot, rel)), `files[] lists a missing path: ${rel}`);
  }
  // The validator ships as two files since the multi-domain core: shipping the
  // entry point without the core would fail at import on every consumer.
  const skillDir = path.relative(pkgRoot, require('./lib').SKILL_SOURCE).split(path.sep).join('/');
  for (const rel of [`${skillDir}/scripts/${ENTRY_POINT_FILE}`,
                     `${skillDir}/scripts/sdlc_core.py`,
                     `${skillDir}/scripts/knowledge.py`,
                     `${skillDir}/memory.md`,
                     `${skillDir}/routing.md`]) {
    assert.ok(pkg.files.includes(rel), `files[] must list ${rel}`);
  }
  // Dev-only assets must never reach a consumer.
  for (const rel of pkg.files) {
    assert.ok(!/scripts\/test_|\/evals\/|\/fixtures\//.test(rel),
      `files[] must not ship dev-only assets: ${rel}`);
  }
});

// --- T7: existing three clients unchanged (skill-target byte-equal) ---------
test('T7 skillTarget unchanged for claude/gemini/codex (default skills subdir)', () => {
  const fakeHome = path.join(os.tmpdir(), 'agy-test-home-fixed');
  const lib = freshLib({ __homedir: fakeHome });
  assert.strictEqual(
    lib.skillTarget(clientByKey(lib, 'claude')),
    path.join(fakeHome, '.claude', 'skills', lib.INSTALLED_SKILL_NAME),
  );
  assert.strictEqual(
    lib.skillTarget(clientByKey(lib, 'gemini')),
    path.join(fakeHome, '.gemini', 'skills', lib.INSTALLED_SKILL_NAME),
  );
  assert.strictEqual(
    lib.skillTarget(clientByKey(lib, 'codex')),
    path.join(fakeHome, '.codex', 'skills', lib.INSTALLED_SKILL_NAME),
  );
});

test('T7 existing three clients declare no skillsSubdir and no homeMarker', () => {
  const lib = freshLib({ __homedir: path.join(os.tmpdir(), 'agy-test-home-fixed') });
  for (const key of ['claude', 'gemini', 'codex']) {
    const c = clientByKey(lib, key);
    assert.strictEqual(c.skillsSubdir, undefined, `${key} must not set skillsSubdir`);
    assert.strictEqual(c.homeMarker, undefined, `${key} must not set homeMarker`);
  }
});

// --- T2: Antigravity skill-target under ~/.gemini/config/skills -------------
test('T2 skillTarget(antigravity) === ~/.gemini/config/skills/agentic-sdlc', () => {
  const fakeHome = path.join(os.tmpdir(), 'agy-test-home-fixed');
  const lib = freshLib({ __homedir: fakeHome });
  const anti = clientByKey(lib, 'antigravity');
  assert.strictEqual(anti.label, 'Google Antigravity');
  assert.strictEqual(anti.skillsSubdir, 'config/skills');
  assert.strictEqual(
    lib.skillTarget(anti),
    path.join(fakeHome, '.gemini', 'config', 'skills', lib.INSTALLED_SKILL_NAME),
  );
  // Distinct from the legacy gemini target (T2: no path overlap).
  assert.notStrictEqual(
    lib.skillTarget(anti),
    lib.skillTarget(clientByKey(lib, 'gemini')),
  );
});

// --- T1 (CRITICAL): bare ~/.gemini detects gemini but NOT antigravity -------
test('T1 bare ~/.gemini present: gemini TRUE, antigravity FALSE', () => {
  const tmp = fs.mkdtempSync(path.join(os.tmpdir(), 'agy-t1-'));
  try {
    fs.mkdirSync(path.join(tmp, '.gemini'), { recursive: true }); // bare home only
    // Make sure no env override leaks in and skews the fs-probe assertions.
    assert.ok(!process.env.GEMINI_HOME && !process.env.ANTIGRAVITY_HOME,
      'test env must not carry GEMINI_HOME/ANTIGRAVITY_HOME');
    const lib = freshLib({ __homedir: tmp });
    const gemini = clientByKey(lib, 'gemini');
    const anti = clientByKey(lib, 'antigravity');

    // The load-bearing collision guard, asserted UNCONDITIONALLY (never skipped):
    // the two entries diverge on the fs-existence probe. Bare ~/.gemini exists
    // (gemini's probe), but antigravity's homeMarker (~/.gemini/config/skills)
    // does NOT — so the mere existence of ~/.gemini can never install Antigravity.
    assert.ok(fs.existsSync(gemini.home), 'gemini probes bare ~/.gemini (exists)');
    assert.strictEqual(gemini.homeMarker, undefined, 'gemini has no homeMarker (probes bare home)');
    assert.ok(!fs.existsSync(anti.homeMarker),
      'antigravity homeMarker ~/.gemini/config/skills must NOT exist on bare ~/.gemini (T1)');

    // Full clientDetected() results. The cmd branch (`gemini`/`agy` on PATH) is
    // environment-dependent, so we assert the *bug case* directly: with cmd and
    // env absent, gemini must be TRUE (bare home) and antigravity FALSE (marker
    // absent). If a real binary is installed we skip only that binary's row, but
    // the fs-probe divergence above has already proven the collision is closed.
    if (!lib.commandExists(gemini.cmd)) {
      assert.strictEqual(lib.clientDetected(gemini), true, 'gemini detected on bare ~/.gemini');
    }
    if (!lib.commandExists(anti.cmd)) {
      assert.strictEqual(
        lib.clientDetected(anti), false,
        'antigravity must NOT detect on bare ~/.gemini (no config/skills, no env, no CLI)',
      );
    }
  } finally {
    fs.rmSync(tmp, { recursive: true, force: true });
  }
});

// --- T3: antigravity detection matrix (marker OR env OR cmd) -----------------
test('T3 antigravity detected when ~/.gemini/config/skills exists', () => {
  const tmp = fs.mkdtempSync(path.join(os.tmpdir(), 'agy-t3a-'));
  try {
    fs.mkdirSync(path.join(tmp, '.gemini', 'config', 'skills'), { recursive: true });
    const lib = freshLib({ __homedir: tmp });
    assert.strictEqual(lib.clientDetected(clientByKey(lib, 'antigravity')), true);
  } finally {
    fs.rmSync(tmp, { recursive: true, force: true });
  }
});

test('T3 antigravity detected when ANTIGRAVITY_HOME is set', () => {
  const tmp = fs.mkdtempSync(path.join(os.tmpdir(), 'agy-t3b-'));
  const savedEnv = process.env.ANTIGRAVITY_HOME;
  try {
    // Case 1: ANTIGRAVITY_HOME points at a dir whose config/skills marker exists.
    const antiHome = path.join(tmp, 'custom-antigravity');
    fs.mkdirSync(path.join(antiHome, 'config', 'skills'), { recursive: true });
    const lib = freshLib({ __homedir: tmp, ANTIGRAVITY_HOME: antiHome });
    const anti = clientByKey(lib, 'antigravity');
    assert.strictEqual(anti.home, antiHome, 'ANTIGRAVITY_HOME overrides home (captured at load)');
    // clientDetected reads process.env live, so set it around the call.
    process.env.ANTIGRAVITY_HOME = antiHome;
    assert.strictEqual(lib.clientDetected(anti), true, 'detects via marker + env');

    // Case 2: env-var branch ALONE — point at a dir with no config/skills marker.
    const antiHome2 = path.join(tmp, 'env-only'); // never created on disk
    const lib2 = freshLib({ __homedir: tmp, ANTIGRAVITY_HOME: antiHome2 });
    process.env.ANTIGRAVITY_HOME = antiHome2; // freshLib restored it; re-set for the live call
    const anti2 = clientByKey(lib2, 'antigravity');
    assert.ok(!fs.existsSync(anti2.homeMarker), 'env-only case: marker dir must not exist');
    assert.strictEqual(lib2.clientDetected(anti2), true, 'detects via env-var branch alone');
  } finally {
    if (savedEnv === undefined) delete process.env.ANTIGRAVITY_HOME;
    else process.env.ANTIGRAVITY_HOME = savedEnv;
    fs.rmSync(tmp, { recursive: true, force: true });
  }
});

test('antigravity carries an accurate reload string mentioning agy', () => {
  const lib = freshLib();
  const anti = clientByKey(lib, 'antigravity');
  assert.strictEqual(anti.cmd, 'agy');
  assert.strictEqual(anti.envVar, 'ANTIGRAVITY_HOME');
  assert.match(anti.reload, /agy/);
  // Must not be a copy of the gemini reload string (T8).
  assert.notStrictEqual(anti.reload, clientByKey(lib, 'gemini').reload);
});

// --- T2/T7: install -> uninstall round-trip in a stubbed HOME ---------------
// postinstall / preuninstall are run as child processes so their real fs side
// effects land under a throwaway temp HOME. We force detection of exactly the
// two colliding clients (gemini + antigravity) by creating both target markers.
test('T2/T7 install then uninstall: antigravity + gemini targets round-trip cleanly', () => {
  const tmpHome = fs.mkdtempSync(path.join(os.tmpdir(), 'agy-roundtrip-'));
  try {
    // Seed both markers so BOTH clients detect (env-independent):
    //  - bare ~/.gemini            -> gemini detects
    //  - ~/.gemini/config/skills   -> antigravity detects (homeMarker)
    fs.mkdirSync(path.join(tmpHome, '.gemini', 'config', 'skills'), { recursive: true });

    const childEnv = {
      ...process.env,
      HOME: tmpHome,
      USERPROFILE: tmpHome,
    };
    // Ensure no stray per-client overrides leak from the parent env.
    delete childEnv.CLAUDE_CONFIG_DIR;
    delete childEnv.GEMINI_HOME;
    delete childEnv.CODEX_HOME;
    delete childEnv.ANTIGRAVITY_HOME;

    const geminiTarget = path.join(tmpHome, '.gemini', 'skills', freshLib().INSTALLED_SKILL_NAME);
    const antiTarget = path.join(tmpHome, '.gemini', 'config', 'skills', freshLib().INSTALLED_SKILL_NAME);

    execFileSync(process.execPath, [POSTINSTALL], { env: childEnv, stdio: 'ignore' });

    assert.ok(fs.existsSync(path.join(antiTarget, 'SKILL.md')), 'antigravity target populated');
    assert.ok(fs.existsSync(path.join(geminiTarget, 'SKILL.md')), 'gemini target populated');
    // The two copies are distinct directories (T2: no overlap/aliasing).
    assert.notStrictEqual(antiTarget, geminiTarget);

    execFileSync(process.execPath, [PREUNINSTALL], { env: childEnv, stdio: 'ignore' });

    assert.ok(!fs.existsSync(antiTarget), 'antigravity target removed by preuninstall');
    assert.ok(!fs.existsSync(geminiTarget), 'gemini target removed by preuninstall');
  } finally {
    fs.rmSync(tmpHome, { recursive: true, force: true });
  }
});


// --- F-036: init wires the SessionStart orientation hook -------------------
// The unit exists because ENFORCEMENT.md §4 said "wire it on every project" and
// nothing did. Round 2 of these cases comes from an adversarial review that
// found the first round asserting too little: the cases marked (R2) each pin a
// defect that shipped past round 1.

const { wireOrientHook, orientHookCommand } = require('./lib');

function fakeSkill(home) {
  const dir = path.join(home, 'skills', INSTALLED_SKILL_NAME, 'scripts');
  fs.mkdirSync(dir, { recursive: true });
  fs.writeFileSync(path.join(dir, ENTRY_POINT_FILE), '# stub\n', 'utf8');
  return dir;
}

function sandbox(fn) {
  const tmp = fs.mkdtempSync(path.join(os.tmpdir(), 'f036-'));
  const cwd = path.join(tmp, 'project');
  const home = path.join(tmp, 'home');
  fs.mkdirSync(cwd, { recursive: true });
  fakeSkill(home);
  try {
    return fn({ tmp, cwd, client: { key: 'claude', home }, python: 'python' });
  } finally {
    fs.rmSync(tmp, { recursive: true, force: true });
  }
}

const readJson = (p) => JSON.parse(fs.readFileSync(p, 'utf8'));
const localSettings = (cwd) => path.join(cwd, '.claude', 'settings.local.json');
const sharedSettings = (cwd) => path.join(cwd, '.claude', 'settings.json');
const writeSettings = (p, obj) => {
  fs.mkdirSync(path.dirname(p), { recursive: true });
  fs.writeFileSync(p, typeof obj === 'string' ? obj : JSON.stringify(obj, null, 2), 'utf8');
};
const orientCommands = (p) => readJson(p).hooks.SessionStart
  // Mirrors findOrientHook: a hook object may sit directly in the array.
  .flatMap((g) => (Array.isArray(g.hooks) ? g.hooks : [g]).map((h) => h && h.command))
  .filter((c) => c && c.includes(' orient'));
// Vendor a validator the way a skill-authoring repo does.
const vendor = (cwd, dirName) => {
  const d = path.join(cwd, 'skills', dirName || INSTALLED_SKILL_NAME, 'scripts');
  fs.mkdirSync(d, { recursive: true });
  fs.writeFileSync(path.join(d, ENTRY_POINT_FILE), '# stub\n', 'utf8');
};

test('F-036: a fresh project gets a valid hook in the machine-specific file', () => {
  sandbox(({ cwd, client, python }) => {
    const r = wireOrientHook({ cwd, client, python });
    assert.strictEqual(r.code, 'wired');
    assert.strictEqual(r.file, 'settings.local.json');
    assert.ok(!fs.existsSync(sharedSettings(cwd)), 'shared settings untouched');
    const cmd = orientCommands(localSettings(cwd))[0];
    // (R2) the old test accepted `python "sdlc_check.py" orient`: assert the
    // command names the file we just proved exists, absolutely.
    const quoted = cmd.split('"')[1];
    assert.ok(path.isAbsolute(quoted), 'non-vendored command must be absolute');
    assert.ok(fs.existsSync(quoted), 'the command names a validator that exists');
  });
});

test('F-036: a vendored validator gets a portable command in the SHARED file', () => {
  sandbox(({ cwd, client, python }) => {
    vendor(cwd);
    const r = wireOrientHook({ cwd, client, python });
    assert.strictEqual(r.code, 'wired');
    assert.strictEqual(r.file, 'settings.json');
    const quoted = orientCommands(sharedSettings(cwd))[0].split('"')[1];
    assert.ok(!path.isAbsolute(quoted), 'repo-relative, so it survives a clone');
    assert.ok(fs.existsSync(path.join(cwd, quoted)), 'and it resolves from the repo root');
  });
});

test('F-036 (R2): this lens wins over a sibling vendored beside it', () => {
  sandbox(({ cwd, client, python }) => {
    vendor(cwd, 'aaa-someone-elses-skill');   // sorts first in readdir order
    vendor(cwd);
    const r = wireOrientHook({ cwd, client, python });
    assert.ok(r.command.includes(INSTALLED_SKILL_NAME),
      'readdir order must not decide which lens we orient: ' + r.command);
  });
});

test('F-036 (R2): the ENFORCEMENT §2 tools/ layout counts as vendored', () => {
  sandbox(({ cwd, client, python }) => {
    fs.mkdirSync(path.join(cwd, 'tools'), { recursive: true });
    fs.writeFileSync(path.join(cwd, 'tools', ENTRY_POINT_FILE), '# stub\n', 'utf8');
    const r = wireOrientHook({ cwd, client, python });
    assert.strictEqual(r.file, 'settings.json', 'a repo that followed §2 is vendored');
  });
});

test('F-036 (R2): a shell-metacharacter directory name never reaches a command', () => {
  sandbox(({ cwd, client, python }) => {
    // The name is repo-controlled and the command is shell-executed.
    vendor(cwd, '$(echo pwned)');
    const r = wireOrientHook({ cwd, client, python });
    assert.ok(!/[$`]/.test(r.command || ''),
      'injection reached the command: ' + r.command);
    // It must fall back to the absolute branch, not refuse everything.
    assert.strictEqual(r.code, 'wired');
    assert.strictEqual(r.file, 'settings.local.json');
  });
});

test('F-036: unrelated keys and foreign hooks survive the merge (T1)', () => {
  sandbox(({ cwd, client, python }) => {
    writeSettings(localSettings(cwd), {
      permissions: { allow: ['Bash(git status)'] },
      env: { FOO: 'bar' },
      hooks: { SessionStart: [{ hooks: [{ type: 'command', command: 'echo mine' }] }] },
    });
    assert.strictEqual(wireOrientHook({ cwd, client, python }).code, 'wired');
    const s = readJson(localSettings(cwd));
    assert.deepStrictEqual(s.permissions, { allow: ['Bash(git status)'] });
    assert.deepStrictEqual(s.env, { FOO: 'bar' });
    const all = s.hooks.SessionStart.flatMap((g) => g.hooks.map((h) => h.command));
    assert.ok(all.includes('echo mine'), "the user's own hook is still there");
    assert.strictEqual(orientCommands(localSettings(cwd)).length, 1);
  });
});

test('F-036 (R2): an unrecognised hooks shape is NEVER rewritten', () => {
  // Round 1 replaced these with {} and reported success: silent data loss.
  for (const shape of [
    { hooks: { SessionStart: { hooks: [{ type: 'command', command: 'echo MINE' }] } } },
    { hooks: { SessionStart: 'echo MINE' } },
    { hooks: ['echo MINE'] },
  ]) {
    sandbox(({ cwd, client, python }) => {
      writeSettings(localSettings(cwd), shape);
      const before = fs.readFileSync(localSettings(cwd), 'utf8');
      const r = wireOrientHook({ cwd, client, python });
      assert.strictEqual(r.code, 'malformed', JSON.stringify(shape));
      assert.strictEqual(fs.readFileSync(localSettings(cwd), 'utf8'), before,
        'a shape we do not understand is not a shape we may replace');
    });
  }
});

test('F-036: running twice adds exactly one hook (T2)', () => {
  sandbox(({ cwd, client, python }) => {
    assert.strictEqual(wireOrientHook({ cwd, client, python }).code, 'wired');
    assert.strictEqual(wireOrientHook({ cwd, client, python }).code, 'already');
    assert.strictEqual(orientCommands(localSettings(cwd)).length, 1);
  });
});

test('F-036 (R2): vendoring LATER does not add a second hook in the other file', () => {
  sandbox(({ cwd, client, python }) => {
    assert.strictEqual(wireOrientHook({ cwd, client, python }).code, 'wired');
    vendor(cwd);                       // the team adopts the CI gate
    const r = wireOrientHook({ cwd, client, python });
    assert.strictEqual(r.code, 'already',
      'the hook in the other settings layer must still be seen');
    assert.ok(!fs.existsSync(sharedSettings(cwd)), 'no second hook in the shared file');
  });
});

test('F-036 (R2): a hook placed directly in the array is recognised', () => {
  sandbox(({ cwd, client, python }) => {
    const abs = path.join(client.home, 'skills', INSTALLED_SKILL_NAME, 'scripts', ENTRY_POINT_FILE);
    writeSettings(localSettings(cwd), {
      hooks: { SessionStart: [{ type: 'command', command: 'python "' + abs + '" orient' }] },
    });
    assert.strictEqual(wireOrientHook({ cwd, client, python }).code, 'already');
    assert.strictEqual(orientCommands(localSettings(cwd)).length, 1);
  });
});

test('F-036: a hook that is wired but DEAD is reported, not called done (T2b)', () => {
  sandbox(({ cwd, client, python }) => {
    writeSettings(localSettings(cwd), {
      hooks: { SessionStart: [{ hooks: [{ type: 'command',
        command: 'python "skills/gone-skill/scripts/' + ENTRY_POINT_FILE + '" orient' }] }] },
    });
    const r = wireOrientHook({ cwd, client, python });
    assert.strictEqual(r.code, 'broken');
    assert.ok(r.existing.includes('gone-skill'));
  });
});

test('F-036 (R2): a DEAD hook whose interpreter is quoted is still BROKEN', () => {
  // Round 1 extracted the FIRST quoted token -- the interpreter, which exists --
  // and reported a dead hook as healthy.
  sandbox(({ cwd, client, python }) => {
    // A real interpreter path: it EXISTS but names no validator, which is what
    // made the first-quoted-token rule report a dead hook as healthy.
    const interp = path.join(client.home, 'python.exe');
    fs.writeFileSync(interp, 'stub', 'utf8');
    writeSettings(localSettings(cwd), {
      hooks: { SessionStart: [{ hooks: [{ type: 'command',
        command: '"' + interp + '" "skills/gone/scripts/' + ENTRY_POINT_FILE + '" orient' }] }] },
    });
    assert.strictEqual(wireOrientHook({ cwd, client, python }).code, 'broken');
  });
});

test('F-036 (R2): a WORKING hook with no quotes is not called broken', () => {
  sandbox(({ cwd, client, python }) => {
    vendor(cwd);
    writeSettings(localSettings(cwd), {
      hooks: { SessionStart: [{ hooks: [{ type: 'command',
        command: 'python3 skills/' + INSTALLED_SKILL_NAME + '/scripts/' + ENTRY_POINT_FILE + ' orient' }] }] },
    });
    assert.strictEqual(wireOrientHook({ cwd, client, python }).code, 'already');
  });
});

test('F-036 (R2): a hook naming no known validator is unverifiable, not broken', () => {
  sandbox(({ cwd, client, python }) => {
    writeSettings(localSettings(cwd), {
      hooks: { SessionStart: [{ hooks: [{ type: 'command',
        command: 'my-wrapper.sh ' + ENTRY_POINT_FILE.replace('.py', '') + ' orient' }] }] },
    });
    const r = wireOrientHook({ cwd, client, python });
    assert.ok(['unverifiable', 'wired'].includes(r.code), r.code);
    assert.notStrictEqual(r.code, 'broken', 'never assert breakage we cannot establish');
  });
});

test('F-036: malformed JSON is left byte-identical (T1)', () => {
  sandbox(({ cwd, client, python }) => {
    const junk = '{ "permissions": { /* a comment makes this JSONC */ } }';
    writeSettings(localSettings(cwd), junk);
    const r = wireOrientHook({ cwd, client, python });
    assert.strictEqual(r.code, 'malformed');
    assert.strictEqual(fs.readFileSync(localSettings(cwd), 'utf8'), junk);
  });
});

test('F-036: no Python and no validator both refuse to write (T3)', () => {
  sandbox(({ cwd, client }) => {
    assert.strictEqual(wireOrientHook({ cwd, client, python: null }).code, 'no-python');
    assert.ok(!fs.existsSync(localSettings(cwd)));
  });
  sandbox(({ cwd, python }) => {
    const empty = { key: 'claude', home: path.join(os.tmpdir(), 'f036-no-such-home') };
    assert.strictEqual(wireOrientHook({ cwd, client: empty, python }).code, 'no-validator');
    assert.ok(!fs.existsSync(localSettings(cwd)));
  });
});

test('F-036 (R2): docsLabel reaches the statusMessage', () => {
  sandbox(({ cwd, client, python }) => {
    wireOrientHook({ cwd, client, python, docsLabel: 'mkt_docs' });
    const h = readJson(localSettings(cwd)).hooks.SessionStart[0].hooks[0];
    assert.match(h.statusMessage, /mkt_docs/);
    assert.strictEqual(h.timeout, 10);
  });
});

test('F-036: --hybrid rides on the option', () => {
  sandbox(({ cwd, client, python }) => {
    assert.ok(!wireOrientHook({ cwd, client, python }).command.includes('--hybrid'));
  });
  sandbox(({ cwd, client, python }) => {
    assert.ok(wireOrientHook({ cwd, client, python, hybrid: true }).command.includes('--hybrid'));
  });
});

test('F-036 (R2): orientHookCommand is the single command shape', () => {
  assert.strictEqual(orientHookCommand('python', '/a/b.py', false), 'python "/a/b.py" orient');
  assert.strictEqual(orientHookCommand('py', 'x.py', true), 'py "x.py" orient --hybrid');
});

// --- F-042: global orient hook at install time ------------------------------
// The installer wires the USER-level settings once per machine; removal is a
// standing opt-out (per-target marker); uninstall is surgical and symmetric.

const {
  wireGlobalOrientHook, removeGlobalOrientHooks, detectPython, pathsEqual,
  wireGlobalRemindHook, remindMarkerHas,
} = require('./lib');

function gsandbox(fn) {
  const tmp = fs.mkdtempSync(path.join(os.tmpdir(), 'f042-'));
  const home = path.join(tmp, 'home');
  const kbroot = path.join(tmp, 'kbroot');
  fakeSkill(home);
  const saved = process.env.AGENTIC_SDLC_KB_ROOT;
  process.env.AGENTIC_SDLC_KB_ROOT = kbroot;
  try {
    return fn({ tmp, home, kbroot, client: { key: 'claude', home }, python: 'python' });
  } finally {
    if (saved === undefined) delete process.env.AGENTIC_SDLC_KB_ROOT;
    else process.env.AGENTIC_SDLC_KB_ROOT = saved;
    fs.rmSync(tmp, { recursive: true, force: true });
  }
}
const userSettings = (home) => path.join(home, 'settings.json');
// Tolerant twin of orientCommands: after a surgical removal the pruning may
// legitimately drop `hooks` entirely, and a missing file counts as zero.
const orientCount = (p) => {
  if (!fs.existsSync(p)) return 0;
  const groups = ((readJson(p).hooks || {}).SessionStart) || [];
  return groups
    .flatMap((g) => (Array.isArray(g.hooks) ? g.hooks : [g]).map((h) => h && h.command))
    .filter((c) => c && c.includes(' orient')).length;
};
const markerOf = (kbroot) => path.join(kbroot, 'orient-hook-wired');
const markerLines = (kbroot) => (fs.existsSync(markerOf(kbroot))
  ? fs.readFileSync(markerOf(kbroot), 'utf8').split(/\r?\n/).filter(Boolean) : []);

// --- F-046: the per-turn reminder hook ------------------------------------
const remindCount = (p) => {
  if (!fs.existsSync(p)) return 0;
  const groups = ((readJson(p).hooks || {}).UserPromptSubmit) || [];
  return groups
    .flatMap((g) => (Array.isArray(g.hooks) ? g.hooks : [g]).map((h) => h && h.command))
    .filter((c) => c && c.includes(' remind')).length;
};

test('F-046: fresh machine wires the per-turn hook and records its own marker', () => {
  gsandbox(({ home, kbroot, client, python }) => {
    const r = wireGlobalRemindHook({ client, python });
    assert.strictEqual(r.code, 'wired');
    assert.strictEqual(remindCount(userSettings(home)), 1);
    assert.ok(remindMarkerHas(userSettings(home)), 'the remind marker must be recorded');
    assert.ok(!fs.existsSync(markerOf(kbroot)),
      'the ORIENT marker must not be touched: they are separate opt-outs');
  });
});

test('F-046 REGRESSION: an existing orient install still gets the per-turn hook', () => {
  // The 1.32.0 defect, exactly: the orient marker (present on every machine that
  // ever installed the skill) was read as "the user opted out of remind", so the
  // hook wired NOWHERE. Reproduced here before the fix; green after it.
  gsandbox(({ home, kbroot, client, python }) => {
    const first = wireGlobalOrientHook({ client, python });
    assert.strictEqual(first.code, 'wired');
    assert.ok(fs.existsSync(markerOf(kbroot)), 'precondition: orient marker present');

    const r = wireGlobalRemindHook({ client, python });
    assert.strictEqual(r.code, 'wired',
      'an orient-marked machine must still receive the per-turn hook');
    assert.strictEqual(remindCount(userSettings(home)), 1);
    assert.strictEqual(orientCount(userSettings(home)), 1,
      'the session hook must survive untouched: alongside, never instead of');
  });
});

test('F-046: wiring twice is idempotent, and removal is a standing opt-out', () => {
  gsandbox(({ home, client, python }) => {
    assert.strictEqual(wireGlobalRemindHook({ client, python }).code, 'wired');
    assert.strictEqual(wireGlobalRemindHook({ client, python }).code, 'already');
    assert.strictEqual(remindCount(userSettings(home)), 1);

    // The user removes the entry: the marker remembers, so we never re-add it.
    const settings = readJson(userSettings(home));
    delete settings.hooks.UserPromptSubmit;
    fs.writeFileSync(userSettings(home), JSON.stringify(settings, null, 2), 'utf8');
    assert.strictEqual(wireGlobalRemindHook({ client, python }).code, 'opted-out');
    assert.strictEqual(remindCount(userSettings(home)), 0);
  });
});
test('F-042: fresh machine wires the user settings and records the target', () => {
  gsandbox(({ home, kbroot, client, python }) => {
    const r = wireGlobalOrientHook({ client, python });
    assert.strictEqual(r.code, 'wired');
    const cmds = orientCommands(userSettings(home));
    assert.strictEqual(cmds.length, 1);
    const quoted = cmds[0].split('"')[1];
    assert.ok(path.isAbsolute(quoted) && fs.existsSync(quoted), 'absolute, existing validator');
    assert.ok(!/--hybrid/.test(cmds[0]), 'a machine-global hook cannot know per-project mode');
    assert.strictEqual(markerLines(kbroot).length, 1, 'one marker line for the target');
  });
});

test('F-042: second run is already, byte-identical file, marker still one line', () => {
  gsandbox(({ home, kbroot, client, python }) => {
    wireGlobalOrientHook({ client, python });
    const before = fs.readFileSync(userSettings(home));
    const r = wireGlobalOrientHook({ client, python });
    assert.strictEqual(r.code, 'already');
    assert.ok(before.equals(fs.readFileSync(userSettings(home))), 'settings untouched');
    assert.strictEqual(markerLines(kbroot).length, 1, 'already never duplicates the line');
  });
});

test('F-042: hand-removed hook with the target listed stays opted-out forever', () => {
  gsandbox(({ home, kbroot, client, python }) => {
    wireGlobalOrientHook({ client, python });
    writeSettings(userSettings(home), { hooks: { SessionStart: [] } });  // the user removes it
    const r = wireGlobalOrientHook({ client, python });
    assert.strictEqual(r.code, 'opted-out');
    assert.strictEqual(orientCommands(userSettings(home)).length, 0, 'nothing re-added');
  });
});

test('F-042: a marker line for ANOTHER target does not block a fresh world', () => {
  gsandbox(({ home, kbroot, client, python }) => {
    fs.mkdirSync(kbroot, { recursive: true });
    fs.writeFileSync(markerOf(kbroot), path.join(home, 'elsewhere', 'settings.json') + '\n', 'utf8');
    const r = wireGlobalOrientHook({ client, python });
    assert.strictEqual(r.code, 'wired', 'per-target opt-out, never boolean');
    assert.strictEqual(markerLines(kbroot).length, 2, 'the new target appended');
  });
});

test('F-042: pathsEqual folds case and separators exactly like the platform', () => {
  if (process.platform === 'win32') {
    assert.ok(pathsEqual('C:\\Cfg\\settings.json', 'c:\\cfg\\SETTINGS.JSON'));
  } else {
    assert.ok(!pathsEqual('/cfg/A', '/cfg/a'), 'POSIX paths differing by case are distinct (T3a)');
  }
  assert.ok(pathsEqual(path.join('a', 'b'), path.join('a', '.', 'b')));
});

test('F-042: a sibling lens hook counts as wired (already) and is remembered', () => {
  gsandbox(({ home, kbroot, client, python }) => {
    const sib = path.join(home, 'sibling', 'mkt_check.py');
    fs.mkdirSync(path.dirname(sib), { recursive: true });
    fs.writeFileSync(sib, '# stub\n', 'utf8');
    writeSettings(userSettings(home), {
      hooks: { SessionStart: [{ hooks: [{ type: 'command', command: 'python "' + sib + '" orient' }] }] },
    });
    const r = wireGlobalOrientHook({ client, python });
    assert.strictEqual(r.code, 'already');
    assert.strictEqual(orientCommands(userSettings(home)).length, 1, 'no second entry');
    assert.strictEqual(markerLines(kbroot).length, 1, 'already records the target too');
  });
});

test('F-042: malformed settings and missing python write nothing', () => {
  gsandbox(({ home, kbroot, client, python }) => {
    writeSettings(userSettings(home), '{not json');
    assert.strictEqual(wireGlobalOrientHook({ client, python }).code, 'malformed');
    fs.rmSync(userSettings(home));
    assert.strictEqual(wireGlobalOrientHook({ client, python: null }).code, 'no-python');
    assert.ok(!fs.existsSync(userSettings(home)), 'nothing written');
    assert.strictEqual(markerLines(kbroot).length, 0, 'no marker without a wire');
  });
});

test('F-042: a dead existing global hook reports broken and adds no marker line', () => {
  gsandbox(({ home, kbroot, client, python }) => {
    writeSettings(userSettings(home), {
      hooks: { SessionStart: [{ type: 'command', command: 'python "' + path.join(home, 'gone', ENTRY_POINT_FILE) + '" orient' }] },
    });
    const r = wireGlobalOrientHook({ client, python });
    assert.strictEqual(r.code, 'broken');
    assert.strictEqual(markerLines(kbroot).length, 0, 'a dead hook is not remembered as wired');
  });
});

test('F-042 FS-2: a live global hook makes project init report global', () => {
  gsandbox(({ tmp, home, client, python }) => {
    wireGlobalOrientHook({ client, python });
    const cwd = path.join(tmp, 'project');
    fs.mkdirSync(cwd, { recursive: true });
    const r = wireOrientHook({ cwd, client, python });
    assert.strictEqual(r.code, 'global');
    assert.ok(!fs.existsSync(path.join(cwd, '.claude')), 'project files untouched');
  });
});

test('F-042 FS-2: a BROKEN project hook is reported before the global cover', () => {
  gsandbox(({ tmp, home, client, python }) => {
    wireGlobalOrientHook({ client, python });
    const cwd = path.join(tmp, 'project');
    writeSettings(sharedSettings(cwd), {
      hooks: { SessionStart: [{ hooks: [{ type: 'command', command: 'python "' + path.join(cwd, 'gone', ENTRY_POINT_FILE) + '" orient' }] }] },
    });
    const r = wireOrientHook({ cwd, client, python });
    assert.strictEqual(r.code, 'broken', 'a dead project hook must never be masked by global');
  });
});

test('F-042 FS-2: a DEAD global hook falls through to the project write', () => {
  gsandbox(({ tmp, home, client, python }) => {
    writeSettings(userSettings(home), {
      hooks: { SessionStart: [{ type: 'command', command: 'python "' + path.join(home, 'gone', ENTRY_POINT_FILE) + '" orient' }] },
    });
    const cwd = path.join(tmp, 'project');
    fs.mkdirSync(cwd, { recursive: true });
    const r = wireOrientHook({ cwd, client, python });
    assert.strictEqual(r.code, 'wired', 'a dead wrapper must not leave the project unoriented');
    assert.strictEqual(r.globalNote, 'dead', 'and the caller can print the correction');
  });
});

test('F-042 FS-3: uninstall removes only attributable entries, prunes, clears the line', () => {
  gsandbox(({ home, kbroot, client, python }) => {
    wireGlobalOrientHook({ client, python });
    // A foreign hook beside ours must survive the surgery.
    const s = readJson(userSettings(home));
    s.hooks.SessionStart.push({ type: 'command', command: 'echo unrelated' });
    s.otherKey = 'preserved';
    writeSettings(userSettings(home), s);
    const removedRoot = path.join(home, 'skills', INSTALLED_SKILL_NAME);
    removeGlobalOrientHooks([removedRoot]);
    const after = readJson(userSettings(home));
    assert.strictEqual(orientCommands(userSettings(home)).length, 0, 'family entry removed');
    assert.strictEqual(after.otherKey, 'preserved');
    const flat = (after.hooks && after.hooks.SessionStart) || [];
    assert.ok(flat.every((g) => (Array.isArray(g.hooks) ? g.hooks.length : true)), 'no emptied groups');
    assert.strictEqual(markerLines(kbroot).length, 0, 'marker line cleared: an entry WAS removed');
  });
});

test('F-042 FS-3: uninstall with no attributable entry keeps the opt-out', () => {
  gsandbox(({ home, kbroot, client, python }) => {
    wireGlobalOrientHook({ client, python });
    writeSettings(userSettings(home), { hooks: { SessionStart: [] } });  // user removed it
    removeGlobalOrientHooks([path.join(home, 'skills', INSTALLED_SKILL_NAME)]);
    assert.strictEqual(markerLines(kbroot).length, 1, 'opt-out memory survives uninstall');
    assert.strictEqual(wireGlobalOrientHook({ client, python }).code, 'opted-out',
      'reinstall after uninstall still honors the removal');
  });
});

test('F-042 FS-3: marker-listed targets from another world are cleaned too', () => {
  gsandbox(({ tmp, home, kbroot, client, python }) => {
    // Wire a CLAUDE_CONFIG_DIR world whose hook names THIS machine's validator...
    const otherHome = path.join(tmp, 'cfgworld');
    const r = wireGlobalOrientHook({ client: { key: 'claude', home: otherHome }, python });
    assert.strictEqual(r.code, 'no-validator', 'that world has no skill copy of its own');
    // ...so simulate the real shared-machine case: hook in the OTHER world's
    // settings naming the CURRENT world's validator.
    const validator = path.join(home, 'skills', INSTALLED_SKILL_NAME, 'scripts', ENTRY_POINT_FILE);
    writeSettings(userSettings(otherHome), {
      hooks: { SessionStart: [{ hooks: [{ type: 'command', command: 'python "' + validator + '" orient' }] }] },
    });
    fs.mkdirSync(kbroot, { recursive: true });
    fs.appendFileSync(markerOf(kbroot), userSettings(otherHome) + '\n', 'utf8');
    removeGlobalOrientHooks([path.join(home, 'skills', INSTALLED_SKILL_NAME)]);
    assert.strictEqual(orientCount(userSettings(otherHome)), 0,
      'the marker remembers the other world, so it is cleaned from any shell');
  });
});

test('F-042 FS-3: unrecognized settings are left alone', () => {
  gsandbox(({ home, kbroot, client }) => {
    writeSettings(userSettings(home), '{broken');
    assert.doesNotThrow(() => removeGlobalOrientHooks([path.join(home, 'skills', INSTALLED_SKILL_NAME)]));
    assert.strictEqual(fs.readFileSync(userSettings(home), 'utf8'), '{broken');
  });
});

test('F-042: detectPython finds an interpreter on this machine', () => {
  // The dev machine running this battery has python (the release gate needs it),
  // so the moved helper must find it; the no-python path is covered above by
  // passing python: null explicitly.
  assert.ok(detectPython(), 'detectPython() returns a runnable interpreter name');
});

test('F-103: the install step shows who made the skill, read from ABOUT.md (child process)', () => {
  const { attributionStatement } = require('./lib');
  const statement = attributionStatement(SKILL_SOURCE);
  assert.match(statement, /created by Antonio Pinto/, 'ABOUT.md carries the statement');
  assert.strictEqual(attributionStatement(path.join(os.tmpdir(), 'f103-no-such-skill')), '',
    'an unreadable ABOUT.md yields nothing, never a throw');
  const tmpHome = fs.mkdtempSync(path.join(os.tmpdir(), 'f103-post-'));
  try {
    const childEnv = { ...process.env, HOME: tmpHome, USERPROFILE: tmpHome,
      AGENTIC_SDLC_KB_ROOT: path.join(tmpHome, 'kbroot') };
    for (const k of ['CLAUDE_CONFIG_DIR', 'GEMINI_HOME', 'CODEX_HOME', 'ANTIGRAVITY_HOME']) delete childEnv[k];
    const out = execFileSync(process.execPath, [POSTINSTALL], { env: childEnv, encoding: 'utf8' });
    assert.ok(out.includes(statement), 'the install output carries the ABOUT.md statement');
  } finally {
    fs.rmSync(tmpHome, { recursive: true, force: true });
  }
});

test('F-042: postinstall wires the user settings in a stubbed home (child process)', () => {
  const tmpHome = fs.mkdtempSync(path.join(os.tmpdir(), 'f042-post-'));
  try {
    fs.mkdirSync(path.join(tmpHome, '.claude', 'skills'), { recursive: true });
    const childEnv = {
      ...process.env,
      HOME: tmpHome,
      USERPROFILE: tmpHome,
      AGENTIC_SDLC_KB_ROOT: path.join(tmpHome, 'kbroot'),
    };
    delete childEnv.CLAUDE_CONFIG_DIR;
    delete childEnv.GEMINI_HOME;
    delete childEnv.CODEX_HOME;
    delete childEnv.ANTIGRAVITY_HOME;
    execFileSync(process.execPath, [POSTINSTALL], { env: childEnv, stdio: 'ignore' });
    const settingsPath = path.join(tmpHome, '.claude', 'settings.json');
    assert.strictEqual(orientCount(settingsPath), 1, 'postinstall wired the user settings');
    execFileSync(process.execPath, [PREUNINSTALL], { env: childEnv, stdio: 'ignore' });
    assert.strictEqual(orientCount(settingsPath), 0, 'preuninstall removed it');
  } finally {
    fs.rmSync(tmpHome, { recursive: true, force: true });
  }
});

test('F-042 FS-2: an UNVERIFIABLE global hook falls through to the project write', () => {
  gsandbox(({ tmp, home, client, python }) => {
    writeSettings(userSettings(home), {
      hooks: { SessionStart: [{ type: 'command', command: 'python "tools/sdlc_check.py" orient' }] },
    });
    const cwd = path.join(tmp, 'project');
    fs.mkdirSync(cwd, { recursive: true });
    const r = wireOrientHook({ cwd, client, python });
    assert.strictEqual(r.code, 'wired', 'an unverifiable wrapper must not leave the project unoriented');
    assert.strictEqual(r.globalNote, 'unverifiable', 'and the caller can print the info line');
  });
});

test('F-042 T3b: attribution folds case on win32 (a lowercased hook is still ours)', () => {
  if (process.platform !== 'win32') return; // POSIX: distinct paths, nothing to fold
  gsandbox(({ home, kbroot, client, python }) => {
    wireGlobalOrientHook({ client, python });
    const s = readJson(userSettings(home));
    const cmd = s.hooks.SessionStart[0].hooks[0].command;
    s.hooks.SessionStart[0].hooks[0].command = cmd.toLowerCase();
    writeSettings(userSettings(home), s);
    removeGlobalOrientHooks([path.join(home, 'skills', INSTALLED_SKILL_NAME)]);
    assert.strictEqual(orientCount(userSettings(home)), 0,
      'case variance must never miss the removal (the manufactured-dead-hook false negative)');
  });
});

// --- F-076: the guide-verdict check (PreToolUse) ----------------------------
// Wired like remind; the command carries `; exit 0` so a validator that cannot
// run `verdict` (missing after an uninstall npm 7+ never cleans, or too old
// after a downgrade) exits 0 instead of 2 -- exit 2 would block every edit.
const { wireGlobalVerdictHook, removeGlobalCommandHooks } = require('./lib');
const verdictEntries = (p) => {
  if (!fs.existsSync(p)) return [];
  const groups = ((readJson(p).hooks || {}).PreToolUse) || [];
  return groups.flatMap((g) => (Array.isArray(g.hooks) ? g.hooks : [g]).map((h) => ({ g, h })))
    .filter(({ h }) => h && typeof h.command === 'string' && / verdict(\s|$)/.test(h.command));
};

test('F-076: fresh machine wires the verdict check once, wrapped to exit 0', () => {
  gsandbox(({ home, kbroot, client, python }) => {
    const r = wireGlobalVerdictHook({ client, python });
    assert.strictEqual(r.code, 'wired');
    const found = verdictEntries(userSettings(home));
    assert.strictEqual(found.length, 1);
    assert.ok(/ verdict --hook; exit 0$/.test(found[0].h.command), found[0].h.command);
    assert.strictEqual(found[0].g.matcher, 'Edit|Write|MultiEdit|NotebookEdit');
    assert.ok(fs.existsSync(path.join(kbroot, 'verdict-hook-wired')), 'its own marker');
    assert.ok(!fs.existsSync(markerOf(kbroot)), 'the orient marker is not touched');
  });
});

test('F-076: wiring twice is already; removal is a standing opt-out', () => {
  gsandbox(({ home, client, python }) => {
    assert.strictEqual(wireGlobalVerdictHook({ client, python }).code, 'wired');
    assert.strictEqual(wireGlobalVerdictHook({ client, python }).code, 'already');
    assert.strictEqual(verdictEntries(userSettings(home)).length, 1);
    const s = readJson(userSettings(home));
    delete s.hooks.PreToolUse;
    writeSettings(userSettings(home), s);
    assert.strictEqual(wireGlobalVerdictHook({ client, python }).code, 'opted-out');
    assert.strictEqual(verdictEntries(userSettings(home)).length, 0);
  });
});

test('F-076: remind wiring is unchanged by the generalization', () => {
  gsandbox(({ home, client, python }) => {
    assert.strictEqual(wireGlobalRemindHook({ client, python }).code, 'wired');
    assert.strictEqual(wireGlobalVerdictHook({ client, python }).code, 'wired');
    assert.strictEqual(remindCount(userSettings(home)), 1);
    assert.strictEqual(verdictEntries(userSettings(home)).length, 1);
  });
});

test('F-076: uninstall removes the verdict and remind entries and says which', () => {
  gsandbox(({ home, kbroot, client, python }) => {
    wireGlobalRemindHook({ client, python });
    wireGlobalVerdictHook({ client, python });
    const s = readJson(userSettings(home));
    s.hooks.PreToolUse.push({ matcher: 'Bash', hooks: [{ type: 'command', command: 'foreign' }] });
    writeSettings(userSettings(home), s);
    const removed = removeGlobalCommandHooks([path.join(home, 'skills', INSTALLED_SKILL_NAME)]);
    const events = removed.map((x) => x.event).sort();
    assert.deepStrictEqual(events, ['PreToolUse', 'UserPromptSubmit']);
    assert.ok(removed.every((x) => pathsEqual(x.target, userSettings(home))));
    assert.strictEqual(verdictEntries(userSettings(home)).length, 0);
    assert.strictEqual(remindCount(userSettings(home)), 0);
    const after = readJson(userSettings(home));
    assert.strictEqual(after.hooks.PreToolUse.length, 1, 'the foreign entry survives');
    assert.ok(!fs.existsSync(path.join(kbroot, 'verdict-hook-wired')), 'marker cleared: removed');
    assert.strictEqual(wireGlobalVerdictHook({ client, python }).code, 'wired',
      'reinstall after uninstall wires again');
  });
});

test('F-076: postinstall wires and preuninstall removes the verdict check (child process)', () => {
  const tmpHome = fs.mkdtempSync(path.join(os.tmpdir(), 'f076-post-'));
  try {
    fs.mkdirSync(path.join(tmpHome, '.claude', 'skills'), { recursive: true });
    const childEnv = { ...process.env, HOME: tmpHome, USERPROFILE: tmpHome,
      AGENTIC_SDLC_KB_ROOT: path.join(tmpHome, 'kbroot') };
    delete childEnv.CLAUDE_CONFIG_DIR;
    delete childEnv.GEMINI_HOME;
    delete childEnv.CODEX_HOME;
    delete childEnv.ANTIGRAVITY_HOME;
    execFileSync(process.execPath, [POSTINSTALL], { env: childEnv, stdio: 'ignore' });
    const settingsPath = path.join(tmpHome, '.claude', 'settings.json');
    assert.strictEqual(verdictEntries(settingsPath).length, 1, 'postinstall wired it');
    const out = execFileSync(process.execPath, [PREUNINSTALL], { env: childEnv, encoding: 'utf8' });
    assert.strictEqual(verdictEntries(settingsPath).length, 0, 'preuninstall removed it');
    assert.ok(/Removed the guide-verdict check hook entry/.test(out), out);
    assert.ok(/Removed the per-turn reminder hook entry/.test(out), out);
    assert.strictEqual(remindCount(settingsPath), 0, 'and the per-turn entry');
  } finally {
    fs.rmSync(tmpHome, { recursive: true, force: true });
  }
});

// --- F-085: the constraint recall (PreToolUse, context only) -----------------
// A second PreToolUse hook beside the verdict check: its own spec, marker and
// opt-out, the same `; exit 0` (T2), and an uninstall that names each entry as
// the hook it is (P7) -- two PreToolUse entries must not both read "verdict".
const { wireGlobalRecallHook } = require('./lib');
const recallEntries = (p) => {
  if (!fs.existsSync(p)) return [];
  const groups = ((readJson(p).hooks || {}).PreToolUse) || [];
  return groups.flatMap((g) => (Array.isArray(g.hooks) ? g.hooks : [g]).map((h) => ({ g, h })))
    .filter(({ h }) => h && typeof h.command === 'string' && / constraints(\s|$)/.test(h.command));
};

test('F-085: fresh machine wires the recall once, wrapped to exit 0, own marker', () => {
  gsandbox(({ home, kbroot, client, python }) => {
    const r = wireGlobalRecallHook({ client, python });
    assert.strictEqual(r.code, 'wired');
    const found = recallEntries(userSettings(home));
    assert.strictEqual(found.length, 1);
    assert.ok(/ constraints --hook; exit 0$/.test(found[0].h.command), found[0].h.command);
    assert.strictEqual(found[0].g.matcher, 'Edit|Write|MultiEdit|NotebookEdit');
    assert.ok(fs.existsSync(path.join(kbroot, 'recall-hook-wired')), 'its own marker');
    assert.ok(!fs.existsSync(path.join(kbroot, 'verdict-hook-wired')), 'the verdict marker is not touched');
  });
});

test('F-085: recall wiring twice is already; removing it is a standing opt-out', () => {
  gsandbox(({ home, client, python }) => {
    assert.strictEqual(wireGlobalRecallHook({ client, python }).code, 'wired');
    assert.strictEqual(wireGlobalRecallHook({ client, python }).code, 'already');
    const s = readJson(userSettings(home));
    delete s.hooks.PreToolUse;
    writeSettings(userSettings(home), s);
    assert.strictEqual(wireGlobalRecallHook({ client, python }).code, 'opted-out');
    assert.strictEqual(recallEntries(userSettings(home)).length, 0);
  });
});

test('F-085: verdict and recall are told apart (P4)', () => {
  gsandbox(({ home, client, python }) => {
    assert.strictEqual(wireGlobalVerdictHook({ client, python }).code, 'wired');
    assert.strictEqual(wireGlobalRecallHook({ client, python }).code, 'wired');
    assert.strictEqual(verdictEntries(userSettings(home)).length, 1);
    assert.strictEqual(recallEntries(userSettings(home)).length, 1);
    assert.strictEqual(wireGlobalVerdictHook({ client, python }).code, 'already');
    assert.strictEqual(wireGlobalRecallHook({ client, python }).code, 'already');
  });
});

test('F-085: uninstall removes both PreToolUse entries and names each (P7)', () => {
  gsandbox(({ home, kbroot, client, python }) => {
    wireGlobalVerdictHook({ client, python });
    wireGlobalRecallHook({ client, python });
    const removed = removeGlobalCommandHooks([path.join(home, 'skills', INSTALLED_SKILL_NAME)]);
    assert.deepStrictEqual(removed.map((x) => x.name).sort(),
      ['constraint recall', 'guide-verdict check']);
    assert.strictEqual(verdictEntries(userSettings(home)).length, 0);
    assert.strictEqual(recallEntries(userSettings(home)).length, 0);
    assert.ok(!fs.existsSync(path.join(kbroot, 'recall-hook-wired')), 'marker cleared: removed');
  });
});

test('F-085: postinstall wires and preuninstall removes the recall (child process)', () => {
  const tmpHome = fs.mkdtempSync(path.join(os.tmpdir(), 'f085-post-'));
  try {
    fs.mkdirSync(path.join(tmpHome, '.claude', 'skills'), { recursive: true });
    const childEnv = { ...process.env, HOME: tmpHome, USERPROFILE: tmpHome,
      AGENTIC_SDLC_KB_ROOT: path.join(tmpHome, 'kbroot') };
    delete childEnv.CLAUDE_CONFIG_DIR;
    delete childEnv.GEMINI_HOME;
    delete childEnv.CODEX_HOME;
    delete childEnv.ANTIGRAVITY_HOME;
    execFileSync(process.execPath, [POSTINSTALL], { env: childEnv, stdio: 'ignore' });
    const settingsPath = path.join(tmpHome, '.claude', 'settings.json');
    assert.strictEqual(recallEntries(settingsPath).length, 1, 'postinstall wired it');
    assert.strictEqual(verdictEntries(settingsPath).length, 1, 'beside the verdict check');
    const out = execFileSync(process.execPath, [PREUNINSTALL], { env: childEnv, encoding: 'utf8' });
    assert.strictEqual(recallEntries(settingsPath).length, 0, 'preuninstall removed it');
    assert.ok(/Removed the constraint recall hook entry/.test(out), out);
    assert.ok(/Removed the guide-verdict check hook entry/.test(out), out);
  } finally {
    fs.rmSync(tmpHome, { recursive: true, force: true });
  }
});

// F-091: Codex uses its own user config; Claude retains its original format.
test('F-091: Codex configures all five hooks without creating Claude settings', () => {
  gsandbox(({home, python}) => {
    const client = {key: 'codex', home};
    for (const wire of [wireGlobalOrientHook, wireGlobalRemindHook, wireGlobalVerdictHook, wireGlobalRecallHook,
      require('./lib').wireGlobalUpdateHook]) {
      assert.strictEqual(wire({client, python}).code, 'wired');
    }
    const settings = readJson(path.join(home, 'hooks.json'));
    assert.strictEqual(Object.values(settings.hooks).flatMap(g=>g.flatMap(x=>x.hooks)).length, 5);
    const labels = Object.values(settings.hooks).flatMap(g=>g.flatMap(x=>x.hooks)).map(h=>h.statusMessage);
    assert.ok(labels.every(label=>typeof label==='string' && label.length>20), 'consent titles must explain every hook');
    assert.strictEqual(new Set(labels).size,5,'each hook must have its own purpose label');
    assert.ok(!fs.existsSync(path.join(home, 'settings.json')));
  });
});

test('F-091: Codex handlers use a decodable fail-open command from a nested cwd', () => {
  gsandbox(({tmp,home,python}) => {
    const client={key:'codex',home};
    wireGlobalVerdictHook({client,python});
    const h=readJson(path.join(home,'hooks.json')).hooks.PreToolUse[0].hooks[0];
    assert.match(h.command,/agentic-sdlc-hook-v1/);
    assert.ok(!h.command.endsWith('; exit 0'));
    const validator=path.join(require('./lib').skillTarget(client),'scripts',ENTRY_POINT_FILE);
    fs.writeFileSync(validator, 'import sys\nprint(sys.stdin.read())\nraise SystemExit(2)\n');
    const nested=path.join(tmp,'project','src');fs.mkdirSync(nested,{recursive:true});
    const out=require('child_process').execSync(h.command,{cwd:nested,input:'{"test":1}',encoding:'utf8'});
    assert.strictEqual(out.trim(),'{"test":1}');
  });
});
test('F-091: Codex repeats byte-identically and removal preserves foreign hooks', () => {
  gsandbox(({home,python}) => {
    const client={key:'codex',home};
    wireGlobalOrientHook({client,python});
    const file=path.join(home,'hooks.json'), before=fs.readFileSync(file);
    assert.strictEqual(wireGlobalOrientHook({client,python}).code,'already');
    assert.ok(before.equals(fs.readFileSync(file)));
    const settings=readJson(file);settings.hooks.SessionStart.push({hooks:[{type:'command',command:'echo foreign'}]});
    fs.writeFileSync(file,JSON.stringify(settings));
    removeGlobalOrientHooks([require('./lib').skillTarget(client)]);
    assert.deepStrictEqual(readJson(file).hooks.SessionStart,[{hooks:[{type:'command',command:'echo foreign'}]}]);
  });
});

test('F-091: every Codex hook remembers its own opt-out on update', () => {
  for (const wire of [wireGlobalOrientHook,wireGlobalRemindHook,wireGlobalVerdictHook,wireGlobalRecallHook,require('./lib').wireGlobalUpdateHook]) {
    gsandbox(({home,python}) => {
      const client={key:'codex',home}; wire({client,python});
      fs.writeFileSync(path.join(home,'hooks.json'),JSON.stringify({hooks:{}}));
      assert.strictEqual(wire({client,python}).code,'opted-out');
    });
  }
});
test('F-091: inline TOML hook is preserved and avoids a JSON duplicate', () => {
  gsandbox(({home,python}) => {
    const client={key:'codex',home};
    const validator=path.join(require('./lib').skillTarget(client),'scripts',ENTRY_POINT_FILE);
    const toml='[[hooks.SessionStart]]\n[[hooks.SessionStart.hooks]]\ntype="command"\ncommand='+JSON.stringify('python "'+validator.replaceAll('\\','/')+'" orient')+'\n';
    fs.writeFileSync(path.join(home,'config.toml'),toml);
    assert.strictEqual(wireGlobalOrientHook({client,python}).code,'already');
    assert.ok(!fs.existsSync(path.join(home,'hooks.json')));
  });
});
test('F-091: Codex disabled policy and malformed settings are not overwritten', () => {
  gsandbox(({home,python}) => {
    const client={key:'codex',home};
    fs.writeFileSync(path.join(home,'config.toml'),'[features]\nhooks=false\n');
    assert.strictEqual(wireGlobalOrientHook({client,python}).code,'disabled-by-policy');
    assert.ok(!fs.existsSync(path.join(home,'hooks.json')));
    fs.rmSync(path.join(home,'config.toml'));fs.writeFileSync(path.join(home,'hooks.json'),'{broken');
    assert.strictEqual(wireGlobalOrientHook({client,python}).code,'malformed');
    assert.strictEqual(fs.readFileSync(path.join(home,'hooks.json'),'utf8'),'{broken');
  });
});

test('F-091: malformed nested hook groups are preserved with a diagnostic', () => {
  for (const hooks of [{SessionStart:[null]}, {PreToolUse:[{hooks:[null]}]}, {SessionStart:[{hooks:'invalid'}]}]) {
    gsandbox(({home,python}) => {
      const file=path.join(home,'hooks.json'), text=JSON.stringify({hooks});
      fs.writeFileSync(file,text);
      assert.strictEqual(wireGlobalOrientHook({client:{key:'codex',home},python}).code,'malformed');
      assert.strictEqual(fs.readFileSync(file,'utf8'),text);
    });
  }
});

test('F-091: Unicode installed paths survive the actual command wrapper', () => {
  gsandbox(({home,python}) => {
    const client={key:'codex',home:path.join(home,'PC à Ω')};
    const validator=path.join(require('./lib').skillTarget(client),'scripts',ENTRY_POINT_FILE);
    fs.mkdirSync(path.dirname(validator),{recursive:true});
    fs.writeFileSync(validator,'print("F091_UNICODE_OK")\n');
    assert.strictEqual(wireGlobalOrientHook({client,python}).code,'wired');
    const command=readJson(path.join(client.home,'hooks.json')).hooks.SessionStart[0].hooks[0].command;
    assert.strictEqual(require('child_process').execSync(command,{input:'{}',encoding:'utf8'}).trim(),'F091_UNICODE_OK');
  });
});

test('F-091: deleting the complete inline TOML source remains an opt-out', () => {
  gsandbox(({home,python}) => {
    const client={key:'codex',home};
    const validator=path.join(require('./lib').skillTarget(client),'scripts',ENTRY_POINT_FILE);
    const file=path.join(home,'config.toml');
    fs.writeFileSync(file,'[[hooks.SessionStart]]\n[[hooks.SessionStart.hooks]]\ntype="command"\ncommand='+JSON.stringify('python "'+validator.replaceAll('\\','/')+'" orient')+'\n');
    assert.strictEqual(wireGlobalOrientHook({client,python}).code,'already');
    fs.rmSync(file);
    assert.strictEqual(wireGlobalOrientHook({client,python}).code,'opted-out');
    assert.ok(!fs.existsSync(path.join(home,'hooks.json')));
  });
});

test('F-091: recognized non-equivalent definitions are preserved, never called already', () => {
  for (const variant of ['matcher','args','type']) {
    gsandbox(({home,python}) => {
      const client={key:'codex',home};
      wireGlobalVerdictHook({client,python});
      const file=path.join(home,'hooks.json'), settings=readJson(file), group=settings.hooks.PreToolUse[0];
      if(variant==='matcher') group.matcher='^Edit$';
      if(variant==='type') group.hooks[0].type='prompt';
      if(variant==='args') {
        const command=group.hooks[0].command, at=command.lastIndexOf(' ');
        const payload=JSON.parse(Buffer.from(command.slice(at+1),'base64').toString('utf8'));
        payload.argv=['verdict'];
        group.hooks[0].command=command.slice(0,at+1)+Buffer.from(JSON.stringify(payload)).toString('base64');
      }
      fs.writeFileSync(file,JSON.stringify(settings));const before=fs.readFileSync(file);
      assert.strictEqual(wireGlobalVerdictHook({client,python}).code,'unverifiable',variant);
      assert.ok(before.equals(fs.readFileSync(file)));
    });
  }
});

test('F-091: Windows override types return a diagnostic through init', () => {
  for (const field of ['commandWindows','command_windows']) {
    gsandbox(({tmp,home,python}) => {
      const file=path.join(home,'hooks.json');
      const text=JSON.stringify({hooks:{SessionStart:[{hooks:[{type:'command',command:'echo foreign',[field]:123}]}]}});
      fs.writeFileSync(file,text);
      const env={...process.env,HOME:home,USERPROFILE:home,CODEX_HOME:home,
        CLAUDE_CONFIG_DIR:path.join(home,'.claude'),GEMINI_HOME:path.join(home,'.gemini'),ANTIGRAVITY_HOME:path.join(home,'.antigravity')};
      const project=path.join(tmp,'project');fs.mkdirSync(project);
      const out=execFileSync(process.execPath,[INIT],{cwd:project,env,encoding:'utf8'});
      assert.match(out,/Codex user orientation: malformed/);
      assert.strictEqual(fs.readFileSync(file,'utf8'),text);
    });
  }
});

// Regression: native Codex persists trust under hooks.state, not an event array.
test('F-091: retained native trust survives uninstall and reinstall', () => {
  gsandbox(({home,python}) => {
    const client={key:'codex',home};
    const wires=[wireGlobalOrientHook,wireGlobalRemindHook,wireGlobalVerdictHook,wireGlobalRecallHook];
    for(const wire of wires) assert.strictEqual(wire({client,python}).code,'wired');
    const config=path.join(home,'config.toml');
    const trust='[hooks.state."test:session_start:0:0"]\ntrusted_hash="sha256:retained"\n';
    fs.writeFileSync(config,trust);
    const root=require('./lib').skillTarget(client);
    removeGlobalOrientHooks([root]); removeGlobalCommandHooks([root]);
    for(const wire of wires) assert.strictEqual(wire({client,python}).code,'wired');
    assert.strictEqual(fs.readFileSync(config,'utf8'),trust);
    const hooks=readJson(path.join(home,'hooks.json')).hooks;
    assert.strictEqual(Object.values(hooks).flatMap(g=>g.flatMap(x=>x.hooks)).length,4);
    for(const wire of wires) assert.strictEqual(wire({client,python}).code,'already');
  });
});

// --- F-093: every hook ENFORCEMENT.md declares "wired by default" is wired ---
// The doc is the contract the user reads; the installer is what runs. F-046
// added the per-turn hook to the code lens's installer only, while the kb and
// marketing ENFORCEMENT.md promised it too: a kb-only install got no reminder.
// Derived from this distribution's own ENFORCEMENT.md, never a literal list.
test('F-093: postinstall wires every hook its ENFORCEMENT.md declares wired by default', () => {
  const doc = fs.readFileSync(path.join(SKILL_SOURCE, 'ENFORCEMENT.md'), 'utf8');
  const declared = [...doc.matchAll(/^### [^\n`]*`([a-z][a-z-]*)[^`\n]*` \((\w+) -- wired by default\)/gm)]
    .map((m) => ({ sub: m[1], event: m[2] }));
  assert.strictEqual(declared.length, (doc.match(/wired by default/g) || []).length,
    'every "wired by default" in ENFORCEMENT.md must be a parsable hook heading');
  const tmpHome = fs.mkdtempSync(path.join(os.tmpdir(), 'f093-post-'));
  try {
    fs.mkdirSync(path.join(tmpHome, '.claude', 'skills'), { recursive: true });
    const childEnv = { ...process.env, HOME: tmpHome, USERPROFILE: tmpHome,
      AGENTIC_SDLC_KB_ROOT: path.join(tmpHome, 'kbroot') };
    for (const k of ['CLAUDE_CONFIG_DIR', 'GEMINI_HOME', 'CODEX_HOME', 'ANTIGRAVITY_HOME']) delete childEnv[k];
    execFileSync(process.execPath, [POSTINSTALL], { env: childEnv, stdio: 'ignore' });
    const settingsPath = path.join(tmpHome, '.claude', 'settings.json');
    const hooks = fs.existsSync(settingsPath) ? (readJson(settingsPath).hooks || {}) : {};
    const missing = declared.filter(({ sub, event }) => !((hooks[event] || [])
      .flatMap((g) => (Array.isArray(g.hooks) ? g.hooks : [g]))
      .some((h) => h && typeof h.command === 'string' && new RegExp(' ' + sub + '(\\s|$)').test(h.command))));
    assert.deepStrictEqual(missing, [], 'declared wired by default but not wired by postinstall');
  } finally {
    fs.rmSync(tmpHome, { recursive: true, force: true });
  }
});

// --- F-113: the daily update check (SessionStart, Vision v12) ----------------
// A fifth constant-command spec: its own marker and opt-out, `; exit 0`, told
// apart from the orient hook on the same event, removed by attribution.
const { wireGlobalUpdateHook } = require('./lib');
const updateEntries = (p) => {
  if (!fs.existsSync(p)) return [];
  const groups = ((readJson(p).hooks || {}).SessionStart) || [];
  return groups.flatMap((g) => (Array.isArray(g.hooks) ? g.hooks : [g]).map((h) => ({ g, h })))
    .filter(({ h }) => h && typeof h.command === 'string' && / update-check(\s|$)/.test(h.command));
};

test('F-113: fresh machine wires the update check once, exit 0, own marker', () => {
  gsandbox(({ home, kbroot, client, python }) => {
    assert.strictEqual(wireGlobalUpdateHook({ client, python }).code, 'wired');
    const found = updateEntries(userSettings(home));
    assert.strictEqual(found.length, 1);
    assert.ok(/ update-check --hook; exit 0$/.test(found[0].h.command), found[0].h.command);
    assert.strictEqual(found[0].h.timeout, 5);
    assert.ok(fs.existsSync(path.join(kbroot, 'update-hook-wired')), 'its own marker');
    assert.strictEqual(wireGlobalUpdateHook({ client, python }).code, 'already');
  });
});

test('F-113: removing the update check is a standing opt-out', () => {
  gsandbox(({ home, client, python }) => {
    wireGlobalUpdateHook({ client, python });
    const s = readJson(userSettings(home));
    s.hooks.SessionStart = s.hooks.SessionStart.filter((g) =>
      !(g.hooks || [g]).some((h) => / update-check(\s|$)/.test(h.command)));
    writeSettings(userSettings(home), s);
    assert.strictEqual(wireGlobalUpdateHook({ client, python }).code, 'opted-out');
    assert.strictEqual(updateEntries(userSettings(home)).length, 0);
  });
});

test('F-113: update check and orientation share SessionStart and are told apart', () => {
  gsandbox(({ home, client, python }) => {
    assert.strictEqual(wireGlobalOrientHook({ client, python }).code, 'wired');
    assert.strictEqual(wireGlobalUpdateHook({ client, python }).code, 'wired');
    assert.strictEqual(updateEntries(userSettings(home)).length, 1);
    assert.strictEqual(wireGlobalOrientHook({ client, python }).code, 'already');
    assert.strictEqual(wireGlobalUpdateHook({ client, python }).code, 'already');
    const removed = removeGlobalCommandHooks([path.join(home, 'skills', INSTALLED_SKILL_NAME)]);
    assert.deepStrictEqual(removed.map((x) => x.name), ['update check']);
    assert.strictEqual(updateEntries(userSettings(home)).length, 0);
    const left = readJson(userSettings(home)).hooks.SessionStart
      .flatMap((g) => (g.hooks || [g])).map((h) => h.command);
    assert.ok(left.some((c) => / orient(\s|$)/.test(c)), 'orientation untouched (P1)');
  });
});

test('F-113: Codex wires the update check with its own label and decodes it', () => {
  gsandbox(({ home, python }) => {
    const client = { key: 'codex', home };
    assert.strictEqual(wireGlobalUpdateHook({ client, python }).code, 'wired');
    const h = readJson(path.join(home, 'hooks.json')).hooks.SessionStart[0].hooks[0];
    assert.match(h.statusMessage, /newer skill release/);
    assert.strictEqual(wireGlobalUpdateHook({ client, python }).code, 'already');
    removeGlobalCommandHooks([require('./lib').skillTarget(client)]);
    assert.strictEqual(updateEntries(path.join(home, 'hooks.json')).length, 0);
  });
});

test('F-113: postinstall wires and preuninstall removes the update check (child process)', () => {
  const tmpHome = fs.mkdtempSync(path.join(os.tmpdir(), 'f113-post-'));
  try {
    fs.mkdirSync(path.join(tmpHome, '.claude', 'skills'), { recursive: true });
    const childEnv = { ...process.env, HOME: tmpHome, USERPROFILE: tmpHome,
      AGENTIC_SDLC_KB_ROOT: path.join(tmpHome, 'kbroot') };
    for (const k of ['CLAUDE_CONFIG_DIR', 'GEMINI_HOME', 'CODEX_HOME', 'ANTIGRAVITY_HOME']) delete childEnv[k];
    execFileSync(process.execPath, [POSTINSTALL], { env: childEnv, stdio: 'ignore' });
    const settingsPath = path.join(tmpHome, '.claude', 'settings.json');
    assert.strictEqual(updateEntries(settingsPath).length, 1, 'postinstall wired it');
    const out = execFileSync(process.execPath, [PREUNINSTALL], { env: childEnv, encoding: 'utf8' });
    assert.strictEqual(updateEntries(settingsPath).length, 0, 'preuninstall removed it');
    assert.ok(/Removed the update check hook entry/.test(out), out);
  } finally {
    fs.rmSync(tmpHome, { recursive: true, force: true });
  }
});
