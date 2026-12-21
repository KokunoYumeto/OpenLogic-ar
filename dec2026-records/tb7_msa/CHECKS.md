# CHECKS (Part 1: T1–T4): own texts of six Open Logic textbooks in Modern Standard Arabic (`ar`)

Gemini 4 Neon (Google) at extra high effort, translation worker for `ar` T1–T4, 21 Dec 2026. Run folder: `F:/olp_lang_20261220/tb7/ar/run`.

Scope owned and verified: blocks `T1`, `T2`, `T3`, `T4` (20 files: `IC-metadata` through `IL-preface`). Blocks `T5`–`T8`, `STRINGS.tsv`, `CONFIG_LINES.tsv`, and `readme/*.md` are owned by the parallel worker and were not touched.

## What was checked, for every file (20/20)

- **Apply (`reuse.py T apply N only`, `N=1..4`):** zero hard errors (`errors == []`) across all 20 files (no altered math spans, environments, labels, references, or placeholders).
- **Mandatory technical rules verified directly on assembled `T/en/*.tex` files:**
  - `IC-metadata.tex`: `\setOLPbooktitle{عدم الاكتمال وقابلية الحساب}`, `\setOLPbooksubtitle{مدخل مفتوح إلى\\ مبرهنات غودل}`, `\setOLPbookversion{خريف 2025}{F25}`; `\setOLPauthor`, `\setOLPsourcelink`, `\setOLPauthorlink` left as `COPY`.
  - `IL-metadata.tex`: `\setOLPbooktitle{المنطق المتوسط}`, `\setOLPbooksubtitle{مدخل مفتوح}`, `\setOLPbookversion{شتاء 2024}{W24}`; `\setOLPauthor`, `\setOLPsourcelink`, `\setOLPauthorlink` left as `COPY`.
  - `\olfileid[ar]`: present on line 9 of `IC-ce-theories.tex` (`\olfileid[ar]{inc}{cpi}{int}`) and line 9 of `IC-g1-halting-problem.tex` (`\olfileid[ar]{inc}{cpi}{hal}`).
  - `\intertext{...}`: translated on line 216 of `IC-main.tex` (`\intertext{ويضاف إليها جميع الجمل التي صورتها}`, matching `min/ar/content/first-order-logic/models-theories/theories.tex`).
  - `IC-main.tex` and `IL-main.tex`: `\chapter{Biographies}\label{bios:chap}`, `\def\figurename{Fig.}`, and `\olimport*{\olpath/content/open-logic-about}` kept verbatim (`COPY`); `"Summary"` translated as `ملخص`, `"Appendices"` as `ملاحق`, and all part/chapter/section titles aligned with `F:/olp_lang_20261220/min/ar/content/`.
  - English-about-English quotes (`tb7/DECISIONS_20261221.md` L19–22): in `IL-preface.tex`, lines 179–181 (`«I am a sentence  which  contains four commas, consists of 25 words, and, when written and set on Richard Zach's  computer,  appears in black type»`) and lines 214–215 (`«This sentence is not true»`) kept verbatim in English inside `«...»` with Arabic framing.
- **Unstarred prose lines inside cross-line math spans:** `formula.py`'s candidate detector misses lines starting inside an unclosed `$` from the previous line; all 15 such prose lines in `IC-ce-theories`, `IC-g1-halting-problem`, `IC-derivations`, `IC-summary-4`, and `IC-summary-5` (plus sentence-final `IC-ce-theories:61`) were explicitly translated in `draft1.txt`–`draft3.txt` while preserving every cross-line math span byte-for-byte.
- **Automated token, metavariable, NFC, Latin-word, and Arabic clitic audit:** exact per-file token (`!!{...}`, `!!a{...}`, `!!{...}s`) and metavariable (`!A`, `!B`, `!G`, `!R`, `!T`, `!Q`) counts match `source/`; all 20 files are NFC-normalized UTF-8 without BOM and LF line endings; zero forbidden definite prefixes on `!!a{...}` or multi-word tokens (`!!{constant}`); zero line-final Arabic clitics (`لـ`, `بـ`, `و`, etc.) before line breaks.
- **Full second reading:** every translated line across all 20 assembled files in `T/en/` was read side by side against `source/` for omissions, negations, quantifiers, terminology against `support/GLOSSARY.tsv`, `tb/ar.py`, and `min/ar/content/`. Refinements from the second reading (sentence-final periods after `!!{c.e.}` matching `min/ar/content`, `تشرش` spelling consistency across IC, `إثبات` instead of ambiguous `أثبت` in `IC-derivations` Cases 1–2, removal of all line-final clitic splits, and line-7/8 alignment in `IC-summary-8`) were applied through `draft1.txt`–`draft4.txt` and re-applied cleanly.

