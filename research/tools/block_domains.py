#!/usr/bin/env python3
"""What do the accounts behind the nine-string block have in common?

For anyone who already holds a copy of one of the 2017 lists (Exploit.in,
Anti Public, the 1.4-billion aggregate). Point this at the copy. It reads
`address:password` lines, keeps only the lines whose password is one of the
block's strings (or a control), and prints counts:

  - how many lines each string has
  - which mail domains they sit on
  - what shape the part before the @ has (letters, digits, lengths)
  - which top-level folder or file of the copy they came from

It never writes an address, a mailbox name or a password other than the
target strings already published on the site. Domains with fewer than
--min-domain lines are folded into "(other)" so a personal domain cannot
single anyone out. The report is safe to post in an issue.

    python block_domains.py /path/to/copy --out block-report.json

Standard library only. Reads plain text and .gz; streams, so memory stays flat.
"""
import argparse
import collections
import gzip
import json
import os
import re
import sys

BLOCK = ["U38fa39", "dpbk1234", "PE#5GZ29PTZMSE", "DIOSESFIEL", "tudelft",
         "12413", "wall.e", "290966", "1342"]
SECOND_PLATEAU = ["gwerty123", "zag12wsx", "gwerty", "1g2w3e4r"]
UNEXPLAINED = ["cjmasterinf"]
# Ordinary passwords of similar size, to show what a normal domain mix looks like.
CONTROLS = ["1423", "1243", "trustno1"]

SEPARATORS = (":", ";", "\t", "|")


def split_line(line):
    """Return (address, password) or None. The address is the part before the
    first separator that follows the @, so passwords containing ':' survive."""
    at = line.find("@")
    if at < 1:
        return None
    best = -1
    for sep in SEPARATORS:
        i = line.find(sep, at)
        if i != -1 and (best == -1 or i < best):
            best = i
    if best == -1:
        return None
    return line[:best], line[best + 1:]


def shape(local):
    """Mailbox name reduced to character classes with run lengths: 'jsmith1984'
    becomes 'a6 9 4' -> 'a6-d4'. Nothing of the name itself is kept."""
    out = []
    prev, run = None, 0
    for ch in local:
        if ch.isalpha():
            cls = "a"
        elif ch.isdigit():
            cls = "d"
        else:
            cls = ch if ch in "._-+" else "x"
        if cls == prev:
            run += 1
        else:
            if prev is not None:
                out.append(prev + (str(run) if prev in "adx" else ""))
            prev, run = cls, 1
    if prev is not None:
        out.append(prev + (str(run) if prev in "adx" else ""))
    return "-".join(out)


def open_any(path):
    if path.endswith(".gz"):
        return gzip.open(path, "rt", encoding="latin-1", errors="replace")
    return open(path, "r", encoding="latin-1", errors="replace")


def walk(paths):
    for root in paths:
        if os.path.isfile(root):
            yield root, os.path.basename(root)
            continue
        base = os.path.abspath(root)
        for dirpath, _dirs, files in os.walk(base):
            rel = os.path.relpath(dirpath, base)
            top = rel.split(os.sep)[0] if rel != "." else "(top level)"
            for name in files:
                yield os.path.join(dirpath, name), top


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("paths", nargs="+", help="files or folders of address:password lines")
    ap.add_argument("--out", default="block-report.json")
    ap.add_argument("--extra", action="append", default=[], help="another password string to tally (repeatable)")
    ap.add_argument("--min-domain", type=int, default=20, help="fold domains with fewer lines into (other)")
    ap.add_argument("--top", type=int, default=40, help="how many domains and shapes to list per string")
    args = ap.parse_args()

    groups = {}
    for s in BLOCK:
        groups[s] = "block"
    for s in SECOND_PLATEAU:
        groups[s] = "second-plateau"
    for s in UNEXPLAINED:
        groups[s] = "unexplained"
    for s in CONTROLS:
        groups[s] = "control"
    for s in args.extra:
        groups[s] = "extra"
    targets = set(groups)

    stats = {s: {"lines": 0, "domains": collections.Counter(), "tlds": collections.Counter(),
                 "shapes": collections.Counter(), "local_len": collections.Counter(),
                 "folders": collections.Counter()} for s in targets}
    files = lines = unparsed = 0

    for path, top in walk(args.paths):
        files += 1
        try:
            fh = open_any(path)
        except OSError as e:
            print("skip %s: %s" % (path, e), file=sys.stderr)
            continue
        with fh:
            for raw in fh:
                lines += 1
                line = raw.rstrip("\r\n")
                parts = split_line(line)
                if parts is None:
                    unparsed += 1
                    continue
                address, password = parts
                if password not in targets:
                    continue
                local, _, domain = address.rpartition("@")
                domain = domain.strip().lower()
                st = stats[password]
                st["lines"] += 1
                st["domains"][domain] += 1
                st["tlds"][domain.rsplit(".", 1)[-1] if "." in domain else "(none)"] += 1
                st["shapes"][shape(local)] += 1
                st["local_len"][len(local)] += 1
                st["folders"][top] += 1
        if files % 200 == 0:
            print("%d files, %d lines read" % (files, lines), file=sys.stderr)

    report = {"files_read": files, "lines_read": lines, "lines_without_address": unparsed, "strings": {}}
    for s in sorted(targets, key=lambda k: (groups[k], k)):
        st = stats[s]
        n = st["lines"]
        named = [(d, c) for d, c in st["domains"].most_common() if c >= args.min_domain]
        other = n - sum(c for _d, c in named)
        report["strings"][s] = {
            "group": groups[s],
            "lines": n,
            "distinct_domains": len(st["domains"]),
            "top_domains": named[:args.top] + ([["(other)", other]] if other else []),
            "top_tlds": st["tlds"].most_common(15),
            "top_mailbox_shapes": st["shapes"].most_common(args.top),
            "distinct_mailbox_shapes": len(st["shapes"]),
            "mailbox_length": sorted(st["local_len"].items()),
            "source_folders": st["folders"].most_common(args.top),
        }
        if n:
            d0 = named[0] if named else ("(other)", other)
            s0 = st["shapes"].most_common(1)[0]
            print("%-16s %-14s %8d lines | top domain %s %.0f%% | top shape %s %.0f%%" % (
                s, groups[s], n, d0[0], 100.0 * d0[1] / n, s0[0], 100.0 * s0[1] / n))
        else:
            print("%-16s %-14s        0 lines" % (s, groups[s]))

    with open(args.out, "w", encoding="utf-8") as fh:
        json.dump(report, fh, indent=1)
    print("\n%d files, %d lines read. Report: %s (counts only, no addresses)" % (files, lines, args.out))


if __name__ == "__main__":
    main()
