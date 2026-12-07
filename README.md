# مكتبة annsel للغة APL

مكتبة annsel للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `annsel`.

## التثبيت

```
عمار مكتبة تحميل annsel
```

أو من داخل مشروعك:

```apl
استورد annsel
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `annsel`، فلازم تكون متسطبة:

```
pip install annsel
```

## الكلمات اللي بتضيفها

**15 عنصراً عربياً** (الدوال: 13، الثوابت: 2).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `انسيل_تل_انداتا_انسيل_اكسيسور` | `annsel.tl.anndata.AnnselAccessor` | دالة |
| `انسيل_تل_انداتا_انسيل_اكسيسور_بيب` | `annsel.tl.anndata.AnnselAccessor.pipe` | دالة |
| `انسيل_تل_انداتا_انسيل_اكسيسور_جمّع_حسب` | `annsel.tl.anndata.AnnselAccessor.group_by` | دالة |
| `انسيل_تل_انداتا_انسيل_اكسيسور_سيليكت` | `annsel.tl.anndata.AnnselAccessor.select` | دالة |
| `انسيل_تل_انداتا_انسيل_اكسيسور_صفّي` | `annsel.tl.anndata.AnnselAccessor.filter` | دالة |
| `انسيل_داتاسيتس_باسيك_CXR_داتاسيت` | `annsel.datasets.basic.CXRDataset` | دالة |
| `انسيل_داتاسيتس_باسيك_CXR_داتاسيتس_ريجيستري` | `annsel.datasets.basic.CXRDatasetsRegistry` | دالة |
| `انسيل_داتاسيتس_باسيك_CXR_داتاسيتس_ريجيستري_فيتش` | `annsel.datasets.basic.CXRDatasetsRegistry.fetch` | دالة |
| `انسيل_داتاسيتس_باسيك_ليوكيميك_بون_مارو_داتاسيت` | `annsel.datasets.basic.leukemic_bone_marrow_dataset` | دالة |
| `انسيل_كور_وتيلس_ثانية` | `annsel.core.utils.second` | دالة |
| `انسيل_كور_يكسبر_كول` | `annsel.core.expr.col` | دالة |
| `انسيل_كور_يكستينسيونس_اكسيسور_ريجيستراتيون_وارنينج` | `annsel.core.extensions.AccessorRegistrationWarning` | دالة |
| `انسيل_كور_يكستينسيونس_ريجيستير_انداتا_اكسيسور` | `annsel.core.extensions.register_anndata_accessor` | دالة |
| `انسيل_داتاسيتس_باسيك_CZI_داتاسيتس_BASE_URL` | `annsel.datasets.basic.CZI_DATASETS_BASE_URL` | ثابت |
| `انسيل_داتاسيتس_باسيك_انسيل_OS_CACHE` | `annsel.datasets.basic.ANNSEL_OS_CACHE` | ثابت |