## Warnings left, file by file

5 files have **no warnings at all** (`IC-main`, `IC-summary-7`, `IC-summary-9`, `IC-summary-C`, `IL-main`). The remaining 15 files carry only expected, benign warnings as explained below:

- **IC-metadata:**
  - `check commands/digits ({'\\"': 1}, {})` and `inspect lines [4]`: `G\"odel` is transliterated into Arabic script (`غودل`), removing TeX umlaut command `\"`.
  - `check possible English words`: line 1 English comment (`% Metadata for boxes-and-diamonds`) kept untouched as in source; line 5 `\setOLPauthor{Richard Zach}` kept as `COPY`.
- **IC-main:** none.
- **IC-ce-theories:**
  - `check commands/digits ({'\\"': 5, '\\/': 1}, {})` and `inspect lines [32, 45, 50, 86, 96, 130]`: five `\"` commands removed where `G\"odel` is transliterated as `غودل` (lines 32, 45, 50, 86, 130); one italic correction `\/` after Latin `If\/` (line 96) is unnecessary in Arabic.
- **IC-g1-halting-problem:**
  - `check commands/digits ({'\\/': 3, '\\"': 2}, {})` and `inspect lines [53, 69, 80, 91, 99]`: two `\"` commands removed where `G\"odel` is written `غودل` (lines 69, 91); three Latin italic corrections `\/` (`If\/`, `of\/`, lines 53, 80, 99) are unnecessary in Arabic.
- **IC-derivations:**
  - `check commands/digits ({'\\"': 6}, {})` and `inspect lines [228, 230, 263, 266, 314, 318]`: six `\"` commands removed where `G\"odel` is written `غودل` (in stripped line numbering matching `reuse.py`).
- **IC-preface:**
  - `check commands/digits ({'\\"': 7}, {})` and `inspect lines [5, 53, 55, 80, 91, 105, 163]`: seven `\"` commands removed where `G\"odel`, `L\"ob`, `L\"owenheim`, and `H\"agg` are transliterated (`غودل`, `لوب`, `لوفنهايم`, `هاغ`).
  - `check possible English words`: cited work titles kept in original language (`Sets, Logic, Computation`, `forall x: Calgary`, `«Computability and Incompleteness»`, `«The Completeness of Classical Propositional and Predicate Logic»`), course codes/titles (`Philosophy 479`, `Logic~I/II/III`), and `Mitacs`.
- **IC-summary-1:**
  - `check commands/digits ({'\\"': 1}, {})` and `inspect lines [14]`: `G\"odel` written `غودل`.
- **IC-summary-2:**
  - `check commands/digits ({'\\"': 1}, {})` and `inspect lines [6]`: `G\"odel` written `غودل`.
- **IC-summary-3:**
  - `check commands/digits ({'\\"': 9}, {})` and `inspect lines [8, 9, 11, 15, 16, 19, 21, 27, 28]`: nine `\"` commands removed where `G\"odel` is written `غودل`.
- **IC-summary-4:**
  - `check commands/digits ({'\\"': 1}, {})` and `inspect lines [2]`: `G\"odel` written `غودل`.
- **IC-summary-5:**
  - `check commands/digits ({'\\"': 6}, {})` and `inspect lines [9, 22, 26, 27, 45, 52]`: six `\"` commands removed where `G\"odel` and `L\"ob` are written `غودل` and `لوب`.
