#!/usr/bin/env node

const fs = require('fs');
const {
  SKILL_SOURCE, CLIENTS, attributionStatement, clientDetected, skillTarget, copyRecursive,
  wireGlobalOrientHook, wireGlobalRemindHook, wireGlobalVerdictHook, wireGlobalRecallHook,
  wireGlobalUpdateHook,
  detectPython,
} = require('./lib');

function installSkill(client) {
  if (!fs.existsSync(SKILL_SOURCE)) {
    console.log(`⚠️  Skill source not found at ${SKILL_SOURCE}; skipping ${client.label} install.`);
    return false;
  }
  const target = skillTarget(client);
  try {
    fs.mkdirSync(target, { recursive: true });
    copyRecursive(SKILL_SOURCE, target);
    console.log(`📦 Installed ${client.label} skill at: ${target}`);
    console.log(`   ${client.reload}`);
    return true;
  } catch (err) {
    console.log(`⚠️  Failed to install ${client.label} skill: ${err.message}`);
    console.log(`   Manual install: copy "${SKILL_SOURCE}" to "${target}".`);
    return false;
  }
}

console.log('\n--- Agentic SDLC Skill Discovery ---');

let detected = false;
for (const client of CLIENTS) {
  if (clientDetected(client)) {
    console.log(`✅ Detected: ${client.label}`);
    detected = true;
    const installed = installSkill(client);
    // F-091 adds definitions for Codex; its separate trust decision stays human.
    // F-042's legacy Claude wiring remains below. Per-hook markers preserve
    // removals, and wiring failures must never abort package installation.
    if (client.key === 'codex' && installed) {
      const python = detectPython();
      for (const [name, wire] of [['orientation', wireGlobalOrientHook], ['reminder', wireGlobalRemindHook],
        ['guide-verdict check', wireGlobalVerdictHook], ['constraint recall', wireGlobalRecallHook],
        ['update check', wireGlobalUpdateHook]]) {
        try {
          const result = wire({client, python});
          console.log(`Codex ${name}: ${result.code}${result.target ? ' (' + result.target + ')' : ''}.`);
        } catch (_) { console.log(`Codex ${name}: configuration failed; existing settings preserved.`); }
      }
      console.log('Configured Codex hooks require human trust. Check the per-hook results above and review them with /hooks in a local Codex session.');
      console.log('Client policy, disabled hooks or cloud orchestration may prevent execution; no trust or policy setting was changed.');
    }
    if (client.key === 'claude' && installed) {
      try {
        // F-046: the per-turn reminder, wired alongside and never instead of
        // the session hook. `orient` decays; this one re-arms one constant line
        // every prompt, and its first duty is the one that was missing -- decide
        // whether the skill governs the work and, if so, load it once, because
        // an unread protocol cannot be applied. Owner-accepted per-turn cost:
        // ai_docs/vision/rulings.md r19.
        const rr = wireGlobalRemindHook({ client, python: detectPython() });
        if (rr.code === 'wired') {
          console.log('🔗 Per-turn protocol reminder wired for every project on this machine');
          console.log(`   (${rr.target}). One constant line per prompt; remove that hook`);
          console.log('   entry to opt out — it will not be re-added.');
        }
        // F-076: the guide-verdict check -- refuses an edit when no guide-router
        // verdict was declared since the user's latest message (F-117; on Codex,
        // in the session), or a guide it names was never read. Silent on projects
        // without guides; owner-accepted cost: ai_docs/vision/rulings.md r34, r85.
        const rv = wireGlobalVerdictHook({ client, python: detectPython() });
        if (rv.code === 'wired') {
          console.log('🔗 Guide-verdict check wired for every project on this machine');
          console.log(`   (${rv.target}). Edits wait for the Rule-Zero router verdict in projects`);
          console.log('   with guides; remove that hook entry to opt out — it will not be re-added.');
        }
        // F-085: the constraint recall -- before an edit of a file bound by a
        // constraint of the open L3 unit the session works on, the agent gets
        // those constraints in its context. Context only, never a decision;
        // silent everywhere else. Per-edit cost: the lines, owner-accepted in
        // REQUEST_working_model.md R12 (b); ~0.25 s per edit, R15.
        const rc = wireGlobalRecallHook({ client, python: detectPython() });
        if (rc.code === 'wired') {
          console.log('🔗 Constraint recall wired for every project on this machine');
          console.log(`   (${rc.target}). In an L3 unit, an edit of a file its constraints bind`);
          console.log('   shows them first; remove that hook entry to opt out — it will not be re-added.');
        }
        // F-113: the daily update check -- at a real session start, one line
        // naming a newer stable release of an installed family skill; the agent
        // asks once and installs only on the person's yes. The person's npm asks
        // its configured registry at most once a day (Vision v12). Owner-accepted
        // cost: REQUEST_skill_update_check.md R4, rulings.md r82.
        const ru = wireGlobalUpdateHook({ client, python: detectPython() });
        if (ru.code === 'wired') {
          console.log('🔗 Daily update check wired for every project on this machine');
          console.log(`   (${ru.target}). Once a day your npm asks its registry whether a newer`);
          console.log('   release of an installed skill exists; nothing installs without your yes.');
          console.log('   Turn it off with: update-check off — or remove that hook entry.');
        }
        const r = wireGlobalOrientHook({ client, python: detectPython() });
        if (r.code === 'wired') {
          console.log('🔗 Session orientation wired for every project on this machine');
          console.log(`   (${r.target}).`);
          console.log('   Agents now start oriented on any project with a docs root; projects');
          console.log('   without one see nothing. To opt out, remove that hook entry — it');
          console.log('   will not be re-added.');
        } else if (r.code === 'broken') {
          console.log('⚠️  A session-orientation hook exists but the validator it names does');
          console.log('   not resolve, so it has been emitting nothing. Correct its command to:');
          console.log(`     ${r.command}`);
        } else if (r.code === 'no-python') {
          console.log('ℹ️  Python not found: session orientation not wired (wire it later per');
          console.log('   ENFORCEMENT.md §4).');
        } else if (r.code === 'malformed' || r.code === 'write-failed'
                   || r.code === 'unsafe-path') {
          console.log(`⚠️  Session orientation not wired (${r.code}). Wire it by hand per`);
          console.log('   ENFORCEMENT.md §4.');
        }
        // already / opted-out / unverifiable / no-validator: silent — an
        // install must not nag (the opt-out is the user's standing choice).
      } catch (e) { /* never fail the install for a convenience */ }
    }
  }
}

if (!detected) {
  console.log('ℹ️  No specific AI CLI detected globally, but you can still use the skill.');
}

console.log('\nTo initialize a project with the SDLC protocol, run:');
console.log('👉 npx agentic-sdlc-init');
const statement = attributionStatement(SKILL_SOURCE);
if (statement) console.log('\n' + statement);
console.log('------------------------------------\n');
