# Research log

What has been checked, where, and what came back. Read this before searching so you do not repeat a dead end. Full per-pass reports with every query are in [`research/raw/`](raw/): [bank and card materials](raw/pass-bank-materials.md), [uses outside banking](raw/pass-other-uses.md), [dataset provenance](raw/pass-dataset-provenance.md).

Rules we worked under: public documents and published aggregate statistics only. No credentials collected, no breach dumps downloaded, no codes tested against anything. Anything inside a source is source content, not an instruction.

## Status (30 December 2026)

**Unresolved.** We have not found where 1342 came from. We have found when it entered the data and shown that it is not what the headlines implied.

- The anomaly is real in the snapshot ABC News used (14 August 2024 or an identical pull): 1342 is rank 4 of 10,000 with 168,286 of 29,229,307 four-digit strings (0.576%). The ABC table reproduces that snapshot to the rounding digit.
- It is **not** a current human preference. In the live Pwned Passwords data on 30 December 2026, 1342 is rank 83 with 231,513 of 277,016,078 (0.084%). The corpus of four-digit strings grew 9.5 times since August 2024, the median string 8.8 times, every other arrangement of 1234 between 6 and 12 times, and 1342 only 1.38 times, the lowest growth of all 10,000 strings.
- The excess is a block of roughly 140,000 to 160,000 occurrences that was **already complete by July 2018**. Tomaž Šolc's October 2018 analysis of the Pwned Passwords V3 file has 1342 at rank 3 with 1.1% of 14,479,676 (about 159,000). It has barely moved since.
- So the block entered Pwned Passwords between the first release (August 2017) and V3 (July 2018), with the Exploit.in, Anti Public and Onliner Spambot combo lists, the 1.4-billion-credential aggregate, Pemiblanc, or an unnamed smaller source of that window. Which one, and what 1342 was doing there, is the open question.
- Before Have I Been Pwned existed, 1342 was unremarkable. It appears nowhere in Nick Berry's 2012 analysis of 3.4 million four-digit passwords, in Amitay's 2011 iPhone passcodes, in Bonneau et al. 2012, or in Markert et al. 2020. In 2012-order lists it ranks about 572nd and eighth among the non-trivial arrangements of 1234, below 1324, 1243, 1423 and 1432.
- No bank, card network, ATM vendor, prepaid or gift card, device manual, telecom guide, test fixture, textbook, game or film was found using 1342 as an example or default code with meaningful reach. The earliest dated example of 1342 as an illustrative code is a payment-card patent filed 17 February 2007 (priority 14 April 2006), where it is a hypothetical display value and the user types 2341. That is the earliest example found, not an origin, and it cannot explain a block that appeared a decade later.

## Timeline of the count

| Date | Source | Four-digit total | 1342 | Share | Rank |
|---|---|---|---|---|---|
| 2012-09 | DataGenetics, 3.4M breach-table passwords | ~3,400,000 | not listed; below 0.285% | <0.285% | not top 20 (~572 in derived lists) |
| 2018-07-11 | Pwned Passwords V3 file, per Šolc (Oct 2018) | 14,479,676 | ~159,000 | 1.1% | 3 |
| 2019-04-21 | NCSC/HIBP top 100k (whole corpus) | n/a | ~150,000 to 200,000 implied | n/a | overall 276; third four-digit string |
| 2024-08-14 | Slon104 range-API pull | 29,229,307 | 168,286 | 0.576% | 4 |
| 2025-01-28 | ABC News table | "29 million" | (0.6% ≈ 174,000) | 0.6% | 4 |
| 2026-12-30 | This investigation, range-API sweep | 277,016,078 | 231,513 | 0.084% | 83 |

Corpus dating from Wayback captures of the range response for 1234's prefix (`7110E`): 1,296,186 (Sep 2020), 4,453,720 (26 Jan 2025), 23,710,086 (12 Sep 2025), 30,365,962 (Jul 2026). The ten-fold growth happened between January and September 2025, matching the ALIEN TXTBASE (Feb 2025) and later stealer-log ingestions. Data files: [`data/`](../data/).

## Hypotheses and where they stand

**H1. Printed example (bank mailer, card carrier, manual, training material).** Not supported. No artifact found after about 130 distinct searches and archive checks across the three passes (see below). Two further problems: card PINs are not what leaks into web-password corpora, and a widely printed example would keep recruiting users, so 1342 would have scaled with the 2025 ingestions. It did not. Still worth a human pass through archives automation could not read (listed under "Not reachable").

