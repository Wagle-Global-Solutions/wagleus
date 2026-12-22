---
name: Wagle Universal Solutions
description: A small software studio from Nepal, shown through confident type and real work, with nothing decorative.
colors:
  crimson: "#c41e3a"
  crimson-deep: "#a01830"
  crimson-on-dark: "#ee4b5a"
  page: "#ffffff"
  tile: "#f4f4f2"
  tile-hover: "#ebebe8"
  line: "#e4e4e1"
  line-strong: "#cfcfcb"
  ink: "#0f0f0f"
  ink-2: "#464644"
  ink-3: "#6b6b68"
  dark-line: "#2a2a28"
  dark-text-2: "#a3a39f"
typography:
  display:
    fontFamily: "Satoshi, ui-sans-serif, system-ui, -apple-system, Segoe UI, sans-serif"
    fontSize: "clamp(2.9rem, 7.4vw, 6rem)"
    fontWeight: 700
    lineHeight: 0.98
    letterSpacing: "-0.04em"
  headline:
    fontFamily: "Satoshi, ui-sans-serif, system-ui, sans-serif"
    fontSize: "clamp(2.2rem, 4.6vw, 3.75rem)"
    fontWeight: 700
    lineHeight: 1.04
    letterSpacing: "-0.035em"
  title:
    fontFamily: "Satoshi, ui-sans-serif, system-ui, sans-serif"
    fontSize: "clamp(1.3rem, 1.9vw, 1.6rem)"
    fontWeight: 700
    lineHeight: 1.15
    letterSpacing: "-0.025em"
  statement:
    fontFamily: "Satoshi, ui-sans-serif, system-ui, sans-serif"
    fontSize: "clamp(1.75rem, 3.4vw, 2.75rem)"
    fontWeight: 500
    lineHeight: 1.18
    letterSpacing: "-0.03em"
  lede:
    fontFamily: "Satoshi, ui-sans-serif, system-ui, sans-serif"
    fontSize: "clamp(1.15rem, 1.7vw, 1.4rem)"
    fontWeight: 400
    lineHeight: 1.5
  body:
    fontFamily: "Satoshi, ui-sans-serif, system-ui, sans-serif"
    fontSize: "1.0625rem"
    fontWeight: 400
    lineHeight: 1.6
  label:
    fontFamily: "Satoshi, ui-sans-serif, system-ui, sans-serif"
    fontSize: "0.86rem"
    fontWeight: 500
    lineHeight: 1.4
rounded:
  tile: "16px"
  frame: "10px"
  pill: "999px"
spacing:
  gutter: "clamp(1rem, 4vw, 3rem)"
  gap: "clamp(1.5rem, 3vw, 2.5rem)"
  section: "clamp(5.5rem, 12vw, 10rem)"
  max: "1320px"
components:
  button-primary:
    backgroundColor: "{colors.crimson}"
    textColor: "{colors.page}"
    rounded: "{rounded.pill}"
    padding: "0 1.5rem"
    height: "52px"
  button-primary-hover:
    backgroundColor: "{colors.crimson-deep}"
  button-outline:
    backgroundColor: "{colors.page}"
    textColor: "{colors.ink}"
    rounded: "{rounded.pill}"
    padding: "0 1.5rem"
    height: "52px"
  button-small:
    rounded: "{rounded.pill}"
    padding: "0 1.15rem"
    height: "42px"
  work-tile:
    backgroundColor: "{colors.tile}"
    rounded: "{rounded.tile}"
  work-tile-hover:
    backgroundColor: "{colors.tile-hover}"
  tag:
    textColor: "{colors.ink-2}"
    rounded: "{rounded.pill}"
    padding: "0.28rem 0.7rem"
  closing-section:
    backgroundColor: "{colors.ink}"
    textColor: "{colors.page}"
---

# Design System: Wagle Universal Solutions

## Overview

**Creative North Star: "The Work on the Wall"**

