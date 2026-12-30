# Pass: uses outside banking

Research pass run 2026-12-30. Scope: dated public artifacts where `1342` is a default, example or demo code outside banking; the 2008 patent trace; the keypad-pattern idea; and anything in the public record that bears on the dataset-composition explanation. Public documents and published statistics only. No credentials collected, no breach dumps downloaded, no codes tested against any account or device. The only live data source queried was the Have I Been Pwned (HIBP) Pwned Passwords k-anonymity range API, which returns public aggregate counts per SHA-1 prefix and is the same source the ABC used.

Everything below was seen in a fetched page or produced by a script whose output is reproduced here. Where a search-engine snippet is the only evidence (page itself not fetched), that is stated.

---

## Method (queries run, archives checked, in order)

Tools: WebSearch (standard and extended), WebFetch, curl, Python 3 (SHA-1 + HIBP range API), the HN Algolia API, the GitHub REST API, the Google Books API, the Internet Archive advanced-search API, the Wayback Machine (via curl; the WebFetch tool refuses web.archive.org).

1. Fetched the Slon104 issue #2 thread for hypotheses already proposed.
2. Fetched Google Patents US20080201264A1 in three 100 k-character slices (full text, family, cited-by).
3. WebSearch `"1342" pin site:news.ycombinator.com`.
4. WebSearch (extended) `"1342" default PIN code manual`.
5. WebSearch (extended) `why is 1342 such a common PIN haveibeenpwned`.
6. Fetched tablix.org Avian blog post (404 live) then retrieved it from the Wayback Machine with curl (`web.archive.org/web/2024id_/...`).
7. Fetched SlashGear "worst phone PIN" article; attempted PhoneArena (HTTP 403).
8. WebSearch (extended) `"1342" "1 3 4 2" keypad pattern PIN swipe dial pad`.
9. WebSearch (extended) `"1342" voicemail password example OR "default passcode" OR "temporary PIN"`.
10. WebSearch (extended) `"1342" permutations textbook "1,2,3,4" arrangements example digits`.
11. WebSearch (extended) `"пароль 1342" OR "код 1342" OR "пин 1342"`.
12. WebSearch (extended) `"密码 1342" OR "1342 密码" OR "senha 1342" OR "contraseña 1342"`.
13. WebSearch `datagenetics PIN analysis 2012 "1342"`; fetched datagenetics.com/blog/september32012/.
14. Fetched parent application US20070241183A1 in two slices.
15. Fetched habr.com/ru/news/878126/ and its /comments/ page (107 comments).
16. Fetched tildes.net/~tech/105m/analysis_of_pins.
17. Attempted letemsvetemapplem.eu Czech article (HTTP 403; snippet only).
18. Fetched the ABC article to verify rank, share, dataset size, authors, date.
19. Internet Archive advanced search, full-text: `"1342" AND (pin OR passcode OR "default code")`.
20. WebSearch (extended) `"1342" door code OR safe code OR keypad code video game walkthrough`.
21. WebSearch (extended) `reddit "1342" PIN fourth most common why`; later `site:reddit.com "1342" PIN ...`.
22. WebSearch (extended) `"1342" test PIN OR "pin: 1342" ... site:github.com OR site:stackoverflow.com`.
23. WebSearch (extended) `"1342" PIN analysis 2023 OR 2024 most common PINs study -abc.net.au`.
24. Fetched the SecLists `four-digit-pin-codes-sorted-by-frequency-withcount.csv` (raw) and its commit history via the GitHub API.
25. Fetched the Slon104 README; listed the repo tree and commit dates via the GitHub API; downloaded the raw Aug-2024 4-digit and 5-digit count files.
26. Fetched aguilartech.com.au/PinSafety/.
27. Fetched Bonneau, Preibusch, Anderson (FC 2012) PDF and read all 15 pages.
28. Fetched haveibeenpwned.com/FAQs.
29. WebSearch (extended) `"1342" parental control PIN default OR installer code OR master code OR "factory default" alarm TV receiver`.
30. WebSearch (extended) `"1342" code movie OR film OR TV series famous combination password scene`.
31. WebSearch (extended) `1342 谐音 OR 什么意思 OR 数字含义 OR 爱情数字`; fetched zhidao.baidu.com/question/536761137; WebSearch `数字密码 1342 一生是爱 ...`.
32. WebSearch (extended) `"PIN 1342" OR "Code 1342" OR "Passwort 1342" Standard OR Beispiel OR Werkseinstellung`.
33. WebSearch `Daniel Amitay most common iPhone passcodes 2011 top 10 list`.
34. WebSearch (extended) `"1342" pin troyhunt OR "pwned passwords" OR mastodon OR bluesky ...`.
35. HIBP range API: counts for all 24 permutations of 1234 plus 12 reference PINs.
36. HIBP range API: full sweep of all 10,000 four-digit strings (saved as `research/raw/hibp-4digit-range-api-2026-12-30.csv`).
37. Fetched en.wikipedia.org/wiki/Firing_order.
38. Fetched Troy Hunt posts: Pwned Passwords v1 (Aug 2017), v2 (Feb 2018), v3 (Jul 2018), FBI partnership (May 2021); WebSearch for the Synthient (Nov 2025) and ALIEN TXTBASE (Feb 2025) ingestions.
39. WebSearch `Kerry Brown Daniel Chatelain 2006 patent application 11/404,660 ...`; WebSearch `QSecure Kerry Brown dynamic magnetic stripe card display PIN product 2007 2008 Coin`.
40. WebSearch (extended) `site:patents.google.com "1342" PIN displayed OR "PIN code" OR passcode example`.
41. WebSearch (extended) `site:manualslib.com "1342" PIN OR password OR passcode`.
42. WebSearch (extended) `"1342" "enter your PIN" OR "your PIN is" OR "PIN is 1342" OR "e.g. 1342" OR "for example, 1342"`.
43. WebSearch (extended) `"1342" firing order "PIN" OR "password" joke mechanics memorable`.
44. Google Books API, four queries (`"1342" PIN`, `"1342" "personal identification number"`, `"1-3-4-2" PIN code`, `"1342" password example`).
45. HN Algolia API: `"1342" pin` (comments), `1342 passcode`, `1342 most common`, `pin 1342`, and a story search for the ABC piece.
46. Fetched 1500bytes.blogspot.com (Mar 2018 Pwned Passwords v2 write-up).
47. Fetched itstorque.com/blog/2025_01_05_pin_analysis/.
48. Attempted techspot.com forum thread (HTTP 403; snippet only).
49. WebSearch (extended) `"BreachCompilation" OR "1.4 billion" credentials analysis most common passwords four-digit "1342"`.
50. WebSearch (extended) `"1342" "code PIN" OR "PIN par défaut" OR "PIN inicial" OR "PIN predeterminado" OR "PIN padrão" OR "initial PIN" OR "standard PIN"`.
51. WebSearch (extended) `Dynamics Inc OR "Card 2.0" OR eMue OR NagraID display card marketing sample PIN "1342"`.
52. WebSearch (extended) `"1342" default PIN account OR portal OR login site users breach ...`.
53. Attempted nerdycar.com/1342-firing-order/ (HTTP 404).
54. HIBP range API: Aug-2024 vs today growth for the top 5-digit codes, including the odd `12413`.

