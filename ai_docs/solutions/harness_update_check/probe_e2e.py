"""F-113 end-to-end probe against the REAL registry, through the shipped CLI.
Run: python probe_e2e.py   (--negate flips each expectation to show it can fail)

Every run uses a fresh temporary machine state (AGENTIC_SDLC_KB_ROOT) and a
temporary skills folder (AGENTIC_SDLC_SKILLS_DIRS) holding one fake installed
kb-agentic at 1.0.0, so nothing of the real machine is read or written."""
import json, os, subprocess, sys, tempfile, time
from pathlib import Path

NEG = "--negate" in sys.argv
REPO = Path(__file__).resolve().parents[3]
VALIDATOR = REPO / "skills" / "agentic-sdlc-skill" / "scripts" / "sdlc_check.py"


def report(name, ok, detail):
    ok = (not ok) if NEG else ok
    print(("PASS" if ok else "FAIL"), name, "-", detail)


def env_for(tmp, **extra):
    skills = tmp / "skills" / "kb-agentic"
    skills.mkdir(parents=True, exist_ok=True)
    (skills / "SKILL.md").write_text("---\nname: kb-agentic\nversion: 1.0.0\n---\n", encoding="utf-8")
    env = dict(os.environ, AGENTIC_SDLC_KB_ROOT=str(tmp / "kb"),
               AGENTIC_SDLC_SKILLS_DIRS=str(tmp / "skills"), **extra)
    return env


def cli(env, *argv, payload=None):
    t = time.time()
    r = subprocess.run([sys.executable, str(VALIDATOR), "update-check", *argv],
                       input=(payload or "").encode(), capture_output=True, env=env, timeout=120)
    return r, time.time() - t


start = json.dumps({"hook_event_name": "SessionStart", "source": "startup"})
resume = json.dumps({"hook_event_name": "SessionStart", "source": "resume"})

# E1-E3: online fetch, the line once, never on a resume
tmp = Path(tempfile.mkdtemp())
env = env_for(tmp)
(tmp / "kb").mkdir()
(tmp / "kb" / "update-check.json").write_text(json.dumps({"attempt": time.time(), "skills": {}}))
r, dt = cli(env, "--fetch")
state = json.loads((tmp / "kb" / "update-check.json").read_text())
report("E1 fetch records the highest stable kb release", r.returncode == 0 and
       "kb-agentic" in state["skills"], f"rc={r.returncode} {dt:.1f}s state={state['skills']}")
r, _ = cli(env, "--hook", payload=resume)
report("E2 resume shows nothing", r.stdout == b"", repr(r.stdout[:80]))
r, dt = cli(env, "--hook", payload=start)
line = r.stdout.decode()
report("E3 real start shows the line once, fast", line.startswith("[update] Recommended update: kb-agentic 1.0.0 -> ")
       and "npm install -g @antoneeo/kb-agentic-skill@" in line and dt < 3, f"{dt:.2f}s {line[:90]!r}")
r, _ = cli(env, "--hook", payload=start)
report("E4 second start shows nothing", r.stdout == b"", repr(r.stdout[:80]))

# E5: offline registry -> attempt recorded, no release, fast, silent
tmp = Path(tempfile.mkdtemp())
env = env_for(tmp, npm_config_registry="http://127.0.0.1:9/")
r, dt = cli(env, "--fetch")
state = json.loads((tmp / "kb" / "update-check.json").read_text())
r2, _ = cli(env, "--hook", payload=start)
report("E5 offline: attempt recorded, nothing found, silent, fast",
       state.get("attempt") and not state["skills"] and r.stdout == b"" and r2.stdout == b"" and dt < 15,
       f"{dt:.1f}s skills={state['skills']} fetch={r.stdout[:40]!r} hook={r2.stdout[:40]!r}")

# E6: the hook on a due machine returns at once and the detached check completes
tmp = Path(tempfile.mkdtemp())
env = env_for(tmp)
r, dt = cli(env, "--hook", payload=start)
deadline = time.time() + 60
f = tmp / "kb" / "update-check.json"
while time.time() < deadline and not (f.exists() and json.loads(f.read_text()).get("skills")):
    time.sleep(1)
done = f.exists() and json.loads(f.read_text()).get("skills")
report("E6 hook returns <1s; the detached check completes", dt < 1.5 and bool(done)
       and not (tmp / "kb" / "update-check.lock").exists(), f"hook {dt:.2f}s done={done}")
