"""Checks every code card in the rendered Beginner lessons against what this machine can actually run.

Run from quantum-course/:  python course_redesign/tools/verify_code_cards.py
For each scene with a `code` field (rendered scene files): language, imports, and one of
  executed_match / executed_mismatch / executed_error   (self-contained Python that needs only the standard library)
  blocked_missing_package                                (imports a package not installed here, e.g. qiskit, numpy)
  blocked_fragment                                       (uses names defined in an earlier card, e.g. qc, np)
  not_python                                             (bash, OpenQASM, pseudocode: not executed)
The expected output is taken only from the card's own comments ("# prints: ...", "# {...}", "# -> ...").
Writes course_redesign/qa/code-cards.json. No lesson file is changed.

Packages (decision D7, 2026-12-23): Qiskit, Qiskit Aer, NumPy and matplotlib are installed in an isolated folder
(tools/codecheck/site, versions in course_redesign/tools/codecheck-requirements.txt). Run with the uv Python 3.11:
    CODECHECK_SITE=tools/codecheck/site <uv python 3.11> course_redesign/tools/verify_code_cards.py
A card that uses names from an earlier card of the same class runs after those earlier cards (output compared
only after a marker): status executed_* with "ranWithEarlierCards": true.
Cards that import qiskit_ibm_runtime need an IBM Quantum account and are never run: blocked_needs_ibm_account.
"""
from __future__ import annotations

import importlib.util
import json
import os
import re
import subprocess
import sys
import tempfile

SITE = os.environ.get("CODECHECK_SITE")
if SITE:
    SITE = os.path.abspath(SITE)
    sys.path.insert(0, SITE)
MARK = "@@CARD-OUTPUT@@"
INV = json.load(open("interaction_design/course-topic-inventory.json", encoding="utf-8"))
EXPECT = re.compile(r"#\s*(?:prints:?|->|→|output:?)?\s*(.+)$")


def scenes_of(p):
    d = json.load(open(p, encoding="utf-8"))
    return d["scenes"] if isinstance(d, dict) else d


def run(code, d):
    f = os.path.join(d, "card.py")
    open(f, "w", encoding="utf-8").write(code)
    boot = f"import sys, runpy; sys.stdout.reconfigure(encoding='utf-8'); sys.path.insert(0, {SITE!r}); runpy.run_path({f!r}, run_name='__main__')" if SITE else None
    cmd = [sys.executable, "-I", "-c", boot] if boot else [sys.executable, "-I", f]
    env = {**os.environ, "MPLBACKEND": "Agg", "PYTHONIOENCODING": "utf-8"}
    return subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=120, cwd=d, env=env)


def main():
    rows = []
    for m in INV["modules"]:
        for c in m["classes"]:
            earlier = []  # earlier Python cards of this class, used as setup for fragments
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
                elif "qiskit_ibm_runtime" in imports:
                    row["status"] = "blocked_needs_ibm_account"
                elif missing := [i for i in imports if importlib.util.find_spec(i) is None]:
                    row["status"] = "blocked_missing_package"
                    row["missing"] = missing
                else:
                    frag = bool([n for n in set(re.findall(r"\b(qc|np|plt|backend|sim|job|result|counts|circuit|service)\b\.", code))
                                 if not re.search(rf"^\s*(def\s+\w+\(.*\b{n}\b|{n}\s*=|import .* as {n}\b)", code, re.M)])
                    with tempfile.TemporaryDirectory() as d:
                        r = run(code, d)
                        if frag or (r.returncode != 0 and "NameError" in r.stderr):
                            if earlier:
                                r = run("\n".join(earlier) + f"\nprint({MARK!r})\n" + code, d)
                                row["ranWithEarlierCards"] = True
                                r.stdout = r.stdout.split(MARK, 1)[-1]
                    # a comment "counts -> {...}" on a card that only builds the circuit: simulate the circuit to check the claim
                    claim = re.search(r"counts\s*->\s*(\{[^}]*\})", code)
                    circ = re.findall(r"^\s*(\w+)\s*=\s*QuantumCircuit\(", "\n".join(earlier + [code]), re.M)
                    if claim and circ and r.returncode == 0 and "get_counts" not in code:
                        sim = (f"\nfrom qiskit import transpile as _t\nfrom qiskit_aer import AerSimulator as _A\n_b = _A()\n"
                               f"print({MARK!r}, dict(_b.run(_t({circ[-1]}, _b), shots=1024, seed_simulator=7).result().get_counts()))")
                        with tempfile.TemporaryDirectory() as d:
                            r2 = run("\n".join(earlier + [code]) + sim if row.get("ranWithEarlierCards") else code + sim, d)
                        row["simulatedCounts"] = r2.stdout.split(MARK, 1)[-1].strip() if r2.returncode == 0 else ("error: " + r2.stderr.strip()[-200:])
                        row["claimedCounts"] = claim.group(1)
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
                    elif "claimedCounts" in row:
                        ok = row["simulatedCounts"].replace(" ", "") == row["claimedCounts"].replace(" ", "")
                        row["status"] = "executed_match" if ok else "executed_mismatch"
                        row["comparedWith"] = "simulated counts (AerSimulator, 1024 shots, seed 7)"
                    elif not out:
                        row["status"] = "executed_no_output"  # ran without error and prints nothing (builds a circuit)
                    elif not [e for e in exp if re.search(r"[\d{\[]|True|False", e)]:
                        row["status"] = "executed_no_stated_output"  # ran without error; its comments state no output to compare
                    else:
                        # floats compared after rounding to 6 decimals (0.4999999999999999 == 0.5)
                        rnd = lambda t: re.sub(r"\d+\.\d{7,}", lambda m: f"{round(float(m.group()), 6):g}", t)
                        norm = lambda t: re.sub(r"\s+", "", rnd(t))
                        # "a, then b" in a comment means two printed lines, in that order
                        parts = lambda e: [norm(x) for x in re.split(r",?\s*then\s+", e) if x.strip()]
                        ok = any(e and all(x in norm(out) for x in parts(e)) for e in exp) or (not exp and out)
                        row["status"] = "executed_match" if ok else "executed_mismatch"
                if lang in ("python", "py", "") and row.get("status", "").startswith("executed"):
                    earlier.append(code)
                elif lang in ("python", "py", "") and row.get("status") == "blocked_fragment":
                    earlier.append(code)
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
