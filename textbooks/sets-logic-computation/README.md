# المجموعات، المنطق، الحساب

[![المجموعات، المنطق، الحساب](https://github.com/KokunoYumeto/OpenLogic-ar/releases/latest/download/slc-ar.png)](https://github.com/KokunoYumeto/OpenLogic-ar/releases/latest/download/slc-screen-ar.pdf)

«المجموعات، المنطق، الحساب» هو الترجمة العربية لكتاب
_[Sets, Logic, Computation](https://slc.openlogicproject.org/)_، الكتاب
الدراسي التمهيدي في المنطق الفوقي من تأليف ريتشارد زاك. يتناول الكتاب
نظرية المجموعات الساذجة، ومنطق الرتبة الأولى، وحساب المتتابعات والاستنتاج
الطبيعي، ومبرهنات الاكتمال والتراص ولوفنهايم–سكولم، وآلات تورنغ، وعدم
قابلية مسألة التوقف ومنطق الرتبة الأولى للقرار. وهو موجّه إلى طلاب
المرحلة الجامعية الأولى الذين لهم بعض الإلمام بالمنطق الصوري، كالذي
يقدمه _[forall x](https://forallx.openlogicproject.org)_.

- [نسخة للقراءة على الشاشة (PDF)](https://github.com/KokunoYumeto/OpenLogic-ar/releases/latest/download/slc-screen-ar.pdf)
- [نسخة للطباعة (PDF)](https://github.com/KokunoYumeto/OpenLogic-ar/releases/latest/download/slc-print-ar.pdf)
- [EPUB](https://github.com/KokunoYumeto/OpenLogic-ar/releases/latest/download/slc-ar.epub)
- [الغلاف (PDF)](https://github.com/KokunoYumeto/OpenLogic-ar/releases/latest/download/slc-print-cover-ar.pdf)
- [نسخة للقراءة على الشاشة (PDF)، بأرقام المشرق (٠–٩) في الصيغ](https://github.com/KokunoYumeto/OpenLogic-ar/releases/latest/download/slc-screen-machrek-ar.pdf)
- [نسخة للطباعة (PDF)، بأرقام المشرق (٠–٩) في الصيغ](https://github.com/KokunoYumeto/OpenLogic-ar/releases/latest/download/slc-print-machrek-ar.pdf)

الترجمة من عمل الذكاء الاصطناعي، ولم يراجعها أي إنسان. ترجم تمهيد هذا
الكتاب وملخصات فصوله ومسرد مصطلحاته Claude Opus 5.5 (Anthropic, effort
max)؛ أما الفصول فهي فصول [الترجمة العربية لنص المنطق
المفتوح](https://github.com/KokunoYumeto/OpenLogic-ar/blob/main/README.md) (مجموعة KokunoYumeto)، ويذكر ملف README لتلك
الترجمة النماذج التي ترجمتها.

لا يحتوي هذا المجلد إلا ملفات LaTeX والرسوم الخاصة بالكتاب. أما باقي
المادة ففي _[Open Logic Text](https://github.com/OpenLogicProject/OpenLogic/)_
وفي ترجمته العربية.

للبناء:

- نزّل _Open Logic Text_ من
  [GitHub](https://github.com/OpenLogicProject/OpenLogic/)، مع
  [الصور الفوتوغرافية](https://github.com/OpenLogicProject/photos) في
  `assets/photos` و[الصور الشخصية المرسومة](https://github.com/OpenLogicProject/portraits)
  في `assets/portraits`.
- انسخ الترجمة العربية باسم `locale/ar` داخل تلك النسخة.
- في `locale/ar/textbooks/sets-logic-computation/` شغّل
  `latexmk -r ../../latexmkrc slc-screen.tex`، أو `make` ببساطة. يلزم توزيع
  حديث من TeX فيه LuaLaTeX وlatexmk.

باستعمال git:
```
git clone https://github.com/OpenLogicProject/OpenLogic.git
cd OpenLogic/assets
git clone https://github.com/OpenLogicProject/portraits.git
git clone https://github.com/OpenLogicProject/photos.git
cd ../locale
git clone https://github.com/KokunoYumeto/OpenLogic-ar.git ar
cd ar/textbooks/sets-logic-computation
latexmk -r ../../latexmkrc slc-screen.tex
```

ينتج `slc-screen.tex` النسخة الملونة للقراءة على الشاشة
(`slc-screen-ar.pdf`)، وينتج `slc-print.tex` النسخة بالأبيض والأسود
للطباعة (`slc-print-ar.pdf`). وكلتاهما تحمّل `slc.tex`، الذي يحتوي الكتاب
نفسه؛ وهو بدوره يُدرج النصوص المترجمة من `locale/ar/content/`.

[![رخصة المشاع الإبداعي](https://mirrors.creativecommons.org/presskit/buttons/88x31/png/by.png)](https://creativecommons.org/licenses/by/4.0/deed.ar)

يُنشر كتاب _[Sets, Logic, Computation](https://slc.openlogicproject.org/)_
لـ[ريتشارد زاك](https://richardzach.org/) بموجب [رخصة المشاع الإبداعي:
نَسْبُ المُصنَّف 4.0 الدولية](https://creativecommons.org/licenses/by/4.0/deed.ar)،
وكذلك هذه الترجمة. والصور الشخصية على الغلاف وفي الرسوم من إعداد ماثيو
ليدبيتر، بموجب رخصة CC BY-NC 4.0؛ وللصور الفوتوغرافية شروطها الخاصة، وهي
مذكورة في بيانات نسب الصور.

---
title: 'المجموعات، المنطق، الحساب: مدخل مفتوح إلى المنطق الفوقي'
lang: ar
dir: rtl
author:
- Richard Zach
- Open Logic Project
description: |
  ترجمة عربية، من عمل الذكاء الاصطناعي، لكتاب Sets, Logic, Computation، الكتاب الدراسي المفتوح في المنطق الفوقي من تأليف ريتشارد زاك: نظرية البرهان ونظرية النماذج لمنطق الرتبة الأولى، ومبرهنة الاكتمال، وقابلية الحساب بآلات تورنغ، وعدم قابلية منطق الرتبة الأولى للقرار
---
