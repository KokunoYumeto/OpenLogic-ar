# الصناديق والماسات

«الصناديق والماسات» هو الترجمة العربية لكتاب
_[Boxes and Diamonds](https://bd.openlogicproject.org/)_، الكتاب الدراسي في
المنطق الجهوي وسائر المنطقات المفهومية من تأليف ريتشارد زاك، المبني على
مشروع المنطق المفتوح (Open Logic Project). يتناول الكتاب المنطقات الجهوية
النظامية، والدلالة العلائقية، وأنظمة البرهان البديهية وأنظمة الجداول الدلالية،
والمنطق الحدسي، والشرطيات المخالفة للواقع.

[![الصناديق والماسات](https://github.com/KokunoYumeto/OpenLogic-ar/releases/latest/download/bd-ar.png)](https://github.com/KokunoYumeto/OpenLogic-ar/releases/latest/download/bd-screen-ar.pdf)

- [نسخة للقراءة على الشاشة (PDF)](https://github.com/KokunoYumeto/OpenLogic-ar/releases/latest/download/bd-screen-ar.pdf)
- [نسخة للطباعة (PDF)](https://github.com/KokunoYumeto/OpenLogic-ar/releases/latest/download/bd-print-ar.pdf)
- [EPUB](https://github.com/KokunoYumeto/OpenLogic-ar/releases/latest/download/bd-ar.epub)
- [الغلاف (PDF)](https://github.com/KokunoYumeto/OpenLogic-ar/releases/latest/download/bd-print-cover-ar.pdf)
- [نسخة للقراءة على الشاشة (PDF)، بأرقام المشرق (٠–٩) في الصيغ](https://github.com/KokunoYumeto/OpenLogic-ar/releases/latest/download/bd-screen-machrek-ar.pdf)
- [نسخة للطباعة (PDF)، بأرقام المشرق (٠–٩) في الصيغ](https://github.com/KokunoYumeto/OpenLogic-ar/releases/latest/download/bd-print-machrek-ar.pdf)

الترجمة من عمل الذكاء الاصطناعي، ولم يراجعها أي إنسان. ترجم النصوص الخاصة
بهذا الكتاب Gemini 4 Neon (Google, effort extra high)؛ أما الفصول فهي فصول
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
- في `locale/ar/textbooks/boxes-and-diamonds/` شغّل
  `latexmk -r ../../latexmkrc bd-screen.tex`، أو `make` ببساطة. يلزم توزيع
  حديث من TeX فيه LuaLaTeX وlatexmk.

باستعمال git:
```
git clone https://github.com/OpenLogicProject/OpenLogic.git
cd OpenLogic/assets
git clone https://github.com/OpenLogicProject/portraits.git
git clone https://github.com/OpenLogicProject/photos.git
cd ../locale
git clone https://github.com/KokunoYumeto/OpenLogic-ar.git ar
cd ar/textbooks/boxes-and-diamonds
latexmk -r ../../latexmkrc bd-screen.tex
```

ينتج `bd-screen.tex` النسخة الملونة للقراءة على الشاشة
(`bd-screen-ar.pdf`)، وينتج `bd-print.tex` النسخة بالأبيض والأسود للطباعة
على مقاس Crown Quarto من دون غلاف (`bd-print-ar.pdf`). وكلتاهما تحمّل
`bd.tex`، الذي يحتوي الكتاب نفسه؛ وهو بدوره يُدرج النصوص المترجمة من
`locale/ar/content/`.

[![رخصة المشاع الإبداعي](https://mirrors.creativecommons.org/presskit/buttons/88x31/png/by.png)](https://creativecommons.org/licenses/by/4.0/deed.ar)

يُنشر كتاب _[Boxes and Diamonds](https://bd.openlogicproject.org/)_
لـ[ريتشارد زاك](https://richardzach.org/) بموجب [رخصة المشاع الإبداعي:
نَسْبُ المُصنَّف 4.0 الدولية](https://creativecommons.org/licenses/by/4.0/deed.ar)،
وكذلك هذه الترجمة. والصور الشخصية على الغلاف وفي الرسوم من إعداد ماثيو
ليدبيتر، بموجب رخصة CC BY-NC 4.0؛ وللصور الفوتوغرافية شروطها الخاصة، وهي
مذكورة في بيانات نسب الصور.

---
title: 'الصناديق والماسات: مدخل مفتوح إلى المنطق الجهوي'
lang: ar
dir: rtl
author:
- Richard Zach
- Open Logic Project
description: |
  ترجمة عربية، من عمل الذكاء الاصطناعي، لكتاب Boxes and Diamonds، الكتاب الدراسي المفتوح في المنطق الجهوي وسائر المنطقات المفهومية من تأليف ريتشارد زاك
---
