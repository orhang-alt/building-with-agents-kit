#!/usr/bin/env python3
"""A size ratchet, from "Building Software with Agents".

The idea (Chapter 10): give the files that tend to bloat a line *budget* =
baseline + a small allowance, and fail CI when a file exceeds it. The allowance
is room for a few well-factored features, far less than one badly-factored one.
When you spend the allowance, extract code and RE-BASELINE DOWN in the same
commit. Raising an allowance requires a written rationale in the diff. The
ratchet only clicks one way: counts may shrink freely, never grow silently.

Run:  python gates/ratchet.py        # exits non-zero if any file is over budget
"""
import sys, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# baseline = the agreed current size; allowance = breathing room before you must
# extract. Seeded here for the reference app; in a real project these are the
# files that grow without bound (a UI entry point, a backend facade).
BASELINES = {
    "reference-app/ui/main.js":              18,
    "reference-app/ui/signal-bus.js":        16,
    "reference-app/backend/composition_root.py": 15,
}
ALLOWANCES = {
    "reference-app/ui/main.js":              40,
    "reference-app/ui/signal-bus.js":        20,
    "reference-app/backend/composition_root.py": 20,
}


def count(path):
    with open(path, encoding="utf-8") as fh:
        return sum(1 for _ in fh)


def main():
    over, hints = [], []
    for rel, base in BASELINES.items():
        path = os.path.join(ROOT, rel)
        if not os.path.exists(path):
            print("ratchet: missing %s" % rel); over.append(rel); continue
        actual = count(path)
        budget = base + ALLOWANCES.get(rel, 0)
        flag = "OVER" if actual > budget else "ok"
        print("  %-44s %4d / %4d  %s" % (rel, actual, budget, flag))
        if actual > budget:
            over.append(rel)
        elif actual <= base - 100:
            hints.append((rel, actual))
    for rel, actual in hints:
        print("hint: %s dropped well under baseline (%d); re-baseline down to lock it in"
              % (rel, actual))
    if over:
        print("\nratchet FAILED: %d file(s) over budget — extract code, do not raise the gate"
              % len(over))
        sys.exit(1)
    print("\nratchet ok: all files within budget")


if __name__ == "__main__":
    main()
