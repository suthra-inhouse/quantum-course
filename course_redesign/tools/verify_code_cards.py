"""Checks every code card in the rendered Beginner lessons against what this machine can actually run.

Run from quantum-course/:  python course_redesign/tools/verify_code_cards.py
For each scene with a `code` field (rendered scene files): language, imports, and one of
  executed_match / executed_mismatch / executed_error   (self-contained Python that needs only the standard library)
  blocked_missing_package                                (imports a package not installed here, e.g. qiskit, numpy)
  blocked_fragment                                       (uses names defined in an earlier card, e.g. qc, np)
  not_python                                             (bash, OpenQASM, pseudocode: not executed)
The expected output is taken only from the card's own comments ("# prints: ...", "# {...}", "# -> ...").
Writes course_redesign/qa/code-cards.json. Nothing is installed and no lesson file is changed.
"""
from __future__ import annotations

import importlib.util
import json
import os
import re
import subprocess
import sys
import tempfile

INV = json.load(open("interaction_design/course-topic-inventory.json", encoding="utf-8"))
EXPECT = re.compile(r"#\s*(?:prints:?|->|→|output:?)?\s*(.+)$")


def scenes_of(p):
    d = json.load(open(p, encoding="utf-8"))
    return d["scenes"] if isinstance(d, dict) else d


def main():
    rows = []
    for m in INV["modules"]:
        for c in m["classes"]:
            for s in scenes_of(c["sceneFile"]):
                if not s.get("code"):
                    continue
                code = s["code"] if isinstance(s["code"], str) else "\n".join(s["code"])
                lang = (s.get("language") or "").lower()
                imports = sorted(set(re.findall(r"^\s*(?:from|import)\s+([\w]+)", code, re.M)))
                row = {"classId": c["classId"], "sceneId": s["id"], "sceneFile": c["sceneFile"], "language": lang or None,
                       "imports": imports, "lines": code.count("\n") + 1}
                if lang not in ("python", "py", ""):
                    row["status"] = "not_python"
                elif missing := [i for i in imports if importlib.util.find_spec(i) is None]:
                    row["status"] = "blocked_missing_package"
                    row["missing"] = missing
                elif [n for n in set(re.findall(r"\b(qc|np|plt|backend|sim|job|result|counts|circuit|service)\b\.", code))
                      if not re.search(rf"^\s*(def\s+\w+\(.*\b{n}\b|{n}\s*=|import .* as {n}\b)", code, re.M)]:
                    row["status"] = "blocked_fragment"
                else:
                    with tempfile.TemporaryDirectory() as d:
                        f = os.path.join(d, "card.py")
                        open(f, "w", encoding="utf-8").write(code)
                        r = subprocess.run([sys.executable, "-I", f], capture_output=True, text=True, timeout=20, cwd=d)
                    out = r.stdout.strip()
                    row["stdout"] = out
                    exp = [EXPECT.search(l).group(1).strip() for l in code.splitlines() if l.strip().startswith("#") or "# " in l]
                    exp = [e for e in exp if e and not re.match(r"^(a |an |the |or:|later|confirm|activate)", e, re.I)]
                    row["expectedComments"] = exp
                    if r.returncode != 0 and "NameError" in r.stderr:
                        row["status"] = "blocked_fragment"  # uses a name an earlier card (or an import) defines
                        row["undefined"] = re.findall(r"name '(\w+)' is not defined", r.stderr)
                    elif r.returncode != 0:
                        row["status"] = "executed_error"
                        row["stderr"] = r.stderr.strip()[-300:]
                    else:
                        norm = lambda t: re.sub(r"\s+", "", t)
                        # "a, then b" in a comment means two printed lines, in that order
                        parts = lambda e: [norm(x) for x in re.split(r",?\s*then\s+", e) if x.strip()]
                        ok = any(e and all(x in norm(out) for x in parts(e)) for e in exp) or (not exp and out)
                        row["status"] = "executed_match" if ok else "executed_mismatch"
                rows.append(row)
    os.makedirs("course_redesign/qa", exist_ok=True)
    with open("course_redesign/qa/code-cards.json", "w", encoding="utf-8", newline="\n") as f:
        json.dump({"python": sys.version.split()[0], "cards": rows}, f, ensure_ascii=False, indent=1)
    from collections import Counter
    print(len(rows), dict(Counter(r["status"] for r in rows)))
    for r in rows:
        if r["status"].startswith("executed"):
            print(r["classId"], r["sceneId"], r["status"], "|", r.get("stdout", "")[:80], "|", r.get("expectedComments"))


if __name__ == "__main__":
    main()
