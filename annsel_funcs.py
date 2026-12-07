"""مولّد تلقائياً — مكتبة annsel لـ APL.

مكتبة annsel للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية annsel، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

ANNSEL_FUNCS = {
    "انسيل_تل_انداتا_انسيل_اكسيسور": "annsel.tl.anndata.AnnselAccessor",
    "انسيل_تل_انداتا_انسيل_اكسيسور_بيب": "annsel.tl.anndata.AnnselAccessor.pipe",
    "انسيل_تل_انداتا_انسيل_اكسيسور_جمّع_حسب": "annsel.tl.anndata.AnnselAccessor.group_by",
    "انسيل_تل_انداتا_انسيل_اكسيسور_سيليكت": "annsel.tl.anndata.AnnselAccessor.select",
    "انسيل_تل_انداتا_انسيل_اكسيسور_صفّي": "annsel.tl.anndata.AnnselAccessor.filter",
    "انسيل_داتاسيتس_باسيك_CXR_داتاسيت": "annsel.datasets.basic.CXRDataset",
    "انسيل_داتاسيتس_باسيك_CXR_داتاسيتس_ريجيستري": "annsel.datasets.basic.CXRDatasetsRegistry",
    "انسيل_داتاسيتس_باسيك_CXR_داتاسيتس_ريجيستري_فيتش": "annsel.datasets.basic.CXRDatasetsRegistry.fetch",
    "انسيل_داتاسيتس_باسيك_ليوكيميك_بون_مارو_داتاسيت": "annsel.datasets.basic.leukemic_bone_marrow_dataset",
    "انسيل_كور_وتيلس_ثانية": "annsel.core.utils.second",
    "انسيل_كور_يكسبر_كول": "annsel.core.expr.col",
    "انسيل_كور_يكستينسيونس_اكسيسور_ريجيستراتيون_وارنينج": "annsel.core.extensions.AccessorRegistrationWarning",
    "انسيل_كور_يكستينسيونس_ريجيستير_انداتا_اكسيسور": "annsel.core.extensions.register_anndata_accessor",
}

ANNSEL_CONSTS = {
    "انسيل_داتاسيتس_باسيك_CZI_داتاسيتس_BASE_URL": "annsel.datasets.basic.CZI_DATASETS_BASE_URL",
    "انسيل_داتاسيتس_باسيك_انسيل_OS_CACHE": "annsel.datasets.basic.ANNSEL_OS_CACHE",
}

IMPORT_MODULES = ['annsel', 'annsel.core.expr', 'annsel.core.extensions', 'annsel.core.utils', 'annsel.datasets.basic', 'annsel.tl.anndata']
IMPORT_CHECK = r"(?<![\w.])(?:annsel)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

ANNSEL_HELP = [
    "# annsel - مكتبة annsel للغة APL",
]

_ANNSEL_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _annsel_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in ANNSEL_CONSTS:
        return ANNSEL_CONSTS[word]
    if word in ANNSEL_FUNCS:
        return ANNSEL_FUNCS[word] + (open_paren or "")
    return match.group(0)


def ANNSEL_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _ANNSEL_TOKEN.sub(_annsel_replace, text)
