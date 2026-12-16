"""مولّد تلقائياً — مكتبة mouse لـ APL.

مكتبة mouse للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية mouse، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

MOUSE_FUNCS = {
    "ماوس_انتظار": "mouse.wait",
    "ماوس_بريس": "mouse.press",
    "ماوس_بلي": "mouse.play",
    "ماوس_جلب_بوسيتيون": "mouse.get_position",
    "ماوس_داوبل_كليك": "mouse.double_click",
    "ماوس_دراج": "mouse.drag",
    "ماوس_ريكورد": "mouse.record",
    "ماوس_ريليس": "mouse.release",
    "ماوس_عند_بوتون": "mouse.on_button",
    "ماوس_عند_داوبل_كليك": "mouse.on_double_click",
    "ماوس_عند_كليك": "mouse.on_click",
    "ماوس_عند_ميدل_كليك": "mouse.on_middle_click",
    "ماوس_عند_يمين_كليك": "mouse.on_right_click",
    "ماوس_كليك": "mouse.click",
    "ماوس_موف": "mouse.move",
    "ماوس_هل_بريسيد": "mouse.is_pressed",
    "ماوس_هوك": "mouse.hook",
    "ماوس_ونهوك": "mouse.unhook",
    "ماوس_ونهوك_كل": "mouse.unhook_all",
    "ماوس_وهيل": "mouse.wheel",
    "ماوس_يمين_كليك": "mouse.right_click",
}

MOUSE_CONSTS = {
    "ماوس_DOWN": "mouse.DOWN",
    "ماوس_LEFT": "mouse.LEFT",
    "ماوس_RIGHT": "mouse.RIGHT",
    "ماوس_UP": "mouse.UP",
    "ماوس_X": "mouse.X",
    "ماوس_X2": "mouse.X2",
    "ماوس_داوبل": "mouse.DOUBLE",
    "ماوس_ميدل": "mouse.MIDDLE",
}

IMPORT_MODULES = ['mouse']
IMPORT_CHECK = r"(?<![\w.])(?:mouse)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

MOUSE_HELP = [
    "# mouse - مكتبة mouse للغة APL",
]

_MOUSE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _mouse_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in MOUSE_CONSTS:
        return MOUSE_CONSTS[word]
    if word in MOUSE_FUNCS:
        return MOUSE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def MOUSE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _MOUSE_TOKEN.sub(_mouse_replace, text)
