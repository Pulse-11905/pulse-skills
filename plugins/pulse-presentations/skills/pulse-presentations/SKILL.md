---
name: pulse-presentations
description: 'Convert an existing presentation (pptx) into the PULSE 11905 robotics team design: dark brown background, cream/gold cards, right-to-left Hebrew layout, PULSE logo. Use whenever the user asks to "redesign / convert this presentation to the PULSE template", "make it in our team''s design", or uploads a training / intro / open-day deck of the team and wants it in the team style. Input: a source pptx. Output: a new, fully editable pptx in the template design.'
---

# PULSE Presentations: convert a deck to the team design

Goal: take the **content** of a source deck (text, images, slide order) and rebuild it in the PULSE 11905
design. Each source file becomes its own output file unless the user asks otherwise.

Package contents:
- `scripts/lib.py`: helper functions (cards, images, title, cover, closing...). **Use it; do not rewrite it.**
- `scripts/extract_images.py`: extracts the pictures of the source deck with their crop already applied.
- `assets/`: logo (`logo.png` cream, `logo_dark.png` brown), `cover_badge.png` (the gear-P badge of the opening
  slide, cut at the left slide edge), `partners.png` (FIRST / Amit Gogia / SP), `base.pptx` (empty deck, 13.333 x 7.5 in).
  `deco.png` belongs to the old cover and is no longer used.
- `references/examples/example_*.py`: three decks built with this skill (basic tools, raw materials,
  team intro). **Read the example closest to the new content before building.**

Before touching any pptx work, also read `/mnt/skills/public/pptx/SKILL.md`.

## Workflow

1. **Setup.** `pip install python-pptx pillow --break-system-packages` if missing. Copy the source file to a
   working folder.
2. **Read the content.** `python /mnt/skills/public/pptx/scripts/slide_text.py src.pptx`, plus
   `thumbnail.py` for a visual overview. Watch for: hidden slides (`show="0"`), pictures that contain text
   (diagrams, tables: view them and retype as editable shapes), and picture-only slides.
3. **Extract images.** `python scripts/extract_images.py src.pptx PREFIX workdir/`, then
   `export PULSE_IMG_DIR=workdir`. The output prints every picture's position; use it to match pictures to
   captions (in Hebrew sources, higher x = further right = first in reading order).
4. **Map each source slide to a slide type** (table below) and write a build script. Start with
   `from lib import *` and `prs = new_deck()`.
5. **Render and inspect** (mandatory, at least one pass): convert to PDF with the pptx skill's
   `scripts/office/soffice.py`, `pdftoppm -jpeg -r 55`, assemble a grid, and check *every* slide for
   overflowing text, clipped captions, overlaps and right-to-left order. Hidden slides are not rendered:
   check them on a copy with the `show` attribute removed.
6. **Fix, then re-render** whatever changed.
7. **Deliver.** Run `validate.py` on the output, copy it to `/mnt/user-data/outputs/`, call `present_files`.
   Give the user a short summary: content changes (splits, typo fixes, added titles) and the fonts note.

## Design specification

**Slide:** 13.333 x 7.5 in, solid background `#503321`. All text is RTL (`rtl="1"`), right-aligned.

| Role | Value |
|---|---|
| Background | `503321` |
| Card | fill `3B2A14`, outline `5E4722` 1 pt, rounded corners |
| Cream (titles, highlighted card, pills) | `F7E6A9`; text on cream: `26180A` |
| Body text | `F7EFDF`; secondary text `C9B394` |
| Accent | gold `FFC400` (numbers, bullets), `D9A441` (lines, picture border) |
| Heading font | **Rubik** bold: slide title 36 pt, card heading 20-24 pt |
| Body font | **Assistant**: 15-19 pt in cards, never below 14 pt |

**Layout:** title top-right (x=1.9, y=0.45, width 10.85), cream logo in the top-left corner (height 1.15),
small slide number at `(12.2, 6.95)`. Content area: x from 0.6 to 12.73, y from 1.45 to 6.85. Pictures: a
rounded white tile with a gold outline for cut-out images (white or transparent background), a rounded
cover-crop for photos. `picture()` detects which one to use.

## Slide types (functions in `lib.py` + patterns from the examples)

