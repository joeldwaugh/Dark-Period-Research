---
title: "How long is the dark period? What public data says about AI-era vulnerability volume, exploitation, and defender capacity"
author: Joel Waugh
date: December 2026
version: Public draft 0.2 (not yet published)
copyright: Copyright 2026 Joel Waugh (https://github.com/joeldwaugh)
license: Text and figures CC BY-NC 4.0. Code PolyForm Noncommercial 1.0.0. See NOTICE.md for AI-assistance disclosure.
---

# How long is the dark period?

What public data says about AI-era vulnerability volume, exploitation, and defender capacity

Joel Waugh · December 2026 · Public draft 0.2

Copyright 2026 Joel Waugh (https://github.com/joeldwaugh). This work was conceived, directed, reviewed, edited and arranged by Joel Waugh, with substantial assistance from AI assistants in drafting text and code. See NOTICE.md.

## Summary

The "dark period" is the stretch of time when attackers can find and use vulnerabilities faster than defenders can fix them. People ask how long it will last. I tried to answer that with public data only, and to label every claim by how solid it is.

What I found:

- **Volume is real.** NVD published 17,481 CVEs in October 2026 and 17,750 in November. That is 4.2 times the 2025 monthly average of 4,164. [Confirmed]
- **Exploitation has not scaled with volume.** CISA added about 41 entries a month to its Known Exploited Vulnerabilities (KEV) catalog in September through November 2026, roughly double the 2025 pace. That is far less than the 4.2 times jump in CVEs. [Confirmed] Google's threat intelligence team reports exploitation growth matching disclosure growth since May 2026, so the exploited share looks flat, not rising. [Reported]
- **The exploited share has a confirmed CISA KEV floor of 0.23%** for CVE-2026 IDs. VulnCheck's broader catalog, in a 20 November 2026 company post, had tracked 1,363 of the year's 100,000-plus published CVEs as exploited in the wild by 1 November, or about 1.4%. [Confirmed floor, Reported (vendor) high end] Older CISA KEV cohorts mature to about 0.43%.
- **Defender capacity is the unknown that decides everything.** No public dataset measures how fast defenders remove exploitable exposure across the ecosystem. The best public proxy, the Verizon DBIR 2026, shows defenders fell behind in 2025, before the surge: only 26% of KEV vulnerabilities fully fixed (down from 38%) and a 43-day median (up from 32). [Reported]
- **The model does not give a single duration.** In the model, the dark period ends in about 3 months under optimistic settings, in about 19 months under a literal reading of the "18 months" scenario, and not within 10 years under middle or pessimistic settings. Which one we live in depends on whether defender capacity grows faster than exploitable inflow. Nobody measures that today. [Estimate]
- **"18 months" is a forecast about new bugs shipping.** Jason Clinton's "~18 months" refers to "vulnzero," when cheap AI review stops new security bugs from shipping. In his own words, "there will still be lots of security problems." [Confirmed]

So instead of a date, the most useful thing I can offer is a short list of public indicators that show whether defender capacity is keeping up. Section 4 lays them out.

## 1. Why I wrote this

Since October, I have watched the security community try to put a number on how long this lasts. Some say 18 months. Some say a couple of years. Some say it never ends. Most of these claims use CVE volume as the measure, and volume alone is a weak yardstick. A flood of low-risk bugs is not the same as a flood of exploitable ones.

I wanted something I could check. So I assembled this from public sources, checked every number I could, dropped the ones I could not source, and put the data, code, and model in a public repository so anyone can rerun it. Where I am guessing, I say so.

## 2. Definitions and how to read the tags

**Dark period.** The period when exploitable inflow exceeds defender capacity and the backlog of exploitable exposure grows.

**Exploitable inflow, E(t).** New vulnerabilities per month that attackers can and do exploit. I estimate it as disclosures D(t) times the exploitable share s(t).

**Defender retirement capacity, C(t).** The rate at which defenders across a population remove exploitable exposure per month, by patching, mitigating, isolating, or retiring the vulnerable asset. Section 4 covers it in detail.

**Backlog, B(t).** Exploitable exposure that has arrived and not yet been retired.

Every claim carries one tag:

- **[Confirmed]** A government, academic, or official primary source I opened, or my own computation from public data.
- **[Reported]** A vendor report or secondary source I opened. Useful, but not independently verified.
- **[Estimate]** Output of my model or calculation under stated assumptions.
- **[Speculation]** My judgment. Argue with it.

All sources were accessed on 3 December 2026. Every load-bearing claim in this paper, with its tag and source, is in the claim and evidence register (`docs/verification.md`).

## 3. What the public data shows

### 3.1 Volume

| Measure | Value | Tag |
|---|---|---|
| NVD CVEs published, 2025 | 49,972 (4,164 per month) | Confirmed |
| NVD CVEs published, Oct 2026 | 17,481 | Confirmed |
| NVD CVEs published, Nov 2026 | 17,750 | Confirmed |
| Late-2026 rate vs 2025 average | 4.23× | Confirmed |
| NVD CVEs published, 1 Jan to 3 Dec 2026 | 112,726 | Confirmed |
| VulnCheck count passing 100,000 | 100,222 on 13 Nov 2026 | Reported |

NIST stopped enriching every CVE on 15 April 2026 and now prioritizes KEV entries. The 263% figure NIST cited is growth in submissions from 2020 to 2025, not a single surge. [Confirmed]

![Figure 1. Disclosure volume vs confirmed exploitation](../figures/fig_volume_vs_kev.png)

*Figure 1. NVD CVEs published per month (bars) and CISA KEV additions per month (line), January 2023 to November 2026. Source: NVD API 2.0 and the CISA KEV feed.*

### 3.2 Exploitation

CISA's KEV catalog held 1,810 entries on 30 November 2026, with 326 added during 2026 and 245 in 2025. [Confirmed] Monthly additions averaged about 20 in 2025 and about 41 in September through November 2026. [Confirmed]

The cleaner way to measure the exploited share is by cohort: take all CVEs issued with a given ID year, and count how many are in KEV. For CVE-2026 IDs that is 234 of 101,458, or 0.23%. [Confirmed] Google's threat intelligence group (GTIG) reports the same 0.23%. [Reported]

That number is a floor for two reasons. First, exploitation lags disclosure, so young cohorts look safer than they will. The 2024 and 2025 cohorts sit at about 0.43% today, and 2023 at 0.55%. [Confirmed] Second, CISA KEV is curated by one agency with strict evidence rules. VulnCheck's broader catalog, in a 20 November 2026 company post, had tracked 1,363 of the year's 100,000-plus published CVEs as exploited in the wild by 1 November, or about 1.4%. [Reported, vendor] That is a year-to-date share in VulnCheck KEV, not the CISA cohort method above. I treat 0.23% as the measured floor and 1.4% as a vendor high-end comparison.

![Figure 2. Cohort exploited share](../figures/fig_cohort_kev_share.png)

*Figure 2. Share of each CVE-ID-year cohort listed in CISA KEV. Recent cohorts are immature. Source: CISA KEV and FIRST EPSS (as the CVE universe).*

### 3.3 Risk-weighted inflow looks flat

EPSS gives every published CVE a daily probability of exploitation in the next 30 days. If I add up those probabilities by cohort, I get the expected number of exploited CVEs, a risk-weighted volume. The CVE-2026 cohort sums to 580.6. The 2024 cohort sums to 616.0, and 2023 to 662.5, even though 2026 has 2.6 times as many CVE IDs as 2024. [Estimate, own computation] It is one snapshot, and EPSS measures a 30-day window, not lifetime risk. Still, it points the same direction as GTIG and VulnCheck: more bugs, not proportionally more exploitable bugs.

![Figure 3. Raw vs EPSS-weighted volume](../figures/fig_epss_mass_by_cohort.png)

*Figure 3. CVE IDs per cohort (bars) and the sum of EPSS scores per cohort (line). Source: FIRST EPSS, score date 3 December 2026.*

### 3.4 Speed of exploitation

Speed is where the news is worse. CrowdStrike reports that 91% of the vulnerabilities it saw exploited after a public proof of concept were exploited within 48 hours in January to July 2026, with a median under one day. [Reported] VulnCheck reports the median time from CVE publication to KEV listing fell from 120 to 80 days, and that 23% of its KEVs were exploited on or before the day the CVE was published. [Reported] GTIG documented an agent that automates patch diffing, exploit drafting, and execution with no human in the loop (16 November 2026). [Reported]

So the picture is mixed. Exploitable inflow is not growing as fast as volume, but the time defenders have for each exploitable bug is shrinking. That puts the pressure on capacity.

## 4. Defender retirement capacity: the watch area

This is the most important section. Every serious answer to "how long" depends on defender capacity, and it is the one number nobody publishes.

### 4.1 What it is

Defender retirement capacity is the rate at which a population of defenders (a sector, a country, or the whole internet) removes exploitable exposure each month. "Removes" means any of four actions:

- patch the vulnerable software
- mitigate it (configuration change, WAF rule, disable the feature)
- isolate it (segment, air-gap, data diode)
- retire the asset

To compare it with inflow, it has to be measured in the same unit: exploitable exposures retired per month, ideally weighted by risk. The dark period ends when capacity stays above exploitable inflow long enough for the backlog to fall.

### 4.2 Why no public measure exists

- **The work happens on private asset inventories.** Patching data lives inside each organization's scanners and ticketing systems. Nobody aggregates it publicly.
- **Vendor telemetry is a sample, published once a year.** The DBIR, Bitsight, Qualys and others publish aggregated remediation data from their own customers. The methods differ, and the data is about a year old when it appears.
- **KEV due dates are rules, not outcomes.** The KEV feed records a due date for every entry. It does not record whether anyone met it. [Confirmed]
- **Internet scans see only the edge.** CISA's Cyber Hygiene scans and Shadowserver's dashboards count exposed, vulnerable services. They cannot see internal systems or OT behind a firewall.
- **The units do not match.** Inflow is counted in CVEs. Remediation is counted in instances, assets, or organizations. One CVE can mean ten devices or ten million.
- **Policy changes the definition.** BOD 26-04 (10 June 2026) sets federal remediation timelines from asset exposure, KEV status, exploit automation, and technical impact. It also lets agencies defer low-risk vulnerabilities. [Confirmed] Deferral is the right call, and it means "capacity" now depends on triage as much as patching throughput.

This is why my model treats capacity as a swept assumption: I vary it across a wide range and show how much the answer moves.

### 4.3 What the public benchmarks say

| Indicator | 2024 | 2025 | Source | Tag |
|---|---|---|---|---|
| KEV vulnerabilities fully remediated | 38% | 26% | Verizon DBIR 2026 | Reported |
| KEV vulnerabilities unremediated | 12% | 16% | Verizon DBIR 2026 | Reported |
| Median days to full KEV remediation | 32 | 43 | Verizon DBIR 2026 | Reported |
| Median KEV CVEs per organization | 11 | 16 | Verizon DBIR 2026 | Reported |
| KEV instances still open at day 28 | 27% | 35% | Verizon DBIR 2026 | Reported |
| Instances fixed before KEV listing | 17% | 12% | Verizon DBIR 2026 | Reported |
| Instances fixed proactively (absolute) | 48.9M | 63.7M | Verizon DBIR 2026 | Reported |

The DBIR data covers more than 13,000 organizations. [Reported] Two findings matter most for this question:

1. **Throughput grew, but demand grew faster.** Defenders proactively patched 30% more instances in 2025 than in 2024. Over the same year the median organization had about 50% more KEVs to fix. [Reported] That is the closest public evidence of capacity falling behind demand, and it predates the October 2026 surge.
2. **There may be a ceiling.** Between 60% and 70% of KEV instances were still open at day 7 in every year from 2022 to 2025, "regardless of year, volume or organizational maturity." The DBIR authors call this a possible "speed of light" for remediation. [Reported]

Older and government data point the same way. Bitsight found that only 40% of KEVs were fixed by CISA's deadline in 2023, and that federal agencies bound by the directive were 63% more likely to meet it. [Reported] CISA's own Vulnerability Review for FY2024 and FY2025, based on scans of 8,852 and then 10,890 organizations, says KEVs are being patched faster but "most organizations continue to miss CISA's recommended remediation timelines." [Confirmed]

Meanwhile, the time allowed is shrinking. Since BOD 26-04, 152 of 194 new KEV entries (78%) carry a remediation window of three days or less. In September through November 2026, 84 of 123 new entries also required forensic triage. Before 2026, the default window was 21 days. [Confirmed, own computation from the KEV feed]

![Figure 4. Capacity watch](../figures/fig_capacity_watch.png)

*Figure 4. Left: new KEV entries per month and how many must be fixed within three days (CISA KEV feed). Right: KEV remediation benchmarks for 2024 and 2025 (Verizon DBIR 2026).*

### 4.4 Indicators to watch

These are the public indicators I propose to watch. Each one is either reproducible from this repository or published on a regular schedule.

| # | Indicator | Side | Source and cadence | What would signal the gap is closing |
|---|---|---|---|---|
| C1 | Share of KEV vulnerabilities fully remediated, and median days to fix | Capacity | Verizon DBIR, yearly | Full-fix share back above 38%, median back under 32 days |
| C2 | Share of KEV instances still open at day 7 and day 28 | Capacity | Verizon DBIR survival curve, yearly | Day-7 open share finally below 60%; day-28 below 27% |
| C3 | Proactive remediation volume vs KEV demand per organization | Capacity vs demand | Verizon DBIR, yearly | Throughput growth above growth in KEVs per organization |
| C4 | KEV remediation by deadline, and KEVs exposed beyond 30 days | Capacity | CISA Vulnerability Review (Cyber Hygiene), yearly; Bitsight (one-off, 2024) | A rising share fixed inside BOD 26-04 windows |
| C5 | Half-life of exposed vulnerable instances for each new edge-device KEV | Capacity | Shadowserver public dashboard, daily | Half-lives shrinking toward days, not weeks |
| D1 | KEV additions per month, and the count in the three-day tier | Demand | CISA KEV feed, daily; `data/processed/kev_remediation_windows_monthly.csv` | Additions flat or falling while C1 to C5 improve |
| D2 | EPSS mass of new CVEs by month and cohort | Demand | FIRST EPSS, daily; `data/processed/kev_share_by_cve_year.csv` | EPSS mass flat while volume rises (it is flat today) |
| D3 | New CVEs rated "automatable" with "total" technical impact | Demand | CISA Vulnrichment SSVC data, continuous | A falling share of automatable, total-impact CVEs |

How to read them together: the dark period is closing when the capacity indicators (C) improve faster than the demand indicators (D) grow. One good year on one indicator is not enough. I would want to see C2 and C3 move in the same direction for at least two DBIR cycles. [Speculation]

The 2027 DBIR, covering calendar 2026, will be the first public look at defender capacity during the surge. If day-28 open share rises again and proactive throughput does not keep pace with KEVs per organization, the gap is widening.

### 4.5 What I would ask for

The fix for the measurement gap is not hard. It is mostly publishing what already exists:

- **CISA** could publish aggregated BOD 26-04 compliance by timeline tier (share remediated on time, median days), the same way it publishes the KEV catalog.
- **Vulnerability management vendors** could publish a common, quarterly KEV survival curve (open at days 3, 7, 28, 90) with sample sizes, so results can be compared across vendors.
- **Internet scanning projects** could publish exposure half-lives per KEV as a dataset, not only as dashboards.

Shadowserver's dashboard is free to use with attribution, but its terms do not allow scraping. So C5 needs manual reads or a data-sharing agreement, and I have not automated it here.

## 5. The model

### 5.1 Structure

The model is a simple flow and queue, run monthly for 120 months from December 2026:

- E(t) = D(t) · s(t)
- C(t) follows an S-curve from C(0) toward a long-run multiple of C(0)
- B(t) = max(0, B(t−1) + E(t) − C(t))
- **Exit**: E < C for six months in a row with the backlog falling
- **Drain**: the first month after the peak when the backlog is at or below 1% of its peak

### 5.2 Measured inputs vs assumptions

| Input | Value | Status |
|---|---|---|
| D(0), CVEs per month | 16,768 (Sep to Nov 2026 mean) | Measured (NVD) |
| s(0), exploitable share | 0.23% (CVE-2026 cohort, CISA KEV) | Measured, floor |
| Mature share | 0.43% (CVE-2024 cohort) | Measured |
| r0 = C(0) / E(0) | 0.5 to 1.2 | Assumption |
| Long-run capacity multiple | 1.5× to 5× | Assumption |
| Long-run share multiple | 1× to 8× the mature share | Assumption |
| Disclosure surge and later decline | ranges in `model/config.toml` | Assumption |

Only the first three rows come from data. Everything else is an assumption, kept in one config file so anyone can change it.

### 5.3 Results

| Scenario | Key assumptions | Exit | Drain | Tag |
|---|---|---|---|---|
| Optimistic | r0 0.9, capacity ×4, share ×1.5 | month 3 | month 4 | Estimate |
| Vulnzero-18 | r0 0.8, capacity ×2, share flat, new-bug inflow falls sharply around month 18 | month 19 (Jul 2028) | month 31 (Jul 2029) | Estimate |
| Middle | r0 0.8, capacity ×3, share ×3 | none in 10 years | none | Estimate |
| Pessimistic | r0 0.6, capacity ×2, share ×8 | none in 10 years | none | Estimate |

![Figure 5. Model scenarios](../figures/fig_model_scenarios.png)

*Figure 5. Exploitable inflow (red), capacity (blue), and backlog (shaded) under four scenarios. All parameters other than D(0) and s(0) are assumptions.*

Across 20,000 random draws over the assumption ranges, 86% never exit within 10 years. Among the draws that do exit, the 10th, 50th, and 90th percentile exit months are 3, 34, and 59. [Estimate] That distribution reflects my assumption ranges, not the world.

A cleaner way to see what drives the result is the sensitivity grid. With the exploitable share held flat, exit comes at month 28 when capacity grows 3 times, month 17 at 5 times, and month 12 at 8 times. When the share escalates, those exits disappear. [Estimate]

## 6. About the 18 months

The "18 months" figure comes from Jason Clinton, Anthropic's deputy CISO. I pulled his posts directly from X. [Confirmed]

> "as bad as things have gotten in the past 4 days, they are going to get a lot worse before they get better. security leaders, never let a crisis go to waste: please go to your boards and ask for help right now. not for ai, for the basics. (we need to hold on for ~18 months.)"
>
> Jason Clinton, 22 Oct 2026, 1:43 PM EDT. https://x.com/JasonDClinton/status/2113325263157395456

When asked what happens in 18 months, he answered:

> "vulnzero. the scaling laws will have driven cyber mythos-class capabilities into small, cheap models and all software dev everywhere will be using models for fractions of pennies on the dollar to stop shipping security bugs permanently."
>
> Jason Clinton, 22 Oct 2026, 3:00 PM EDT. https://x.com/JasonDClinton/status/2113344839706456145

And later the same day:

> "no, only vulnzero in roughly mid 2028. there will still be lots of security problems"
>
> Jason Clinton, 22 Oct 2026, 6:44 PM EDT. https://x.com/JasonDClinton/status/2113401171360759820

So the 18 months is a forecast about when new code stops shipping security bugs. It is not a forecast that risk drops. Even if vulnzero arrives on time, the existing stock of vulnerable software stays in place, and 38% of exploitation observations already target CVEs more than ten years old (Cyentia and FIRST, data through May 2024). [Reported]

I kept 18 months as a scenario because it is a fair thing to test. The vulnzero-18 scenario reads Clinton literally: new CVE inflow falls sharply around month 18, the exploitable share stays flat, and capacity doubles. It closes in month 19. Then I stress-tested it:

| Change to vulnzero-18 | Exit | Drain |
|---|---|---|
| Base case | month 19 | month 31 |
| Capacity stays flat | none in 10 years | none |
| Capacity grows 1.5× | month 25 | month 51 |
| Capacity grows 3× | month 13 | month 20 |
| Exploitable share doubles | none in 10 years | none |
| Vulnzero arrives at month 30 | month 28 | month 47 |
| Vulnzero at half strength | none in 10 years | none |
| Vulnzero never arrives | none in 10 years | none |

An 18-month close needs three things at once: vulnzero on time and at full strength, a flat exploitable share, and capacity that roughly doubles. [Estimate] The first is a forecast. The second matches the evidence so far. The third is the watch area in section 4.

The best public measure of AI-written code security does not show vulnzero coming yet. Veracode's 2026 report finds a 56% security pass rate across more than 100 models, flat for about four years, with cross-site scripting and log injection at 15% and 12%. [Reported] AI-driven repair does look fast and cheap in controlled settings: in DARPA's AI Cyber Challenge final (August 2025), teams found 54 of 63 synthetic vulnerabilities and patched 43, at an average of about $152 per task. [Confirmed]

## 7. Evidence against my own thesis

I argue that the dark period ends when exploitable inflow drops below defender capacity, not when volume falls. Here is the strongest public evidence against that framing, or against the alarm around it:

- **The exploited share is flat.** GTIG reports that since May 2026, exploitation grew 127% while disclosures grew 128%. [Reported] If the share holds steady, volume is a usable proxy after all, and the scenarios with a rising share (middle, pessimistic) lose support.
- **AI-found bugs are not more exploitable.** VulnCheck found 14 of 1,061 AI-attributed vulnerabilities exploited (1.3%), the same as the base rate. About 200 CVEs a half-year reach KEV within 31 days, flat from 2024 to 2026. VulnCheck calls AI-assisted discovery "overhyped relative to the evidence available today." [Reported]
- **Old bugs dominate.** Cyentia and FIRST found 38% of exploitation targets CVEs more than ten years old, and half of exploited CVEs reach 0.02% of organizations or fewer. [Reported] A model focused on new inflow can miss where most of the risk sits.
- **The code is not getting safer yet.** Veracode's flat 56% pass rate cuts against any near-term vulnzero. [Reported]
- **Faster discovery may help defense.** CSET concluded that techniques that simply speed up discovery tend to benefit defenders. [Confirmed]
- **The KEV measure depends on curation.** CISA KEV additions doubled while CVEs rose 4.2 times. Part of the flat share could reflect how fast catalogs can confirm exploitation, not attacker behavior. VulnCheck's mid-November count (1,363 of 100,000-plus 2026 CVEs, about 1.4%) is about six times the CISA floor, so that floor is soft. This cuts both ways.
- **The thesis cannot be tested without a capacity measure.** That is the honest weak point, and it is why section 4 exists.

Evidence on the other side: exploitation after a public proof of concept now happens within hours or days (CrowdStrike), GTIG documented a fully autonomous patch-to-exploit pipeline, and the DBIR shows defenders were already slipping in 2025. [Reported]

## 8. What this means for OT and critical infrastructure

OT is where capacity is lowest, because patching a controller often means a maintenance window, vendor approval, and a safety review. A 2024 TXOne survey of 150 organizations reported that 85% do not patch OT regularly, and most patch quarterly or less often. [Reported] Against a three-day federal window for the most dangerous KEVs, that gap comes from how OT is built and maintained, and more staff alone will not close it.

The tools for OT already exist. NIST SP 800-82 Rev. 3 covers OT security, including transportation systems and other systems that touch the physical world. [Confirmed] IEC 62443 defines zones and conduits for segmenting control networks. CISA's Cross-Sector Cybersecurity Performance Goals 2.0 give smaller operators a prioritized baseline that now covers IT and OT together. [Confirmed] Clinton's August post made the same point in short form: "Network isolation described below (air-gaps and data diodes!) needed now!" (20 Aug 2026). [Confirmed]

For OT, isolation and compensating controls are capacity. Retiring exposure by segmenting a network counts the same as patching it. For transit, utilities, and other life-safety systems, that is the lever most likely to keep essential services running while patch cycles catch up. [Speculation]

## 9. Limitations and what would change my mind

- Capacity is unmeasured. Every duration in this paper depends on an assumption about it.
- CISA KEV is a floor and VulnCheck KEV is a vendor dataset. The true exploited share is somewhere in between.
- The DBIR, Bitsight, and Cyentia data are vendor samples and predate the October 2026 surge.
- EPSS mass is one snapshot of a 30-day probability.
- The model is deliberately simple. It has no per-sector detail, no asset counts, and no feedback from attacker economics.

I would change my view if the 2027 DBIR shows day-7 open share falling below 60% (capacity really scaling), or if the cohort exploited share for 2026 climbs well above the 2024 level as it matures (inflow really escalating).

## 10. Closing

The tools to get through this already exist: asset inventory, identity and access, secure configuration, patching, segmentation. What changed is the pace. Clinton's advice to go to the board "not for ai, for the basics" is the right call, and I would add one more ask: measure your own retirement capacity. Count how many KEVs you fix each month and how long they stay open. If enough of us publish that, even in aggregate, we will know when the dark period ends instead of guessing.

I think the data supports a cautiously hopeful read. Exploitable inflow is not tracking raw volume, and AI is making repair cheaper too. Whether that turns into an 18-month dip or a much longer slog comes down to capacity, and capacity is something defenders control.

## References

All accessed 3 December 2026.

1. NIST NVD CVE API 2.0. https://services.nvd.nist.gov/rest/json/cves/2.0 [Confirmed]
2. CISA Known Exploited Vulnerabilities catalog (JSON feed, catalogVersion 2026.12.03). https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json [Confirmed]
3. FIRST EPSS scores, model v2026.06.15, score date 2026-12-03. https://epss.empiricalsecurity.com/epss_scores-current.csv.gz [Confirmed]
4. NIST news release on NVD operations and record CVE growth, 15 April 2026. https://www.nist.gov/news-events/news/2026/04/nist-updates-nvd-operations-address-record-cve-growth [Confirmed]
5. CISA BOD 26-04, "Prioritizing Security Updates Based on Risk," 10 June 2026. https://www.cisa.gov/news-events/directives/bod-26-04-prioritizing-security-updates-based-risk [Confirmed]
6. CISA Vulnerability Review, Fiscal Years 2024 and 2025, August 2026. https://www.cisa.gov/sites/default/files/2026-09/cisa-vulnerability-review-fy-2024-2025_508.pdf [Confirmed]
7. CISA Vulnrichment. https://github.com/cisagov/vulnrichment [Confirmed]
8. CISA Cross-Sector Cybersecurity Performance Goals 2.0. https://www.cisa.gov/cross-sector-cybersecurity-performance-goals [Confirmed]
9. NIST SP 800-82 Rev. 3, Guide to Operational Technology (OT) Security, September 2023. https://csrc.nist.gov/pubs/sp/800/82/r3/final [Confirmed]
10. DARPA, AI Cyber Challenge results, August 2025. https://www.darpa.mil/news/2025/aixcc-results [Confirmed]
11. CSET, "Will AI Make Cyber Swords or Shields?" https://cset.georgetown.edu/publication/will-ai-make-cyber-swords-or-shields/ [Confirmed]
12. Jason Clinton (@JasonDClinton), X posts of 22 Oct 2026 and 20 Aug 2026. https://x.com/JasonDClinton/status/2113325263157395456 , https://x.com/JasonDClinton/status/2113344839706456145 , https://x.com/JasonDClinton/status/2113401171360759820 , https://x.com/JasonDClinton/status/2090543566682718542 [Confirmed]
13. Verizon, 2026 Data Breach Investigations Report, May 2026. https://www.verizon.com/business/resources/Te26/reports/2026-dbir-data-breach-investigations-report.pdf [Reported]
14. Bitsight, "A Global View of the CISA KEV Catalog: Prevalence and Remediation," May 2024. https://www.bitsight.com/sites/default/files/2024-04/bitsight-a-global-view-of-cisa-kev-catalog.pdf [Reported]
15. Google Threat Intelligence Group blog post on vulnerability discovery and exploitation trends in the AI era, 30 Sep 2026. https://cloud.google.com/blog/topics/threat-intelligence/vulnerability-discovery-and-exploitation-trends-in-the-ai-era [Reported]
16. Google Threat Intelligence Group blog post on agentic threat activity, 16 Nov 2026. https://cloud.google.com/blog/topics/threat-intelligence/agentic-threat-activity-crosses-a-significant-threshold [Reported]
17. VulnCheck, State of Exploitation 1H 2026 (blog). https://www.vulncheck.com/blog/state-of-exploitation-1h-2026 [Reported]
18. Hope Ruiz, VulnCheck, "What This Year's Recognition Signals About How Security Teams Are Changing," 20 Nov 2026. https://www.vulncheck.com/blog/recognition-signals-how-security-teams-are-changing [Reported, vendor]
19. Jessica Lyons, "This year's bug count just passed 100K," The Register, 13 Nov 2026, 20:52 UTC. https://www.theregister.com/security/2026/11/13/this-years-bug-count-just-passed-100k/5309882 [Reported]
20. Cyentia Institute and FIRST, EPSS study. https://www.cyentia.com/publication/epss-study/ [Reported]
21. Veracode, GenAI Code Security Report 2026. https://view.ceros.com/veracode/genai-code-security-report2026 [Reported]
22. CrowdStrike blog post on adversary exploitation timelines, 5 Nov 2026. https://www.crowdstrike.com/en-us/blog/adversaries-turn-vulnerability-ecosystem-against-defenders/ [Reported]
23. SecurityWeek, coverage of the TXOne 2024 OT patching survey. https://www.securityweek.com/organizations-still-not-patching-ot-due-to-disruption-concerns-survey/ [Reported]
24. Shadowserver Foundation, public dashboard. https://www.shadowserver.org/statistics/ [Confirmed, as a data source description]

## Reproducibility and license

All data, code, and figures are in the accompanying repository. To rebuild everything: run `scripts/fetch_data.py`, `scripts/process_data.py`, `model/dark_period_model.py`, `scripts/stress_vulnzero18.py`, `scripts/make_figures.py`, and `scripts/build_verification_table.py`. Raw downloads are not committed. `data/MANIFEST.json` records the snapshot date and file hashes used for this draft.

Text and figures: Creative Commons Attribution-NonCommercial 4.0 International (CC BY-NC 4.0). Code: PolyForm Noncommercial License 1.0.0.

Copyright 2026 Joel Waugh (https://github.com/joeldwaugh). This work was conceived, directed, reviewed, edited and arranged by Joel Waugh, with substantial assistance from AI assistants in drafting text and code. See `NOTICE.md`.
