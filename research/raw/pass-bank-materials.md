# Pass: bank and payment-card materials

Date of pass: 2026-12-30. Scope: dated, publicly viewable artifacts in which `1342` appears as an example, sample, default or demonstration PIN in bank, card-network, ATM-vendor, prepaid/EBT/gift-card, or banking-software material. Public documents only; no credentials collected, no breach dumps downloaded, no codes tested against any account or device. (The HIBP k-anonymity range API was queried for published occurrence counts of hash prefixes, which is the same public statistic the ABC News and Slon104 analyses used.)

Headline: **no bank or payment-card artifact using `1342` as an example PIN was found** in any of the archives or search engines checked below. The only dated artifact with `1342` as an illustrative PIN value that this pass could confirm on the page is a QSecure patent family (2007), which is not bank-issued and had negligible public circulation. Separately, a dataset check made during this pass (section "Cross-pass finding") shows the `1342` spike is a property of the Have I Been Pwned corpus as it stood in 2024, not of four-digit passwords generally, which makes a bank-exposure explanation less likely, not more.

## Method (queries run, archives checked, in order)

Numbered so the dead-ends section can refer back. "WS" = web search (extended mode unless noted); "GB" = Google Books volumes feed (`google.com/books/feeds/volumes?q=`); "IA-meta" = archive.org advancedsearch (metadata fields only); "IA-fts" = archive.org full-text API (`be-api.us.archive.org/fts/v1/search`); "GP" = Google Patents.

