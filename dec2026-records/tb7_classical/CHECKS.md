# Classical Arabic (`ar-classical`) Seven-Textbook Translation Checks

- **Initial translation:** Gemini 4 Neon (Google) at extra high effort (6 parallel subagents for Blocks 1–11, 2026-12-21T12:18:10Z).
- **DECISIONS_20261221 & CONFIG_LINES repair pass:** Gemini 4 Neon (Google) at extra high effort (2026-12-21T17:10:29Z).
- **Scope:** All 55 files in `mapping.tsv` across all 11 blocks (all 7 Open Logic textbooks: BD, IC, IL, SPT, ST, WI, SLC), all 7 `readme/<BOOK>.md` files, `STRINGS.tsv` (7 books, 14 rows), and `CONFIG_LINES.tsv` (6 book configs, 36 data rows + header).
- **Audit result (2026-12-21T17:10:29Z, after re-applying Blocks 1–11 against updated `structure.py`):**
  - `python -X utf8 -I -B reuse.py T audit` exited `0` with `55 files`, `integrity issues []`, `0` hard errors (`err_ids=[]`), `31` review-warning-only pages, and `24` completely clean pages.
  - Counters: `source_lines=4789`, `decisions=3064`, `span_markers=1292`, `copy=182`, `identical_lines=1953`.
  - Note: supersedes the prior 2026-12-21T12:18:10Z audit record (`decisions=3062`, `span_markers=1290`, `copy=192`, stale `check1/5/9.json` prior to the 14:45 UTC `structure.py` update).
- **Frame words (consistent with `gemini/ar-classical/open-logic-locale.sty` and `content/`):**
  - Summary = `ملخص`
  - Appendices = `ملاحق` (Appendix = `ملحق`)
  - Fig. = `شكل`
  - Glossary = `مسرد المصطلحات`
  - `\chapter{Biographies}`, `\def\figurename{Fig.}`, and `open-logic-about` kept as `COPY` in every `*-main.tex` per `STYLE.txt`.

## Verified Repairs Applied (2026-12-21T17:10:29Z, per `DECISIONS_20261221.md` & `CONFIG_LINES_TASK.txt`)

1. **`\olfileid[ar-classical]` (3/3 occurrences across all 55 files; 0 bare `\olfileid{` remaining):**
   - `IC-ce-theories` L9 (`T/draft1.txt`): `\olfileid[ar-classical]{inc}{cpi}{int}`
   - `IC-g1-halting-problem` L9 (`T/draft1.txt`): `\olfileid[ar-classical]{inc}{cpi}{hal}`
   - `SPT-main` L56 (`T/draft8.txt`): `\olfileid[ar-classical]{pt}{ref}{systems} % set new file id to avoid reference conflicts`
2. **`\setOLPbookversion` first argument translated in all 7 `*-metadata.tex` files (short forms unchanged) + `SLC-metadata` RTL `\rlap` fix:**
   - `BD-metadata` (`T/draft7.txt` L7): `\setOLPbookversion{خريف 2025}{F25}`
   - `IC-metadata` (`T/draft1.txt` L6): `\setOLPbookversion{خريف 2025}{F25}`
   - `IL-metadata` (`T/draft4.txt` L6): `\setOLPbookversion{شتاء 2024}{W24}`
   - `SLC-metadata` (`T/draft8.txt` L6): `\setOLPbookversion{خريف 2025}{F25}`
   - `SPT-metadata` (`T/draft8.txt` L8): `\setOLPbookversion{شتاء 2026$\alpha$}{W26$\alpha$}`
   - `ST-metadata` (`T/draft5.txt` L6): `\setOLPbookversion{خريف 2021}{F21}`
   - `WI-metadata` (`T/draft6.txt` L7): `\setOLPbookversion{خريف 2025}{F25}`
   - `SLC-metadata` (`T/draft8.txt` L3): `\setOLPbooktitle[المجموعات، المنطق،\\ الحساب]{المجموعات، المنطق، الحساب}` (removed `\rlap{،}` which overlaps the preceding Arabic word in RTL; matches `min/ar/textbooks/sets-logic-computation/slc-metadata.tex`).
3. **English-about-English quotes restored verbatim inside `«...»` (`DECISIONS_20261221.md` L19–22):**
   - `IL-preface` (`T/draft4.txt` L179–181): verbatim self-counting English sentence inside `«...»`.
   - `IL-preface` (`T/draft4.txt` L214–215): `«This sentence is` / `not true»`.
   - `IL-tarski-loeb` (`T/draft5.txt` L135, source L136): `«This sentence is false»`.
   - `IL-tarski-loeb` (`T/draft5.txt` L335–336, source L336–337): `«‹The moon is made of green cheese› is true $\Leftrightarrow$ [أو` / `حتى مجرد $\Rightarrow$]  the moon is made of green cheese»`.
4. **`\intertext{...}` verified across all 55 files (2/2 translated, 0 English left, 0 helper errors under updated `structure.py`):**
   - `IC-main` L216: `\intertext{ويضاف إليها جميع الجمل التي صورتها}`
   - `IL-tarski-loeb` L159–160: `\intertext{غير أن \zcref{eqn:t-for-ta} المتقدم إذا أُعمل في~$!L$` / `أعطانا:}`