| Source content | Slide in the new design | How |
|---|---|---|
| Opening slide | **Cover** | `cover(prs, title, number=None, series="הכשרות 2026", team="צוות מכניקה וייצור")`: half-bleed gear badge on the left, cream card on the right with "<number>. <title>" on top and the series / team lines at the bottom, partner logos under the card. Example: `cover(prs, "חיבורים", number=4)` |
| Paragraph + 2-3 captioned pictures | **Gallery** | intro card on top, `row_cards(...)` below, a cream pill at the bottom for "very important..." notes (see `gallery()` in the tools example) |
| List + pictures | **Text + image grid** | `grid()` on the left, text card / numbered list on the right (materials example) |
| Prominent number / figure | **Stat card** | cream card, 48-54 pt Rubik number |
| Comparison of two things | **Two column cards** + pill headings (and a round "VS" between them when there are pictures) | |
| Table | **Card grid** (rows / columns) | not a native pptx table |
| Questions / quiz | **Numbered cards** (cream circle with number) | question on the right, answer in a cream pill on the left |
| Org chart | **Boxes + connectors** (`box()`, `elbow()` in the intro example) | level 1 cream, level 2 `D9A441`, level 3 dark card |
| Timeline / process | **Numbered cards in a row** (right to left) + date pill below | |
| Expectations / values list | **Numbered card grid** | |
| Picture only | Picture slide: `picture(..., mode="cover")`, centered | |
| "Thank you" / "Questions?" / "Good luck" | **Closing slide** | `closing(prs, "תודה רבה!")`: large text + centered logo |

## Content rules

- **The content stays the user's.** Do not invent facts. Allowed: fixing obvious typos (for example
  "לדפור" to "לדפוק", doubled words, "דרלין" to "דלרין"), cleaning spaces before commas, and turning
  "->" into "←" (in Hebrew the effect is on the left).
- **Slide order is preserved.** An overloaded slide may be split in two (tell the user), and picture-only
  slides may be merged; never reorder.
- **Hidden slides stay hidden** (`add_slide(prs, hidden=True)`).
- **Missing title** (a slide that continues the previous one): reuse the previous title or add a short
  clarification ("- uses"), and mention it in the summary.
- Captions of the form "term - explanation" automatically become a bold term plus the explanation
  (`caption_runs`).
- Text that was inside a picture (diagram, table) is retyped as editable objects.
- English cell text (tables such as PLA / ABS): paragraphs with `rtl: False, align: "l"`.
- Output file names: numbered source gives `<number>_<name>_PULSE.pptx`.

## Known pitfalls

- **Text overflow:** there is no autofit. Estimate about 50 characters per line at 20 pt in 8 in width; a
  line is about 0.36 in at 20 pt. If the text is long, reduce to 17-18 pt or enlarge the card; do not go
  below 14 pt.
- **Narrow pills:** for short tags such as `25/25/1.5`, pass `margin=0.04` and `size=15`.
- **Numbers with slashes plus a Latin unit** (`50/25/1.5 mm`) flip in RTL; put the unit in its own paragraph.
- **Fonts:** Rubik / Assistant are not installed in the rendering environment, so the visual check uses a
  wider fallback font. Tell the user to install the fonts for an accurate view.
- **Icons:** do not rely on the Material Icons font (it does not load). Use numbered circles or built-in shapes.
- **Picture shapes:** rounded-corner pictures need `pic.auto_shape_type`; `picture()` already does it.
- Do not copy the slides of the original template deck; always build from scratch with `lib.py` to keep
  the result consistent.

## Final checklist

- [ ] Slide count matches the source (or the change is stated)
- [ ] Every slide was inspected visually: no overflowing or overlapping text
- [ ] Hidden slides stayed hidden
- [ ] `validate.py` passed, the file is in `/mnt/user-data/outputs/`, and `present_files` was called
- [ ] Short summary: content changes + the fonts note

## Opening slide (cover) rules

- Always build the opening slide with `cover()`; never redraw it by hand.
- Title = the module number + name, as in the team template: `cover(prs, "חיבורים", number=4)` gives "4. חיבורים".
  Take the number from the source file name when it has one (`4__חיבורים.pptx` gives 4); otherwise omit `number`.
- `series` defaults to "הכשרות 2026" and `team` to "צוות מכניקה וייצור"; change them only if the user asks or the
  source clearly says otherwise (for example a different year).
- Long titles shrink automatically (54 / 46 / 40 pt) and may wrap to two lines; check the render.
