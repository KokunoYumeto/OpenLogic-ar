# المجموعات، المنطق، الحساب

كتاب دراسي مفتوح في المنطق الفوقي، مترجم إلى العربية التراثية عن نص مشروع المنطق المفتوح (Open Logic Project). يتناول نظرية المجموعات الساذجة والعلاقات والدوال وحجم المجموعات، ومنطق الرتبة الأولى وحساب التتابعيات والاستنتاج الطبيعي، ومبرهنات الاكتمال والتراص ولوفنهايم--سكولم، وآلات تورنغ، وعدم قابلية مشكلة التوقف ومنطق الرتبة الأولى للقرار.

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
cd ar-classical/textbooks/sets-logic-computation
latexmk -r ../../latexmkrc slc-screen.tex
```

ينتج `slc-screen.tex` النسخة الملونة للقراءة على الشاشة (`slc-screen-ar-classical.pdf`)، وينتج `slc-print.tex` النسخة بالأبيض والأسود للطباعة (`slc-print-ar-classical.pdf`). وكلتاهما تحمّل الملف الرئيس للكتاب، الذي يُدرج الفصول المترجمة من `locale/ar-classical/content/`.

[![رخصة المشاع الإبداعي](https://mirrors.creativecommons.org/presskit/buttons/88x31/png/by.png)](https://creativecommons.org/licenses/by/4.0/deed.ar)

يُنشر كتاب _[Sets, Logic, Computation](https://slc.openlogicproject.org/)_ من تأليف [ريتشارد زاك](https://richardzach.org/) ومشروع [Open Logic Project](https://openlogicproject.org/) بموجب [رخصة المشاع الإبداعي: نَسْبُ المُصنَّف 4.0 الدولية](https://creativecommons.org/licenses/by/4.0/deed.ar)، وكذلك هذه الترجمة. والصور الشخصية على الغلاف وفي الرسوم من إعداد ماثيو ليدبيتر بموجب رخصة CC BY-NC 4.0؛ وللصور الفوتوغرافية شروطها الخاصة، وهي مذكورة في بيانات نسب الصور.

---
title: 'المجموعات، المنطق، الحساب: مدخل مفتوح إلى المنطق الفوقي'
lang: ar
dir: rtl
author:
- Richard Zach
- Open Logic Project
description: |
  ترجمة عربية تراثية بالذكاء الاصطناعي لكتاب Sets, Logic, Computation من تأليف ريتشارد زاك: المجموعات، ومنطق الرتبة الأولى، وحساب التتابعيات والاستنتاج الطبيعي، ومبرهنة الاكتمال، وآلات تورنغ، وعدم قابلية منطق الرتبة الأولى للقرار.
---
