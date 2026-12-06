"""مولّد تلقائياً — مكتبة microdf_python لـ APL.

مكتبة microdf للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية microdf، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

MICRODF_PYTHON_FUNCS = {
    "ميكرودف_ريبليكاتيون_ريبليكات_ستاندارد_خطأ": "microdf.replication.replicate_standard_error",
    "ميكرودف_ريبليكاتيون_ريبليكات_فاريانك": "microdf.replication.replicate_variance",
    "ميكرودف_ميكروداتافرام_ميكرو_بيانات_فرام": "microdf.microdataframe.MicroDataFrame",
    "ميكرودف_ميكروداتافرام_ميكرو_بيانات_فرام_أسقط": "microdf.microdataframe.MicroDataFrame.drop",
    "ميكرودف_ميكروداتافرام_ميكرو_بيانات_فرام_استيب": "microdf.microdataframe.MicroDataFrame.astype",
    "ميكرودف_ميكروداتافرام_ميكرو_بيانات_فرام_انسخ": "microdf.microdataframe.MicroDataFrame.copy",
    "ميكرودف_ميكروداتافرام_ميكرو_بيانات_فرام_بوفيرتي_جاب": "microdf.microdataframe.MicroDataFrame.poverty_gap",
    "ميكرودف_ميكروداتافرام_ميكرو_بيانات_فرام_بوفيرتي_عدد": "microdf.microdataframe.MicroDataFrame.poverty_count",
    "ميكرودف_ميكروداتافرام_ميكرو_بيانات_فرام_بوفيرتي_معدل": "microdf.microdataframe.MicroDataFrame.poverty_rate",
    "ميكرودف_ميكروداتافرام_ميكرو_بيانات_فرام_جراوبي": "microdf.microdataframe.MicroDataFrame.groupby",
    "ميكرودف_ميكروداتافرام_ميكرو_بيانات_فرام_جلب_ارجس_اس_ميكرو_سيريس": "microdf.microdataframe.MicroDataFrame.get_args_as_micro_series",
    "ميكرودف_ميكروداتافرام_ميكرو_بيانات_فرام_جمّع_حسب": "microdf.microdataframe.MicroDataFrameGroupBy",
    "ميكرودف_ميكروداتافرام_ميكرو_بيانات_فرام_ديب_بوفيرتي_جاب": "microdf.microdataframe.MicroDataFrame.deep_poverty_gap",
    "ميكرودف_ميكروداتافرام_ميكرو_بيانات_فرام_ديب_بوفيرتي_معدل": "microdf.microdataframe.MicroDataFrame.deep_poverty_rate",
    "ميكرودف_ميكروداتافرام_ميكرو_بيانات_فرام_ريسيت_فهرس": "microdf.microdataframe.MicroDataFrame.reset_index",
    "ميكرودف_ميكروداتافرام_ميكرو_بيانات_فرام_سكواريد_بوفيرتي_جاب": "microdf.microdataframe.MicroDataFrame.squared_poverty_gap",
    "ميكرودف_ميكروداتافرام_ميكرو_بيانات_فرام_ضبط_ويغت_كول": "microdf.microdataframe.MicroDataFrame.set_weight_col",
    "ميكرودف_ميكروداتافرام_ميكرو_بيانات_فرام_ضبط_ويغتس": "microdf.microdataframe.MicroDataFrame.set_weights",
    "ميكرودف_ميكروداتافرام_ميكرو_بيانات_فرام_كاتش_سيريس_ريلابس": "microdf.microdataframe.MicroDataFrame.catch_series_relapse",
    "ميكرودف_ميكروداتافرام_ميكرو_بيانات_فرام_كور": "microdf.microdataframe.MicroDataFrame.corr",
    "ميكرودف_ميكروداتافرام_ميكرو_بيانات_فرام_كوف": "microdf.microdataframe.MicroDataFrame.cov",
    "ميكرودف_ميكروداتافرام_ميكرو_بيانات_فرام_مجموع": "microdf.microdataframe.MicroDataFrame.sum",
    "ميكرودف_ميكروداتافرام_ميكرو_بيانات_فرام_ميرج": "microdf.microdataframe.MicroDataFrame.merge",
    "ميكرودف_ميكروداتافرام_ميكرو_بيانات_فرام_نوليفي_ويغتس": "microdf.microdataframe.MicroDataFrame.nullify_weights",
    "ميكرودف_ميكروداتافرام_ميكرو_بيانات_فرام_وفيريد_دف_فونكتيونس": "microdf.microdataframe.MicroDataFrame.override_df_functions",
    "ميكرودف_ميكروداتافرام_ميكرو_بيانات_فرام_يكوالس": "microdf.microdataframe.MicroDataFrame.equals",
    "ميكرودف_ميكروسيريس_ميكرو_سيريس": "microdf.microseries.MicroSeries",
    "ميكرودف_ميكروسيريس_ميكرو_سيريس_إلى_نومبي": "microdf.microseries.MicroSeries.to_numpy",
    "ميكرودف_ميكروسيريس_ميكرو_سيريس_استيب": "microdf.microseries.MicroSeries.astype",
    "ميكرودف_ميكروسيريس_ميكرو_سيريس_انسخ": "microdf.microseries.MicroSeries.copy",
    "ميكرودف_ميكروسيريس_ميكرو_سيريس_بوتوم_50_بكت_شار": "microdf.microseries.MicroSeries.bottom_50_pct_share",
    "ميكرودف_ميكروسيريس_ميكرو_سيريس_بوتوم_كس_بكت_شار": "microdf.microseries.MicroSeries.bottom_x_pct_share",
    "ميكرودف_ميكروسيريس_ميكرو_سيريس_بيرسينتيل_رانك": "microdf.microseries.MicroSeries.percentile_rank",
    "ميكرودف_ميكروسيريس_ميكرو_سيريس_ت_10_ب_50": "microdf.microseries.MicroSeries.t10_b50",
    "ميكرودف_ميكروسيريس_ميكرو_سيريس_توب_0_1_بكت_شار": "microdf.microseries.MicroSeries.top_0_1_pct_share",
    "ميكرودف_ميكروسيريس_ميكرو_سيريس_توب_10_بكت_شار": "microdf.microseries.MicroSeries.top_10_pct_share",
    "ميكرودف_ميكروسيريس_ميكرو_سيريس_توب_1_بكت_شار": "microdf.microseries.MicroSeries.top_1_pct_share",
    "ميكرودف_ميكروسيريس_ميكرو_سيريس_توب_50_بكت_شار": "microdf.microseries.MicroSeries.top_50_pct_share",
    "ميكرودف_ميكروسيريس_ميكرو_سيريس_توب_كس_بكت_شار": "microdf.microseries.MicroSeries.top_x_pct_share",
    "ميكرودف_ميكروسيريس_ميكرو_سيريس_جراوبي": "microdf.microseries.MicroSeries.groupby",
    "ميكرودف_ميكروسيريس_ميكرو_سيريس_جمّع_حسب": "microdf.microseries.MicroSeriesGroupBy",
    "ميكرودف_ميكروسيريس_ميكرو_سيريس_جيني": "microdf.microseries.MicroSeries.gini",
    "ميكرودف_ميكروسيريس_ميكرو_سيريس_ديسيل_رانك": "microdf.microseries.MicroSeries.decile_rank",
    "ميكرودف_ميكروسيريس_ميكرو_سيريس_رانك": "microdf.microseries.MicroSeries.rank",
    "ميكرودف_ميكروسيريس_ميكرو_سيريس_راوند": "microdf.microseries.MicroSeries.round",
    "ميكرودف_ميكروسيريس_ميكرو_سيريس_ريبليكات_ستاندارد_خطأ": "microdf.microseries.MicroSeries.replicate_standard_error",
    "ميكرودف_ميكروسيريس_ميكرو_سيريس_ستد": "microdf.microseries.MicroSeries.std",
    "ميكرودف_ميكروسيريس_ميكرو_سيريس_سقرت": "microdf.microseries.MicroSeries.sqrt",
    "ميكرودف_ميكروسيريس_ميكرو_سيريس_سكالار_فونكتيون": "microdf.microseries.MicroSeries.scalar_function",
    "ميكرودف_ميكروسيريس_ميكرو_سيريس_ضبط_ويغتس": "microdf.microseries.MicroSeries.set_weights",
    "ميكرودف_ميكروسيريس_ميكرو_سيريس_عدد": "microdf.microseries.MicroSeries.count",
    "ميكرودف_ميكروسيريس_ميكرو_سيريس_فار": "microdf.microseries.MicroSeries.var",
    "ميكرودف_ميكروسيريس_ميكرو_سيريس_فيكتور_فونكتيون": "microdf.microseries.MicroSeries.vector_function",
    "ميكرودف_ميكروسيريس_ميكرو_سيريس_كرر": "microdf.microseries.MicroSeries.repeat",
    "ميكرودف_ميكروسيريس_ميكرو_سيريس_كليب": "microdf.microseries.MicroSeries.clip",
    "ميكرودف_ميكروسيريس_ميكرو_سيريس_كوارتيل_رانك": "microdf.microseries.MicroSeries.quartile_rank",
    "ميكرودف_ميكروسيريس_ميكرو_سيريس_كوانتيل": "microdf.microseries.MicroSeries.quantile",
    "ميكرودف_ميكروسيريس_ميكرو_سيريس_كور": "microdf.microseries.MicroSeries.corr",
    "ميكرودف_ميكروسيريس_ميكرو_سيريس_كوف": "microdf.microseries.MicroSeries.cov",
    "ميكرودف_ميكروسيريس_ميكرو_سيريس_كومسوم": "microdf.microseries.MicroSeries.cumsum",
    "ميكرودف_ميكروسيريس_ميكرو_سيريس_كوينتيل_رانك": "microdf.microseries.MicroSeries.quintile_rank",
    "ميكرودف_ميكروسيريس_ميكرو_سيريس_متوسط": "microdf.microseries.MicroSeries.mean",
    "ميكرودف_ميكروسيريس_ميكرو_سيريس_مجموع": "microdf.microseries.MicroSeries.sum",
    "ميكرودف_ميكروسيريس_ميكرو_سيريس_نوليفي_ويغتس": "microdf.microseries.MicroSeries.nullify_weights",
    "ميكرودف_ميكروسيريس_ميكرو_سيريس_وسيط": "microdf.microseries.MicroSeries.median",
    "ميكرودف_ميكروسيريس_ميكرو_سيريس_ويغت": "microdf.microseries.MicroSeries.weight",
    "ميكرودف_ميكروسيريس_ميكرو_سيريس_يكوالس": "microdf.microseries.MicroSeries.equals",
}

MICRODF_PYTHON_CONSTS = {
}

IMPORT_MODULES = ['microdf', 'microdf.microdataframe', 'microdf.microseries', 'microdf.replication']
IMPORT_CHECK = r"(?<![\w.])(?:microdf)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

MICRODF_PYTHON_HELP = [
    "# microdf_python - مكتبة microdf للغة APL",
]

_MICRODF_PYTHON_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _microdf_python_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in MICRODF_PYTHON_CONSTS:
        return MICRODF_PYTHON_CONSTS[word]
    if word in MICRODF_PYTHON_FUNCS:
        return MICRODF_PYTHON_FUNCS[word] + (open_paren or "")
    return match.group(0)


def MICRODF_PYTHON_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _MICRODF_PYTHON_TOKEN.sub(_microdf_python_replace, text)
