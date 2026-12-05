"""مولّد تلقائياً — مكتبة xgboost_ray لـ APL.

مكتبة examples للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية examples، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

XGBOOST_RAY_FUNCS = {
    "يكسامبليس_إنشاء_تيست_بيانات_مين": "examples.create_test_data.main",
    "يكسامبليس_ترين_عند_تيست_بيانات_مين": "examples.train_on_test_data.main",
    "يكسامبليس_ريدم_ريدم_بريديكت": "examples.readme.readme_predict",
    "يكسامبليس_ريدم_ريدم_تون": "examples.readme.readme_tune",
    "يكسامبليس_ريدم_ريدم_سيمبل": "examples.readme.readme_simple",
    "يكسامبليس_ريدم_سكليرن_ابي_ريدم_سكليرن_ابي": "examples.readme_sklearn_api.readme_sklearn_api",
    "يكسامبليس_سيمبل_بارتيتيونيد_بارتيد": "examples.simple_partitioned.Parted",
    "يكسامبليس_سيمبل_بارتيتيونيد_مين": "examples.simple_partitioned.main",
    "يكسامبليس_سيمبل_بريديكت_مين": "examples.simple_predict.main",
    "يكسامبليس_سيمبل_تون_ترين_بريست_كانسير": "examples.simple_tune.train_breast_cancer",
    "يكسامبليس_سيمبل_تون_مين": "examples.simple_tune.main",
    "يكسامبليس_سيمبل_داسك_مين": "examples.simple_dask.main",
    "يكسامبليس_سيمبل_ري_داتاسيت_مين": "examples.simple_ray_dataset.main",
    "يكسامبليس_سيمبل_مودين_مين": "examples.simple_modin.main",
    "يكسامبليس_سيمبل_مين": "examples.simple.main",
    "يكسامبليس_سيمبل_وبجيكتستور_مين": "examples.simple_objectstore.main",
    "يكسامبليس_هيجس_دونلود_هيجس": "examples.higgs.download_higgs",
    "يكسامبليس_هيجس_مين": "examples.higgs.main",
}

XGBOOST_RAY_CONSTS = {
    "يكسامبليس_سيمبل_داسك_DASK_ينستاليد": "examples.simple_dask.DASK_INSTALLED",
    "يكسامبليس_سيمبل_مودين_MODIN_ينستاليد": "examples.simple_modin.MODIN_INSTALLED",
    "يكسامبليس_هيجس_فيلينام_CSV": "examples.higgs.FILENAME_CSV",
}

IMPORT_MODULES = ['examples', 'examples.create_test_data', 'examples.higgs', 'examples.readme', 'examples.readme_sklearn_api', 'examples.simple', 'examples.simple_dask', 'examples.simple_modin', 'examples.simple_objectstore', 'examples.simple_partitioned', 'examples.simple_predict', 'examples.simple_ray_dataset', 'examples.simple_tune', 'examples.train_on_test_data']
IMPORT_CHECK = r"(?<![\w.])(?:examples)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

XGBOOST_RAY_HELP = [
    "# xgboost_ray - مكتبة examples للغة APL",
]

_XGBOOST_RAY_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _xgboost_ray_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in XGBOOST_RAY_CONSTS:
        return XGBOOST_RAY_CONSTS[word]
    if word in XGBOOST_RAY_FUNCS:
        return XGBOOST_RAY_FUNCS[word] + (open_paren or "")
    return match.group(0)


def XGBOOST_RAY_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _XGBOOST_RAY_TOKEN.sub(_xgboost_ray_replace, text)