Think of a white studio wall with the work hung on it. The page is white and the type is large and near-black. The only things that carry colour are the client logos, in their own colours, and screenshots of sites the studio has full rights to show. Everything else is set in Satoshi, ruled with hairlines and held on one shared two-column grid. The system belongs to the category of studio portfolios (craft bar: MetaLab and thoughtbot). It stands out through restraint and through honesty about what the work is, not through ornament.

Density is generous. Statement headlines are big, sections are spaced wide, and lists of facts are set as ruled rows rather than cards. One dark section closes every page: the contact block, running into the footer. There is one brand colour, rhododendron crimson from Nepal's flag and national flower. It is spent only on things that can be acted on or that are live.

Confirmed rejections: gradients, stock imagery, service-card grids, colour added for its own sake, screenshots of any client site the studio has no rights to show (decided 2026-12-22: Basecamp, AstroEngine, Seal Social, Prayogsala and anishwagle.com may be shown; RK Education may not; Crystal Himalayans may be shown from its staging site, with sample data only, as the client agreed), and Basecamp promotion designs (marketing is described in words only).

**Key Characteristics:**
- White page, warm-neutral tiles, near-black ink, one dark closing section.
- One brand colour (crimson), used only for the primary action, link hover and live status.
- All other colour comes from the work: original client logos and screenshots of sites we have rights to show.
- Satoshi 400/500/700, with tight negative tracking on headings.
- Ruled lists (a hairline on top plus row dividers) instead of cards.
- One shared column gap, so every two-column layout starts its second column on the same line.

## Colors

A near-monochrome warm-neutral palette with a single crimson accent. All other colour comes from the work.

### Primary
- **Rhododendron Crimson** (crimson): used for the primary button ("Email us"), the hover colour of text links and breadcrumbs, the dot on live status marks, the "next case" arrow, the underline of the contact email, and the focus ring. Nothing else.
- **Deep Crimson** (crimson-deep): primary button hover only.
- **Crimson on Dark** (crimson-on-dark): a lighter crimson for link hover inside the dark closing section, where the base crimson lacks contrast.

### Neutral
- **Gallery White** (page): the page, and the header (at 94% opacity with blur).
- **Warm Tile** (tile): the media tiles that hold client logos and product screenshots, the Seal Social note panel, and menu-item hover.
- **Warm Tile, Pressed** (tile-hover): hover state for linked tiles.
- **Hairline** (line): row dividers, tag outlines, the header rule once scrolled, and the border of white tiles.
- **Strong Hairline** (line-strong): the top rule of every ruled list, the borders of outline buttons and stack chips, and the resting underline of text links.
- **Ink** (ink): headings, body text, and the background of the dark closing section.
- **Ink 2** (ink-2): ledes, paragraphs under headings, and nav links at rest.
- **Ink 3** (ink-3): fact labels, step numbers, captions and metadata.
- **Dark Rule** (dark-line) and **Dark Muted Text** (dark-text-2): dividers and secondary text inside the dark section.

### Named Rules
**The One Spend Rule.** Crimson appears only on the primary action, link hover, live status and focus. Step numbers, labels and headings stay neutral. Any use of crimson outside that list is wrong.

**The Colour Comes From the Work Rule.** No colour is added for its own sake. Any colour on a page must come from a client's original logo or a screenshot of a site the studio has rights to show.

**The Original Logo Rule.** Client logos are always the original files, in their original colours: never inverted, recoloured, tinted or knocked out. If a logo does not sit well on the warm tile, put it on a white tile with a hairline border instead.

## Typography

**Display Font:** Satoshi (with ui-sans-serif, system-ui, -apple-system, Segoe UI, sans-serif)
**Body Font:** Satoshi (same stack), self-hosted at weights 400, 500 and 700.

**Character:** One geometric grotesque does everything. Hierarchy comes from size, weight and tracking, never from a second family.

