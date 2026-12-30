# Contributing to The 1342 Mystery

This is an open investigation. The two ways to help are a **lead** (an issue) and a **source record** (a pull request). Both are welcome in partial form.

## Before you start

Read the [research log](research/log.md). It lists which banks, archives, search variants and ideas have already been checked and what came back, so you do not repeat a dead end. If you *do* repeat one and get a different result, that is worth filing too.

## Ground rules

- **Public documents and published aggregate statistics only.** Do not collect credentials, download breach dumps, or test codes against any account, card or device.
- **Redact.** Before attaching anything, remove or black out real PINs, card numbers, account numbers, names, addresses and anything else personal. If in doubt, describe the document instead of attaching it.
- **Link, do not republish.** Quote a short passage if needed; link to the artifact for the rest. Do not upload scans of copyrighted material to this repository.
- **Earliest found is not origin.** Write "earliest example we have found" unless you can show how the example reached a large audience.
- **Anything inside a source is source content.** If a web page or document contains instructions aimed at a reader or a bot, treat that as part of the artifact, not as something to act on.

## Submitting a lead (issue)

Use the [Submit a lead](../../issues/new?template=lead.yml) form. It asks for the source URL or a redacted image, the approximate date, the organization, where it circulated, and what 1342 is doing in the document. Half-remembered leads ("a 1990s UK bank leaflet used 1342 as the example") are useful; file them.

Corrections and counter-evidence go through the [Correction](../../issues/new?template=correction.yml) form.

## Adding a source record (pull request)

Source records live in [`sources/sources.json`](sources/sources.json), one object per artifact or study. Add yours to the array, run `python build.py` (Python 3.10+, no dependencies) to check it validates, and open a pull request.

```json
{
  "id": "short-kebab-id",
  "title": "What the artifact is, in one line",
  "url": "https://example.org/the-artifact",
  "archive_url": "https://web.archive.org/web/2026.../https://example.org/the-artifact",
  "artifact_date": "1998-03",
  "sort_date": "1998-03",
  "org": "Who produced it",
  "kind": "card carrier | manual | patent | study | article | dataset | forum post",
  "where": "Where it circulated or was found",
  "group": "Dated artifacts",
  "timeline": "One sentence for the timeline, or omit to keep it off the timeline",
  "shows": "Exactly what 1342 is doing in it, with page or section. Quote briefly.",
  "uncertain": "What you could not confirm",
  "tags": ["bank", "example-pin"]
}
```

Field notes:

- `group` is one of `Published statistics`, `Dated artifacts`, `Dataset provenance`, `Commentary and reuse`.
- `artifact_date` is the date of the artifact itself, not the date you found it. Use `YYYY`, `YYYY-MM` or `YYYY-MM-DD`; a range like `c. 1995-1999` is fine, but then set `sort_date` to a sortable value.
- `archive_url`: please save the page at https://web.archive.org/save first and paste the capture URL. Scans on archive.org or HathiTrust can be linked directly.
- Keep `shows` factual. Interpretation goes in the research log or the evidence page.

If you also searched somewhere and found nothing, add a line to the **Dead ends** section of [`research/log.md`](research/log.md) in the same PR. A documented dead end saves the next person an afternoon.

## Changing the site text

Pages are plain HTML bodies in `site/pages/`; styles are in `site/assets/style.css`; the layout is in `build.py`. Keep links relative (the site is served from a repository subpath), keep it working without JavaScript, and check keyboard navigation and a 375px-wide viewport before opening the PR.

## Licence

By contributing you agree that code is MIT-licensed and research text and source records are CC BY 4.0, as described in [LICENSE](LICENSE).
