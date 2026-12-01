"""Check that every reference in lit/refs.bib has a DOI or URL that resolves (PLAN.md, milestone S1).

For each BibTeX entry:
  - DOI: asked of the DOI handle API (https://doi.org/api/handles/<doi>). responseCode 1 means the DOI
    is registered. This avoids publisher bot-blocking, which says nothing about whether the DOI exists.
  - URL: fetched with GET (redirects followed, browser-like User-Agent).

Status classes (per link):
  ok            HTTP 2xx after redirects, or DOI registered
  dead          HTTP 404 or 410, or DOI not registered
  bot_blocked   HTTP 401/403/405/406/429/451/503 from the site itself: the page may exist but refuses scripts
  proxy_blocked the session's egress proxy refused the host; not checkable from this workspace
  error         timeout, TLS or connection error, other HTTP codes

An entry "resolves" if its DOI is ok or its URL is ok. Entries that are only bot_blocked / proxy_blocked /
error are "unconfirmed" (need a manual browser check), not "dead".

Usage: python analysis/check_links.py [out_prefix]   (default review/linkcheck_<today>)
Writes <out_prefix>.csv (one row per entry) and prints a summary.
"""
import csv, datetime, pathlib, re, sys, concurrent.futures as cf
import requests

root = pathlib.Path(__file__).resolve().parents[1]
today = datetime.date.today().isoformat()
out = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else root / f"review/linkcheck_{today}"
UA = {"User-Agent": "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0 Safari/537.36",
      "Accept": "text/html,application/xhtml+xml,application/pdf;q=0.9,*/*;q=0.8"}
BOT = {401, 403, 405, 406, 429, 451, 503}


def entries(text):
    for m in re.finditer(r"(?ms)^@(\w+)\s*\{\s*([^,\s]+)\s*,(.*?)(?=^@|\Z)", text):
        body = m.group(3)
        f = lambda name: (re.search(name + r"\s*=\s*\{(.*?)\}\s*(?:,|\}\s*$)", body, re.S | re.I) or [None, ""])[1].strip()
        yield {"key": m.group(2), "type": m.group(1).lower(), "doi": f(r"\bdoi"), "url": f(r"\burl")}


def classify_exc(e):
    s = str(e)
    if isinstance(e, requests.exceptions.ProxyError) or "Tunnel connection failed" in s:
        return "proxy_blocked", re.sub(r"\s+", " ", s)[:80]
    return "error", type(e).__name__


def check_url(url):
    try:
        r = requests.get(url, headers=UA, timeout=25, allow_redirects=True, stream=True)
        r.close()
        c = r.status_code
        st = "ok" if 200 <= c < 300 else "dead" if c in (404, 410) else "bot_blocked" if c in BOT else "error"
        return st, str(c)
    except Exception as e:  # noqa: BLE001
        return classify_exc(e)


def check_doi(doi):
    doi = re.sub(r"^https?://(dx\.)?doi\.org/", "", doi)
    try:
        r = requests.get(f"https://doi.org/api/handles/{doi}", timeout=25)
        if r.status_code == 200 and r.json().get("responseCode") == 1:
            return "ok", "registered"
        if r.status_code == 404:
            return "dead", "not registered"
        return "error", str(r.status_code)
    except Exception as e:  # noqa: BLE001
        return classify_exc(e)


def run(e):
    e["doi_status"], e["doi_detail"] = check_doi(e["doi"]) if e["doi"] else ("", "")
    e["url_status"], e["url_detail"] = check_url(e["url"]) if e["url"] else ("", "")
    if "ok" in (e["doi_status"], e["url_status"]):
        e["verdict"] = "resolves"
    elif "dead" in (e["doi_status"], e["url_status"]) and e["doi_status"] in ("", "dead") and e["url_status"] in ("", "dead"):
        e["verdict"] = "dead"
    elif not e["doi"] and not e["url"]:
        e["verdict"] = "no_link"
    else:
        e["verdict"] = "unconfirmed"
    return e


if __name__ == "__main__":
    es = list(entries((root / "lit/refs.bib").read_text(encoding="utf-8")))
    with cf.ThreadPoolExecutor(16) as ex:
        res = list(ex.map(run, es))
    cols = ["key", "type", "verdict", "doi", "doi_status", "doi_detail", "url", "url_status", "url_detail"]
    with open(f"{out}.csv", "w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=cols, extrasaction="ignore")
        w.writeheader(); w.writerows(sorted(res, key=lambda r: (r["verdict"], r["key"])))
    from collections import Counter
    print(f"entries={len(res)} checked={today}")
    print("verdicts:", dict(Counter(r["verdict"] for r in res)))
    print("url status:", dict(Counter(r["url_status"] or "-" for r in res)))
    print("doi status:", dict(Counter(r["doi_status"] or "-" for r in res)))
    pb = Counter(re.sub(r"^https?://([^/]+).*", r"\1", r["url"]) for r in res if r["url_status"] == "proxy_blocked")
    print("proxy-blocked hosts:", dict(pb.most_common()))
