# Pass: has anyone explained the equal-count family?

Run 30 December 2026 (second session). Public articles, forum posts, gists and published frequency tables only. No file pairing account identifiers with passwords was opened.

## Bottom line

No public explanation of the nine-string plateau (tudelft, wall.e, DIOSESFIEL, dpbk1234, U38fa39, 290966, 12413, 1342 and the 14-character string) was found, and no discussion of it at all. The strings appear only as unremarked rows in frequency tables. The better-known `gwerty` family has one institutional explanation, which is generic and names no breach.

## Findings

- **Hasso-Plattner-Institut, 19 Dec 2023.** Its top ten for leaked .de accounts has `target123` at 8 and `gwerty123` at 10, and suggests that criminals use simple passwords for bot farms and disinformation campaigns. Stated as a supposition; no breach or campaign named. <https://hpi.de/artikel/123456789-das-beliebteste-passwort-2023/>
- **The gwerty plateau recurs in other aggregates**, always with near-equal counts: a NordPass-derived list (2025) has zag12wsx 90,456, 1g2w3e4r 90,415, gwerty123 90,353, gwerty 89,971; a 2020 list has target123 713,609, 1g2w3e4r 713,360, gwerty123 713,241, zag12wsx 710,667; a Reddit comment of 29 Nov 2023 quoting the Pwned Passwords NTLM top 100 has gwerty 774,482, 1g2w3e4r 773,633, zag12wsx 772,780, gwerty123 772,351. `tinkle` and `target123` sit just above the gwerty four in the 1.4B aggregate (205,902 and 206,554) and in Pwned Passwords V2 (583,478 and 585,315) and may belong to that family.
- **Alt and Schwaiger, Jönköping University thesis, June 2025**, on a 380-million-row subset of a later compilation, attributes a different equal-count group (about 175,000 each) to possible bot account creation. <https://ju.diva-portal.org/smash/get/diva2:1983747/FULLTEXT01.pdf>
- **Steve Pordon, "BreachComp: A One-Year Retrospective", 21 Jan 2019**, ties anomalous high-frequency passwords in the 1.4B aggregate to automated account creation. It names homelesspa and none of the nine. <https://neutronstar.org/passwordanalysis-v1_0.pdf>
- **homelesspa, passer2009 and asdasd5 are MySpace.** LeakedSource's top-55 table of 27 May 2016 (mirrored at <https://www.whatsmypass.com/category/password-info>) gives 855,478, 130,740 and 60,810, close to the aggregate's 621,078, 130,543 and 60,126. LeakedSource called the homelesspa accounts automatically generated.
- **The nine are not in that MySpace table**, which runs down to 50,719, so MySpace is not the source of a 56,000-per-string block. (MySpace passwords in that leak were also lower-cased and cut to ten characters, which two of the nine are not.)
- **3rJs1la7qE** is attributed to spam-bot accounts in a GitHub issue of July 2020 (<https://github.com/ignis-sec/Pwdb-Public/issues/8>) and in 2017 press about the Keeper list. No site named.
- **cjmasterinf**: nothing anywhere.
- A folk explanation that the gwerty strings come from "GWERTY" keyboards appears in a 2021 magazine piece (seen as a search snippet only). It does not explain equal counts.

## Dead ends

- Hacker News (Algolia), stories and comments: zero hits for gwerty, zag12wsx, 1g2w3e4r, DIOSESFIEL, dpbk1234, U38fa39, cjmasterinf, passer2009, asdasd5.
- hashcat forum search: zero for gwerty, zag12wsx, tudelft, homelesspa (a control query worked).
- GitHub issue search: only the Pwdb-Public issue above.
- Stack Exchange API (security, crypto, superuser, stackoverflow): nothing on either family.
- Reddit through a public archive: only unanswered "why gwerty?" questions (2018, 2024). One hit was a post of credential pairs and was skipped unread.
- Wikipedia's list of common passwords and its talk page: nothing.
- Dutch-language search for tudelft as a common password: nothing.
- Exact-phrase web searches on each string with "pwned passwords", "bots", "exploit.in", "anti public", "equal counts": nothing. Several multi-string queries were refused by the search tool as credential lookups.
- Not searched in this pass: X, Mastodon, Troy Hunt's comment threads, the Hashmob forum, 4iQ's post. hashes.org is defunct. Mastodon, the comment threads and the 4iQ post were done in the third session (see the log); X and Hashmob are still open.

The comments on the two Williams gists (12 on the V6 list) discuss cracking and licensing only.
