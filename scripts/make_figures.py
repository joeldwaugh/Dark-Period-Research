#!/usr/bin/env python3
"""Rebuild every figure in figures/ from data/processed/. Run after process_data.py and the model."""
import csv, json
from pathlib import Path
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
ROOT = Path(__file__).resolve().parents[1]; P, F = ROOT / "data/processed", ROOT / "figures"
F.mkdir(exist_ok=True)
rd = lambda n: list(csv.DictReader(open(P / n)))

nvd = rd("nvd_published_monthly.csv"); kev = {r["month"]: int(r["kev_additions"]) for r in rd("kev_additions_monthly.csv")}
months = [r["month"] for r in nvd if r["month"] >= "2023-01" and r["through"].endswith(("28","29","30","31"))]
fig, ax = plt.subplots(figsize=(10, 4.5))
ax.bar(range(len(months)), [int(r["cves_published"]) for r in nvd if r["month"] in months], color="#9bb7d4", label="NVD CVEs published / month")
ax2 = ax.twinx(); ax2.plot(range(len(months)), [kev.get(m, 0) for m in months], color="#c0392b", marker="o", ms=3, label="CISA KEV additions / month")
ax.set_xticks(range(0, len(months), 3)); ax.set_xticklabels(months[::3], rotation=45, ha="right", fontsize=8)
ax.set_ylabel("CVEs published"); ax2.set_ylabel("KEV additions")
ax.set_title("Disclosure volume vs confirmed exploitation (NVD API, CISA KEV)")
fig.legend(loc="upper left", bbox_to_anchor=(0.08, 0.9), fontsize=8); fig.tight_layout(); fig.savefig(F / "fig_volume_vs_kev.png", dpi=150)

c = rd("kev_share_by_cve_year.csv")
fig, ax = plt.subplots(figsize=(8, 4))
ax.bar([r["cve_id_year"] for r in c], [100 * float(r["share"]) for r in c], color="#7f8c8d")
ax.set_ylabel("% of CVE-ID-year cohort in CISA KEV"); ax.set_title("Cohort exploited share (CISA KEV floor); recent cohorts are immature")
fig.tight_layout(); fig.savefig(F / "fig_cohort_kev_share.png", dpi=150)

e = rd("epss_vs_kev_2026.csv")
fig, ax = plt.subplots(figsize=(7, 4))
lab = [f"{r['epss_low']}–{r['epss_high']}" for r in e]
ax.bar(lab, [100 * float(r["kev_rate"]) for r in e], color="#8e44ad", label="observed % in KEV")
ax.plot(lab, [100 * float(r["mean_epss"]) for r in e], "k--o", ms=3, label="mean EPSS (30-day prob, %)")
ax.set_yscale("log"); ax.set_xlabel("EPSS score bucket (CVE-2026 IDs)"); ax.legend(fontsize=8)
ax.set_title("EPSS vs CISA KEV membership, CVE-2026 IDs"); fig.tight_layout(); fig.savefig(F / "fig_epss_vs_kev_2026.png", dpi=150)

fig, axs = plt.subplots(1, 4, figsize=(17, 4), sharey=False)
for ax, n in zip(axs, ("optimistic", "vulnzero18", "middle", "pessimistic")):
    r = rd(f"model_{n}.csv"); t = [int(x["month"]) for x in r]
    ax.plot(t, [float(x["E"]) for x in r], color="#c0392b", label="exploitable inflow E")
    ax.plot(t, [float(x["C"]) for x in r], color="#2471a3", label="retirement capacity C")
    ax.set_title(n); ax.set_xlabel("months from Dec 2026")
    ax3 = ax.twinx(); ax3.fill_between(t, [float(x["B"]) for x in r], color="#f5b7b1", alpha=.4)
    ax3.set_ylabel("backlog B (shaded)", fontsize=8); ax3.tick_params(labelsize=7); ax3.set_ylim(bottom=0)
