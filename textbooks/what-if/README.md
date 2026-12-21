# ماذا لو؟

كتاب دراسي مفتوح في المنطقات غير الكلاسيكية، مترجم إلى العربية التراثية عن نص مشروع المنطق المفتوح (Open Logic Project). يعرض المنطقات متعددة القيم، والمنطقات المتسامحة مع التناقض، والمنطق الحدسي، والمنطق الجهوي، والشرطيات المضادة للواقع.

هذه الترجمة العربية التراثية من عمل الذكاء الاصطناعي، ولم تراجعها جهة بشرية؛ ترجم النصوص الخاصة بهذا الكتاب Gemini 4 Neon (Google) at extra high effort وفق سجل المصطلحات المعتمد للطبعة العربية التراثية، وأما فصول النص الأصلي فمصدرها فرع `ar-classical` في المستودع [OpenLogic-ar](https://github.com/KokunoYumeto/OpenLogic-ar/tree/ar-classical).

## التنزيل والبناء

لبناء هذا الكتاب من مصادره بوساطة `git` و`LuaLaTeX` و`latexmk`:

```
git clone https://github.com/OpenLogicProject/OpenLogic.git
cd OpenLogic/assets
git clone https://github.com/OpenLogicProject/portraits.git
git clone https://github.com/OpenLogicProject/photos.git
cd ../locale
git clone -b ar-classical https://github.com/KokunoYumeto/OpenLogic-ar.git ar-classical
cd ar-classical/textbooks/what-if
latexmk -r ../../latexmkrc wi-screen.tex
```

ينتج `wi-screen.tex` النسخة الملونة للقراءة على الشاشة (`wi-screen-ar-classical.pdf`)، وينتج `wi-print.tex` النسخة بالأبيض والأسود للطباعة (`wi-print-ar-classical.pdf`). وكلتاهما تحمّل الملف الرئيس للكتاب، الذي يُدرج الفصول المترجمة من `locale/ar-classical/content/`.

[![رخصة المشاع الإبداعي](https://mirrors.creativecommons.org/presskit/buttons/88x31/png/by.png)](https://creativecommons.org/licenses/by/4.0/deed.ar)

يُنشر كتاب _[What If?](https://builds.openlogicproject.org/textbooks/what-if/)_ من تأليف أودري ياب و[ريتشارد زاك](https://richardzach.org/) ومشروع [Open Logic Project](https://openlogicproject.org/) بموجب [رخصة المشاع الإبداعي: نَسْبُ المُصنَّف 4.0 الدولية](https://creativecommons.org/licenses/by/4.0/deed.ar)، وكذلك هذه الترجمة. والصور الشخصية على الغلاف وفي الرسوم من إعداد ماثيو ليدبيتر بموجب رخصة CC BY-NC 4.0؛ وللصور الفوتوغرافية شروطها الخاصة، وهي مذكورة في بيانات نسب الصور.

---
title: 'ماذا لو؟: مدخل مفتوح إلى المنطقات غير الكلاسيكية'
lang: ar
dir: rtl
author:
- Audrey Yap
- Richard Zach
- Open Logic Project
description: |
  ترجمة عربية تراثية بالذكاء الاصطناعي لكتاب What If? من تأليف أودري ياب وريتشارد زاك: المنطقات غير الكلاسيكية، والمنطقات متعددة القيم، والمنطقات المتسامحة مع التناقض، والمنطق الحدسي، والمنطق الجهوي.
---
