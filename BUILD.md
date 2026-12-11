# Open Logic — العربية التراثية / Classical Arabic: البناء / Build

<!-- olp-26.12-build:begin -->
## Open Logic 26.12 (`a699128f`) — البناء / Build

ضع هذا المستودع (الفرع `ar-classical` من [`KokunoYumeto/OpenLogic-ar`](https://github.com/KokunoYumeto/OpenLogic-ar)) في المسار `locale/ar-classical` داخل مستودع OpenLogic الإنجليزي عند المراجعة `a699128f`، ثم نفّذ الأوامر الآتية من داخل `locale/ar-classical`:

Clone upstream OpenLogic at commit `a699128f`, then clone branch `ar-classical` of [`KokunoYumeto/OpenLogic-ar`](https://github.com/KokunoYumeto/OpenLogic-ar) as `OpenLogic/locale/ar-classical` and run the following commands from `locale/ar-classical`:

```sh
git clone --branch ar-classical https://github.com/KokunoYumeto/OpenLogic-ar.git locale/ar-classical
cd locale/ar-classical
latexmk open-logic-complete          # open-logic-complete-ar-classical.pdf (00-open-logic-ar-classical-a699128f.pdf)
latexmk open-logic-debug             # open-logic-debug-ar-classical.pdf
cd content/sets-functions-relations/sets
latexmk -lualatex sets               # sets-ar-classical.pdf
latexmk -lualatex basics             # basics-ar-classical.pdf
```

### المتطلبات والخطوط / Engine, packages, and fonts

- **Engine**: **LuaLaTeX** (`$pdf_mode = 4` in `latexmkrc`; pass `-lualatex` explicitly when invoking `latexmk` inside `content/` subdirectories).
- **TeX Live packages**: `memoir`, `subfiles`, `babel` (`provide=*,bidi=basic`), `fontspec`, `fixtounicode`, `amsmath`, `amssymb`, `mathtools`, `ntheorem`, `thmtools`, `cleveref`, `hyperref`, `natbib`, `tikz`, `forest`, `bussproofs`, `prooftrees`, `newtx`, `cmbright`, `gitinfo2`, `needspace`, `xparse`, `etoolbox`.
- **Bundled fonts (SIL Open Font License 1.1)**:
  - `fonts/scheherazade-2.100/` (`Scheherazade-Regular.ttf`, `Scheherazade-Bold.ttf`, `OFL.txt`)
  - `fonts/vendor/xits-1.302/` (`XITSMath-Regular.otf`, `OFL.txt`)
- **System / TeX Live Latin fonts**: `TeX Gyre Pagella`, `TeX Gyre Heros`, `Latin Modern Mono` (declared in `open-logic-layout-preamble.tex`).
- **Python preflight**: Python 3.11+ (`tools/update_coverage.py --upstream ../..` runs automatically via `latexmkrc` when upstream `../../sty/open-logic.sty` is present).
- **Compile-time input-fix guard**: `open-logic-layout-input-fixes.lua` applies exact line- and buffer-verified RTL notation fixes during compilation without modifying source files silently.

### التصحيحات المقترحة والمنشأ / Carried proposals & provenance

تحمل هذه النسخة 603 تصحيحات مقترحة على النص الإنجليزي لا تزال قيد المراجعة في الأصل، وهي مُدرجة في `PROPOSED_CORRECTIONS_CARRIED.tsv`. This edition carries 603 proposed corrections to the English text that are still pending upstream review, listed in `PROPOSED_CORRECTIONS_CARRIED.tsv`.

The original credits and licenses remain in this repository. This Classical Arabic edition is AI-translated by GPT-5.6 Sol, GPT-6 Sol, and GPT-6 Astra (OpenAI Codex), at reasoning effort ultra, from the upstream Open Logic Project English text, synchronized to commit `a699128f`; layout migration and documentation by GPT-6 Astra (ChatGPT Pro mode); `a699128f` synchronization, LuaLaTeX RTL typography fixes, audit, and release packaging by Gemini 4 Neon (Google) at extra high effort; coordination and review by Claude Opus 5.5 (Anthropic) at effort max. No independent human or native-speaker review is claimed. لا يُدَّعى إخضاع هذه النسخة لمراجعة بشرية مستقلة أو مراجعة من ناطق أصلي.

### وثائق البناء التراثية السابقة / Archived earlier build instructions

التعليمات التاريخية لإصدار `ar-openlogic-epubs-classical-20261201` محفوظة حرفيًّا في [`edition/README.original.md`](edition/README.original.md) و[`README_BUILD_AR.md`](README_BUILD_AR.md). Historical release instructions for `ar-openlogic-epubs-classical-20261201` are preserved byte for byte in [`edition/README.original.md`](edition/README.original.md) and [`README_BUILD_AR.md`](README_BUILD_AR.md).
<!-- olp-26.12-build:end -->