5. **All 7 `readme/<BOOK>.md` files repaired and verified against `src0c87/.../textbooks/*/README.md`, `repo_lists2.py`, and `make_textbooks.py`:**
   - `readme/SPT.md`: YAML `author:` restricted to `- Open Logic Project` alone and YAML `description:` aligned with English SPT (no author named in YAML); `[ريتشارد زاك](https://richardzach.org/)` retained in the licence paragraph.
   - `readme/BD.md`, `IC.md`, `IL.md`, `SPT.md`, `WI.md`, `SLC.md`: H1 headings set to the short book titles (leaving `ST.md` as `# نظرية المجموعات: مدخل مفتوح` and keeping full title+subtitle in YAML `title:` across all 7), matching English READMEs, `min/ar` SLC, peer language READMEs, and `repo_lists2.py`.
   - `readme/IC.md` L3 & L36: fixed typo `حسابنة التركيب` -> `حوسبة التركيب` (matching `arithmetization-syntax.tex` L8 and `IC-preface`).
6. **`CONFIG_LINES.tsv` created and verified (36 data rows + header = 37 lines):**
   - Covers `bd-config.sty` (5), `ic-config.sty` (3), `il-config.sty` (3), `settheory-config.sty` (4), `spt-config.sty` (16), and `wi-config.sty` (5).
   - Every `english_line` matches `tb7/config_en/<file>` exactly once; applying all 36 replacements leaves `0` untranslated English `\settexttoken` or `\indcase` lines.
   - Uses `gemini/ar-classical/open-logic-config.sty` forms (no `*`, explicit `[...][...]`, `\indcase` lines 80–81 `{$#3$ ذرية: }{$#3 \ident #4$: }` and `{تمرين.}`); documents that `open-logic-config.sty` lines 69–72 redefine `\@printtoken` so `!!a`, `!!A`, and `!!^` print the bare word with no English article.
7. **`STRINGS.tsv` verified:** all 7 books (`BD`, `IC`, `IL`, `SPT`, `ST`, `WI`, `SLC`) present with Classical Arabic `KEYWORDS` and `AICOLOPHON` naming `Gemini 4 Neon (Google) at extra high effort`.

## Justified Review Warnings (31 flagged pages, 0 hard errors)

- **Metadata files (`BD-metadata`, `IC-metadata`, `IL-metadata`, `SPT-metadata`, `ST-metadata`, `WI-metadata`, `SLC-metadata`):** Triggered only by auto-reused English `% Metadata for ...` comments and `COPY` lines (author names, URLs), plus `"` in `G\"odel` -> `غودل` (`IC-metadata` L4) and intentional removal of `\rlap{...}` (`SLC-metadata` L3, RTL overlap fix).
- **TeX accent/diacritic removals (`\"`, `\'`, `\/`, `\,`, `{}` quote spacers):** Removing Latin umlauts/accents (`G\"odel` -> `غودل`, `L\"ob` -> `لوب`, `L\"owenheim` -> `لوفنهايم`, `Schr\"oder` -> `شرودر`, `Poincar\'e` -> `بوانكاريه`, `H\"agg` -> `هاغ`, `na\"ive` -> `ساذج`) and italic corrections `\/` accounts for command-count warnings in `IC-ce-theories`, `IC-g1-halting-problem`, `IC-derivations`, `IC-preface`, `IC-summary-1..6,8`, `IL-preface`, `IL-summary-15,18`, `IL-tarski-loeb`, `ST-main`, `SLC-preface`, `SLC-summary-4,12`.
- **Arabic arity & century/decade idioms:** `1-place`/`2-place` -> `أحادي المحل`/`ثنائي المحل` (`IC-summary-B`, `SLC-summary-6`, matching `first-order-languages.tex`); `1930s`/`1890s`/`20th century` -> `ثلاثينيات القرن العشرين`/`تسعينيات القرن التاسع عشر`/`القرن العشرين` (`IL-preface`, `SLC-preface`, `BD-introduction`).
- **Quoted English titles, English-about-English quotes, & commented-out English blocks:** Preserved original English titles per `STYLE.txt` in `IC-preface` (`Sets, Logic, Computation`, `forall x: Calgary`, `Computability and Incompleteness`, `The Completeness of Classical Propositional and Predicate Logic`), `BD-preface` (`Classical Correspondence Theory for Basic Modal Logic`), and `IL-tarski-loeb` (`Truth and proof`, `The Logic of Provability`); preserved the four English-about-English quotes in `IL-preface` (L179–181, L214–215) and `IL-tarski-loeb` (L135, L335–336) per `DECISIONS_20261221.md`; preserved commented-out `%` blocks in `IL-preface` (L280–296) and `IL-tarski-loeb` (L201–206, L269–304). Zero active unintended English prose words remain.
- **`SLC-glossary` brace count (-37 pairs):** 38 bare grouping braces around token words (`{formula}`, `{sentence}`, `{derivation}`, etc.) removed so Arabic prefixes and letter joining are not broken in LuaTeX, +1 brace pair added around `name={مغاير بالنسبة إلى~$x$},` (L370) for `xkeyval` safety. Added explicit Arabic `plural=` on `subset` (L41) and `variable assignment` (L365) and `sort={مغاير بالنسبة إلى x}` (L371). Note: `\gls{Church-Turing\n Theorem}` (L488–489) is an immutable glossary key matching `\newglossaryentry{Church-Turing Theorem}` (L479).
- **Files with 0 errors and 0 warnings (24 files):** `IC-main`, `IC-summary-7`, `IC-summary-9`, `IC-summary-C`, `IL-main`, `ST-preface`, `WI-main`, `WI-introduction`, `WI-preface`, `WI-paraconsistent-logic`, `BD-main`, `SPT-main`, `SPT-introduction`, `SPT-preface`, `SLC-main`, `SLC-summary-1`, `SLC-summary-2`, `SLC-summary-3`, `SLC-summary-7`, `SLC-summary-8`, `SLC-summary-10`, `SLC-summary-11`, `SLC-summary-14`, `SLC-summary-15`.
