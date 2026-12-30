---
name: The 1342 Mystery
description: An open investigation into why 1342 stands out in four-digit password data.
world: "design-canon-op-art-textile-repeat"
colors:
  ink: "#000"
  cloth: "#fff"
typography:
  display:
    fontFamily: '"Archivo Black", "Arial Black", system-ui, sans-serif'
    fontSize: "clamp(2.45rem, 5.5vw, 5.25rem)"
    fontWeight: 400
    lineHeight: 1.07
    letterSpacing: "-.035em"
  hero-digits:
    fontFamily: '"Archivo Black", "Arial Black", system-ui, sans-serif'
    fontSize: "clamp(4.45rem, 8.6vw, 6rem)"
    fontWeight: 400
    lineHeight: 0.98
    letterSpacing: "-.035em"
  headline:
    fontFamily: '"Archivo Black", "Arial Black", system-ui, sans-serif'
    fontSize: "clamp(1.65rem, 3.1vw, 2.65rem)"
    fontWeight: 400
    lineHeight: 1.07
    letterSpacing: "-.035em"
  title:
    fontFamily: "Barlow, system-ui, sans-serif"
    fontSize: "1.3rem"
    fontWeight: 700
    lineHeight: 1.16
  lede:
    fontFamily: "Barlow, system-ui, sans-serif"
    fontSize: "clamp(1.21rem, 1.8vw, 1.45rem)"
    lineHeight: 1.38
  body:
    fontFamily: "Barlow, system-ui, sans-serif"
    fontSize: "1.125rem"
    fontWeight: 400
    lineHeight: 1.55
  caption:
    fontFamily: "Barlow, system-ui, sans-serif"
    fontSize: ".925rem"
    lineHeight: 1.4
  rank-label:
    fontFamily: "Barlow, system-ui, sans-serif"
    fontSize: ".81rem"
    fontWeight: 700
    lineHeight: 1.2
    letterSpacing: ".055em"
  inline-code:
    fontFamily: "ui-monospace, Consolas, monospace"
    fontSize: ".82em"
  compact-body:
    fontFamily: 'Barlow, system-ui, sans-serif'
    fontSize: "1rem"
  hero-question:
    fontFamily: '"Archivo Black", "Arial Black", system-ui, sans-serif'
    fontSize: "clamp(2.4rem, 4.2vw, 4.35rem)"
  hero-digits-compact:
    fontFamily: '"Archivo Black", "Arial Black", system-ui, sans-serif'
    fontSize: "clamp(3.55rem, 13vw, 6rem)"
  hero-lede-compact:
    fontFamily: 'Barlow, system-ui, sans-serif'
    fontSize: "1.17rem"
  rank-heading:
    fontFamily: '"Archivo Black", "Arial Black", system-ui, sans-serif'
    fontSize: "clamp(1.15rem, 2.1vw, 1.85rem)"
  numeric:
    fontFamily: 'Barlow, system-ui, sans-serif'
    fontSize: ".99rem"
  rank-source:
    fontFamily: 'Barlow, system-ui, sans-serif'
    fontSize: ".85rem"
  help-heading:
    fontFamily: '"Archivo Black", "Arial Black", system-ui, sans-serif'
    fontSize: "clamp(1.15rem, 1.9vw, 1.6rem)"
  redaction-note:
    fontFamily: 'Barlow, system-ui, sans-serif'
    fontSize: ".89rem"
  record-title:
    fontFamily: 'Barlow, system-ui, sans-serif'
    fontSize: "clamp(1.35rem, 2.3vw, 1.8rem)"
  record-metadata:
    fontFamily: 'Barlow, system-ui, sans-serif'
    fontSize: ".98rem"
  contribution-heading:
    fontFamily: '"Archivo Black", "Arial Black", system-ui, sans-serif'
    fontSize: "clamp(1.43rem, 2.6vw, 2rem)"
spacing:
  gutter: "clamp(1rem, 4vw, 4rem)"
  frame: "82rem"
  measure: "60ch"
  section-space: "clamp(3rem, 7vw, 6rem)"
components:
  button-primary:
    backgroundColor: "{colors.ink}"
    textColor: "{colors.cloth}"
    padding: ".44em .9em"
  button-primary-hover:
    backgroundColor: "{colors.cloth}"
    textColor: "{colors.ink}"
  button-secondary:
    backgroundColor: "{colors.cloth}"
    textColor: "{colors.ink}"
    padding: ".44em .9em"
  button-secondary-hover:
    backgroundColor: "{colors.ink}"
    textColor: "{colors.cloth}"
  masthead-link-current:
    backgroundColor: "{colors.ink}"
    textColor: "{colors.cloth}"
    padding: ".35rem .6rem"
  jump-link:
    backgroundColor: "{colors.cloth}"
    textColor: "{colors.ink}"
    padding: ".35rem .6rem"
  jump-link-hover:
    backgroundColor: "{colors.ink}"
    textColor: "{colors.cloth}"
  rank-figure:
    backgroundColor: "{colors.cloth}"
    textColor: "{colors.ink}"
    padding: "clamp(.9rem, 2.2vw, 1.5rem)"
  rank-row-highlight:
    backgroundColor: "{colors.ink}"
    textColor: "{colors.cloth}"
    padding: ".28rem .65rem"
  growth-figure:
    backgroundColor: "{colors.cloth}"
    textColor: "{colors.ink}"
  permutation-tile:
    backgroundColor: "{colors.cloth}"
    textColor: "{colors.ink}"
    padding: "clamp(.65rem, 1.5vw, 1.15rem)"
  source-record:
    backgroundColor: "{colors.cloth}"
    textColor: "{colors.ink}"
    padding: "clamp(1.25rem, 2.8vw, 2.2rem) clamp(.9rem, 2.4vw, 1.75rem) clamp(.9rem, 2.4vw, 1.75rem)"
  source-date:
    backgroundColor: "{colors.ink}"
    textColor: "{colors.cloth}"
    padding: ".08em .45em"
  source-tag:
    backgroundColor: "{colors.cloth}"
    textColor: "{colors.ink}"
    padding: "0 .42em"