1. WS `"1342" "PIN" bank example "debit card"`
2. WS `"example PIN" OR "sample PIN" "1342"`
3. WS `"your PIN is 1342" OR "PIN 1342" OR "e.g. 1342" OR "1-3-4-2"`
4. WS `"1342" PIN why so common password hypothesis bank mailer`
5. WS `"1342" ATM "demo" OR "training" PIN NCR OR Diebold OR Hyosung OR Triton`
6. WS `"Geheimzahl 1342" OR "PIN-Code 1342" OR "code secret 1342" OR "código 1342" OR "codice 1342"`
7. IA-meta `"1342" AND (PIN OR "personal identification number") AND (bank OR ATM OR "debit card")`
8. GB `"PIN" "1342" bank`
9. HathiTrust full-text `"PIN 1342"` (phrase, full view) — blocked (see dead ends)
10. GP fetch of US20080201264A1 (full text, 4 segments) — the starting-point patent
11. Fetch of ABC News article (methodology, table ranks)
12. Fetch of Slon104 issue #2 (hypotheses offered)
13. IA-meta `"PIN 1342" OR "1342 PIN" OR "PIN is 1342" OR "PIN of 1342"`
14. GB `"PIN 1342" OR "1342 PIN" OR "PIN is 1342" OR "PIN of 1342" OR "enter 1342"`
15. GB `"1342" "personal identification number"`
16. GB `"1342" ATM PIN "for example"`
17. GP search `"1342" PIN "personal identification number"` (238 results, first page inspected)
18. CourtListener RECAP API `"PIN" "1342" (bank OR ATM OR "debit card")` — 401, needs API token
19. WS site-restricted: bankofamerica.com, chase.com, wellsfargo.com, citi.com, capitalone.com, usbank.com + `"1342" PIN`
20. WS site-restricted: barclays.co.uk, lloydsbank.com, natwest.com, hsbc.co.uk, santander.co.uk, nationwide.co.uk + `"1342" PIN`
21. WS site-restricted: commbank.com.au, anz.com, nab.com.au, westpac.com.au, td.com, rbc.com, scotiabank.com + `"1342" PIN`
22. WS `"1342" "PIN mailer" OR "card carrier" OR "PIN selection" OR "choose your PIN" OR "select your PIN" bank`
23. WS `"1342" PIN "gift card" OR "prepaid card" OR "EBT" OR "Green Dot" OR "NetSpend" OR "MoneyCard" example`
24. WS `"1342" PIN Fiserv OR "Jack Henry" OR FIS OR Temenos OR Finastra OR Symitar documentation example`
25. WS `"1342" PIN manualslib OR "user manual" OR "quick start" "default PIN" OR "example PIN" OR "sample PIN"`
26. WS (standard) `QSecure "dynamic PIN" card Kerry Brown 2007 Visa pilot "Q-Chip" product`
27. Fetch of DataGenetics 2012 PIN analysis (checked for 1342)
28. IA-meta `"1342" AND ("PIN mailer" OR "card carrier" OR "cash machine" OR "cashpoint" OR "automated teller")`
29. GB `"1342" "enter your PIN" OR "your PIN" OR "PIN number" ATM card`
30. GP fetch of parent application US20070241183A1 (full text, 3 segments) and grant US8201747B2 (2 segments)
31. IA-fts `"PIN 1342" OR "1342 PIN"`
32. Wayback CDX for bankofamerica.com and chase.com URLs containing "pin" — blocked (see dead ends)
33. WS `"1342" "PIN block" OR "PVV" OR "PIN verification" OR "payShield" OR "IBM 3624" OR "ISO 9564" example PIN`
34. WS `"test PIN" OR "sandbox PIN" OR "test card" "1342" payment gateway Stripe OR Adyen OR Worldpay OR Marqeta OR Galileo issuing`
35. WS site-restricted fdic.gov, ffiec.gov, ncua.gov, fns.usda.gov, consumerfinance.gov + `"1342" PIN`
36. WS site-restricted usa.visa.com, visa.com, mastercard.com, mastercard.us, interac.ca, link.co.uk, eftpos.com.au + `"1342" PIN`
37. WS `reddit "1342" PIN "example" bank card remember OR "used as an example" OR "the example PIN"`
38. WS `"1342" PIN "credit union" OR "ATM card" OR "cash card" OR "cashpoint" example instructions 1980s OR 1990s`
39. GB `"1342" ("cash card" OR "cashpoint" OR "cash machine" OR "PIN number") bank`
40. GB `"1342" "PIN" ("four-digit" OR "four digit" OR "4-digit")`
41. GP search with assignee filter (Bank of America, JPMorgan, Wells Fargo, Capital One, Citibank, Visa, Mastercard, NCR, Diebold) + `"1342" PIN` — filter did not apply, results were unrelated mechanical patents
42. GP search `"PIN 1342" OR "1342 PIN" OR "PIN is 1342" OR "PIN of 1342"` (184 results, first page inspected; all mechanical "pin")
43. WS `"1342" EBT card PIN "select" OR "choose" instructions site:gov`
44. WS `"1342" ATM manual PDF "enter PIN" Hyosung OR Genmega OR Triton OR "Wincor" OR "Diebold" OR "NCR" operator`
45. WS `"PIN" "1342" "telephone banking" OR "phone banking" OR "touch-tone" OR "card activation" OR "activate your card" example`
46. WS `"1342" PIN "most common" earliest list 2012 ... 2018 RockYou OR "Nick Berry"`
47. GB `"PIN" "1342" (mailer OR "debit card" OR "bank card" OR "ATM")` (40 results)
48. Fetch SecLists `four-digit-pin-codes-sorted-by-frequency-withcount.csv` (2012-era ordering) for 1342 and other permutations
49. Fetch Slon104 README and repo tree; downloaded `HIBP 4 digit wordlist heat.txt` (14.08.2024) and the scraping notebook
50. GB `"1342" (Beispiel OR ejemplo OR exemple) (PIN OR Geheimzahl OR "code secret") (Bank OR banque OR banco)`
51. GB `"1342" ("secret code" OR "security code" OR "access code" OR "PIN code") (card OR bank OR ATM)`
52. WS `"1342" PIN Beispiel Bank EC-Karte OR Girocard OR Sparkasse OR Volksbank OR "Deutsche Bank" OR Postbank Geheimzahl`
53. WS `"1342" "PIN" ejemplo tarjeta banco OR "clave" OR "NIP" cajero`
54. WS `"1342" teller training OR "branch training" OR "new accounts" PIN pad demo bank example`
55. WS `vintage "ATM card" OR "cash card" carrier OR mailer scan "PIN" "1342" ebay OR flickr OR worthpoint`
56. WS `"1342" "PIN" example "Thales" OR "payShield" OR "Futurex" OR "Atalla" OR "HSM" manual "PIN offset" OR "clear PIN"`
57. WS `"1342" PIN Interac OR "EFTPOS" OR "Bankcard" OR "Keycard" OR "Handycard" ... Australia OR Canada debit instructions`
58. Fetch CNBC (2025-02-12) and Malwarebytes (2025-01-29) articles — independent analysis or repetition?
59. HIBP range API: counts for all 24 permutations of 1234 plus top PINs (2026-12-30)
60. Fetch Fodor's BofA-PIN thread (403), ANU LINK list 2012 thread (no 1342)
61. GB `"Dark Watch" Cussler "1342"` (confirming a non-bank artifact that surfaced in query 14)
62. GB `"1342" PIN (NationsBank OR BankAmerica OR "First Chicago" OR "Chemical Bank" OR "Manufacturers Hanover" OR "Bank One" OR "Washington Mutual" OR Wachovia OR "First Union" OR "Security Pacific" OR "Midland Bank" OR "Abbey National")`
63. WS same historical-bank-name list + `"1342" PIN`
64. IA-fts `1342 AND PIN AND (ATM OR "debit card" OR "cash card")` — 502 from the API
65. WS `"1342" "PIN" image OR photo "example" card sleeve OR "card carrier" OR "welcome kit" OR "PIN notification" bank sample`
66. WS `"1342" PIN "example" site:scribd.com OR site:manualslib.com OR site:yumpu.com OR site:issuu.com bank OR ATM OR card`
67. WS site-restricted discover.com, americanexpress.com, pnc.com, truist.com, citizensbank.com, ally.com, navyfederal.org, schwab.com + `"1342" PIN`
68. WS `"chip and PIN" "1342" example PIN UK 2004 OR 2005 OR 2006 leaflet OR advert OR "PIN pad"`
69. WS `PINwise OR "PIN@POS" Australia 2014 "1342" example PIN campaign`
70. WS `"1342" "default PIN" OR "initial PIN" OR "temporary PIN" card OR bank OR "mobile banking" OR "phone banking"`
71. Fetch HIBP FAQs (Pwned Passwords methodology)
72. GB `"1342" PIN (Visa OR Mastercard OR Cirrus OR Plus OR Maestro) (card OR ATM)`
73. Comparison of the Slon104 2024-08-14 counts with the 2026-12-30 range-API scan already saved in this folder (`hibp-4digit-range-api-2026-12-30.csv`, produced by the dataset-provenance pass)

