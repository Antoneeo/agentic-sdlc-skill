// Shared helpers for the Agentic SDLC npm scripts (init / postinstall / preuninstall).
// Single source for client detection and skill-target paths: init and postinstall
// must never disagree on what "Claude Code is installed" means.

const fs = require('fs');
const path = require('path');
const os = require('os');
const { execSync, execFileSync } = require('child_process');

const PACKAGE_ROOT = path.resolve(__dirname, '..');
const SKILL_SOURCE = path.join(PACKAGE_ROOT, 'skills', 'agentic-sdlc-skill');
const TEMPLATES_PATH = path.join(SKILL_SOURCE, 'templates.md');
// The directory name each client loads the skill from. Derived from the manifest,
// never hard-coded by a consumer: three distributions share these scripts, and a
// literal here is how a copy-fork starts installing under its sibling's name.
const INSTALLED_SKILL_NAME = (() => {
  const m = fs.readFileSync(path.join(SKILL_SOURCE, 'SKILL.md'), 'utf8').match(/^name:\s*(\S+)/m);
  if (!m) throw new Error(`SKILL.md carries no 'name:' field: ${SKILL_SOURCE}`);
  return m[1];
})();

// The family's lens table, read from the shared `routing.md` rather than restated
// here. Same reason as INSTALLED_SKILL_NAME above, and the same failure it prevents:
// BOTH the row for this lens and the rows for its siblings used to be literals copied
// between distributions, so kb and mkt wrote a multi-lens note announcing themselves
// as the code lens. routing.md is one of the byte-identical shared files, so this
// lookup cannot drift between distributions.
// Lazy on purpose: preuninstall.js needs INSTALLED_SKILL_NAME and nothing else, and
// must keep working on an installation damaged badly enough to have lost routing.md.
function lensTable() {
  const routing = path.join(SKILL_SOURCE, 'routing.md');
  if (!fs.existsSync(routing)) throw new Error(`routing.md missing from the skill: ${SKILL_SOURCE}`);
  // Parsed as a table, not matched with a regex: a mis-escaped pattern matches the
  // empty string and yields undefined instead of throwing, which is how this lookup
  // failed the first time it was written.
  const table = new Map();
  for (const line of fs.readFileSync(routing, 'utf8').split(/\r?\n/)) {
    const cells = line.split('|').map((cell) => cell.trim());
    if (cells.length < 4) continue;
    const [, lens, skill] = cells;
    if (!/^[a-z]+$/.test(lens) || !/^`[a-z0-9-]+`$/.test(skill)) continue;
    const name = skill.slice(1, -1);
    // A duplicate row would otherwise be won silently by whichever came first, and a
    // wrong routing.md propagates byte-identically to every distribution.
    if (table.has(name)) throw new Error(`routing.md lists '${name}' more than once`);
    table.set(name, lens);
  }
  if (!table.size) throw new Error(`routing.md carries no lens table: ${routing}`);
  return table;
}

function selfLens() {
  const lens = lensTable().get(INSTALLED_SKILL_NAME);
  if (!lens) throw new Error(`routing.md has no lens row for '${INSTALLED_SKILL_NAME}'`);
  return lens;
}

// Sibling lenses of the same family: one shared core, one docs tree, a different
// fidelity discipline each. Keyed by the installed skill directory name.
function siblingLenses() {
  const table = lensTable();
  selfLens();                       // this lens must be in the table too
  table.delete(INSTALLED_SKILL_NAME);
  return Object.fromEntries(table);
}

// One entry per supported AI client. `home` may be overridden by an env var
// (Claude Desktop / portable installs); presence of the home dir counts as
// detection even when the CLI is not on PATH.
const CLIENTS = [
  {
    key: 'claude',
    label: 'Claude Code',
    cmd: 'claude',
    home: process.env.CLAUDE_CONFIG_DIR || path.join(os.homedir(), '.claude'),
    envVar: 'CLAUDE_CONFIG_DIR',
    reload: 'Restart Claude Code to load it. Invoke via Skill tool as "agentic-sdlc".',
  },
  {
    key: 'gemini',
    label: 'Gemini CLI',
    cmd: 'gemini',
    home: process.env.GEMINI_HOME || path.join(os.homedir(), '.gemini'),
    envVar: 'GEMINI_HOME',
    reload: 'Run "gemini skills reload" or restart Gemini CLI to load it.',
  },
  {
    key: 'codex',
    label: 'Codex AI',
    cmd: 'codex',
    home: process.env.CODEX_HOME || path.join(os.homedir(), '.codex'),
    envVar: 'CODEX_HOME',
    reload: 'Restart Codex to load it. Invoke it as "$agentic-sdlc" or by asking for Agentic SDLC.',
  },
  {
    // Google Antigravity 2.0 discovers global agent skills under
    // ~/.gemini/config/skills/ -- the SAME home the legacy Gemini CLI claims.
    // To avoid a shared-home double-install (P-TM T1), this entry sets:
    //  - skillsSubdir 'config/skills': distinct target from gemini's ~/.gemini/skills
    //  - homeMarker on ~/.gemini/config/skills: detection never fires on bare
    //    ~/.gemini (which every Antigravity user has); only the Antigravity skills
    //    dir, the `agy` CLI, or ANTIGRAVITY_HOME count as "Antigravity installed".
    key: 'antigravity',
    label: 'Google Antigravity',
    cmd: 'agy',
    home: process.env.ANTIGRAVITY_HOME || path.join(os.homedir(), '.gemini'),
    envVar: 'ANTIGRAVITY_HOME',
    skillsSubdir: 'config/skills',
    homeMarker: path.join(
      process.env.ANTIGRAVITY_HOME || path.join(os.homedir(), '.gemini'),
      'config',
      'skills',
    ),
    reload: 'Restart Antigravity, or run "agy skills reload", to load it. Invoke by asking for Agentic SDLC.',
  },
];

function commandExists(cmd) {
  try {
    execSync(`${cmd} --version`, { stdio: 'ignore' });
    return true;
  } catch (e) {
    return false;
  }
}

