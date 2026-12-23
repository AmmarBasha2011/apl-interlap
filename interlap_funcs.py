"""مولّد تلقائياً — مكتبة interlap لـ APL.

مكتبة interlap للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية interlap، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

INTERLAP_FUNCS = {
    "مكتبة_بينسيرتش_يسار_بدء": "interlap.binsearch_left_start",
    "مكتبة_بينسيرتش_يمين_نهاية": "interlap.binsearch_right_end",
    "مكتبة_ريدوك": "interlap.reduce",
    "مكتبة_وفيرلابس": "interlap.overlaps",
    "مكتبة_ينتير_لاب": "interlap.InterLap",
    "مكتبة_ينتير_لاب_أضف": "interlap.InterLap.add",
    "مكتبة_ينتير_لاب_جد": "interlap.InterLap.find",
    "مكتبة_ينتير_لاب_حدّث": "interlap.InterLap.update",
    "مكتبة_ينتير_لاب_كلوسيست": "interlap.InterLap.closest",
    "مكتبة_ينتيرفال": "interlap.Interval",
    "مكتبة_ينتيرفال_أضف": "interlap.Interval.add",
}

INTERLAP_CONSTS = {
}

IMPORT_MODULES = ['interlap']
IMPORT_CHECK = r"(?<![\w.])(?:interlap)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

INTERLAP_HELP = [
    "# interlap - مكتبة interlap للغة APL",
]

_INTERLAP_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _interlap_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in INTERLAP_CONSTS:
        return INTERLAP_CONSTS[word]
    if word in INTERLAP_FUNCS:
        return INTERLAP_FUNCS[word] + (open_paren or "")
    return match.group(0)


def INTERLAP_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _INTERLAP_TOKEN.sub(_interlap_replace, text)
