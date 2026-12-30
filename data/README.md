# Data

Published aggregate statistics only. Nothing here identifies a person, an account or a breach record.

- `slon104-2024-08-14-hibp-4digit-counts.txt`: per-code occurrence counts for all 10,000 four-digit strings in Have I Been Pwned's Pwned Passwords, as retrieved by the Slon104 repository on 2024-08-14 (MIT licence; copied verbatim from `DATA - have i been pwned - 14.08.2024/HIBP 4 digit wordlist heat.txt`). Total 29,229,307. This is the snapshot whose top-50 matches the ABC News table of 28 January 2025.
- `pwnedpasswords-4digit-2026-12-30.csv`: the same 10,000 counts retrieved from the public k-anonymity range API (`https://api.pwnedpasswords.com/range/<5 hex>`) on 2026-12-30, with rank.
- `corpus-growth-1234.csv`: the count for `1234` at six dates, from Wayback Machine captures of the range-API response for its SHA-1 prefix `7110E`, used to date the growth of the corpus. No captures exist for the prefix of `1342` (`F3B17`), `1324` (`F3341`) or `4321` (`D5F12`) as of 2026-12-30.
- `equal-count-family.csv`: the nine strings that share one count, with their counts in the 1.4B aggregate's top 1,000 (December 2017), Pwned Passwords V2 (21 February 2018) and V6 (19 June 2020) from Royce Williams' top-20,000 gists, the Slon104 files (14 August 2024, numeric strings only) and the range API (30 December 2026). Also the four-string `gwerty` plateau, four other frozen oddities and reference strings. Every string in it already appears in published top-password lists.
- `permutations-1234.csv`: the 24 arrangements of the digits 1, 2, 3, 4 with their counts and ranks in both snapshots and the growth factor between them.

To reproduce the live scan: SHA-1 each string `0000`..`9999`, request the range for its first five hex characters, and read the count for the matching 35-character suffix. HIBP states there is no rate limit and no key is needed.
