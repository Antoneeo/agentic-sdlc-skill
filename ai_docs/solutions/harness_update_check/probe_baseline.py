"""F-113 baseline probes (Execute-Before-Specify). Run: python probe_baseline.py
Each probe prints PASS/FAIL; --negate flips each expectation to show it can fail."""
import json, re, shutil, subprocess, sys, time, os, tempfile

NEG = "--negate" in sys.argv
# npm resolved as the shipped check resolves it: PATH without the current
# directory (T3), never a shell.
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)),
                                "..", "..", "..", "skills", "agentic-sdlc-skill", "scripts"))
import sdlc_core  # noqa: E402
NPM = sdlc_core._update_npm()
if NPM is None:
    sys.exit("npm not found on PATH")
STABLE = re.compile(r"^(\d+)\.(\d+)\.(\d+)$")

def report(name, ok, detail):
    ok = (not ok) if NEG else ok
    print(("PASS" if ok else "FAIL"), name, "-", detail)

def view(pkg, extra=()):
    t = time.time()
    r = subprocess.run([NPM, "view", pkg, "versions", "--json", *extra],
                       capture_output=True, text=True, timeout=60)
    return r, time.time() - t

# A: online answer is a JSON list of versions
r, dt = view("@antoneeo/agentic-sdlc-skill")
vs = json.loads(r.stdout) if r.returncode == 0 else []
report("A online versions list", r.returncode == 0 and "1.61.0" in vs, f"rc={r.returncode} n={len(vs)} {dt:.1f}s")

# B: course publishes only prereleases -> no stable release exists
r, _ = view("@antoneeo/course-creator")
cv = json.loads(r.stdout) if r.returncode == 0 else []
stable = [v for v in cv if STABLE.match(v)]
report("B course has no stable release", r.returncode == 0 and cv and not stable, f"n={len(cv)} stable={stable}")

# C: unreachable registry fails non-zero, quickly
r, dt = view("@antoneeo/kb-agentic-skill", ("--registry", "http://127.0.0.1:9/", "--fetch-retries=0"))
report("C offline fails fast", r.returncode != 0 and dt < 15, f"rc={r.returncode} {dt:.1f}s")

# D: a detached child outlives a parent that returns at once
d = tempfile.mkdtemp()
flag = os.path.join(d, "done")
child = f"import time;time.sleep(3);open(r'{flag}','w').write('x')"
parent = ("import subprocess,sys,os\n"
          "f=0x00000008|0x00000200 if os.name=='nt' else 0\n"
          f"subprocess.Popen([sys.executable,'-c',{child!r}],stdin=subprocess.DEVNULL,stdout=subprocess.DEVNULL,"
          "stderr=subprocess.DEVNULL,creationflags=f,start_new_session=os.name!='nt',close_fds=True)\n")
t = time.time()
subprocess.run([sys.executable, "-c", parent], capture_output=True, timeout=30)
dt = time.time() - t
time.sleep(4)
report("D detached child survives, parent returns <1s", dt < 1 and os.path.exists(flag), f"parent {dt:.2f}s child_done={os.path.exists(flag)}")
