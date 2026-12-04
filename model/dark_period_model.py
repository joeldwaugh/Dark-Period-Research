#!/usr/bin/env python3
"""Flow-and-queue model of the AI-era "dark period".

    D(t)  disclosures/month   = d0 + surge*L(0.35, t-surge_mid) - depletion*L(0.12, t-depletion_mid)
    s(t)  exploitable share   = s0 + (s_max - s0)*L(0.12, t-share_mid),  s_max = s_max_multiple * s_mature
    E(t)  exploitable inflow  = D(t)*s(t)
    C(t)  retirement capacity = C0 + (Cmax - C0)*L(0.14, t-capacity_mid),  C0 = r0*E(0), Cmax = multiple*C0
    B(t)  backlog             = max(0, B(t-1) + E(t) - C(t))
    L(k, x) = 1/(1+exp(-k x))

Units: E, C, B are "exploitable items" in the same unit, so only the ratios matter. C0 is
anchored to E(0) through the assumed ratio r0, because no public dataset measures ecosystem-wide
risk-retirement capacity. Exit = first month after which E < C for `persistence_months`
consecutive months while B is falling; "drain" = first month B returns to ~0 after onset.

Usage: python model/dark_period_model.py [--no-mc]
"""
import json, math, random, statistics, sys, tomllib
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
L = lambda k, x: 1.0 / (1.0 + math.exp(-k * x))

def load():
    cfg = tomllib.loads((ROOT / "model" / "config.toml").read_text())
    mpath = ROOT / "data" / "processed" / "measured_inputs.json"
    if mpath.exists():
        cfg["measured"].update(json.loads(mpath.read_text())["model_inputs"])
    return cfg

def run(p, m, months, persist):
    d0, s0, smat = m["d0_cves_per_month"], m["s0_cisa_kev_cohort"], m["s_mature_cisa_kev_2024"]
    s_max = max(s0, p["s_max_multiple"] * smat)
    D = lambda t: max(0.0, d0 + p["surge_increment"] * (L(.35, t - p["surge_mid"]) - L(.35, -p["surge_mid"]))
                      - p["depletion"] * (L(.12, t - p["depletion_mid"]) - L(.12, -p["depletion_mid"])))
    S = lambda t: s0 + (s_max - s0) * (L(.12, t - p["share_mid"]) - L(.12, -p["share_mid"])) / (1 - L(.12, -p["share_mid"]))
    E0 = D(0) * S(0)
    C0 = p["r0"] * E0
    Cmax = p["capacity_max_multiple"] * C0
    C = lambda t: C0 + (Cmax - C0) * (L(.14, t - p["capacity_mid"]) - L(.14, -p["capacity_mid"])) / (1 - L(.14, -p["capacity_mid"]))
    rows, B = [], 0.0
    for t in range(months + 1):
        e, c = D(t) * S(t), C(t)
        B = max(0.0, B + e - c)
        rows.append({"month": t, "D": D(t), "s": S(t), "E": e, "C": c, "gap": e - c, "B": B})
    onset = next((r["month"] for r in rows if r["gap"] > 0), None)
    exit_m = drain = None
    if onset is not None:
        for i in range(onset, len(rows) - persist):
            w = rows[i:i + persist]
            if all(r["gap"] < 0 for r in w) and w[-1]["B"] < w[0]["B"] + 1e-9:
                exit_m = rows[i]["month"]; break
    peak = max(rows, key=lambda r: r["B"])
    if onset is not None and peak["B"] > 0:
        drain = next((r["month"] for r in rows[peak["month"] + 1:] if r["B"] <= 0.01 * peak["B"]), None)
    return {"rows": rows, "onset": onset, "exit": exit_m, "drain": drain,
            "peak_backlog_month": peak["month"], "peak_backlog": peak["B"]}

def main():
    cfg = load(); m = cfg["measured"]; R = cfg["run"]
    out = {"measured_inputs": m, "scenarios": {}}
    for name in ("optimistic", "middle", "pessimistic", "vulnzero18"):
        res = run(cfg["assumptions"][name], m, R["months"], R["persistence_months"])
        out["scenarios"][name] = {k: v for k, v in res.items() if k != "rows"}
        with open(ROOT / "data" / "processed" / f"model_{name}.csv", "w") as f:
            f.write("month,D,s,E,C,gap,B\n")
            for r in res["rows"]:
                f.write(",".join(f"{r[k]:.6g}" for k in ("month", "D", "s", "E", "C", "gap", "B")) + "\n")
        print(f"{name:12s} onset={res['onset']} exit={res['exit']} drain={res['drain']} "
              f"peak_backlog_month={res['peak_backlog_month']}")
    if "--no-mc" not in sys.argv:
        rng = random.Random(R["seed"]); rg = cfg["assumptions"]["ranges"]
        exits, drains, never, no_onset = [], [], 0, 0
        for _ in range(R["monte_carlo_draws"]):
            p = {k: rng.uniform(*v) for k, v in rg.items()}
            res = run(p, m, R["months"], R["persistence_months"])
            if res["onset"] is None: no_onset += 1; continue
            if res["exit"] is None: never += 1
            else: exits.append(res["exit"])
            if res["drain"] is not None: drains.append(res["drain"])
        n = R["monte_carlo_draws"]
        q = lambda xs, f: sorted(xs)[int(f * (len(xs) - 1))] if xs else None
        mc = {"draws": n, "share_no_dark_period": no_onset / n,
              "share_no_exit_within_horizon": never / n,
              "exit_month_p10_p50_p90_among_exits": [q(exits, .1), q(exits, .5), q(exits, .9)],
              "drain_month_p10_p50_p90_among_drains": [q(drains, .1), q(drains, .5), q(drains, .9)],
              "share_exit_by_month_24": sum(1 for x in exits if x <= 24) / n,
              "share_exit_by_month_36": sum(1 for x in exits if x <= 36) / n,
              "share_exit_by_month_60": sum(1 for x in exits if x <= 60) / n}
        out["monte_carlo"] = mc
        print(json.dumps(mc, indent=1))
    # Sensitivity grid: middle case, varying long-run capacity growth vs long-run share escalation.
    grid = []
    for cm in (1.5, 2, 3, 4, 5, 6, 8):
        for sm in (1.0, 1.5, 2, 3, 5, 8):
            p = dict(cfg["assumptions"]["middle"], capacity_max_multiple=cm, s_max_multiple=sm)
            res = run(p, m, R["months"], R["persistence_months"])
            grid.append({"capacity_max_multiple": cm, "s_max_multiple": sm, "exit": res["exit"], "drain": res["drain"]})
    with open(ROOT / "data" / "processed" / "sensitivity_grid_middle.csv", "w") as f:
        f.write("capacity_max_multiple,s_max_multiple,exit_month,drain_month\n")
        for g in grid: f.write(f"{g['capacity_max_multiple']},{g['s_max_multiple']},{g['exit']},{g['drain']}\n")
    out["sensitivity_grid_middle"] = grid
    (ROOT / "data" / "processed" / "model_summary.json").write_text(json.dumps(out, indent=1))

if __name__ == "__main__":
    main()
