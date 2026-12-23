# المنطق المتوسط

«المنطق المتوسط» هو الترجمة العربية لكتاب
_[Intermediate Logic](https://builds.openlogicproject.org/textbooks/intermediate-logic/)_،
الكتاب الدراسي في نظرية المجموعات الأساسية ومنطق الرتبة الأولى ومبرهنات عدم
الاكتمال لغودل من تأليف مايكل هاليت وريتشارد زاك، المُعدّ لمقرر
Intermediate Logic بجامعة مكغيل والمبني على مشروع المنطق المفتوح
(Open Logic Project).

[![المنطق المتوسط](https://github.com/KokunoYumeto/OpenLogic-ar/releases/latest/download/il-ar.png)](https://github.com/KokunoYumeto/OpenLogic-ar/releases/latest/download/il-screen-ar.pdf)

- [نسخة للقراءة على الشاشة (PDF)](https://github.com/KokunoYumeto/OpenLogic-ar/releases/latest/download/il-screen-ar.pdf)
- [نسخة للطباعة (PDF)](https://github.com/KokunoYumeto/OpenLogic-ar/releases/latest/download/il-print-ar.pdf)
- [EPUB](https://github.com/KokunoYumeto/OpenLogic-ar/releases/latest/download/il-ar.epub)
- [الغلاف (PDF)](https://github.com/KokunoYumeto/OpenLogic-ar/releases/latest/download/il-print-cover-ar.pdf)
- [نسخة للقراءة على الشاشة (PDF)، بأرقام المشرق (٠–٩) في الصيغ](https://github.com/KokunoYumeto/OpenLogic-ar/releases/latest/download/il-screen-machrek-ar.pdf)
- [نسخة للطباعة (PDF)، بأرقام المشرق (٠–٩) في الصيغ](https://github.com/KokunoYumeto/OpenLogic-ar/releases/latest/download/il-print-machrek-ar.pdf)

الترجمة من عمل الذكاء الاصطناعي، ولم يراجعها أي إنسان. ترجم النصوص الخاصة
بهذا الكتاب وملخصات الفصول المأخوذة من «عدم الاكتمال وقابلية الحساب»
(الفصول 14 و16 و17 و19) Gemini 4 Neon (Google, effort extra high)؛ أما
ملخصات الفصول المأخوذة من «المجموعات، المنطق، الحساب» (الفصول 1–12) فترجمها
Claude Opus 5.5 (Anthropic, effort max). والفصول هي فصول
[الترجمة العربية لنص المنطق المفتوح](https://github.com/KokunoYumeto/OpenLogic-ar/blob/main/README.md)
(مجموعة KokunoYumeto)، ويذكر ملف README لتلك الترجمة النماذج التي ترجمتها.

لا يحتوي هذا المجلد إلا ملفات LaTeX الخاصة بالكتاب. أما باقي المادة ففي
_[Open Logic Text](https://github.com/OpenLogicProject/OpenLogic/)_ وفي
ترجمته العربية.

للبناء:

- نزّل _Open Logic Text_ من
  [GitHub](https://github.com/OpenLogicProject/OpenLogic/)، مع
  [الصور الفوتوغرافية](https://github.com/OpenLogicProject/photos) في
  `assets/photos` و[الصور الشخصية المرسومة](https://github.com/OpenLogicProject/portraits)
  في `assets/portraits`.
- انسخ الترجمة العربية باسم `locale/ar` داخل تلك النسخة.
- في `locale/ar/textbooks/intermediate-logic/` شغّل
  `latexmk -r ../../latexmkrc il-screen.tex`، أو `make` ببساطة. يلزم توزيع
  حديث من TeX فيه LuaLaTeX وlatexmk.

باستعمال git:
```
git clone https://github.com/OpenLogicProject/OpenLogic.git
cd OpenLogic/assets
git clone https://github.com/OpenLogicProject/portraits.git
git clone https://github.com/OpenLogicProject/photos.git
cd ../locale
git clone https://github.com/KokunoYumeto/OpenLogic-ar.git ar
cd ar/textbooks/intermediate-logic
latexmk -r ../../latexmkrc il-screen.tex
```

ينتج `il-screen.tex` النسخة الملونة للقراءة على الشاشة
(`il-screen-ar.pdf`)، وينتج `il-print.tex` النسخة بالأبيض والأسود للطباعة
على مقاس Crown Quarto من دون غلاف (`il-print-ar.pdf`). وكلتاهما تحمّل
`il.tex`، الذي يحتوي الكتاب نفسه؛ وهو بدوره يُدرج النصوص المترجمة من
`locale/ar/content/`.

[![رخصة المشاع الإبداعي](https://mirrors.creativecommons.org/presskit/buttons/88x31/png/by.png)](https://creativecommons.org/licenses/by/4.0/deed.ar)

يُنشر كتاب _[Intermediate Logic](https://builds.openlogicproject.org/textbooks/intermediate-logic/)_
لـ[مايكل هاليت](https://www.mcgill.ca/philosophy/michael-frank-hallett)
و[ريتشارد زاك](https://richardzach.org/) بموجب [رخصة المشاع الإبداعي:
نَسْبُ المُصنَّف 4.0 الدولية](https://creativecommons.org/licenses/by/4.0/deed.ar)،
وكذلك هذه الترجمة. والصور الشخصية على الغلاف وفي الرسوم من إعداد ماثيو
ليدبيتر، بموجب رخصة CC BY-NC 4.0؛ وللصور الفوتوغرافية شروطها الخاصة، وهي
مذكورة في بيانات نسب الصور.

---
title: 'المنطق المتوسط: مدخل مفتوح'
lang: ar
dir: rtl
author:
- Michael Hallett
- Richard Zach
- Open Logic Project
description: |
  ترجمة عربية، من عمل الذكاء الاصطناعي، لكتاب Intermediate Logic، الكتاب الدراسي المفتوح من تأليف مايكل هاليت وريتشارد زاك في نظرية المجموعات الأساسية ومنطق الرتبة الأولى ومبرهنات عدم الاكتمال لغودل
---
