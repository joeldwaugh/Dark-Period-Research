#!/usr/bin/env python3
"""Turn data/raw/ pulls into data/processed/ CSVs and measured_inputs.json (the only bridge from data to model)."""
import csv, glob, gzip, json
from collections import Counter
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]; RAW, OUT = ROOT / "data/raw", ROOT / "data/processed"
OUT.mkdir(parents=True, exist_ok=True)
latest = lambda pat: sorted(glob.glob(str(RAW / pat)))[-1]

kev_doc = json.load(open(latest("cisa-kev-*.json")))
kev = kev_doc["vulnerabilities"]; kevset = {v["cveID"] for v in kev}
adds = Counter(v["dateAdded"][:7] for v in kev)
with open(OUT / "kev_additions_monthly.csv", "w") as f:
    f.write("month,kev_additions\n"); [f.write(f"{k},{adds[k]}\n") for k in sorted(adds)]

nvd = json.load(open(latest("nvd-monthly-published-*.json")))["counts"]
with open(OUT / "nvd_published_monthly.csv", "w") as f:
    f.write("month,cves_published,through\n")
    for k in sorted(nvd): f.write(f"{k},{nvd[k]['count']},{nvd[k]['through']}\n")
year_total = lambda y: sum(v["count"] for k, v in nvd.items() if k.startswith(y))
full = lambda y: [nvd[f"{y}-{m:02d}"]["count"] for m in range(1, 13) if f"{y}-{m:02d}" in nvd]

with gzip.open(latest("epss-scores-*.csv.gz"), "rt") as f:
    epss_meta = f.readline().strip(); rows = list(csv.DictReader(f))
cohort = {}
with open(OUT / "kev_share_by_cve_year.csv", "w") as f:
    f.write("cve_id_year,cves_in_epss_universe,in_cisa_kev,share,epss_sum,epss_ge_0.1,kev_with_epss_ge_0.1\n")
    for y in range(2016, 2027):
        ids = [(r["cve"], float(r["epss"])) for r in rows if r["cve"].split("-")[1] == str(y)]
        k = [e for c, e in ids if c in kevset]
        cohort[y] = len(k) / len(ids)
        f.write(f"{y},{len(ids)},{len(k)},{cohort[y]:.5f},{sum(e for _,e in ids):.1f},"
                f"{sum(e>=.1 for _,e in ids)},{sum(e>=.1 for e in k)}\n")
# EPSS decile calibration for CVE-2026 IDs: observed KEV rate by EPSS bucket
b = [0, .001, .01, .05, .1, .3, 1.01]
with open(OUT / "epss_vs_kev_2026.csv", "w") as f:
    f.write("epss_low,epss_high,cves,in_kev,kev_rate,mean_epss\n")
    ids = [(r["cve"], float(r["epss"])) for r in rows if r["cve"].startswith("CVE-2026-")]
    for lo, hi in zip(b, b[1:]):
        g = [(c, e) for c, e in ids if lo <= e < hi]
        if g: f.write(f"{lo},{hi},{len(g)},{sum(c in kevset for c,_ in g)},"
                      f"{sum(c in kevset for c,_ in g)/len(g):.5f},{sum(e for _,e in g)/len(g):.5f}\n")

# --- Capacity watch: how much time CISA allows per new KEV (demand on defender capacity) ---
from datetime import date
from statistics import median
win = lambda v: (date.fromisoformat(v["dueDate"]) - date.fromisoformat(v["dateAdded"])).days
bym = {}
for v in kev: bym.setdefault(v["dateAdded"][:7], []).append(v)
with open(OUT / "kev_remediation_windows_monthly.csv", "w") as f:
    f.write("month,kev_additions,median_window_days,window_le_3d,window_4_14d,window_15_21d,window_gt_21d,forensic_triage_yes,known_ransomware\n")
    for m in sorted(bym):
        w = [win(v) for v in bym[m]]
        f.write(f"{m},{len(w)},{median(w):g},{sum(x<=3 for x in w)},{sum(3<x<=14 for x in w)},"
                f"{sum(14<x<=21 for x in w)},{sum(x>21 for x in w)},"
                f"{sum(v.get('forensicTriage')=='Yes' for v in bym[m])},"
                f"{sum(v.get('knownRansomwareCampaignUse')=='Known' for v in bym[m])}\n")

late = [nvd[k]["count"] for k in ("2026-09", "2026-10", "2026-11")]
measured = {
  "as_of": kev_doc["dateReleased"][:10], "epss_header": epss_meta,
  "kev_total": len(kev),
  "kev_total_through_2026_11_30": sum(v["dateAdded"] <= "2026-11-30" for v in kev),
  "kev_added_2026_through_11_30": sum("2026-01-01" <= v["dateAdded"] <= "2026-11-30" for v in kev),
  "kev_added_2025": sum(v["dateAdded"].startswith("2025") for v in kev),
  "nvd_2025_total": year_total("2025"), "nvd_2025_monthly_mean": year_total("2025") / 12,
  "nvd_2026_total_to_date": year_total("2026"),
  "nvd_2026_oct": nvd["2026-10"]["count"], "nvd_2026_nov": nvd["2026-11"]["count"],
  "nvd_2026_oct_nov_mean": (nvd["2026-10"]["count"] + nvd["2026-11"]["count"]) / 2,
  "kev_3day_tier_since_bod_26_04": sum(v["dateAdded"] >= "2026-06-10" and win(v) <= 3 for v in kev),
  "kev_added_since_bod_26_04": sum(v["dateAdded"] >= "2026-06-10" for v in kev),
  "epss_sum_by_cve_year": {},
  "cohort_share_cisa_kev": {str(y): round(cohort[y], 5) for y in cohort},
  "model_inputs": {"d0_cves_per_month": sum(late) / 3,
                   "s0_cisa_kev_cohort": cohort[2026], "s_mature_cisa_kev_2024": cohort[2024]},
}
for r in csv.DictReader(open(OUT / "kev_share_by_cve_year.csv")): measured["epss_sum_by_cve_year"][r["cve_id_year"]] = float(r["epss_sum"])
(OUT / "measured_inputs.json").write_text(json.dumps(measured, indent=1))
print(json.dumps({k: v for k, v in measured.items() if k != "epss_header"}, indent=1))

# --- Committed, dated manifest of the raw pulls (raw files themselves are gitignored) ---
import hashlib
man = json.load(open(RAW / "MANIFEST.json")) if (RAW / "MANIFEST.json").exists() else {}
files = {}
for pth in sorted(RAW.glob("*")):
    if pth.name == "MANIFEST.json": continue
    files[pth.name] = {"bytes": pth.stat().st_size, "sha256": hashlib.sha256(pth.read_bytes()).hexdigest()}
summary = {"kev": {"catalogVersion": kev_doc["catalogVersion"], "entries": len(kev)},
           "epss": {"header": epss_meta, "rows": len(rows)},
           "nvd": {"months": len(nvd), "first": min(nvd), "last": max(nvd)}}
(ROOT / "data/MANIFEST.json").write_text(json.dumps({"sources": man, "files": files, "summary": summary,
    "note": "Raw files are not committed. Run scripts/fetch_data.py to re-download; hashes will differ for later snapshots."}, indent=1))
