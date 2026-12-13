# متطلبات بناء إعادة التدفق العربية للشاشة 16:9

## English descriptor: deterministic 16:9 Arabic screen build

يصف هذا المستند بناء ملفّي PDF ثابتين ومحسّنين للقراءة على الشاشة. يبقى
محتوى الوحدات الـ722 وأصول الطباعة 00 إلى 04 بلا تغيير.

## الهوية والمخرجات المثبّتة

- النسخة: `OLP-0722-REFLOW-16X9-20260819`
- تعهد المصدر: `9620cc73f9c8e0ad003c514a5d3748f29611c4c0`
- شجرة المصدر: `f67757bb9305b173634082ab4cefd5601a707a34`
- قارئ TeX الخام: 1542 صفحة، SHA-256 `9CE18B39DA14D522547A152834E054A670A4FB4418E7DE937307FA0320FFB66D`
- قارئ الإصدار النهائي: 1542 صفحة، 9,394,184 بايتًا، SHA-256 `4ED132D20A4E5D5F34DDC5DEC28AB0A6FDD4E96E75F61E1357BA6822F11B1200`
- ملحق TeX الخام: 209 صفحات، SHA-256 `46EE090911A3770F990C40039A513718324F2F00F0877887D28EE36A32CDC3FD`
- ملحق الإصدار النهائي: 209 صفحات، 1,387,489 بايتًا، SHA-256 `B45A1A034E7A1C0386188E2678221C0970A88CAE196F39558BC755E99DA1209E`

## شجرة الإدخال المطلوبة

- `edition/previous-drivers/open-logic-complete-ar-screen.tex`
- `edition/previous-drivers/open-logic-closure-supplement-ar-screen.tex`
- مشغّلا الطباعة المثبّتان وجميع ملفات الهدف العربية الـ722
- `source/bib/open-logic.bib` و`source/bib/natbib-oup.bst`
- خطوط Scheherazade المثبّتة تحت `fonts/scheherazade-2.100/`
- `build/repair_rtl_link_rects_ar.py`

لا يغيّر مشغّلا الشاشة أي ملف هدف ترجمة أو بيان إغلاق أو ربط وحدة. وهما
يضيفان هندسة الشاشة وتدفق الفصول والأجزاء والمعالجة الموضعية للمواد الرسمية
العريضة فقط.

## الأدوات

- PowerShell 7 أو Windows PowerShell 5.1
- LuaLaTeX وBibTeX
- Python 3 مع `pdfplumber` و`pypdf`
- بيئة MiKTeX والخطوط المثبّتة نفسها المسجلة في أدلة OLP-0722

لا ينزّل البرنامج ملفات، ولا يشغّل Git، ولا يبحث في نظام الملفات. يجب أن
تكون كل التبعيات موجودة قبل التشغيل.

## التسلسل

يضبط `BUILD_SCREEN.ps1` القيم `SOURCE_DATE_EPOCH=1783874174` و
`FORCE_SOURCE_DATE=1` و`TZ=UTC` في عملية البناء فقط، ثم يعيد القيم السابقة.
يبني القارئ ثلاث مرات مع BibTeX بين التمريرين الأول والثاني، ثم يبني الملحق
مرتين مع AUX قارئ الشاشة.

بعد ذلك ينقل كل PDF خامًا إلى اسم `raw-before-link-repair.pdf`، ويتحقق من
هاشه المثبّت قبل أي إعادة كتابة. يشغّل أداة الإصلاح على الروابط ذات توقيع
تضخيم RTL المعروف فقط. تفشل الأداة عند أي رابط مجهول، وتثبت في إيصال JSON
أن التغييرات الوحيدة هي مصفوفات `/Rect` المحددة، وأن تيارات محتوى الصفحات
والنص المستخرج والبيانات الوصفية والوجهات والعلامات والخطوط وصناديق الصفحات
لم تتغير.

تنفيذ بناء نظيف والتحقق من الهاشات النهائية:

```powershell
pwsh -NoProfile -File .\build\BUILD_SCREEN.ps1 `
  -OutputDirectory <مجلد-نظيف-صريح>
```

القيم المتوقعة مضبوطة افتراضيًا في البرنامج. لا يُستخدم
`-StageReleaseAssets` إلا بعد نجاح جميع البوابات، ويرفض البرنامج الكتابة فوق
أصل إصدار موجود.

## بوابات القبول

- كل صفحة `960 × 540 pt`، و`CropBox = MediaBox`، ولا دوران أو تشفير.
- كتلة قراءة مركزية `744 × 468 bp` بهوامش جانبية `108 bp` وعمودية `36 bp`.
- خط أساسه 17 نقطة، وصفحة عنوان واحدة، وبداية المادة في الصفحة الثانية.
- 1542 صفحة و3000 رابط للقارئ؛ 209 صفحات و138 رابطًا للملحق.
- `/Fit` و`/OneColumn` و`/UseOutlines`.
- صفر مستطيلات روابط خارج الصفحة وصفر هدف رابط غير صالح.
- 137 تصحيح `/Rect` في القارئ و9 في الملحق، بلا أي تغيير دلالي آخر.
- غياب أخطاء LuaLaTeX/BibTeX، والمراجع والاستشهادات غير المعرّفة، والصناديق المفرطة المرئية، والقص، والمحارف المفقودة.
- تطابق هاشات المشغّلات وPDF الخام وPDF النهائي مع قائمة الإصدار.
- بقاء DOI الدقيق للنسخة خارج مشغّلات PDF.

الملفان غير موسومين بنيويًا، واستخراج الرياضيات والنص ثنائي الاتجاه غير كامل؛
لذلك لا ينشئ نجاح البناء ادعاء PDF/UA أو نفاذية أو مراجعة بشرية عربية.

## English descriptor

Build the unchanged 722-unit Arabic source on exact 960 × 540 pages with
17-point base type and a centered 744 × 468 reading measure. The builder pins
the raw TeX hashes, applies a fail-closed RTL annotation-rectangle repair, and
then requires the final page, geometry, viewer, link-count, overflow, and
SHA-256 gates. The output is fixed-layout, untagged, and not PDF/UA certified.
