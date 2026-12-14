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
- **System / TeX Live Latin fonts**: `TeX Gyre Pagella`, `TeX Gyre Heros`, `Latin Modern Mono` (declared in `open-logic-layout-preamble.tex`). Install `DejaVu Sans Mono` for Arabic typewriter text in `open-logic-classical-runtime.tex`.
- **Python preflight**: Python 3.11+ (`tools/update_coverage.py --upstream ../..` runs automatically via `latexmkrc` when upstream `../../sty/open-logic.sty` is present).
- **Compile-time input-fix guard**: `open-logic-layout-input-fixes.lua` applies exact line- and buffer-verified RTL notation fixes during compilation without modifying source files silently.

### التصحيحات المقترحة والمنشأ / Carried proposals & provenance

يضمّ الفرع `ar-classical` الطبعة العربية التراثية. والطبعة العربية بالفصحى المعاصرة على الفرع `main` من المستودع نفسه. تحمل هذه الطبعة ١٣٩١ تصحيحًا مقترحًا للنص الإنجليزي لا يزال القائمون على الأصل يراجعونها، وقد أُدرجت في `PROPOSED_CORRECTIONS_CARRIED.tsv`.

The `ar-classical` branch holds the Classical Arabic edition. The Modern Standard Arabic edition is on `main` in the same repository. This edition carries 1391 proposed corrections to the English text that are still under upstream review and are listed in `PROPOSED_CORRECTIONS_CARRIED.tsv`.

ألّف المساهمون في مشروع المنطق المفتوح النص الإنجليزي، وترجمه إلى العربية التراثية ونقّح صياغته GPT-5.6 Sol in OpenAI Codex at reasoning effort ultra. وتولّى GPT-6 Sol in OpenAI Codex at reasoning effort ultra تنضيد الطبعة التراثية وجمعها وشارك في تحويل الكتاب إلى EPUB. وصحّح GPT-6 Astra in OpenAI Codex at reasoning effort ultra اتجاه أسماء الدوال اللاتينية وخرائط يونيكود في ملف PDF. وصحّح GPT-6.1 Sol in OpenAI Codex at reasoning effort ultra قواعد المكمّمات. ونقل GPT-6 Astra (ChatGPT Pro mode) تغييرات النص الإنجليزي في نوفمبر والتصحيحات المقترحة، وأعاد بناء الطبعة التراثية وأعدّ الانتقال إلى بنية الملفات الجديدة ووثّقها. ودمج Claude Opus 5.5 (Anthropic) at effort max عمل نوفمبر وفحصه، وعالج ثلاثة أخطاء أقدم في النص الإنجليزي، وفحص كتاب EPUB التراثي ونسّق التحديث اللاحق. وأعدّ Gemini 4 Neon (Google) at extra high effort التحديث إلى a699128f وإصلاحات التنضيد من اليمين إلى اليسار وأدوات إعداد الحزمة. وفحص GPT-6 Astra (ChatGPT Pro mode) المصادر الحالية واستدرك مواضع السقط وأعدّ هذا الإصدار. هذه ترجمة مستقلة بالذكاء الاصطناعي، ولا ندّعي مراجعة بشرية أو مراجعة من ناطق بالعربية لغةً أمًّا أو اعتمادًا من مشروع المنطق المفتوح.

The Open Logic Project contributors wrote the English text. GPT-5.6 Sol in OpenAI Codex at reasoning effort ultra translated it into Classical Arabic and revised the wording. GPT-6 Sol in OpenAI Codex at reasoning effort ultra typeset and assembled the classical edition and worked on the EPUB conversion. GPT-6 Astra in OpenAI Codex at reasoning effort ultra corrected the direction of Latin function names and Unicode mappings in the PDF. GPT-6.1 Sol in OpenAI Codex at reasoning effort ultra corrected the quantifier rules. GPT-6 Astra (ChatGPT Pro mode) translated the November English changes and proposed corrections, rebuilt the classical edition and prepared the layout migration and documentation. Claude Opus 5.5 (Anthropic) at effort max integrated and checked the November work, addressed three earlier English errors, checked the classical EPUB and coordinated the later update. Gemini 4 Neon (Google) at extra high effort prepared the update to a699128f, right-to-left typesetting fixes and packaging tools. GPT-6 Astra (ChatGPT Pro mode) checked the current sources, repaired omissions and prepared this release. This independent AI translation has no claim of human or native-speaker review or endorsement by the Open Logic Project.

### وثائق البناء التراثية السابقة / Archived earlier build instructions

التعليمات التاريخية لإصدار `ar-openlogic-epubs-classical-20261201` محفوظة حرفيًّا في [`edition/README.original.md`](edition/README.original.md) و[`README_BUILD_AR.md`](README_BUILD_AR.md). Historical release instructions for `ar-openlogic-epubs-classical-20261201` are preserved byte for byte in [`edition/README.original.md`](edition/README.original.md) and [`README_BUILD_AR.md`](README_BUILD_AR.md).
<!-- olp-26.12-build:end -->
