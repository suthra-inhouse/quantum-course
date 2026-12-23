"""Installs the staged rollout fixes (course_redesign/implementation/files/) into the working tree.

Run from quantum-course/ when no render or voice job is running:
    python course_redesign/implementation/apply_staged.py            # check only (default): what would change
    python course_redesign/implementation/apply_staged.py --apply    # install

Safety:
  - each target must still have the hash recorded when the fix was staged (base.sha256); if another session changed it
    since, that file is refused (re-stage the fix on top of the new version first)
  - refuses while render_masterclass.ts, edge_voice.ts, apply_interactions.ts or lipsync.py is running
  - the replaced files are copied to course_redesign/implementation/replaced/<time>/ first
"""
import hashlib
import os
import shutil
import subprocess
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
FILES = os.path.join(HERE, "files")
NEW = ["src/remotion/brand/presenterE1.ts"]  # new files: must not exist yet, or equal the staged copy


def sha(p):
    return hashlib.sha256(open(p, "rb").read()).hexdigest()


def busy():
    if os.name != "nt":
        return []
    out = subprocess.run(["powershell", "-NoProfile", "-Command",
                          "Get-CimInstance Win32_Process | ForEach-Object { $_.CommandLine }"], capture_output=True, text=True).stdout
    return [l.strip()[:120] for l in out.splitlines() if any(k in l for k in ("render_masterclass", "edge_voice", "apply_interactions", "lipsync.py", "render_redesign_v24"))]


def main():
    apply = "--apply" in sys.argv
    base = {}
    for line in open(os.path.join(HERE, "base.sha256"), encoding="utf-8"):
        h, p = line.split(None, 1)
        base[p.strip().lstrip("*")] = h
    plan, refused = [], []
    for rel, h in base.items():
        if not os.path.exists(rel):
            refused.append(f"{rel}: missing in the working tree")
        elif sha(rel) != h:
            refused.append(f"{rel}: changed since the fix was staged (expected {h[:12]}, found {sha(rel)[:12]})")
        else:
            plan.append(rel)
    for rel in NEW:
        if os.path.exists(rel) and sha(rel) != sha(os.path.join(FILES, rel)):
            refused.append(f"{rel}: exists and differs from the staged new file")
        else:
            plan.append(rel)
    for r in plan:
        print("will install " + r)
    for r in refused:
        print("REFUSED      " + r)
    running = busy()
    for r in running:
        print("RUNNING      " + r)
    if not apply:
        print("check only; run with --apply to install")
        return 0
    if refused or running:
        print("nothing installed: resolve the refused files / wait for the running jobs")
        return 1
    bak = os.path.join(HERE, "replaced", time.strftime("%Y-%m-%d_%H-%M-%S"))
    for rel in plan:
        if os.path.exists(rel):
            os.makedirs(os.path.dirname(os.path.join(bak, rel)), exist_ok=True)
            shutil.copy2(rel, os.path.join(bak, rel))
        os.makedirs(os.path.dirname(rel) or ".", exist_ok=True)
        shutil.copy2(os.path.join(FILES, rel), rel)
        print("installed " + rel)
    print(f"previous versions in {bak}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
