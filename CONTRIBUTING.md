# المساهمة في الطبعة العربية / Contributing to Modern Standard Arabic

يضمّ فرع `main` الطبعة العربية الفصحى المعاصرة، وللطبعة العربية التراثية فرع مستقلّ اسمه `ar-classical`. في النسختين المعياريتين نصّ واحد، وتُكتب الأرقام في الصيغ الرياضية بالترميز الدولي (0–9) أو بترميز المشرق (٠–٩). توافق الوحدات الـ722 جميعها النص الإنجليزي المعتمد في المراجعة `a699128f`، وترد التصحيحات المقترحة التي أبقيناها ريثما ينتهي النظر فيها في ملفّ `PROPOSED_CORRECTIONS_CARRIED.tsv`.

ألّف المساهمون في مشروع المنطق المفتوح النص الإنجليزي، وترجمه إلى العربية الفصحى المعاصرة GPT-5.6 Sol in OpenAI Codex at reasoning effort ultra. ووثّق GPT-6 Sol in OpenAI Codex at reasoning effort ultra اختيارات الترجمة وفهرسها وأتمّ كتاب EPUB السابق. وأعاد GPT-6.1 Sol in OpenAI Codex at reasoning effort ultra مقابلة النصين، وصحّح موضعين في قواعد المكمّمات، وأعاد بناء النسختين المعياريتين، وتحقّق من التصحيحين في كتب EPUB. وترجم GPT-6 Astra (ChatGPT Pro mode) تغييرات النص الإنجليزي في نوفمبر 2026، ثم أعدّ الانتقال إلى البنية الجديدة ووثّقها. وتولّى Claude Opus 5.5 (Anthropic) at effort max دمج تحديث نوفمبر وبناء النسختين والتحقّق منهما. وأعدّ Gemini 4 Neon (Google) at extra high effort التحديث الأوّلي إلى a699128f وإصلاحات التنضيد بنظام LuaLaTeX وأدوات إعداد حزمة الإصدار. وقابل GPT-6 Astra (ChatGPT Pro mode) الترجمة بالنص الإنجليزي المعتمد، وأعاد المواضع التي خالفته إلى ما يوافقه، وأعدّ هذا الإصدار. هذه ترجمة بالذكاء الاصطناعي، ولا ندّعي أنّها خضعت لمراجعة بشرية مستقلّة أو لمراجعة مستقلّة من ناطق بالعربية لغةً أمًّا.

## البناء والتصحيح

استخدم المراجعة `a699128f` من مشروع OpenLogic وضع هذا المستودع في `OpenLogic/locale/ar`. شغّل الأوامر الثلاثة الأولى من ذلك المجلّد لبناء نسختي القراءة ونسخة التنقيح. وتبيّن الأوامر الباقية كيفية بناء فصل المجموعات وقسمه الأوّل على حدة. للتصحيح أرسل طلب دمج يعدّل الملف المعنيّ في `content/`. ولتعديل مصطلح راجع `TERMS.tsv` ثم افتح مسألة توضح فيها المصطلح والترجمة المقترحة.

```sh
latexmk open-logic-complete
latexmk open-logic-complete-machrek
latexmk open-logic-debug
cd content/sets-functions-relations/sets
latexmk -lualatex sets
latexmk -lualatex basics
```

## Modern Standard Arabic

The `main` branch holds the Modern Standard Arabic edition. The Classical Arabic edition has its own branch, `ar-classical`. Both Modern Standard readers contain the same text. The international reader uses 0–9 in mathematical formulas and the Machrek reader uses ٠–٩. All 722 units follow the accepted English text at `a699128f`. See `PROPOSED_CORRECTIONS_CARRIED.tsv` for the proposed corrections retained during upstream review.

Check out upstream OpenLogic at `a699128f` and place this repository in `OpenLogic/locale/ar`. Use TeX Live with LuaLaTeX, BibTeX and latexmk, and Python 3.11 or later for the coverage check. Keep the supplied fonts in `fonts/`. Run the first three commands in `locale/ar` for the two readers and the diagnostic PDF. The remaining commands illustrate separate chapter and section builds.

```sh
latexmk open-logic-complete
latexmk open-logic-complete-machrek
latexmk open-logic-debug
cd content/sets-functions-relations/sets
latexmk -lualatex sets
latexmk -lualatex basics
```

Use the corresponding filename for any part, chapter, or standalone section. The files in `include/` are templates loaded by content files.

Send a pull request changing a file under `content/`. For a terminology correction, consult `TERMS.tsv`, identify the token and its `set_in` location, and open an issue saying “term X should be translated as Y”. `STATUS.tsv` records the source revision and hashes.

The Open Logic Project contributors wrote the English text. GPT-5.6 Sol in OpenAI Codex at reasoning effort ultra translated the original text into Modern Standard Arabic. GPT-6 Sol in OpenAI Codex at reasoning effort ultra documented translation choices, indexed them and completed the earlier EPUB. GPT-6.1 Sol in OpenAI Codex at reasoning effort ultra compared the texts again, corrected two passages on quantifier rules, rebuilt both standard Arabic readers and checked the corresponding EPUB corrections. GPT-6 Astra (ChatGPT Pro mode) translated the November 2026 English changes and later prepared the layout migration and documentation. Claude Opus 5.5 (Anthropic) at effort max integrated, built and checked the November update. Gemini 4 Neon (Google) at extra high effort prepared the initial update to a699128f, LuaLaTeX typesetting fixes and packaging tools. GPT-6 Astra (ChatGPT Pro mode) checked the translation against the accepted English text, restored divergent passages and prepared this release. This is an AI translation. No independent human or native-speaker review is claimed.

## ملفات الناتج / Output filenames (26.12)

- `open-logic-complete-ar.pdf`
- `open-logic-debug-ar.pdf`
- `open-logic-complete-machrek-ar.pdf`

The root `latexmkrc` adds `-ar` to the output filenames shown above. The diagnostic PDF is for local checks.
