# Evidence gaps and contradicting evidence

Companion to the claim and evidence register (`verification.md`). All sources were accessed 2026-12-03. No internal data is used in this repository.

## 1. Evidence against the main thesis

The thesis: the dark period ends when risk-weighted exploitable inflow E(t) stays below defender risk-retirement capacity C(t), not when CVE volume falls. The strongest counter-evidence, roughly in order of weight:

1. **The exploited share is flat, not rising.** GTIG reports that since May 2026, exploitation growth (+127% indexed) has mirrored disclosure growth (+128%) ([GTIG, 30 Sep 2026](https://cloud.google.com/blog/topics/threat-intelligence/vulnerability-discovery-and-exploitation-trends-in-the-ai-era)). If s(t) is roughly constant, then E ∝ D and disclosure volume is a usable proxy for exploitable inflow. That weakens the claim that volume is the wrong metric, and it removes support for the model's escalating-share scenarios (middle and pessimistic).
2. **AI-found bugs are not more exploitable, and early exploitation is not scaling.** VulnCheck finds that 14 of 1,061 AI-attributed vulnerabilities (1.3%) were exploited, the same as the base rate. Roughly 200 CVEs reach KEV within 31 days per half-year, flat from 2024 to 2026. VulnCheck calls AI-assisted discovery "overhyped relative to the evidence available today" ([VulnCheck 1H-2026](https://www.vulncheck.com/blog/state-of-exploitation-1h-2026)).
3. **Exploitation is dominated by the old stock, not new inflow.** 38% of exploitation observations target CVEs more than 10 years old, and half of exploited CVEs reach ≤0.02% of organizations ([Cyentia/FIRST](https://www.cyentia.com/publication/epss-study/); data through May 2024). An inflow-vs-capacity model that ignores the legacy backlog and per-organization exposure can misstate both onset and exit.
4. **Faster discovery may help defense.** CSET concludes that techniques that simply accelerate discovery benefit defense ([CSET 2022](https://cset.georgetown.edu/publication/will-ai-make-cyber-swords-or-shields/)).
5. **The exit condition cannot be measured or falsified as written.** No public dataset measures ecosystem-wide risk-retirement capacity. Monthly CISA KEV additions are sometimes treated as a remediation pace; they are catalog additions, not capacity. BOD 26-04 also redefines remediation to defer low-risk vulnerabilities, so "capacity" depends on policy rather than throughput alone.
6. **The exploitation measure depends on curation.** For 2026, CISA KEV gives a 0.23% cohort floor. VulnCheck, in a 20 November 2026 company post, said its KEV had tracked 1,363 of the year's 100,000-plus published CVEs as exploited in the wild by 1 November, or about 1.4% ([Hope Ruiz, VulnCheck](https://www.vulncheck.com/blog/recognition-signals-how-security-teams-are-changing)). That is a year-to-date share in a broader catalog, not the CISA cohort method. CISA KEV additions doubled (≈20/month in 2025 to ≈41/month Sep–Nov 2026) while CVEs rose 4.2×. The flat share in point 1 could partly reflect catalog-curation capacity rather than attacker behavior. This cuts both ways.

Evidence that still **supports** the thesis: n-day weaponization is fast and getting faster (CrowdStrike: 91% within 48h of a public PoC; median under 1 day). The median time from CVE to KEV listing fell from 120 to 80 days (VulnCheck). GTIG documented a fully autonomous patch-diff-to-exploit pipeline (16 Nov 2026). And capacity really is the bottleneck for slow-patching sectors (TXOne survey: 85% of OT organizations do not patch regularly).

## 2. Evidence against reading 18 months as a date when risk falls

- **Clinton's forecast is about new bugs, not about risk.** His "~18 months" refers to "vulnzero": cheap AI review that stops new security bugs from shipping. In the same thread he wrote, "only vulnzero in roughly mid 2028. there will still be lots of security problems" (22 Oct 2026). See paper section 6.
- **AI-written code is not getting safer yet.** The best public measurement shows a 56% security pass rate, flat for about 4 years, with dataflow classes at 12–15% (Veracode 2026).
- **No sign of a disclosure peak.** NVD monthly publications are still rising (Sep 15,074; Oct 17,481; Nov 17,750).
- **A short close is possible only under unmeasured assumptions.** The model shows exit in 12–28 months when long-run capacity grows 3–8× and the share does not escalate (`data/processed/sensitivity_grid_middle.csv`). The vulnzero-18 scenario closes in month 19 only if vulnzero arrives on time at full strength, the share stays flat, and capacity roughly doubles. None of those capacity or vulnzero conditions is measured.

## 3. Remaining evidence gaps

| Gap | Why it matters | How to close |
|---|---|---|
| Ecosystem or sector risk-retirement capacity C(t) | Sets onset and exit; still a swept assumption (r0, capacity multiple) | The paper's section 4 proposes indicators C1–C5 / D1–D3. Benchmarks in `data/reference/capacity_benchmarks.csv`. Still missing: published BOD 26-04 compliance, a cross-vendor survival curve, and machine-readable exposure half-lives |
| Exploited-share maturation curve | The 2026 cohort (0.23%) is immature; the 2024 cohort is 0.43% | Re-run `scripts/process_data.py` monthly; fit cohort maturation by CVE age |
| CISA vs VulnCheck KEV divergence (0.23% cohort floor vs about 1.4% year-to-date in VulnCheck KEV by 1 Nov 2026) | Different catalogs, methods, and as-of dates; about a sixfold spread | Pull the VulnCheck KEV community feed (needs a free account; not used here) and recompute a cohort-clean share on the same universe |
| Risk weighting | E and C are unweighted counts | EPSS mass by cohort is now computed (flat). Next: count SSVC automatable + total-impact CVEs from Vulnrichment (indicator D3; script not yet written) |
| Shadowserver exposure half-lives (indicator C5) | A public, near-real-time capacity proxy | Manual reads or a data-sharing agreement; Shadowserver's terms do not allow scraping |
