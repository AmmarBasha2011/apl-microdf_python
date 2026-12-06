# مكتبة microdf_python للغة APL

مكتبة microdf للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `microdf`.

## التثبيت

```
عمار مكتبة تحميل microdf_python
```

أو من داخل مشروعك:

```apl
استورد microdf
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `microdf`، فلازم تكون متسطبة:

```
pip install microdf-python
```

## الكلمات اللي بتضيفها

**67 عنصراً عربياً** (الدوال: 67، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `ميكرودف_ريبليكاتيون_ريبليكات_ستاندارد_خطأ` | `microdf.replication.replicate_standard_error` | دالة |
| `ميكرودف_ريبليكاتيون_ريبليكات_فاريانك` | `microdf.replication.replicate_variance` | دالة |
| `ميكرودف_ميكروداتافرام_ميكرو_بيانات_فرام` | `microdf.microdataframe.MicroDataFrame` | دالة |
| `ميكرودف_ميكروداتافرام_ميكرو_بيانات_فرام_أسقط` | `microdf.microdataframe.MicroDataFrame.drop` | دالة |
| `ميكرودف_ميكروداتافرام_ميكرو_بيانات_فرام_استيب` | `microdf.microdataframe.MicroDataFrame.astype` | دالة |
| `ميكرودف_ميكروداتافرام_ميكرو_بيانات_فرام_انسخ` | `microdf.microdataframe.MicroDataFrame.copy` | دالة |
| `ميكرودف_ميكروداتافرام_ميكرو_بيانات_فرام_بوفيرتي_جاب` | `microdf.microdataframe.MicroDataFrame.poverty_gap` | دالة |
| `ميكرودف_ميكروداتافرام_ميكرو_بيانات_فرام_بوفيرتي_عدد` | `microdf.microdataframe.MicroDataFrame.poverty_count` | دالة |
| `ميكرودف_ميكروداتافرام_ميكرو_بيانات_فرام_بوفيرتي_معدل` | `microdf.microdataframe.MicroDataFrame.poverty_rate` | دالة |
| `ميكرودف_ميكروداتافرام_ميكرو_بيانات_فرام_جراوبي` | `microdf.microdataframe.MicroDataFrame.groupby` | دالة |
| `ميكرودف_ميكروداتافرام_ميكرو_بيانات_فرام_جلب_ارجس_اس_ميكرو_سيريس` | `microdf.microdataframe.MicroDataFrame.get_args_as_micro_series` | دالة |
| `ميكرودف_ميكروداتافرام_ميكرو_بيانات_فرام_جمّع_حسب` | `microdf.microdataframe.MicroDataFrameGroupBy` | دالة |
| `ميكرودف_ميكروداتافرام_ميكرو_بيانات_فرام_ديب_بوفيرتي_جاب` | `microdf.microdataframe.MicroDataFrame.deep_poverty_gap` | دالة |
| `ميكرودف_ميكروداتافرام_ميكرو_بيانات_فرام_ديب_بوفيرتي_معدل` | `microdf.microdataframe.MicroDataFrame.deep_poverty_rate` | دالة |
| `ميكرودف_ميكروداتافرام_ميكرو_بيانات_فرام_ريسيت_فهرس` | `microdf.microdataframe.MicroDataFrame.reset_index` | دالة |
| `ميكرودف_ميكروداتافرام_ميكرو_بيانات_فرام_سكواريد_بوفيرتي_جاب` | `microdf.microdataframe.MicroDataFrame.squared_poverty_gap` | دالة |
| `ميكرودف_ميكروداتافرام_ميكرو_بيانات_فرام_ضبط_ويغت_كول` | `microdf.microdataframe.MicroDataFrame.set_weight_col` | دالة |
| `ميكرودف_ميكروداتافرام_ميكرو_بيانات_فرام_ضبط_ويغتس` | `microdf.microdataframe.MicroDataFrame.set_weights` | دالة |
| `ميكرودف_ميكروداتافرام_ميكرو_بيانات_فرام_كاتش_سيريس_ريلابس` | `microdf.microdataframe.MicroDataFrame.catch_series_relapse` | دالة |
| `ميكرودف_ميكروداتافرام_ميكرو_بيانات_فرام_كور` | `microdf.microdataframe.MicroDataFrame.corr` | دالة |
| `ميكرودف_ميكروداتافرام_ميكرو_بيانات_فرام_كوف` | `microdf.microdataframe.MicroDataFrame.cov` | دالة |
| `ميكرودف_ميكروداتافرام_ميكرو_بيانات_فرام_مجموع` | `microdf.microdataframe.MicroDataFrame.sum` | دالة |
| `ميكرودف_ميكروداتافرام_ميكرو_بيانات_فرام_ميرج` | `microdf.microdataframe.MicroDataFrame.merge` | دالة |
| `ميكرودف_ميكروداتافرام_ميكرو_بيانات_فرام_نوليفي_ويغتس` | `microdf.microdataframe.MicroDataFrame.nullify_weights` | دالة |
| `ميكرودف_ميكروداتافرام_ميكرو_بيانات_فرام_وفيريد_دف_فونكتيونس` | `microdf.microdataframe.MicroDataFrame.override_df_functions` | دالة |
| `ميكرودف_ميكروداتافرام_ميكرو_بيانات_فرام_يكوالس` | `microdf.microdataframe.MicroDataFrame.equals` | دالة |
| `ميكرودف_ميكروسيريس_ميكرو_سيريس` | `microdf.microseries.MicroSeries` | دالة |
| `ميكرودف_ميكروسيريس_ميكرو_سيريس_إلى_نومبي` | `microdf.microseries.MicroSeries.to_numpy` | دالة |
| `ميكرودف_ميكروسيريس_ميكرو_سيريس_استيب` | `microdf.microseries.MicroSeries.astype` | دالة |
| `ميكرودف_ميكروسيريس_ميكرو_سيريس_انسخ` | `microdf.microseries.MicroSeries.copy` | دالة |
| `ميكرودف_ميكروسيريس_ميكرو_سيريس_بوتوم_50_بكت_شار` | `microdf.microseries.MicroSeries.bottom_50_pct_share` | دالة |
| `ميكرودف_ميكروسيريس_ميكرو_سيريس_بوتوم_كس_بكت_شار` | `microdf.microseries.MicroSeries.bottom_x_pct_share` | دالة |
| `ميكرودف_ميكروسيريس_ميكرو_سيريس_بيرسينتيل_رانك` | `microdf.microseries.MicroSeries.percentile_rank` | دالة |
| `ميكرودف_ميكروسيريس_ميكرو_سيريس_ت_10_ب_50` | `microdf.microseries.MicroSeries.t10_b50` | دالة |
| `ميكرودف_ميكروسيريس_ميكرو_سيريس_توب_0_1_بكت_شار` | `microdf.microseries.MicroSeries.top_0_1_pct_share` | دالة |
| `ميكرودف_ميكروسيريس_ميكرو_سيريس_توب_10_بكت_شار` | `microdf.microseries.MicroSeries.top_10_pct_share` | دالة |
| `ميكرودف_ميكروسيريس_ميكرو_سيريس_توب_1_بكت_شار` | `microdf.microseries.MicroSeries.top_1_pct_share` | دالة |
| `ميكرودف_ميكروسيريس_ميكرو_سيريس_توب_50_بكت_شار` | `microdf.microseries.MicroSeries.top_50_pct_share` | دالة |
| `ميكرودف_ميكروسيريس_ميكرو_سيريس_توب_كس_بكت_شار` | `microdf.microseries.MicroSeries.top_x_pct_share` | دالة |
| `ميكرودف_ميكروسيريس_ميكرو_سيريس_جراوبي` | `microdf.microseries.MicroSeries.groupby` | دالة |
| `ميكرودف_ميكروسيريس_ميكرو_سيريس_جمّع_حسب` | `microdf.microseries.MicroSeriesGroupBy` | دالة |
| `ميكرودف_ميكروسيريس_ميكرو_سيريس_جيني` | `microdf.microseries.MicroSeries.gini` | دالة |
| `ميكرودف_ميكروسيريس_ميكرو_سيريس_ديسيل_رانك` | `microdf.microseries.MicroSeries.decile_rank` | دالة |
| `ميكرودف_ميكروسيريس_ميكرو_سيريس_رانك` | `microdf.microseries.MicroSeries.rank` | دالة |
| `ميكرودف_ميكروسيريس_ميكرو_سيريس_راوند` | `microdf.microseries.MicroSeries.round` | دالة |
| `ميكرودف_ميكروسيريس_ميكرو_سيريس_ريبليكات_ستاندارد_خطأ` | `microdf.microseries.MicroSeries.replicate_standard_error` | دالة |
| `ميكرودف_ميكروسيريس_ميكرو_سيريس_ستد` | `microdf.microseries.MicroSeries.std` | دالة |
| `ميكرودف_ميكروسيريس_ميكرو_سيريس_سقرت` | `microdf.microseries.MicroSeries.sqrt` | دالة |
| `ميكرودف_ميكروسيريس_ميكرو_سيريس_سكالار_فونكتيون` | `microdf.microseries.MicroSeries.scalar_function` | دالة |
| `ميكرودف_ميكروسيريس_ميكرو_سيريس_ضبط_ويغتس` | `microdf.microseries.MicroSeries.set_weights` | دالة |
| `ميكرودف_ميكروسيريس_ميكرو_سيريس_عدد` | `microdf.microseries.MicroSeries.count` | دالة |
| `ميكرودف_ميكروسيريس_ميكرو_سيريس_فار` | `microdf.microseries.MicroSeries.var` | دالة |
| `ميكرودف_ميكروسيريس_ميكرو_سيريس_فيكتور_فونكتيون` | `microdf.microseries.MicroSeries.vector_function` | دالة |
| `ميكرودف_ميكروسيريس_ميكرو_سيريس_كرر` | `microdf.microseries.MicroSeries.repeat` | دالة |
| `ميكرودف_ميكروسيريس_ميكرو_سيريس_كليب` | `microdf.microseries.MicroSeries.clip` | دالة |
| `ميكرودف_ميكروسيريس_ميكرو_سيريس_كوارتيل_رانك` | `microdf.microseries.MicroSeries.quartile_rank` | دالة |
| `ميكرودف_ميكروسيريس_ميكرو_سيريس_كوانتيل` | `microdf.microseries.MicroSeries.quantile` | دالة |
| `ميكرودف_ميكروسيريس_ميكرو_سيريس_كور` | `microdf.microseries.MicroSeries.corr` | دالة |
| `ميكرودف_ميكروسيريس_ميكرو_سيريس_كوف` | `microdf.microseries.MicroSeries.cov` | دالة |
| `ميكرودف_ميكروسيريس_ميكرو_سيريس_كومسوم` | `microdf.microseries.MicroSeries.cumsum` | دالة |
| `ميكرودف_ميكروسيريس_ميكرو_سيريس_كوينتيل_رانك` | `microdf.microseries.MicroSeries.quintile_rank` | دالة |
| `ميكرودف_ميكروسيريس_ميكرو_سيريس_متوسط` | `microdf.microseries.MicroSeries.mean` | دالة |
| `ميكرودف_ميكروسيريس_ميكرو_سيريس_مجموع` | `microdf.microseries.MicroSeries.sum` | دالة |
| `ميكرودف_ميكروسيريس_ميكرو_سيريس_نوليفي_ويغتس` | `microdf.microseries.MicroSeries.nullify_weights` | دالة |
| `ميكرودف_ميكروسيريس_ميكرو_سيريس_وسيط` | `microdf.microseries.MicroSeries.median` | دالة |
| `ميكرودف_ميكروسيريس_ميكرو_سيريس_ويغت` | `microdf.microseries.MicroSeries.weight` | دالة |
| `ميكرودف_ميكروسيريس_ميكرو_سيريس_يكوالس` | `microdf.microseries.MicroSeries.equals` | دالة |
