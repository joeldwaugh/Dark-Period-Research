#!/usr/bin/env python3
"""Write the paper's claim and evidence register: docs/verification.md and data/processed/verification.csv.

Each row is a load-bearing claim the paper makes, with its evidence tag and the source opened for it.
This is not a comparison to any other document.
"""
import csv
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
A = "2026-12-03"

# (id, claim, tag, source_url, notes)
C = [
("R01","NVD published 17,481 CVEs in October 2026 and 17,750 in November (mean 17,616)","Confirmed","https://services.nvd.nist.gov/rest/json/cves/2.0",
 "Own pull of NVD API 2.0 by publication date. Sep–Nov 2026 mean is 16,768, used as D(0). NVD counts can shift slightly as records are added or rejected."),
("R02","NVD published 49,972 CVEs in calendar 2025, a monthly mean of 4,164","Confirmed","https://services.nvd.nist.gov/rest/json/cves/2.0",
 "Same NVD pull. CVE-2025 IDs in the EPSS universe are 43,758, a different counting convention."),
("R03","The late-2026 monthly rate is 4.23 times the 2025 monthly average","Confirmed","https://services.nvd.nist.gov/rest/json/cves/2.0",
 "17,616 / 4,164 = 4.23×, NVD on both sides."),
("R04","NVD published 112,726 CVEs from 1 January to 3 December 2026","Confirmed","https://services.nvd.nist.gov/rest/json/cves/2.0","Same pull."),
("R05","VulnCheck counted 100,222 CVEs in 2026 as of about 16:00 UTC on 13 November 2026","Reported","https://www.theregister.com/security/2026/11/13/this-years-bug-count-just-passed-100k/5309882",
 "Jessica Lyons, The Register, interview with Josh Bressers of VulnCheck. A different corpus from NVD (112,726 published 1 Jan–3 Dec)."),
("R06","NIST stopped enriching every CVE on 15 April 2026 and now prioritizes KEV entries; the 263% figure is growth in submissions from 2020 to 2025","Confirmed","https://www.nist.gov/news-events/news/2026/04/nist-updates-nvd-operations-address-record-cve-growth",""),
("R07","CISA KEV held 1,810 entries on 30 November 2026, with 326 added in 2026 and 245 in 2025","Confirmed","https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json",
 "Computed from catalogVersion 2026.12.03. The catalog had 1,811 entries on 3 December."),
("R08","CISA KEV additions averaged about 20 a month in 2025 and about 41 a month in September through November 2026","Confirmed","https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json",
 "Own computation from dateAdded. These are catalog additions, not a remediation pace."),
("R09","0.23% of CVE-2026 IDs are in CISA KEV (234 of 101,458), an immature floor; GTIG reports the same 0.23%","Confirmed (own cohort computation) + Reported (GTIG)","https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json",
 "Universe is CVE-2026 IDs in FIRST EPSS. GTIG: https://cloud.google.com/blog/topics/threat-intelligence/vulnerability-discovery-and-exploitation-trends-in-the-ai-era"),
("R10","The 2024 and 2025 CISA KEV cohort shares sit at about 0.43–0.44%; the 2023 cohort at 0.55%","Confirmed","https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json",
 "Same cohort method. See data/processed/kev_share_by_cve_year.csv."),
("R11","VulnCheck KEV had tracked 1,363 of the 100,000-plus CVEs published in 2026 as exploited in the wild by 1 November, or about 1.4%","Reported (vendor)","https://www.vulncheck.com/blog/recognition-signals-how-security-teams-are-changing",
 "Hope Ruiz, VulnCheck, 20 Nov 2026. Year-to-date share in VulnCheck KEV, not a CISA-KEV / EPSS cohort. The Register (Jessica Lyons, 13 Nov 2026) reported the same 1,363 / 1.4% figures in an article based on an interview with Josh Bressers; it does not state the 1 November as-of date. A separate 1.4% in Patrick Garrity's 1H-2026 report (28 Jul 2026) is a half-year period ratio of new VulnCheck KEVs to CVEs published in the same window, not this year-to-date count."),
("R12","The sum of EPSS 30-day probabilities for CVE-2026 IDs (580.6) is no higher than 2024 (616.0) or 2023 (662.5), despite 2.6 times as many IDs as 2024","Estimate (own computation)","https://epss.empiricalsecurity.com/epss_scores-current.csv.gz",
 "One snapshot (score date 2026-12-03). EPSS measures a 30-day window, not lifetime exploitation."),
("R13","CrowdStrike: 91% of PoC-exploited flaws were exploited within 48 hours in January to July 2026, with a median under one day","Reported (vendor)","https://www.crowdstrike.com/en-us/blog/adversaries-turn-vulnerability-ecosystem-against-defenders",
 "CrowdStrike, 5 November 2026. The denominator is only vulnerabilities with a public PoC that CrowdStrike saw exploited."),
("R14","VulnCheck: median time from CVE publication to KEV listing fell from 120 to 80 days; 23% of its KEVs were exploited on or before the CVE publication date","Reported (vendor)","https://www.vulncheck.com/blog/state-of-exploitation-1h-2026",
 "These figures use VulnCheck KEV, not CISA KEV. 23.43%, down from 28.93% in 2025."),
("R15","Early exploitation is not scaling with CVE issuance: about 200 CVEs reach KEV within 31 days per half-year, flat from 2024 to 2026","Reported (vendor)","https://www.vulncheck.com/blog/state-of-exploitation-1h-2026",
 "196 (2024), 194 (2025), about 200 (2026 H1)."),
("R16","AI-attributed vulnerabilities were exploited at the base rate: 14 of 1,061 (1.3%)","Reported (vendor)","https://www.vulncheck.com/blog/state-of-exploitation-1h-2026",
 "VulnCheck calls AI-assisted discovery 'overhyped relative to the evidence available today.'"),
("R17","Since May 2026, GTIG reports exploitation growth (+127%) has mirrored disclosure growth (+128%)","Reported (vendor)","https://cloud.google.com/blog/topics/threat-intelligence/vulnerability-discovery-and-exploitation-trends-in-the-ai-era",
 "The exploited share looks flat, not rising. This is the strongest public evidence that volume may still be a usable proxy."),
("R18","GTIG documented an agent that automates patch diffing, exploit drafting, and execution with no human in the loop (16 November 2026)","Reported (vendor)","https://cloud.google.com/blog/topics/threat-intelligence/agentic-threat-activity-crosses-a-significant-threshold",
 "Targeted French media and education websites."),
("R19","Cyentia and FIRST: 38% of exploitation observations target CVEs more than 10 years old; half of exploited CVEs reach 0.02% of organizations or fewer","Reported (research vendor)","https://www.cyentia.com/publication/epss-study/",
 "Data through May 2024, before the 2026 surge. Also: 13,807 of 237,687 CVEs ever observed exploited (about 6%)."),
("R20","Veracode 2026: AI-code security pass rate about 56%, flat for about four years, across more than 100 models; XSS 15%, log injection 12%","Reported (vendor)","https://view.ceros.com/veracode/genai-code-security-report2026",
 "Scope: 80 tasks, 4 CWEs, SAST-only. GPT-5.5 scored 68%; most Summer 2026 models 50–53%."),
("R21","DARPA AI Cyber Challenge (August 2025): teams found 54 of 63 synthetic vulnerabilities and patched 43, at an average of about $152 per task","Confirmed","https://www.darpa.mil/news/2025/aixcc-results",
 "45 minutes is the average patch-submission time. 11 real-flaw patches were also reported."),
("R22","CSET: techniques that simply accelerate discovery tend to benefit defense; a 5× patch-adoption speedup cuts peak exposed vulnerabilities by about 25%","Confirmed","https://cset.georgetown.edu/publication/will-ai-make-cyber-swords-or-shields/",""),
("R23","CISA BOD 26-04 (10 June 2026) sets risk-based timelines, including a 3-day clock, and lets agencies defer low-risk vulnerabilities; it supersedes BOD 22-01 and 19-02","Confirmed","https://www.cisa.gov/news-events/directives/bod-26-04-prioritizing-security-updates-based-risk",
 "The 3-day clock applies to KEV plus total control on exposed assets (or automatable on internal assets), with forensic triage. Deferral changes what 'capacity' means."),
("R24","Since BOD 26-04, 152 of 194 new KEV entries (78%) carry a remediation window of 3 days or less; 84 of 123 September–November 2026 entries also require forensic triage","Confirmed (own computation)","https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json",
 "Computed from dateAdded, dueDate, and forensicTriage. Before 2026 the default window was 21 days. This tracks demand on capacity, not capacity itself. See data/processed/kev_remediation_windows_monthly.csv."),
("R25","No public dataset measures ecosystem-wide defender retirement capacity","Confirmed (absence across sources opened)","",
 "The KEV feed records due dates, not outcomes. Internet scans see only the edge. Vendor telemetry is a yearly sample. This is why the model treats capacity as a swept assumption."),
("R26","Verizon DBIR 2026: in 2025, 26% of KEV CVEs were fully remediated (38% in 2024); median 43 days (32); median KEVs per organization 16 (11); 35% of instances still open at day 28 (27%); proactive patching rose 30% to 63.7 million instances","Reported (vendor-aggregated)","https://www.verizon.com/business/resources/Te26/reports/2026-dbir-data-breach-investigations-report.pdf",
 "More than 13,000 organizations; calendar 2025, before the late-2026 surge. Also: 60–70% of KEV instances still open at day 7 in every year from 2022 to 2025, which the report suggests may be a practical 'speed of light' for remediation."),
("R27","CISA Vulnerability Review FY2024/2025: KEVs are being patched faster and fewer remain exposed beyond 30 days, but most organizations still miss CISA's recommended timelines","Confirmed (government)","https://www.cisa.gov/sites/default/files/2026-09/cisa-vulnerability-review-fy-2024-2025_508.pdf",
 "Cyber Hygiene scans of 8,852 (FY2024) and 10,890 (FY2025) organizations; internet-facing assets only. CISA notes it is not an official statistical product."),
("R28","Bitsight (May 2024): 40% of KEVs were remediated by CISA's deadline in 2023; federal agencies were 63% more likely to meet it; median KEV resolution 175 days versus 621 for non-KEV","Reported (vendor)","https://www.bitsight.com/sites/default/files/2024-04/bitsight-a-global-view-of-cisa-kev-catalog.pdf",
 "External-scan observations. The only public deadline-compliance estimate found."),
("R29","CISA Vulnrichment adds SSVC decision points (Exploitation, Automatable, Technical Impact) to new CVE records","Confirmed (government)","https://github.com/cisagov/vulnrichment",
 "Proposed as demand indicator D3. A counting script is not yet in this repository."),
("R30","Jason Clinton, 22 October 2026, 1:43 PM EDT: '(we need to hold on for ~18 months.)'","Confirmed (primary X post)","https://x.com/JasonDClinton/status/2113325263157395456",
 "Verbatim, lowercase as written. Pulled via the X API on 3 December 2026."),
("R31","Clinton defined what follows the 18 months as 'vulnzero': cheap models used 'to stop shipping security bugs permanently'","Confirmed (primary X post)","https://x.com/JasonDClinton/status/2113344839706456145",
 "22 October 2026, 3:00 PM EDT, in reply to 'What happens in 18 months?'"),
("R32","Clinton: 'no, only vulnzero in roughly mid 2028. there will still be lots of security problems'","Confirmed (primary X post)","https://x.com/JasonDClinton/status/2113401171360759820",
 "22 October 2026, 6:44 PM EDT. The paper treats 18 months as a forecast about new bugs shipping, not about systemic risk ending."),
("R33","Clinton, 20 August 2026: 'The vulnerability tsunami is coming in just a few months and there won't be enough time to patch critical infrastructure. Network isolation described below (air-gaps and data diodes!) needed now!'","Confirmed (primary X post)","https://x.com/JasonDClinton/status/2090543566682718542",
 "4:56 PM EDT."),
("R34","Model inputs D(0) = 16,768 CVEs/month and s(0) = 0.23% (mature share 0.43%) are measured; r0, capacity growth, share growth, and the disclosure path are assumptions","Confirmed (inputs) / Estimate (structure)","model/config.toml",
 "Measured values come from data/processed/measured_inputs.json. Assumptions are labeled in config.toml."),
("R35","Under the optimistic assumptions, the model exits at month 3 and drains at month 4","Estimate","model/dark_period_model.py",
 "r0 = 0.9, capacity ×4, share ×1.5. See data/processed/model_summary.json."),
("R36","Under the vulnzero-18 assumptions, the model exits at month 19 (July 2028) and drains at month 31","Estimate","model/dark_period_model.py",
 "r0 = 0.8, capacity ×2, share flat, new-bug inflow falls sharply around month 18. A literal reading of Clinton's horizon, not a forecast."),
("R37","Under the middle and pessimistic assumptions, the model does not exit within 10 years","Estimate","model/dark_period_model.py",
 "Middle: r0 = 0.8, capacity ×3, share ×3. Pessimistic: r0 = 0.6, capacity ×2, share ×8."),
("R38","Across 20,000 Monte Carlo draws, 86% never exit within 10 years; among exits, the 10th, 50th, and 90th percentile months are 3, 34, and 59","Estimate","model/dark_period_model.py",
 "The distribution reflects the assumption ranges in config.toml, not a measurement of the world."),
("R39","With the exploitable share held flat, exit comes at month 28, 17, or 12 as long-run capacity grows 3, 5, or 8 times","Estimate","data/processed/sensitivity_grid_middle.csv",""),
("R40","The vulnzero-18 close disappears if capacity stays flat, if the exploitable share doubles, if vulnzero arrives at half strength, or if it never arrives","Estimate","data/processed/vulnzero18_stress.csv",
 "Capacity ×1.5 delays exit to month 25; capacity ×3 advances it to month 13; a month-30 arrival exits at month 28."),
("R41","A 2024 TXOne survey of 150 organizations reported that 85% do not patch OT regularly, and most patch quarterly or less often","Reported","https://www.securityweek.com/organizations-still-not-patching-ot-due-to-disruption-concerns-survey/",
 "Cited via SecurityWeek coverage of the survey."),
("R42","NIST SP 800-82 Rev. 3 is the current federal guide to operational technology security, including transportation systems","Confirmed","https://csrc.nist.gov/pubs/sp/800/82/r3/final",
 "Published September 2023. An initial public draft of Revision 4 was open for comment as of late 2026."),
("R43","CISA Cross-Sector Cybersecurity Performance Goals 2.0 provide a prioritized baseline that covers IT and OT together","Confirmed","https://www.cisa.gov/cross-sector-cybersecurity-performance-goals",""),
]

