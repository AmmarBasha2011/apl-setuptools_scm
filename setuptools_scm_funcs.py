"""مولّد تلقائياً — مكتبة setuptools_scm لـ APL.

مكتبة setuptools_scm للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية setuptools_scm، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

SETUPTOOLS_SCM_FUNCS = {
    "سيتوبتولس_سكم_جيت_جيت_وركدير": "setuptools_scm.git.GitWorkdir",
    "سيتوبتولس_سكم_جيت_جيت_وركدير_جلب_سكم_فيرسيون": "setuptools_scm.git.GitWorkdir.get_scm_version",
    "سيتوبتولس_سكم_جيت_جيت_وركدير_شغّل_ديسكريب": "setuptools_scm.git.GitWorkdir.run_describe",
    "سيتوبتولس_سكم_سكم_وركدير_سكم_وركدير": "setuptools_scm.scm_workdir.ScmWorkdir",
    "سيتوبتولس_سكم_سكم_وركدير_سكم_وركدير_جلب_سكم_فيرسيون": "setuptools_scm.scm_workdir.ScmWorkdir.get_scm_version",
    "سيتوبتولس_سكم_سكم_وركدير_سكم_وركدير_شغّل_ديسكريب": "setuptools_scm.scm_workdir.ScmWorkdir.run_describe",
    "سيتوبتولس_سكم_هج_جيت_جيت_وركدير_هج_كلينت": "setuptools_scm.hg_git.GitWorkdirHgClient",
    "سيتوبتولس_سكم_هج_جيت_جيت_وركدير_هج_كلينت_جلب_سكم_فيرسيون": "setuptools_scm.hg_git.GitWorkdirHgClient.get_scm_version",
    "سيتوبتولس_سكم_هج_هج_وركدير": "setuptools_scm.hg.HgWorkdir",
    "سيتوبتولس_سكم_هج_هج_وركدير_جلب_سكم_فيرسيون": "setuptools_scm.hg.HgWorkdir.get_scm_version",
}

SETUPTOOLS_SCM_CONSTS = {
    "سيتوبتولس_سكم_افتراضي_LOCAL_ستشيم": "setuptools_scm.DEFAULT_LOCAL_SCHEME",
    "سيتوبتولس_سكم_افتراضي_فيرسيون_ستشيم": "setuptools_scm.DEFAULT_VERSION_SCHEME",
    "سيتوبتولس_سكم_جيت_ديسكريب_ونسوبورتيد": "setuptools_scm.git.DESCRIBE_UNSUPPORTED",
    "سيتوبتولس_سكم_فيرسيون_سيمفير_LEN": "setuptools_scm.version.SEMVER_LEN",
    "سيتوبتولس_سكم_فيرسيون_سيمفير_MINOR": "setuptools_scm.version.SEMVER_MINOR",
    "سيتوبتولس_سكم_فيرسيون_سيمفير_PATCH": "setuptools_scm.version.SEMVER_PATCH",
}

IMPORT_MODULES = ['setuptools_scm', 'setuptools_scm.git', 'setuptools_scm.hg', 'setuptools_scm.hg_git', 'setuptools_scm.scm_workdir', 'setuptools_scm.version']
IMPORT_CHECK = r"(?<![\w.])(?:setuptools_scm)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

SETUPTOOLS_SCM_HELP = [
    "# setuptools_scm - مكتبة setuptools_scm للغة APL",
]

_SETUPTOOLS_SCM_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _setuptools_scm_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in SETUPTOOLS_SCM_CONSTS:
        return SETUPTOOLS_SCM_CONSTS[word]
    if word in SETUPTOOLS_SCM_FUNCS:
        return SETUPTOOLS_SCM_FUNCS[word] + (open_paren or "")
    return match.group(0)


def SETUPTOOLS_SCM_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _SETUPTOOLS_SCM_TOKEN.sub(_setuptools_scm_replace, text)
