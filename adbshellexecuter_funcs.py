"""مولّد تلقائياً — مكتبة adbshellexecuter لـ APL.

مكتبة adbshellexecuter للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية adbshellexecuter، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

ADBSHELLEXECUTER_FUNCS = {
    "ادبشيليكسيكوتير_سوبروسيس_اكتب": "adbshellexecuter.SubprocessWrite",
    "ادبشيليكسيكوتير_سوبروسيس_اكتب_تيرمينات": "adbshellexecuter.SubprocessWrite.terminate",
    "ادبشيليكسيكوتير_سوبروسيس_اكتب_ستدينوريت": "adbshellexecuter.SubprocessWrite.stdinwrite",
    "ادبشيليكسيكوتير_سوبروسيس_اكتب_كيل": "adbshellexecuter.SubprocessWrite.kill",
    "ادبشيليكسيكوتير_كيلثريد": "adbshellexecuter.killthread",
    "ادبشيليكسيكوتير_ونيفيرسال_ADB_يكسيكوتور": "adbshellexecuter.UniversalADBExecutor",
    "ادبشيليكسيكوتير_ونيفيرسال_ADB_يكسيكوتور_إنشاء_نون_بلوكينج_بروك": "adbshellexecuter.UniversalADBExecutor.create_non_blocking_proc",
    "ادبشيليكسيكوتير_ونيفيرسال_ADB_يكسيكوتور_شيل_ويث_كابتورينج_يمبورت_ستداوت_اند_ستدير": "adbshellexecuter.UniversalADBExecutor.shell_with_capturing_import_stdout_and_stderr",
    "ادبشيليكسيكوتير_ونيفيرسال_ADB_يكسيكوتور_شيل_ويثاوت_كابتورينج_ستداوت_اند_ستدير": "adbshellexecuter.UniversalADBExecutor.shell_without_capturing_stdout_and_stderr",
    "ادبشيليكسيكوتير_ونيفيرسال_ADB_يكسيكوتور_نون_شيل_ادب_كوماندس_ويث_س_سيريال": "adbshellexecuter.UniversalADBExecutor.non_shell_adb_commands_with_s_serial",
    "ادبشيليكسيكوتير_ونيفيرسال_ADB_يكسيكوتور_نون_شيل_ادب_كوماندس_ويثاوت_س_سيريال": "adbshellexecuter.UniversalADBExecutor.non_shell_adb_commands_without_s_serial",
}

ADBSHELLEXECUTER_CONSTS = {
}

IMPORT_MODULES = ['adbshellexecuter']
IMPORT_CHECK = r"(?<![\w.])(?:adbshellexecuter)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

ADBSHELLEXECUTER_HELP = [
    "# adbshellexecuter - مكتبة adbshellexecuter للغة APL",
]

_ADBSHELLEXECUTER_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _adbshellexecuter_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in ADBSHELLEXECUTER_CONSTS:
        return ADBSHELLEXECUTER_CONSTS[word]
    if word in ADBSHELLEXECUTER_FUNCS:
        return ADBSHELLEXECUTER_FUNCS[word] + (open_paren or "")
    return match.group(0)


def ADBSHELLEXECUTER_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _ADBSHELLEXECUTER_TOKEN.sub(_adbshellexecuter_replace, text)
