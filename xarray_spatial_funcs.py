"""مولّد تلقائياً — مكتبة xarray_spatial لـ APL.

مكتبة xrspatial للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية xrspatial، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

XARRAY_SPATIAL_FUNCS = {
    "كسرسباتيال_اناليتيكس_سوماريز_تيرين": "xrspatial.analytics.summarize_terrain",
    "كسرسباتيال_باثفيندينج_ا_ستار_سيرتش": "xrspatial.pathfinding.a_star_search",
    "كسرسباتيال_تيرين_جينيرات_تيرين": "xrspatial.terrain.generate_terrain",
    "كسرسباتيال_تيست": "xrspatial.test",
    "كسرسباتيال_جبو_رتكس_ميش_وتيلس_إنشاء_تريانجولاتيون": "xrspatial.gpu_rtx.mesh_utils.create_triangulation",
    "كسرسباتيال_جبو_رتكس_ميش_وتيلس_اكتب": "xrspatial.gpu_rtx.mesh_utils.write",
    "كسرسباتيال_جبو_رتكس_يملك_رتكس": "xrspatial.gpu_rtx.has_rtx",
    "كسرسباتيال_داتاسيت_سوبورت_سوبورتس_داتاسيت": "xrspatial.dataset_support.supports_dataset",
    "كسرسباتيال_داتاسيت_سوبورت_سوبورتس_داتاسيت_باندس": "xrspatial.dataset_support.supports_dataset_bands",
    "كسرسباتيال_داتاسيتس_جلب_بيانات": "xrspatial.datasets.get_data",
    "كسرسباتيال_داتاسيتس_ماك_تيرين": "xrspatial.datasets.make_terrain",
    "كسرسباتيال_دياجنوستيكس_دياجنوس": "xrspatial.diagnostics.diagnose",
    "كسرسباتيال_دياجنوستيكس_دياجنوستيك_ريبورت": "xrspatial.diagnostics.DiagnosticReport",
    "كسرسباتيال_دياجنوستيكس_دياجنوستيك_يسوي": "xrspatial.diagnostics.DiagnosticIssue",
    "كسرسباتيال_زونال_إحصاءات": "xrspatial.zonal.stats",
    "كسرسباتيال_زونال_ابلي": "xrspatial.zonal.apply",
    "كسرسباتيال_زونال_تريم": "xrspatial.zonal.trim",
    "كسرسباتيال_زونال_جلب_فول_يكستينت": "xrspatial.zonal.get_full_extent",
    "كسرسباتيال_زونال_ريجيونس": "xrspatial.zonal.regions",
    "كسرسباتيال_زونال_سوجيست_زونال_كانفاس": "xrspatial.zonal.suggest_zonal_canvas",
    "كسرسباتيال_زونال_كروب": "xrspatial.zonal.crop",
    "كسرسباتيال_زونال_كروستاب": "xrspatial.zonal.crosstab",
    "كسرسباتيال_فوكال_ابلي": "xrspatial.focal.apply",
    "كسرسباتيال_فوكال_فوكال_إحصاءات": "xrspatial.focal.focal_stats",
    "كسرسباتيال_فوكال_متوسط": "xrspatial.focal.mean",
    "كسرسباتيال_فوكال_هوتسبوتس": "xrspatial.focal.hotspots",
    "كسرسباتيال_كلاسيفي_بوكس_بلوت": "xrspatial.classify.box_plot",
    "كسرسباتيال_كلاسيفي_بيرسينتيليس": "xrspatial.classify.percentiles",
    "كسرسباتيال_كلاسيفي_بيناري": "xrspatial.classify.binary",
    "كسرسباتيال_كلاسيفي_رأس_ذيل_بريكس": "xrspatial.classify.head_tail_breaks",
    "كسرسباتيال_كلاسيفي_ريكلاسيفي": "xrspatial.classify.reclassify",
    "كسرسباتيال_كلاسيفي_ستد_متوسط": "xrspatial.classify.std_mean",
    "كسرسباتيال_كلاسيفي_طبيعي_بريكس": "xrspatial.classify.natural_breaks",
    "كسرسباتيال_كلاسيفي_كوانتيل": "xrspatial.classify.quantile",
    "كسرسباتيال_كلاسيفي_ماكسيموم_بريكس": "xrspatial.classify.maximum_breaks",
    "كسرسباتيال_كلاسيفي_يكوال_ينتيرفال": "xrspatial.classify.equal_interval",
    "كسرسباتيال_كونفولوتيون_التفاف_2_د": "xrspatial.convolution.convolve_2d",
    "كسرسباتيال_كونفولوتيون_انولوس_كيرنيل": "xrspatial.convolution.annulus_kernel",
    "كسرسباتيال_كونفولوتيون_سيركل_كيرنيل": "xrspatial.convolution.circle_kernel",
    "كسرسباتيال_كونفولوتيون_كالك_سيلسيز": "xrspatial.convolution.calc_cellsize",
    "كسرسباتيال_كونفولوتيون_كوستوم_كيرنيل": "xrspatial.convolution.custom_kernel",
    "كسرسباتيال_كونفولوتيون_كونفولوتيون_2_د": "xrspatial.convolution.convolution_2d",
    "كسرسباتيال_لوكال_بوبولاريتي": "xrspatial.local.popularity",
    "كسرسباتيال_لوكال_جريتير_فريكوينسي": "xrspatial.local.greater_frequency",
    "كسرسباتيال_لوكال_رانك": "xrspatial.local.rank",
    "كسرسباتيال_لوكال_سيل_إحصاءات": "xrspatial.local.cell_stats",
    "كسرسباتيال_لوكال_كومبين": "xrspatial.local.combine",
    "كسرسباتيال_لوكال_لويست_بوسيتيون": "xrspatial.local.lowest_position",
    "كسرسباتيال_لوكال_ليسير_فريكوينسي": "xrspatial.local.lesser_frequency",
    "كسرسباتيال_لوكال_هيغيست_بوسيتيون": "xrspatial.local.highest_position",
    "كسرسباتيال_لوكال_يكوال_فريكوينسي": "xrspatial.local.equal_frequency",
    "كسرسباتيال_مولتيسبيكترال_ارفي": "xrspatial.multispectral.arvi",
    "كسرسباتيال_مولتيسبيكترال_جسي": "xrspatial.multispectral.gci",
    "كسرسباتيال_مولتيسبيكترال_سافي": "xrspatial.multispectral.savi",
    "كسرسباتيال_مولتيسبيكترال_سيبي": "xrspatial.multispectral.sipi",
    "كسرسباتيال_مولتيسبيكترال_صحيح_كولور": "xrspatial.multispectral.true_color",
    "كسرسباتيال_مولتيسبيكترال_نبر": "xrspatial.multispectral.nbr",
    "كسرسباتيال_مولتيسبيكترال_نبر_2": "xrspatial.multispectral.nbr2",
    "كسرسباتيال_مولتيسبيكترال_ندفي": "xrspatial.multispectral.ndvi",
    "كسرسباتيال_مولتيسبيكترال_ندمي": "xrspatial.multispectral.ndmi",
    "كسرسباتيال_مولتيسبيكترال_يبي": "xrspatial.multispectral.ebbi",
    "كسرسباتيال_مولتيسبيكترال_يفي": "xrspatial.multispectral.evi",
    "كسرسباتيال_وتيلس_اري_نوع_فونكتيون_مابينج": "xrspatial.utils.ArrayTypeFunctionMapping",
    "كسرسباتيال_وتيلس_باندس_إلى_يمج": "xrspatial.utils.bands_to_img",
    "كسرسباتيال_وتيلس_جلب_داتاري_ريسولوتيون": "xrspatial.utils.get_dataarray_resolution",
    "كسرسباتيال_وتيلس_جلب_كسي_مدى": "xrspatial.utils.get_xy_range",
    "كسرسباتيال_وتيلس_فاليدات_اريس": "xrspatial.utils.validate_arrays",
    "كسرسباتيال_وتيلس_كالك_ريس": "xrspatial.utils.calc_res",
    "كسرسباتيال_وتيلس_كالك_كودا_ديمس": "xrspatial.utils.calc_cuda_dims",
    "كسرسباتيال_وتيلس_كانفاس_ليك": "xrspatial.utils.canvas_like",
    "كسرسباتيال_وتيلس_كودا_ارجس": "xrspatial.utils.cuda_args",
    "كسرسباتيال_وتيلس_كولور_قيم": "xrspatial.utils.color_values",
    "كسرسباتيال_وتيلس_لنجلات_إلى_ميتيرس": "xrspatial.utils.lnglat_to_meters",
    "كسرسباتيال_وتيلس_نوت_يمبليمينتيد_فونك": "xrspatial.utils.not_implemented_func",
    "كسرسباتيال_وتيلس_هل_داسك_كوبي": "xrspatial.utils.is_dask_cupy",
    "كسرسباتيال_وتيلس_هل_كوبي_اري": "xrspatial.utils.is_cupy_array",
    "كسرسباتيال_وتيلس_هل_كوبي_باكيد": "xrspatial.utils.is_cupy_backed",
    "كسرسباتيال_وتيلس_هيغت_يمبليد_حسب_اسبيكت_راتيو": "xrspatial.utils.height_implied_by_aspect_ratio",
    "كسرسباتيال_وتيلس_وارن_يف_ونيت_ميسماتش": "xrspatial.utils.warn_if_unit_mismatch",
    "كسرسباتيال_وتيلس_يملك_داسك_اري": "xrspatial.utils.has_dask_array",
    "كسرسباتيال_وتيلس_يملك_داسك_داتافرام": "xrspatial.utils.has_dask_dataframe",
    "كسرسباتيال_وتيلس_يملك_كودا_اند_كوبي": "xrspatial.utils.has_cuda_and_cupy",
    "كسرسباتيال_يسري_تشونكير": "xrspatial.esri.chunker",
    "كسرسباتيال_يسري_فيتوريسيت_إلى_داتافرام": "xrspatial.esri.featureset_to_dataframe",
    "كسرسباتيال_يسري_كويري_إلى_داتافرام": "xrspatial.esri.query_to_dataframe",
    "كسرسباتيال_يسري_كويري_لير": "xrspatial.esri.query_layer",
}

XARRAY_SPATIAL_CONSTS = {
    "كسرسباتيال_باثفيندينج_NONE": "xrspatial.pathfinding.NONE",
    "كسرسباتيال_جيوديسيك_INV_2R": "xrspatial.geodesic.INV_2R",
    "كسرسباتيال_جيوديسيك_WGS84_A": "xrspatial.geodesic.WGS84_A",
    "كسرسباتيال_جيوديسيك_WGS84_A2": "xrspatial.geodesic.WGS84_A2",
    "كسرسباتيال_جيوديسيك_WGS84_B": "xrspatial.geodesic.WGS84_B",
    "كسرسباتيال_جيوديسيك_WGS84_B2": "xrspatial.geodesic.WGS84_B2",
    "كسرسباتيال_جيوديسيك_WGS84_R_MEAN": "xrspatial.geodesic.WGS84_R_MEAN",
    "كسرسباتيال_زونال_TOTAL_COUNT": "xrspatial.zonal.TOTAL_COUNT",
    "كسرسباتيال_كونفولوتيون_FOOT": "xrspatial.convolution.FOOT",
    "كسرسباتيال_كونفولوتيون_METER": "xrspatial.convolution.METER",
    "كسرسباتيال_كونفولوتيون_MILE": "xrspatial.convolution.MILE",
    "كسرسباتيال_كونفولوتيون_افتراضي_UNIT": "xrspatial.convolution.DEFAULT_UNIT",
    "كسرسباتيال_كونفولوتيون_كيلوميتير": "xrspatial.convolution.KILOMETER",
}

IMPORT_MODULES = ['xrspatial', 'xrspatial.analytics', 'xrspatial.aspect', 'xrspatial.bump', 'xrspatial.classify', 'xrspatial.convolution', 'xrspatial.cost_distance', 'xrspatial.curvature', 'xrspatial.dataset_support', 'xrspatial.datasets', 'xrspatial.diagnostics', 'xrspatial.esri', 'xrspatial.experimental.polygonize', 'xrspatial.focal', 'xrspatial.geodesic', 'xrspatial.gpu_rtx', 'xrspatial.gpu_rtx.mesh_utils', 'xrspatial.hillshade', 'xrspatial.local', 'xrspatial.multispectral', 'xrspatial.pathfinding', 'xrspatial.perlin', 'xrspatial.proximity', 'xrspatial.slope', 'xrspatial.terrain', 'xrspatial.utils', 'xrspatial.viewshed', 'xrspatial.zonal']
IMPORT_CHECK = r"(?<![\w.])(?:xrspatial)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

XARRAY_SPATIAL_HELP = [
    "# xarray_spatial - مكتبة xrspatial للغة APL",
]

_XARRAY_SPATIAL_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _xarray_spatial_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in XARRAY_SPATIAL_CONSTS:
        return XARRAY_SPATIAL_CONSTS[word]
    if word in XARRAY_SPATIAL_FUNCS:
        return XARRAY_SPATIAL_FUNCS[word] + (open_paren or "")
    return match.group(0)


def XARRAY_SPATIAL_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _XARRAY_SPATIAL_TOKEN.sub(_xarray_spatial_replace, text)
