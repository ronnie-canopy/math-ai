"""Search theorem statements with the public TheoremSearch API (theoremsearch.com).

python3 theorem_search.py "statement in words" ["another wording" ...] [--known TITLE] [-n 8]

Queries leave this computer. Send published statements and general methods, not new results.
--known names a relevant published paper. The script reports whether any of its theorems can be
found, which shows how much an empty search is worth.
"""
import argparse
import json
import urllib.request
from concurrent.futures import ThreadPoolExecutor

URL = "https://api.theoremsearch.com/search"


def search(query, **options):
    body = json.dumps({"query": query, **options}).encode()
    head = {"Content-Type": "application/json", "User-Agent": "research-kit"}
    try:
        with urllib.request.urlopen(urllib.request.Request(URL, body, head), timeout=60) as reply:
            return json.load(reply)["theorems"]
    except (OSError, ValueError, KeyError) as error:
        return error


def show(items):
    for t in items:
        paper = t["paper"]
        text = " ".join((t.get("slogan") or t.get("body") or "").split())
        print(f"  {t['similarity']:.2f}  {paper.get('year')}  {paper['title'][:70]}, {t['name'][:40]}\n        {text[:200]}")


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("queries", nargs="+")
    p.add_argument("--known")
    p.add_argument("-n", type=int, default=8)
    a = p.parse_args()
    failed = False
    with ThreadPoolExecutor(3) as pool:
        for q, found in zip(a.queries, pool.map(
                lambda q: search(q, n_results=a.n, db_top_k=max(100, 2 * a.n)), a.queries)):
            print("\n" + q)
            if isinstance(found, Exception):
                failed = True
                print("  SEARCH FAILED", found)
            else:
                show(found)
    if a.known:
        found = search(a.queries[0], n_results=5, paper_filter=a.known)
        print("\nRecall test,", a.known)
        if isinstance(found, Exception):
            failed = True
            print("  SEARCH FAILED", found)
        elif found:
            show(found)
        else:
            print("  None of its theorems are searchable. An empty result above is weak evidence.")
    if failed:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
