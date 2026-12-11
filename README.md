# Open Logic — العربية التراثية

<!-- olp-release:begin -->
## الإصدار الحالي / Current release: [`ar-classical-olp-0722-a699128f-20261211`](https://github.com/KokunoYumeto/OpenLogic-ar/releases/tag/ar-classical-olp-0722-a699128f-20261211)

- `00-open-logic-ar-classical-a699128f.pdf` — القارئ الكامل بالصياغة العربية التراثية والترميز الشرقي / complete Classical Arabic reader, Eastern Arabic RTL notation (`latexmk open-logic-complete` → `open-logic-complete-ar-classical.pdf`)
- `01-open-logic-ar-classical-source-a699128f.zip` — حزمة المصادر الكاملة لهذا الإصدار (`OpenLogic/locale/ar-classical` على الفرع `ar-classical`) / this release's complete editable source repository (`OpenLogic/locale/ar-classical` layout on branch `ar-classical`)
- `SHA256SUMS.txt` — قيم SHA-256 / SHA-256 checksums

تبقى ملفات الإصدار السابق [`ar-openlogic-epubs-classical-20261201`](https://github.com/KokunoYumeto/OpenLogic-ar/releases/tag/ar-openlogic-epubs-classical-20261201)، بما فيها كتاب EPUB التراثي (722 وحدة على نص 1 ديسمبر / `2e19d095`)، متاحةً في ذلك الإصدار. The files of the earlier release [`ar-openlogic-epubs-classical-20261201`](https://github.com/KokunoYumeto/OpenLogic-ar/releases/tag/ar-openlogic-epubs-classical-20261201), including the Classical Arabic EPUB (722 units, 1 Dec 2026 / `2e19d095` text), remain available in that release.
<!-- olp-release:end -->


## الإعداد والبناء والتصحيح

هذه النسخة العربية التراثية من مشروع المنطق المفتوح (Open Logic Project) مترجمة بالذكاء الاصطناعي من النص الإنجليزي المعتمد عند المراجعة `a699128f` (`722/722` وحدة)؛ لا يُدَّعى إخضاع هذه النسخة لمراجعة بشرية مستقلة أو مراجعة من ناطق أصلي. تحمل هذه النسخة 603 تصحيحات مقترحة على النص الإنجليزي لا تزال قيد المراجعة في الأصل، وهي مُدرجة في `PROPOSED_CORRECTIONS_CARRIED.tsv`.

استنسخ هذا المستودع في `locale/ar-classical` داخل `OpenLogic`. تُنشئ الأوامر الآتية النص التام ونسخة التنقيح وفصلًا مفردًا. ولتصحيح ملفات `content/` أرسل طلب دمج. وراجع `TERMS.tsv` في المصطلحات، أو افتح مسألة بعنوان «ينبغي أن يُترجم المصطلح X بلفظ Y».

```sh
latexmk open-logic-complete
latexmk open-logic-debug
cd content/sets-functions-relations/sets
latexmk -lualatex sets
latexmk -lualatex basics
```


# Open Logic — Classical Arabic

Clone upstream OpenLogic, then clone this repository as `OpenLogic/locale/ar-classical`. Start the following commands in `locale/ar-classical`. The root `latexmkrc` selects `lualatex`; a command started in a content subdirectory names its engine explicitly. Install TeX Live with the packages and fonts in `BUILD.md`.

```sh
latexmk open-logic-complete
latexmk open-logic-debug
cd content/sets-functions-relations/sets
latexmk -lualatex sets
latexmk -lualatex basics
```

Use the corresponding filename for any part, chapter, or standalone section. The files in `include/` are templates loaded by content files.

Send a pull request changing a file under `content/`. For a terminology correction, consult `TERMS.tsv`, identify the token and its `set_in` location, and open an issue saying “term X should be translated as Y”. `STATUS.tsv` records the source revision and hashes. This release is synchronized to the accepted upstream English baseline `a699128f` (`722/722` units). This edition carries 603 proposed corrections to the English text that are still pending upstream review, listed in `PROPOSED_CORRECTIONS_CARRIED.tsv`.

The original credits and licenses remain in this repository. This Classical Arabic edition is AI-translated by GPT-5.6 Sol, GPT-6 Sol, and GPT-6 Astra (OpenAI Codex), at reasoning effort ultra, from the upstream Open Logic Project English text, synchronized to commit `a699128f`; layout migration and documentation by GPT-6 Astra (ChatGPT Pro mode); `a699128f` synchronization, LuaLaTeX RTL typography fixes, audit, and release packaging by Gemini 4 Neon (Google) at extra high effort; coordination and review by Claude Opus 5.5 (Anthropic) at effort max. No independent human or native-speaker review is claimed.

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
