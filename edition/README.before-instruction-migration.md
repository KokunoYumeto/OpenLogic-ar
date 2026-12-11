# Open Logic — العربية التراثية

## البناء والتصحيح

استنسخ هذا المستودع في locale/ar-classical داخل OpenLogic. تُنشئ الأوامر الآتية النص التام ونسخة التنقيح وفصلاً مفرداً. ولتصحيح ملفات content/ أرسل طلب دمج. وراجع TERMS.tsv في المصطلحات، أو افتح مسألة بعنوان «ينبغي أن يُترجم المصطلح X بلفظ Y».

```sh
latexmk open-logic-complete
latexmk open-logic-debug
cd content/sets-functions-relations/sets
latexmk -lualatex sets
latexmk -lualatex basics
```