---

## Findings

### F1. The 1342 anomaly is specific to the HIBP-era corpus; it did not exist in the 2012-era corpus

- **DataGenetics, 17 Sep 2012** — https://www.datagenetics.com/blog/september32012/ — "almost 3.4 million four digit passwords" from released breach tables, exactly-four-digit rows. Top 20: 1234 (10.713%), 1111, 0000, 1212, 7777, 1004, 2000, 4444, 2222, 6969, 9999, 3333, 5555, 6666, 1122, 1313, 8888, 4321, 2001, 1010. **1342 appears nowhere in the article** (not in top-20, bottom-20, text or tables).
- **SecLists `four-digit-pin-codes-sorted-by-frequency-withcount.csv`** — https://raw.githubusercontent.com/danielmiessler/SecLists/master/Passwords/Common-Credentials/four-digit-pin-codes-sorted-by-frequency-withcount.csv — added 2018-03-07 with commit message "4 Digit PIN (Fix #169) Source: http://jemore.free.fr/wordpress/wp-content/pin_codes_sorted_by_frequency.zip" (a French blog's reconstruction; the "counts" are small numbers, 255 for 1234, so they are a score, not raw occurrences). Its order matches DataGenetics exactly for the top 20. Counts for the 1234 permutations: **1324 169, 1243 145, 1423 144, 1432 140, 3214 135, 2314 132, 2341 132, 1342 130**, 4123 129, 2134 128 ... 4132 99. So in the 2012-era ranking 1342 sat *eighth* among the 23 non-trivial permutations, below the "swap one pair" variants a human would naturally choose. **Uncertainty:** provenance of the jemore file is one commit message; treat it as DataGenetics-derived but unverified.
- **Bonneau, Preibusch, Anderson, FC 2012** ("A birthday present every eleven wallets?") — http://www.jbonneau.com/doc/BPA12-FC-banking_pin_security.pdf — RockYou 4-digit sequences (1,778,095) and Amitay iPhone unlock codes (204,508, June 2011). 1342 is not mentioned. Their regression model (Table 2) has no feature that 1342 would fit (not adjacent, box, corners, cross, swipe, spelled word, sequential, repeated); only "digits 0-6 only". Their suggested 100-PIN blacklist (Appendix B) does not include 1342.
- **Amitay iPhone top 10 (June 2011)** — 1234, 0000, 2580, 1111, 5555, 5683, 0852, 2222, 1212, 1998 (eWeek, MacRumors, TNW, all 13-14 Jun 2011). No 1342.
- **Slon104 "Legacy 2012 Credit Card Pin Numbers leak" top 10** (README) — no 1342.