---

# Design System: The 1342 Mystery

## Overview

**Creative North Star: "Printed Textile"**

A repeating white wave crosses black bands and changes scale from page openings to data marks. In the rank chart, a narrow patterned edge singles out the inverted 1342 row.

Display type, data rules, and the repeat give the site its printed character. Evidence and citations sit on solid grounds with room for long titles and linked sources.

**Key Characteristics:**

- Black ink and white cloth with local inversions.
- Blunt display lettering and open, measured reading columns.
- One vector repeat across openings, chart marks, records, and section dividers.

## Colors

### Primary

- **Ink** (`#000`) carries prose, borders, solid data bars, and filled actions. It also forms the ground for the opening bands and colophon.

### Neutral

- **Cloth** (`#fff`) grounds prose, data figures, and source records. It becomes the foreground on black bands and actions.

**The Solid Ground Rule.** Keep paragraphs, links, and numeric values on solid black or white. Put the repeat in adjoining bands, borders, and chart marks.

## Typography

Archivo Black gives headlines and prominent code digits their weight. Barlow handles prose, navigation, labels, and metadata. Use the monospace stack for inline code.

### Hierarchy

- **Display and headline.** Responsive sizes with tight tracking and 1.07 line height. The home question gives its four digits a separate size. Source and hypothesis titles use Barlow 700.
- **Body and lede.** Body copy uses 1.125rem and 1.55 line height. Opening copy uses larger sizes and a shorter measure on the homepage.
- **Captions and labels.** Use smaller Barlow for source notes and chart context. Reserve the compact, tracked uppercase label for rank chart column headings. Align measured values with tabular numerals.

## Layout

Center the shared frame at a maximum of 82rem with fluid gutters. Limit running text to 60ch and separate major sections by the fluid section space. The home opening pairs the question with a slightly wider rank figure. Interior openings reserve roughly a third of the band for the repeat.

At 55rem, navigation wraps onto its own line, the help panel stacks, and the permutation grid drops from six columns to four. At 43rem, the home opening and contribution paths stack and the interior repeat becomes a bottom strip. At 28rem, the permutation grid drops to three columns. The research log wraps wide tables in a horizontally scrollable region.

## Elevation & Depth

The system is flat. Solid fields, inversions, and 1–3px rules establish boundaries. Keyboard focus uses a 3px outline with a 3px offset and a matching ground-colored ring. The ring switches with the local ground.

## Shapes

Use square edges for bands, grid cells, actions, and records. The wave is a CSS-tiled SVG, cropped at edges and scaled to the role it serves. The permutation grid clips four different triangles and orders them by the digits in each cell.

## Components

- **Action links.** Use filled ink for the main action and an outlined cloth variant beside it. Both use a 2px border, bold Barlow, and a minimum height of 2.75rem. Hover inverts the fills and active links underline.
- **Navigation.** The site masthead uses a stacked 13/42 mark and underlines the inverted current page. Local jump links use 2px outlined cells that invert and underline on hover.
- **Rank chart.** Keep rank, code, bar, and percentage aligned in four columns. Invert the 1342 row and give it the narrow repeat at its edge. Keep visible values and source context.
- **Growth chart.** Use a solid band for the 1342 count and a patterned band for the corpus. The figure is at most 57rem wide. Include the legend, numeric values, and the 1× reference ticks.
- **Source records.** A thin repeat caps the outlined record. A high-contrast date leads the title and metadata, followed by evidence and uncertainty. Links underline and keep visible keyboard focus. Passive topic tags use a 1px outline. Directly targeted records gain an outer rule and a return link.
- **Contribution panel.** Group the question, actions, and redaction guidance in a white panel with a heavy top rule. Let actions wrap and place the safety note on its own line.

## Do's and Don'ts

### Do:

- **Do** keep percentages, counts, and dates legible as text alongside visual marks.
- **Do** crop the same repeat at different scales to fit the component.
- **Do** keep the current-page underline and a visible focus ring on both grounds.

### Don't:

- **Don't** place running prose over the repeat.
- **Don't** use rounded containers or cast shadows to separate records.
