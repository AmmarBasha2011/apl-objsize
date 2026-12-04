# مكتبة objsize للغة APL

مكتبة objsize للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `objsize`.

## التثبيت

```
عمار مكتبة تحميل objsize
```

أو من داخل مشروعك:

```apl
استورد objsize
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `objsize`، فلازم تكون متسطبة:

```
pip install objsize
```

## الكلمات اللي بتضيفها

**22 عنصراً عربياً** (الدوال: 22، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `وبجسيز_ترافيرس_افتراضي_جلب_ريفيرينتس` | `objsize.traverse.default_get_referents` | دالة |
| `وبجسيز_ترافيرس_بفس` | `objsize.traverse_bfs` | دالة |
| `وبجسيز_ترافيرس_ترافيرسال_كونتيكست` | `objsize.traverse.TraversalContext` | دالة |
| `وبجسيز_ترافيرس_ترافيرسال_كونتيكست_ترافيرس_بفس` | `objsize.traverse.TraversalContext.traverse_bfs` | دالة |
| `وبجسيز_ترافيرس_ترافيرسال_كونتيكست_ترافيرس_يكسكلوسيف_بفس` | `objsize.traverse.TraversalContext.traverse_exclusive_bfs` | دالة |
| `وبجسيز_ترافيرس_ترافيرسال_كونتيكست_جلب_ديب_حجم` | `objsize.traverse.TraversalContext.get_deep_size` | دالة |
| `وبجسيز_ترافيرس_ترافيرسال_كونتيكست_جلب_يكسكلوسيف_ديب_حجم` | `objsize.traverse.TraversalContext.get_exclusive_deep_size` | دالة |
| `وبجسيز_ترافيرس_ساف_هل_ينستانك` | `objsize.traverse.safe_is_instance` | دالة |
| `وبجسيز_ترافيرس_شاريد_وبجيكت_صفّي` | `objsize.traverse.shared_object_filter` | دالة |
| `وبجسيز_ترافيرس_شاريد_وبجيكت_ور_فونكتيون_صفّي` | `objsize.traverse.shared_object_or_function_filter` | دالة |
| `وبجسيز_ترافيرس_وبج_حجم_سيتينجس` | `objsize.traverse.ObjSizeSettings` | دالة |
| `وبجسيز_ترافيرس_وبج_حجم_سيتينجس_ترافيرس_بفس` | `objsize.traverse.ObjSizeSettings.traverse_bfs` | دالة |
| `وبجسيز_ترافيرس_وبج_حجم_سيتينجس_ترافيرس_يكسكلوسيف_بفس` | `objsize.traverse.ObjSizeSettings.traverse_exclusive_bfs` | دالة |
| `وبجسيز_ترافيرس_وبج_حجم_سيتينجس_جديد_كونتيكست` | `objsize.traverse.ObjSizeSettings.new_context` | دالة |
| `وبجسيز_ترافيرس_وبج_حجم_سيتينجس_جلب_ديب_حجم` | `objsize.traverse.ObjSizeSettings.get_deep_size` | دالة |
| `وبجسيز_ترافيرس_وبج_حجم_سيتينجس_جلب_يكسكلوسيف_ديب_حجم` | `objsize.traverse.ObjSizeSettings.get_exclusive_deep_size` | دالة |
| `وبجسيز_ترافيرس_وبج_حجم_سيتينجس_حدّث` | `objsize.traverse.ObjSizeSettings.update` | دالة |
| `وبجسيز_ترافيرس_وبج_حجم_سيتينجس_ريبلاك` | `objsize.traverse.ObjSizeSettings.replace` | دالة |
| `وبجسيز_ترافيرس_يكسكلوسيف_بفس` | `objsize.traverse_exclusive_bfs` | دالة |
| `وبجسيز_جلب_استثناء_ضبط` | `objsize.get_exclude_set` | دالة |
| `وبجسيز_جلب_ديب_حجم` | `objsize.get_deep_size` | دالة |
| `وبجسيز_جلب_يكسكلوسيف_ديب_حجم` | `objsize.get_exclusive_deep_size` | دالة |
