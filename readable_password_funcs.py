"""مولّد تلقائياً — مكتبة readable_password لـ APL.

مكتبة readable_password للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية readable_password، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

READABLE_PASSWORD_FUNCS = {
    "باي_موجة_ثالثة_تيست_ريدابل_باسورد_ريدابل_باسورد_تيست": "readable_password.test_readable_password.ReadablePasswordTest",
    "باي_موجة_ثالثة_تيست_ريدابل_باسورد_ريدابل_باسورد_تيست_تيست_طول": "readable_password.test_readable_password.ReadablePasswordTest.test_len",
    "باي_موجة_ثالثة_تيست_ريدابل_باسورد_ريدابل_باسورد_تيست_تيست_يملك_أرقام": "readable_password.test_readable_password.ReadablePasswordTest.test_has_numbers",
    "باي_موجة_ثالثة_تيست_ريدابل_باسورد_ريدابل_باسورد_تيست_تيست_يملك_بونكس": "readable_password.test_readable_password.ReadablePasswordTest.test_has_puncs",
    "باي_موجة_ثالثة_تيست_ريدابل_باسورد_ريدابل_باسورد_تيست_تيست_يملك_فول_لوير_كاس": "readable_password.test_readable_password.ReadablePasswordTest.test_has_full_lower_case",
    "باي_موجة_ثالثة_تيست_ريدابل_باسورد_ريدابل_باسورد_تيست_تيست_يملك_نو_أرقام": "readable_password.test_readable_password.ReadablePasswordTest.test_has_no_numbers",
    "باي_موجة_ثالثة_تيست_ريدابل_باسورد_ريدابل_باسورد_تيست_تيست_يملك_نو_بونكس": "readable_password.test_readable_password.ReadablePasswordTest.test_has_no_puncs",
    "باي_موجة_ثالثة_تيست_ريدابل_باسورد_ريدابل_باسورد_تيست_تيست_يملك_وبير_كاس": "readable_password.test_readable_password.ReadablePasswordTest.test_has_upper_case",
    "باي_موجة_ثالثة_ريدابل_باسورد_ريجولاتيد_بونك": "readable_password.readable_password.regulated_punc",
    "باي_موجة_ثالثة_ريدابل_باسورد_ريدابل_باسورد": "readable_password.readable_password.readable_password",
    "باي_موجة_ثالثة_ريدابل_باسورد_ريدابل_نص": "readable_password.readable_password.readable_string",
}

READABLE_PASSWORD_CONSTS = {
}

IMPORT_MODULES = ['readable_password', 'readable_password.readable_password', 'readable_password.test_readable_password']
IMPORT_CHECK = r"(?<![\w.])(?:readable_password)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

READABLE_PASSWORD_HELP = [
    "# readable_password - مكتبة readable_password للغة APL",
]

_READABLE_PASSWORD_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _readable_password_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in READABLE_PASSWORD_CONSTS:
        return READABLE_PASSWORD_CONSTS[word]
    if word in READABLE_PASSWORD_FUNCS:
        return READABLE_PASSWORD_FUNCS[word] + (open_paren or "")
    return match.group(0)


def READABLE_PASSWORD_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _READABLE_PASSWORD_TOKEN.sub(_readable_password_replace, text)