## Findings

### F1. QSecure "cognitive template" patent family — earliest dated artifact found with 1342 as an illustrative PIN (not a bank, not widely circulated)

- URL (earliest): https://patents.google.com/patent/US20070241183A1/en — "Pin-secured dynamic magnetic stripe payment card", inventors Kerry D. Brown and Daniel Chatelain, applicant listed as individual (later assigned QSECURE, Inc. → COIN, Inc. → Fitbit). Filing date 2007-02-17, priority 2006-04-14, published 2007-10-18.
- URL (starting-point document): https://patents.google.com/patent/US20080201264A1/en — "Payment card financial transaction authenticator", same inventors, filed 2007-10-20 as a continuation-in-part claiming priority to US 11/676,285 (the 2007 application above), published 2008-08-21, status abandoned.
- Archive URL: not captured (web.archive.org was unreachable from this environment; see dead ends).
- Section: detailed description, discussion of "cognitive templates"/"cognitive masks" for dynamic card-displayed PINs, just before the FIG. 10 discussion (2007 doc) / after the FIG. 9C description (2008 doc). No numbered figure.
- Exactly what it shows (verbatim from both documents): "E.g., the user remembers to transpose the first and fourth digits displayed to get a real result. So if "1342" were displayed, the user would know to use "2341" for the PIN value that time."
- The 2012 grant in the same family, US8201747B2 ("Auto-sequencing financial payment display card", filed 2008-11-26, granted 2012-06-19), does **not** contain 1342 or 2341.
- Circulation: a published patent application; readership is patent examiners and specialists. QSecure was a Silicon Valley dynamic-magstripe startup (press: American Banker "Card Concept: One-Time Codes Written on Stripe"; Finextra item 17071 on its "SmartStripe" launch). No fetched page showed a shipped consumer product that displayed 1342, and the 1342 in the text is a hypothetical display value, not a recommended or default PIN.
- What remains uncertain: whether any QSecure pilot card or demo literature re-used this example. Nothing found.
- Confidence that this is a real dated use of 1342 as an example PIN value: high (seen verbatim in two fetched documents). Confidence that it explains any population-level PIN preference: very low. It also pushes the "earliest example found" date back from 2008 to the 2007-02-17 filing (2006-04-14 priority), but this is still only the earliest found, not an origin.

