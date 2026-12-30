# The 1342 Mystery

Why is **1342** the fourth most common four-digit string in the leaked-password data behind the 2025 headlines about weak PINs, when every other rearrangement of 1234 is rare?

This repository is an open investigation: a static site, a source ledger, a research log of everything already checked, and two ways to contribute. The mystery is **unresolved**. What we have established so far:

- The figure is genuine: ABC News's "rank 4, 0.6%" reproduces a 14 August 2024 snapshot of Have I Been Pwned's Pwned Passwords (168,286 of 29,229,307 four-digit strings).
- The block was already complete by July 2018 (rank 3, 1.1%, in a 2018 analysis of the Pwned Passwords V3 file) and has barely grown since. Between August 2024 and December 2026 the corpus grew 9.5 times; 1342 grew 1.38 times, the least of all 10,000 strings. Today it is rank 83 at 0.084%.
- It appears nowhere in pre-HIBP studies (DataGenetics 2012, Amitay 2011, Bonneau et al. 2012, Markert et al. 2020).
- No bank, card network, ATM vendor, manual, telecom guide, textbook, game or film was found using 1342 as an example or default code. The earliest dated example of 1342 as an illustrative code is a 2007 payment-card patent application, which cannot explain a block that appeared a decade later.
- The best-supported explanation is that one or a few sources loaded into Pwned Passwords between August 2017 and July 2018 carried roughly 140,000 to 160,000 exact "1342" passwords. Which source, and why, is the open question.

## Layout

| Path | What |
|---|---|
| `site/pages/*.html` | Page bodies (index, evidence, sources, log, contribute) |
| `site/assets/` | Stylesheet, self-hosted font, favicon |
| `build.py` | Zero-dependency build (Python 3.10+) into `_site/` |
| `sources/sources.json` | The source ledger: one record per artifact or study |
| `research/log.md` | The research log: status, timeline, hypotheses, dead ends, open leads |
| `research/raw/` | Full reports from the three research passes, every query listed |
| `data/` | Published aggregate counts: the 2024 snapshot, the 2026 sweep, growth tables |
| `.github/ISSUE_TEMPLATE/` | Lead and correction forms |
| `.github/workflows/pages.yml` | GitHub Pages deployment |

## Build locally

```
python build.py
python -m http.server 8000 --directory _site
```

Links are relative, so the site works at the root or under a repository subpath.

## Contribute

Read [CONTRIBUTING.md](CONTRIBUTING.md). Leads go through the [issue form](../../issues/new?template=lead.yml); source records and dead ends go through pull requests. Redact real PINs, card numbers and personal details. Public documents and published aggregate statistics only.

## Licence

Code MIT; research text and source records CC BY 4.0. See [LICENSE](LICENSE).
