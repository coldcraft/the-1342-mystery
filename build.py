#!/usr/bin/env python3
"""Build The 1342 Mystery static site into _site/.

Zero dependencies: Python 3.10+ standard library only, so the GitHub Pages
workflow needs nothing but `python build.py`.

Inputs
  site.json              site title, repo URL, tagline
  sources/sources.json   the source ledger (one record per artifact or study)
  research/log.md        the research log (Markdown)
  site/pages/*.html      page bodies; {{tokens}} are filled from the data
  site/assets/*          copied verbatim

Output
  _site/                 ready for GitHub Pages (relative links, .nojekyll)
"""
from __future__ import annotations

import html
import json
import re
import shutil
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parent
OUT = ROOT / "_site"
SITE = ROOT / "site"


def esc(s: str) -> str:
    return html.escape(s, quote=True)


# --------------------------------------------------------------------------
# Minimal Markdown -> HTML (headings, paragraphs, lists, tables, links, code)
# --------------------------------------------------------------------------
INLINE_CODE = re.compile(r"`([^`]+)`")
BOLD = re.compile(r"\*\*(.+?)\*\*")
EM = re.compile(r"(?<![*\w])\*(?!\s)(.+?)(?<!\s)\*(?!\w)")
LINK = re.compile(r"\[([^\]]+)\]\(([^)\s]+)\)")
AUTOLINK = re.compile(r"(?<![\"'(>=\]])(https?://[^\s<)\]]+)")


def inline(text: str) -> str:
    # protect code spans first
    codes: list[str] = []

    def stash(m: re.Match) -> str:
        codes.append(f"<code>{esc(m.group(1))}</code>")
        return f"\x00{len(codes) - 1}\x00"

    text = INLINE_CODE.sub(stash, text)
    text = esc(text)
    text = LINK.sub(lambda m: f'<a href="{m.group(2)}">{m.group(1)}</a>', text)
    text = AUTOLINK.sub(lambda m: f'<a href="{m.group(1)}">{m.group(1)}</a>', text)
    text = BOLD.sub(r"<strong>\1</strong>", text)
    text = EM.sub(r"<em>\1</em>", text)
    text = re.sub("\x00(\\d+)\x00", lambda m: codes[int(m.group(1))], text)
    return text


def slugify(s: str) -> str:
    s = re.sub(r"[^\w\s-]", "", s.lower())
    return re.sub(r"[\s_]+", "-", s).strip("-")