### F2. Independent-measurement check of the press trail (verification task from the brief)

- ABC News, 2025-01-28 (updated 2025-02-14), Julian Fell and Teresa Tan: "we analysed 29 million of them from Have I Been Pwned?"; "The popularity of each PIN code was retrieved from Have I Been Pwned's pwned passwords API." Table: 1342 rank 4 at 0.6%; 1212 rank 5 at 0.4%; 4321 rank 18 at 0.2%; 1324 and 1243 not in top 50. The only explanation offered for 1342: "Some people have tried to be clever; they've mixed things up by choosing 1342." No bank or example-PIN explanation.
- CNBC Make It, 2025-02-12: explicitly "a recent Australian Broadcasting Corporation analysis of data from HaveIBeenPwned.com"; on 1342 only: "a rearrangement of the most-common PIN." No independent measurement.
- Malwarebytes, 2025-01-29: "I have copied the top 10 PIN codes" from ABC. No independent measurement; 1342 appears only in the table.
- Slon104 repository: README top 10 is 1234, 1111, 0000, 1342, 1212, 2222, 4444, 1122, 1986, 2020; data folder "DATA - have i been pwned - 14.08.2024" contains `HIBP 4 digit wordlist heat.txt` with all 10,000 four-digit strings and counts, total 29,229,307 — i.e. the same "29 million" ABC cites, so ABC's corpus is this scrape or an equivalent one made at the same time. The scraping notebook (`Source Code/API get all 3 and 4 PINS.ipynb`) SHA-1 hashes each zero-padded string, calls `api.pwnedpasswords.com/range/{prefix}` and matches the exact 35-character suffix. The matching logic is correct; the 1342 count is not a scraping bug.
- Slon104 issue #2 (opened 2025-07-02 by kilopixel): no comments, no hypotheses beyond the question; reports 1342 at 5.7% of 1234-permutation mass vs 4321 at 2.1%.

### F3. Cross-pass finding (dataset provenance, surfaced here because it bears directly on the bank hypothesis)

Compared the Slon104 2024-08-14 counts with the 2026-12-30 HIBP range-API scan saved in this folder (`hibp-4digit-range-api-2026-12-30.csv`; total 277,016,078 across all 10,000 strings) and spot-checked the API directly on 2026-12-30 (1342 = 231,513; 1234 = 30,367,202; 4321 = 652,509; 1324 = 119,756; 1243 = 70,699; 3412 = 27,100).

