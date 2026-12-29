Last updated: 2026-12-05

# مكتبة python_dxf للغة APL

مكتبة dxf للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `dxf`.

## التثبيت

```
عمار مكتبة تحميل python_dxf
```

أو من داخل مشروعك:

```apl
استورد dxf
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `dxf`، فلازم تكون متسطبة:

```
pip install python-dxf
```

## الكلمات اللي بتضيفها

**42 عنصراً عربياً** (الدوال: 41، الثوابت: 1).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `دكسف_DXF` | `dxf.DXF` | دالة |
| `دكسف_DXF_أساس` | `dxf.DXFBase` | دالة |
| `دكسف_DXF_أساس_اوثينتيكات` | `dxf.DXFBase.authenticate` | دالة |
| `دكسف_DXF_أساس_قائمة_ريبوس` | `dxf.DXFBase.list_repos` | دالة |
| `دكسف_DXF_ابي_فيرسيون_تشيك` | `dxf.DXF.api_version_check` | دالة |
| `دكسف_DXF_بلوب_حجم` | `dxf.DXF.blob_size` | دالة |
| `دكسف_DXF_بوش_بلوب` | `dxf.DXF.push_blob` | دالة |
| `دكسف_DXF_بول_بلوب` | `dxf.DXF.pull_blob` | دالة |
| `دكسف_DXF_جلب_الياس` | `dxf.DXF.get_alias` | دالة |
| `دكسف_DXF_جلب_ديجيست` | `dxf.DXF.get_digest` | دالة |
| `دكسف_DXF_جلب_مانيفيست` | `dxf.DXF.get_manifest` | دالة |
| `دكسف_DXF_جلب_مانيفيست_اند_ريسبونس` | `dxf.DXF.get_manifest_and_response` | دالة |
| `دكسف_DXF_ديل_الياس` | `dxf.DXF.del_alias` | دالة |
| `دكسف_DXF_ديل_بلوب` | `dxf.DXF.del_blob` | دالة |
| `دكسف_DXF_رأس_مانيفيست_اند_ريسبونس` | `dxf.DXF.head_manifest_and_response` | دالة |
| `دكسف_DXF_ضبط_الياس` | `dxf.DXF.set_alias` | دالة |
| `دكسف_DXF_ضبط_مانيفيست` | `dxf.DXF.set_manifest` | دالة |
| `دكسف_DXF_فروم_أساس` | `dxf.DXF.from_base` | دالة |
| `دكسف_DXF_قائمة_الياسيس` | `dxf.DXF.list_aliases` | دالة |
| `دكسف_DXF_ماك_مانيفيست` | `dxf.DXF.make_manifest` | دالة |
| `دكسف_DXF_ماونت_بلوب` | `dxf.DXF.mount_blob` | دالة |
| `دكسف_باجيناتينج_ريسبونس` | `dxf.PaginatingResponse` | دالة |
| `دكسف_قسّم_ديجيست` | `dxf.split_digest` | دالة |
| `دكسف_مين_دويت` | `dxf.main.doit` | دالة |
| `دكسف_مين_مين` | `dxf.main.main` | دالة |
| `دكسف_هاش_بايتات` | `dxf.hash_bytes` | دالة |
| `دكسف_هاش_ملف` | `dxf.hash_file` | دالة |
| `دكسف_يكسيبتيونس_DXF_اوث_ينسيكور_خطأ` | `dxf.exceptions.DXFAuthInsecureError` | دالة |
| `دكسف_يكسيبتيونس_DXF_بلاتفورم_بيانات_نوت_فاوند` | `dxf.exceptions.DXFPlatformDataNotFound` | دالة |
| `دكسف_يكسيبتيونس_DXF_خطأ` | `dxf.exceptions.DXFError` | دالة |
| `دكسف_يكسيبتيونس_DXF_ديجيست_ميسماتش_خطأ` | `dxf.exceptions.DXFDigestMismatchError` | دالة |
| `دكسف_يكسيبتيونس_DXF_ديجيست_نوت_افيلابل_فور_ستشيما_1` | `dxf.exceptions.DXFDigestNotAvailableForSchema1` | دالة |
| `دكسف_يكسيبتيونس_DXF_ديسالويد_سيجناتور_الجوريثم_خطأ` | `dxf.exceptions.DXFDisallowedSignatureAlgorithmError` | دالة |
| `دكسف_يكسيبتيونس_DXF_سيجناتور_سلسلة_نوت_يمبليمينتيد_خطأ` | `dxf.exceptions.DXFSignatureChainNotImplementedError` | دالة |
| `دكسف_يكسيبتيونس_DXF_ماونت_فيليد` | `dxf.exceptions.DXFMountFailed` | دالة |
| `دكسف_يكسيبتيونس_DXF_وناوثوريزيد_خطأ` | `dxf.exceptions.DXFUnauthorizedError` | دالة |
| `دكسف_يكسيبتيونس_DXF_ونسوبورتيد_ستشيما_نوع` | `dxf.exceptions.DXFUnsupportedSchemaType` | دالة |
| `دكسف_يكسيبتيونس_DXF_ونيكسبيكتيد_خطأ` | `dxf.exceptions.DXFUnexpectedError` | دالة |
| `دكسف_يكسيبتيونس_DXF_ونيكسبيكتيد_ديجيست_ميثود_خطأ` | `dxf.exceptions.DXFUnexpectedDigestMethodError` | دالة |
| `دكسف_يكسيبتيونس_DXF_ونيكسبيكتيد_ستاتوس_كود_خطأ` | `dxf.exceptions.DXFUnexpectedStatusCodeError` | دالة |
| `دكسف_يكسيبتيونس_DXF_ونيكسبيكتيد_مفتاح_نوع_خطأ` | `dxf.exceptions.DXFUnexpectedKeyTypeError` | دالة |
| `دكسف_TYPE_تشيكينج` | `dxf.TYPE_CHECKING` | ثابت |
