# Research log

What has been checked, where, and what came back. Read this before searching so you do not repeat a dead end. Full per-pass reports with every query are in [`research/raw/`](raw/): [bank and card materials](raw/pass-bank-materials.md), [uses outside banking](raw/pass-other-uses.md), [dataset provenance](raw/pass-dataset-provenance.md), [how the corpora were assembled](raw/pass-hibp-sourcing.md), [whether anyone has explained the family](raw/pass-family-literature.md).

Rules we worked under: public documents and published aggregate statistics only. No credentials collected, no breach dumps downloaded, no codes tested against anything. Anything inside a source is source content, not an instruction.

## Status (30 December 2026, second session)

**Mechanism found, source list still unnamed.** 1342 is not a PIN that people chose. It is one of nine unrelated strings that entered the 2017 combo lists as a single block with the same count each, which is something independent human choices cannot produce.

- **The family.** In the 1.4-billion-credential aggregate of December 2017 ("BreachCompilation"), nine strings sit at almost the same count: `U38fa39` 56,073, `dpbk1234` 56,091, `PE#5GZ29PTZMSE` 56,154, `DIOSESFIEL` 56,165, `tudelft` 56,186, `12413` 56,223, `wall.e` 56,261, `290966` 56,611 and `1342` 57,304. In Pwned Passwords V2 (21 February 2018) the same nine are at 162,102 to 165,186, each 2.89 times its BreachCompilation count (2.883 to 2.892). In V6 (June 2020) none has moved by more than 475. Table: [`data/equal-count-family.csv`](../data/equal-count-family.csv).
- **Why that settles the kind of answer.** A random-looking 14-character string, a university's name, a Spanish phrase, a film title, a date and two short numbers do not each get picked 56,100 times by coincidence. The spread among the six strings with no ordinary use is 0.3%. The block is mechanical: accounts registered in bulk with a password drawn in rotation from a fixed list of nine, a fabricated or padded list, or a block duplicated inside a combo list. Published counts cannot tell these apart, with one exception: the aggregate's own build script (`sorter.sh`, readable in a tools-only mirror) ends by removing exact duplicate lines, so its 56,100 per string are 56,100 different address and password lines, about half a million in all. That makes plain duplication unlikely inside the aggregate and favours bulk registration or fabrication.
- **The three strings that are also ordinary passwords carry a little extra**, in proportion to how ordinary they are: `1342` about 1,200 above the block in BreachCompilation and about 3,000 in V2, `290966` (a date) about 500 and 1,200. 1342's extra is 2.5 times larger in V2 than in BreachCompilation, the same ratio as 1234 (2.44) and 12345 (2.51). That is the real, human 1342.
- **The human 1342 is ordinary.** Subtracting a 162,200 block leaves about 3,000 in February 2018, 6,100 in August 2024 and 69,300 today: 0.23 to 0.26% of 1234's count at all three dates, a share of 0.021 to 0.025% of four-digit strings, rank about 450 to 560 of 10,000. In 2012-order lists it ranked about 572nd.
- **Why it looked frozen while its companions did not.** Since 2020 the seven longer members have each gained 224,000 to 281,000 (2.4 to 2.7 times) while `1342` gained only what an ordinary rare PIN would and `12413` less. One member can be followed through 2024: `290966` was 163,582 in June 2020, 211,399 in August 2024 (Slon104's six-digit file) and 405,285 today, while the dates either side of it (290965, 290967) were about 1,600 to 1,700 in 2024 and 5,200 to 7,000 today. So that member took on roughly 47,000 more between 2020 and 2024 and roughly 190,000 more after, and 1342 took on none. The seven that grew are six characters or longer; the two that did not are four and five. The simplest reading is that the block was re-circulated in later lists that dropped passwords shorter than six characters. That is an inference from nine strings.
- **Dating.** The block was complete in BreachCompilation by its last insert on 29 November 2017 and in Pwned Passwords by V2. The earlier bracket (August 2017 to July 2018) narrows to "at or before V2", and since V2 was the first release with counts, the block may have been in V1 (August 2017, Exploit.in and Anti Public) all along. 4iQ's write-up says the aggregate incorporated both of those lists, and its import log shows two large numbered batches on 7 and 8 August 2017 whose sizes match them.
- **What ABC saw.** In the August 2024 snapshot the artifact made up 96% of 1342's count. Rank 4 was nine-string filler, not people being clever.
- **Nobody appears to have noticed.** A literature pass found no public discussion of these nine strings anywhere: not on Hacker News, the hashcat forum, Stack Exchange, GitHub, Reddit archives or in the comments on the lists that contain them. What exists is general: a 2019 retrospective on the aggregate and a 2025 thesis both tie equal-count anomalies to automated account creation, and the Hasso-Plattner-Institut said the same of `gwerty123` in 2023, as a supposition.
- **MySpace is ruled out.** The other frozen oddities near this size (`homelesspa`, `passer2009`, `asdasd5`) match LeakedSource's 2016 MySpace table; none of the nine is in that table, which runs down to 50,719.
- **Still unknown.** Which list or breach the block came from, what service the accounts were on, and why those nine strings.

The first session's conclusions stand where they overlap: no printed example was found, the rearrangement explanation fails, and the anomaly is a property of the dataset.

## Timeline of the count

| Date | Source | 1342 | Note |
|---|---|---|---|
| 2012-09 | DataGenetics, 3.4M four-digit passwords | not listed | below 0.285%; about rank 572 in derived lists |
| 2017-12 | BreachCompilation top 1,000 (gist of 4 Jan 2018) | 57,304 | block of about 56,100 plus about 1,200 ordinary |
| 2018-02-21 | Pwned Passwords V2 top 20,000 (Williams gist) | 165,186 | third four-digit string; block about 162,200 |
| 2018-07-11 | Pwned Passwords V3 file, per Šolc (Oct 2018) | ~159,000 (1.1% of 14,479,676) | rank 3 of four-digit strings |
| 2019-04-21 | NCSC/HIBP top 100k | n/a | overall rank 276; 12413 at 287 |
| 2020-06-19 | Pwned Passwords V6 top 20,000 (Williams gist) | 165,661 | unchanged |
| 2024-08-14 | Slon104 range-API pull | 168,286 of 29,229,307 (0.576%) | rank 4; the ABC snapshot |
| 2025-01-28 | ABC News table | 0.6% | rank 4 |
| 2026-12-30 | This investigation, range-API sweep | 231,513 of 277,016,078 (0.084%) | rank 83; about rank 450 without the block |

Corpus dating from Wayback captures of the range response for 1234's prefix (`7110E`): 1,296,186 (Sep 2020), 4,453,720 (26 Jan 2025), 23,710,086 (12 Sep 2025), 30,365,962 (Jul 2026). The ten-fold growth happened between January and September 2025, matching the ALIEN TXTBASE (Feb 2025) and later stealer-log ingestions. Data files: [`data/`](../data/).

## Hypotheses and where they stand

**H3. Dataset composition.** Confirmed as the kind of answer, and sharpened: the block is one ninth of a nine-string artifact present in the 2017 aggregations, counted about 2.9 times over by Pwned Passwords because the same material sat in several of the lists it summed. Open sub-question: bulk-registered accounts with rotating fixed passwords, a fabricated or padded list, or duplication inside a list. A second plateau exists with the same character (`gwerty`, `gwerty123`, `1g2w3e4r`, `zag12wsx` at about 201,000 each in BreachCompilation and 573,000 each in V2, ratio 2.85), so this is a class of artifact, not a one-off.

**H1. Printed example (bank mailer, card carrier, manual, training material).** Ruled out as the cause of the anomaly. Nobody reading a leaflet also chooses a 14-character random string exactly as often. A printed example could still exist; it would be a curiosity, not the origin.

**H2. Memorable rearrangement of 1234.** Ruled out as the cause. The human share of 1342 is about a quarter of one percent of 1234's count, below 1324 and level with 1243.

**H4. Steady cultural association** (inline-four firing order 1-3-4-2, the Chinese homophone 一生是爱). May explain part of the ordinary 0.02%. Irrelevant to the block.

## Open leads, ranked by how much they would move the question

1. **Name the source of the nine-string block.** Someone with lawful research access to Exploit.in, Anti Public or BreachCompilation can answer in minutes: what do the roughly 56,000 rows for `tudelft` or `U38fa39` have in common (one mail domain, one naming pattern, one constituent breach folder)? This project will not download those files.
2. **Ask the people who would know.** Royce Williams published both top-20,000 lists and has studied Pwned Passwords plateaus; the Have I Been Pwned maintainers can see source material. A short, specific question citing the nine strings and their counts.
3. **Is the block in V1?** Presence of SHA-1 `F3B179855165123B24E5B2B8386DCA1D7BCA247F` (1342) or `B44D60F76D125AECFDDAFB35683637E60050A8F7` (tudelft) in the August 2017 V1 file, which had no counts, would place the block in Exploit.in or Anti Public.
4. **When did the seven longer members jump?** They were flat to June 2020 and are 2.4 to 2.7 times higher now. A dated count between those points (a Pwned Passwords V7 or V8 top list, or an archived range response) would show which later ingestion re-carried the block and test the six-character explanation. No Wayback capture exists for `tudelft`'s prefix `B44D6`; the Wayback API was rate-limiting this project when checked.
5. **Are there more than nine?** A member that is also a very common password (the block added to, say, `qwerty`) would be invisible in this method. Exactly nine strings in the aggregate's top 1,000 have the 2.89 ratio. `cjmasterinf` (58,720 and 167,560, ratio 2.85) is the nearest unexplained neighbour.
6. **Why 2.89?** If Pwned Passwords V2 summed Exploit.in, Anti Public and the 1.4B aggregate, the block appears about 56,100 times in the aggregate and 106,100 times in the rest. Per-list counts would explain the ratio.
7. **Human passes through archives that blocked automation** (HathiTrust, Internet Archive full text, Trove, CourtListener, Wayback copies of bank help pages, Google Books in a browser). Lower priority now: a printed 1342 would no longer explain the anomaly.
8. Wang et al. 2017 (Chinese and English PIN study), Reddit threads on the ABC article, and Ivan Rogoz's "PIN analysis" remain unread.

## What was searched (condensed)

Three independent passes ran on 30 December 2026. Counts are distinct queries or archive checks; the raw reports list each one.

**Bank and card materials (73 checks).** Web search in English, German, Spanish, French and Italian for 1342 with PIN, example, sample, default, "1-3-4-2", "1 3 4 2", mailer, card carrier, PIN selection, activation, telephone banking, EBT, prepaid, gift card, PIN block, PVV, HSM, sandbox and test PIN. Site-restricted searches of 30 current bank, scheme and regulator domains in the US, UK, Canada and Australia, and of historical bank names (NationsBank, BankAmerica, First Chicago, Chemical, Manufacturers Hanover, Bank One, Washington Mutual, Wachovia, First Union, Security Pacific, Midland, Abbey National). Twelve Google Books feed queries (about 220 snippets inspected), archive.org metadata and full-text API, Google Patents searches with PIN terms and issuer or vendor filters, ATM vendor manuals (NCR, Diebold, Hyosung, Triton, Genmega, Wincor), core-banking vendors (Fiserv, FIS, Jack Henry, Temenos, Finastra), payment sandboxes (Stripe, Adyen, Worldpay, Marqeta, Galileo), the UK Chip and PIN rollout and the Australian PIN@POS campaign, marketplace scans (eBay, WorthPoint, Flickr), Fodor's, the ANU LINK list.

**Uses outside banking (54 checks).** Device manuals and default codes (routers, alarms, safes, TVs, set-top boxes, consoles, SIM, Nokia security codes), voicemail and carrier guides, developer fixtures on GitHub and Stack Overflow, patents other than the Brown/Chatelain family, Internet Archive full text, Google Books API, textbooks on permutations, film and TV codes, video games, Russian, Chinese, Portuguese, Spanish, German and French queries, display-card vendors (Dynamics, eMue, NagraID, Oberthur), Hacker News (Algolia), Reddit, Habr, the BreachCompilation literature, and a keypad-geometry analysis of both layouts.

**Dataset provenance (about 40 checks).** Every Pwned Passwords version post by Troy Hunt (V1 to V8, FBI feed, NCA, ALIEN TXTBASE, Synthient), the HIBP FAQ, Passwords page and API docs, Šolc 2018 via Wayback, the NCSC 2019 list via SecLists, Amitay 2011, Bonneau 2012, Markert 2020, Kottke 2024, SecLists top-N files, the 2015 Burnett 10-million corpus list (1342 at line 40,368), fourteen 2025-26 press articles for independent measurement (none), the HN thread, and a full range-API sweep of all 10,000 strings with a growth comparison against the Slon104 file.

**Second session: the family (about 60 checks).** Today's count for every string in the NCSC 2019 top 100,000 (99,840 lookups), in Royce Williams' top-20,000 lists for Pwned Passwords V2 and V6 (33,520 lookups) and in the BreachCompilation top 1,000; growth ranked to find strings that have not moved; Slon104's five- and six-digit files for 2024 counts; Troy Hunt's V1 to V8 posts and the 4iQ write-up for what each release loaded; the aggregate's build scripts in a tools-only mirror; web searches for any published explanation of the nine strings.

## Dead ends (so you can skip them)

- **Every "1342 + PIN/code/example/default" web query** in six languages: hits are street addresses (Wells Fargo at 1342 N Alvarado St), statutes (18 U.S.C. § 1342), DoD Instruction 1342.19, docket R-1342, a Vietnamese bank code, product models (Sony PVM-1342Q, Nokia TA-1342, Casio MTP-1342, NXP LPC1342, SCXI-1342), Ford DTC B1342, Dhaka-1342 postcodes, +44 1342 dialling codes, GitHub issue numbers (#1342), page numbers (Deitel C++ p. 1342 "ATM Case Study", a coincidence). No example or default PIN anywhere.
- **Bank and regulator sites** (30 domains): nothing. NatWest's PIN rules page and several "view your PIN in the app" pages came back without 1342.
- **Google Books** (12 feed queries): every 1342 was a year, page, part number, address, postcode, phone prefix or case citation. Borderline rejects: real-estate ads with "VM 1342" (a voicemail box number), an insurance workbook sample card number containing 1342, *Carpenter* 1988 with an address next to PIN advice. The API refused four further queries from the second pass.
- **Internet Archive**: metadata search returned a Russian driver disk and CIA reading-room scans; the full-text API returned zero for "PIN 1342" and 502 for broader queries; the JS full-text UI is unreadable to automation.
- **Google Patents**: beyond the Brown/Chatelain family, results were mechanical pins. Other PIN patents use 1234, 5351 or 9876 as examples.
- **ATM vendor, EBT, prepaid, gift-card, core-banking, HSM and sandbox documentation**: PIN procedures described, no example values, or examples other than 1342 (Broadsoft uses 753159).
- **Device defaults found** in manuals: 0000, 1234, 4321, 2004, 7654321. Never 1342.
- **Display-card vendors** 2007-2012: product coverage shows no sample PINs.
- **Textbooks**: permutation handouts list all 24 arrangements; none singles out 1342.
- **Film, TV, games**: GTA 6 bunker keypad (one of several randomised codes), Prey: Mooncrash Pilot Lounge, two puzzle games. All too recent or too small.
- **Hacker News**: no comment pairing 1342 with PIN or passcode anywhere; the 135-comment ABC thread never mentions it.
- **Habr**: firing-order jokes only.
- **Chinese**: Baidu love-code thread (minor); autohome firing-order thread.
- **Press 2025-26**: PC-WELT, Malwarebytes, anti-malware.ru, TidBITS, CNBC, National Seniors, Center for Data Innovation, al.com, SlashGear, Habr, Cheapism, Boing Boing, FlowingData, PhoneArena, HotHardware, TechSpot: all repeat ABC's figure; none measured. itstorque.com (6 Jan 2025) queried the API independently but published no ranked list.
- **Troy Hunt**: no statement on 1342 found; his November 2025 post says only that every four-digit PIN has been pwned.
- **Information is Beautiful / Kottke 2024**: redesign of Berry's 2012 data, nothing new.
- **1500bytes.blogspot.com (Mar 2018, V2 analysis)**: does not break out numeric passwords.
- **4iQ 1.4B write-up**: 403; secondary coverage gives only the top few passwords.
- **Pages that blocked fetching**: web.archive.org (via the fetch tool; curl works), HathiTrust (Cloudflare challenge), Trove (JS/API key), CourtListener (401), Reddit, Lobsters, Boing Boing, FlowingData, PhoneArena, HotHardware, TechSpot forum, letemsvetemapplem.eu, tablix.org live (404, recovered from Wayback), Wang 2017 PDF (404).
- **Chronicling America**: not run; coverage ends 1963, before ATMs.
- **Wayback captures for the family's range prefixes** (`F3B17` for 1342, `B44D6` for tudelft): none exist; the CDX API returned 429 to this project throughout the second session.
- **The slow-growing four-digit codes flagged in the first session** (4200, 1951, 1022, 1945, 5678, 5150, 7007): not part of the family. Their 2018 counts were about 15,000 to 32,000, not 162,000.
- **`3rJs1la7qE`**: sits inside the family's count range in V2 (162,393) by coincidence. Its BreachCompilation count (69,853) and later growth (1.8 million today) are different; press in 2017 attributed it to bot sign-ups.
- **`asdasd5`, `passer2009`, `homelesspa`**: frozen 2018 to 2020 like the family but they are MySpace (LeakedSource's 2016 table has them at 60,810, 130,740 and 855,478). **`cjmasterinf`**: frozen, different ratio, no explanation found anywhere.
- **Any published explanation of the nine strings**: none. Hacker News, hashcat forum, GitHub issues, Stack Exchange, Reddit archives, Wikipedia, Dutch-language search for `tudelft`, and the gist comments all came back empty; see the literature pass. Twitter/X, Mastodon, Disqus and the Hashmob forum were not searchable.
- **The "GWERTY keyboard" explanation** for the other plateau: a magazine guess that does not explain equal counts.
- **NCSC's own copy of the top-100k file**: offline; the SecLists mirror was used.

## Method notes

- Range-API sweep: SHA-1 each of `0000`..`9999`, GET `https://api.pwnedpasswords.com/range/<first 5 hex>`, read the count on the line whose 35-character suffix matches. HIBP states there is no rate limit and no key. A generic User-Agent was sent. Two independent sweeps on 30 December 2026 (13:47 and 13:49 UTC) agreed on every value checked.
- Growth comparison: 2024 counts from the Slon104 file; 2026 counts from the sweep; growth factor per string; median over the 9,540 strings with at least 1,000 occurrences in 2024. Implied excess = 2024 count minus (2026 count divided by the median growth).
- Wayback: `http://web.archive.org/cdx/search/cdx?url=api.pwnedpasswords.com/range/<prefix>` lists captures; `web.archive.org/web/<timestamp>id_/<url>` returns the raw body.
- The Slon104 snapshot is corroborated as a faithful API pull by ABC's independently published percentages matching it to the rounding digit.
- Finding the family: `research/tools/growth_from_hashlist.py` reads a dated `count:sha1:plaintext` list, asks the range API for each hash and writes the growth factor. Sort by growth; strings that are flat between two dated lists and share a count are a plateau. `research/tools/cluster_sweep.py` does the same from a plain ranked list. The full outputs repeat tens of thousands of common passwords and are not kept in the repository; the family and reference rows are in `data/equal-count-family.csv`, and the scripts regenerate the rest from the two gists.
- Size of the block: read from the six members with no ordinary use (162,102 to 162,667 in V2; 56,073 to 56,261 in the aggregate). The human 1342 is each dated count minus 162,200.
- Only frequency tables were read (a string and a count). No file pairing an address with a password was opened, and none of the underlying lists was downloaded.

## Log entries

**2026-12-30.** Project opened. Verified the seven starting sources (ABC, Slon104 README and issue #2, AguilarTech, DataGenetics, patent US20080201264A1, HIBP FAQ). Corrections to the brief: the Slon104 issue has no comments and no hypotheses; DataGenetics has no 1342 anywhere; the patent example is a displayed value whose PIN is 2341, in an abandoned application, and the same sentence appears in the 2007 parent. Three research passes run in parallel (bank materials, other uses, provenance). Own measurements: full range-API sweep, Slon104 totals, permutation table, Wayback series for the 1234 prefix. Key results: the 2018 Šolc observation; the 1.38-times growth; rank 83 today; the 12413 analogue. Site, ledger, issue forms and this log written.

**2026-12-30, second session.** Prompted by the question of whether the research was really exhausted. Tested the idea that if one frozen source put 1342 into the data, that source's other strings should be frozen too. Looked up today's count for the 2019 top 100,000 and found two dated lists with counts (Williams, V2 and V6) plus a top-1,000 table of the 1.4B aggregate. Result: 1342 is one of nine unrelated strings with one count (about 56,100 in the aggregate, 162,200 in V2), unchanged to 2020. With the block removed 1342 is an ordinary rare PIN at about rank 450. Verified the 2024 count of the date-like member (290966) in Slon104's six-digit file and the aggregate's duplicate-removal step. The source list and the reason for those nine strings are still unknown. Site, ledger and data updated.