def md_to_html(md: str) -> tuple[str, list[tuple[int, str, str]]]:
    """Return (html, toc) where toc is [(level, slug, text)]."""
    lines = md.replace("\r\n", "\n").split("\n")
    out: list[str] = []
    toc: list[tuple[int, str, str]] = []
    i = 0
    n = len(lines)
    para: list[str] = []

    def flush_para() -> None:
        if para:
            out.append(f"<p>{inline(' '.join(s.strip() for s in para))}</p>")
            para.clear()

    while i < n:
        line = lines[i]
        stripped = line.strip()

        if not stripped:
            flush_para()
            i += 1
            continue

        # fenced code
        if stripped.startswith("```"):
            flush_para()
            buf: list[str] = []
            i += 1
            while i < n and not lines[i].strip().startswith("```"):
                buf.append(lines[i])
                i += 1
            i += 1
            out.append(f"<pre><code>{esc(chr(10).join(buf))}</code></pre>")
            continue

        # heading
        m = re.match(r"^(#{1,6})\s+(.*?)\s*#*$", stripped)
        if m:
            flush_para()
            level = len(m.group(1))
            text = m.group(2)
            slug = slugify(re.sub(r"[`*_\[\]()]", "", text))
            toc.append((level, slug, text))
            out.append(f'<h{level} id="{slug}">{inline(text)}</h{level}>')
            i += 1
            continue

        # horizontal rule
        if re.match(r"^(-{3,}|\*{3,}|_{3,})$", stripped):
            flush_para()
            out.append("<hr>")
            i += 1
            continue

        # table
        if stripped.startswith("|") and i + 1 < n and re.match(r"^\|?\s*:?-{2,}", lines[i + 1].strip()):
            flush_para()
            header = [c.strip() for c in stripped.strip("|").split("|")]
            i += 2
            rows: list[list[str]] = []
            while i < n and lines[i].strip().startswith("|"):
                rows.append([c.strip() for c in lines[i].strip().strip("|").split("|")])
                i += 1
            out.append('<div class="table-wrap"><table>')
            out.append("<thead><tr>" + "".join(f"<th>{inline(h)}</th>" for h in header) + "</tr></thead>")
            out.append("<tbody>")
            for r in rows:
                r = r + [""] * (len(header) - len(r))
                out.append("<tr>" + "".join(f"<td>{inline(c)}</td>" for c in r[: len(header)]) + "</tr>")
            out.append("</tbody></table></div>")
            continue

        # blockquote
        if stripped.startswith(">"):
            flush_para()
            buf = []
            while i < n and lines[i].strip().startswith(">"):
                buf.append(lines[i].strip()[1:].strip())
                i += 1
            inner, _ = md_to_html("\n".join(buf))
            out.append(f"<blockquote>{inner}</blockquote>")
            continue

        # lists (unordered / ordered), with simple nesting by indentation
        if re.match(r"^(\s*)([-*+]|\d+[.)])\s+", line):
            flush_para()
            out.append(render_list(lines, i))
            # advance past the list block
            while i < n and (lines[i].strip() == "" and i + 1 < n and re.match(r"^\s+", lines[i + 1]) or re.match(r"^(\s*)([-*+]|\d+[.)])\s+", lines[i]) or (lines[i].startswith("  ") and lines[i].strip())):
                i += 1
            continue

        para.append(line)
        i += 1

    flush_para()
    return "\n".join(out), toc


def render_list(lines: list[str], start: int) -> str:
    """Render a (possibly nested) list beginning at lines[start]."""
    items: list[tuple[int, bool, str]] = []  # (indent, ordered, text)
    i = start
    n = len(lines)
    while i < n:
        line = lines[i]
        m = re.match(r"^(\s*)([-*+]|\d+[.)])\s+(.*)$", line)
        if m:
            indent = len(m.group(1).replace("\t", "    "))
            ordered = m.group(2)[0].isdigit()
            items.append((indent, ordered, m.group(3)))
            i += 1
        elif line.strip() == "":
            # blank line: continue only if the next non-blank line is a list item or indented continuation
            if i + 1 < n and (re.match(r"^(\s*)([-*+]|\d+[.)])\s+", lines[i + 1]) or (lines[i + 1].startswith("  ") and lines[i + 1].strip())):
                i += 1
            else:
                break
        elif line.startswith("  ") and items:
            ind, o, t = items[-1]
            items[-1] = (ind, o, t + " " + line.strip())
            i += 1
        else:
            break

    def build(idx: int, level_indent: int) -> tuple[str, int]:
        ordered = items[idx][1]
        tag = "ol" if ordered else "ul"
        parts = [f"<{tag}>"]
        while idx < len(items) and items[idx][0] == level_indent:
            text = items[idx][2]
            idx += 1
            sub = ""
            if idx < len(items) and items[idx][0] > level_indent:
                sub, idx = build(idx, items[idx][0])
            parts.append(f"<li>{inline(text)}{sub}</li>")
        parts.append(f"</{tag}>")
        return "".join(parts), idx

    if not items:
        return ""
    html_out, _ = build(0, items[0][0])
    return html_out


# --------------------------------------------------------------------------
# Data
# --------------------------------------------------------------------------
def load_json(p: Path):
    return json.loads(p.read_text(encoding="utf-8"))


def source_anchor(rec: dict) -> str:
    return "src-" + rec["id"]