- 2024-08-14 (Slon104/ABC corpus): 1342 = 168,286, rank 4, 0.576%.
- 2026-12-30 (live HIBP): 1342 = 231,513, rank 83, 0.084%.
- Median growth factor for the 9,540 strings that had ≥1,000 occurrences in 2024: **8.79×**. 1342 grew **1.38×** — the slowest-growing of all 9,540. Next slowest: 4200 (2.22×), 1951 (2.91×), 1022 (2.93×).
- Every other permutation of 1234 grew 6.1×–12.3× (4321: 10.5×; 1324: 8.6×; 1243: 9.2×; 3412: 8.4×).
- If 1342 had grown at the median rate, its 2024 count would have been ~26,000, which is in line with its permutation neighbours (1324 was 13,948; 4321 was 62,066). The implied excess in the 2024 corpus is roughly **140,000 occurrences** that the ~248 million four-digit entries added to HIBP between Aug 2024 and Dec 2026 did not reproduce.
- Earlier baseline: DataGenetics (Nick Berry, 2012-09-03; ~3.4 million four-digit passwords) does not list 1342; its top 20 ends at 1010 (0.285%), and 4321 is #18 (0.293%). The SecLists file `four-digit-pin-codes-sorted-by-frequency-withcount.csv` (same ordering as DataGenetics; weights not raw counts) gives 1342 = 130, identical to 3412 = 130 and below 1324 = 169, 1243 = 145, 1432 = 140. So in 2012-era password data 1342 was an unremarkable permutation.

Interpretation (hypothesis, not established): the 1342 spike is concentrated in one or a few sources that were in HIBP by Aug 2024 and is absent from the newer material, which is dominated by stealer-log passwords (what people actually type). A block of ~140k identical four-digit values is what a leaked database with a default, placeholder or example PIN field looks like, not what a nationwide bank mailer would produce (bank card PINs are not stored in the kind of web-service databases HIBP ingests). HIBP's FAQ does not document per-source counts, de-duplication or re-basing between versions, so the growth comparison assumes counts were only ever added to; that assumption is the main caveat.

### F4. Other artifacts with 1342 encountered in this pass (not bank; handed to the "other uses" pass)

- Clive Cussler and Jack Du Brul, *Dark Watch* (Oregon Files), Google Books id cLmHDwAAQBAJ, Berkley edition dated 2011-07-26, p. 247: "... 1342 Enter, 1423 Enter, 1432 Enter. 'What's happening?' Juan asked. 'Random number. I haven't hit it yet ...'" — a character brute-forcing a keypad in lexicographic order of permutations. Original publication is 2005 per general knowledge; not verified on a fetched page. Not an example PIN; a fictional brute-force sequence.
- *Say Anything...* (1989): Lloyd Dobler's phone number is 555-1342 (FunTrivia quiz; IMDb goofs page notes Diane's list shows 555-2342). Pop-culture exposure, not banking.
- "1-3-4-2" is the standard firing order of most inline four-cylinder engines (Brainly results on query 3). Very wide exposure among mechanics and car owners; not banking.
- Deitel, *C++ How to Program* (2008): "1342 Appendix G ATM Case Study Code" — a page number that happens to sit beside the word ATM. Coincidence, flagged so nobody re-chases it.

## Dead ends

Each entry: what was checked, what came back, and why it does not need repeating.

