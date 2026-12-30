# Pass: how Pwned Passwords and the 1.4B aggregate were assembled

Run 30 December 2026 (second session). Public pages only. Dates are the pages' own.

## Pwned Passwords releases

- **V1, 3 Aug 2017.** Exploit.in: 805,499,391 rows, 593,427,119 unique emails, 197,602,390 unique passwords. Anti Public: 562,077,488 rows, 457,962,538 unique emails, 96,684,629 passwords not already in Exploit.in. Then unnamed "other data sources". Total 306,259,512, raised next day to 319,935,446 (case variants). SHA-1 only, no counts. <https://www.troyhunt.com/introducing-306-million-freely-downloadable-pwned-passwords/>
- **V2, 21 Feb 2018.** Named additions: the 711M Onliner Spambot dump and the 1.4B "dark web" credentials; other sources unnamed. 501,636,842 unique, 3,033,858,815 occurrences. The count is how many times a password appeared in the data sources. 3,472,226 junk records flagged by CynoSure Prime were removed. The post notes the 1.4B set held identical pairs with different delimiters. It does not say in so many words that V1's sources are summed in, though it describes V2 as V1 expanded. <https://www.troyhunt.com/ive-just-launched-pwned-passwords-version-2/>
- The 2,844-breach collection post is dated 26 Feb 2018, after V2, and does not mention Pwned Passwords.
- **V3, 13 Jul 2018.** Pemiblanc plus breaches since V2; 517,238,891. **V4, 17 Jan 2019.** Collection #1; 551,509,767. **V5, 9 Jul 2019.** 555,278,657. **V6, 19 Jun 2020.** 572,611,621. **V7, 19 Nov 2020.** 613,584,246 (from an archived copy of the HIBP Passwords page; no blog post found). **V8, 20 Dec 2021.** NCA corpus, 225,665,425 new; 847,223,402.
- No explicit statement was found that the same pair appearing in three lists is counted three times. The closest are the V2 phrase about passwords appearing many times over in the same sources and the HIBP page's description of the count as times seen in the source data breaches. Nothing says pairs are deduplicated across sources. Blog comments (Disqus) were not readable.

## The 1.4B aggregate ("BreachCompilation")

- 4iQ write-up, 8 Dec 2017 (archived): 41 GB, found 5 Dec 2017, last insert 29 Nov 2017, 1,400,553,869 pairs, aggregating 252 previous breaches including Anti Public and Exploit.in; 385 million pairs (14%) were new against those two combined. <http://web.archive.org/web/20171216141112/https://medium.com/4iqdelvedeep/1-4-billion-clear-text-credentials-discovered-in-a-single-database-3131d0a1ae14>
- A tools-only mirror of its scripts (no credential data) is at <https://github.com/adon90/BreachCompilation>. `sorter.sh` ends with `sort $path -u` on every shard: exact duplicate lines are removed; delimiter or case variants survive. Verified by this project.
- `imported.log` has 252 entries. On 2017-08-07 it logs 111 numbered files totalling about 24.9 GB and on 2017-08-08 ten numbered files totalling about 17.3 GB. Those sizes match Troy Hunt's May 2017 descriptions of Exploit.in (111 text files, just over 24 GB) and Anti Public (about 17 GB). The identification is an inference; the log does not name them.

## Exploit.in and Anti Public

- Hunt, 4 May 2017: 222 million accounts common to both; 63% of Exploit.in not in Anti Public. <https://www.troyhunt.com/password-reuse-credential-stuffing-and-another-1-billion-records-in-have-i-been-pwned/>
- BinaryEdge, 24 Jul 2017 (archived): 65.6% repeated passwords in Anti Public; its count tables are images and were not read.
- No published analysis of specific junk blocks in either list was found.

## Slon104 repository

`DATA - have i been pwned - 14.08.2024/` holds three-, four-, five- and six-digit count files covering every string of each length. Verified by this project: `1342 : 168286`, `12413 : 162719`, `290966 : 211399`; neighbouring dates `290965 : 1585`, `290967 : 1742`.

## Not confirmed

The aggregate's original README text; any published account of fabricated or padded entries in it; SpyCloud's post (unreadable).