def render_source_card(rec: dict) -> str:
    links = [f'<a href="{esc(rec["url"])}">Original</a>']
    if rec.get("archive_url"):
        links.append(f'<a href="{esc(rec["archive_url"])}">Archive</a>')
    tags = "".join(f'<span class="tag">{esc(t)}</span>' for t in rec.get("tags", []))
    shows = inline(rec.get("shows", ""))
    uncertain = inline(rec.get("uncertain", "")) if rec.get("uncertain") else ""
    where = esc(rec.get("where", ""))
    return f"""
<article class="source" id="{source_anchor(rec)}">
  <header>
    <span class="src-date">{esc(rec.get("artifact_date", ""))}</span>
    <h3>{inline(rec["title"])}</h3>
    <div class="src-meta">{esc(rec.get("kind", ""))}{" · " + where if where else ""} · {esc(rec.get("org", ""))}</div>
  </header>
  <p class="shows"><strong>What it shows.</strong> {shows}</p>
  {f'<p class="uncertain"><strong>Uncertain.</strong> {uncertain}</p>' if uncertain else ''}
  <footer>{" · ".join(links)} {tags}</footer>
</article>"""


def render_timeline(sources: list[dict]) -> str:
    rows = [s for s in sources if s.get("timeline")]
    rows.sort(key=lambda s: s.get("sort_date", s.get("artifact_date", "")))
    out = ['<ol class="timeline">']
    for s in rows:
        out.append(
            f'<li><time>{esc(s.get("artifact_date", ""))}</time>'
            f'<div><a href="sources.html#{source_anchor(s)}">{inline(s["title"])}</a>'
            f'<p>{inline(s.get("timeline", ""))}</p></div></li>'
        )
    out.append("</ol>")
    return "\n".join(out)


def render_sources(sources: list[dict]) -> str:
    groups: dict[str, list[dict]] = {}
    for s in sources:
        groups.setdefault(s.get("group", "Other"), []).append(s)
    order = ["Published statistics", "Dated artifacts", "Dataset provenance", "Commentary and reuse", "Other"]
    out = []
    for g in order + [g for g in groups if g not in order]:
        if g not in groups:
            continue
        out.append(f'<h2 id="{slugify(g)}">{esc(g)}</h2>')
        recs = sorted(groups[g], key=lambda s: s.get("sort_date", s.get("artifact_date", "")))
        out.extend(render_source_card(r) for r in recs)
    return "\n".join(out)


# --------------------------------------------------------------------------
# Layout
# --------------------------------------------------------------------------
def layout(cfg: dict, title: str, body: str, page: str, description: str) -> str:
    nav_items = [
        ("index.html", "The mystery"),
        ("evidence.html", "Evidence"),
        ("sources.html", "Source ledger"),
        ("log.html", "Research log"),
        ("contribute.html", "Help"),
    ]
    nav = "".join(
        f'<a href="{href}"{" aria-current=\"page\"" if href == page else ""}>{label}</a>'
        for href, label in nav_items
    )
    full_title = cfg["title"] if page == "index.html" else f"{title} · {cfg['title']}"
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(full_title)}</title>
<meta name="description" content="{esc(description)}">
<meta property="og:title" content="{esc(full_title)}">
<meta property="og:description" content="{esc(description)}">
<meta property="og:type" content="website">
<link rel="icon" href="assets/favicon.svg" type="image/svg+xml">
<link rel="stylesheet" href="assets/style.css">
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<header class="masthead">
  <a class="brand" href="index.html"><span class="digits">1342</span> <span class="brand-text">{esc(cfg["title"])}</span></a>
  <nav aria-label="Site">{nav}</nav>
  <a class="cta" href="{esc(cfg["issue_url"])}">Submit a lead</a>