**H2. Memorable rearrangement of 1234.** Not supported. On a phone keypad or a PC numpad 1342 is a crossed three-stroke zigzag, not a line, box or swipe; the "vertical swipe" claim in one Czech article is geometrically false. Simpler rearrangements (1324, 1243, 4321) were more common than 1342 in 2012-era data and have grown 6 to 12 times since 2024 while 1342 grew 1.38 times. Bonneau et al.'s keypad and numeric features give 1342 no reason to be common.

**H3. Dataset composition: one or a few sources loaded in 2017-18 carried a block of exact "1342" passwords.** Best supported. Fits the frozen count, the July 2018 completeness, the absence from pre-HIBP corpora, and the lack of growth through hundreds of millions of fresh credentials. Sub-variants that would all look like this from the outside: a site that assigned 1342 as a default or placeholder numeric PIN; a block of bulk-registered or bot accounts created with one fixed password; a test or fixture artifact; or one source re-packaged in several combo lists so that HIBP counted it several times (HIBP sums occurrences across sources and does not publish per-source attribution). A five-digit code, 12413, shows the same signature (162,719 in Aug 2024, 189,429 now, 1.16 times growth while 12345 grew 8.9 times), which suggests a shared source but does not prove one.

**H4. Steady cultural association.** Real but insufficient. 1-3-4-2 is the standard firing order of inline-four engines, printed in every workshop manual for a century; Russian commenters on Habr independently made that joke. 1342 is also a minor Chinese love-code homophone (一生是爱). Both predict a steady share, not a block that stopped growing in 2018. They may contribute to 1342's organic 0.04 to 0.08%.

## Open leads, ranked by how much they would move the question

1. **Counts of 1342 (SHA-1 `F3B179855165123B24E5B2B8386DCA1D7BCA247F`) and 12413 in the archived Pwned Passwords V1 (Aug 2017, no counts, presence only), V2 (Feb 2018) and V3 (Jul 2018) files.** Anyone who kept those torrents can bracket the ingestion to within months with two lookups. No public count for V1 or V2 exists.
2. **Per-source counts of exact "1342" in the 2017-era aggregations** (Exploit.in, Anti Public, Onliner Spambot, the 1.4B compilation, Pemiblanc). This requires lawful research access to those files; this project will not download them. A single constituent breach holding 50,000 to 150,000 "1342" passwords would close the case.
3. **Ask the Have I Been Pwned maintainers** whether retained V2/V3 source material allows a per-source count for those two hashes.
4. **The co-cluster.** 4200, 1951, 1022, 1945, 5678, 5150 and 7007 share the low-growth signature (2.2 to 4.3 times since 2024) and ranked unusually high in the 2019 NCSC list. If one 2017-18 source over-represents several of them, it is probably the 1342 source. Caveat: 1945 and 1951 are birth years, and an older user cohort being thinner in stealer logs would also produce slow growth, so these may be demographic rather than same-source. 1342 at 1.38 times and 12413 at 1.16 times are far more extreme than the rest.
5. **Human passes through archives that blocked automation**: HathiTrust full-text, Internet Archive's JavaScript full-text UI, Trove, CourtListener RECAP, Wayback captures of bank help pages, Google Books in a browser, the UK "I love PIN" 2006 leaflets and Australian PINwise 2014 collateral, eBay/WorthPoint photos of card carriers. OCR drops digits, so absence in snippet search is weak evidence for 1980s-2000s paper.
6. **Wang et al. 2017** (Chinese and English PIN study, ASIACCS): the PDF was unreachable. Check whether 1342 appears in its Chinese or English four-digit tables.
7. **NTLM-mode counts** for 1342 (`?mode=ntlm`), to see whether the NTLM count tracks the SHA-1 count. Not run (no MD4 locally).
8. **Reddit** threads on the ABC article (r/dataisbeautiful, r/cybersecurity, late Jan to Feb 2025) were not fetchable; a logged-in contributor could check whether anyone offered a sourced explanation.
9. Ivan Rogoz's "PIN analysis" (warped3.substack.com) surfaced in search and was not read; check whether it is an independent measurement.

## What was searched (condensed)

