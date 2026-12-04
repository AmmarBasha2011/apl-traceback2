"""مولّد تلقائياً — مكتبة traceback2 لـ APL.

مكتبة traceback2 للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية traceback2، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

TRACEBACK2_FUNCS = {
    "تراسيباك_2_امسح_فراميس": "traceback2.clear_frames",
    "تراسيباك_2_برينت_آخر": "traceback2.print_last",
    "تراسيباك_2_برينت_استثناء": "traceback2.print_exception",
    "تراسيباك_2_برينت_تب": "traceback2.print_tb",
    "تراسيباك_2_برينت_ستاك": "traceback2.print_stack",
    "تراسيباك_2_برينت_قائمة": "traceback2.print_list",
    "تراسيباك_2_برينت_يكسك": "traceback2.print_exc",
    "تراسيباك_2_تراسيباك_استثناء": "traceback2.TracebackException",
    "تراسيباك_2_تراسيباك_استثناء_فروم_استثناء": "traceback2.TracebackException.from_exception",
    "تراسيباك_2_تراسيباك_استثناء_فورمات": "traceback2.TracebackException.format",
    "تراسيباك_2_تراسيباك_استثناء_فورمات_استثناء_فقط": "traceback2.TracebackException.format_exception_only",
    "تراسيباك_2_ستاك_سوماري": "traceback2.StackSummary",
    "تراسيباك_2_ستاك_سوماري_فروم_قائمة": "traceback2.StackSummary.from_list",
    "تراسيباك_2_ستاك_سوماري_فورمات": "traceback2.StackSummary.format",
    "تراسيباك_2_ستاك_سوماري_يكستراكت": "traceback2.StackSummary.extract",
    "تراسيباك_2_فرام_سوماري": "traceback2.FrameSummary",
    "تراسيباك_2_فورمات_استثناء": "traceback2.format_exception",
    "تراسيباك_2_فورمات_استثناء_فقط": "traceback2.format_exception_only",
    "تراسيباك_2_فورمات_تب": "traceback2.format_tb",
    "تراسيباك_2_فورمات_ستاك": "traceback2.format_stack",
    "تراسيباك_2_فورمات_قائمة": "traceback2.format_list",
    "تراسيباك_2_فورمات_يكسك": "traceback2.format_exc",
    "تراسيباك_2_والك_تب": "traceback2.walk_tb",
    "تراسيباك_2_والك_ستاك": "traceback2.walk_stack",
    "تراسيباك_2_يكستراكت_تب": "traceback2.extract_tb",
    "تراسيباك_2_يكستراكت_ستاك": "traceback2.extract_stack",
}

TRACEBACK2_CONSTS = {
    "تراسيباك_2_PY2": "traceback2.PY2",
}

IMPORT_MODULES = ['traceback2']
IMPORT_CHECK = r"(?<![\w.])(?:traceback2)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

TRACEBACK2_HELP = [
    "# traceback2 - مكتبة traceback2 للغة APL",
]

_TRACEBACK2_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _traceback2_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in TRACEBACK2_CONSTS:
        return TRACEBACK2_CONSTS[word]
    if word in TRACEBACK2_FUNCS:
        return TRACEBACK2_FUNCS[word] + (open_paren or "")
    return match.group(0)


def TRACEBACK2_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _TRACEBACK2_TOKEN.sub(_traceback2_replace, text)