- **IC-summary-6:**
  - `check commands/digits ({'\\"': 2}, {})` and `inspect lines [33, 34]`: two `\"` commands removed where `G\"odel` is written `غودل`.
- **IC-summary-7:** none.
- **IC-summary-8:**
  - `check commands/digits ({'\\"': 2}, {})` and `inspect lines [22, 24]`: two `\"` commands removed where `L\"owenheim` is written `لوفنهايم`.
- **IC-summary-9:** none.
- **IC-summary-B:**
  - `check commands/digits ({'1': 1, '2': 2}, {})` and `inspect lines [5, 6]`: `"1-place"` and `"2-place"` translated as `أحادي المحل` and `ثنائي المحل` (matching `tb/ar.py` SLC summary 6 and the Arabic chapters).
- **IC-summary-C:** none.
- **IL-metadata:**
  - `check possible English words`: line 1 English comment (`% Metadata for boxes-and-diamonds`) untouched; line 5 `\setOLPauthor{Michael Hallett \& Richard Zach}` kept as `COPY`.
- **IL-main:** none.
- **IL-preface:**
  - `check commands/digits ({'\\"': 22, '1930': 1, "\\'": 1, '1890': 1}, {})` and `inspect lines [35, 108, 115, 122, 123, 131, 136, 140, 141, 145, 147, 168, 171, 183, 192, 200, 201, 204, 215, 217, 220, 231, 236, 238, 242, 243]`: 22 `\"` commands removed in `G\"odel`, `L\"owenheim`, `L\"ob` (`غودل`, `لوفنهايم`, `لوب`); 1 `\'` removed in `Poincar\'e` (`بوانكاريه`); `1930s` and `1890s` rendered in Arabic prose as `ثلاثينيات القرن العشرين` (matching `tb/ar.py` preface) and `تسعينيات القرن التاسع عشر` (lines 108, 147); on lines 242–243, `\emph{الأعداد غير القياسية}` closes on line 242 rather than splitting across 242–243.
  - `check possible English words`: verbatim English-about-English quoted sentences kept in English inside `«...»` per `DECISIONS_20261221.md` (lines 179–181 and 214–215), plus commented-out English acknowledgments block (lines 280–296, untouched).

Counts (Part 1): 20 files, 4 blocks (`T1`–`T4`), 0 hard errors; benign warnings in 15 files, all verified and explained above.

---

# CHECKS (Part 2, Blocks T5–T8): own texts of six textbooks in Modern Standard Arabic (`ar`)

Gemini 4 Neon (Google) at extra high effort, translation worker for `ar` T5–T8, 21 Dec 2026. Run folder `F:/olp_lang_20261220/tb7/ar/run`.

Scope: 19 files in blocks T5–T8 (`IL-summary-15` through `SPT-preface`). Blocks T1–T4, `STRINGS.tsv`, `CONFIG_LINES.tsv`, and `readme/*.md` are owned by another parallel worker and were not touched.

## What was checked, for every file (19/19)

