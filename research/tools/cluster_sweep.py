"""Look up today's Pwned Passwords count for every string in a ranked list.

Usage: python cluster_sweep.py <ranked-list.txt> <out.csv> [limit]

The input is one string per line, most common first (the NCSC/HIBP 2019
top-100k list). For each string this hashes it with SHA-1, asks the
k-anonymity range API for the 5-character prefix, and reads the count on
the matching suffix line. Nothing but public aggregate counts is read.
"""
import csv, hashlib, sys, time, urllib.request
from concurrent.futures import ThreadPoolExecutor

API = "https://api.pwnedpasswords.com/range/"

def lookup(item):
    rank, pw = item
    h = hashlib.sha1(pw.encode("utf-8")).hexdigest().upper()
    pre, suf = h[:5], h[5:]
    for attempt in range(6):
        try:
            req = urllib.request.Request(API + pre, headers={"User-Agent": "range-count-research"})
            with urllib.request.urlopen(req, timeout=30) as r:
                body = r.read().decode("ascii", "replace")
            for line in body.splitlines():
                if line.startswith(suf):
                    return rank, pw, int(line.split(":")[1])
            return rank, pw, 0
        except Exception:
            time.sleep(1 + attempt * 2)
    return rank, pw, -1

def main():
    src, out = sys.argv[1], sys.argv[2]
    limit = int(sys.argv[3]) if len(sys.argv) > 3 else None
    with open(src, encoding="utf-8", errors="replace") as f:
        items = [(i + 1, l.rstrip("\r\n")) for i, l in enumerate(f) if l.rstrip("\r\n")]
    if limit:
        items = items[:limit]
    t0 = time.time()
    done = 0
    with ThreadPoolExecutor(48) as ex, open(out, "w", newline="", encoding="utf-8") as fo:
        w = csv.writer(fo)
        w.writerow(["rank_2019", "string", "count_now"])
        for row in ex.map(lookup, items):
            w.writerow(row)
            done += 1
            if done % 5000 == 0:
                print(done, round(time.time() - t0), "s", flush=True)
    print("done", done, round(time.time() - t0), "s")

main()