function clientDetected(client) {
  // An entry may override the fs-existence probe with a `homeMarker` (a more
  // specific path than the bare home) so two clients sharing a home dir do not
  // both fire on its mere existence. Entries without a marker check `home`
  // exactly as before (backward-compatible).
  const homePathToCheck = client.homeMarker || client.home;
  return commandExists(client.cmd)
    || Boolean(process.env[client.envVar])
    || fs.existsSync(homePathToCheck);
}

function skillTarget(client) {
  // An entry may override the default `skills` sub-path with `skillsSubdir`
  // (split on '/' to keep cross-platform path.join correctness). Entries
  // without it resolve to <home>/skills/agentic-sdlc exactly as before.
  const subdir = client.skillsSubdir ? client.skillsSubdir.split('/') : ['skills'];
  return path.join(client.home, ...subdir, INSTALLED_SKILL_NAME);
}

function copyRecursive(src, dest) {
  if (typeof fs.cpSync === 'function') {
    fs.cpSync(src, dest, { recursive: true, force: true });
    return;
  }
  // Fallback for Node < 16.7
  if (!fs.existsSync(dest)) fs.mkdirSync(dest, { recursive: true });
  for (const entry of fs.readdirSync(src, { withFileTypes: true })) {
    const s = path.join(src, entry.name);
    const d = path.join(dest, entry.name);
    if (entry.isDirectory()) copyRecursive(s, d);
    else fs.copyFileSync(s, d);
  }
}

/**
 * Parse templates.md into { headingText: [fencedBlock, ...] }.
 * Templates are single-sourced there: the init script must extract them
 * instead of carrying its own inline copies (which historically drifted).
 */
