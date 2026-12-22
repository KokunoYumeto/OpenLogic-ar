# المنطق المفتوح بالعربية التراثية والكتب الدراسية السبعة / Open Logic in Classical Arabic and Seven Textbooks

النص الكامل والكتب الدراسية السبعة بالعربية التراثية، مبنيّة من المراجعة [`6efcede`](https://github.com/KokunoYumeto/OpenLogic-ar/tree/6efcede4744bccf568750f30e1971a4af4f6a5f8) على الفرع `ar-classical`، بالترميز الرياضي العربي الشرقي من اليمين إلى اليسار (بخط XITS Math والترميز التراثي). والطبعة بالفصحى المعاصرة على الفرع `main` من المستودع نفسه، وآخر إصدار لها [`v2026-12-21.5`](https://github.com/KokunoYumeto/OpenLogic-ar/releases/tag/v2026-12-21.5).

The complete text and all seven Open Logic textbooks in Classical Arabic, built from revision [`6efcede`](https://github.com/KokunoYumeto/OpenLogic-ar/tree/6efcede4744bccf568750f30e1971a4af4f6a5f8) of the `ar-classical` branch, with right-to-left Eastern Arabic mathematical notation. The Modern Standard Arabic edition is on `main` of the same repository; its latest release is [`v2026-12-21.5`](https://github.com/KokunoYumeto/OpenLogic-ar/releases/tag/v2026-12-21.5).

- النص الكامل / Complete text: `open-logic-complete-ar-classical.pdf`
- *المجموعات، المنطق، الحساب* (*Sets, Logic, Computation*): `slc-screen-ar-classical.pdf`, `slc-print-ar-classical.pdf`, `slc-print-cover-ar-classical.pdf`
- *عدم الاكتمال وقابلية الحساب* (*Incompleteness and Computability*): `ic-screen-ar-classical.pdf`, `ic-print-ar-classical.pdf`, `ic-print-cover-ar-classical.pdf`
- *الصناديق والماسات* (*Boxes and Diamonds*): `bd-screen-ar-classical.pdf`, `bd-print-ar-classical.pdf`, `bd-print-cover-ar-classical.pdf`
- *نظرية المجموعات* (*Set Theory: An Open Introduction*): `settheory-screen-ar-classical.pdf`, `settheory-print-ar-classical.pdf`, `settheory-print-cover-ar-classical.pdf`
- *المنطق المتوسط* (*Intermediate Logic*): `il-screen-ar-classical.pdf`, `il-print-ar-classical.pdf`, `il-print-cover-ar-classical.pdf`
- *ماذا لو؟* (*What If?*): `wi-screen-ar-classical.pdf`, `wi-print-ar-classical.pdf`, `wi-print-cover-ar-classical.pdf`
- *المتتاليات، البراهين، الأنماط* (*Sequents, Proofs, Types*): `spt-screen-ar-classical.pdf`, `spt-print-ar-classical.pdf`, `spt-print-cover-ar-classical.pdf`

## الجديد منذ الإصدار السابق / Changes since `ar-classical-v2026-12-21.1`

- أُضيف ضبط الهوامش إلى `open-logic-config.sty` لتصغير الصيغ المعروضة والجداول والاشتقاقات والجداول الدلالية وأشجار البرهان وعناوين الويب الزائدة عن عرض السطر في الكتب الدراسية السبعة كلها والنص الكامل، مع الحفاظ على اتجاه الترميز الرياضي العربي الشرقي (`OLC-RTL-OWNERSHIP=PASS`).
- نُقلت قواعد منع تداخل صور السير ومنع العناوين المنفردة وإصلاحات الإشارات المرجعية في ملف PDF (بما فيها `Vα` و`Z⁻` و`ZF⁻`) إلى `open-logic-config.sty` لتشمل الكتب السبعة كلها.
- أُصلح استدعاء ملخصات الفصول (`\OLClassicalASCIIChapter`) بعد أن كانت الأرقام العربية الشرقية في `\thechapter` تمنع العثور على ملفات `include/summary-<n>.tex`، فاستُعيدت 37 ملخص فصل مترجمًا في *المجموعات، المنطق، الحساب* (12/12)، و*عدم الاكتمال وقابلية الحساب* (11/11)، و*المنطق المتوسط* (16/16).
- أُصلح `latexmkrc` لتحويل أرقام الصفحات الشرقية في ملف `.glo` إلى أرقام ASCII قبل تمريرها إلى `makeindex`، وعُنون مسرد المصطلحات بـ «مسرد المصطلحات»، فاستُعيد المسرد الكامل (79 مدخلًا) في *المجموعات، المنطق، الحساب* (مع تثبيت رابط «ملاحق» في الفهرس على صفحة القسم نفسها).
- عُرِّبت كلمة البداية على سهم الحالة الابتدائية في مخططات آلات تورنغ (`بداية` بدل `start`)، وأُضيف إعداد `rangetopair=false` وتعيين عدّادات `paragraph`/`subparagraph` في الملاحق إلى `open-logic-locale.sty`، وأُدرجت الكتب الدراسية السبعة كلها في `Makefile`.

- Added margin fitting to `open-logic-config.sty` so oversized displays, tables, derivations, tableaux, proof trees, and URLs scale to the text width across all seven textbooks and the complete text while preserving the right-to-left Eastern Arabic mathematical notation contract (`OLC-RTL-OWNERSHIP=PASS`).
- Extended biography portrait clearance (`\OLP@wfclear`), stranded-heading prevention (`\Needspace`), and Classical Arabic PDF bookmark fixes (including `Vα`, `Z⁻`, `ZF⁻`) from `open-logic-complete.tex` into `open-logic-config.sty` for all seven textbooks (0 portrait overlaps).
- Fixed chapter-summary inclusion via `\OLClassicalASCIIChapter` (Eastern Arabic digits in `\thechapter` had caused `\IfFileExists{include/summary-\thechapter}` to skip numbered summary files), restoring 37 translated chapter summaries across *Sets, Logic, Computation* (12/12), *Incompleteness and Computability* (11/11), and *Intermediate Logic* (16/16).
- Fixed `latexmkrc` to normalize Eastern Arabic page digits in `.glo` for `makeindex` and titled the glossary «مسرد المصطلحات», restoring the full 79-entry glossary in *Sets, Logic, Computation* (and anchoring the «ملاحق» TOC entry on its part page).
- Localized the Turing-machine state-diagram start label (`بداية` instead of `start`), added `rangetopair=false` and appendix `paragraph`/`subparagraph` countertypes in `open-logic-locale.sty`, and listed all seven textbooks in `Makefile`.

## الاعتمادات والرخص / Credits and licences

ألّف المساهمون في مشروع المنطق المفتوح النصَّ الإنجليزي. والترجمة والمراجعة والتنضيد من عمل الذكاء الاصطناعي، ولم يراجعها أي إنسان: الفصول كما في `README.md` للفرع `ar-classical`؛ وترجم النصوص الخاصة بالكتب الدراسية السبعة (55 ملفًا) وأعدّها وبنى هذا الإصدار وفحصه Gemini 4 Neon (Google, effort extra high).

The Open Logic Project contributors wrote the English text. Translation, revision, and typesetting are AI-produced and have not been reviewed by a human: chapter credits are listed in `README.md` of the `ar-classical` branch; the own texts of all seven textbooks (55 files), textbook generation, build, and release verification were carried out by Gemini 4 Neon (Google) at extra high effort.

يُنشر هذا النص بموجب [رخصة المشاع الإبداعي: نَسْبُ المُصنَّف 4.0 الدولية](https://creativecommons.org/licenses/by/4.0/deed.ar). وللصور شروطها الخاصة، وهي مذكورة في قسم مصادر الصور في آخر الكتاب. وخطّا Scheherazade وXITS Math منشوران بموجب SIL Open Font License.
