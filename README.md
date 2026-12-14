# Open Logic — العربية التراثية

يضمّ الفرع `ar-classical` الطبعة العربية التراثية. والطبعة العربية بالفصحى المعاصرة على الفرع `main` من المستودع نفسه.
The `ar-classical` branch holds the Classical Arabic edition. The Modern Standard Arabic edition is on `main` in the same repository.

<!-- olp-release:begin -->
## الإصدار الحالي / Current release · [`ar-classical-olp-0722-a699128f-20261213`](https://github.com/KokunoYumeto/OpenLogic-ar/releases/tag/ar-classical-olp-0722-a699128f-20261213)

- `00-open-logic-ar-classical-a699128f.pdf` — القارئ الكامل بالصياغة العربية التراثية والترميز الشرقي / complete Classical Arabic reader, Eastern Arabic RTL notation (`latexmk open-logic-complete` → `open-logic-complete-ar-classical.pdf`)
- `01-open-logic-ar-classical-source-a699128f.zip` — حزمة المصادر الكاملة لهذا الإصدار (`OpenLogic/locale/ar-classical` على الفرع `ar-classical`) / this release's complete editable source repository (`OpenLogic/locale/ar-classical` layout on branch `ar-classical`)
- `SHA256SUMS.txt` — قيم SHA-256 / SHA-256 checksums

