"""مولّد تلقائياً — مكتبة objsize لـ APL.

مكتبة objsize للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية objsize، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

OBJSIZE_FUNCS = {
    "وبجسيز_ترافيرس_افتراضي_جلب_ريفيرينتس": "objsize.traverse.default_get_referents",
    "وبجسيز_ترافيرس_بفس": "objsize.traverse_bfs",
    "وبجسيز_ترافيرس_ترافيرسال_كونتيكست": "objsize.traverse.TraversalContext",
    "وبجسيز_ترافيرس_ترافيرسال_كونتيكست_ترافيرس_بفس": "objsize.traverse.TraversalContext.traverse_bfs",
    "وبجسيز_ترافيرس_ترافيرسال_كونتيكست_ترافيرس_يكسكلوسيف_بفس": "objsize.traverse.TraversalContext.traverse_exclusive_bfs",
    "وبجسيز_ترافيرس_ترافيرسال_كونتيكست_جلب_ديب_حجم": "objsize.traverse.TraversalContext.get_deep_size",
    "وبجسيز_ترافيرس_ترافيرسال_كونتيكست_جلب_يكسكلوسيف_ديب_حجم": "objsize.traverse.TraversalContext.get_exclusive_deep_size",
    "وبجسيز_ترافيرس_ساف_هل_ينستانك": "objsize.traverse.safe_is_instance",
    "وبجسيز_ترافيرس_شاريد_وبجيكت_صفّي": "objsize.traverse.shared_object_filter",
    "وبجسيز_ترافيرس_شاريد_وبجيكت_ور_فونكتيون_صفّي": "objsize.traverse.shared_object_or_function_filter",
    "وبجسيز_ترافيرس_وبج_حجم_سيتينجس": "objsize.traverse.ObjSizeSettings",
    "وبجسيز_ترافيرس_وبج_حجم_سيتينجس_ترافيرس_بفس": "objsize.traverse.ObjSizeSettings.traverse_bfs",
    "وبجسيز_ترافيرس_وبج_حجم_سيتينجس_ترافيرس_يكسكلوسيف_بفس": "objsize.traverse.ObjSizeSettings.traverse_exclusive_bfs",
    "وبجسيز_ترافيرس_وبج_حجم_سيتينجس_جديد_كونتيكست": "objsize.traverse.ObjSizeSettings.new_context",
    "وبجسيز_ترافيرس_وبج_حجم_سيتينجس_جلب_ديب_حجم": "objsize.traverse.ObjSizeSettings.get_deep_size",
    "وبجسيز_ترافيرس_وبج_حجم_سيتينجس_جلب_يكسكلوسيف_ديب_حجم": "objsize.traverse.ObjSizeSettings.get_exclusive_deep_size",
    "وبجسيز_ترافيرس_وبج_حجم_سيتينجس_حدّث": "objsize.traverse.ObjSizeSettings.update",
    "وبجسيز_ترافيرس_وبج_حجم_سيتينجس_ريبلاك": "objsize.traverse.ObjSizeSettings.replace",
    "وبجسيز_ترافيرس_يكسكلوسيف_بفس": "objsize.traverse_exclusive_bfs",
    "وبجسيز_جلب_استثناء_ضبط": "objsize.get_exclude_set",
    "وبجسيز_جلب_ديب_حجم": "objsize.get_deep_size",
    "وبجسيز_جلب_يكسكلوسيف_ديب_حجم": "objsize.get_exclusive_deep_size",
}

OBJSIZE_CONSTS = {
}

IMPORT_MODULES = ['objsize', 'objsize.traverse']
IMPORT_CHECK = r"(?<![\w.])(?:objsize)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

OBJSIZE_HELP = [
    "# objsize - مكتبة objsize للغة APL",
]

_OBJSIZE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _objsize_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in OBJSIZE_CONSTS:
        return OBJSIZE_CONSTS[word]
    if word in OBJSIZE_FUNCS:
        return OBJSIZE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def OBJSIZE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _OBJSIZE_TOKEN.sub(_objsize_replace, text)
