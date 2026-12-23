# الصناديق والماسات

كتاب دراسي مفتوح في المنطق الجهوي وسائر المنطقات المفهومية، مترجم إلى العربية التراثية عن نص مشروع المنطق المفتوح (Open Logic Project). يتناول المنطقات الجهوية النظامية، والدلالات العلائقية، وأنظمة البرهان البديهية وأنظمة الجداول الدلالية، والمنطق الحدسي، والشرطيات المخالفة للواقع.

هذه الترجمة العربية التراثية من عمل الذكاء الاصطناعي، ولم تراجعها جهة بشرية؛ ترجم النصوص الخاصة بهذا الكتاب Gemini 4 Neon (Google, effort extra high) وفق سجل المصطلحات المعتمد للطبعة العربية التراثية، وأما فصول النص الأصلي فمصدرها فرع `ar-classical` في المستودع [OpenLogic-ar](https://github.com/KokunoYumeto/OpenLogic-ar/tree/ar-classical).

## التنزيل والبناء

لبناء هذا الكتاب من مصادره بوساطة `git` و`LuaLaTeX` و`latexmk`:

```
git clone https://github.com/OpenLogicProject/OpenLogic.git
cd OpenLogic/assets
git clone https://github.com/OpenLogicProject/portraits.git
git clone https://github.com/OpenLogicProject/photos.git
cd ../locale
git clone -b ar-classical https://github.com/KokunoYumeto/OpenLogic-ar.git ar-classical
cd ar-classical/textbooks/boxes-and-diamonds
latexmk -r ../../latexmkrc bd-screen.tex
```

ينتج `bd-screen.tex` النسخة الملونة للقراءة على الشاشة (`bd-screen-ar-classical.pdf`)، وينتج `bd-print.tex` النسخة بالأبيض والأسود للطباعة (`bd-print-ar-classical.pdf`). وكلتاهما تحمّل الملف الرئيس للكتاب، الذي يُدرج الفصول المترجمة من `locale/ar-classical/content/`.

[![رخصة المشاع الإبداعي](https://mirrors.creativecommons.org/presskit/buttons/88x31/png/by.png)](https://creativecommons.org/licenses/by/4.0/deed.ar)

يُنشر كتاب _[Boxes and Diamonds](https://bd.openlogicproject.org/)_ من تأليف [ريتشارد زاك](https://richardzach.org/) ومشروع [Open Logic Project](https://openlogicproject.org/) بموجب [رخصة المشاع الإبداعي: نَسْبُ المُصنَّف 4.0 الدولية](https://creativecommons.org/licenses/by/4.0/deed.ar)، وكذلك هذه الترجمة. والصور الشخصية على الغلاف وفي الرسوم من إعداد ماثيو ليدبيتر بموجب رخصة CC BY-NC 4.0؛ وللصور الفوتوغرافية شروطها الخاصة، وهي مذكورة في بيانات نسب الصور.

---
title: 'الصناديق والماسات: مدخل مفتوح إلى المنطق الجهوي'
lang: ar
dir: rtl
author:
- Richard Zach
- Open Logic Project
description: |
  ترجمة عربية تراثية بالذكاء الاصطناعي لكتاب Boxes and Diamonds، الكتاب الدراسي المفتوح في المنطق الجهوي من تأليف ريتشارد زاك: المنطقات الجهوية النظامية، والدلالات العلائقية، والأنظمة البديهية والجداول الدلالية، والمنطق الحدسي، والشرطيات المخالفة للواقع.
---