rows = [dict(zip(("id","claim","tag","source_url","notes"), c), accessed=A if c[3].startswith("http") else "") for c in C]
out = ROOT / "data/processed"
out.mkdir(parents=True, exist_ok=True)
with open(out / "verification.csv", "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=["id","claim","tag","source_url","accessed","notes"])
    w.writeheader(); w.writerows(rows)

cnt = Counter(r["tag"].split(" / ")[0].split(" (")[0] for r in rows)
# coarser buckets for the intro line
buckets = Counter()
for r in rows:
    t = r["tag"]
    if t.startswith("Confirmed"): buckets["Confirmed"] += 1
    elif t.startswith("Reported"): buckets["Reported"] += 1
    elif t.startswith("Estimate"): buckets["Estimate"] += 1
    elif t.startswith("Speculation"): buckets["Speculation"] += 1
    else: buckets[t] += 1

esc = lambda s: s.replace("|", "\\|")
md = [
"# Claim and evidence register",
"",
f"This register lists the load-bearing claims in the public paper and the source opened for each one. It is the paper's own evidence table, not a comparison with any other document.",
"",
f"Accessed {A} (America/New_York). Tag rule: **Confirmed** = a government, academic, or official primary source (or our own computation from public data) opened live; **Reported** = secondary press or vendor research, even when opened live; **Estimate** = model output or our calculation under stated assumptions; **Speculation** = hypothesis.",
"",
"Tag counts: " + ", ".join(f"{k} {v}" for k, v in sorted(buckets.items())) + f" (total {len(rows)}).",
"",
"| id | claim | tag | source | accessed | notes |",
"|---|---|---|---|---|---|",
]
for r in rows:
    src = f"[link]({r['source_url']})" if r["source_url"].startswith("http") else (f"`{r['source_url']}`" if r["source_url"] else "—")
    md.append(f"| {r['id']} | {esc(r['claim'])} | {r['tag']} | {src} | {r['accessed'] or '—'} | {esc(r['notes'])} |")
(ROOT / "docs/verification.md").write_text("\n".join(md) + "\n")
print(dict(buckets), len(rows))
