# ماذا لو؟

«ماذا لو؟» هو الترجمة العربية لكتاب
_[What If?](https://builds.openlogicproject.org/textbooks/what-if/)_، الكتاب
الدراسي في المنطقات غير الكلاسيكية من تأليف أودري ياب وريتشارد زاك، المبني
على مشروع المنطق المفتوح (Open Logic Project). والكتاب عملٌ قيد التطوير
ولم يكتمل بعد!

[![ماذا لو؟](https://github.com/KokunoYumeto/OpenLogic-ar/releases/latest/download/wi-ar.png)](https://github.com/KokunoYumeto/OpenLogic-ar/releases/latest/download/wi-screen-ar.pdf)

- [نسخة للقراءة على الشاشة (PDF)](https://github.com/KokunoYumeto/OpenLogic-ar/releases/latest/download/wi-screen-ar.pdf)
- [نسخة للطباعة (PDF)](https://github.com/KokunoYumeto/OpenLogic-ar/releases/latest/download/wi-print-ar.pdf)
- [EPUB](https://github.com/KokunoYumeto/OpenLogic-ar/releases/latest/download/wi-ar.epub)
- [الغلاف (PDF)](https://github.com/KokunoYumeto/OpenLogic-ar/releases/latest/download/wi-print-cover-ar.pdf)
- [نسخة للقراءة على الشاشة (PDF)، بأرقام المشرق (٠–٩) في الصيغ](https://github.com/KokunoYumeto/OpenLogic-ar/releases/latest/download/wi-screen-machrek-ar.pdf)
- [نسخة للطباعة (PDF)، بأرقام المشرق (٠–٩) في الصيغ](https://github.com/KokunoYumeto/OpenLogic-ar/releases/latest/download/wi-print-machrek-ar.pdf)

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
- في `locale/ar/textbooks/what-if/` شغّل
  `latexmk -r ../../latexmkrc wi-screen.tex`، أو `make` ببساطة. يلزم توزيع
  حديث من TeX فيه LuaLaTeX وlatexmk.

باستعمال git:
```
git clone https://github.com/OpenLogicProject/OpenLogic.git
cd OpenLogic/assets
git clone https://github.com/OpenLogicProject/portraits.git
git clone https://github.com/OpenLogicProject/photos.git
cd ../locale
git clone https://github.com/KokunoYumeto/OpenLogic-ar.git ar
cd ar/textbooks/what-if
latexmk -r ../../latexmkrc wi-screen.tex
```

ينتج `wi-screen.tex` النسخة الملونة للقراءة على الشاشة
(`wi-screen-ar.pdf`)، وينتج `wi-print.tex` النسخة بالأبيض والأسود للطباعة
على مقاس Crown Quarto من دون غلاف (`wi-print-ar.pdf`). وكلتاهما تحمّل
`wi.tex`، الذي يحتوي الكتاب نفسه؛ وهو بدوره يُدرج النصوص المترجمة من
`locale/ar/content/`.

[![رخصة المشاع الإبداعي](https://mirrors.creativecommons.org/presskit/buttons/88x31/png/by.png)](https://creativecommons.org/licenses/by/4.0/deed.ar)

يُنشر كتاب _[What If?](https://builds.openlogicproject.org/textbooks/what-if/)_
لـ[أودري ياب](https://audreysh.wordpress.com/) و[ريتشارد زاك](https://richardzach.org/)
بموجب [رخصة المشاع الإبداعي: نَسْبُ المُصنَّف 4.0 الدولية](https://creativecommons.org/licenses/by/4.0/deed.ar)،
وكذلك هذه الترجمة. والصور الشخصية على الغلاف وفي الرسوم من إعداد ماثيو
ليدبيتر، بموجب رخصة CC BY-NC 4.0؛ وللصور الفوتوغرافية شروطها الخاصة، وهي
مذكورة في بيانات نسب الصور.

---
title: 'ماذا لو؟: مدخل مفتوح إلى المنطقات غير الكلاسيكية'
lang: ar
dir: rtl
author:
- Audrey Yap
- Richard Zach
- Open Logic Project
description: |
  ترجمة عربية، من عمل الذكاء الاصطناعي، لكتاب What If?، الكتاب الدراسي في المنطقات غير الكلاسيكية من تأليف أودري ياب وريتشارد زاك
---