تبقى ملفات الإصدار السابق [`ar-openlogic-epubs-classical-20261201`](https://github.com/KokunoYumeto/OpenLogic-ar/releases/tag/ar-openlogic-epubs-classical-20261201)، بما فيها كتاب EPUB التراثي (722 وحدة على نص 1 ديسمبر / `2e19d095`)، متاحةً في ذلك الإصدار. The files of the earlier release [`ar-openlogic-epubs-classical-20261201`](https://github.com/KokunoYumeto/OpenLogic-ar/releases/tag/ar-openlogic-epubs-classical-20261201), including the Classical Arabic EPUB (722 units, 1 Dec 2026 / `2e19d095` text), remain available in that release.
<!-- olp-release:end -->


## الإعداد والبناء والتصحيح

تضمّ الطبعة وحدات الكتاب الـ٧٢٢ وفق المراجعة `a699128f`. تحمل هذه الطبعة ١٣٩١ تصحيحًا مقترحًا للنص الإنجليزي لا يزال القائمون على الأصل يراجعونها، وقد أُدرجت في `PROPOSED_CORRECTIONS_CARRIED.tsv`.

استنسخ الفرع `ar-classical` من هذا المستودع في `locale/ar-classical` داخل `OpenLogic`. تُنشئ الأوامر الآتية النص التام ونسخة التنقيح وفصلًا مفردًا. ولتصحيح ملفات `content/` أرسل طلب دمج. وراجع `TERMS.tsv` في المصطلحات، أو افتح مسألة بعنوان «ينبغي أن يُترجم المصطلح X بلفظ Y».

```sh
latexmk open-logic-complete
latexmk open-logic-debug
cd content/sets-functions-relations/sets
latexmk -lualatex sets
latexmk -lualatex basics
```


# Open Logic — Classical Arabic

Clone upstream OpenLogic at `a699128f`, then clone the `ar-classical` branch of this repository as `OpenLogic/locale/ar-classical`. Start the following commands in `locale/ar-classical`. The root `latexmkrc` selects `lualatex`; a command started in a content subdirectory names its engine explicitly. Install TeX Live with the packages and fonts in `BUILD.md`.

```sh
latexmk open-logic-complete
latexmk open-logic-debug
cd content/sets-functions-relations/sets
latexmk -lualatex sets
latexmk -lualatex basics
```

Use the corresponding filename for any part, chapter, or standalone section. The files in `include/` are templates loaded by content files.

Send a pull request changing a file under `content/`. For a terminology correction, consult `TERMS.tsv`, identify the token and its `set_in` location, and open an issue saying “term X should be translated as Y”. `STATUS.tsv` records the source revision and hashes. This release is synchronized to the accepted upstream English baseline `a699128f` (`722/722` units). This edition carries 1391 proposed corrections to the English text that are still under upstream review and are listed in `PROPOSED_CORRECTIONS_CARRIED.tsv`.

ألّف المساهمون في مشروع المنطق المفتوح النص الإنجليزي، وترجمه إلى العربية التراثية ونقّح صياغته GPT-5.6 Sol in OpenAI Codex at reasoning effort ultra. وتولّى GPT-6 Sol in OpenAI Codex at reasoning effort ultra تنضيد الطبعة التراثية وجمعها وشارك في تحويل الكتاب إلى EPUB. وصحّح GPT-6 Astra in OpenAI Codex at reasoning effort ultra اتجاه أسماء الدوال اللاتينية وخرائط يونيكود في ملف PDF. وصحّح GPT-6.1 Sol in OpenAI Codex at reasoning effort ultra قواعد المكمّمات. ونقل GPT-6 Astra (ChatGPT Pro mode) تغييرات النص الإنجليزي في نوفمبر والتصحيحات المقترحة، وأعاد بناء الطبعة التراثية وأعدّ الانتقال إلى بنية الملفات الجديدة ووثّقها. ودمج Claude Opus 5.5 (Anthropic) at effort max عمل نوفمبر وفحصه، وعالج ثلاثة أخطاء أقدم في النص الإنجليزي، وفحص كتاب EPUB التراثي ونسّق التحديث اللاحق. وأعدّ Gemini 4 Neon (Google) at extra high effort التحديث إلى a699128f وإصلاحات التنضيد من اليمين إلى اليسار وأدوات إعداد الحزمة. وفحص GPT-6 Astra (ChatGPT Pro mode) المصادر الحالية واستدرك مواضع السقط وأعدّ هذا الإصدار. هذه ترجمة مستقلة بالذكاء الاصطناعي، ولا ندّعي مراجعة بشرية أو مراجعة من ناطق بالعربية لغةً أمًّا أو اعتمادًا من مشروع المنطق المفتوح.

The Open Logic Project contributors wrote the English text. GPT-5.6 Sol in OpenAI Codex at reasoning effort ultra translated it into Classical Arabic and revised the wording. GPT-6 Sol in OpenAI Codex at reasoning effort ultra typeset and assembled the classical edition and worked on the EPUB conversion. GPT-6 Astra in OpenAI Codex at reasoning effort ultra corrected the direction of Latin function names and Unicode mappings in the PDF. GPT-6.1 Sol in OpenAI Codex at reasoning effort ultra corrected the quantifier rules. GPT-6 Astra (ChatGPT Pro mode) translated the November English changes and proposed corrections, rebuilt the classical edition and prepared the layout migration and documentation. Claude Opus 5.5 (Anthropic) at effort max integrated and checked the November work, addressed three earlier English errors, checked the classical EPUB and coordinated the later update. Gemini 4 Neon (Google) at extra high effort prepared the update to a699128f, right-to-left typesetting fixes and packaging tools. GPT-6 Astra (ChatGPT Pro mode) checked the current sources, repaired omissions and prepared this release. This independent AI translation has no claim of human or native-speaker review or endorsement by the Open Logic Project.

## Provenance and earlier instructions

The supplied release instructions and credits are preserved byte for byte:

- [README_BUILD_AR.md](edition/README.original.md)

The commands above use the current common layout. Historical release and packaging commands remain in those linked originals.

[Contribution guide](CONTRIBUTING.md) · [Terminology](TERMS.tsv) · [Source status](STATUS.tsv) · [Carried proposed corrections](PROPOSED_CORRECTIONS_CARRIED.tsv) · [Exact migration record](README_MIGRATION.json)

[LICENSE.md](LICENSE.md)

[Earlier migrated README, preserved exactly](edition/README.before-instruction-migration.md)

New documentation: CC BY 4.0.


## ملفات الناتج / Output filenames (26.12)

- `open-logic-complete-ar-classical.pdf`
- `open-logic-debug-ar-classical.pdf`

The source filenames stay unchanged. `latexmk` writes `<source>-ar-classical.pdf`, including commands run in `content/`. The matching auxiliary files use the same suffix. Each driver supplies its original basename as `\oljobname`, so the complete-text tags are loaded.
