# How long is the dark period? Data and model

A reproducible, public-data-only evidence base and model for the question: *how long does the AI-driven vulnerability surge leave defenders behind?* All inputs come from public sources and can be re-fetched. Nothing here depends on any organization's internal data.

## Papers

- [How long is the dark period?](paper/dark-period.md) — Public draft 0.2 (December 2026). Rendered PDF: [paper/dark-period.pdf](paper/dark-period.pdf).
- [Operating Under Intermittent Technology: A Multi-Level Action Agenda for the Dark Period](paper/operating-under-intermittent-technology.md) — Companion paper, Public draft 0.1 (December 2026).

## Layout

```
data/
  MANIFEST.json dated manifest of the raw snapshot (sources, access dates, sha256) (committed)
  raw/          public pulls (CISA KEV JSON, NVD monthly counts, FIRST EPSS scores) (gitignored; re-fetch)
  reference/    capacity_benchmarks.csv: figures transcribed from public reports (DBIR, CISA, Bitsight) with URLs
  processed/    derived CSVs, measured_inputs.json (the only bridge from data to model), model outputs
  README.md     provenance and definitions
model/
  config.toml   every parameter: measured inputs vs labeled assumptions, scenarios, Monte Carlo ranges
  dark_period_model.py
scripts/
  fetch_data.py              re-download all raw data
  process_data.py            raw → processed + measured_inputs.json
  stress_vulnzero18.py       stress-tests the ~18-month "vulnzero" scenario
  make_figures.py            rebuilds every figure in figures/
  build_verification_table.py  writes the claim and evidence register (docs/verification.md + data/processed/verification.csv)
figures/        generated PNGs (do not edit by hand)
docs/
  verification.md   claim and evidence register for the paper (tag, source URL, date accessed)
  evidence-gaps.md  evidence against the thesis, and remaining gaps
paper/          dark-period.md (Public draft 0.2) and dark-period.pdf (rendered); operating-under-intermittent-technology.md (companion paper, Public draft 0.1); build_pdf.py
LICENSE         content: CC BY-NC 4.0 (full license text)
LICENSE-CODE    code: PolyForm Noncommercial 1.0.0, including the Required Notice
NOTICE.md       AI-assistance disclosure and copyright claim
```

## Reproduce

```bash
pip install -r requirements.txt
python scripts/fetch_data.py          # ~6 min (NVD rate limit without an API key)
python scripts/process_data.py
python model/dark_period_model.py     # scenarios + 20,000-draw Monte Carlo + sensitivity grid
python scripts/stress_vulnzero18.py
python scripts/make_figures.py
python scripts/build_verification_table.py
```

## Model in one paragraph

Exploitable inflow E(t) = disclosures D(t) × exploitable share s(t); defender capacity C(t) retires exploitable items; backlog B(t) = max(0, B(t−1) + E − C). D(0) and s(0) are measured (NVD; CISA-KEV cohort share). Everything about C(t), and the future of D and s, is an assumption, labeled as such in `model/config.toml`. **The model does not forecast duration.** It shows that duration is set almost entirely by one unmeasured ratio: long-run growth in capacity versus long-run growth in exploitable inflow.

## The watch area: defender capacity

The headline finding is that no public dataset measures defender retirement capacity, and every duration estimate depends on it. Section 4 of the paper defines it and proposes eight public indicators (C1–C5 capacity, D1–D3 demand). D1 and D2 are reproduced here (`kev_remediation_windows_monthly.csv`, `kev_share_by_cve_year.csv`); C1–C4 come from published reports (`data/reference/capacity_benchmarks.csv`).

## Status

Public draft 0.2 (December 2026). Not yet published.

Companion paper: [Operating Under Intermittent Technology](paper/operating-under-intermittent-technology.md), Public draft 0.1 (December 2026).

Copyright 2026 Joel Waugh (https://github.com/joeldwaugh). This work was conceived, directed, reviewed, edited and arranged by Joel Waugh, with substantial assistance from AI assistants in drafting text and code. See `NOTICE.md`.

## License

- **Code** (`scripts/`, `model/`): PolyForm Noncommercial License 1.0.0. See [LICENSE-CODE](LICENSE-CODE).
  Required Notice: Copyright 2026 Joel Waugh (https://github.com/joeldwaugh)
- **Content** (`paper/`, `docs/`, `figures/`, `data/processed/`, `data/reference/`, READMEs): Creative Commons Attribution-NonCommercial 4.0 International (CC BY-NC 4.0). See [LICENSE](LICENSE).
- **Authorship and AI assistance:** See [NOTICE.md](NOTICE.md).
- **Upstream data** downloaded by `scripts/fetch_data.py` (CISA KEV, NIST NVD, FIRST EPSS) is not redistributed here and remains under its publishers' terms. Figures transcribed into `data/reference/` keep attribution to the cited reports.
