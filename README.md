# مكتبة hyperscript للغة APL

مكتبة hyperscript للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `hyperscript`.

## التثبيت

```
عمار مكتبة تحميل hyperscript
```

أو من داخل مشروعك:

```apl
استورد hyperscript
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `hyperscript`، فلازم تكون متسطبة:

```
pip install hyperscript
```

## الكلمات اللي بتضيفها

**8 عنصراً عربياً** (الدوال: 7، الثوابت: 1).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `هيبيرسكريبت_ساف` | `hyperscript.safe` | دالة |
| `هيبيرسكريبت_ه` | `hyperscript.h` | دالة |
| `هيبيرسكريبت_يليمينت_ساف_نص` | `hyperscript.element.SafeStr` | دالة |
| `هيبيرسكريبت_يليمينت_يليمينت` | `hyperscript.element.Element` | دالة |
| `هيبيرسكريبت_يليمينت_يليمينت_بارس_ارجس` | `hyperscript.element.Element.parse_args` | دالة |
| `هيبيرسكريبت_يليمينت_يليمينت_بارس_تاج` | `hyperscript.element.Element.parse_tag` | دالة |
| `هيبيرسكريبت_يليمينت_يليمينت_بارس_ستيل` | `hyperscript.element.Element.parse_style` | دالة |
| `هيبيرسكريبت_اوتويسكاب` | `hyperscript.AUTOESCAPE` | ثابت |
