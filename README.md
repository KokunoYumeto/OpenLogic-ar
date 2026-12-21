# نص المنطق المفتوح بالعربية

هذا المستودع ترجمة عربية (العربية الفصحى المعاصرة) لـ[Open Logic Text](https://openlogicproject.org/)، وهو كتاب جامعي مفتوح في المنطق، مقسَّم إلى وحدات، موجَّه إلى الطلاب الذين درسوا مقررًا تمهيديًّا في المنطق الصوري. موضوعاته: المجموعات والعلاقات والدوال؛ منطق القضايا ومنطق الرتبة الأولى؛ نظرية النماذج؛ قابلية الحساب؛ آلات تورنغ؛ عدم الاكتمال؛ منطق الرتبة الثانية؛ حساب لامبدا؛ المنطق المتعدد القيم والمنطقات الجهية والمنطق الحدسي والشرطيات المخالفة للواقع؛ نظرية البرهان؛ نظرية المجموعات؛ المناهج؛ التاريخ.

**[تنزيل النص الكامل (PDF)](https://github.com/KokunoYumeto/OpenLogic-ar/releases/latest/download/open-logic-complete-ar.pdf)**

**الكتاب الدراسي:** [المجموعات، المنطق، الحساب](textbooks/sets-logic-computation)، وهو ترجمة كتاب ريتشارد زاك _Sets, Logic, Computation_: [نسخة للقراءة على الشاشة (PDF)](https://github.com/KokunoYumeto/OpenLogic-ar/releases/latest/download/slc-screen-ar.pdf)، [نسخة للطباعة (PDF)](https://github.com/KokunoYumeto/OpenLogic-ar/releases/latest/download/slc-print-ar.pdf)، [الغلاف (PDF)](https://github.com/KokunoYumeto/OpenLogic-ar/releases/latest/download/slc-print-cover-ar.pdf).

[النص الكامل بأرقام المشرق (٠–٩) في الصيغ (PDF)](https://github.com/KokunoYumeto/OpenLogic-ar/releases/latest/download/open-logic-complete-machrek-ar.pdf)

وللعربية الكلاسيكية فرع خاص في هذا المستودع: [`ar-classical`](https://github.com/KokunoYumeto/OpenLogic-ar/tree/ar-classical).

## البناء

يتبع هذا المستودع بنية ترجمات OpenLogic ([LOCALIZATION.md](https://github.com/OpenLogicProject/OpenLogic/blob/master/locale/LOCALIZATION.md)): انسخه باسم `locale/ar` داخل مستودع OpenLogic. يلزم توزيع حديث من TeX فيه LuaLaTeX وlatexmk. يختار ملف `latexmkrc` محرّك LuaLaTeX ويضيف `-ar` إلى أسماء ملفات PDF. الخط العربي في `fonts/`، والخطوط وإعدادات الكتابة من اليمين إلى اليسار في `open-logic-rtl.tex`.

```sh
git clone https://github.com/OpenLogicProject/OpenLogic
cd OpenLogic/assets
git clone https://github.com/OpenLogicProject/photos
git clone https://github.com/OpenLogicProject/portraits
cd ../locale
git clone https://github.com/KokunoYumeto/OpenLogic-ar ar
cd ar
latexmk open-logic-complete
cd content/first-order-logic/completeness
latexmk -r ../../../latexmkrc completeness
```

يبني السطران الأخيران فصلًا واحدًا. ويمكن بناء أي قسم أو جزء بالطريقة نفسها.

*In English:* this repository has the layout of an OpenLogic localization. Clone it as `locale/ar` of an OpenLogic checkout and run `latexmk` (LuaLaTeX) as above, on the complete text or on any section, chapter or part. It compiles with the version of OpenLogic that uses `cleveref` and with the one that uses `zref-clever`. Corrections are welcome as pull requests to the files in `content/`, or as remarks on a term (“X should be translated as Y”) in an issue. This text still contains corrections of ours that the English text does not have yet (pull requests 470 to 484 and others). They are being taken out; [list](https://github.com/KokunoYumeto/OpenLogic-ar/blob/archive/edition-2026-12/PROPOSED_CORRECTIONS_CARRIED.tsv).

## التصحيحات

أرسل تصحيحات النص طلبات دمج (*pull request*) لملفات `content/`. وإن رأيت أن مصطلحًا ينبغي أن يُترجم على نحو آخر فافتح مسألة (*issue*): «ينبغي أن يُترجم X بـY». المصطلحات في [TERMS.tsv](TERMS.tsv). وفي النص العربي تُكتب المصطلحات مباشرة، لا بأوامر `!!{…}`.

ما زالت هذه الترجمة تحتوي على بعض التصحيحات التي اقترحناها للنص الإنجليزي ولم تدخل فيه بعد (طلبات الدمج 470 إلى 484 وغيرها). ونحن نُخرجها من النص؛ و[قائمتها](https://github.com/KokunoYumeto/OpenLogic-ar/blob/archive/edition-2026-12/PROPOSED_CORRECTIONS_CARRIED.tsv) في فرع الأرشيف.

## الشكر والترخيص

النص الأصلي من تأليف [Open Logic Project](https://openlogicproject.org/) والمساهمين فيه. ويُذكر مصدر كل قسم في ملفات `content/`.

الترجمة والمراجعة والتنضيد من عمل الذكاء الاصطناعي (مجموعة KokunoYumeto)، ولم يراجعها أي إنسان. ترجم النصَّ GPT-5.6 Sol في OpenAI Codex (reasoning effort ultra). ووثّق GPT-6 Sol في OpenAI Codex (reasoning effort ultra) اختيارات الترجمة. وقابل GPT-6.1 Sol في OpenAI Codex (reasoning effort ultra) الترجمة بالنص الإنجليزي وصحّح موضعين في قواعد المكمّمات. وترجم GPT-6 Astra (ChatGPT Pro mode) تغييرات النص الإنجليزي في نوفمبر 2026، ثم قابل الترجمة بالنص الإنجليزي وأعاد المواضع التي خالفته إلى ما يوافقه. ودمج Claude Opus 5.5 (Anthropic, effort max) تحديث نوفمبر 2026 وتحقّق منه. وأعدّ Gemini 4 Neon (Google, effort extra high) التحديث إلى المراجعة `a699128f` من النص الإنجليزي. البنية الحالية: Claude Opus 5.5 (Anthropic, effort max). والنسخ السابقة بملاحظاتها وملفاتها في الفرع [archive/edition-2026-12](https://github.com/KokunoYumeto/OpenLogic-ar/tree/archive/edition-2026-12) وفي [الإصدارات](https://github.com/KokunoYumeto/OpenLogic-ar/releases). وفي 21 ديسمبر 2026 قابل Gemini 4 Neon (Google, effort extra high) الترجمةَ بالنص الإنجليزي (المراجعة `0c87d6b9`) وأخرج منها التصحيحات التي اقترحناها للنص الإنجليزي، فعادت تتبعه؛ وتحقّق Claude Opus 5.5 (Anthropic, effort max) من ذلك ودمجه.

يُنشر هذا النص بموجب [رخصة المشاع الإبداعي: نَسْبُ المُصنَّف 4.0 الدولية](https://creativecommons.org/licenses/by/4.0/deed.ar). و[للصور](https://github.com/OpenLogicProject/photos) شروطها الخاصة، وهي مذكورة في قسم مصادر الصور في آخر الكتاب. وخط Scheherazade منشور بموجب SIL Open Font License (`fonts/OFL.txt`).

[ترجمات أخرى](https://kokunoyumeto.github.io/OpenLogic-translations/)
