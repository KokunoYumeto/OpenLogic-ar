# المتتاليات، البراهين، الأنماط

كتاب دراسي مفتوح في نظرية البرهان، مترجم إلى العربية التراثية عن نص مشروع المنطق المفتوح (Open Logic Project). يتناول حساب المتتاليات وحذف القطع ومبرهنة الاستكمال، والاستنباط الطبيعي والتطبيع، والقضايا بوصفها أنماطًا، والبحث عن البرهان، مع ملاحق في أنساق الاشتقاق لمنطق الرتبة الأولى.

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
cd ar-classical/textbooks/sequents-proofs-types
latexmk -r ../../latexmkrc spt-screen.tex
```

ينتج `spt-screen.tex` النسخة الملونة للقراءة على الشاشة (`spt-screen-ar-classical.pdf`)، وينتج `spt-print.tex` النسخة بالأبيض والأسود للطباعة (`spt-print-ar-classical.pdf`). وكلتاهما تحمّل الملف الرئيس للكتاب، الذي يُدرج الفصول المترجمة من `locale/ar-classical/content/`.

[![رخصة المشاع الإبداعي](https://mirrors.creativecommons.org/presskit/buttons/88x31/png/by.png)](https://creativecommons.org/licenses/by/4.0/deed.ar)

يُنشر كتاب _[Sequents, Proofs, Types](https://builds.openlogicproject.org/textbooks/sequents-proofs-types/)_ من تأليف [ريتشارد زاك](https://richardzach.org/) ومشروع [Open Logic Project](https://openlogicproject.org/) بموجب [رخصة المشاع الإبداعي: نَسْبُ المُصنَّف 4.0 الدولية](https://creativecommons.org/licenses/by/4.0/deed.ar)، وكذلك هذه الترجمة. والصور الشخصية على الغلاف وفي الرسوم من إعداد ماثيو ليدبيتر بموجب رخصة CC BY-NC 4.0؛ وللصور الفوتوغرافية شروطها الخاصة، وهي مذكورة في بيانات نسب الصور.

---
title: 'المتتاليات، البراهين، الأنماط: مدخل مفتوح إلى نظرية البرهان'
lang: ar
dir: rtl
author:
- Open Logic Project
description: |
  ترجمة عربية تراثية بالذكاء الاصطناعي لكتاب Sequents, Proofs, Types، الكتاب الدراسي في نظرية البرهان المبني على مشروع المنطق المفتوح: حساب المتتاليات، وحذف القطع، والاستنباط الطبيعي، والقضايا بوصفها أنماطًا، والبحث عن البرهان.
---
