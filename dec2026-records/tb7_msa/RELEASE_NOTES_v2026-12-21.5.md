النص الكامل والكتب الدراسية السبعة بالعربية، مبنيّة من المراجعة [`4be15d7`](https://github.com/KokunoYumeto/OpenLogic-ar/tree/4be15d7aea1a79b2e9fd43ca50ae069e21221d32)، وفق بنية ترجمات OpenLogic (`LOCALIZATION.md`، مراجعة النص الإنجليزي `0c87d6b9`).

- *المجموعات، المنطق، الحساب* (ترجمة *Sets, Logic, Computation* لريتشارد زاك): `slc-screen-ar.pdf`، و`slc-print-ar.pdf`، و`slc-print-cover-ar.pdf`
- *عدم الاكتمال وقابلية الحساب* (ترجمة *Incompleteness and Computability* لريتشارد زاك): `ic-screen-ar.pdf`، و`ic-print-ar.pdf`، و`ic-print-cover-ar.pdf`
- *الصناديق والماسات* (ترجمة *Boxes and Diamonds* لريتشارد زاك): `bd-screen-ar.pdf`، و`bd-print-ar.pdf`، و`bd-print-cover-ar.pdf`
- *نظرية المجموعات* (ترجمة *Set Theory: An Open Introduction* لتيم باتن): `settheory-screen-ar.pdf`، و`settheory-print-ar.pdf`، و`settheory-print-cover-ar.pdf`
- *المنطق المتوسط* (ترجمة *Intermediate Logic* لمايكل هاليت وريتشارد زاك): `il-screen-ar.pdf`، و`il-print-ar.pdf`، و`il-print-cover-ar.pdf`
- *ماذا لو؟* (ترجمة *What If?* لأودري ياب وريتشارد زاك): `wi-screen-ar.pdf`، و`wi-print-ar.pdf`، و`wi-print-cover-ar.pdf`
- *المتتاليات، البراهين، الأنماط* (ترجمة *Sequents, Proofs, Types* لمشروع Open Logic Project): `spt-screen-ar.pdf`، و`spt-print-ar.pdf`، و`spt-print-cover-ar.pdf`
- النص الكامل: `open-logic-complete-ar.pdf`
- بأرقام المشرق (٠–٩) في الصيغ: النص الكامل `open-logic-complete-machrek-ar.pdf`، ونسخ الشاشة والطباعة للكتب الدراسية السبعة كلها (`*-screen-machrek-ar.pdf` و`*-print-machrek-ar.pdf`)

الجديد في هذا الإصدار، مقارنةً بالإصدار `v2026-12-21.4`:

- أُضيف ضبط الهوامش إلى `open-logic-config.sty` بحيث تُصغَّر الصيغ المعروضة والجداول والاشتقاقات والجداول الدلالية وأشجار البرهان وعناوين الويب الزائدة عن عرض السطر في الكتب الدراسية الستة الأخرى والنص الكامل (كما كان مطبَّقًا في *المجموعات، المنطق، الحساب*)، مع تصغير الجداول الأطول من الصفحة لتستقر ضمنها، وتصغير المعادلات المرقَّمة الطويلة، وإبداء القوائم التالية للعناوين الطويلة في سطر جديد.
- نُقلت قواعد منع تداخل صور السير ومنع بقاء العناوين منفردة في أسفل الصفحة وإصلاحات الإشارات المرجعية في ملف PDF إلى `open-logic-config.sty` لتشمل الكتب الدراسية الستة المولَّدة جميعها دون تعديل ملفات التشغيل الأصلية.
- عُرِّبت كلمة البداية على سهم الحالة الابتدائية في مخططات آلات تورنغ (`بداية` بدل `start`)، وأُضيف إعداد `rangetopair=false` وتعيين عدّادات `paragraph`/`subparagraph` في الملاحق إلى `open-logic-locale.sty`، وأُدرجت الكتب الدراسية السبعة كلها في `Makefile`.

النص الأصلي من تأليف [Open Logic Project](https://openlogicproject.org/) والمساهمين فيه. والترجمة والتنضيد من عمل الذكاء الاصطناعي، ولم يراجعهما أي إنسان: ترجم النصوص الخاصة بكتاب *المجموعات، المنطق، الحساب* Claude Opus 5.5 (Anthropic, effort max)، وترجم النصوص الخاصة بالكتب الدراسية الستة الأخرى وبنى هذا الإصدار وفحصه Gemini 4 Neon (Google, effort extra high)؛ أما الفصول فترجمتها النماذج المذكورة في [README](https://github.com/KokunoYumeto/OpenLogic-ar#الشكر-والترخيص). الترخيص: [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.ar)؛ وللصور الفوتوغرافية شروطها الخاصة، وهي مذكورة في آخر المجلدات.
