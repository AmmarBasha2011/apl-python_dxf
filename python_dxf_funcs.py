"""مولّد تلقائياً — مكتبة python_dxf لـ APL.

مكتبة dxf للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية dxf، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYTHON_DXF_FUNCS = {
    "دكسف_DXF": "dxf.DXF",
    "دكسف_DXF_أساس": "dxf.DXFBase",
    "دكسف_DXF_أساس_اوثينتيكات": "dxf.DXFBase.authenticate",
    "دكسف_DXF_أساس_قائمة_ريبوس": "dxf.DXFBase.list_repos",
    "دكسف_DXF_ابي_فيرسيون_تشيك": "dxf.DXF.api_version_check",
    "دكسف_DXF_بلوب_حجم": "dxf.DXF.blob_size",
    "دكسف_DXF_بوش_بلوب": "dxf.DXF.push_blob",
    "دكسف_DXF_بول_بلوب": "dxf.DXF.pull_blob",
    "دكسف_DXF_جلب_الياس": "dxf.DXF.get_alias",
    "دكسف_DXF_جلب_ديجيست": "dxf.DXF.get_digest",
    "دكسف_DXF_جلب_مانيفيست": "dxf.DXF.get_manifest",
    "دكسف_DXF_جلب_مانيفيست_اند_ريسبونس": "dxf.DXF.get_manifest_and_response",
    "دكسف_DXF_ديل_الياس": "dxf.DXF.del_alias",
    "دكسف_DXF_ديل_بلوب": "dxf.DXF.del_blob",
    "دكسف_DXF_رأس_مانيفيست_اند_ريسبونس": "dxf.DXF.head_manifest_and_response",
    "دكسف_DXF_ضبط_الياس": "dxf.DXF.set_alias",
    "دكسف_DXF_ضبط_مانيفيست": "dxf.DXF.set_manifest",
    "دكسف_DXF_فروم_أساس": "dxf.DXF.from_base",
    "دكسف_DXF_قائمة_الياسيس": "dxf.DXF.list_aliases",
    "دكسف_DXF_ماك_مانيفيست": "dxf.DXF.make_manifest",
    "دكسف_DXF_ماونت_بلوب": "dxf.DXF.mount_blob",
    "دكسف_باجيناتينج_ريسبونس": "dxf.PaginatingResponse",
    "دكسف_قسّم_ديجيست": "dxf.split_digest",
    "دكسف_مين_دويت": "dxf.main.doit",
    "دكسف_مين_مين": "dxf.main.main",
    "دكسف_هاش_بايتات": "dxf.hash_bytes",
    "دكسف_هاش_ملف": "dxf.hash_file",
    "دكسف_يكسيبتيونس_DXF_اوث_ينسيكور_خطأ": "dxf.exceptions.DXFAuthInsecureError",
    "دكسف_يكسيبتيونس_DXF_بلاتفورم_بيانات_نوت_فاوند": "dxf.exceptions.DXFPlatformDataNotFound",
    "دكسف_يكسيبتيونس_DXF_خطأ": "dxf.exceptions.DXFError",
    "دكسف_يكسيبتيونس_DXF_ديجيست_ميسماتش_خطأ": "dxf.exceptions.DXFDigestMismatchError",
    "دكسف_يكسيبتيونس_DXF_ديجيست_نوت_افيلابل_فور_ستشيما_1": "dxf.exceptions.DXFDigestNotAvailableForSchema1",
    "دكسف_يكسيبتيونس_DXF_ديسالويد_سيجناتور_الجوريثم_خطأ": "dxf.exceptions.DXFDisallowedSignatureAlgorithmError",
    "دكسف_يكسيبتيونس_DXF_سيجناتور_سلسلة_نوت_يمبليمينتيد_خطأ": "dxf.exceptions.DXFSignatureChainNotImplementedError",
    "دكسف_يكسيبتيونس_DXF_ماونت_فيليد": "dxf.exceptions.DXFMountFailed",
    "دكسف_يكسيبتيونس_DXF_وناوثوريزيد_خطأ": "dxf.exceptions.DXFUnauthorizedError",
    "دكسف_يكسيبتيونس_DXF_ونسوبورتيد_ستشيما_نوع": "dxf.exceptions.DXFUnsupportedSchemaType",
    "دكسف_يكسيبتيونس_DXF_ونيكسبيكتيد_خطأ": "dxf.exceptions.DXFUnexpectedError",
    "دكسف_يكسيبتيونس_DXF_ونيكسبيكتيد_ديجيست_ميثود_خطأ": "dxf.exceptions.DXFUnexpectedDigestMethodError",
    "دكسف_يكسيبتيونس_DXF_ونيكسبيكتيد_ستاتوس_كود_خطأ": "dxf.exceptions.DXFUnexpectedStatusCodeError",
    "دكسف_يكسيبتيونس_DXF_ونيكسبيكتيد_مفتاح_نوع_خطأ": "dxf.exceptions.DXFUnexpectedKeyTypeError",
}

PYTHON_DXF_CONSTS = {
    "دكسف_TYPE_تشيكينج": "dxf.TYPE_CHECKING",
}

IMPORT_MODULES = ['dxf', 'dxf.exceptions', 'dxf.main']
IMPORT_CHECK = r"(?<![\w.])(?:dxf)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYTHON_DXF_HELP = [
    "# python_dxf - مكتبة dxf للغة APL",
]

_PYTHON_DXF_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _python_dxf_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYTHON_DXF_CONSTS:
        return PYTHON_DXF_CONSTS[word]
    if word in PYTHON_DXF_FUNCS:
        return PYTHON_DXF_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYTHON_DXF_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYTHON_DXF_TOKEN.sub(_python_dxf_replace, text)