### Hierarchy
- **Display** (700, clamp(2.9rem, 7.4vw, 6rem), 0.98, -0.04em): the page headline (home hero, case-study and privacy heads, 404) and the closing "Have a project in mind?". Max width 13 to 15ch, with balanced wrapping.
- **Headline** (700, clamp(2.2rem, 4.6vw, 3.75rem), 1.04, -0.035em): section titles ("Client work", "What we do"). Case-study block titles step down to clamp(1.6rem, 2.8vw, 2.25rem). Service rows use clamp(1.5rem, 2.8vw, 2.25rem).
- **Title** (700, clamp(1.3rem, 1.9vw, 1.6rem), 1.15, -0.025em): work-tile names, product names and note titles. Process steps use 1.2rem.
- **Statement** (500, clamp(1.75rem, 3.4vw, 2.75rem), 1.18, -0.03em): the mission quote, max 24ch. The case-study pull quote and the contact email use the same large, medium-weight voice.
- **Lede** (400, clamp(1.15rem, 1.7vw, 1.4rem), 1.5): the sentence under a page headline, in Ink 2, max 34ch.
- **Body** (400, 1.0625rem, 1.6): paragraphs in Ink 2, held to 40 to 62ch. Case-study prose is 1.08rem, max 62ch.
- **Label** (500, 0.82 to 0.88rem): status marks, tags, step numbers, figure captions and fact labels. Sentence case, no uppercase tracking.

### Named Rules
**The No Kicker Rule.** Headings stand alone. No eyebrow labels, uppercase tags or section numbers go above headings; a section begins with its headline.

**The Tabular Figures Rule.** Numbers read as data (the AstroEngine figures, step numbers) use tabular numerals.

## Layout

Content sits in a centred column (max 1320px) with a fluid side gutter of clamp(1rem, 4vw, 3rem). Sections are separated by clamp(5.5rem, 12vw, 10rem). When two sections follow each other, the second drops its top padding so the space is never doubled.

The spine of the layout is a grid of two equal columns. It is used for the hero foot (lede and actions on the left, facts list on the right), every section top (headline left, short paragraph right, aligned to the bottom), service rows, the founder block, and every case-study block. All of them share one column gap (`--gap`, clamp(1.5rem, 3vw, 2.5rem)), so the second column starts on the same vertical line everywhere on the page. Four-up grids (process steps, case-study meta, AstroEngine figures) use the same gap.

Client work is a two-column grid of tiles. The lead client spans both columns at 16:7; the others are 4:3. At 1000px, four-up grids drop to two and the founder and case-study blocks stack. At 760px everything becomes one column, the nav collapses into a pill-shaped "Menu" disclosure, wide tiles switch to 4:3, and hero buttons go full width.

### Named Rules
**The Shared Gutter Rule.** Every two-column layout uses `--gap` as its column gap. A second column that does not line up with the second column above it is a bug.

## Elevation & Depth

The system is flat by default. Depth comes from tonal layers (white page, warm tile, dark closing section) and from hairline rules. Shadows appear only where something actually floats: the framed product screenshots inside the AstroEngine tile, and the mobile menu dropdown.

### Shadow Vocabulary
- **Screenshot lift** (`box-shadow: 0 30px 60px -28px rgba(15,15,15,0.35), 0 1px 3px rgba(15,15,15,0.08)`): screenshot frames resting on a tile or in a case study's "A closer look" grid.
- **Menu lift** (`box-shadow: 0 24px 48px -24px rgba(15,15,15,0.3)`): the mobile menu panel.

### Named Rules
**The Only Things That Float Rule.** Tiles, buttons, notes and lists never carry shadows. Only a screenshot sitting on a tile, or an overlay menu, gets lift.

## Shapes

Tiles that hold work or a note are generously rounded (16px). Product screenshot frames use 10px. Buttons, tags, stack chips and the mobile menu trigger are full pills (999px). Lists are not shapes at all: they are ruled rows, with a strong hairline on top and a light hairline under each row. Small round dots (7px) mark status: filled ink for delivered, filled crimson for live, and a hollow ring for in progress.

## Components

