Classical Arabic (`ar-classical`, Eastern Arabic RTL mathematical notation, LuaLaTeX) complete text and all seven Open Logic textbooks built from `OpenLogic-ar@ar-classical` (`71823a43604f`) on upstream `OpenLogicProject/OpenLogic@cdce7d3d` (`2026-12-22`).

### Changes since `ar-classical-v2026-12-21.2`
- **Upstream `cdce7d3d` alignment (`follow.py`):** Renamed `open-logic-rtl.tex` -> `open-logic-fonts.sty` (`#489`), updated `\olacknowledgements` with NSERC, applied `#488` Arabic bibliography words, `#490` `permutations.tex` label fix, `#491` `\printtoken` heading (`first-incompleteness.tex`), and language-scoped `\bibrtlmark` so author-year parentheses stay at the year in Arabic while English bibliography entries remain unflipped.
- **Biconditional (`iff`) audit & tightenings:** Audited all 96 files / 193 entries in `term_scan/ar-classical_iff.tsv` (`178/193` already exact Classical biconditionals/definitional glosses) and tightened 15 one-way/softened renderings across 13 files while preserving Classical register.
- **Textbook imprint revision (`olprevision.tex`), Table 6.1 RTL parens, paragraph parity, & README:** Set `olprevision.tex` to `cdce7d3d1 (2026-12-22)` beside all 7 textbook drivers plus fallback, fixed `main-operator.tex` (L86–88), joined 25 split-paragraph blank lines across 17 files (`0` remaining splits/looks), and updated `README.md` download links.

All 29 assets verified before and after upload (`0` TeX errors, `0` undefined refs, commit SHA on every imprint, `0` `unknown (` imprints, covers `OK`, per-PDF `photocheck` & `linkcheck` clean, anonymous SHA-256 readback `29/29`).

Supersedes `ar-classical-v2026-12-21.2`. AI-translated edition (see `README.md` for full model provenance); no independent human linguistic review is claimed.
