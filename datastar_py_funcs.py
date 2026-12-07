"""مولّد تلقائياً — مكتبة datastar_py لـ APL.

مكتبة datastar_py للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية datastar_py، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

DATASTAR_PY_FUNCS = {
    "داتاستار_بي_اتريبوتيس_JS_يكسبريسيون": "datastar_py.attributes.JSExpression",
    "داتاستار_بي_اتريبوتيس_أساس_اتر": "datastar_py.attributes.BaseAttr",
    "داتاستار_بي_اتريبوتيس_اتريبوت_جينيراتور": "datastar_py.attributes.AttributeGenerator",
    "داتاستار_بي_اتريبوتيس_اتريبوت_جينيراتور_اتر": "datastar_py.attributes.AttributeGenerator.attr",
    "داتاستار_بي_اتريبوتيس_اتريبوت_جينيراتور_بريسيرف_اتر": "datastar_py.attributes.AttributeGenerator.preserve_attr",
    "داتاستار_بي_اتريبوتيس_اتريبوت_جينيراتور_بيند": "datastar_py.attributes.AttributeGenerator.bind",
    "داتاستار_بي_اتريبوتيس_اتريبوت_جينيراتور_ريبلاك_ورل": "datastar_py.attributes.AttributeGenerator.replace_url",
    "داتاستار_بي_اتريبوتيس_اتريبوت_جينيراتور_ريف": "datastar_py.attributes.AttributeGenerator.ref",
    "داتاستار_بي_اتريبوتيس_اتريبوت_جينيراتور_ستيل": "datastar_py.attributes.AttributeGenerator.style",
    "داتاستار_بي_اتريبوتيس_اتريبوت_جينيراتور_سيجنالس": "datastar_py.attributes.AttributeGenerator.signals",
    "داتاستار_بي_اتريبوتيس_اتريبوت_جينيراتور_شو": "datastar_py.attributes.AttributeGenerator.show",
    "داتاستار_بي_اتريبوتيس_اتريبوت_جينيراتور_عرض_ترانسيتيون": "datastar_py.attributes.AttributeGenerator.view_transition",
    "داتاستار_بي_اتريبوتيس_اتريبوت_جينيراتور_عند": "datastar_py.attributes.AttributeGenerator.on",
    "داتاستار_بي_اتريبوتيس_اتريبوت_جينيراتور_عند_راف": "datastar_py.attributes.AttributeGenerator.on_raf",
    "داتاستار_بي_اتريبوتيس_اتريبوت_جينيراتور_عند_ريسيز": "datastar_py.attributes.AttributeGenerator.on_resize",
    "داتاستار_بي_اتريبوتيس_اتريبوت_جينيراتور_عند_سيجنال_باتش": "datastar_py.attributes.AttributeGenerator.on_signal_patch",
    "داتاستار_بي_اتريبوتيس_اتريبوت_جينيراتور_عند_ينتيرسيكت": "datastar_py.attributes.AttributeGenerator.on_intersect",
    "داتاستار_بي_اتريبوتيس_اتريبوت_جينيراتور_عند_ينتيرفال": "datastar_py.attributes.AttributeGenerator.on_interval",
    "داتاستار_بي_اتريبوتيس_اتريبوت_جينيراتور_كلاس": "datastar_py.attributes.AttributeGenerator.class_",
    "داتاستار_بي_اتريبوتيس_اتريبوت_جينيراتور_كوستوم_فاليديتي": "datastar_py.attributes.AttributeGenerator.custom_validity",
    "داتاستار_بي_اتريبوتيس_اتريبوت_جينيراتور_كومبوتيد": "datastar_py.attributes.AttributeGenerator.computed",
    "داتاستار_بي_اتريبوتيس_اتريبوت_جينيراتور_نص": "datastar_py.attributes.AttributeGenerator.text",
    "داتاستار_بي_اتريبوتيس_اتريبوت_جينيراتور_يفيكت": "datastar_py.attributes.AttributeGenerator.effect",
    "داتاستار_بي_اتريبوتيس_اتريبوت_جينيراتور_ينديكاتور": "datastar_py.attributes.AttributeGenerator.indicator",
    "داتاستار_بي_اتريبوتيس_اتريبوت_جينيراتور_ينيت": "datastar_py.attributes.AttributeGenerator.init",
    "داتاستار_بي_اتريبوتيس_اكتيون_جينيراتور": "datastar_py.attributes.ActionGenerator",
    "داتاستار_بي_اتريبوتيس_اكتيون_جينيراتور_احذف": "datastar_py.attributes.ActionGenerator.delete",
    "داتاستار_بي_اتريبوتيس_اكتيون_جينيراتور_اطّلع": "datastar_py.attributes.ActionGenerator.peek",
    "داتاستار_بي_اتريبوتيس_اكتيون_جينيراتور_باتش": "datastar_py.attributes.ActionGenerator.patch",
    "داتاستار_بي_اتريبوتيس_اكتيون_جينيراتور_بوت": "datastar_py.attributes.ActionGenerator.put",
    "داتاستار_بي_اتريبوتيس_اكتيون_جينيراتور_بوست": "datastar_py.attributes.ActionGenerator.post",
    "داتاستار_بي_اتريبوتيس_اكتيون_جينيراتور_توجل_كل": "datastar_py.attributes.ActionGenerator.toggle_all",
    "داتاستار_بي_اتريبوتيس_اكتيون_جينيراتور_جلب": "datastar_py.attributes.ActionGenerator.get",
    "داتاستار_بي_اتريبوتيس_اكتيون_جينيراتور_ضبط_كل": "datastar_py.attributes.ActionGenerator.set_all",
    "داتاستار_بي_اتريبوتيس_بيرسيست_اتر": "datastar_py.attributes.PersistAttr",
    "داتاستار_بي_اتريبوتيس_بيند_اتر": "datastar_py.attributes.BindAttr",
    "داتاستار_بي_اتريبوتيس_بيند_اتر_بروب": "datastar_py.attributes.BindAttr.prop",
    "داتاستار_بي_اتريبوتيس_بيند_اتر_يفينت": "datastar_py.attributes.BindAttr.event",
    "داتاستار_بي_اتريبوتيس_تأخير_مود": "datastar_py.attributes.DelayMod",
    "داتاستار_بي_اتريبوتيس_تأخير_مود_تأخير": "datastar_py.attributes.DelayMod.delay",
    "داتاستار_بي_اتريبوتيس_تيمينج_مود": "datastar_py.attributes.TimingMod",
    "داتاستار_بي_اتريبوتيس_تيمينج_مود_ثروتل": "datastar_py.attributes.TimingMod.throttle",
    "داتاستار_بي_اتريبوتيس_تيمينج_مود_ديباونك": "datastar_py.attributes.TimingMod.debounce",
    "داتاستار_بي_اتريبوتيس_جافاسكريبت": "datastar_py.attributes.javascript",
    "داتاستار_بي_اتريبوتيس_جسون_سيجنالس_اتر": "datastar_py.attributes.JsonSignalsAttr",
    "داتاستار_بي_اتريبوتيس_سكرول_ينتو_عرض_اتر": "datastar_py.attributes.ScrollIntoViewAttr",
    "داتاستار_بي_اتريبوتيس_سيجنالس_اتر": "datastar_py.attributes.SignalsAttr",
    "داتاستار_بي_اتريبوتيس_عند_اتر": "datastar_py.attributes.OnAttr",
    "داتاستار_بي_اتريبوتيس_عند_راف_اتر": "datastar_py.attributes.OnRafAttr",
    "داتاستار_بي_اتريبوتيس_عند_ريسيز_اتر": "datastar_py.attributes.OnResizeAttr",
    "داتاستار_بي_اتريبوتيس_عند_سيجنال_باتش_اتر": "datastar_py.attributes.OnSignalPatchAttr",
    "داتاستار_بي_اتريبوتيس_عند_سيجنال_باتش_اتر_صفّي": "datastar_py.attributes.OnSignalPatchAttr.filter",
    "داتاستار_بي_اتريبوتيس_عند_ينتيرسيكت_اتر": "datastar_py.attributes.OnIntersectAttr",
    "داتاستار_بي_اتريبوتيس_عند_ينتيرسيكت_اتر_ثريشولد": "datastar_py.attributes.OnIntersectAttr.threshold",
    "داتاستار_بي_اتريبوتيس_عند_ينتيرفال_اتر": "datastar_py.attributes.OnIntervalAttr",
    "داتاستار_بي_اتريبوتيس_عند_ينتيرفال_اتر_دوراتيون": "datastar_py.attributes.OnIntervalAttr.duration",
    "داتاستار_بي_اتريبوتيس_فيوترانسيتيون_مود": "datastar_py.attributes.ViewtransitionMod",
    "داتاستار_بي_اتريبوتيس_كويري_نص_اتر": "datastar_py.attributes.QueryStringAttr",
    "داتاستار_بي_اتريبوتيس_يجنور_اتر": "datastar_py.attributes.IgnoreAttr",
    "داتاستار_بي_اتريبوتيس_ينيت_اتر": "datastar_py.attributes.InitAttr",
    "داتاستار_بي_دجانجو_اقرأ_سيجنالس": "datastar_py.django.read_signals",
    "داتاستار_بي_دجانجو_داتاستار_ريسبونس": "datastar_py.django.DatastarResponse",
    "داتاستار_بي_دجانجو_داتاستار_ريسبونس_2": "datastar_py.django.datastar_response",
    "داتاستار_بي_س_داتاستار_يفينت": "datastar_py.sse.DatastarEvent",
    "داتاستار_بي_س_سيرفير_سينت_يفينت_جينيراتور": "datastar_py.sse.ServerSentEventGenerator",
    "داتاستار_بي_س_سيرفير_سينت_يفينت_جينيراتور_احذف_يليمينتس": "datastar_py.sse.ServerSentEventGenerator.remove_elements",
    "داتاستار_بي_س_سيرفير_سينت_يفينت_جينيراتور_باتش_سيجنالس": "datastar_py.sse.ServerSentEventGenerator.patch_signals",
    "داتاستار_بي_س_سيرفير_سينت_يفينت_جينيراتور_باتش_يليمينتس": "datastar_py.sse.ServerSentEventGenerator.patch_elements",
    "داتاستار_بي_س_سيرفير_سينت_يفينت_جينيراتور_ريديريكت": "datastar_py.sse.ServerSentEventGenerator.redirect",
    "داتاستار_بي_س_سيرفير_سينت_يفينت_جينيراتور_يكسيكوت_سكريبت": "datastar_py.sse.ServerSentEventGenerator.execute_script",
    "داتاستار_بي_ستارليت_اقرأ_سيجنالس": "datastar_py.starlette.read_signals",
    "داتاستار_بي_ستارليت_داتاستار_ريسبونس": "datastar_py.starlette.DatastarResponse",
    "داتاستار_بي_ستارليت_داتاستار_ريسبونس_2": "datastar_py.starlette.datastar_response",
    "داتاستار_بي_كونستس_نص_ينوم": "datastar_py.consts.StrEnum",
    "داتاستار_بي_كونستس_يفينت_نوع": "datastar_py.consts.EventType",
    "داتاستار_بي_كونستس_يليمينت_باتش_ناميسباك": "datastar_py.consts.ElementPatchNamespace",
    "داتاستار_بي_كونستس_يليمينت_باتش_نمط": "datastar_py.consts.ElementPatchMode",
}

DATASTAR_PY_CONSTS = {
    "داتاستار_بي_اتريبوتيس_TYPE_تشيكينج": "datastar_py.attributes.TYPE_CHECKING",
    "داتاستار_بي_ستارليت_TYPE_تشيكينج": "datastar_py.starlette.TYPE_CHECKING",
    "داتاستار_بي_كونستس_MODE_داتالين_ليتيرال": "datastar_py.consts.MODE_DATALINE_LITERAL",
    "داتاستار_بي_كونستس_ONLY_IF_ميسينج_داتالين_ليتيرال": "datastar_py.consts.ONLY_IF_MISSING_DATALINE_LITERAL",
    "داتاستار_بي_كونستس_USE_VIEW_ترانسيتيون_داتالين_ليتيرال": "datastar_py.consts.USE_VIEW_TRANSITION_DATALINE_LITERAL",
    "داتاستار_بي_كونستس_VIEW_ترانسيتيون_سيليكتور_داتالين_ليتيرال": "datastar_py.consts.VIEW_TRANSITION_SELECTOR_DATALINE_LITERAL",
    "داتاستار_بي_كونستس_افتراضي_PATCH_سيجنالس_ONLY_IF_ميسينج": "datastar_py.consts.DEFAULT_PATCH_SIGNALS_ONLY_IF_MISSING",
    "داتاستار_بي_كونستس_افتراضي_SSE_RETRY_دوراتيون": "datastar_py.consts.DEFAULT_SSE_RETRY_DURATION",
    "داتاستار_بي_كونستس_افتراضي_يليمينتس_USE_VIEW_ترانسيتيونس": "datastar_py.consts.DEFAULT_ELEMENTS_USE_VIEW_TRANSITIONS",
    "داتاستار_بي_كونستس_داتاستار_KEY": "datastar_py.consts.DATASTAR_KEY",
    "داتاستار_بي_كونستس_سيجنالس_داتالين_ليتيرال": "datastar_py.consts.SIGNALS_DATALINE_LITERAL",
    "داتاستار_بي_كونستس_سيليكتور_داتالين_ليتيرال": "datastar_py.consts.SELECTOR_DATALINE_LITERAL",
    "داتاستار_بي_كونستس_ناميسباك_داتالين_ليتيرال": "datastar_py.consts.NAMESPACE_DATALINE_LITERAL",
    "داتاستار_بي_كونستس_يفينت_نوع_PATCH_سيجنالس": "datastar_py.consts.EventType.PATCH_SIGNALS",
    "داتاستار_بي_كونستس_يفينت_نوع_PATCH_يليمينتس": "datastar_py.consts.EventType.PATCH_ELEMENTS",
    "داتاستار_بي_كونستس_يليمينت_باتش_ناميسباك_HTML": "datastar_py.consts.ElementPatchNamespace.HTML",
    "داتاستار_بي_كونستس_يليمينت_باتش_ناميسباك_SVG": "datastar_py.consts.ElementPatchNamespace.SVG",
    "داتاستار_بي_كونستس_يليمينت_باتش_ناميسباك_ماثمل": "datastar_py.consts.ElementPatchNamespace.MATHML",
    "داتاستار_بي_كونستس_يليمينت_باتش_نمط_AFTER": "datastar_py.consts.ElementPatchMode.AFTER",
    "داتاستار_بي_كونستس_يليمينت_باتش_نمط_INNER": "datastar_py.consts.ElementPatchMode.INNER",
    "داتاستار_بي_كونستس_يليمينت_باتش_نمط_OUTER": "datastar_py.consts.ElementPatchMode.OUTER",
    "داتاستار_بي_كونستس_يليمينت_باتش_نمط_ألحق": "datastar_py.consts.ElementPatchMode.APPEND",
    "داتاستار_بي_كونستس_يليمينت_باتش_نمط_احذف": "datastar_py.consts.ElementPatchMode.REMOVE",
    "داتاستار_بي_كونستس_يليمينت_باتش_نمط_بريبيند": "datastar_py.consts.ElementPatchMode.PREPEND",
    "داتاستار_بي_كونستس_يليمينت_باتش_نمط_ريبلاك": "datastar_py.consts.ElementPatchMode.REPLACE",
    "داتاستار_بي_كونستس_يليمينت_باتش_نمط_قبل": "datastar_py.consts.ElementPatchMode.BEFORE",
    "داتاستار_بي_كونستس_يليمينتس_داتالين_ليتيرال": "datastar_py.consts.ELEMENTS_DATALINE_LITERAL",
}

IMPORT_MODULES = ['datastar_py', 'datastar_py.attributes', 'datastar_py.consts', 'datastar_py.django', 'datastar_py.sse', 'datastar_py.starlette']
IMPORT_CHECK = r"(?<![\w.])(?:datastar_py)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

DATASTAR_PY_HELP = [
    "# datastar_py - مكتبة datastar_py للغة APL",
]

_DATASTAR_PY_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _datastar_py_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in DATASTAR_PY_CONSTS:
        return DATASTAR_PY_CONSTS[word]
    if word in DATASTAR_PY_FUNCS:
        return DATASTAR_PY_FUNCS[word] + (open_paren or "")
    return match.group(0)


def DATASTAR_PY_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _DATASTAR_PY_TOKEN.sub(_datastar_py_replace, text)
