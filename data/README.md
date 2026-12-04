# Data provenance

All files are public and reproducible with `python scripts/fetch_data.py` followed by `python scripts/process_data.py`. Access dates are recorded in `raw/MANIFEST.json`. Snapshot used for the current results: 2026-12-03 (America/New_York).

## MANIFEST.json (committed)

Written by `scripts/process_data.py`: source URLs, access dates, file sizes and sha256 of the raw snapshot, plus row counts. Raw files themselves are gitignored.

## raw/ (gitignored)

| File | Source | Notes |
|---|---|---|
| `cisa-kev-YYYY-MM-DD.json` | CISA Known Exploited Vulnerabilities catalog, https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json | Snapshot catalogVersion 2026.12.03, 1,811 entries. `dateAdded` is the KEV addition date, not the exploitation date. |
| `nvd-monthly-published-YYYY-MM-DD.json` | NVD CVE API 2.0, https://services.nvd.nist.gov/rest/json/cves/2.0 (`pubStartDate`/`pubEndDate`, `totalResults` only) | Count of CVE records by NVD publication date, Jan 2023 to the access date. Not CVE-ID year. Counts can be revised as records are added or rejected. |
| `epss-scores-YYYY-MM-DD.csv.gz` | FIRST EPSS daily scores, https://epss.empiricalsecurity.com/epss_scores-current.csv.gz | Header line carries the model version and score date (v2026.06.15, 2026-12-03). Also used as the universe of published (non-rejected) CVE IDs. |

## processed/

| File | Built by | Definition |
|---|---|---|
| `nvd_published_monthly.csv` | process_data.py | CVEs published per month (NVD). The last row is partial. |
| `kev_additions_monthly.csv` | process_data.py | CISA KEV additions per month. |
| `kev_share_by_cve_year.csv` | process_data.py | Cohort-clean exploited-share floor: CVE IDs of year Y in CISA KEV ÷ CVE IDs of year Y in the EPSS universe. Recent cohorts are immature (exploitation lags publication). |
| `epss_vs_kev_2026.csv` | process_data.py | For CVE-2026 IDs: KEV membership rate by EPSS score bucket. |
| `measured_inputs.json` | process_data.py | Headline measured values, plus `model_inputs`, the only values the model takes from data. |
| `model_{optimistic,middle,pessimistic}.csv`, `model_summary.json`, `sensitivity_grid_middle.csv` | model/dark_period_model.py | Illustrative model outputs under the assumptions in `model/config.toml`. |
| `kev_remediation_windows_monthly.csv` | process_data.py | Per month of KEV addition: entries, median days from dateAdded to dueDate, counts by window (≤3, 4–14, 15–21, >21 days), forensic-triage and known-ransomware counts. Demand on defender capacity (indicator D1). |
| `vulnzero18_stress.csv` | scripts/stress_vulnzero18.py | Exit and drain months for the vulnzero-18 scenario under single-parameter changes. |
| `verification.csv` | scripts/build_verification_table.py | Machine-readable claim and evidence register for the paper (docs/verification.md). |

## reference/

`capacity_benchmarks.csv`: remediation-capacity benchmarks transcribed by hand from public reports (Verizon DBIR 2026, CISA Vulnerability Review FY2024/2025, Bitsight 2024), one row per figure with URL, access date and tag. These are not fetched automatically; check them against the source when updating.

## Caveats

- CISA KEV is a confirmed-exploitation **floor**, curated by a single agency. VulnCheck reported that by 1 November 2026 its own KEV had tracked 1,363 of the year's 100,000-plus published CVEs as exploited in the wild, or about 1.4% (Hope Ruiz, 20 Nov 2026). That catalog is not included here; it requires an account.
- The ID-year cohort is a proxy for the publication cohort. A small number of CVE-2026 IDs were published in late 2025 and vice versa.
- No dataset here measures defender remediation capacity. That quantity is an assumption in the model.
