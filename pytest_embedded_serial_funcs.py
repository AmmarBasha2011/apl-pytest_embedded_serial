"""مولّد تلقائياً — مكتبة pytest_embedded_serial لـ APL.

مكتبة pytest_embedded_serial للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pytest_embedded_serial، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYTEST_EMBEDDED_SERIAL_FUNCS = {
    "بيتيست_يمبيديد_سيريال_دوت_سيريال_دوت": "pytest_embedded_serial.dut.SerialDut",
    "بيتيست_يمبيديد_سيريال_دوت_سيريال_دوت_اكتب": "pytest_embedded_serial.dut.SerialDut.write",
    "بيتيست_يمبيديد_سيريال_دوت_سيريال_دوت_سيتوب_جتاج": "pytest_embedded_serial.dut.SerialDut.setup_jtag",
    "بيتيست_يمبيديد_سيريال_سيريال_سيريال": "pytest_embedded_serial.serial.Serial",
    "بيتيست_يمبيديد_سيريال_سيريال_سيريال_أغلق": "pytest_embedded_serial.serial.Serial.close",
    "بيتيست_يمبيديد_سيريال_سيريال_سيريال_إيقاف_ريديريكت_ثريد": "pytest_embedded_serial.serial.Serial.stop_redirect_thread",
    "بيتيست_يمبيديد_سيريال_سيريال_سيريال_بدء_ريديريكت_ثريد": "pytest_embedded_serial.serial.Serial.start_redirect_thread",
    "بيتيست_يمبيديد_سيريال_سيريال_سيريال_ديسابل_ريديريكت_ثريد": "pytest_embedded_serial.serial.Serial.disable_redirect_thread",
}

PYTEST_EMBEDDED_SERIAL_CONSTS = {
    "بيتيست_يمبيديد_سيريال_دوت_TYPE_تشيكينج": "pytest_embedded_serial.dut.TYPE_CHECKING",
    "بيتيست_يمبيديد_سيريال_سيريال_سيريال_افتراضي_باودرات": "pytest_embedded_serial.serial.Serial.DEFAULT_BAUDRATE",
}

IMPORT_MODULES = ['pytest_embedded_serial', 'pytest_embedded_serial.dut', 'pytest_embedded_serial.serial']
IMPORT_CHECK = r"(?<![\w.])(?:pytest_embedded_serial)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYTEST_EMBEDDED_SERIAL_HELP = [
    "# pytest_embedded_serial - مكتبة pytest_embedded_serial للغة APL",
]

_PYTEST_EMBEDDED_SERIAL_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pytest_embedded_serial_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYTEST_EMBEDDED_SERIAL_CONSTS:
        return PYTEST_EMBEDDED_SERIAL_CONSTS[word]
    if word in PYTEST_EMBEDDED_SERIAL_FUNCS:
        return PYTEST_EMBEDDED_SERIAL_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYTEST_EMBEDDED_SERIAL_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYTEST_EMBEDDED_SERIAL_TOKEN.sub(_pytest_embedded_serial_replace, text)
