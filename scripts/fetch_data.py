#!/usr/bin/env python3
"""Fetch every public dataset used by the analysis into data/raw/.

Sources (all public, no API key required):
  - CISA KEV catalog JSON
  - NVD CVE API 2.0: monthly count of CVEs by publication date (totalResults only)
  - FIRST EPSS: full daily scores CSV
Re-running overwrites files and records the access date in data/raw/MANIFEST.json.
"""
import calendar, datetime as dt, json, time, urllib.request
from pathlib import Path

RAW = Path(__file__).resolve().parents[1] / "data" / "raw"
RAW.mkdir(parents=True, exist_ok=True)
UA = {"User-Agent": "dark-period-research (public reproducibility script)"}
TODAY = dt.date.today()

def get(url, timeout=120):
    return urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=timeout).read()

def fetch_kev():
    url = "https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json"
    (RAW / f"cisa-kev-{TODAY}.json").write_bytes(get(url))
    return url

def nvd_count(start, end):
    url = ("https://services.nvd.nist.gov/rest/json/cves/2.0?"
           f"pubStartDate={start}T00:00:00.000&pubEndDate={end}T23:59:59.999&resultsPerPage=1")
    for attempt in range(6):
        try:
            return json.loads(get(url))["totalResults"]
        except Exception as ex:  # NVD rate-limits unauthenticated clients (5 req / 30 s)
            print("retry", start, ex, flush=True)
            time.sleep(10 * (attempt + 1))
    raise RuntimeError(f"NVD failed {start}")

def fetch_nvd(first_year=2023):
    counts = {}
    y, m = first_year, 1
    while (y, m) <= (TODAY.year, TODAY.month):
        last = calendar.monthrange(y, m)[1]
        end = min(dt.date(y, m, last), TODAY)
        counts[f"{y}-{m:02d}"] = {"count": nvd_count(f"{y}-{m:02d}-01", end.isoformat()),
                                  "through": end.isoformat()}
        print(y, m, counts[f"{y}-{m:02d}"], flush=True)
        time.sleep(6.5)
        y, m = (y + 1, 1) if m == 12 else (y, m + 1)
    (RAW / f"nvd-monthly-published-{TODAY}.json").write_text(json.dumps(
        {"source": "NVD CVE API 2.0, pubStartDate/pubEndDate, totalResults", "counts": counts}, indent=1))
    return "https://services.nvd.nist.gov/rest/json/cves/2.0"

def fetch_epss():
    url = "https://epss.empiricalsecurity.com/epss_scores-current.csv.gz"
    try:
        data = get(url, 300)
    except Exception:
        url = "https://epss.cyentia.com/epss_scores-current.csv.gz"
        data = get(url, 300)
    (RAW / f"epss-scores-{TODAY}.csv.gz").write_bytes(data)
    return url

if __name__ == "__main__":
    import sys
    which = sys.argv[1:] or ["kev", "epss", "nvd"]
    manifest_path = RAW / "MANIFEST.json"
    manifest = json.loads(manifest_path.read_text()) if manifest_path.exists() else {}
    for name in which:
        url = {"kev": fetch_kev, "nvd": fetch_nvd, "epss": fetch_epss}[name]()
        manifest[name] = {"url": url, "accessed": TODAY.isoformat()}
        manifest_path.write_text(json.dumps(manifest, indent=1))