function loadTemplates() {
  const text = fs.readFileSync(TEMPLATES_PATH, 'utf8');
  const lines = text.split(/\r?\n/);
  const sections = {};
  let heading = null;
  let block = null;
  for (const line of lines) {
    const h = line.match(/^##\s+(.*)$/);
    if (h && block === null) {
      heading = h[1].trim();
      sections[heading] = sections[heading] || [];
      continue;
    }
    if (/^```/.test(line)) {
      if (block === null) {
        block = [];
      } else {
        if (heading) sections[heading].push(block.join('\n') + '\n');
        block = null;
      }
      continue;
    }
    if (block !== null) block.push(line);
  }
  return sections;
}

/**
 * Return the Nth fenced block of the section whose heading contains `needle`.
 * Throws with a clear message when missing: writing a wrong or empty
 * boilerplate silently would be worse than failing the init.
 */
function templateFor(sections, needle, index = 0) {
  const heading = Object.keys(sections).find((h) => h.includes(needle));
  const blocks = heading ? sections[heading] : undefined;
  if (!blocks || !blocks[index]) {
    throw new Error(
      `Template section containing "${needle}" (block ${index}) not found in ${TEMPLATES_PATH}. ` +
      'The package is corrupted or templates.md was restructured: fix templates.md, do not improvise content.'
    );
  }
  return blocks[index];
}

// --- SessionStart orientation hook (F-036) ---------------------------------
// ENFORCEMENT.md §4 says to wire this on every project that has a docs root and
// a Python interpreter. Until F-036 nothing did: it was a manual step, so it was
// skipped, and the guide router reached no agent that did not already know to
// look for it. The hook only INJECTS orientation -- it cannot force a skill
// invocation, and the mechanism that could (a blocking PreToolUse gate) is
// refused by the Vision's no-ceremony-ratchet Non-Goal.

const ORIENT_HOOK_TIMEOUT = 10;

// The validator's filename is DERIVED, never written here: the marketing lens
// ships `mkt_check.py` where the others ship `sdlc_check.py`, and this block is
// copied verbatim into all three distributions. A literal would make two of the
// three look for an entry point that does not exist.
const ORIENT_ENTRY_POINTS = ['sdlc_check.py', 'mkt_check.py'];
const ORIENT_ENTRY_POINT = (() => {
  for (const name of ORIENT_ENTRY_POINTS) {
    if (fs.existsSync(path.join(SKILL_SOURCE, 'scripts', name))) return name;
  }
  return ORIENT_ENTRY_POINTS[0];
})();

// Both settings layers are ALWAYS inspected for an existing hook, whichever one
// we would write to. Scanning only the target file left two holes: a project
// that starts un-vendored and later vendors flips the target from the local file
// to the shared one, finds nothing there, and appends a second hook; and a dead
// hook in the layer we are not writing stays invisible.
const ORIENT_SETTINGS_FILES = ['settings.json', 'settings.local.json'];

// A vendored path is built from a directory name read out of the TARGET
// repository, and the result is executed by the client as a shell command. That
// is repo-controlled input reaching a command line, so each segment must match
// this exactly -- `$(...)`, backticks and newlines are not "unusual names", they
// are the payload. The absolute branch cannot reach this input (it is built from
// os.homedir() and the client roster) but is filtered too, below.
const ORIENT_SAFE_SEGMENT = /^[A-Za-z0-9._-]+$/;
// Refused anywhere in a command path. NOT backslash: a Windows path is full of
// them and the shape this project already commits uses them.
const ORIENT_UNSAFE_IN_PATH = /["$`\r\n]/;

// Where a repo may legitimately vendor the validator. ENFORCEMENT §2 tells users
// to copy it next to their CI config (`tools/`), and a skill-authoring repo
// carries it under `skills/<lens>/scripts/`. Both are checked; the lens matching
// this distribution wins, so a monorepo vendoring several lenses cannot wire a
// sibling's validator against this lens's docs root.
function vendoredValidator(cwd) {
  const direct = [];
  for (const dir of ['tools', 'scripts']) {
    direct.push([dir, ORIENT_ENTRY_POINT].join('/'));
  }
  const skillDirs = (() => {
    let entries;
    try {
      entries = fs.readdirSync(path.join(cwd, 'skills'), { withFileTypes: true });
    } catch (e) {
      return [];                        // no skills/ here, or it is not a directory
    }
    const names = entries.filter((e) => e.isDirectory()).map((e) => e.name)
      .filter((n) => ORIENT_SAFE_SEGMENT.test(n));
    // This lens first: readdir order must not decide which lens we orient.
    names.sort((a, b) => (a === INSTALLED_SKILL_NAME ? -1 : 0)
      - (b === INSTALLED_SKILL_NAME ? -1 : 0));
    return names.map((n) => ['skills', n, 'scripts', ORIENT_ENTRY_POINT].join('/'));
  })();
  for (const rel of direct.concat(skillDirs)) {
    if (fs.existsSync(path.join(cwd, rel))) return rel;
  }
  return null;
}

function orientHookCommand(python, validator, hybrid) {
  return python + ' "' + validator + '" orient' + (hybrid ? ' --hybrid' : '');
}

// The token in an EXISTING command that names a validator -- quoted or bare, and
// NOT simply "the first quoted thing". That naive rule failed both ways: a
// command that quotes the interpreter (`"C:\Py\python.exe" "...sdlc_check.py"`)
// returned the interpreter, which exists, so a DEAD hook reported as healthy;
// and a command with no quotes at all returned nothing, so a WORKING hook was
// reported broken. Returns null when no token names a validator: the caller must
// then say it cannot tell, never that the hook is broken.
function orientHookValidator(command) {
  const invocation = decodeHookInvocation(command);
  if (invocation) return invocation.validator;
  const cmd = String(command || '');
  const re = /"([^"]*)"|(\S+)/g;
  let m;
  while ((m = re.exec(cmd)) !== null) {
    const token = m[1] !== undefined ? m[1] : m[2];
    if (ORIENT_ENTRY_POINTS.some((n) => token.endsWith(n))) return token;
  }
  return null;
}

// Accepts both shapes seen in the wild: the documented groups
// (`SessionStart: [{ hooks: [...] }]`) and hook objects placed directly in the
// array. Anything else is reported by the caller rather than silently replaced.
function findOrientHook(settings) {
  const groups = settings && settings.hooks && settings.hooks.SessionStart;
  if (!Array.isArray(groups)) return null;
  for (const group of groups) {
    if (!group || typeof group !== 'object') continue;
    const inner = Array.isArray(group.hooks) ? group.hooks : [group];
    for (const h of inner) {
      const cmd = h && typeof h.command === 'string' ? h.command : '';
      const invocation = decodeHookInvocation(cmd);
      if ((invocation && invocation.argv[0] === 'orient') ||
          (ORIENT_ENTRY_POINTS.some((n) => cmd.includes(n)) && / orient(\s|$)/.test(cmd))) {
        return cmd;
      }
    }
  }
  return null;
}

// A settings object we can safely merge into: absent, or carrying the shapes we
// know. "I do not recognise this" must mean "write nothing", never "treat it as
// empty" -- the second is how a hand-written hook disappears.
function orientSettingsState(target) {
  if (!fs.existsSync(target)) return { ok: true, settings: {} };
  let settings;
  try {
    settings = JSON.parse(fs.readFileSync(target, 'utf8'));
  } catch (e) {
    return { ok: false, why: 'unreadable' };
  }
  if (!settings || typeof settings !== 'object' || Array.isArray(settings)) {
    return { ok: false, why: 'not-an-object' };
  }
  const hooks = settings.hooks;
  if (hooks !== undefined
      && (!hooks || typeof hooks !== 'object' || Array.isArray(hooks))) {
    return { ok: false, why: 'unexpected-hooks' };
  }
  if (hooks && hooks.SessionStart !== undefined && !Array.isArray(hooks.SessionStart)) {
    return { ok: false, why: 'unexpected-hooks' };
  }
  return { ok: true, settings };
}

// Returns a RESULT CODE, never printed text: the caller owns the wording and the
// battery asserts on the code. Codes:
//   wired | already | broken | unverifiable | malformed
//   no-validator | no-python | unsafe-path | write-failed
function wireOrientHook(options) {
  if (options.client.key === 'codex') return wireGlobalOrientHook(options);
  const cwd = options.cwd;
  const client = options.client;
  const python = options.python;
  const hybrid = !!options.hybrid;
  const docsLabel = options.docsLabel || 'project';

  const vendored = vendoredValidator(cwd);
  const absolute = path.join(skillTarget(client), 'scripts', ORIENT_ENTRY_POINT);
  const validator = vendored || absolute;
  if (!vendored && !fs.existsSync(absolute)) return { code: 'no-validator', validator };
  if (!python) return { code: 'no-python', validator };
  if (ORIENT_UNSAFE_IN_PATH.test(validator)) return { code: 'unsafe-path', validator };

  const command = orientHookCommand(python, validator, hybrid);

  // Inspect BOTH layers before deciding to write anything.
  for (const name of ORIENT_SETTINGS_FILES) {
    const p = path.join(cwd, '.claude', name);
    const state = orientSettingsState(p);
    if (!state.ok) {
      if (fs.existsSync(p)) return { code: 'malformed', file: name, target: p, why: state.why, command };
      continue;
    }
    const existing = findOrientHook(state.settings);
    if (!existing) continue;
    const found = orientHookValidator(existing);
    if (found === null) {
      return { code: 'unverifiable', file: name, target: p, existing, command };
    }
    const resolves = fs.existsSync(path.isAbsolute(found) ? found : path.join(cwd, found));
    return resolves
      ? { code: 'already', file: name, target: p, command: existing }
      : { code: 'broken', file: name, target: p, existing, command };
  }

  // F-042: a resolving MACHINE-GLOBAL hook (user-level settings) already
  // orients every project. Checked AFTER the project scan on purpose: a
  // project-level broken/malformed/unverifiable must be reported first — a
  // pre-check would mask a dead project hook behind "covered globally", the
  // wired-and-DEAD state F-041 calls the worst of the three. A dead or
  // unverifiable global hook falls through to the project write (the wrapper
  // may be emitting nothing) and the caller gets `globalNote` to print the
  // correction. A user-level token that is not absolute has no cwd to resolve
  // against, so it is treated as unverifiable.
  let globalNote;
  {
    const userTarget = path.join(client.home, 'settings.json');
    const ustate = orientSettingsState(userTarget);
    if (ustate.ok) {
      const uexisting = findOrientHook(ustate.settings);
      if (uexisting) {
        const ufound = orientHookValidator(uexisting);
        if (ufound !== null && path.isAbsolute(ufound) && fs.existsSync(ufound)) {
          return { code: 'global', target: userTarget, command: uexisting };
        }
        globalNote = (ufound === null || !path.isAbsolute(ufound)) ? 'unverifiable' : 'dead';
      }
    }
  }

  // A machine-specific command must not reach the shared, committed file.
  const file = vendored ? 'settings.json' : 'settings.local.json';
  const target = path.join(cwd, '.claude', file);
  const state = orientSettingsState(target);
  if (!state.ok) return { code: 'malformed', file, target, why: state.why, command };
  const settings = state.settings;

  if (!settings.hooks) settings.hooks = {};
  if (!Array.isArray(settings.hooks.SessionStart)) settings.hooks.SessionStart = [];
  settings.hooks.SessionStart.push({
    hooks: [{
      type: 'command',
      command,
      timeout: ORIENT_HOOK_TIMEOUT,
      statusMessage: 'Loading ' + docsLabel + ' orientation...',
    }],
  });

  // The installer has already written seed files by this point; an unwritable
  // settings file must not take the whole run down with a stack trace.
  try {
    fs.mkdirSync(path.dirname(target), { recursive: true });
    fs.writeFileSync(target, JSON.stringify(settings, null, 2) + String.fromCharCode(10), 'utf8');
  } catch (e) {
    return { code: 'write-failed', file, target, command, error: e.message };
  }
  return { code: 'wired', file, target, command, local: !vendored, globalNote };
}

// --- F-042: the machine-global hook (install-time wiring) -------------------
// The F-041 field lesson: the check note asked a question a normal user cannot
// evaluate. The owner's ruling: the hook is wired by the act the user already
// performs — installing/updating the package — at the USER level, which the
// installer knows exactly. `orient` is fail-open (no docs root ⇒ silent, except a
// folder of projects with no agent-home answer, where it asks once; F-101 r58;
// and a folder with nothing to go on, where it offers once what the agent can become;
// F-104 r63) and
// writes nothing, so a global hook is safe by construction on unmanaged projects. Removal is a
// STANDING opt-out: a per-target marker remembers every settings file ever
// wired, and no install or update ever re-adds a removed hook. Deleting the
// marker file is the documented re-enable gesture (ENFORCEMENT §4).

// Python detection, shared by init (project wiring + index) and postinstall
// (global wiring). One list, one probe.
const PYTHON_CANDIDATES = ['python', 'python3', 'py'];
function detectPython() {
  for (const py of PYTHON_CANDIDATES) {
    try {
      execSync(`${py} --version`, { stdio: 'ignore' });
      return py;
    } catch (e) { /* try the next interpreter */ }
  }
  return null;
}

// Case/separator normalization uses the PLATFORM'S OWN path.relative: win32
// folds case and separators; forcing win32 semantics on POSIX would fold
// genuinely distinct paths (a false positive). One helper guards BOTH the
// uninstall attribution and the marker lookup — a naive prefix/string match
// misses `c:\` vs `C:\`, which on attribution re-manufactures the dead hook
// and on the marker re-wires against a standing opt-out.
function pathsEqual(a, b) {
  try {
    return path.relative(String(a), String(b)) === '';
  } catch (e) {
    return false;
  }
}
function pathInside(child, parent) {
  try {
    const rel = path.relative(String(parent), String(child));
    return rel !== '' && !rel.startsWith('..') && !path.isAbsolute(rel);
  } catch (e) {
    return false;
  }
}

// The marker lives under the family's agent-global root (the same root the
// validator's AGENTIC_SDLC_KB_ROOT seam names), read at call time so the test
// battery's stubbed env applies. Every helper is fail-open: a broken marker
// must never break an install, and a failed marker write never undoes a wire.
function orientMarkerPath() {
  const root = process.env.AGENTIC_SDLC_KB_ROOT
    || path.join(os.homedir(), '.agentic-sdlc');
  return path.join(root, 'orient-hook-wired');
}
function orientMarkerTargets() {
  try {
    return fs.readFileSync(orientMarkerPath(), 'utf8')
      .split(/\r?\n/).map((s) => s.trim()).filter(Boolean);
  } catch (e) {
    return [];
  }
}
function orientMarkerHas(target) {
  return orientMarkerTargets().some((t) => pathsEqual(t, target));
}
function orientMarkerAdd(target) {
  try {
    if (orientMarkerHas(target)) return;
    fs.mkdirSync(path.dirname(orientMarkerPath()), { recursive: true });
    fs.appendFileSync(orientMarkerPath(), target + String.fromCharCode(10), 'utf8');
  } catch (e) { /* fail-open */ }
}
function orientMarkerRemove(target) {
  try {
    const rest = orientMarkerTargets().filter((t) => !pathsEqual(t, target));
    if (rest.length) {
      fs.writeFileSync(orientMarkerPath(), rest.join(String.fromCharCode(10)) + String.fromCharCode(10), 'utf8');
    } else {
      fs.rmSync(orientMarkerPath(), { force: true });
    }
  } catch (e) { /* fail-open */ }
}

// Wire the machine-global hook into client.home/settings.json — exactly ONE
// file (user level has no local split; the path is machine-local by nature).
// Codes follow the wireOrientHook contract, plus `opted-out`.
function wireGlobalOrientHook(options) {
  if (options.client.key === 'codex') return wireCodexHook({
    event: 'SessionStart', sub: 'orient', re: / orient(\s|$)/,
    marker: 'orient-hook-wired', timeout: ORIENT_HOOK_TIMEOUT, name: 'session orientation',
  }, options);
  const client = options.client;
  const python = options.python;

  const validator = path.join(skillTarget(client), 'scripts', ORIENT_ENTRY_POINT);
  if (!fs.existsSync(validator)) return { code: 'no-validator', validator };
  if (!python) return { code: 'no-python', validator };
  if (ORIENT_UNSAFE_IN_PATH.test(validator)) return { code: 'unsafe-path', validator };
  const command = orientHookCommand(python, validator, false);

  const target = path.join(client.home, 'settings.json');
  const state = orientSettingsState(target);
  if (!state.ok) return { code: 'malformed', target, why: state.why, command };

  const existing = findOrientHook(state.settings);
  if (existing) {
    const found = orientHookValidator(existing);
    if (found === null || !path.isAbsolute(found)) {
      // No cwd exists at user level, so an unresolvable token is "cannot
      // tell" — left alone, never remembered as ours.
      return { code: 'unverifiable', target, existing, command };
    }
    if (fs.existsSync(found)) {
      // A hand-wired live hook, once removed, deserves the same respect as
      // one this installer wrote: remember the target.
      orientMarkerAdd(target);
      return { code: 'already', target, command: existing };
    }
    return { code: 'broken', target, existing, command };
  }

  if (orientMarkerHas(target)) return { code: 'opted-out', target };

  const settings = state.settings;
  if (!settings.hooks) settings.hooks = {};
  if (!Array.isArray(settings.hooks.SessionStart)) settings.hooks.SessionStart = [];
  settings.hooks.SessionStart.push({
    hooks: [{
      type: 'command',
      command,
      timeout: ORIENT_HOOK_TIMEOUT,
      statusMessage: 'Loading docs orientation...',
    }],
  });
  try {
    fs.mkdirSync(path.dirname(target), { recursive: true });
    fs.writeFileSync(target, JSON.stringify(settings, null, 2) + String.fromCharCode(10), 'utf8');
  } catch (e) {
    return { code: 'write-failed', target, command, error: e.message };
  }
  orientMarkerAdd(target);
  return { code: 'wired', target, command };
}

// Uninstall symmetry: removing the skill dirs would leave any global hook
// naming them wired-and-DEAD. So, across EVERY settings target the marker
// remembers (a hook wired under CLAUDE_CONFIG_DIR=/x must be cleaned from a
// shell without that env) unioned with the current client.home, remove ONLY
// the SessionStart entries whose validator token resolves INTO a root being
// removed. Foreign or unverifiable entries are never touched. The marker line
// is cleared ONLY when an entry was actually removed — when the user had
// already removed the hook, the line stays and the opt-out survives uninstall,
// reinstall, and sibling-lens uninstalls.
function removeGlobalOrientHooks(removedRoots) {
  return removeGlobalHookEntries(removedRoots, {
    event: 'SessionStart',
    re: / orient(\s|$)/,
    markerTargets: orientMarkerTargets,
    markerRemove: orientMarkerRemove,
  });
}

// The pruning loop shared by every hook this installer wires (F-076): only the
// `spec.event` entries whose command matches `spec.re` AND whose validator
// token resolves INTO a removed root are ours; the marker line is cleared only
// when an entry was actually removed. Returns the targets touched.
function removeGlobalHookEntries(removedRoots, spec) {
  const targets = [];
  const claude = CLIENTS.find((c) => c.key === 'claude');
  if (claude) targets.push(path.join(claude.home, 'settings.json'));
  const codex = CLIENTS.find((c) => c.key === 'codex');
  if (codex) targets.push(path.join(codex.home, 'hooks.json'));
  for (const t of spec.markerTargets()) {
    if (!targets.some((x) => pathsEqual(x, t))) targets.push(t);
  }
  const removedFrom = [];
  for (const target of targets) {
    try {
      const state = orientSettingsState(target);
      if (!state.ok || !fs.existsSync(target)) continue;
      const hooks = state.settings.hooks;
      if (!hooks || !Array.isArray(hooks[spec.event])) continue;
      let removedHere = false;
      const ours = (h) => {
        const cmd = h && typeof h.command === 'string' ? h.command : '';
        const invocation = decodeHookInvocation(cmd);
        if (!(invocation ? spec.re.test(' ' + invocation.argv.join(' ')) :
          ORIENT_ENTRY_POINTS.some((n) => cmd.includes(n)) && spec.re.test(cmd))) return false;
        const tok = orientHookValidator(cmd);
        if (tok === null || !path.isAbsolute(tok)) return false;   // cannot attribute: keep
        return removedRoots.some((root) => pathInside(tok, root));
      };
      const kept = [];
      for (const group of hooks[spec.event]) {
        if (!group || typeof group !== 'object') { kept.push(group); continue; }
        if (Array.isArray(group.hooks)) {
          const inner = group.hooks.filter((h) => {
            if (ours(h)) { removedHere = true; return false; }
            return true;
          });
          if (inner.length) kept.push({ ...group, hooks: inner });
          else if (inner.length !== group.hooks.length) { /* emptied: prune */ }
          else kept.push(group);
        } else if (ours(group)) {
          removedHere = true;                      // direct-object shape: prune
        } else {
          kept.push(group);
        }
      }
      if (!removedHere) continue;
      state.settings.hooks[spec.event] = kept;
      if (!kept.length) delete state.settings.hooks[spec.event];
      if (state.settings.hooks && !Object.keys(state.settings.hooks).length) {
        delete state.settings.hooks;
      }
      fs.writeFileSync(target, JSON.stringify(state.settings, null, 2) + String.fromCharCode(10), 'utf8');
      spec.markerRemove(target);
      removedFrom.push(target);
    } catch (e) { /* fail-open per target: never abort an uninstall */ }
  }
  return removedFrom;
}

// --- Per-turn reminder hook (F-046) ----------------------------------------
// `orient` fires once and decays; a session that never loads the skill never
// had the protocol at all. This hook re-arms one constant line every prompt.
// It is wired ALONGSIDE the orient hook and never instead of it, and it is its
// own function because `wireOrientHook` returns early when the session hook is
// already there -- which is the state of every existing installation.
// Owner-accepted per-turn cost: `ai_docs/vision/rulings.md` r19.

// F-076 generalized the pair below to every constant-command hook this
// installer wires: one spec per hook, the remind names kept as wrappers.
// `name` is what the uninstaller says it removed: two hooks share PreToolUse,
// so the event cannot name them (F-085).
const REMIND_HOOK = {
  event: 'UserPromptSubmit', sub: 'remind', re: / remind(\s|$)/,
  marker: 'remind-hook-wired', timeout: 5, name: 'per-turn reminder',
};
// F-076: the guide-verdict check. `; exit 0` because a validator that cannot
// run `verdict` -- missing (npm 7+ may never run the uninstaller) or older than
// it (a downgrade) -- exits 2, and exit 2 on PreToolUse blocks every edit.
// Probed in Git Bash and PowerShell 5.1. Owner-accepted: rulings.md r34.
const VERDICT_HOOK = {
  event: 'PreToolUse', sub: 'verdict --hook', suffix: '; exit 0', re: / verdict(\s|$)/,
  marker: 'verdict-hook-wired', timeout: 10, matcher: 'Edit|Write|MultiEdit|NotebookEdit',
  name: 'guide-verdict check',
};
// F-085: the constraint recall -- before an edit of a file its open L3 unit's
// constraints bind, it adds them to the agent's context. Context only, never a
// permission decision; `; exit 0` for the same reason as the verdict check.
// Per-edit cost: the lines, owner-accepted in REQUEST_working_model.md R12 (b);
// ~0.25 s per edit in every project, owner-accepted in R15.
const RECALL_HOOK = {
  event: 'PreToolUse', sub: 'constraints --hook', suffix: '; exit 0', re: / constraints(\s|$)/,
  marker: 'recall-hook-wired', timeout: 10, matcher: 'Edit|Write|MultiEdit|NotebookEdit',
  name: 'constraint recall',
};
// F-113: the daily update check (Vision v12). At a real session start it prints
// one constant line naming a newer stable release of an installed family skill,
// and starts the daily check detached; `; exit 0` so no failure ever reaches the
// session. Cost owner-accepted: REQUEST_skill_update_check.md R4, rulings.md r82.
const UPDATE_HOOK = {
  event: 'SessionStart', sub: 'update-check --hook', suffix: '; exit 0', re: / update-check(\s|$)/,
  marker: 'update-hook-wired', timeout: 5, name: 'update check',
};

function commandHookCommand(spec, python, validator) {
  return python + ' "' + validator + '" ' + spec.sub + (spec.suffix || '');
}
function remindHookCommand(python, validator) {
  return commandHookCommand(REMIND_HOOK, python, validator);
}

function findCommandHook(settings, spec) {
  const groups = settings && settings.hooks && settings.hooks[spec.event];
  if (!Array.isArray(groups)) return null;
  for (const group of groups) {
    if (!group || typeof group !== 'object') continue;
    const inner = Array.isArray(group.hooks) ? group.hooks : [group];
    for (const h of inner) {
      const cmd = h && typeof h.command === 'string' ? h.command : '';
      const invocation = decodeHookInvocation(cmd);
      if ((invocation && spec.re.test(' ' + invocation.argv.join(' '))) ||
          (ORIENT_ENTRY_POINTS.some((n) => cmd.includes(n)) && spec.re.test(cmd))) {
        return cmd;
      }
    }
  }
  return null;
}
function findRemindHook(settings) {
  return findCommandHook(settings, REMIND_HOOK);
}

// One marker file per hook: removal is a standing opt-out for THAT hook only.
function markerPathOf(spec) {
  const root = process.env.AGENTIC_SDLC_KB_ROOT
    || path.join(os.homedir(), '.agentic-sdlc');
  return path.join(root, spec.marker);
}
function markerTargetsOf(spec) {
  try {
    return fs.readFileSync(markerPathOf(spec), 'utf8')
      .split(/\r?\n/).map((x) => x.trim()).filter(Boolean);
  } catch (e) {
    return [];
  }
}
function markerHasOf(spec, target) {
  return markerTargetsOf(spec).some((t) => pathsEqual(t, target));
}
function markerAddOf(spec, target) {
  try {
    if (markerHasOf(spec, target)) return;
    fs.mkdirSync(path.dirname(markerPathOf(spec)), { recursive: true });
    fs.appendFileSync(markerPathOf(spec), target + String.fromCharCode(10), 'utf8');
  } catch (e) { /* fail-open */ }
}
function markerRemoveOf(spec, target) {
  try {
    const rest = markerTargetsOf(spec).filter((t) => !pathsEqual(t, target));
    if (rest.length) {
      fs.writeFileSync(markerPathOf(spec), rest.join(String.fromCharCode(10)) + String.fromCharCode(10), 'utf8');
    } else {
      fs.rmSync(markerPathOf(spec), { force: true });
    }
  } catch (e) { /* fail-open */ }
}
function remindMarkerHas(target) { return markerHasOf(REMIND_HOOK, target); }
function remindMarkerAdd(target) { markerAddOf(REMIND_HOOK, target); }

// Writes the hook into `target` (an already-chosen settings file) unless it is
// there or the user opted out. Returns a code, never throws: an installer must
// not die on someone's settings file. Order matters: the hook being PRESENT is
// `already`, and only its ABSENCE plus our marker means the user removed it --
// a standing opt-out. Marker-first would refuse to re-check a hook someone
// still has.
function wireCommandHookInto(spec, target, python, validator, handler = null) {
  if (!python) return { code: 'no-python' };
  if (!validator || ORIENT_UNSAFE_IN_PATH.test(validator)) return { code: 'unsafe-path', validator };
  const state = orientSettingsState(target);
  if (!state.ok) return { code: 'malformed', target, why: state.why };
  const settings = state.settings;
  const present = findCommandHook(settings, spec);
  if (present) return { code: 'already', target, command: present };
  if (markerHasOf(spec, target)) return { code: 'opted-out', target };
  const command = handler ? handler.command : commandHookCommand(spec, python, validator);
  if (!settings.hooks) settings.hooks = {};
  if (!Array.isArray(settings.hooks[spec.event])) settings.hooks[spec.event] = [];
  const group = { hooks: [handler || { type: 'command', command, timeout: spec.timeout }] };
  if (spec.matcher) group.matcher = spec.matcher;
  settings.hooks[spec.event].push(group);
  try {
    fs.mkdirSync(path.dirname(target), { recursive: true });
    fs.writeFileSync(target, JSON.stringify(settings, null, 2) + String.fromCharCode(10), 'utf8');
  } catch (e) {
    return { code: 'write-failed', target, command, error: e.message };
  }
  markerAddOf(spec, target);
  return { code: 'wired', target, command };
}
function wireRemindHookInto(target, python, validator) {
  return wireCommandHookInto(REMIND_HOOK, target, python, validator);
}

// The machine-global twins of wireGlobalOrientHook, same target and validator.
function wireGlobalCommandHook(spec, options) {
  if (options.client.key === 'codex') return wireCodexHook(spec, options);
  const client = options.client;
  const validator = path.join(skillTarget(client), 'scripts', ORIENT_ENTRY_POINT);
  if (!fs.existsSync(validator)) return { code: 'no-validator', validator };
  return wireCommandHookInto(spec, path.join(client.home, 'settings.json'), options.python, validator);
}
function wireGlobalRemindHook(options) { return wireGlobalCommandHook(REMIND_HOOK, options); }
function wireGlobalVerdictHook(options) { return wireGlobalCommandHook(VERDICT_HOOK, options); }
function wireGlobalRecallHook(options) { return wireGlobalCommandHook(RECALL_HOOK, options); }
function wireGlobalUpdateHook(options) { return wireGlobalCommandHook(UPDATE_HOOK, options); }

function wireCodexHook(spec, options) {
  const validator = path.join(skillTarget(options.client), 'scripts', ORIENT_ENTRY_POINT);
  if (!fs.existsSync(validator)) return { code: 'no-validator', validator };
  if (!options.python) return { code: 'no-python', validator };
  if (ORIENT_UNSAFE_IN_PATH.test(validator)) return { code: 'unsafe-path', validator };
  const sources = hookSources(options);
  if (sources.error) return { code: sources.error, target: sources.target };
  for (const source of sources.sources) {
    const groups = source.settings.hooks && source.settings.hooks[spec.event];
    if (groups !== undefined && !Array.isArray(groups)) return { code: 'malformed', target: source.target };
    for (const group of groups || []) {
      for (const handler of (Array.isArray(group.hooks) ? group.hooks : [group])) {
        const command = (process.platform === 'win32' && (handler.commandWindows || handler.command_windows)) || handler.command || '';
        const invocation = decodeHookInvocation(command);
        const matches = invocation ? invocation.argv[0] === spec.sub.split(' ')[0]
          : ORIENT_ENTRY_POINTS.some(n => command.includes(n)) && spec.re.test(command);
        if (!matches) continue;
        if (group.enabled === false || handler.enabled === false) return { code: 'opted-out', target: source.target };
        const found = orientHookValidator(command);
        if (!found || !path.isAbsolute(found)) return { code: 'unverifiable', target: source.target };
        if (!fs.existsSync(found)) return { code: 'broken', target: source.target };
        if (!codexHookEquivalent(spec, group, handler, command, invocation))
          return { code: 'unverifiable', target: source.target };
        markerAddOf(spec, source.target);
        return { code: 'already', target: source.target, command };
      }
    }
  }
  // Absent sources still carry opt-outs (including an entirely deleted TOML file).
  for (const target of sources.targets) {
    if (markerHasOf(spec, target)) return { code: 'opted-out', target };
  }
  const profile = hookProfile(options.client);
  return wireCommandHookInto({...spec, matcher: spec.event === 'PreToolUse' ? '^apply_patch$' : undefined},
    path.join(options.client.home, profile.file), options.python, validator,
    hookHandler(spec, options.client, options.python, validator));
}

function codexHookEquivalent(spec, group, handler, command, invocation) {
  if (handler.type !== 'command') return false;
  const matcher = group.matcher;
  if (spec.event === 'PreToolUse' ? matcher !== '^apply_patch$' : matcher != null && matcher !== '') return false;
  const expected = spec.sub.split(' ');
  if (invocation) return JSON.stringify(invocation.argv) === JSON.stringify(expected);
  // Recognizing a validator is ownership evidence, not proof of equivalent dispatch.
  const tokens = [...command.matchAll(/"([^"]*)"|'([^']*)'|(\S+)/g)].map(m => m[1] ?? m[2] ?? m[3]);
  const validator = orientHookValidator(command);
  return tokens.length === expected.length + 2 && tokens[1] === validator &&
    JSON.stringify(tokens.slice(2)) === JSON.stringify(expected);
}

// The legacy Claude builder remains unchanged. Codex normalizes child exit codes
// without shell-specific `exit` syntax; stdin/stdout are passed through verbatim.
const CODEX_HOOK_WRAPPER = "import base64,json,subprocess,sys;d=json.loads(base64.b64decode(sys.argv[2]));subprocess.run([sys.executable,d['validator'],*d['argv']],input=sys.stdin.buffer.read())";
function hookProfile(client) {
  return client.key === 'codex' ? {file: 'hooks.json'} : client.key === 'claude' ? {file: 'settings.json'} : null;
}
function hookHandler(spec, client, python, validator) {
  const data = Buffer.from(JSON.stringify({client: client.key, validator, argv: spec.sub.split(' ')})).toString('base64');
  const interpreter = /^[\w.-]+$/.test(python) ? python : '"' + python + '"';
  const handler = {type:'command', command: interpreter + ' -c "' + CODEX_HOOK_WRAPPER + '" agentic-sdlc-hook-v1 ' + data,
    timeout:spec.timeout,
    statusMessage: {
      orient: 'SDLC: load project context when the session starts',
      remind: 'SDLC: remind the agent to follow the development protocol',
      verdict: 'SDLC: block edits missing triage or required guide reads',
      constraints: 'SDLC: recall applicable constraints before editing',
      'update-check': 'SDLC: check once a day for a newer skill release',
    }[spec.sub.split(' ')[0]]};
  if (spec.sub === 'orient') handler.additionalContextLimit = 0; // orient itself caps output at 9,500 chars
  return handler;
}
function decodeHookInvocation(command) {
  const middle = ' -c "' + CODEX_HOOK_WRAPPER + '" agentic-sdlc-hook-v1 ';
  const at = String(command || '').indexOf(middle);
  if (at < 1) return null;
  if (!/^[\w.-]+$|^"[^"$`\r\n]+"$/.test(command.slice(0, at))) return null;
  const encoded = command.slice(at + middle.length);
  if (!/^[A-Za-z0-9+/]+={0,2}$/.test(encoded)) return null;
  try {
    const data = JSON.parse(Buffer.from(encoded, 'base64').toString('utf8'));
    if (data.client !== 'codex' || typeof data.validator !== 'string' ||
        !Array.isArray(data.argv) || !data.argv.every(x=>typeof x === 'string') ||
        !['orient','remind','verdict','constraints','update-check'].includes(data.argv[0])) return null;
    return data;
  } catch (_) { return null; }
}
function hookSources(options) {
  const sources = [], targets = [];
  const cwd = options.cwd || process.cwd();
  for (const dir of [options.client.home, path.join(cwd, '.codex')]) {
    for (const name of ['hooks.json', 'config.toml']) {
      const target = path.join(dir, name);
      targets.push(target);
      if (!fs.existsSync(target)) continue;
      try {
        const settings = name.endsWith('.json') ? JSON.parse(fs.readFileSync(target,'utf8').replace(/^\uFEFF/,'')) :
          JSON.parse(execFileSync(options.python,['-c',
            "import json,sys,tomllib;print(json.dumps(tomllib.load(open(sys.argv[1],'rb'))))",target],
            {encoding:'utf8',timeout:5000,stdio:['ignore','pipe','pipe']}));
        if (!settings || typeof settings !== 'object' || Array.isArray(settings) ||
            (settings.hooks !== undefined && (!settings.hooks || typeof settings.hooks !== 'object' || Array.isArray(settings.hooks))))
          return {error:'malformed',target};
        for (const [event, groups] of Object.entries(settings.hooks || {})) {
          // Codex owns this TOML trust ledger; it is metadata, not an event.
          if (name === 'config.toml' && event === 'state') continue;
          if (!Array.isArray(groups)) return {error:'malformed',target};
          for (const group of groups) {
            if (!group || typeof group !== 'object' || Array.isArray(group) ||
                (group.hooks !== undefined && !Array.isArray(group.hooks))) return {error:'malformed',target};
            for (const handler of group.hooks || [group]) {
              if (!handler || typeof handler !== 'object' || Array.isArray(handler) ||
                  ['command','commandWindows','command_windows'].some(key =>
                    handler[key] !== undefined && typeof handler[key] !== 'string')) return {error:'malformed',target};
            }
          }
        }
        if ((settings.features && settings.features.hooks === false) || settings.allow_managed_hooks_only === true)
          return {error:'disabled-by-policy',target};
        sources.push({target,settings});
      } catch (_) { return {error:name.endsWith('.toml') ? 'unverifiable' : 'malformed',target}; }
    }
  }
  return {sources,targets};
}

// Uninstall twin for the constant-command hooks: one {target, event, name} per
// removal, so the uninstaller can say what it removed.
function removeGlobalCommandHooks(removedRoots) {
  const removed = [];
  for (const spec of [REMIND_HOOK, VERDICT_HOOK, RECALL_HOOK, UPDATE_HOOK]) {
    const targets = removeGlobalHookEntries(removedRoots, {
      event: spec.event,
      re: spec.re,
      markerTargets: () => markerTargetsOf(spec),
      markerRemove: (target) => markerRemoveOf(spec, target),
    });
    for (const target of targets) removed.push({ target, event: spec.event, name: spec.name });
  }
  return removed;
}


// F-103: the author's statement, read from the skill's ABOUT.md (its single source).
// Returns '' when the file or its attribution region cannot be read: a credit line
// must never fail an install.
function attributionStatement(skillDir) {
  try {
    const text = fs.readFileSync(path.join(skillDir, 'ABOUT.md'), 'utf8');
    const m = /<!-- attribution:begin -->\r?\n([\s\S]*?)\r?\n<!-- attribution:end -->/.exec(text);
    return m ? m[1].trim() : '';
  } catch (_) { return ''; }
}

module.exports = {
  attributionStatement,
  PACKAGE_ROOT,
  SKILL_SOURCE,
  INSTALLED_SKILL_NAME,
  TEMPLATES_PATH,
  CLIENTS,
  commandExists,
  clientDetected,
  skillTarget,
  wireOrientHook,
  wireRemindHookInto,
  wireGlobalRemindHook,
  wireGlobalVerdictHook,
  wireGlobalRecallHook,
  wireGlobalUpdateHook,
  removeGlobalCommandHooks,
  remindMarkerHas,
  remindMarkerAdd,
  remindHookCommand,
  findRemindHook,
  wireGlobalOrientHook,
  removeGlobalOrientHooks,
  detectPython,
  pathsEqual,
  orientHookCommand,
  copyRecursive,
  loadTemplates,
  templateFor,
};

// Lazy: reading routing.md is deferred to the consumer that actually asks.
Object.defineProperty(module.exports, 'SELF_LENS', { enumerable: true, get: selfLens });
Object.defineProperty(module.exports, 'SIBLING_LENSES', { enumerable: true, get: siblingLenses });

