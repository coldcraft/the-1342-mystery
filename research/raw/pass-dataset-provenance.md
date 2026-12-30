# Pass: dataset provenance and observation timeline

Pass date: 2026-12-30. Scope: public documents and published aggregate statistics only. No breach dumps or raw password lists were downloaded; the only password-related data retrieved were (a) published ranked top-N lists (SecLists, the NCSC/HIBP top-100k mirror, Slon104's 10,000-row PIN frequency tables) and (b) per-PIN prevalence counts from the documented Pwned Passwords k-anonymity range API. Everything below was either read in a fetched page/file or computed from those files; where a page could not be fetched, that is stated.

## Method

1. Fetched the starting sources (ABC article, Slon104 repo + issue #2 + notebooks + data files via raw.githubusercontent and the GitHub REST API, DataGenetics 2012, HIBP Passwords page, FAQ and API docs) and every earlier PIN-frequency study I could reach (Amitay 2011, Bonneau/Preibusch/Anderson 2012 PDF, Markert et al. 2020 PDF; Wang et al. 2017 was not reachable). PDFs were text-extracted locally with PyMuPDF and grepped for `1342`.
2. Queried `https://api.pwnedpasswords.com/range/{prefix}` (SHA-1 mode, `User-Agent: 1342-research`, 4 threads, 50 ms sleep, no failures) for all 10,000 four-digit strings (9,947 distinct prefixes) and wrote `pwnedpasswords_4digit_counts.csv` (`pin,count,rank`, header comment carries the retrieval timestamp `2026-12-30T13:49:22Z` and the total). HIBP documents the endpoint as unauthenticated and "no rate limit" (https://haveibeenpwned.com/API/v3#PwnedPasswords).
3. Compared the 2026-12-30 counts against Slon104's `HIBP 4 digit wordlist heat.txt` (folder dated 14.08.2024, 10,000 rows, `NNNN : count`), against the 2018 figures in Tomaž Šolc's blog (Wayback copy), and against the April 2019 NCSC/HIBP top-100k list (SecLists mirror) to build a dated series of HIBP snapshots.
4. Searched Hacker News (Algolia API), the web, and the 2025 press coverage for any independent measurement or any explanation of 1342.

## Timeline of published observations

| Date | Source | Data measured | N four-digit strings | 1342 directly reported? (rank, %) | Overlap notes | URL |
|---|---|---|---|---|---|---|
| 2011-06-13 | Daniel Amitay, "Most Common iPhone Passcodes" | Passcodes set in the Big Brother Camera Security (Free) iPhone app | 204,508 | Absent. Top 10: 1234, 0000, 2580, 1111, 5555, 5683, 0852, 2222, 1212, 1998 (top 10 = ~15%) | Real screen-lock PINs, not web passwords. Reused as "Amitay-4-digit" by Bonneau 2012 and Markert 2020 | https://danielamitay.com/blog/2011/6/13/most-common-iphone-passcodes |
| 2012 (FC'12) | Bonneau, Preibusch, Anderson, "The security of customer-chosen banking PINs" | All consecutive exactly-4-digit sequences in RockYou (2009) passwords; Amitay iPhone data; MTurk survey (1,351 respondents) | RockYou 1,778,095 (1234 = 66,193 = 3.7%; least 8439 = 10); iPhone 204,508 | Absent: zero hits for `1342` in the extracted text; the paper's optimal 100-PIN blacklist (Appendix B) does not contain it | RockYou is also the bulk of DataGenetics' and Markert's RockYou-4-digit sets | http://www.jbonneau.com/doc/BPA12-FC-banking_pin_security.pdf |
| 2012-09-03 | Nick Berry, DataGenetics, "PIN analysis" | Exactly-4-digit entries "condensed from released/exposed/discovered password tables" | ~3.4 million | Absent from text and tables. Top 5: 1234 10.713%, 1111 6.016%, 0000 1.881%, 1212 1.197%, 7777 0.745%; 2580 at #22; least 8068 (25 occurrences) | Source breaches unnamed; later writers (Avian 2018) assume RockYou-heavy. Schneier reposted 2012-09-19; no 1342 in comments | https://www.datagenetics.com/blog/september32012/ |
| 2012 ordering, redistributed later | Slon104 "Legacy 2012 Credit Card Pin Numbers leak/4 digit wordlist old.txt" (9,999 lines, no counts) and SecLists `four-digit-pin-codes-sorted-by-frequency-withcount.csv` (10,000 rows) | Ranked lists | n/a | 1342 at line 574 (Slon104 legacy) and row 572 (SecLists). Both lists open 1234, 1111, 0000, 1212, 7777, 1004, 2000, ... i.e. Berry's 2012 order | Almost certainly the DataGenetics ranking repackaged; the SecLists "counts" (1234 = 255) are not real occurrence counts. Treat as one 2012 data point, not three | https://github.com/Slon104/Common-PIN-Analysis-from-haveibeenpwned.com ; https://github.com/danielmiessler/SecLists/blob/master/Passwords/Common-Credentials/four-digit-pin-codes-sorted-by-frequency-withcount.csv |
| 2017-04 (ASIACCS'17) | Wang, Gu, Huang, Wang, "Understanding Human-Chosen PINs" | 4- and 6-digit PINs of English and Chinese users | Not seen | Unknown: PDF not reachable (author copy 404, ACM closed). Abstract only: top 5-8% of PINs cover >50% of each dataset | Not checked | https://passwordresearch.com/papers/paper647.html |
| 2017-08-03 | Troy Hunt, Pwned Passwords v1 | 306,259,512 then 319,935,446 unique passwords, SHA-1 only, no counts. Named sources: Exploit.in (197.6M unique passwords), Anti Public (96.7M new), plus unnamed others | n/a | No counts existed in v1 | Foundation corpus for everything below | https://www.troyhunt.com/introducing-306-million-freely-downloadable-pwned-passwords/ |
| 2018-02-21 | Troy Hunt, Pwned Passwords v2 | 501,636,842 unique passwords, 3,033,858,815 total occurrences; prevalence counts introduced; named new sources: Onliner Spambot (711M) and the "1.4 billion clear text credentials" aggregate; range API launched, "no rate-limiting" | n/a | Not reported | First version where a count for 1342 could exist | https://www.troyhunt.com/ive-just-launched-pwned-passwords-version-2/ |
| 2018-07-12 | Troy Hunt, Pwned Passwords v3 | 517,238,891 passwords (+15.6M); Pemiblanc credential-stuffing list (111M rows) was the catalyst; 123456 count 20,760,336 -> 22,390,492 | n/a | Not reported | | https://www.troyhunt.com/pwned-passwords-v3-is-now-live/ |
| **2018-10-13** | **Tomaž Šolc ("Avian's Blog"), "Analyzing PIN numbers"** | Looked up all 10,000 four-digit SHA-1s in `pwned-passwords-ordered-by-hash.txt` (v3 file, timestamp 11 Jul 2018, 517,238,891 hashes) | **14,479,676** total occurrences | **Yes: #3 at 1.1%** (= ~159k; 152k-167k given 0.1% rounding). Top 5: 1234 8.6%, 1111 1.7%, 1342 1.1%, 0000 1.0%, 1212 0.5%. 2580 at #65. Author does not comment on 1342 at all | **Earliest dated observation of the anomaly found in this pass.** Live URL returns 404 today; read from the Wayback Machine (2019 capture). Also notes a shortage of leading-zero PINs, suggesting part of the corpus passed through integer conversion | https://www.tablix.org/~avian/blog/archives/2018/10/analyzing_pin_numbers/ (dead); archived copy via https://web.archive.org/web/2019/https://www.tablix.org/~avian/blog/archives/2018/10/analyzing_pin_numbers/ |
| 2019-01 | Pwned Passwords v4 (Collection #1 era) | 551,509,767 unique (per BetaNews/Bespacific; Hunt's own v4 count not located) | n/a | Not reported | | https://www.troyhunt.com/the-773-million-record-collection-1-data-reach/ |
| **2019-04-21** | **NCSC + Troy Hunt, "most hacked passwords" top-100k list** | The 100,000 most re-occurring passwords in Pwned Passwords (v4 era), all password types, ordered by prevalence | n/a (whole-corpus ranking) | **Yes, indirectly: 1342 is overall rank 276, the third four-digit string** after 1234 (rank 15) and 1111 (133), ahead of 0000 (333), 1212 (1005), 4444 (1276). Its neighbours at 270-282 are `nikita`, `richard`, `yellow`, `12345qwert`, `cheese` | Original NCSC URL now returns HTML/404; mirror used: SecLists `100k-most-used-passwords-NCSC.txt` (99,840 lines) | https://www.ncsc.gov.uk/news/most-hacked-passwords-revealed-as-uk-cyber-survey-exposes-gaps-in-online-security ; https://raw.githubusercontent.com/danielmiessler/SecLists/master/Passwords/Common-Credentials/100k-most-used-passwords-NCSC.txt |
| 2019-07-09 | Pwned Passwords v5 | 555,278,657 (+3,768,890 new; 65M occurrences added to existing counts) | n/a | Not reported | | https://www.troyhunt.com/pwned-passwords-version-5/ |
| 2020-05 (IEEE S&P) / 2021 (TOPS) | Markert, Bailey, Golla, Dürmuth, Aviv, "This PIN Can Be Easily Guessed" | Amitay-4-digit 204,432; RockYou-4-digit 1,780,587; RockYou-6-digit 2,758,490; own study n=1,705 (851 four-digit PINs); uses "Pwned Passwords v4, Top 10,000" only as a comparison corpus | see left | Absent: zero hits for `1342` in extracted text; the paper publishes blocklists and strategy tables, not a top-PIN frequency table | Same Amitay and RockYou bases as 2011/2012 | https://arxiv.org/pdf/2003.04868 ; https://this-pin-can-be-easily-guessed.github.io/ |
| 2020-06-19 | Pwned Passwords v6 | 572,611,621 (P@55w0rd 2,929 -> 3,069) | n/a | Not reported | | https://www.troyhunt.com/pwned-passwords-version-6/ |
| 2020-11 | Pwned Passwords v7 | 613,584,246 (figure from Scott Helme's Bloom-filter post) | n/a | Not reported | | https://scotthelme.co.uk/re-bloom-pwned-passwords-v8/ |
| 2021-05-27 / 2021-12-20 | FBI feed + NCA ingest, v8 | FBI supplies SHA-1/NTLM pairs with a prevalence value; NCA set of 585,570,857 passwords yielded 225,665,425 new; v8 = 847,223,402 unique, 5,579,399,834 occurrences | n/a | Not reported | Counts of existing passwords are "updated" when new data arrives; the combination rule is not documented | https://www.troyhunt.com/pwned-passwords-open-source-in-the-dot-net-foundation-and-working-with-the-fbi/ ; https://www.troyhunt.com/open-source-pwned-passwords-with-fbi-feed-and-225m-new-nca-passwords-is-now-live/ |
| 2024-05-23 | Kottke / Information is Beautiful redesign of Berry | Berry's 2012 data (3.4M) re-visualised | 3.4M (2012) | Absent (top 20 identical to Berry) | Pure repeat of 2012 | https://kottke.org/24/05/data-visualization-of-the-most-common-pin-numbers |
| **2024-08-14** (data) / 2024-08-16 (repo) | **Slon104, Common-PIN-Analysis-from-haveibeenpwned.com** | Per-PIN counts from the live range API (notebook: SHA-1, prefix lookup, count of matching suffix), all 10,000 PINs | **29,229,307** | **Yes: #4, 168,286 = 0.576%**. Top 5: 1234 2,633,239 (9.009%), 1111 460,710 (1.576%), 0000 327,795 (1.121%), 1342, 1212 117,477 (0.402%) | Source of ABC's data; AguilarTech's PinSafety page credits this repo. No later 4-digit snapshot in the repo (the 07.05.2025 folder holds only the 8-digit file) | https://github.com/Slon104/Common-PIN-Analysis-from-haveibeenpwned.com |
| **2025-01-28** (updated 2025-02-14) | **ABC News (AU), Julian Fell, Teresa Tan, Cristen Tilley** | Pwned Passwords API, "about 29 million PINs" | ~29M | **Yes: #4, 0.6%**; attributes it to people "trying to be clever by mixing up digits" | Percentages match the Slon104 2024 snapshot to the decimal (9.0 / 1.6 / 1.1 / 0.6 / 0.4). HN thread 42853617 (168 points, 135 comments) contains zero mentions of 1342 | https://www.abc.net.au/news/2025-01-28/almost-one-in-ten-people-use-the-same-four-digit-pin/103946842 |
| 2025-01-28 .. 2025-06-03 | Press echo (PC-WELT, Malwarebytes, anti-malware.ru, TidBITS, CNBC, National Seniors, Center for Data Innovation, al.com, and others) | None | n/a | Repeat "#4, 0.6%" | See next section | (listed below) |
| 2025-02-25 | Troy Hunt, Alien TXTBase stealer logs | 244M never-seen passwords added; 199M existing passwords had prevalence "upped" | n/a | Not reported | First of the 2025 ingests that reshape the 4-digit totals | https://www.troyhunt.com/processing-23-billion-rows-of-alien-txtbase-stealer-logs/ |
| 2025-07-02 | GitHub issue #2 "Why is 1342 a popular 4 digit PIN?" (kilopixel) | Uses Slon104's list; notes 1342 = 5.7% of the 1234-permutation mass vs 1234 88.9%, 4321 2.1% | n/a | Question only | 0 comments as of 2026-12-30 (GitHub API) | https://github.com/Slon104/Common-PIN-Analysis-from-haveibeenpwned.com/issues/2 |
| 2025-10-21 / 2025-11-05 | Troy Hunt, Synthient stealer-log and credential-stuffing corpora | 1.3B unique passwords in the credential-stuffing set, 625M never seen before; "every 4-digit PIN has been pwned" | n/a | Not reported | Credential-stuffing lists are loaded "without linking each row to a specific source or breach" | https://www.troyhunt.com/inside-the-synthient-threat-data/ ; https://www.troyhunt.com/2-billion-email-addresses-were-exposed-and-we-indexed-them-all-in-have-i-been-pwned/ |
| **2026-12-30** | **This pass, live range API sweep** | All 10,000 four-digit strings | **277,016,078** | **Yes: rank 83, 231,513 = 0.084%** | Same method as Slon104; see next section | `research/raw/pwnedpasswords_4digit_counts.csv` |

## Current Pwned Passwords counts

Retrieved 2026-12-30T13:49:22Z from `https://api.pwnedpasswords.com/range/` (SHA-1). Total four-digit prevalence = 277,016,078 (vs 29,229,307 on 2024-08-14, a 9.48x increase; median per-PIN growth 8.85x). Full 10,000-row table: `research/raw/pwnedpasswords_4digit_counts.csv`. The "2024" columns are Slon104's 2024-08-14 file.

### Top 25 today, with the 2024 snapshot

| PIN | 2024-08 count | 2024 rank | 2024 % | 2026-12 count | 2026 rank | 2026 % | growth |
|---|---|---|---|---|---|---|---|
| 1234 | 2,633,239 | 1 | 9.009 | 30,367,202 | 1 | 10.962 | 11.53x |
| 1111 | 460,710 | 2 | 1.576 | 4,661,352 | 2 | 1.683 | 10.12x |
| 0000 | 327,795 | 3 | 1.121 | 3,857,872 | 3 | 1.393 | 11.77x |
| 2020 | 79,034 | 10 | 0.270 | 1,445,427 | 4 | 0.522 | 18.29x |
| 1122 | 80,194 | 8 | 0.274 | 1,279,936 | 5 | 0.462 | 15.96x |
| 8888 | 56,638 | 23 | 0.194 | 1,035,422 | 6 | 0.374 | 18.28x |
| 1212 | 117,477 | 5 | 0.402 | 989,013 | 7 | 0.357 | 8.42x |
| 2222 | 84,527 | 6 | 0.289 | 891,188 | 8 | 0.322 | 10.54x |
| 2580 | 52,835 | 28 | 0.181 | 760,281 | 9 | 0.274 | 14.39x |
| 9999 | 70,519 | 14 | 0.241 | 743,329 | 10 | 0.268 | 10.54x |
| 1990 | 50,453 | 30 | 0.173 | 713,888 | 11 | 0.258 | 14.15x |
| 1010 | 62,714 | 17 | 0.215 | 663,218 | 12 | 0.239 | 10.58x |
| 2021 | – | – | – | 660,880 | 13 | 0.239 | – |
| 4321 | 62,066 | 18 | 0.212 | 652,509 | 14 | 0.236 | 10.51x |
| 5555 | 76,627 | 12 | 0.262 | 584,362 | 15 | 0.211 | 7.63x |
| 2000 | 55,637 | 24 | 0.190 | 542,879 | 16 | 0.196 | 9.76x |
| 2002 | – | – | – | 532,312 | 17 | 0.192 | – |
| 2004 | 64,524 | 16 | 0.221 | 530,977 | 18 | 0.192 | 8.23x |
| 4444 | 83,731 | 7 | 0.286 | 523,583 | 19 | 0.189 | 6.25x |
| 2022 | – | – | – | 506,301 | 20 | 0.183 | – |
| 1994 | – | – | – | 505,258 | 21 | 0.182 | – |
| 1989 | 75,163 | 13 | 0.257 | 501,189 | 22 | 0.181 | 6.67x |
| 2001 | – | – | – | 495,386 | 23 | 0.179 | – |
| 1995 | – | – | – | 493,969 | 24 | 0.178 | – |
| 7777 | 78,304 | 11 | 0.268 | 491,467 | 25 | 0.177 | 6.28x |
| **1342** | **168,286** | **4** | **0.576** | **231,513** | **83** | **0.084** | **1.38x** |

("–" = not in the 2024 top 30 I tabulated; the full 2024 file has every PIN.)

### All 24 permutations of 1234

| PIN | 2024-08 count | 2024 rank | 2024 % | 2026-12 count | 2026 rank | 2026 % | growth |
|---|---|---|---|---|---|---|---|
| 1234 | 2,633,239 | 1 | 9.0089 | 30,367,202 | 1 | 10.9623 | 11.53x |
| 4321 | 62,066 | 18 | 0.2123 | 652,509 | 14 | 0.2355 | 10.51x |
| 1342 | 168,286 | 4 | 0.5757 | 231,513 | 83 | 0.0836 | 1.38x |
| 1324 | 13,948 | 145 | 0.0477 | 119,756 | 156 | 0.0432 | 8.59x |
| 1432 | 10,487 | 219 | 0.0359 | 77,245 | 371 | 0.0279 | 7.37x |
| 1243 | 7,726 | 378 | 0.0264 | 70,699 | 442 | 0.0255 | 9.15x |
| 1423 | 6,119 | 543 | 0.0209 | 59,240 | 584 | 0.0214 | 9.68x |
| 3214 | 6,064 | 551 | 0.0207 | 46,804 | 746 | 0.0169 | 7.72x |
| 2134 | 4,873 | 721 | 0.0167 | 43,106 | 817 | 0.0156 | 8.85x |
| 4231 | 3,102 | 1310 | 0.0106 | 38,098 | 915 | 0.0138 | 12.28x |
| 2314 | 4,125 | 861 | 0.0141 | 37,472 | 936 | 0.0135 | 9.08x |
| 2413 | 3,766 | 971 | 0.0129 | 36,427 | 969 | 0.0131 | 9.67x |
| 2143 | 5,868 | 580 | 0.0201 | 35,661 | 984 | 0.0129 | 6.08x |
| 2341 | 3,480 | 1081 | 0.0119 | 30,968 | 1158 | 0.0112 | 8.90x |
| 4123 | 3,960 | 910 | 0.0135 | 30,048 | 1222 | 0.0108 | 7.59x |
| 2431 | 3,028 | 1369 | 0.0104 | 27,244 | 1416 | 0.0098 | 9.00x |
| 3412 | 3,227 | 1226 | 0.0110 | 27,100 | 1426 | 0.0098 | 8.40x |
| 3124 | 2,718 | 1634 | 0.0093 | 24,920 | 1646 | 0.0090 | 9.17x |
| 3421 | 2,562 | 1802 | 0.0088 | 24,756 | 1666 | 0.0089 | 9.66x |
| 4312 | 2,769 | 1581 | 0.0095 | 24,051 | 1750 | 0.0087 | 8.69x |
| 4132 | 2,352 | 2093 | 0.0080 | 23,023 | 1863 | 0.0083 | 9.79x |
| 3142 | 2,960 | 1415 | 0.0101 | 22,152 | 2001 | 0.0080 | 7.48x |
| 4213 | 2,573 | 1788 | 0.0088 | 20,619 | 2246 | 0.0074 | 8.01x |
| 3241 | 2,136 | 2524 | 0.0073 | 18,269 | 2775 | 0.0066 | 8.55x |

Observations:

- 1342 today: **231,513 occurrences, rank 83 of 10,000, 0.084%** of four-digit prevalence. In Aug 2024 / Jan 2025 it was rank 4 at 0.58-0.6%.
- 1342's growth ratio (1.38x) is the **lowest of all 10,000 four-digit strings** (0th percentile). Every other permutation of 1234 grew 6-12x, in line with the corpus.
- Since 2024-08 the corpus added ~247.8M four-digit occurrences; 1342 gained 63,227 of them (0.0255% of new mass), which is exactly the band the other 1234-permutations occupy (0.01-0.04%). Had 1342 scaled with the corpus it would stand at ~1.59M today.
- A simple two-point model (organic rate = 2024-to-2026 delta / corpus delta; legacy excess = 2024 count minus organic rate x 2024 total) puts 1342's non-growing excess at **~160,800 occurrences**. That matches Šolc's July-2018 figure (1.1% of 14,479,676 = ~159k). The anomaly is therefore a roughly fixed pile of ~150-170k "1342" entries that was already complete in Pwned Passwords **v3 (July 2018)** and has barely moved since.
- The same model flags a small cluster of other PINs with the same signature (large 2024 count, very low growth, unusually high overall rank in the April 2019 NCSC list): 4200 (growth 2.22x; excess ~29k; NCSC 3072), 1951 (2.91x; ~27k; 3057), 1022 (2.93x; ~27k; 3095), 1945 (3.41x; ~27k; 3034), 5678 (4.27x; ~26k; 2851), 5150 (3.33x; ~18k; 5138), 7007 (~14k). These are candidates for sharing 1342's source and are a concrete lead for a contributor with legitimate access to pre-2018 corpora.
- Not done: NTLM-mode counts (`?mode=ntlm`), because the local Python build has no MD4; a contributor could check whether the 1342 NTLM count tracks the SHA-1 count.

## Did later articles measure independently?

None of the 2025-26 coverage I could read performed its own measurement; all restate ABC's "#4, 0.6%" (which itself matches Slon104's Aug 2024 API pull). Several outlets add the "clever rearrangement of 1234" gloss without evidence.

| Date | Outlet / author | Independent? | Notes | URL |
|---|---|---|---|---|
| 2025-01-28 | PC-WELT, Laura Pippig | No | "nur eine andere Variante von Platz 1"; cites "ABC" | https://www.pcwelt.de/article/2590192/unsicherste-pin-codes-auf-keinen-fall-nutzen.html |
| 2025-01-28 | Boing Boing | Not fetched (HTTP 403) | | https://boingboing.net/2025/01/28/9-of-people-use-this-dangerous-pin-are-you-one-of-them.html |
| 2025-01-28 | Hacker News thread (adrian_mrd), 168 pts / 135 comments | No | Zero comments mention 1342 (Algolia `nbHits: 0` for "1342" within story 42853617). Methodology comments: repost-of-DataGenetics complaint (brilee), 6-digit skew (deathanatos), leading-zero bias (xenadu02) | https://news.ycombinator.com/item?id=42853617 |
| 2025-01-29 | Malwarebytes, Pieter Arntz | No | Top-10 table, no explanation | https://www.malwarebytes.com/blog/news/2025/01/these-are-the-10-worst-pin-codes |
| 2025-01-31 | anti-malware.ru, Yakov Shpunt | No | "4th, 0.6%" | https://www.anti-malware.ru/news/2025-01-31-121598/45151 |
| 2025-02-03 | TidBITS, Adam Engst (+ TidBITS Talk thread) | No | No commenter mentions 1342 | https://talk.tidbits.com/t/is-your-pin-easy-to-guess/30217 |
| 2025-02-06 | FlowingData | Not fetched (HTTP 403) | | https://flowingdata.com/2025/02/06/using-the-same-four-digit-pin-as-others/ |
| 2025-02-12 | CNBC Make It, Tom Huddleston Jr. (syndicated to NBC locals) | No | "'1342,' a rearrangement of the most-common PIN"; misdescribes HIBP as "320 million passwords and PINs" | https://www.cnbc.com/make-it/2025/02/12/most-common-four-digit-pins-leaked-on-the-dark-web-report.html |
| 2025-02 | Center for Data Innovation | No | Does not mention 1342 | https://datainnovation.org/2025/02/assessing-common-pins/ |
| 2025-02-21 | National Seniors Australia, John Austin | No | "reversed-and-shuffled variant of 1234" | https://nationalseniors.com.au/news/latest-news/pins-a-new-frontier-in-fraud |
| 2025-06-03 (upd. 2025-12-01) | al.com, Leada Gore | No | | https://www.al.com/news/2025/06/new-warning-issued-to-iphone-and-android-users-dont-use-these-pin-codes.html |
| 2025 | PhoneArena, HotHardware, TechSpot, Cheapism, novyny.live, itc.ua, Yahoo Tech | Not fetched (403) or not fetched | Search snippets show the same ABC list; PhoneArena snippet appears to misstate 1342 as "the most popular code" | https://www.phonearena.com/news/do-not-use-these-pin-numbers_id170732 |
| undated | AguilarTech "PIN Safety" 3D map | No | Credits HIBP via the Slon104 repo; no mention of 1342 on the page | https://aguilartech.com.au/PinSafety/ |

No statement by Troy Hunt about 1342 was found (web search; his 2025-11-05 post only says "every 4-digit PIN has been pwned").

## Dataset-composition evidence

What HIBP itself documents:

- The range API returns each suffix "followed by a count of how many times it appears in the data set"; no rate limit, no key (API docs). The FAQ says HIBP records "how many times it has been seen" but does not describe how counts are combined; the Passwords page names no sources.
- Sources by version (Hunt's posts): v1 Exploit.in + Anti Public + unnamed others (2017-08, no counts); v2 Onliner Spambot + the "1.4 billion clear text credentials" aggregate + "a heap of other separate sources" (2018-02, counts introduced, 3.47M junk records removed); v3 Pemiblanc (2018-07); v4 Collection #1 (2019-01); v5-v7 unnamed plaintext/cracked sources (2019-2020); FBI feed as SHA-1/NTLM pairs each carrying "a prevalence value" (2021-05 onward); NCA 225.7M new (2021-12); Alien TXTBase +244M new / 199M counts upped (2025-02); Synthient stealer logs and a 1.3B-password credential-stuffing corpus with 625M never-seen (2025-10/11). Credential-stuffing lists are loaded "without linking each row to a specific source or breach", so HIBP publishes no per-breach attribution for password counts.
- Counts only ever go up: every version post describes existing passwords having their prevalence "updated"/"upped".

What the numbers show about a single-source quirk:

1. The 1342 pile (~160k) was complete by July 2018 (Šolc: 1.1% of 14.48M in the v3 file) and is essentially the same size in Aug 2024 (168,286) and only modestly larger today (231,513, of which ~63k arrived with the 2025 mega-ingests at the ordinary permutation rate). Nothing ingested after mid-2018 — not Collection #1, not the FBI feed, not the NCA set, not Synthient — contained 1342 at an elevated rate. That rules out an ongoing, population-wide preference and points to material that entered with v1-v3: Exploit.in, Anti Public, Onliner Spambot, the 4iQ 1.4B aggregate, Pemiblanc, or one of the unnamed smaller sources.
2. In the April 2019 whole-corpus ranking, 1342 sat at overall rank 276 next to ordinary dictionary passwords (`richard`, `yellow`, `cheese`), i.e. ~150-200k occurrences, consistent with the pile already being in place.
3. The co-cluster (4200, 1951, 1022, 1945, 5678, 5150, 7007) shares the signature; if a single source contributed the 1342 excess it may have contributed these too. This is testable by anyone with legitimate access to the 2017-2018 combo lists, without needing HIBP's internal attribution.
4. None of the pre-HIBP datasets (Amitay 2011, RockYou-derived sets of Bonneau 2012 and Markert 2020, Berry 2012) shows 1342 anywhere near the top (Berry-order lists put it around rank 572-574). The anomaly is specific to the HIBP corpus and to material loaded before mid-2018.
5. Caveat: the 2024 column is Slon104's file; I did not independently snapshot 2024, but ABC's January 2025 percentages (9.0/1.6/1.1/0.6/0.4) match it exactly, which is strong corroboration that the file is a faithful API pull.

## Dead ends

- Avian's Blog live URL (https://www.tablix.org/~avian/blog/archives/2018/10/analyzing_pin_numbers/) returns 404 on the live server (also via curl); only the Wayback copy worked. Blog comments load via JS and were not captured.
- Wang et al. 2017 full text: author-hosted PDF (wangdingg.weebly.com/.../asiaccs17_v10.pdf) 404; ACM record closed (Semantic Scholar: no OA PDF). Whether 1342 appears in their Chinese/English PIN tables is unknown.
- 4iQ's December 2017 "1.4 billion" write-up (Medium) returned 403; secondary coverage gives only the top few passwords (123456 = 9,218,720 etc.), no 1342.
- NCSC's original `PwnedPasswordsTop100k.txt` URL now serves an HTML page; the SecLists mirror was used instead.
- Reddit and Lobsters were not read in this pass; web search surfaced no Reddit thread discussing 1342. Reddit's whole archive was searched in the third session (see the log).
- Hacker News: Algolia search for "1342 pin" returns only noise (ping/142/Pinterest); the ABC thread has no 1342 comment.
- Boing Boing, FlowingData, PhoneArena, HotHardware, TechSpot: HTTP 403 to the fetcher; judged from search snippets only.
- Information is Beautiful "Most common PINs" page: guessed slug 404; it is a redesign of Berry's 2012 data (per Kottke 2024), so nothing new expected.
- "1342 default PIN/password" device-manual search: no hits (defaults found were 0000, 1234, 7654321).
- Published top-N password lists: 1342 is absent from SecLists `10k-most-common.txt` (10,001 lines) and `2023-200_most_used_passwords.txt`; present at line 40,368 of `xato-net-10-million-passwords-100000.txt` (2015 Burnett corpus, ordered by frequency) — i.e. unremarkable in non-HIBP corpora. `10-million-password-list-top-10000.txt` and `darkweb2017-top10000.txt` fetched empty (0 lines) from the master branch and were not pursued.
- Slon104 repo: no 4-digit re-pull after 2024-08-14 (the 2025-05 update is 8-digit only); issue #2 has no comments; the README gives no method beyond "gathering data from haveibeenpwned.com".
- NTLM-mode comparison not run (no MD4 in the local Python).

## Assessment

- Verified starting facts: ABC's "#4, ~0.6%" and "about 29 million" are exactly the Slon104 2024-08-14 API snapshot (1342 = 168,286 / 29,229,307 = 0.576%). The Slon104 method is a straightforward per-PIN SHA-1 range lookup; I reproduced it and got consistent behaviour.
- New: the anomaly predates all 2025 coverage by at least six and a half years. Tomaž Šolc's 13 Oct 2018 analysis of the v3 dump already had 1342 at #3 (1.1%), and the NCSC's April 2019 top-100k had it as the third four-digit string. Nobody in 2018-2025 remarked on it until GitHub issue #2.
- New: the pile does not grow. 1342 has the lowest 2024-to-2026 growth of any four-digit string; its "organic" rate today is indistinguishable from the other 1234 permutations. Today it ranks 83rd at 0.084%. The "0.6%" headline figure is a product of the pre-2018 corpus composition, not a current preference, and any contributor re-running the ABC method today will not see 1342 in the top 10.
- Implication for the hypotheses: the "memorable permutation" explanation is weak — if it were a general human preference, 1342 would have kept pace with 1324/1243/4321 through the 2025 ingests of hundreds of millions of fresh credentials, and it did not. The dataset-composition explanation is strongly supported in the sense that ~160k occurrences came from material loaded into Pwned Passwords between Aug 2017 and Jul 2018. Whether that material was a site with a default/placeholder "1342", a mailer-style example that users copied, a test/fixture artifact, or a duplicated combo-list fragment cannot be determined from aggregate data; that is the open question, and it is now narrowed to the v1-v3 sources (Exploit.in, Anti Public, Onliner Spambot, the 4iQ 1.4B aggregate, Pemiblanc, and Hunt's unnamed smaller 2017-18 sources).
- The co-cluster (4200, 1951, 1022, 1945, 5678, 5150, 7007) is the most actionable lead: if a 2017-18 source over-represents all of them together, it is very likely the 1342 source.
- Keep visible: "earliest observation found" is July 2018 (v3 data, published Oct 2018). The pile may have entered with v1 (Aug 2017) or v2 (Feb 2018); no public count exists for those versions.