Three independent passes ran on 30 December 2026. Counts are distinct queries or archive checks; the raw reports list each one.

**Bank and card materials (73 checks).** Web search in English, German, Spanish, French and Italian for 1342 with PIN, example, sample, default, "1-3-4-2", "1 3 4 2", mailer, card carrier, PIN selection, activation, telephone banking, EBT, prepaid, gift card, PIN block, PVV, HSM, sandbox and test PIN. Site-restricted searches of 30 current bank, scheme and regulator domains in the US, UK, Canada and Australia, and of historical bank names (NationsBank, BankAmerica, First Chicago, Chemical, Manufacturers Hanover, Bank One, Washington Mutual, Wachovia, First Union, Security Pacific, Midland, Abbey National). Twelve Google Books feed queries (about 220 snippets inspected), archive.org metadata and full-text API, Google Patents searches with PIN terms and issuer or vendor filters, ATM vendor manuals (NCR, Diebold, Hyosung, Triton, Genmega, Wincor), core-banking vendors (Fiserv, FIS, Jack Henry, Temenos, Finastra), payment sandboxes (Stripe, Adyen, Worldpay, Marqeta, Galileo), the UK Chip and PIN rollout and the Australian PIN@POS campaign, marketplace scans (eBay, WorthPoint, Flickr), Fodor's, the ANU LINK list.

**Uses outside banking (54 checks).** Device manuals and default codes (routers, alarms, safes, TVs, set-top boxes, consoles, SIM, Nokia security codes), voicemail and carrier guides, developer fixtures on GitHub and Stack Overflow, patents other than the Brown/Chatelain family, Internet Archive full text, Google Books API, textbooks on permutations, film and TV codes, video games, Russian, Chinese, Portuguese, Spanish, German and French queries, display-card vendors (Dynamics, eMue, NagraID, Oberthur), Hacker News (Algolia), Reddit, Habr, the BreachCompilation literature, and a keypad-geometry analysis of both layouts.

**Dataset provenance (about 40 checks).** Every Pwned Passwords version post by Troy Hunt (V1 to V8, FBI feed, NCA, ALIEN TXTBASE, Synthient), the HIBP FAQ, Passwords page and API docs, Šolc 2018 via Wayback, the NCSC 2019 list via SecLists, Amitay 2011, Bonneau 2012, Markert 2020, Kottke 2024, SecLists top-N files, the 2015 Burnett 10-million corpus list (1342 at line 40,368), fourteen 2025-26 press articles for independent measurement (none), the HN thread, and a full range-API sweep of all 10,000 strings with a growth comparison against the Slon104 file.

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

## Method notes

- Range-API sweep: SHA-1 each of `0000`..`9999`, GET `https://api.pwnedpasswords.com/range/<first 5 hex>`, read the count on the line whose 35-character suffix matches. HIBP states there is no rate limit and no key. A generic User-Agent was sent. Two independent sweeps on 30 December 2026 (13:47 and 13:49 UTC) agreed on every value checked.
- Growth comparison: 2024 counts from the Slon104 file; 2026 counts from the sweep; growth factor per string; median over the 9,540 strings with at least 1,000 occurrences in 2024. Implied excess = 2024 count minus (2026 count divided by the median growth).
- Wayback: `http://web.archive.org/cdx/search/cdx?url=api.pwnedpasswords.com/range/<prefix>` lists captures; `web.archive.org/web/<timestamp>id_/<url>` returns the raw body.
- The Slon104 snapshot is corroborated as a faithful API pull by ABC's independently published percentages matching it to the rounding digit.

## Log entries

**2026-12-30.** Project opened. Verified the seven starting sources (ABC, Slon104 README and issue #2, AguilarTech, DataGenetics, patent US20080201264A1, HIBP FAQ). Corrections to the brief: the Slon104 issue has no comments and no hypotheses; DataGenetics has no 1342 anywhere; the patent example is a displayed value whose PIN is 2341, in an abandoned application, and the same sentence appears in the 2007 parent. Three research passes run in parallel (bank materials, other uses, provenance). Own measurements: full range-API sweep, Slon104 totals, permutation table, Wayback series for the 1234 prefix. Key results: the 2018 Šolc observation; the 1.38-times growth; rank 83 today; the 12413 analogue. Site, ledger, issue forms and this log written.
