"""Today's Pwned Passwords count for each SHA-1 in a dated top-N list.

Usage: python growth_from_hashlist.py <list.txt> <out.csv>

Input lines look like `count:sha1:plaintext` (Royce Williams' top-20k gists
for Pwned Passwords V2 and V6). Output adds today's count from the range
API and the growth factor, so strings whose count has not moved stand out.
"""
import csv, sys, time, urllib.request
from concurrent.futures import ThreadPoolExecutor

API = "https://api.pwnedpasswords.com/range/"

def lookup(row):
    old, h, plain = row
    h = h.upper()
    for attempt in range(6):
        try:
            req = urllib.request.Request(API + h[:5], headers={"User-Agent": "range-count-research"})
            with urllib.request.urlopen(req, timeout=30) as r:
                body = r.read().decode("ascii", "replace")
            for line in body.splitlines():
                if line.startswith(h[5:]):
                    return old, h, plain, int(line.split(":")[1])
            return old, h, plain, 0
        except Exception:
            time.sleep(1 + attempt * 2)
    return old, h, plain, -1

rows = []
with open(sys.argv[1], encoding="utf-8", errors="replace") as f:
    for line in f:
        if line.startswith("#") or not line.strip():
            continue
        parts = line.rstrip("\r\n").split(":", 2)
        if len(parts) < 2 or not parts[0].isdigit():
            continue
        rows.append((int(parts[0]), parts[1], parts[2] if len(parts) > 2 else ""))
with ThreadPoolExecutor(48) as ex, open(sys.argv[2], "w", newline="", encoding="utf-8") as fo:
    w = csv.writer(fo)
    w.writerow(["count_then", "sha1", "string", "count_now", "growth"])
    for old, h, plain, now in ex.map(lookup, rows):
        w.writerow([old, h, plain, now, round(now / old, 3) if old else ""])
print("rows", len(rows))
