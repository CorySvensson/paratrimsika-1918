# Pass B: method

Input: `source/scan.pdf` only (290 pages). Nothing in `passA/` or `compare/` was opened, and no other edition, e-text or translation was consulted.

## Pages and resolution
- All 290 pages were rendered with `pdftoppm -r 360 -gray` into `passB/pages/` (git-ignored).
- Every page was looked at by eye: first on contact sheets of 8 pages each (`passB/pages/mksheet.py`), then at full resolution wherever root-size type, a speaker line, a heading or a colophon appeared.
- As a cross-check that no root block was missed, `passB/tools/bands.py` measured the height and indentation of text lines from ink density alone (no character recognition). Every page it flagged for tall, indented lines was then checked by eye. Most of those pages turned out to hold quoted verses or Apabhraṃśa passages in medium type, which are not root text.
- No OCR was used. `tools/locate.sh` was not run.

## How units were found
A root line is printed in the largest type, indented, with the second half-line indented further. It usually follows a short commentary phrase such as तद्यथा, तथा, कथम्, or …निरूपयति. Each printing is its own unit. That includes:
- half-verses separated by long commentary (vv. 2, 9, 19);
- verse 18, printed twice: first with its last quarter replaced by dots (scan 224), then complete without its first line (scan 255);
- the unnumbered half-verse on scan 273.

A verse broken only by a page turn, with no commentary in between, is kept as a single unit that lists both scan pages (vv. 7, 22, 26, 30, 35).

Root text found on scan pages 5, 7, 56, 65, 67, 69, 101, 102, 222, 223, 224, 255, 257-262, 264-266, 273, 277, 281, 282, 286.

## Conventions
- `deva` is transcribed exactly as printed. Half-lines are joined with a single space. Printed daṇḍas and verse numbers are kept, including how they are spaced (for example ॥४॥ versus ॥ ४ ॥).
- Where the print has a hyphen at a line break, it is kept literally (for example सम्यङ्-मन्त्रमुद्रागणो). No sandhi has been repaired.
- Old ligature forms (such as the प्ट-like form of पृ) are given as the intended aksara and noted under `uncertain`.
- Variant footnotes are recorded only when their line number points to a root line (unit 35).
- Each unit has its crop(s) in `passB/crops/`, named `pNNN_<label>.png` (fractions of page height, cut with `passB/tools/crop.py`).
- `printed_page` comes from the running head of each page.
- The errata leaf (scan 289) has no entry for any root line.
- Scan 286: the closing colophon "इति श्रीपरात्रिंशिका समाप्ता" is recorded. The commentator's closing verses (scans 282-287) are in medium type and were not recorded.
