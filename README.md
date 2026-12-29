Last updated: 2026-12-05

# مكتبة xarray_spatial للغة APL

مكتبة xrspatial للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `xrspatial`.

## التثبيت

```
عمار مكتبة تحميل xarray_spatial
```

أو من داخل مشروعك:

```apl
استورد xrspatial
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `xrspatial`، فلازم تكون متسطبة:

```
pip install xarray-spatial
```

## الكلمات اللي بتضيفها

**99 عنصراً عربياً** (الدوال: 86، الثوابت: 13).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `كسرسباتيال_اناليتيكس_سوماريز_تيرين` | `xrspatial.analytics.summarize_terrain` | دالة |
| `كسرسباتيال_باثفيندينج_ا_ستار_سيرتش` | `xrspatial.pathfinding.a_star_search` | دالة |
| `كسرسباتيال_تيرين_جينيرات_تيرين` | `xrspatial.terrain.generate_terrain` | دالة |
| `كسرسباتيال_تيست` | `xrspatial.test` | دالة |
| `كسرسباتيال_جبو_رتكس_ميش_وتيلس_إنشاء_تريانجولاتيون` | `xrspatial.gpu_rtx.mesh_utils.create_triangulation` | دالة |
| `كسرسباتيال_جبو_رتكس_ميش_وتيلس_اكتب` | `xrspatial.gpu_rtx.mesh_utils.write` | دالة |
| `كسرسباتيال_جبو_رتكس_يملك_رتكس` | `xrspatial.gpu_rtx.has_rtx` | دالة |
| `كسرسباتيال_داتاسيت_سوبورت_سوبورتس_داتاسيت` | `xrspatial.dataset_support.supports_dataset` | دالة |
| `كسرسباتيال_داتاسيت_سوبورت_سوبورتس_داتاسيت_باندس` | `xrspatial.dataset_support.supports_dataset_bands` | دالة |
| `كسرسباتيال_داتاسيتس_جلب_بيانات` | `xrspatial.datasets.get_data` | دالة |
| `كسرسباتيال_داتاسيتس_ماك_تيرين` | `xrspatial.datasets.make_terrain` | دالة |
| `كسرسباتيال_دياجنوستيكس_دياجنوس` | `xrspatial.diagnostics.diagnose` | دالة |
| `كسرسباتيال_دياجنوستيكس_دياجنوستيك_ريبورت` | `xrspatial.diagnostics.DiagnosticReport` | دالة |
| `كسرسباتيال_دياجنوستيكس_دياجنوستيك_يسوي` | `xrspatial.diagnostics.DiagnosticIssue` | دالة |
| `كسرسباتيال_زونال_إحصاءات` | `xrspatial.zonal.stats` | دالة |
| `كسرسباتيال_زونال_ابلي` | `xrspatial.zonal.apply` | دالة |
| `كسرسباتيال_زونال_تريم` | `xrspatial.zonal.trim` | دالة |
| `كسرسباتيال_زونال_جلب_فول_يكستينت` | `xrspatial.zonal.get_full_extent` | دالة |
| `كسرسباتيال_زونال_ريجيونس` | `xrspatial.zonal.regions` | دالة |
| `كسرسباتيال_زونال_سوجيست_زونال_كانفاس` | `xrspatial.zonal.suggest_zonal_canvas` | دالة |
| `كسرسباتيال_زونال_كروب` | `xrspatial.zonal.crop` | دالة |
| `كسرسباتيال_زونال_كروستاب` | `xrspatial.zonal.crosstab` | دالة |
| `كسرسباتيال_فوكال_ابلي` | `xrspatial.focal.apply` | دالة |
| `كسرسباتيال_فوكال_فوكال_إحصاءات` | `xrspatial.focal.focal_stats` | دالة |
| `كسرسباتيال_فوكال_متوسط` | `xrspatial.focal.mean` | دالة |
| `كسرسباتيال_فوكال_هوتسبوتس` | `xrspatial.focal.hotspots` | دالة |
| `كسرسباتيال_كلاسيفي_بوكس_بلوت` | `xrspatial.classify.box_plot` | دالة |
| `كسرسباتيال_كلاسيفي_بيرسينتيليس` | `xrspatial.classify.percentiles` | دالة |
| `كسرسباتيال_كلاسيفي_بيناري` | `xrspatial.classify.binary` | دالة |
| `كسرسباتيال_كلاسيفي_رأس_ذيل_بريكس` | `xrspatial.classify.head_tail_breaks` | دالة |
| `كسرسباتيال_كلاسيفي_ريكلاسيفي` | `xrspatial.classify.reclassify` | دالة |
| `كسرسباتيال_كلاسيفي_ستد_متوسط` | `xrspatial.classify.std_mean` | دالة |
| `كسرسباتيال_كلاسيفي_طبيعي_بريكس` | `xrspatial.classify.natural_breaks` | دالة |
| `كسرسباتيال_كلاسيفي_كوانتيل` | `xrspatial.classify.quantile` | دالة |
| `كسرسباتيال_كلاسيفي_ماكسيموم_بريكس` | `xrspatial.classify.maximum_breaks` | دالة |
| `كسرسباتيال_كلاسيفي_يكوال_ينتيرفال` | `xrspatial.classify.equal_interval` | دالة |
| `كسرسباتيال_كونفولوتيون_التفاف_2_د` | `xrspatial.convolution.convolve_2d` | دالة |
| `كسرسباتيال_كونفولوتيون_انولوس_كيرنيل` | `xrspatial.convolution.annulus_kernel` | دالة |
| `كسرسباتيال_كونفولوتيون_سيركل_كيرنيل` | `xrspatial.convolution.circle_kernel` | دالة |
| `كسرسباتيال_كونفولوتيون_كالك_سيلسيز` | `xrspatial.convolution.calc_cellsize` | دالة |
| `كسرسباتيال_كونفولوتيون_كوستوم_كيرنيل` | `xrspatial.convolution.custom_kernel` | دالة |
| `كسرسباتيال_كونفولوتيون_كونفولوتيون_2_د` | `xrspatial.convolution.convolution_2d` | دالة |
| `كسرسباتيال_لوكال_بوبولاريتي` | `xrspatial.local.popularity` | دالة |
| `كسرسباتيال_لوكال_جريتير_فريكوينسي` | `xrspatial.local.greater_frequency` | دالة |
| `كسرسباتيال_لوكال_رانك` | `xrspatial.local.rank` | دالة |
| `كسرسباتيال_لوكال_سيل_إحصاءات` | `xrspatial.local.cell_stats` | دالة |
| `كسرسباتيال_لوكال_كومبين` | `xrspatial.local.combine` | دالة |
| `كسرسباتيال_لوكال_لويست_بوسيتيون` | `xrspatial.local.lowest_position` | دالة |
| `كسرسباتيال_لوكال_ليسير_فريكوينسي` | `xrspatial.local.lesser_frequency` | دالة |
| `كسرسباتيال_لوكال_هيغيست_بوسيتيون` | `xrspatial.local.highest_position` | دالة |
| `كسرسباتيال_لوكال_يكوال_فريكوينسي` | `xrspatial.local.equal_frequency` | دالة |
| `كسرسباتيال_مولتيسبيكترال_ارفي` | `xrspatial.multispectral.arvi` | دالة |
| `كسرسباتيال_مولتيسبيكترال_جسي` | `xrspatial.multispectral.gci` | دالة |
| `كسرسباتيال_مولتيسبيكترال_سافي` | `xrspatial.multispectral.savi` | دالة |
| `كسرسباتيال_مولتيسبيكترال_سيبي` | `xrspatial.multispectral.sipi` | دالة |
| `كسرسباتيال_مولتيسبيكترال_صحيح_كولور` | `xrspatial.multispectral.true_color` | دالة |
| `كسرسباتيال_مولتيسبيكترال_نبر` | `xrspatial.multispectral.nbr` | دالة |
| `كسرسباتيال_مولتيسبيكترال_نبر_2` | `xrspatial.multispectral.nbr2` | دالة |
| `كسرسباتيال_مولتيسبيكترال_ندفي` | `xrspatial.multispectral.ndvi` | دالة |
| `كسرسباتيال_مولتيسبيكترال_ندمي` | `xrspatial.multispectral.ndmi` | دالة |
| `كسرسباتيال_مولتيسبيكترال_يبي` | `xrspatial.multispectral.ebbi` | دالة |
| `كسرسباتيال_مولتيسبيكترال_يفي` | `xrspatial.multispectral.evi` | دالة |
| `كسرسباتيال_وتيلس_اري_نوع_فونكتيون_مابينج` | `xrspatial.utils.ArrayTypeFunctionMapping` | دالة |
| `كسرسباتيال_وتيلس_باندس_إلى_يمج` | `xrspatial.utils.bands_to_img` | دالة |
| `كسرسباتيال_وتيلس_جلب_داتاري_ريسولوتيون` | `xrspatial.utils.get_dataarray_resolution` | دالة |
| `كسرسباتيال_وتيلس_جلب_كسي_مدى` | `xrspatial.utils.get_xy_range` | دالة |
| `كسرسباتيال_وتيلس_فاليدات_اريس` | `xrspatial.utils.validate_arrays` | دالة |
| `كسرسباتيال_وتيلس_كالك_ريس` | `xrspatial.utils.calc_res` | دالة |
| `كسرسباتيال_وتيلس_كالك_كودا_ديمس` | `xrspatial.utils.calc_cuda_dims` | دالة |
| `كسرسباتيال_وتيلس_كانفاس_ليك` | `xrspatial.utils.canvas_like` | دالة |
| `كسرسباتيال_وتيلس_كودا_ارجس` | `xrspatial.utils.cuda_args` | دالة |
| `كسرسباتيال_وتيلس_كولور_قيم` | `xrspatial.utils.color_values` | دالة |
| `كسرسباتيال_وتيلس_لنجلات_إلى_ميتيرس` | `xrspatial.utils.lnglat_to_meters` | دالة |
| `كسرسباتيال_وتيلس_نوت_يمبليمينتيد_فونك` | `xrspatial.utils.not_implemented_func` | دالة |
| `كسرسباتيال_وتيلس_هل_داسك_كوبي` | `xrspatial.utils.is_dask_cupy` | دالة |
| `كسرسباتيال_وتيلس_هل_كوبي_اري` | `xrspatial.utils.is_cupy_array` | دالة |
| `كسرسباتيال_وتيلس_هل_كوبي_باكيد` | `xrspatial.utils.is_cupy_backed` | دالة |
| `كسرسباتيال_وتيلس_هيغت_يمبليد_حسب_اسبيكت_راتيو` | `xrspatial.utils.height_implied_by_aspect_ratio` | دالة |
| `كسرسباتيال_وتيلس_وارن_يف_ونيت_ميسماتش` | `xrspatial.utils.warn_if_unit_mismatch` | دالة |
| `كسرسباتيال_وتيلس_يملك_داسك_اري` | `xrspatial.utils.has_dask_array` | دالة |
| `كسرسباتيال_وتيلس_يملك_داسك_داتافرام` | `xrspatial.utils.has_dask_dataframe` | دالة |
| `كسرسباتيال_وتيلس_يملك_كودا_اند_كوبي` | `xrspatial.utils.has_cuda_and_cupy` | دالة |
| `كسرسباتيال_يسري_تشونكير` | `xrspatial.esri.chunker` | دالة |
| `كسرسباتيال_يسري_فيتوريسيت_إلى_داتافرام` | `xrspatial.esri.featureset_to_dataframe` | دالة |
| `كسرسباتيال_يسري_كويري_إلى_داتافرام` | `xrspatial.esri.query_to_dataframe` | دالة |
| `كسرسباتيال_يسري_كويري_لير` | `xrspatial.esri.query_layer` | دالة |
| `كسرسباتيال_باثفيندينج_NONE` | `xrspatial.pathfinding.NONE` | ثابت |
| `كسرسباتيال_جيوديسيك_INV_2R` | `xrspatial.geodesic.INV_2R` | ثابت |
| `كسرسباتيال_جيوديسيك_WGS84_A` | `xrspatial.geodesic.WGS84_A` | ثابت |
| `كسرسباتيال_جيوديسيك_WGS84_A2` | `xrspatial.geodesic.WGS84_A2` | ثابت |
| `كسرسباتيال_جيوديسيك_WGS84_B` | `xrspatial.geodesic.WGS84_B` | ثابت |
| `كسرسباتيال_جيوديسيك_WGS84_B2` | `xrspatial.geodesic.WGS84_B2` | ثابت |
| `كسرسباتيال_جيوديسيك_WGS84_R_MEAN` | `xrspatial.geodesic.WGS84_R_MEAN` | ثابت |
| `كسرسباتيال_زونال_TOTAL_COUNT` | `xrspatial.zonal.TOTAL_COUNT` | ثابت |
| `كسرسباتيال_كونفولوتيون_FOOT` | `xrspatial.convolution.FOOT` | ثابت |
| `كسرسباتيال_كونفولوتيون_METER` | `xrspatial.convolution.METER` | ثابت |
| `كسرسباتيال_كونفولوتيون_MILE` | `xrspatial.convolution.MILE` | ثابت |
| `كسرسباتيال_كونفولوتيون_افتراضي_UNIT` | `xrspatial.convolution.DEFAULT_UNIT` | ثابت |
| `كسرسباتيال_كونفولوتيون_كيلوميتير` | `xrspatial.convolution.KILOMETER` | ثابت |