axs[0].legend(fontsize=8); fig.suptitle("Illustrative danger-zone model (assumptions in model/config.toml; backlog shaded)")
fig.tight_layout(); fig.savefig(F / "fig_model_scenarios.png", dpi=150)
# Capacity watch: CISA remediation windows per new KEV, and DBIR remediation benchmarks
w = [r for r in rd("kev_remediation_windows_monthly.csv") if "2025-01" <= r["month"] <= "2026-11"]
fig, axs = plt.subplots(1, 2, figsize=(12, 4.2))
x = range(len(w)); le3 = [int(r["window_le_3d"]) for r in w]; tot = [int(r["kev_additions"]) for r in w]
axs[0].bar(x, tot, color="#c8d6e5", label="KEV additions")
axs[0].bar(x, le3, color="#c0392b", label="of which due in 3 days or less")
axs[0].set_xticks(list(x)[::3]); axs[0].set_xticklabels([r["month"] for r in w][::3], rotation=45, ha="right", fontsize=8)
axs[0].axvline([r["month"] for r in w].index("2026-06") - .5, color="k", ls=":", lw=1); axs[0].text([r["month"] for r in w].index("2026-06"), max(tot)*.95, "BOD 26-04", fontsize=8)
axs[0].set_title("Demand: new KEVs and CISA's remediation window (CISA KEV)", fontsize=10); axs[0].legend(fontsize=8)
b = {(r["indicator"], r["period"]): r["value"] for r in csv.DictReader(open(ROOT / "data/reference/capacity_benchmarks.csv"))}
lab = ["Fully remediated (%)", "Median days to fix", "Median KEVs per org", "Open at day 28 (%)", "Fixed before KEV listing (%)"]
keys = ["KEV vulnerabilities fully remediated", "Median days to full KEV remediation", "Median unique KEV CVEs per organization", "KEV instances still open at day 28", "Instances remediated before KEV listing"]
v24 = [float(b[(k, "2024")]) for k in keys]; v25 = [float(b[(k, "2025")]) for k in keys]
import numpy as np; yy = np.arange(len(lab))
axs[1].barh(yy + .2, v24, .4, color="#9bb7d4", label="2024"); axs[1].barh(yy - .2, v25, .4, color="#34495e", label="2025")
for i in range(len(lab)): axs[1].text(v25[i] + .5, yy[i] - .2, f"{v25[i]:g}", va="center", fontsize=8); axs[1].text(v24[i] + .5, yy[i] + .2, f"{v24[i]:g}", va="center", fontsize=8)
axs[1].set_yticks(yy); axs[1].set_yticklabels(lab, fontsize=8); axs[1].invert_yaxis(); axs[1].legend(fontsize=8)
axs[1].set_title("Capacity: KEV remediation benchmarks (Verizon DBIR 2026, vendor data)", fontsize=10)
fig.tight_layout(); fig.savefig(F / "fig_capacity_watch.png", dpi=150)

# Risk-weighted inflow: EPSS mass (sum of 30-day exploitation probabilities) vs raw count, by CVE-ID year
fig, ax = plt.subplots(figsize=(8, 4))
yrs = [r["cve_id_year"] for r in c]
ax.bar(yrs, [int(r["cves_in_epss_universe"]) / 1000 for r in c], color="#c8d6e5", label="CVE IDs (thousands)")
ax2 = ax.twinx(); ax2.plot(yrs, [float(r["epss_sum"]) for r in c], "o-", color="#c0392b", label="EPSS mass (expected exploited, next 30 days)")
ax2.set_ylim(0, None); ax.set_ylabel("CVE IDs (thousands)"); ax2.set_ylabel("sum of EPSS scores")
ax.set_title("Raw volume vs EPSS-weighted volume by CVE-ID year (EPSS 2026-12-03)", fontsize=10)
fig.legend(loc="upper left", bbox_to_anchor=(0.1, 0.88), fontsize=8); fig.tight_layout(); fig.savefig(F / "fig_epss_mass_by_cohort.png", dpi=150)

print("figures written:", sorted(p.name for p in F.glob("*.png")))