</header>
<main id="main" tabindex="-1">
{body}
</main>
<footer class="colophon">
  <p>An open investigation. Text and source records are <a href="https://creativecommons.org/licenses/by/4.0/">CC BY 4.0</a>; code is MIT. Source material belongs to its publishers and is linked, not republished.</p>
  <p><a href="{esc(cfg["repo_url"])}">Repository</a> · <a href="{esc(cfg["issue_url"])}">Submit a lead</a> · <a href="{esc(cfg["repo_url"])}/blob/main/CONTRIBUTING.md">Contributing</a> · Built {date.today().isoformat()}</p>
</footer>
</body>
</html>
"""


PAGES = {
    "index.html": ("Why 1342?", "Why is 1342 the fourth most common four-digit code in leaked password data? An open investigation with a public source ledger."),
    "evidence.html": ("Evidence and hypotheses", "What has been established about the 1342 anomaly, the competing explanations, and what would move each forward."),
    "sources.html": ("Source ledger", "Every source behind The 1342 Mystery: published statistics, dated artifacts, dataset provenance, with what each shows and what remains uncertain."),
    "log.html": ("Research log", "What has already been searched, where, and what came back, so contributors can avoid repeating it."),
    "contribute.html": ("How to help", "Submit a lead, file a correction, or add a source record by pull request."),
}


def main() -> None:
    cfg = load_json(ROOT / "site.json")
    sources = load_json(ROOT / "sources" / "sources.json")
    ids = [s["id"] for s in sources]
    assert len(ids) == len(set(ids)), "duplicate source ids"
    for s in sources:
        for k in ("id", "title", "url", "artifact_date", "group", "shows"):
            assert k in s, f"source {s.get('id')} missing {k}"

    if OUT.exists():
        shutil.rmtree(OUT)
    OUT.mkdir()
    shutil.copytree(SITE / "assets", OUT / "assets")
    (OUT / ".nojekyll").write_text("")

    log_md = (ROOT / "research" / "log.md").read_text(encoding="utf-8")
    log_html, log_toc = md_to_html(log_md)
    # links written relative to research/log.md must point at the repository on the site
    log_html = log_html.replace('href="raw/', f'href="{cfg["repo_url"]}/blob/main/research/raw/')
    log_html = log_html.replace('href="../data/"', f'href="{cfg["repo_url"]}/tree/main/data"')
    log_html = log_html.replace('href="../', f'href="{cfg["repo_url"]}/blob/main/')
    toc_html = "<nav class=\"toc\" aria-label=\"Log sections\"><ul>" + "".join(
        f'<li><a href="#{slug}">{esc(text)}</a></li>' for lvl, slug, text in log_toc if lvl == 2
    ) + "</ul></nav>"

    tokens = {
        "{{timeline}}": render_timeline(sources),
        "{{sources}}": render_sources(sources),
        "{{log}}": log_html,
        "{{log_toc}}": toc_html,
        "{{source_count}}": str(len(sources)),
        "{{issue_url}}": cfg["issue_url"],
        "{{correction_url}}": cfg["correction_url"],
        "{{repo_url}}": cfg["repo_url"],
        "{{built}}": date.today().isoformat(),
    }

    for page, (title, desc) in PAGES.items():
        body = (SITE / "pages" / page).read_text(encoding="utf-8")
        for k, v in tokens.items():
            body = body.replace(k, v)
        leftover = re.findall(r"\{\{[a-z_]+\}\}", body)
        assert not leftover, f"{page}: unfilled tokens {leftover}"
        (OUT / page).write_text(layout(cfg, title, body, page, desc), encoding="utf-8")

    # machine-readable copies for anyone who wants the data
    shutil.copy(ROOT / "sources" / "sources.json", OUT / "sources.json")
    for extra in (ROOT / "data").glob("*.csv") if (ROOT / "data").exists() else []:
        shutil.copy(extra, OUT / extra.name)

    print(f"built {len(PAGES)} pages, {len(sources)} sources -> {OUT}")


if __name__ == "__main__":
    main()
