# عدم الاكتمال وقابلية الحساب

كتاب دراسي مفتوح في مبرهنتي غودل لعدم الاكتمال ونظرية قابلية الحساب، مترجم إلى العربية التراثية عن نص مشروع المنطق المفتوح (Open Logic Project). يتناول نظرية الدوال العودية، وترميز التركيب عدديًا، ومبرهنتي غودل الأولى والثانية لعدم الاكتمال، ونماذج الحساب، ومنطق الرتبة الثانية، وحساب لامبدا.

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
cd ar-classical/textbooks/incompleteness-computability
latexmk -r ../../latexmkrc ic-screen.tex
```

ينتج `ic-screen.tex` النسخة الملونة للقراءة على الشاشة (`ic-screen-ar-classical.pdf`)، وينتج `ic-print.tex` النسخة بالأبيض والأسود للطباعة (`ic-print-ar-classical.pdf`). وكلتاهما تحمّل الملف الرئيس للكتاب، الذي يُدرج الفصول المترجمة من `locale/ar-classical/content/`.

[![رخصة المشاع الإبداعي](https://mirrors.creativecommons.org/presskit/buttons/88x31/png/by.png)](https://creativecommons.org/licenses/by/4.0/deed.ar)

يُنشر كتاب _[Incompleteness and Computability](https://ic.openlogicproject.org/)_ من تأليف [ريتشارد زاك](https://richardzach.org/) ومشروع [Open Logic Project](https://openlogicproject.org/) بموجب [رخصة المشاع الإبداعي: نَسْبُ المُصنَّف 4.0 الدولية](https://creativecommons.org/licenses/by/4.0/deed.ar)، وكذلك هذه الترجمة. والصور الشخصية على الغلاف وفي الرسوم من إعداد ماثيو ليدبيتر بموجب رخصة CC BY-NC 4.0؛ وللصور الفوتوغرافية شروطها الخاصة، وهي مذكورة في بيانات نسب الصور.

---
title: 'عدم الاكتمال وقابلية الحساب: مدخل مفتوح إلى مبرهنات غودل'
lang: ar
dir: rtl
author:
- Richard Zach
- Open Logic Project
description: |
  ترجمة عربية تراثية بالذكاء الاصطناعي لكتاب Incompleteness and Computability من تأليف ريتشارد زاك: الدوال العودية، وترميز التركيب عدديًا، ومبرهنتا غودل لعدم الاكتمال، ونماذج الحساب، ومنطق الرتبة الثانية، وحساب لامبدا.
---
