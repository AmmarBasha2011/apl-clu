"""مولّد تلقائياً — مكتبة clu لـ APL.

مكتبة clu للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية clu، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

CLU_FUNCS = {
    "كلو_اسينكليب_اسينك_خطأ": "clu.asynclib.AsyncError",
    "كلو_اسينكليب_بول": "clu.asynclib.Pool",
    "كلو_اسينكليب_بول_أغلق": "clu.asynclib.Pool.close",
    "كلو_اسينكليب_بول_اربط": "clu.asynclib.Pool.join",
    "كلو_اسينكليب_بول_امسح_يرورس": "clu.asynclib.Pool.clear_errors",
    "كلو_اسينكليب_تيست_اسينك_وريتير_تيست": "clu.asynclib_test.AsyncWriterTest",
    "كلو_اسينكليب_تيست_اسينك_وريتير_تيست_تيست_اسينك_يكسيكوتيون": "clu.asynclib_test.AsyncWriterTest.test_async_execution",
    "كلو_اسينكليب_تيست_اسينك_وريتير_تيست_تيست_ريريس": "clu.asynclib_test.AsyncWriterTest.test_reraise",
    "كلو_اسينكليب_تيست_اسينك_وريتير_تيست_تيست_فلوش": "clu.asynclib_test.AsyncWriterTest.test_flush",
    "كلو_اسينكليب_تيست_اسينك_وريتير_تيست_تيست_كويوي_طول": "clu.asynclib_test.AsyncWriterTest.test_queue_length",
    "كلو_باراميتير_وفيرفيو_تيست_CNN": "clu.parameter_overview_test.CNN",
    "كلو_باراميتير_وفيرفيو_تيست_جاكس_باراميتير_وفيرفيو_تيست": "clu.parameter_overview_test.JaxParameterOverviewTest",
    "كلو_باراميتير_وفيرفيو_تيست_جاكس_باراميتير_وفيرفيو_تيست_تيست_برينتينج_منطقي": "clu.parameter_overview_test.JaxParameterOverviewTest.test_printing_bool",
    "كلو_باراميتير_وفيرفيو_تيست_جاكس_باراميتير_وفيرفيو_تيست_تيست_جلب_باراميتير_وفيرفيو": "clu.parameter_overview_test.JaxParameterOverviewTest.test_get_parameter_overview",
    "كلو_باراميتير_وفيرفيو_تيست_جاكس_باراميتير_وفيرفيو_تيست_تيست_جلب_باراميتير_وفيرفيو_شاب_دتيب_ستروكت": "clu.parameter_overview_test.JaxParameterOverviewTest.test_get_parameter_overview_shape_dtype_struct",
    "كلو_باراميتير_وفيرفيو_تيست_جاكس_باراميتير_وفيرفيو_تيست_تيست_جلب_باراميتير_وفيرفيو_يمبتي": "clu.parameter_overview_test.JaxParameterOverviewTest.test_get_parameter_overview_empty",
    "كلو_باراميتير_وفيرفيو_تيست_جاكس_باراميتير_وفيرفيو_تيست_تيست_عدد_باراميتيرس": "clu.parameter_overview_test.JaxParameterOverviewTest.test_count_parameters",
    "كلو_باراميتير_وفيرفيو_تيست_جاكس_باراميتير_وفيرفيو_تيست_تيست_عدد_باراميتيرس_يمبتي": "clu.parameter_overview_test.JaxParameterOverviewTest.test_count_parameters_empty",
    "كلو_باراميتير_وفيرفيو_جلب_باراميتير_وفيرفيو": "clu.parameter_overview.get_parameter_overview",
    "كلو_باراميتير_وفيرفيو_سجل_باراميتير_وفيرفيو": "clu.parameter_overview.log_parameter_overview",
    "كلو_باراميتير_وفيرفيو_سطّح_قاموس": "clu.parameter_overview.flatten_dict",
    "كلو_باراميتير_وفيرفيو_عدد_باراميتيرس": "clu.parameter_overview.count_parameters",
    "كلو_باراميتير_وفيرفيو_ماك_تابل": "clu.parameter_overview.make_table",
    "كلو_بروفيلير_إيقاف": "clu.profiler.stop",
    "كلو_بروفيلير_بدء": "clu.profiler.start",
    "كلو_بروفيلير_كوليكت": "clu.profiler.collect",
    "كلو_بلاتفورم_لوكال_لوكال_ورك_ونيت": "clu.platform.local.LocalWorkUnit",
    "كلو_بلاتفورم_لوكال_لوكال_ورك_ونيت_إنشاء_ارتيفاكت": "clu.platform.local.LocalWorkUnit.create_artifact",
    "كلو_بلاتفورم_لوكال_لوكال_ورك_ونيت_ضبط_تاسك_ستاتوس": "clu.platform.local.LocalWorkUnit.set_task_status",
    "كلو_بلاتفورم_لوكال_لوكال_ورك_ونيت_ضبط_نوتيس": "clu.platform.local.LocalWorkUnit.set_notes",
    "كلو_بلاتفورم_ورك_ونيت": "clu.platform.work_unit",
    "كلو_بلاتفورم_ينتيرفاك_ارتيفاكت_نوع": "clu.platform.interface.ArtifactType",
    "كلو_بلاتفورم_ينتيرفاك_ورك_ونيت": "clu.platform.interface.WorkUnit",
    "كلو_بلاتفورم_ينتيرفاك_ورك_ونيت_إنشاء_ارتيفاكت": "clu.platform.interface.WorkUnit.create_artifact",
    "كلو_بلاتفورم_ينتيرفاك_ورك_ونيت_ضبط_تاسك_ستاتوس": "clu.platform.interface.WorkUnit.set_task_status",
    "كلو_بلاتفورم_ينتيرفاك_ورك_ونيت_ضبط_نوتيس": "clu.platform.interface.WorkUnit.set_notes",
    "كلو_بيانات_داتاسيت_مكرر_اري_سبيك": "clu.data.dataset_iterator.ArraySpec",
    "كلو_بيانات_داتاسيت_مكرر_تف_داتاسيت_مكرر": "clu.data.dataset_iterator.TfDatasetIterator",
    "كلو_بيانات_داتاسيت_مكرر_تف_داتاسيت_مكرر_جلب_التالي": "clu.data.dataset_iterator.TfDatasetIterator.get_next",
    "كلو_بيانات_داتاسيت_مكرر_تف_داتاسيت_مكرر_ريستور": "clu.data.dataset_iterator.TfDatasetIterator.restore",
    "كلو_بيانات_داتاسيت_مكرر_تف_داتاسيت_مكرر_ريسيت": "clu.data.dataset_iterator.TfDatasetIterator.reset",
    "كلو_بيانات_داتاسيت_مكرر_تف_داتاسيت_مكرر_ساف": "clu.data.dataset_iterator.TfDatasetIterator.save",
    "كلو_بيانات_داتاسيت_مكرر_داتاسيت_مكرر": "clu.data.dataset_iterator.DatasetIterator",
    "كلو_بيانات_داتاسيت_مكرر_داتاسيت_مكرر_جلب_التالي": "clu.data.dataset_iterator.DatasetIterator.get_next",
    "كلو_بيانات_داتاسيت_مكرر_داتاسيت_مكرر_حمّل": "clu.data.dataset_iterator.DatasetIterator.load",
    "كلو_بيانات_داتاسيت_مكرر_داتاسيت_مكرر_ريستور": "clu.data.dataset_iterator.DatasetIterator.restore",
    "كلو_بيانات_داتاسيت_مكرر_داتاسيت_مكرر_ريسيت": "clu.data.dataset_iterator.DatasetIterator.reset",
    "كلو_بيانات_داتاسيت_مكرر_داتاسيت_مكرر_ساف": "clu.data.dataset_iterator.DatasetIterator.save",
    "كلو_بيانات_داتاسيت_مكرر_قابل_للاطلاع_داتاسيت_مكرر": "clu.data.dataset_iterator.PeekableDatasetIterator",
    "كلو_بيانات_داتاسيت_مكرر_قابل_للاطلاع_داتاسيت_مكرر_اطّلع": "clu.data.dataset_iterator.PeekableDatasetIterator.peek",
    "كلو_بيانات_داتاسيت_مكرر_قابل_للاطلاع_داتاسيت_مكرر_اطّلع_اسينك": "clu.data.dataset_iterator.PeekableDatasetIterator.peek_async",
    "كلو_بيانات_داتاسيت_مكرر_قابل_للاطلاع_داتاسيت_مكرر_ريستور": "clu.data.dataset_iterator.PeekableDatasetIterator.restore",
    "كلو_بيانات_داتاسيت_مكرر_قابل_للاطلاع_داتاسيت_مكرر_ريسيت": "clu.data.dataset_iterator.PeekableDatasetIterator.reset",
    "كلو_بيانات_داتاسيت_مكرر_قابل_للاطلاع_داتاسيت_مكرر_ساف": "clu.data.dataset_iterator.PeekableDatasetIterator.save",
    "كلو_قيم_اوديو": "clu.values.Audio",
    "كلو_قيم_سكالار": "clu.values.Scalar",
    "كلو_قيم_سوماري": "clu.values.Summary",
    "كلو_قيم_قيمة": "clu.values.Value",
    "كلو_قيم_نص": "clu.values.Text",
    "كلو_قيم_هيبير_بارام": "clu.values.HyperParam",
    "كلو_قيم_هيستوجرام": "clu.values.Histogram",
    "كلو_قيم_يماج": "clu.values.Image",
    "كلو_ميتريكس_آخر_قيمة": "clu.metrics.LastValue",
    "كلو_ميتريكس_آخر_قيمة_ريبلاك": "clu.metrics.LastValue.replace",
    "كلو_ميتريكس_آخر_قيمة_فروم_موديل_اوتبوت": "clu.metrics.LastValue.from_model_output",
    "كلو_ميتريكس_آخر_قيمة_كومبوت": "clu.metrics.LastValue.compute",
    "كلو_ميتريكس_آخر_قيمة_ميرج": "clu.metrics.LastValue.merge",
    "كلو_ميتريكس_آخر_قيمة_يمبتي": "clu.metrics.LastValue.empty",
    "كلو_ميتريكس_اكوراسي": "clu.metrics.Accuracy",
    "كلو_ميتريكس_اكوراسي_ريبلاك": "clu.metrics.Accuracy.replace",
    "كلو_ميتريكس_اكوراسي_فروم_موديل_اوتبوت": "clu.metrics.Accuracy.from_model_output",
    "كلو_ميتريكس_ستد": "clu.metrics.Std",
    "كلو_ميتريكس_ستد_ريبلاك": "clu.metrics.Std.replace",
    "كلو_ميتريكس_ستد_فروم_موديل_اوتبوت": "clu.metrics.Std.from_model_output",
    "كلو_ميتريكس_ستد_كومبوت": "clu.metrics.Std.compute",
    "كلو_ميتريكس_ستد_ميرج": "clu.metrics.Std.merge",
    "كلو_ميتريكس_ستد_يمبتي": "clu.metrics.Std.empty",
    "كلو_ميتريكس_فروم_فون_كالابل": "clu.metrics.FromFunCallable",
    "كلو_ميتريكس_كوليكتينج_متري": "clu.metrics.CollectingMetric",
    "كلو_ميتريكس_كوليكتينج_متري_ريبلاك": "clu.metrics.CollectingMetric.replace",
    "كلو_ميتريكس_كوليكتينج_متري_ريدوك": "clu.metrics.CollectingMetric.reduce",
    "كلو_ميتريكس_كوليكتينج_متري_فروم_اوتبوتس": "clu.metrics.CollectingMetric.from_outputs",
    "كلو_ميتريكس_كوليكتينج_متري_كومبوت": "clu.metrics.CollectingMetric.compute",
    "كلو_ميتريكس_كوليكتينج_متري_ميرج": "clu.metrics.CollectingMetric.merge",
    "كلو_ميتريكس_كوليكتينج_متري_يمبتي": "clu.metrics.CollectingMetric.empty",
    "كلو_ميتريكس_كوليكتيون": "clu.metrics.Collection",
    "كلو_ميتريكس_كوليكتيون_إنشاء": "clu.metrics.Collection.create",
    "كلو_ميتريكس_كوليكتيون_إنشاء_كوليكتيون": "clu.metrics.Collection.create_collection",
    "كلو_ميتريكس_كوليكتيون_جاثير_فروم_موديل_اوتبوت": "clu.metrics.Collection.gather_from_model_output",
    "كلو_ميتريكس_كوليكتيون_ريبلاك": "clu.metrics.Collection.replace",
    "كلو_ميتريكس_كوليكتيون_ريدوك": "clu.metrics.Collection.reduce",
    "كلو_ميتريكس_كوليكتيون_سينجل_فروم_موديل_اوتبوت": "clu.metrics.Collection.single_from_model_output",
    "كلو_ميتريكس_كوليكتيون_كومبوت": "clu.metrics.Collection.compute",
    "كلو_ميتريكس_كوليكتيون_كومبوت_قيم": "clu.metrics.Collection.compute_values",
    "كلو_ميتريكس_كوليكتيون_ميرج": "clu.metrics.Collection.merge",
    "كلو_ميتريكس_كوليكتيون_ونريبليكات": "clu.metrics.Collection.unreplicate",
    "كلو_ميتريكس_كوليكتيون_يمبتي": "clu.metrics.Collection.empty",
    "كلو_ميتريكس_متري": "clu.metrics.Metric",
    "كلو_ميتريكس_متري_ريدوك": "clu.metrics.Metric.reduce",
    "كلو_ميتريكس_متري_فروم_اوتبوت": "clu.metrics.Metric.from_output",
    "كلو_ميتريكس_متري_فروم_فون": "clu.metrics.Metric.from_fun",
    "كلو_ميتريكس_متري_فروم_موديل_اوتبوت": "clu.metrics.Metric.from_model_output",
    "كلو_ميتريكس_متري_كومبوت": "clu.metrics.Metric.compute",
    "كلو_ميتريكس_متري_كومبوت_قيمة": "clu.metrics.Metric.compute_value",
    "كلو_ميتريكس_متري_ميرج": "clu.metrics.Metric.merge",
    "كلو_ميتريكس_متري_يمبتي": "clu.metrics.Metric.empty",
    "كلو_ميتريكس_متوسط": "clu.metrics.Average",
    "كلو_ميتريكس_متوسط_ريبلاك": "clu.metrics.Average.replace",
    "كلو_ميتريكس_متوسط_فروم_موديل_اوتبوت": "clu.metrics.Average.from_model_output",
    "كلو_ميتريكس_متوسط_كومبوت": "clu.metrics.Average.compute",
    "كلو_ميتريكس_متوسط_ميرج": "clu.metrics.Average.merge",
    "كلو_ميتريكس_متوسط_يمبتي": "clu.metrics.Average.empty",
    "كلو_ينتيرنال_وتيلس_تشيك_بارام": "clu.internal.utils.check_param",
    "كلو_ينتيرنال_وتيلس_تيست_تيست_خطأ": "clu.internal.utils_test.TestError",
    "كلو_ينتيرنال_وتيلس_تيست_هيلبيرس_تيست": "clu.internal.utils_test.HelpersTest",
    "كلو_ينتيرنال_وتيلس_تيست_هيلبيرس_تيست_تيست_تشيك_بارام": "clu.internal.utils_test.HelpersTest.test_check_param",
    "كلو_ينتيرنال_وتيلس_تيست_هيلبيرس_تيست_تيست_سجل_اكتيفيتي": "clu.internal.utils_test.HelpersTest.test_log_activity",
    "كلو_ينتيرنال_وتيلس_تيست_هيلبيرس_تيست_تيست_سجل_اكتيفيتي_فيلس": "clu.internal.utils_test.HelpersTest.test_log_activity_fails",
    "كلو_ينتيرنال_وتيلس_تيست_هيلبيرس_تيست_تيست_سطّح_قاموس": "clu.internal.utils_test.HelpersTest.test_flatten_dict",
    "كلو_ينتيرنال_وتيلس_تيست_هيلبيرس_تيست_تيست_لوجيد_ويث": "clu.internal.utils_test.HelpersTest.test_logged_with",
    "كلو_ينتيرنال_وتيلس_تيست_هيلبيرس_تيست_تيست_لوجيد_ويث_فيلس": "clu.internal.utils_test.HelpersTest.test_logged_with_fails",
    "كلو_ينتيرنال_وتيلس_سجل_اكتيفيتي": "clu.internal.utils.log_activity",
    "كلو_ينتيرنال_وتيلس_سطّح_قاموس": "clu.internal.utils.flatten_dict",
    "كلو_ينتيرنال_وتيلس_لوجيد_ويث": "clu.internal.utils.logged_with",
}

CLU_CONSTS = {
    "كلو_باراميتير_وفيرفيو_تيست_EMPTY_باراميتير_وفيرفيو": "clu.parameter_overview_test.EMPTY_PARAMETER_OVERVIEW",
    "كلو_باراميتير_وفيرفيو_تيست_FLAX_كونف2د_باراميتير_وفيرفيو": "clu.parameter_overview_test.FLAX_CONV2D_PARAMETER_OVERVIEW",
    "كلو_باراميتير_وفيرفيو_تيست_FLAX_كونف2د_باراميتير_وفيرفيو_WITH_STATS": "clu.parameter_overview_test.FLAX_CONV2D_PARAMETER_OVERVIEW_WITH_STATS",
    "كلو_باراميتير_وفيرفيو_تيست_FLAX_كونف2د_باراميتير_وفيرفيو_WITH_STATS_AND_شاردينج": "clu.parameter_overview_test.FLAX_CONV2D_PARAMETER_OVERVIEW_WITH_STATS_AND_SHARDING",
    "كلو_باراميتير_وفيرفيو_تيست_FLAX_كونف2د_باراميتير_وفيرفيو_WITH_شاردينج": "clu.parameter_overview_test.FLAX_CONV2D_PARAMETER_OVERVIEW_WITH_SHARDING",
    "كلو_باراميتير_وفيرفيو_تيست_FLAX_كونف2د_مابينج_باراميتير_وفيرفيو_WITH_STATS": "clu.parameter_overview_test.FLAX_CONV2D_MAPPING_PARAMETER_OVERVIEW_WITH_STATS",
}

IMPORT_MODULES = ['clu', 'clu.asynclib', 'clu.asynclib_test', 'clu.data.dataset_iterator', 'clu.internal.utils', 'clu.internal.utils_test', 'clu.metrics', 'clu.parameter_overview', 'clu.parameter_overview_test', 'clu.platform', 'clu.platform.interface', 'clu.platform.local', 'clu.profiler', 'clu.values']
IMPORT_CHECK = r"(?<![\w.])(?:clu)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

CLU_HELP = [
    "# clu - مكتبة clu للغة APL",
]

_CLU_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _clu_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in CLU_CONSTS:
        return CLU_CONSTS[word]
    if word in CLU_FUNCS:
        return CLU_FUNCS[word] + (open_paren or "")
    return match.group(0)


def CLU_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _CLU_TOKEN.sub(_clu_replace, text)