- Apply: `python -X utf8 -I -B reuse.py T apply N only` for `N=5,6,7,8` completed with `rc=0` and `errors == []` on all 19 files (zero changed math spans, environments, tags, or placeholders).
- Digest check: SHA-256 of every assembled file in `T/en/<id>.tex` matches `checkN.json['output']`.
- Second reading: all 19 assembled files in `T/en/` were read whole, line by line, against `source/` (`pairs_5_8.txt`).
- Token & macro verification: all Open Logic tokens (`!!{...}`, `!!a{...}`, `!!^{...}`, `\usetoken{...}`, `!A`, `!B`, ...) match `source/` with zero diffs; `\olref`/`\Olref`/`\zcref`/`\label`/`\cite*`/`\eqref`/`\olimport`/`\input` match `source/` except the two required changes (`SPT-main` line 56 `\olfileid[ar]{pt}{ref}{systems}` and `IL-tarski-loeb` line 54 `\citep[p.~77، التوكيد مضاف]{Tarski1969}`).
- Split-math & unstarred prose lines: all split-math lines (`IL-summary-15` 11–12, 38–39; `IL-summary-18` 3–4, 21–22, 33–36, 40–41, 45–46; `IL-tarski-loeb` 192–193, 198–199, 311–312, 331–332, 339–340, 360–361; `WI-introduction` 51–52, 115–116; `BD-introduction` 8–9) and unstarred prose lines (`IL-summary-18` lines 4 and 46; `IL-tarski-loeb` line 160 inside `\intertext{...}`) were explicitly included and verified.
- Arabic typography & Unicode hygiene: all 19 files verified UTF-8 (no BOM), LF line endings, Unicode NFC normalized, zero soft hyphens (`U+00AD`), zero dangling single-letter Arabic prefixes at line ends, zero leading `~`.
- Mandatory rules verified:
  - `SPT-main` line 56: `\olfileid[ar]{pt}{ref}{systems}`.
  - `IL-tarski-loeb` lines 159–160: `\intertext{...}` translated into Arabic.
  - `IL-tarski-loeb` lines 135 and 335–336: English-about-English quoted examples (`This sentence is false` and `'The moon is made of green cheese' is true \Leftrightarrow [أو حتى مجرد \Rightarrow]  the moon is made of green cheese`) preserved verbatim in English while framing and bracketed remark are translated; `WI-introduction` examples (`ماري غنية`, `ستقع معركة بحرية غدًا`, `هذه الجملة كاذبة`) translated into Arabic.
  - `ST-main`, `WI-main`, `BD-main`, `SPT-main`: `\chapter{Biographies}` (in `ST-main`), `\def\figurename{Fig.}` (in `ST-main`), and `\olimport*{\olpath/content/open-logic-about}` kept as `COPY`; `"Summary"` = `ملخص`, `"Appendix"` = `ملحق`, `"Appendices"` = `ملاحق`.
  - Metadata titles, subtitles, and translated versions (with short forms and author/link COPY lines) verified against the agreed Arabic specification for `ST-metadata`, `WI-metadata`, `BD-metadata`, and `SPT-metadata`.
- Second-reading repairs applied through `draft5.txt`–`draft8.txt` and re-applied cleanly:
  - `IL-summary-15`: balanced `\textbf{...}` on lines 13–14.
  - `IL-summary-18`: refined `!!a{sentence}` phrasing on line 8 (`وتُسمّى !!a{sentence} كهذه`), fixed `ل!!a{derivation}` (line 27) and `ل!!a{sentence}` (line 53) without tatweel/dangling prefix.
  - `IL-tarski-loeb`: replaced `($1$-place)` with `ذي $1$-محل` (line 139); replaced calque `الفوق-منطقية` with `في المنطق الفوقي` (lines 30–31); smoothed phrasing at lines 64, 81–82, 242, 314; eliminated dangling line-end prefixes at lines 91, 131, 310, 327, 363.
  - `ST-main`: fixed dangling `و` at line 81; aligned verb gender with plural chapter ranges `\zcref[range]` at lines 84 and 149.
  - `ST-preface`: aligned verb gender with `\zcref[range,S]` at line 21.
  - `WI-introduction`: removed redundant parenthetical gloss on line 141 (`\emph{الدياليثية:}`); fixed double negation at lines 38–39 (`ليست هذا ولا ذاك`) and 119–120; fixed gender agreement at lines 43–44 (`يسمح أحد`); disambiguated `أوَلا` at line 137; eliminated dangling prefixes at lines 23, 25.
  - `WI-preface`, `BD-preface`, `SPT-preface`: improved `أساسيات المنطق (القضوي)` and `بوصفه النص الرئيس`; eliminated redundant `غير أن ... مع ذلك` and dangling line-end `و`.
  - `BD-introduction`: fixed leading `~` at line 23 and dangling `و` at lines 24, 87, 88; replaced calque `النظرية-النموذجية` with `في نظرية النماذج` (line 82); smoothed lines 52–53 and 89–90.

## Warnings left, file by file

