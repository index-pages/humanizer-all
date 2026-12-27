#!/usr/bin/env python3
"""Check every language pack against its sample texts.

For each language: the rule pack loads and every rule compiles, the human
sample gives no hits, the edited sample gives at most two, the machine
sample gives many, and freeze.py finds no lost number or link between the
machine sample and its edit. Standard library only.

    python3 tests/run.py
"""
import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCAN = str(ROOT / "scripts" / "scan.py")
FREEZE = str(ROOT / "scripts" / "freeze.py")
# Samples written in a variety other than the pack's main one.
VARIANTS = {("pt", "-pt"): "pt", ("no", "nynorsk"): "nn"}


def run(args):
    return subprocess.run([sys.executable] + args, capture_output=True,
                          text=True, encoding="utf-8")


def hits(lang, path):
    args = [SCAN, "--lang", lang, "--json", str(path)]
    for (code, mark), variant in VARIANTS.items():
        if lang == code and mark in path.stem:
            args += ["--variant", variant]
    done = run(args)
    if done.stderr.strip():
        return None, done.stderr.strip()
    data = json.loads(done.stdout)
    return sum(f["count"] for f in data["findings"]), ""


def main():
    failed = 0
    langs = sorted(p.stem for p in (ROOT / "rules").glob("*.json")
                   if not p.stem.startswith("_"))
    for lang in langs:
        problems = []
        if not (ROOT / "references" / (lang + ".md")).is_file():
            problems.append("no reference file")
        folder = ROOT / "tests" / lang
        counts = {}
        for path in sorted(folder.glob("*.txt")):
            count, err = hits(lang, path)
            if err:
                problems.append("%s: %s" % (path.name, err))
                continue
            counts[path.stem] = count
            kind = path.stem.split("-")[0]
            if kind in ("human", "nynorsk") and count:
                problems.append("%s: %d hits, expected 0" % (path.name, count))
            if kind == "edited" and count > 2:
                problems.append("%s: %d hits, expected 2 at most"
                                % (path.name, count))
            if kind == "machine" and count < 10:
                problems.append("%s: only %d hits" % (path.name, count))
        for name in ("machine", "human", "edited"):
            if name not in counts:
                problems.append("missing %s.txt" % name)
        done = run([FREEZE, "--lang", lang, str(folder / "machine.txt"),
                    str(folder / "edited.txt")])
        if done.returncode != 0 or not done.stdout.startswith("humanizer-all"):
            problems.append("freeze: " + done.stdout.strip()[:200])
        failed += bool(problems)
        print("%-8s %s  %s" % (
            lang, "FAIL" if problems else "ok",
            "; ".join(problems) or "machine %s, human %s, edited %s" % (
                counts.get("machine"), counts.get("human"),
                counts.get("edited"))))
    print("%d languages, %d failed" % (len(langs), failed))
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
