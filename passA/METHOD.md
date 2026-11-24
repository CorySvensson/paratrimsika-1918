# Pass A: method

Input: `source/scan.pdf` only (290 scan pages). No other edition, e-text, translation or web page was opened.

## Locating the root verses

1. Every page (scan pp. 1-290) was rendered at 40 dpi and assembled into contact sheets of 10 pages (git-ignored scratch in `passA/pages/`). Every sheet was inspected by eye. Root verses are recognisable as indented blocks in the largest text type, set two lines per half-verse with the second line further indented, and usually closed by a verse number in large type. Commentary type, quotations (small type, in quotation marks) and footnotes are clearly smaller. Pages were also rendered at 150 dpi (`tools/render.sh`); tesseract was not used for the transcription and its output was not consulted for any reading.
2. Pages with candidate large-type blocks were rendered at 360 dpi and cropped; every reading was made from those crops (`passA/crops/`, committed).
3. Page range checked: scan pp. 1-290 (front matter pp. 1-4; text from p. 5, printed page 1; the commentary runs to scan p. 286; p. 287 has further closing verses in small type, p. 289 a corrigenda list (no entry concerns a root-verse page), pp. 288 and 290 are blank).

## Where the root text was found (scan page: content)

- p. 5: title of the work (unit 0).
- p. 7: speaker line श्रीदेवी उवाच and verse 1 (units 1-2).
- p. 56: first half of verse 2, unnumbered (unit 3).
- p. 65: second half of verse 2, numbered 2 (unit 4).
- p. 64: checked; the large-looking number there is ॥ १½ ॥ closing commentary, not a root verse.
- p. 67: speaker line श्रीभैरव उवाच (unit 5).
- p. 69: verses 3 (half-verse) and 4 (units 6-7).
- pp. 101-102: verses 5-8 and first half of 9 (units 8-12).
- pp. 103-221: commentary only (the long commentary on the first half of verse 9). Checked page by page on the contact sheets; no large-type root block.
- pp. 222-224: second half of 9, verses 10-17, and verse 18 printed with its second half replaced by a dotted line (units 13-22).
- pp. 225-254: commentary only.
- p. 255: verse 18 printed again in full (second printing, numbered 18; unit 23).
- p. 257: first half of verse 19, unnumbered (unit 24).
- p. 258: second half of 19 (numbered) and verse 20, printed as a half-verse (units 25-26).
- pp. 259-260: verses 21 and 22 (units 27-28).
- p. 261: verse 23 (unit 29).
- p. 262: verses 24-25 (units 30-31).
- p. 263: commentary only.
- pp. 264-266: verses 26-32 (units 32-38).
- pp. 267-272: commentary only.
- p. 273: unnumbered half-verse कृतपूजाविधिः … (unit 39).
- pp. 274-276: commentary only.
- p. 277: verse 33 (unit 40).
- pp. 278-280: commentary only.
- pp. 281-282: verses 34-35 (units 41-42).
- pp. 282-286: closing verses of the commentator and colophons; p. 286 has the closing line इति श्रीपरात्रिंशिका समाप्ता in small type (unit 43, recorded as colophon with a caveat).

## Things that look like root text but are not

- Prakrit/Apabhraṃśa blocks in bold commentary-size type, not indented as verse (p. 69 top, pp. 220-221, p. 276 foot): part of the commentary, not transcribed.
- Root verses quoted inside the commentary in commentary type (e.g. p. 56 'अनुत्तरं कौलिकासिद्धिदं …', p. 257 'स एव सिद्धिभाग्योगी …', p. 282 'एतदभ्यासात्सर्वज्ञत्वम्'): not transcribed.
- Speaker or lead-in words in commentary type before a verse (तद्यथा, तथा, किं च, तथाहि, कथम्, तन्निरूपयति, …): not transcribed; mentioned in the unit notes.

## Units and numbering

44 units, n = 0-43, in page order. Half-verses that the edition prints separately (with commentary between the halves) are separate units; the printed number is on the half that carries it, and `printed_number` is null for the other half. Verse 18 is printed twice in large type (p. 224 with a dotted lacuna, p. 255 in full); both are recorded (units 22, 23). Halves that continue across a page turn with no commentary between are one unit with two scan pages.

## Conventions

- Line-break hyphens are removed and the two lines joined exactly as printed (e.g. यत्किंचित्- + शुद्धमार्गे gives यत्किंचित्शुद्धमार्गे; no sandhi is applied). Lines are otherwise joined with one space. One space before every daṇḍa; verse numbers are given as printed, with tight forms (॥२८॥) kept.
- The dotted lacuna in verse 18 (p. 224) is rendered as a run of ellipsis characters.
- Editor's footnotes: only those concerning a root verse are recorded. The edition's line-referenced manuscript notes (पं० N क०/ख०/ग०/घ० पु० … पाठः) were checked on every page with a root verse; only one concerns a root line (p. 265, verse 28, ग० reads शिखासप्ताभिजप्तेन). A numbered explanatory footnote is attached to verse 23 (p. 261); its existence is recorded, its text is not.

## Doubtful readings (4)

- Unit 7 (verse 4): हृद्वयोम्न्य- printed with full य after द्व (no virama); sic noted.
- Unit 23 (verse 18, p. 255): सिद्धिभाग्भवेन्; the ग is joined to भ (half-form read).
- Unit 32 (verse 26): बद्ध्वा; stacked द-ध-व conjunct (alternative बद्धा).
- Unit 42 (verse 35): -तद्धृदयामलम्; conjunct read द्धृ.

## Sic / layout notes

- Unit 7: sic हृद्वयोम्न्यवस्थितः (expected हृद्व्योम्न्यवस्थितः), possibly a type convention.
- Unit 22: no daṇḍa after प्रसिद्ध्यति at the end of the first half.
- Unit 42: running head of scan p. 282 prints page number १७८ (expected २७८).
- Unit 3: कथय स्व printed as two words.
