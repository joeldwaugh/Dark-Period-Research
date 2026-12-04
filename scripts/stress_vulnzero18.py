#!/usr/bin/env python3
"""Stress-test the 'vulnzero18' scenario: which assumptions does an ~18-month close depend on?"""
import csv, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]; sys.path.insert(0, str(ROOT / "model"))
import dark_period_model as M
cfg = M.load(); m = cfg["measured"]; base = dict(cfg["assumptions"]["vulnzero18"]); run = cfg["run"]
cases = [("base case", {}), ("capacity stays flat (x1)", {"capacity_max_multiple": 1.0}),
         ("capacity x1.5", {"capacity_max_multiple": 1.5}), ("capacity x3", {"capacity_max_multiple": 3.0}),
         ("exploitable share doubles", {"s_max_multiple": 2.0}), ("exploitable share triples", {"s_max_multiple": 3.0}),
         ("vulnzero arrives at month 30", {"depletion_mid": 30}), ("vulnzero at half strength", {"depletion": 8000}),
         ("vulnzero never arrives", {"depletion": 0})]
with open(ROOT / "data/processed/vulnzero18_stress.csv", "w", newline="") as f:
    w = csv.writer(f); w.writerow(["case", "changed_parameters", "exit_month", "drain_month"])
    for lab, ch in cases:
        p = dict(base); p.update(ch); r = M.run(p, m, run["months"], run["persistence_months"])
        w.writerow([lab, ";".join(f"{k}={v}" for k, v in ch.items()) or "-", r["exit"] if r["exit"] is not None else "none in 120", r["drain"] if r["drain"] is not None else "none in 120"])
        print(f"{lab:32s} exit={r['exit']} drain={r['drain']}")