- **Web search, all variants (queries 1–6, 19–25, 33–38, 43–46, 52–57, 63, 65–70).** No page anywhere on the open web was found using 1342 as an example, sample, default, temporary or demo PIN in bank, card-network, ATM, prepaid, EBT, gift-card or core-banking context. The engine does not reliably honour exact-phrase or OR operators; the many "1342" hits were street addresses (e.g. Wells Fargo branches at 1342 N Alvarado St and 1342 E Main St), statute numbers (18 U.S.C. § 1342), DoD Instruction 1342.19, Federal Register docket R-1342, an ANZ bank-code list (1342 = Nam A Bank, Vietnam), FDIC rent tables, Sony PVM-1342Q and Electrolux EWT 1342 product manuals, NXP LPC1342 microcontroller pin-outs, and HSBC Kolkata branch entry 1342 in a Scribd list. German (Geheimzahl/EC-Karte/Girocard/Sparkasse) and Spanish (NIP/clave/cajero) variants returned only dictionary pages and generic PIN-rule pages.
- **Bank-site-restricted searches (19, 20, 21, 36, 67).** No bank, network or scheme site indexed by the engine contains 1342 in a PIN context. NatWest's PIN-rule page (rejects ascending/descending sequences and repeated digits) and Nationwide/U.S. Bank "view PIN in app" pages came back; none mention 1342.
- **Google Books (8, 14–16, 29, 39, 40, 47, 50, 51, 62, 72).** Twelve distinct queries, ~220 snippets inspected. Every 1342 was a year, page number, catalogue/part number, street address, postal code (Dhaka-1342), telephone prefix (+44 (0) 1342), reader-service card number, or case citation. Borderline items checked and rejected: *Exclusively Yours*/*Wisconsin Country Life* real-estate ads ("4 digit PIN ... VM 1342" — a voicemail box number); *Workbook for Insurance Handbook for the Medical Office* (sample card number "567 1342 5437"); *Carpenter* 1988 ("1342 Irvington, NJ" next to PIN-safety advice). Limitation: the feed returns 20 results per call and snippets are ~125 characters, so a scanned pamphlet whose OCR missed digits or whose snippet didn't include both terms would not surface. Nobody needs to re-run these exact queries; a different approach (browsing specific 1980s–90s bank-marketing periodicals page by page) would be the next step.
- **archive.org metadata search (7, 13, 28).** Metadata-only; returned a Russian driver disk and two CIA reading-room documents (query 7) and zero for the others. Not a full-text check.
- **archive.org full-text API (31, 64).** `"PIN 1342" OR "1342 PIN"` returned `hits.total = 0`. The broader boolean query returned HTTP 502. The JS search page (`archive.org/search?query=...&sin=TXT`) cannot be read from this environment. A human with a browser should repeat `"1342"` + PIN/ATM/"cash card" in the Internet Archive full-text search, especially over scanned bank annual reports and consumer pamphlet collections.
- **HathiTrust full-text (9).** `babel.hathitrust.org/cgi/ls` returned 403 via WebFetch and a Cloudflare "Just a moment..." challenge via curl. Not checked. Worth a manual run of `"PIN" "1342"` with full-view limit.
- **Wayback Machine (32).** `web.archive.org` is blocked for WebFetch in this environment; the CDX API via curl returned HTTP 429 ("suspected abusive bot traffic"). No archived bank help pages were read. A human can list `bankofamerica.com/*pin*` and `chase.com/*pin*` captures 1998–2012 and read a handful; expected yield is low because Wayback has no full-text search.
- **Trove newspapers (legacy result URL).** Returned an empty body via curl; the current Trove UI is JS-only and the API needs a key. Not checked.
- **Chronicling America.** Not run: coverage ends 1963, before the first ATMs (1967), so nothing there can contain a bank PIN example.
- **CourtListener RECAP (18).** HTTP 401; the v4 search API needs a token. Not checked.
- **Google Patents (17, 41, 42).** Beyond the QSecure family (F1), the first result pages were dominated by mechanical "pin" patents (support pins, hinge pins, pin dilators). The assignee filter in the xhr endpoint did not apply. A patent-office full-text search restricted to CPC G06Q20/G07F7/G07F19 with the literal "1342" would be the proper follow-up; not done.
- **ATM vendor demo/training screens (5, 44).** Nothing. Results were technician-course outlines (Scribd), a Diebold operator manual describing "ATMdesk/Demo" (no PIN values), Union Bank of India and HSBC Malta talking-ATM handbooks (no 1342), and a 2006 "ATM hack" blog post linking a 10 MB manual with default service passwords — not opened (default passwords are out of scope and the source is untrusted).
- **Prepaid / EBT / gift cards (23, 43).** State EBT guides (Arizona FAA-1045A, Delaware DE-EBT-BR001, Pennsylvania, South Dakota, Ohio) describe PIN selection but show no example PIN. Green Dot / NetSpend / Walmart MoneyCard pages: nothing. Gift-card packaging cannot be searched by text; a photo-based check of scratch-panel instruction text was not possible.
- **Banking software vendors (24).** Fiserv, Jack Henry/Symitar, FIS, Temenos, Finastra: nothing in public docs indexed by search. Most of their documentation is behind customer portals.
- **HSM / PIN-block worked examples (33, 56).** AWS Payment Cryptography, Thales payShield command references (keylab.cloud), HSM Kit PVV guide, IBM z/OS CCA docs: none use 1342 in a worked example. Thales/Futurex manuals are customer-portal only.
- **Payment sandbox test PINs (34).** Stripe Issuing says PINs are random at creation; Adyen/Worldpay/Marqeta/Galileo: nothing with 1342.
- **Regulators (35).** fdic.gov, ffiec.gov, ncua.gov, fns.usda.gov, consumerfinance.gov: 1342 appears only as dockets, rent-table figures, comment numbers, case cites, an address ("Oneida, New York 1342[1]").
- **UK Chip and PIN rollout 2003–2006 and Australian PIN@POS/PINwise 2014 (68, 69).** Campaign coverage found (The Register 2003–2005 on the Northampton trial and "I ♥ PIN" Valentine's 2006; ANZ bluenotes, Visa AU, Canowindra Phoenix on 1 Aug 2014). No campaign material with an example PIN surfaced. The "I ♥ PIN" leaflets and PINwise collateral are a reasonable thing for a UK/AU contributor to check physically.
- **Historical US/UK bank names (62, 63).** NationsBank, BankAmerica, First Chicago, Chemical, Manufacturers Hanover, Bank One, Washington Mutual, Wachovia, First Union, Security Pacific, Midland, Abbey National: only merger histories, directories and addresses.
- **Forums / Reddit recall (37).** No post found of anyone recalling 1342 as a bank's example PIN.
- **Marketplace scans (55, 65).** eBay/WorthPoint/Flickr: no scanned card carrier or PIN mailer with 1342 found by text search. Listing photos are not text-searchable; a human browsing "vintage ATM card mailer" listings could still find one.
- **Fodor's thread about BofA PINs (60).** Surfaced by the Visa-site query; page returned 403. Almost certainly irrelevant (search-engine noise).
- **ANU LINK mailing list, Sept 2012 (60).** Thread "All credit card PIN numbers in the world leaked" (about the DataGenetics post). Message 030765 does not mention 1342.

## Assessment

Does any bank artifact exist? None was found. After ~70 distinct searches and archive checks across general web, bank and network sites, Google Books, Internet Archive metadata and full-text, Google Patents, regulator sites, vendor documentation and marketplace scans, the only dated artifact in which `1342` appears as an illustrative PIN value is the QSecure dynamic-PIN patent family (filed 2007-02-17, priority 2006-04-14; repeated in the 2008-08-21 continuation), where it is a hypothetical displayed value in a "transpose the digits" example, never a recommended PIN, and never shown on a fetched page to have reached consumers. That is the earliest example found; it is not an origin. Several high-value archives could not be read from this environment (HathiTrust full text, Wayback Machine, Trove, CourtListener, the Internet Archive's JS full-text UI), and OCR-dependent snippet search can miss a digit string printed inside a scanned card carrier, so absence here is weak evidence of absence for 1980s–2000s paper mailers specifically. Those are the gaps a contributor with a browser and library access should fill.

How strong is the bank-exposure hypothesis? On present evidence, weak, and the dataset check made during this pass actively undercuts it. The 1342 spike is a property of the HIBP corpus as of Aug 2024 (rank 4, 0.58%); in live HIBP on 2026-12-30 it is rank 83 (0.08%), having grown 1.38× while the median four-digit string grew 8.8× and every other permutation of 1234 grew 6–12×. Roughly 140,000 excess `1342` entries sit in older HIBP sources and are not reproduced by the quarter-billion newer entries. A bank mailer seen by millions would shift what people choose everywhere, including in the newer stealer-log-heavy data, and bank card PINs are not what leaks into HIBP in the first place. A single leaked database with a default/placeholder/example 4-digit field is a far better fit, and identifying which breach carried the block is the question most worth a public contribution. The memorable-permutation explanation ("clever 1234") is also undercut by the same numbers: 1342's permutation siblings, including the equally "clever" 1324 and 1243, sat at 8–20% of its count in 2024 and behave normally.