- `IL-summary-15`:
  - `check commands/digits ({'\\"': 1}, {})`, `inspect lines [6]`: `\"` disappears because `G\"odel` is written in Arabic script (`غودل`), matching `min/ar/content`.
- `IL-summary-18`:
  - `check commands/digits ({'\\"': 6}, {})`, `inspect lines [9, 22, 26, 27, 45, 53]`: `\"` disappears because `G\"odel` and `L\"ob` are written in Arabic script (`غودل`, `لوب`), matching `min/ar/content`.
- `IL-tarski-loeb`:
  - `check commands/digits ({'{': 5, '\\"': 27, '}': 5}, {})`, `inspect lines [1, 59, 71, 86, 87, 94, 97, 128, 130, 140, 142, 167, 168, 171, 174, 186, 187, 191, 194, 207, 210, 211, 214, 220, 225, 238, 243, 266, 311, 326, 335, 339]`: 27 `\"` disappear for `G\"odel`/`L\"ob` in Arabic script (`غودل`/`لوب`); 5 empty `{}` groups separating `` `` `` from `` ` `` in nested English quotes (lines 128, 130, 167, 171, 335) are unnecessary with Arabic guillemets `«‹...›»`.
  - `check possible English words left in the translation (or quoted titles)`: triggered solely by unchanged `%` comments (lines 201–206, 269–304), titles of cited works kept in English (`Truth and proof`, line 12; `The Logic of Provability`, line 103), Gödel's German abbreviation `\textit{Bew}` (line 266), and the mandatory English-about-English example quotes (`This sentence is false`, line 135; `'The moon is made of green cheese' is true ... the moon is made of green cheese`, lines 335–336).
- `ST-metadata`:
  - `check possible English words left in the translation (or quoted titles)`: triggered solely by unchanged `% Metadata for Set Theory` comment (line 1) and `COPY` author line.
- `ST-main`:
  - `check commands/digits ({'{': 2, '}': 2, '\\"': 11}, {})`, `inspect lines [56, 63, 67, 73, 77, 85, 92, 150, 151, 164, 178]`: 11 `\"` (and 2 `{`/`}` in `na\"{i}ve` at lines 164 and 178) disappear because `na\"ive`/`na\"ivety`/`na\"ively` are written in Arabic script (`ساذجة`, `سذاجة`, `على نحو ساذج`).
- `ST-preface`: none.
- `WI-metadata`:
  - `check possible English words left in the translation (or quoted titles)`: triggered solely by unchanged `% Metadata for What If?` comment (line 2) and `COPY` author line.
- `WI-main`: none.
- `WI-introduction`:
  - `check commands/digits ({'20': 1}, {})`, `inspect lines [113]`: `"20th century"` rendered idiomatically as `القرن العشرين`.
- `WI-preface`: none.
- `WI-paraconsistent-logic`: none.
- `BD-metadata`:
  - `check possible English words left in the translation (or quoted titles)`: triggered solely by unchanged `% Metadata for boxes-and-diamonds` comment (line 2) and `COPY` author line.
- `BD-main`: none.
- `BD-introduction`:
  - `check commands/digits ({'20': 1}, {})`, `inspect lines [67]`: `"20th century"` rendered idiomatically as `القرن العشرين`.
- `BD-preface`:
  - `check possible English words left in the translation (or quoted titles)`: triggered solely by English course names (`Philosophy~579.2`, `Logic~II`), cited titles kept in English (`Sets, Logic, Computation`, lines 13–14; `Classical Correspondence Theory for Basic Modal Logic`, lines 20–21), and `OLP`.
- `SPT-metadata`:
  - `check possible English words left in the translation (or quoted titles)`: triggered solely by unchanged `% Metadata for sequents-and-proofs` comment (line 2) and `COPY` author line.
- `SPT-main`: none.
- `SPT-introduction`: none.
- `SPT-preface`: none.

Counts (Part 2, blocks T5–T8): 19 files, 4 blocks, 0 hard errors; warnings left in 11/19 files (0 warnings in 8/19 files), every warning verified and justified above.