### Buttons
Confident pills with quiet motion.
- **Shape:** full pill (999px), 52px tall. The small variant used in the header is 42px.
- **Primary:** crimson fill, white text, 500 weight, 0 1.5rem padding. One per view: "Email us".
- **Hover / Focus:** the fill deepens to Deep Crimson and a trailing arrow nudges 3px right. Focus is a 2px crimson outline offset 3px (white inside the dark section).
- **Outline:** transparent, with a Strong Hairline border and ink text. The border turns ink on hover. Used for "See our work".

### Text links
- **Style:** 500 weight, with a Strong Hairline underline 2px below. On hover, text and underline both turn crimson. Outbound links carry a small up-right arrow; internal links carry a right arrow (inline stroke SVG).

### Status mark
- A 7px dot plus a medium-weight label in Ink 2. The dot is crimson for live or ongoing, ink for delivered, and a hollow ring for in progress. It sits at the top right of a work-tile caption.

### Work tile (signature)
- **Corner Style:** 16px.
- **Background:** Warm Tile, or white with a hairline border when the logo needs it.
- **Content:** the original client logo centred (max 52% wide), the name set in type for a client with no logo, or framed product screenshots.
- **Hover:** the tile darkens to Warm Tile, Pressed and its contents scale to 1.03 over 0.7s.
- **Caption:** title and status on one line, then the description in Ink 2, then outlined pill tags, then links.

### Ruled list
- A Strong Hairline top rule and Hairline row dividers. Labels are in Ink 3; values are in ink at 500 weight. Used for the hero facts, services, process steps (with grey leading-zero numbers), case-study meta and modules.

### Navigation
- Sticky and 76px tall: white at 94% opacity with a 12px blur, and a hairline underneath once the page scrolls. It holds the logo mark (multiply blend) with the name and a small grey sub-line. Links are 500 weight in Ink 2, turning ink on hover or for the current page, and the small primary button sits at the end. Below 760px, a pill-shaped "Menu" disclosure opens a white rounded panel with the menu lift.

### Closing section
- Ink background with a white display headline. The email is set large at 500 weight with a 2px crimson underline (hover turns it Crimson on Dark). Phone and reply-time details follow, and the section runs straight into the footer, which carries the company address and registration numbers.

### System drawing (own products only)
- An inline SVG of how one of our own products works (AstroEngine, Seal Social), drawn in one ink: a 2px ink outline and a small ink dot for what we built, a dashed outline on Warm Tile for outside services, an ink pill for people. Lines draw in once when the drawing scrolls into view; with reduced motion it shows finished. Wide screens read left to right, narrow containers top to bottom. Never used for client work: clients are shown by their original logo (user decision, 2026-12-22).

### Case-study template
- In order: breadcrumb; head (display headline and lede); a four-column meta strip of ruled facts; a 21:9 hero tile holding the client's original logo; two-column blocks (headline left, prose or ruled list right, divided by hairlines); and a large "next" link with a crimson arrow. Every new client or product page reuses this template. The privacy page uses its head and blocks too.

## Do's and Don'ts

### Do:
- **Do** spend crimson only on the primary action, link hover, live status and focus.
- **Do** show client logos as the original files in their original colours. Move a logo to a white tile with a hairline border rather than altering it.
- **Do** use `--gap` as the column gap for every two-column and four-column layout so second columns line up.
- **Do** set lists of facts as ruled rows (Strong Hairline on top, Hairline between rows), not cards.
- **Do** build each new client or product page from the case-study template: head, meta strip, hero tile with the original logo, two-column blocks.
- **Do** frame own-product screenshots at 10px radius with the screenshot lift, on a warm tile.
- **Do** close every page with the one dark section running into the footer.

### Don't:
- **Don't** add colour for its own sake: no gradients, tinted sections, coloured icons or accent backgrounds.
- **Don't** invert, recolour or tint a client logo.
- **Don't** show client website screenshots or Basecamp promotion designs; describe client marketing work in words.
- **Don't** use stock imagery or service-card grids.
- **Don't** put eyebrow labels or kickers above headings.
- **Don't** ship the yellow `.placeholder` highlight; it exists for drafting only.
- **Don't** mention remote work, where the founder lives, or travel anywhere on the site.
- **Don't** put shadows on tiles, buttons, notes or lists.
