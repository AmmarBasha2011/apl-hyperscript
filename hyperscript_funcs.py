"""مولّد تلقائياً — مكتبة hyperscript لـ APL.

مكتبة hyperscript للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية hyperscript، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

HYPERSCRIPT_FUNCS = {
    "هيبيرسكريبت_ساف": "hyperscript.safe",
    "هيبيرسكريبت_ه": "hyperscript.h",
    "هيبيرسكريبت_يليمينت_ساف_نص": "hyperscript.element.SafeStr",
    "هيبيرسكريبت_يليمينت_يليمينت": "hyperscript.element.Element",
    "هيبيرسكريبت_يليمينت_يليمينت_بارس_ارجس": "hyperscript.element.Element.parse_args",
    "هيبيرسكريبت_يليمينت_يليمينت_بارس_تاج": "hyperscript.element.Element.parse_tag",
    "هيبيرسكريبت_يليمينت_يليمينت_بارس_ستيل": "hyperscript.element.Element.parse_style",
}

HYPERSCRIPT_CONSTS = {
    "هيبيرسكريبت_اوتويسكاب": "hyperscript.AUTOESCAPE",
}

IMPORT_MODULES = ['hyperscript', 'hyperscript.element']
IMPORT_CHECK = r"(?<![\w.])(?:hyperscript)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

HYPERSCRIPT_HELP = [
    "# hyperscript - مكتبة hyperscript للغة APL",
]

_HYPERSCRIPT_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _hyperscript_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in HYPERSCRIPT_CONSTS:
        return HYPERSCRIPT_CONSTS[word]
    if word in HYPERSCRIPT_FUNCS:
        return HYPERSCRIPT_FUNCS[word] + (open_paren or "")
    return match.group(0)


def HYPERSCRIPT_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _HYPERSCRIPT_TOKEN.sub(_hyperscript_replace, text)
