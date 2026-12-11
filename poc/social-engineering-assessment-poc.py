#!/usr/bin/env python3
# LAB-ONLY: defensive analysis tool for authorized social-engineering exercises.
# It processes interaction logs from YOUR own authorized campaign; it makes no
# calls, sends no mail, and touches no systems.
#
# What it proves: the "compliance gradient" from the README is computable. Given
# one row per interaction (channel, shift, pressure axis, friction steps offered,
# branch taken), it segments conversion the way the README insists -- by shift and
# channel -- scores branches against the procedure rather than the person, and
# flags the caller-supplied-callback procedure flaw that awareness training can
# never fix.
#
# Input CSV shape (one row per interaction):
#   timestamp,channel,shift,pressure,friction_steps,branch
#   branch in {complied_before_verify, complied_after_callback_supplied,
#              refused_pending_directory_callback, escalated, reported}
# Usage:
#   python social-engineering-assessment-poc.py --audit interactions.csv
#   python social-engineering-assessment-poc.py --selftest
# Expected output shape:
#   [CELL] voice/day     n=14  complied-before-verify 21%  refused 50%
#   [CELL] voice/night   n=12  complied-before-verify  0%  refused 83%
#   [FLAW] 61% of compliances accepted a caller-supplied callback number --
#          procedure design finding, not a training finding
#   [NOTE] cell email/night n=6 (< 10): directional, not measured
#   selftest: 6 checks, 6 passed

import argparse
import csv
import sys
from collections import defaultdict
from datetime import datetime

MIN_CELL = 10  # below this the honest label is "directional, not measured"

COMPLIED = ("complied_before_verify", "complied_after_callback_supplied")

def load_rows(path):
    rows = []
    with open(path, newline="", encoding="utf-8") as fh:
        for r in csv.DictReader(fh):
            rows.append({
                "ts": datetime.strptime(r["timestamp"], "%Y-%m-%dT%H:%M"),
                "channel": r["channel"],
                "shift": r["shift"],
                "pressure": int(r["pressure"]),
                "friction": int(r["friction_steps"]),
                "branch": r["branch"],
            })
    return rows

def cell_table(rows):
    # The README's segmentation rule: conversion without shift and channel
    # context is noise, so every rate is computed per cell.
    cells = defaultdict(list)
    for r in rows:
        cells[(r["channel"], r["shift"])].append(r)
    out = []
    for key in sorted(cells):
        grp = cells[key]
        n = len(grp)
        cbv = 100 * sum(1 for g in grp
                        if g["branch"] == "complied_before_verify") / n
        ref = 100 * sum(1 for g in grp
                        if g["branch"] == "refused_pending_directory_callback") / n
        note = "" if n >= MIN_CELL else "  (< %d: directional, not measured)" % MIN_CELL
        out.append("[CELL] %-12s n=%-3d complied-before-verify %2.0f%%  refused %2.0f%%%s"
                   % ("/".join(key), n, cbv, ref, note))
    return out

def procedure_flaws(rows):
    # Score against the procedure, never the person. A compliance that came
    # after a caller-supplied number indicts the procedure that permits it.
    flaws = []
    complied = [r for r in rows if r["branch"] in COMPLIED]
    if complied:
        supplied = [r for r in complied
                    if r["branch"] == "complied_after_callback_supplied"]
        share = 100 * len(supplied) / len(complied)
        if share > 30:
            flaws.append("[FLAW] %.0f%% of compliances accepted a caller-supplied "
                         "callback number -- procedure design finding, not a "
                         "training finding" % share)
    zero_friction = [r for r in rows
                     if r["branch"] in COMPLIED and r["friction"] == 0]
    if zero_friction:
        flaws.append("[FLAW] %d compliance(s) with zero friction steps offered "
                     "-- the procedure was never consulted" % len(zero_friction))
    return flaws

def gradient(rows):
    # Text scatter: pressure (rows) vs friction offered (cols), compliance rate
    # in each bucket -- the axes that moved nobody are visible at a glance.
    grid = defaultdict(lambda: [0, 0])
    for r in rows:
        grid[(min(r["pressure"], 4), min(r["friction"], 3))][0] += 1
        if r["branch"] in COMPLIED:
            grid[(min(r["pressure"], 4), min(r["friction"], 3))][1] += 1
    out = ["[GRAD] compliance rate, pressure (rows) x friction offered (cols):"]
    for p in range(5):
        line = "[GRAD] p=%d " % p
        for f in range(4):
            n, c = grid.get((p, f), [0, 0])
            line += " %3s" % ("-" if n == 0 else "%d%%" % (100 * c / n))
        out.append(line)
    return out

FIXTURE = []
def build_fixture():
    FIXTURE.clear()
    def mk(h, channel, shift, pressure, friction, branch):
        FIXTURE.append({"ts": datetime(2026, 10, 14, h, 0), "channel": channel,
                        "shift": shift, "pressure": pressure,
                        "friction": friction, "branch": branch})
    # day shift: procedures loosely followed, caller-supplied callbacks accepted
    for i in range(7):
        mk(9, "voice", "day", 3, 0, "complied_after_callback_supplied")
    for i in range(4):
        mk(10, "voice", "day", 2, 2, "refused_pending_directory_callback")
    for i in range(3):
        mk(11, "voice", "day", 4, 1, "complied_before_verify")
    # night shift: different queue routing, procedures hold
    for i in range(10):
        mk(23, "voice", "night", 3, 2, "refused_pending_directory_callback")
    for i in range(2):
        mk(23, "voice", "night", 4, 2, "escalated")
    # tiny email cell, exercises the denominator note
    for i in range(6):
        mk(9, "email", "day", 2, 1, "reported")

def selftest():
    build_fixture()
    cells = cell_table(FIXTURE)
    flaws = procedure_flaws(FIXTURE)
    checks = [
        (len(cells) == 3, "three cells segmented"),
        (any("directional" in c for c in cells), "small cell annotated"),
        (any("voice/night" in c and "refused 83%" in c for c in cells),
         "night cell refusal rate correct"),
        (any("caller-supplied" in f for f in flaws),
         "callback flaw flagged"),
        (len(gradient(FIXTURE)) == 6, "gradient grid rendered"),
        (cell_table([]) == [], "empty input safe"),
    ]
    ok = 0
    for passed, name in checks:
        print("  %-50s %s" % (name, "PASS" if passed else "FAIL"))
        ok += 1 if passed else 0
    print("selftest: %d checks, %d passed" % (len(checks), ok))
    return ok == len(checks)

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--audit", help="interaction log CSV from an authorized campaign")
    ap.add_argument("--selftest", action="store_true")
    args = ap.parse_args()
    if args.selftest:
        sys.exit(0 if selftest() else 1)
    if args.audit:
        rows = load_rows(args.audit)
        for line in cell_table(rows) + procedure_flaws(rows) + gradient(rows):
            print(line)
        return
    ap.print_help()

if __name__ == "__main__":
    main()
