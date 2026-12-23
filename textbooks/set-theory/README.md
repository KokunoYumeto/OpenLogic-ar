# نظرية المجموعات

«نظرية المجموعات» هو الترجمة العربية لكتاب
_[Set Theory: An Open Introduction](https://st.openlogicproject.org/)_، وهو
مدخل موجز إلى فلسفة نظرية المجموعات من تأليف تيم باتن، مكتوب للطلاب الذين
لهم بعض الخلفية في المنطق وشيء من رياضيات المرحلة الثانوية. وتأتي معظم
مادة الكتاب من كتاب _Open Set Theory_ لـ[تيم باتن](https://www.nottub.com/).

وبنهاية هذا الكتاب، يرجى أن يكون لدى الطلاب الذين يقرؤونه تصورٌ عن:

- لماذا نشأت نظرية المجموعات؛
- كيف نختزل أجزاءً واسعة من الرياضيات إلى نظرية المجموعات والحساب؛
- كيف نضمّن الحساب في نظرية المجموعات؛
- ما الذي يؤول إليه التصور التراكمي-التكراري للمجموعة؛
- كيف يمكن للمرء أن يحاول تسويغ بديهيات ZFC.

[![نظرية المجموعات](https://github.com/KokunoYumeto/OpenLogic-ar/releases/latest/download/settheory-ar.png)](https://github.com/KokunoYumeto/OpenLogic-ar/releases/latest/download/settheory-screen-ar.pdf)

- [نسخة للقراءة على الشاشة (PDF)](https://github.com/KokunoYumeto/OpenLogic-ar/releases/latest/download/settheory-screen-ar.pdf)
- [نسخة للطباعة (PDF)](https://github.com/KokunoYumeto/OpenLogic-ar/releases/latest/download/settheory-print-ar.pdf)
- [EPUB](https://github.com/KokunoYumeto/OpenLogic-ar/releases/latest/download/settheory-ar.epub)
- [الغلاف (PDF)](https://github.com/KokunoYumeto/OpenLogic-ar/releases/latest/download/settheory-print-cover-ar.pdf)
- [نسخة للقراءة على الشاشة (PDF)، بأرقام المشرق (٠–٩) في الصيغ](https://github.com/KokunoYumeto/OpenLogic-ar/releases/latest/download/settheory-screen-machrek-ar.pdf)
- [نسخة للطباعة (PDF)، بأرقام المشرق (٠–٩) في الصيغ](https://github.com/KokunoYumeto/OpenLogic-ar/releases/latest/download/settheory-print-machrek-ar.pdf)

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
- في `locale/ar/textbooks/set-theory/` شغّل
  `latexmk -r ../../latexmkrc settheory-screen.tex`، أو `make` ببساطة. يلزم
  توزيع حديث من TeX فيه LuaLaTeX وlatexmk.

باستعمال git:
```
git clone https://github.com/OpenLogicProject/OpenLogic.git
cd OpenLogic/assets
git clone https://github.com/OpenLogicProject/portraits.git
git clone https://github.com/OpenLogicProject/photos.git
cd ../locale
git clone https://github.com/KokunoYumeto/OpenLogic-ar.git ar
cd ar/textbooks/set-theory
latexmk -r ../../latexmkrc settheory-screen.tex
```

ينتج `settheory-screen.tex` النسخة الملونة للقراءة على الشاشة
(`settheory-screen-ar.pdf`)، وينتج `settheory-print.tex` النسخة بالأبيض
والأسود للطباعة (`settheory-print-ar.pdf`). وكلتاهما تحمّل `settheory.tex`،
الذي يحتوي الكتاب نفسه؛ وهو بدوره يُدرج النصوص المترجمة من
`locale/ar/content/`.

[![رخصة المشاع الإبداعي](https://mirrors.creativecommons.org/presskit/buttons/88x31/png/by.png)](https://creativecommons.org/licenses/by/4.0/deed.ar)

يُنشر كتاب _[Set Theory](https://st.openlogicproject.org/)_
لـ[تيم باتن](https://www.nottub.com/) بموجب [رخصة المشاع الإبداعي:
نَسْبُ المُصنَّف 4.0 الدولية](https://creativecommons.org/licenses/by/4.0/deed.ar)،
وكذلك هذه الترجمة. والصور الشخصية على الغلاف وفي الرسوم من إعداد ماثيو
ليدبيتر، بموجب رخصة CC BY-NC 4.0؛ وللصور الفوتوغرافية شروطها الخاصة، وهي
مذكورة في بيانات نسب الصور.

---
title: 'نظرية المجموعات: مدخل مفتوح'
lang: ar
dir: rtl
author:
- Tim Button
- Open Logic Project
description: |
  ترجمة عربية، من عمل الذكاء الاصطناعي، لكتاب Set Theory: An Open Introduction، الكتاب الدراسي المفتوح في نظرية المجموعات وفلسفتها من تأليف تيم باتن
---
