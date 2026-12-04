"""مولّد تلقائياً — مكتبة marshmallow_jsonschema لـ APL.

مكتبة marshmallow_jsonschema للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية marshmallow_jsonschema، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

MARSHMALLOW_JSONSCHEMA_FUNCS = {
    "مارشمالو_جسونستشيما_أساس_JSON_ستشيما": "marshmallow_jsonschema.base.JSONSchema",
    "مارشمالو_جسونستشيما_أساس_JSON_ستشيما_جلب_بروبيرتيس": "marshmallow_jsonschema.base.JSONSchema.get_properties",
    "مارشمالو_جسونستشيما_أساس_JSON_ستشيما_جلب_ريكويريد": "marshmallow_jsonschema.base.JSONSchema.get_required",
    "مارشمالو_جسونستشيما_أساس_JSON_ستشيما_فرّغ": "marshmallow_jsonschema.base.JSONSchema.dump",
    "مارشمالو_جسونستشيما_أساس_JSON_ستشيما_وراب": "marshmallow_jsonschema.base.JSONSchema.wrap",
    "مارشمالو_جسونستشيما_فاليداتيون_هاندل_ريجيكسب": "marshmallow_jsonschema.validation.handle_regexp",
    "مارشمالو_جسونستشيما_فاليداتيون_هاندل_طول": "marshmallow_jsonschema.validation.handle_length",
    "مارشمالو_جسونستشيما_فاليداتيون_هاندل_مدى": "marshmallow_jsonschema.validation.handle_range",
    "مارشمالو_جسونستشيما_فاليداتيون_هاندل_واحد_من": "marshmallow_jsonschema.validation.handle_one_of",
    "مارشمالو_جسونستشيما_فاليداتيون_هاندل_يحتوي_فقط": "marshmallow_jsonschema.validation.handle_contains_only",
    "مارشمالو_جسونستشيما_فاليداتيون_هاندل_يكوال": "marshmallow_jsonschema.validation.handle_equal",
    "مارشمالو_جسونستشيما_يكستينسيونس_ريكت_جسونستشيما_فورم_ريكت_جسون_ستشيما_فورم_JSON_ستشيما": "marshmallow_jsonschema.extensions.react_jsonschema_form.ReactJsonSchemaFormJSONSchema",
    "مارشمالو_جسونستشيما_يكستينسيونس_ريكت_جسونستشيما_فورم_ريكت_جسون_ستشيما_فورم_JSON_ستشيما_فرّغ_ويث_ويستشيما": "marshmallow_jsonschema.extensions.react_jsonschema_form.ReactJsonSchemaFormJSONSchema.dump_with_uischema",
    "مارشمالو_جسونستشيما_يكستينسيونس_ريكت_جسونستشيما_فورم_ريكت_جسون_ستشيما_فورم_JSON_ستشيما_فرّغ_ويستشيما": "marshmallow_jsonschema.extensions.react_jsonschema_form.ReactJsonSchemaFormJSONSchema.dump_uischema",
    "مارشمالو_جسونستشيما_يكسيبتيونس_ونسوبورتيد_قيمة_خطأ": "marshmallow_jsonschema.exceptions.UnsupportedValueError",
}

MARSHMALLOW_JSONSCHEMA_CONSTS = {
    "مارشمالو_جسونستشيما_أساس_ALLOW_ENUMS": "marshmallow_jsonschema.base.ALLOW_ENUMS",
    "مارشمالو_جسونستشيما_أساس_ALLOW_مارشمالو_ENUM": "marshmallow_jsonschema.base.ALLOW_MARSHMALLOW_ENUM",
    "مارشمالو_جسونستشيما_أساس_ALLOW_ناتيف_ENUM": "marshmallow_jsonschema.base.ALLOW_NATIVE_ENUM",
    "مارشمالو_جسونستشيما_أساس_ALLOW_ونيوفستشيما": "marshmallow_jsonschema.base.ALLOW_ONEOFSCHEMA",
    "مارشمالو_جسونستشيما_أساس_ALLOW_ونيونس": "marshmallow_jsonschema.base.ALLOW_UNIONS",
    "مارشمالو_جسونستشيما_أساس_RAISE": "marshmallow_jsonschema.base.RAISE",
    "مارشمالو_جسونستشيما_أساس_استثناء": "marshmallow_jsonschema.base.EXCLUDE",
    "مارشمالو_جسونستشيما_أساس_تضمين": "marshmallow_jsonschema.base.INCLUDE",
    "مارشمالو_جسونستشيما_أساس_مارشمالو_MAJOR": "marshmallow_jsonschema.base.MARSHMALLOW_MAJOR",
}

IMPORT_MODULES = ['marshmallow_jsonschema', 'marshmallow_jsonschema.base', 'marshmallow_jsonschema.exceptions', 'marshmallow_jsonschema.extensions.react_jsonschema_form', 'marshmallow_jsonschema.validation']
IMPORT_CHECK = r"(?<![\w.])(?:marshmallow_jsonschema)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

MARSHMALLOW_JSONSCHEMA_HELP = [
    "# marshmallow_jsonschema - مكتبة marshmallow_jsonschema للغة APL",
]

_MARSHMALLOW_JSONSCHEMA_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _marshmallow_jsonschema_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in MARSHMALLOW_JSONSCHEMA_CONSTS:
        return MARSHMALLOW_JSONSCHEMA_CONSTS[word]
    if word in MARSHMALLOW_JSONSCHEMA_FUNCS:
        return MARSHMALLOW_JSONSCHEMA_FUNCS[word] + (open_paren or "")
    return match.group(0)


def MARSHMALLOW_JSONSCHEMA_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _MARSHMALLOW_JSONSCHEMA_TOKEN.sub(_marshmallow_jsonschema_replace, text)
