"""مولّد تلقائياً — مكتبة openbb_derivatives لـ APL.

مكتبة openbb_derivatives للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية openbb_derivatives، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

OPENBB_DERIVATIVES_FUNCS = {
    "وبينب_ديريفاتيفيس_خيارات_خيارات_راوتير_سورفاك": "openbb_derivatives.options.options_router.surface",
    "وبينب_ديريفاتيفيس_ديريفاتيفيس_عروض_ديريفاتيفيس_عروض": "openbb_derivatives.derivatives_views.DerivativesViews",
    "وبينب_ديريفاتيفيس_ديريفاتيفيس_عروض_ديريفاتيفيس_عروض_ديريفاتيفيس_خيارات_سورفاك": "openbb_derivatives.derivatives_views.DerivativesViews.derivatives_options_surface",
    "وبينب_ديريفاتيفيس_ديريفاتيفيس_عروض_ديريفاتيفيس_عروض_ديريفاتيفيس_فوتوريس_كورف": "openbb_derivatives.derivatives_views.DerivativesViews.derivatives_futures_curve",
    "وبينب_ديريفاتيفيس_ديريفاتيفيس_عروض_ديريفاتيفيس_عروض_ديريفاتيفيس_فوتوريس_هيستوريكال": "openbb_derivatives.derivatives_views.DerivativesViews.derivatives_futures_historical",
}

OPENBB_DERIVATIVES_CONSTS = {
    "وبينب_ديريفاتيفيس_ديريفاتيفيس_عروض_TYPE_تشيكينج": "openbb_derivatives.derivatives_views.TYPE_CHECKING",
}

IMPORT_MODULES = ['openbb_derivatives', 'openbb_derivatives.derivatives_views', 'openbb_derivatives.options.options_router']
IMPORT_CHECK = r"(?<![\w.])(?:openbb_derivatives)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

OPENBB_DERIVATIVES_HELP = [
    "# openbb_derivatives - مكتبة openbb_derivatives للغة APL",
]

_OPENBB_DERIVATIVES_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _openbb_derivatives_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in OPENBB_DERIVATIVES_CONSTS:
        return OPENBB_DERIVATIVES_CONSTS[word]
    if word in OPENBB_DERIVATIVES_FUNCS:
        return OPENBB_DERIVATIVES_FUNCS[word] + (open_paren or "")
    return match.group(0)


def OPENBB_DERIVATIVES_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _OPENBB_DERIVATIVES_TOKEN.sub(_openbb_derivatives_replace, text)