**Confidence: high** that no pre-2017 public ranking shows 1342 as an outlier.

### F2. Earliest observation of the anomaly found: 13 October 2018 (Avian's Blog), six years before the ABC

- URL: https://www.tablix.org/~avian/blog/archives/2018/10/analyzing_pin_numbers/ (live URL returns 404 today). Archive copy: https://web.archive.org/web/2024/https://www.tablix.org/~avian/blog/archives/2018/10/analyzing_pin_numbers/ (retrieved with curl; 16 kB).
- Author Tomaž Šolc. Dataset: `pwned-passwords-ordered-by-hash.txt` "downloaded from haveibeenpwned.com on 6 October (inside the 7-Zip archive the file had a timestamp of 11 July 2018, 02:37:47). The file contains 517.238.891 SHA1 hashes with associated frequencies." That is Pwned Passwords **V3** (Troy Hunt's V3 post gives exactly 517,238,891). All 10,000 four-digit numbers present; "Total sum of their frequencies was 14.479.676".
- Top of his table (new rank / old DataGenetics rank / PIN / frequency): `1 1 1234 8.6%`, `2 2 1111 1.7%`, **`3 — 1342 1.1%`**, `4 3 0000 1.0%`, `5 4 1212 0.5%`, `6 8 4444 0.4%`, `7 — 1986 0.4%` ... The author does not comment on 1342 at all; the only remark is that the list "looks similar" to DataGenetics and that year-like numbers became more popular.
- Implied absolute count: 1.1% of 14,479,676 ≈ **159,000** (rounded percentage, so roughly 152k-166k).
- He also notes "a significant shortage of numbers that begin with 0 ... One possible explanation would be if some proportion of the dump had gone through a step that stripped leading zeros" — an independent hint that parts of the corpus went through non-human processing.

**Confidence: high** (page text read in full).

### F3. Dated timeline of 1342's absolute count in Pwned Passwords, and what it implies

| Date | Source | Four-digit total | 1342 count | Share | Rank |
|---|---|---|---|---|---|
| Sep 2012 | DataGenetics (pre-HIBP breach tables) | 3.4 M | not top-20; SecLists order puts it ~8th among 1234 permutations | n/a | n/a |
| 11 Jul 2018 | HIBP PP v3 file, per Avian | 14,479,676 | ≈159 k (1.1%) | 1.1% | **3** |
| 14 Aug 2024 | Slon104 raw file `HIBP 4 digit wordlist heat.txt` | 29,229,307 | **168,286** | 0.576% | **4** |
| 28 Jan 2025 | ABC (Fell & Tan), HIBP API | "29 million" | (0.6% ≈ 174 k) | 0.6% | **4** |
| 30 Dec 2026 | this pass, full range-API sweep | 277,016,078 | **231,513** | 0.084% | **83** |

Growth Aug 2024 → Dec 2026 (Slon104 raw vs today's sweep):

```
1234  2,633,239 -> 30,367,202  x11.5
1111    460,710 ->  4,661,352  x10.1
0000    327,795 ->  3,857,872  x11.8
4321     62,066 ->    652,509  x10.5
2580     52,835 ->    760,281  x14.4
1324     13,948 ->    119,756  x 8.6
1243      7,726 ->     70,699  x 9.2
1342    168,286 ->    231,513  x 1.38   <-- the only one that did not scale
```

Growth Jul 2018 → Aug 2024: corpus ×2.0 (14.5 M → 29.2 M); 1342 ≈159 k → 168 k (+~9 k).

Reading: the four-digit corpus grew about 19× over eight years (two doublings to 2024, then roughly 9.5× after the Feb-2025 ALIEN TXTBASE and Nov-2025 Synthient ingestions, see F9), and essentially every common PIN — including the "sibling" permutations 1324 and 1243 — scaled with it. 1342 did not. Its count behaves like a **fixed block of roughly 140,000-160,000 occurrences that was already fully present in the July 2018 file**, plus a small organic trickle since.

Rough size of the block: in the 2012-era data 1342 ≈ 0.77 × 1324. Applying that ratio gives an "organic" 1342 of ≈10.7 k in Aug 2024 (observed 168 k, excess ≈157 k) and ≈92 k today (observed 231 k, excess ≈139 k). Both estimates land in the same 140-160 k band, consistent with Avian's 2018 figure.

What this does and does not establish: it establishes that the over-representation is not an ongoing human preference in the password population HIBP has sampled since 2018. It does not identify the source. Pwned Passwords sums occurrences across sources and does not record which source a hash came from (Troy Hunt v2 post: the count is "how many times it appeared in my data sources"; FBI post: each new feed "either add[s] a new SHA-1 hash and its prevalence or updat[es] the prevalence"). A combo list that re-packages an older breach adds its occurrences again, so the block could be e.g. ~50 k accounts seen in three aggregations.

Files: `research/raw/hibp-4digit-range-api-2026-12-30.csv` (all 10,000 codes, rank, count, share; header line records the UTC time and total). Slon104 raw files: https://raw.githubusercontent.com/Slon104/Common-PIN-Analysis-from-haveibeenpwned.com/main/DATA%20-%20have%20i%20been%20pwned%20-%2014.08.2024/HIBP%204%20digit%20wordlist%20heat.txt (and `...5 digit...`).

**Confidence: high** for the numbers; **medium-high** for the "fixed block" interpretation (it rests on three dated snapshots plus the 2012 baseline).

### F4. A second odd code, `12413`, shows the same frozen signature

Slon104's Aug-2024 5-digit list has `12413` at #4 (162,719 of 21,559,325 = 0.755%), behind 12345, 11111, 55555 and ahead of 00000 and 54321. It is as pattern-less as 1342. Today:

```
12345  3,508,324 -> 31,107,584  x8.87
11111    402,673 ->  1,373,542  x3.41
55555    188,829 ->    821,476  x4.35
00000    154,289 ->    871,200  x5.65
54321    122,849 ->    849,628  x6.92
13579     65,560 ->    457,621  x6.98
12354      5,876 ->     46,055  x7.84
12413    162,719 ->    189,429  x1.16   <-- same signature as 1342
```

Two unrelated short numeric strings, each with ~160-170 k occurrences in Aug 2024, each growing ~1.2-1.4× while everything around them grows 4-12×. The simplest reading is that both came from the same pre-2018 source. That is a lead, not a finding: nobody has yet shown they share a source. **Confidence: medium.**

### F5. ABC figures verified; later coverage is repetition, not re-measurement

- ABC, 28 Jan 2025 (updated 14 Feb 2025), Julian Fell and Teresa Tan, ed. Cristen Tilley — https://www.abc.net.au/news/2025-01-28/almost-one-in-ten-people-use-the-same-four-digit-pin/103946842 — "29 million PINs" from HIBP's Pwned Passwords API, which "likely contains duplicate data". Top 10: 1234 9.0%, 1111 1.6%, 0000 1.1%, **1342 0.6%**, 1212 0.4%, 2222 0.3%, 4444 0.3%, 1122 0.3%, 1986 0.3%, 2020 0.3%. Text: "Some people have tried to be clever; they've mixed things up by choosing 1342. So many of them, in fact, that it's the 4th most popular code of all." No further explanation offered.
- These shares match Slon104's independent Aug-2024 pull to the rounding digit (0.576% vs 0.6%; 29.2 M total), so the ABC's numbers check out and were drawn from a corpus of the same vintage.
- SlashGear (fetched): one sentence, cites ABC/HIBP, no own measurement. Habr (fetched): restates ABC. CNBC, Cheapism, Boing Boing, Malwarebytes, TechSpot, PhoneArena, focus.ua, mvideo, securitylab.ru (search snippets): all restate ABC's list. itstorque.com (6 Jan 2025, fetched) independently queried the HIBP API three weeks before the ABC but did not publish a ranked list and does not mention 1342.
- The only "pattern" explanations in circulation are post-hoc: Cheapism's "changing up the most popular 1234"; a Czech site's claim (snippet only, page 403) that 1342 "is created by swiping vertically on your phone's dial pad" — which is geometrically false, see keypad section.

**Confidence: high.**

### F6. Engine firing order 1-3-4-2: a real, massive, dated cultural exposure — but it cannot explain the time signature

- Wikipedia "Firing order" (fetched): "Straight-four engines typically use a firing order of 1-3-4-2"; "some British engines used a firing order of 1-2-4-3". The sequence is printed in essentially every inline-four workshop manual, on many engine blocks, and taught to every mechanic.
- Habr comments on the ABC story (fetched, https://habr.com/ru/news/878126/comments/): CitizenOfDreams, 30 Jan 2025 16:43, quoting the 1342 line: «Это, похоже, автомобилисты.» ("This must be car enthusiasts."); Squoworode, 30 Jan 2025 21:05: «Последовательность зажигания в цилиндрах.» ("The firing order of the cylinders."); Dee2R, 1 Feb 2025: «Ахах, это жигулисты, на нормальных моторах 1-2-4-3» ("Haha, Zhiguli/Lada owners; proper engines use 1-2-4-3"). A TechSpot forum comment makes the same joke (snippet only; page 403).
- Assessment: exposure is enormous and predates 2012, yet 1342 was unremarkable in the 2012-era corpus and is unremarkable in the post-2018 inflow. A stable cultural association cannot produce a one-time block. At most it is a background contributor to the organic ~0.04-0.08%.

**Confidence: high** on the fact, **high** that it is not the explanation.

### F7. Chinese number-homophone reading "一生是爱 / 一生所爱" (lifelong love)

- Baidu Zhidao question 536761137 (fetched): asker says "应该是什么爱情密码" (it should be some kind of love code); answers 2013-04-01 "一生是爱", 2015-02-19 / 2015-11-16 / 2018-01-29 "一生所爱". A second Zhidao thread and a toutiao/weibo item use 1342 playfully. It is not in the mainstream lists (520, 1314, 5201314, 14344) and the asker had to ask, so it is a minor code.
- HIBP's 2017-18 corpus does include large Chinese-language breaches, so a Chinese love-code contribution is conceivable, but it would be a steady preference and so would scale over time; it does not. **Confidence: low** as an explanation; documented so others need not redo it.

### F8. Patent example is real, early (filed 17 Feb 2007), and had negligible reach — see Patent trace below.

### F9. HIBP corpus history relevant to dating the block (all from fetched Troy Hunt posts unless noted)

- **V1, 3 Aug 2017**: 306,259,512 unique passwords, "largely comprised of" the Exploit.in (805,499,391 rows) and Anti Public (562,077,488 rows) combo lists plus "a variety of other data sources". No counts in V1.
- **V2, 22 Feb 2018**: 501,636,842 unique passwords, 3,033,858,815 total occurrences; counts introduced ("how many times it appeared in my data sources"). New major sources: the 711 M-row Onliner Spambot dump and "the 1.4B clear text credentials from the 'dark web'" (the Dec-2017 aggregated file), plus "a heap of other separate sources". Hunt notes the 1.4 B set had "integrity problems" such as "the exact same username and password pairs appearing with different delimiters".
- **V3, 12 Jul 2018**: 517,238,891 passwords (+15.6 M); catalyst was the 111 M-row Pemiblanc credential-stuffing list; existing counts were "upped" from new corpuses. This is the file Avian analysed.
- **May 2021**: FBI feed begins; each hash arrives with its own prevalence and is added or incremented.
- **Feb 2025**: ALIEN TXTBASE stealer logs, 23 billion rows, 284 M email addresses, "244 million passwords not already recorded" (HIBP breach page + BleepingComputer; SOCRadar disputes how much is recycled/fabricated).
- **6 Nov 2025**: Synthient credential-stuffing data, 1,957,476,021 unique emails, "1.3 billion unique passwords, 625 million of which we'd never seen before" (troyhunt.com; HIBP breach page).

So the 1342 block entered between V1 (Aug 2017) and V3 (Jul 2018), i.e. it is inside Exploit.in / Anti Public / Onliner / the 1.4 B compilation / Pemiblanc / the unnamed smaller breaches of that period. The 2025 ingestions are what inflated everything else ~10× and dropped 1342 to rank 83.

### F10. Minor confirmed sightings (not exposure-scale)

- Video games: GTA 6 bunker keypad guide lists 1342 as one of several randomised options; Prey/Mooncrash wiki lists 1342 for the Pilot Lounge; Tricky Doors level 7 and "The 4 Digit Code" level 49 use 1342 as a puzzle answer (search results, pages not fetched). All post-date or are far too small to matter.
- Permutation lists: 1342 appears as the 4th of 24 in any lexicographic list of permutations of 1234 (Wikipedia "Factorial number system", Python tutorials). No textbook found that singles it out.

---

## Patent trace (US20080201264A1)

**What 1342 is in it.** Google Patents full text (fetched in three slices). Single occurrence, in the detailed description just before the FIG. 10 discussion, under "cognitive template": *"a cognitive template means the user remembers to make some transformation on the PIN's presented on the user displays. E.g., the user remembers to transpose the first and fourth digits displayed to get a real result. So if "1342" were displayed, the user would know to use "2341" for the PIN value that time. The next financial transaction would produce a different display value."* 1342 is therefore an arbitrary illustrative *displayed* one-time value on a dynamic-PIN card, and the PIN the user types is 2341, not 1342. Other example values in the text: 0196 → cryptogram 8341; 5537; 1018/1020/1022 are figure reference numerals, not PINs.

**Bibliographic.** "Payment card financial transaction authenticator", inventors Kerry D. Brown and Daniel Chatelain, application 11/875,860 filed 2007-10-20, published 2008-08-21, priority 2007-02-17, abandoned. Original assignee "Individual"; assignment chain QSecure, Inc. (2009) → Coin, Inc. (2014) → Fitbit, Inc. (2017) → Fitbit LLC. Family ID 39820994; US-only.

**Backward.** The identical sentence (with 1342 and 2341) appears in the parent, **US20070241183A1 "PIN-secured dynamic magnetic stripe payment card"** (11/676,285, filed 2007-02-17, published 2007-10-18, same inventors, priority claimed to 2006-04-14). That parent claims benefit of 11/404,660 (filed Apr 2006), but that application is titled "Automated payment card fraud detection and location" (granted as US7543739B2 per search results) and is a different subject; whether it contains the 1342 sentence was not checked. **Earliest dated public appearance of the example found: the 17 Feb 2007 filing, published 18 Oct 2007.**

**Context.** QSecure was founded 2003 by ViVOtech co-founder Kerry Brown; Finextra (search result) reported its "SmartStripe" dynamic-magstripe technology with issuer programmes "expected to start by 2008" and future products with "a small, flexible display". No evidence found of a shipped QSecure display card, of marketing material showing 1342, or of the "cognitive template" feature reaching a product. Coin, Inc. (the 2013-15 all-in-one card startup) later acquired the patents; Coin's product had a small display but was not a dynamic-PIN card.

**Forward.** Google lists 290/607 citing documents (excerpt truncated), including Dynamics Inc. US20090159709A1 "Advanced dynamic credit cards" (2009), Visa, Mastercard, American Express, Privasys, Capital One. These are citations of the patent as prior art, not reuse of the example. A targeted search for 1342 in Dynamics "Card 2.0", eMue, NagraID or Oberthur marketing found nothing (Dynamics' DEMO 2010 coverage describes a five-button unlocking code but gives no sample value). Google Patents full-text search for "1342" with PIN/passcode terms surfaced no other patent using 1342 as an example.

**Assessment.** A genuine dated use of 1342 as a sample code, but read by patent examiners and a handful of card-industry engineers; no path to tens of thousands of website passwords, and the timing (2007) does not match the block (2017-18). Low relevance.

---

## Keypad-pattern check

Phone / ATM / door-lock keypad (ITU E.161):

```
[1] [2] [3]          1342 path (strokes numbered):
[4] [5] [6]
[7] [8] [9]            (1) ----------> (3)      stroke 1: 1 -> 3, along the top row
    [0]                       \        /
                               \      /         stroke 2: 3 -> 4, diagonal down-left
                     (4) <------\----/          stroke 3: 4 -> 2, diagonal up-right
                                 \  /                     (crosses stroke 2)
                                  (2)   <- top-middle key
```
Written plainly: start top-left (1), jump two keys right along the top row (3), come back diagonally down-left to the middle row's left key (4), then up-right to the top-middle key (2). Three strokes, two of which cross each other. It is not a line, a box, a corner set, an L, or a swipe. The Czech "swiping vertically" claim is wrong: the only keys below 1 are 4 and 7, and 1342 touches the middle row once.

PC numeric keypad (7-8-9 on top):

```
[7] [8] [9]
[4] [5] [6]          1 (bottom-left) -> 3 (bottom-right) -> 4 (middle-left) -> 2 (bottom-middle)
[1] [2] [3]          same crossed zigzag, mirrored vertically
[0    ] [.]
```

QWERTY number row: `1 2 3 4` are adjacent; 1342 is first, third, fourth, second — a hop pattern with no motor logic.

Compare the sibling permutations: 1324 ("swap the middle pair"), 1243 ("swap the last pair"), 2134, 4321, 2143 all have simpler descriptions than 1342 ("rotate the last three digits one place left"). Both the 2012-era counts (1324 > 1243 > 1423 > 1432 > ... > 1342) and the growth rates since 2024 (1324 ×8.6, 1243 ×9.2 vs 1342 ×1.4) show that, when humans do permute 1234, they do not favour 1342.

What people online say: searches for 1342 described as a shape or swipe returned only the ABC-derived articles. Nobody in the Habr thread (107 comments), on HN (Algolia: zero comments pairing 1342 with PIN/passcode), on Tildes, or in the Slon104 issue offered a keypad explanation; the only crowd explanation was the engine firing order.

Bonneau et al. 2012 give an independent check: their keypad regressors (adjacent, box, corners, cross, diagonal/horizontal/vertical swipe, spelled word) and numeric regressors (sequential up/down, repeated pair/quad, digits 0-3 only) would all predict 1342 at the random baseline; it did not emerge as an outlier in RockYou or the iPhone data.

**Verdict:** the memorable-pattern hypothesis has no geometric support and is contradicted by two independent corpora. Confidence high.

---

## Dead ends (with enough detail to avoid repeating them)

1. **Slon104 issue #2** (fetched 2026-12-30): only the opening post by kilopixel (2 Jul 2025) asking the question; no comments rendered; two thumbs-up reactions. Nothing to verify.
2. **Hacker News**: WebSearch `"1342" pin site:news.ycombinator.com` → PIN threads from 2009-2013 with no 1342. HN Algolia API (`query=1342 pin&tags=comment`, `1342 passcode`, `1342 most common`, `pin 1342`) → no comment text contains "1342" in a PIN sense; story search for the ABC piece → no HN submission found.
3. **Reddit**: two searches (`reddit "1342" PIN fourth most common why`; `site:reddit.com "1342" PIN ...`) returned no Reddit thread at all, only ABC-derived articles. Reddit's own search was not reachable from the tools used; a logged-in contributor could repeat with Reddit search for `1342` in r/cybersecurity, r/datasets, r/theydidthemath around 28 Jan-14 Feb 2025.
4. **Device defaults**: `"1342" default PIN code manual` (hits: Nokia TA-1342 phone model, Casio MTP-1342 watch, PY-1342 pin-removal tool, Ford DTC B1342 — all model/part numbers); parental-control / installer / master-code search (defaults found: 1234, 0000, 4321, 2004 — never 1342); German `PIN 1342 / Code 1342 / Passwort 1342` (only Wikipedia "134 (number)"); French/Spanish/Portuguese `code PIN / PIN par défaut / PIN inicial / PIN predeterminado / PIN padrão / initial PIN / standard PIN` + 1342 (nothing); manualslib site search (only National Instruments SCXI-1342 connector-pin tables). No manual anywhere lists 1342 as a default or example code.
5. **Voicemail/telecom**: `"1342" voicemail password example / default passcode / temporary PIN` → Webex, T-Mobile, Public Mobile, Stanford, Broadsoft (example temp code 753159); no 1342.
6. **Developer/test fixtures**: `"1342" test PIN / "pin: 1342" / "pin = 1342"` on github.com and stackoverflow.com → only issue/PR numbers #1342 ("pin #1342" meaning pin a regression test). Nothing with 1342 as a credential value.
7. **Patents**: `site:patents.google.com "1342" PIN displayed / PIN code / passcode example` → unrelated PIN patents using 1234/5351/9876 as examples. The Brown/Chatelain family is the only one found.
8. **Internet Archive full text** (`"1342" AND (pin OR passcode OR "default code")`): 21 hits, all noise (CIA reading-room scans, city meeting videos, Chinese-language books, a Mario Kart recomp release). The IA full-text index matched "pin" in unrelated senses; no scanned manual or pamphlet.
9. **Google Books API**: four queries all returned `totalItems: None` (API refused/rate-limited without a key). Not actually searched. A contributor should run `"1342" "PIN"` and `"1-3-4-2" code` in the books.google.com UI and in HathiTrust full-text search.
10. **Textbooks**: `"1342" permutations textbook "1,2,3,4"` → NCERT, UOW, Ugandan and Indian P&C handouts list all 24 permutations or use other examples; none singles out 1342.
11. **Film/TV**: `"1342" code movie / film / TV series famous combination` → nothing; the hits were unrelated titles containing "Code".
12. **Russian**: `"пароль 1342" OR "код 1342" OR "пин 1342"` → only Russian/Ukrainian rewrites of the ABC story (focus.ua, mvideo, habr, itspeaker, rewizor, securitylab, shazoo, novyny.live). Habr comments: firing-order joke only (see F6).
13. **Chinese/Portuguese/Spanish** combined query → noise (puzzle-game level 1342, dictionary pages). Separate Chinese query found the Baidu love-code thread (F7) and the 1-3-4-2 firing-order forum thread on autohome.
14. **Display-card vendors**: `Dynamics Inc / "Card 2.0" / eMue / NagraID ... "1342"` → 2007-2012 product coverage, no sample PINs shown.
15. **Independent 2019-2023 analyses**: search returned none; the only pre-ABC HIBP four-digit analyses found are Avian (Oct 2018) and itstorque (Jan 2025). 1500bytes.blogspot.com (Mar 2018, Pwned Passwords v2) does not break out numeric passwords.
16. **BreachCompilation / 1.4 B analyses**: `"BreachCompilation" OR "1.4 billion" ... "1342"` → 2017 news (4iQ), Steve Pordon's "BreachComp: A One-Year Retrospective" PDF (length statistics only). No published per-PIN counts for that file; this is where a contributor with lawful research access could look.
17. **DataGenetics full list**: the article never published the full 10,000-row ranking; the SecLists CSV is a third-party reconstruction (see F1 caveat).
18. **Pages that could not be fetched**: phonearena.com (403), letemsvetemapplem.eu (403), techspot.com forum (403), nerdycar.com (404), tablix.org live (404, recovered from Wayback). WebFetch cannot reach web.archive.org; use curl.
19. **HIBP FAQ page**: says counts are "how many times it has been seen" but gives no source list, no per-source counts, no version history; the history has to be assembled from Troy Hunt's blog (done in F9).

---

## Assessment

1. **No outside-banking artifact with mass exposure was found** in which 1342 is a default, example or demo code. The strongest dated example is the Brown/Chatelain patent family (filed 17 Feb 2007), where 1342 is an arbitrary displayed value whose corresponding PIN is 2341; reach is negligible. Device manuals, telecom guides, test fixtures, textbooks, games and film all came up empty.

2. **The memorable-pattern hypothesis fails.** 1342 traces a crossed zigzag on both keypad layouts, fits none of the pattern features in the Bonneau et al. model, ranked below 1324/1243/1423/1432 in the 2012-era corpus, and has grown far more slowly than those siblings since 2024.

3. **The cultural associations found (inline-four firing order 1-3-4-2; Chinese love code 一生是爱) are real but steady-state**, so they cannot produce the observed time signature; they can at most account for part of 1342's organic ~0.04-0.08% share.

4. **The dataset-composition hypothesis is now strongly supported by dated public numbers.** 1342's absolute count in Pwned Passwords was ≈159 k in July 2018, 168 k in Aug 2024, ≈174 k in Jan 2025 and 231 k in Dec 2026, while the four-digit corpus grew from 14.5 M to 277 M and every comparable code scaled 8-14×. 1342 has fallen from rank 3 to rank 83 without anyone noticing because nobody re-ran the ABC's query after the 2025 ingestions. The excess (~140-160 k occurrences) was fully present in the V3 file and entered with the 2017-18 sources (Exploit.in, Anti Public, Onliner Spambot, the 1.4 B compilation, Pemiblanc, and smaller breaches of that window). A five-digit code, 12413, shows the same frozen block (~163 k, ×1.16 since 2024), which points to a shared source.

5. **What would resolve it.** (a) Anyone holding archived Pwned Passwords V2 (Feb 2018) and V3 (Jul 2018) files can report the 1342 and 12413 counts in each and so bracket the ingestion to within months. (b) A researcher with lawful access to the 2017-era aggregations can count exact-`1342` and exact-`12413` passwords per constituent breach; a single source holding ~50-150 k of each would close the case and might turn out to be a site that assigned those strings as default numeric PINs — which would fold the "default code" hypothesis into the artefact hypothesis. (c) Troy Hunt could be asked whether the raw source files retained for V2/V3 allow a per-source count for those two hashes. (d) Until then, the site should state plainly that 1342's prominence is a property of a specific 2017-18 slice of the corpus, that it is no longer in the top 50, and that the origin of that slice is the open question.

6. **Wording discipline for the site:** "earliest published observation" = Avian, 13 Oct 2018 (HIBP V3); "earliest dated example as a code" = patent filing of 17 Feb 2007 (unrelated to the spike); "origin" = unknown.
