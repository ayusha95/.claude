#!/usr/bin/env python3
"""
coverage.py -- prove that no line of the source notes was skipped.

The learner's core anxiety is "did we quietly drop something?". Good intentions
don't answer that; a line ledger does. Every topic claims a range of line
numbers from raw_text.md, and this script reports any line no topic claimed.

Usage:
    python coverage.py init  <unit_folder>              # create empty ledger
    python coverage.py claim <unit_folder> --topic "2.2 Bayes" --lines 12-31
    python coverage.py check <unit_folder>              # report gaps
    python coverage.py check <unit_folder> --strict     # exit 1 if any gap

The ledger lives at <unit_folder>/coverage.json.
"""

import argparse
import json
import os
import re
import sys

LEDGER = "coverage.json"


def ledger_path(folder):
    return os.path.join(folder, LEDGER)


def total_lines(folder):
    path = os.path.join(folder, "raw_text.md")
    if not os.path.exists(path):
        sys.exit(f"No raw_text.md in {folder}. Run split_units.py --split first.")
    n = 0
    with open(path) as fh:
        for line in fh:
            m = re.match(r"^(\d{4})\|", line)
            if m:
                n = max(n, int(m.group(1)))
    return n


def load(folder):
    p = ledger_path(folder)
    if not os.path.exists(p):
        sys.exit(f"No ledger. Run: coverage.py init {folder}")
    with open(p) as fh:
        return json.load(fh)


def save(folder, data):
    with open(ledger_path(folder), "w") as fh:
        json.dump(data, fh, indent=2)


def parse_range(s):
    m = re.match(r"^\s*(\d+)\s*-\s*(\d+)\s*$", s)
    if m:
        a, b = int(m.group(1)), int(m.group(2))
        if a > b:
            sys.exit(f"Bad range {s}: start after end")
        return a, b
    if s.strip().isdigit():
        v = int(s)
        return v, v
    sys.exit(f"Bad range '{s}'. Use 12-31 or 12.")


def cmd_init(args):
    n = total_lines(args.folder)
    save(args.folder, {"unit_folder": os.path.abspath(args.folder),
                       "total_lines": n, "topics": []})
    print(f"Ledger created: {n} content lines to cover.")


def cmd_claim(args):
    data = load(args.folder)
    a, b = parse_range(args.lines)
    if b > data["total_lines"]:
        sys.exit(f"Line {b} is past end of unit ({data['total_lines']}).")
    for t in data["topics"]:
        if t["topic"] == args.topic:
            t["start"], t["end"] = a, b
            break
    else:
        data["topics"].append({"topic": args.topic, "start": a, "end": b,
                               "taught": bool(args.taught)})
    data["topics"].sort(key=lambda t: t["start"])
    save(args.folder, data)
    print(f"Claimed lines {a}-{b} for '{args.topic}'.")


def cmd_check(args):
    data = load(args.folder)
    n = data["total_lines"]
    covered = set()
    overlaps = []
    for t in data["topics"]:
        rng = set(range(t["start"], t["end"] + 1))
        if covered & rng:
            overlaps.append(t["topic"])
        covered |= rng

    missing = sorted(set(range(1, n + 1)) - covered)
    gaps = []
    for ln in missing:
        if gaps and ln == gaps[-1][1] + 1:
            gaps[-1][1] = ln
        else:
            gaps.append([ln, ln])

    pct = 100.0 * len(covered) / n if n else 100.0
    untaught = [t["topic"] for t in data["topics"] if not t.get("taught")]

    print(f"Unit: {data['unit_folder']}")
    print(f"Lines covered : {len(covered)}/{n}  ({pct:.1f}%)")
    print(f"Topics        : {len(data['topics'])}  "
          f"({len(data['topics']) - len(untaught)} taught, {len(untaught)} pending)")
    if overlaps:
        print(f"Overlapping   : {', '.join(overlaps)}  (usually fine -- shared context)")
    if gaps:
        print(f"\nUNCLAIMED LINES ({len(missing)}):")
        for a, b in gaps:
            print(f"  {a}-{b}" if a != b else f"  {a}")
        print("\nRead these ranges in raw_text.md. Either fold them into an existing "
              "topic, add a new topic, or claim them under a 'front-matter' topic if "
              "they are headers/page numbers.")
    else:
        print("\nNo gaps. Every line is claimed by a topic.")
    if untaught:
        print(f"\nStill to teach: {', '.join(untaught)}")

    if args.strict and (gaps or untaught):
        return 1
    return 0


def main():
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)

    p = sub.add_parser("init"); p.add_argument("folder"); p.set_defaults(fn=cmd_init)

    p = sub.add_parser("claim")
    p.add_argument("folder")
    p.add_argument("--topic", required=True)
    p.add_argument("--lines", required=True, help="e.g. 12-31")
    p.add_argument("--taught", action="store_true")
    p.set_defaults(fn=cmd_claim)

    p = sub.add_parser("check")
    p.add_argument("folder")
    p.add_argument("--strict", action="store_true")
    p.set_defaults(fn=cmd_check)

    args = ap.parse_args()
    return args.fn(args) or 0


if __name__ == "__main__":
    sys.exit(main())
