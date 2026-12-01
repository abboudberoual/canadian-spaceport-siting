"""Merge the cloud link check with the browser re-check (2026-12-01) into one verdict per bibliography entry.

Inputs: review/linkcheck_2026-12-01_cloud.csv (analysis/check_links.py, cloud workspace; most hosts proxy-blocked)
        review/linkcheck_2026-12-01_browser_exceptions.csv (every URL the browser re-check did NOT find OK)
The browser re-check (Claude desktop app's built-in browser on Aboud's computer) covered every URL and DOI that the
cloud run could not reach: same-origin fetch() per host, then direct navigation for anything that failed. Any URL it
covered that is not listed in the exceptions file returned HTTP 2xx (ADS returned 202). DOIs: all 15 confirmed
registered via https://doi.org/api/handles/<doi> (responseCode 1).
Output: review/linkcheck_2026-12-01.csv and a printed summary."""
import csv, pathlib, collections
root = pathlib.Path(__file__).resolve().parents[1]
rows = list(csv.DictReader(open(root / "review/linkcheck_2026-12-01_cloud.csv", encoding="utf-8")))
exc = {r["url"]: r for r in csv.DictReader(open(root / "review/linkcheck_2026-12-01_browser_exceptions.csv", encoding="utf-8"))}
for r in rows:
    if r["doi"] and r["doi_status"] != "ok":
        r["doi_status"], r["doi_detail"] = "ok", "registered (doi.org handle API, browser)"
    if r["url"] and r["url_status"] != "ok":
        if r["url"] in exc:
            r["url_status"], r["url_detail"] = exc[r["url"]]["status"], exc[r["url"]]["detail"] + " (browser)"
        else:
            r["url_status"], r["url_detail"] = "ok", "2xx (browser)"
    s = (r["doi_status"], r["url_status"])
    r["verdict"] = "resolves" if "ok" in s else "dead" if "dead" in s else "unconfirmed"
cols = list(rows[0].keys())
with open(root / "review/linkcheck_2026-12-01.csv", "w", newline="", encoding="utf-8") as fh:
    w = csv.DictWriter(fh, fieldnames=cols); w.writeheader(); w.writerows(sorted(rows, key=lambda r: (r["verdict"], r["key"])))
print("verdicts:", dict(collections.Counter(r["verdict"] for r in rows)))
for r in sorted(rows, key=lambda r: (r["verdict"], r["key"])):
    if r["verdict"] != "resolves": print(f'  {r["verdict"]:12s} {r["key"]:32s} {r["url_status"]:12s} {r["url"]}')
