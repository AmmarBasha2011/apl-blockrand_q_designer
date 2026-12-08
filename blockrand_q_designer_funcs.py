"""مولّد تلقائياً — مكتبة blockrand_q_designer لـ APL.

مكتبة blockrand_q_designer للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية blockrand_q_designer، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

BLOCKRAND_Q_DESIGNER_FUNCS = {
    "بلوكراند_ق_ديسيجنير_LCMS_كويوي_ديسيجن": "blockrand_q_designer.LCMSQueueDesign",
    "بلوكراند_ق_ديسيجنير_LCMS_كويوي_ديسيجن_برينت_بلوكس_بريتي": "blockrand_q_designer.LCMSQueueDesign.print_blocks_pretty",
    "بلوكراند_ق_ديسيجنير_LCMS_كويوي_ديسيجن_ساف_إلى_كسف": "blockrand_q_designer.LCMSQueueDesign.save_to_csv",
    "بلوكراند_ق_ديسيجنير_LCMS_كويوي_ديسيجن_كونفيرت_عينة_إلى_لابيلس": "blockrand_q_designer.LCMSQueueDesign.convert_sample_to_labels",
    "بلوكراند_ق_ديسيجنير_LCMS_كويوي_ديسيجن_ينترا_بلوك_ريشوفل": "blockrand_q_designer.LCMSQueueDesign.intra_block_reshuffle",
}

BLOCKRAND_Q_DESIGNER_CONSTS = {
}

IMPORT_MODULES = ['blockrand_q_designer']
IMPORT_CHECK = r"(?<![\w.])(?:blockrand_q_designer)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

BLOCKRAND_Q_DESIGNER_HELP = [
    "# blockrand_q_designer - مكتبة blockrand_q_designer للغة APL",
]

_BLOCKRAND_Q_DESIGNER_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _blockrand_q_designer_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in BLOCKRAND_Q_DESIGNER_CONSTS:
        return BLOCKRAND_Q_DESIGNER_CONSTS[word]
    if word in BLOCKRAND_Q_DESIGNER_FUNCS:
        return BLOCKRAND_Q_DESIGNER_FUNCS[word] + (open_paren or "")
    return match.group(0)


def BLOCKRAND_Q_DESIGNER_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _BLOCKRAND_Q_DESIGNER_TOKEN.sub(_blockrand_q_designer_replace, text)
