Last updated: 2026-12-08

# مكتبة kfp_doctor للغة APL

مكتبة kfp_doctor للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `kfp_doctor`.

## التثبيت

```
عمار مكتبة تحميل kfp_doctor
```

أو من داخل مشروعك:

```apl
استورد kfp_doctor
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `kfp_doctor`، فلازم تكون متسطبة:

```
pip install kfp-doctor
```

## الكلمات اللي بتضيفها

**36 عنصراً عربياً** (الدوال: 36، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `كفب_دوكتور_إعداد_جينيراتور_إعداد_تيمبلات` | `kfp_doctor.config_generator.ConfigTemplate` | دالة |
| `كفب_دوكتور_إعداد_جينيراتور_إعداد_جينيراتور` | `kfp_doctor.config_generator.ConfigGenerator` | دالة |
| `كفب_دوكتور_إعداد_جينيراتور_إعداد_جينيراتور_اناليز_بيبيلين_فور_إعداد` | `kfp_doctor.config_generator.ConfigGenerator.analyze_pipeline_for_config` | دالة |
| `كفب_دوكتور_إعداد_جينيراتور_إعداد_جينيراتور_جلب_افيلابل_تيمبلاتيس` | `kfp_doctor.config_generator.ConfigGenerator.get_available_templates` | دالة |
| `كفب_دوكتور_إعداد_جينيراتور_إعداد_جينيراتور_جينيرات_إعداد` | `kfp_doctor.config_generator.ConfigGenerator.generate_config` | دالة |
| `كفب_دوكتور_إعداد_جينيراتور_إعداد_جينيراتور_ساف_إعداد` | `kfp_doctor.config_generator.ConfigGenerator.save_config` | دالة |
| `كفب_دوكتور_إعداد_جينيراتور_جينيرات_وبتيمال_إعداد` | `kfp_doctor.config_generator.generate_optimal_config` | دالة |
| `كفب_دوكتور_إعداد_حمّل_إعداد` | `kfp_doctor.config.load_config` | دالة |
| `كفب_دوكتور_اناليزير_اناليز_بيبيلين` | `kfp_doctor.analyzer.analyze_pipeline` | دالة |
| `كفب_دوكتور_اناليزير_بيبيلين_اناليزير` | `kfp_doctor.analyzer.PipelineAnalyzer` | دالة |
| `كفب_دوكتور_اناليزير_بيبيلين_اناليزير_اناليز_بيرفورمانك` | `kfp_doctor.analyzer.PipelineAnalyzer.analyze_performance` | دالة |
| `كفب_دوكتور_اناليزير_بيبيلين_اناليزير_اناليز_ريساورك_وساج` | `kfp_doctor.analyzer.PipelineAnalyzer.analyze_resource_usage` | دالة |
| `كفب_دوكتور_اناليزير_بيبيلين_اناليزير_بارس_كبو_قيمة` | `kfp_doctor.analyzer.PipelineAnalyzer.parse_cpu_value` | دالة |
| `كفب_دوكتور_اناليزير_بيبيلين_اناليزير_بارس_ميموري_قيمة` | `kfp_doctor.analyzer.PipelineAnalyzer.parse_memory_value` | دالة |
| `كفب_دوكتور_اناليزير_بيبيلين_اناليزير_جينيرات_كوست_ريبورت` | `kfp_doctor.analyzer.PipelineAnalyzer.generate_cost_report` | دالة |
| `كفب_دوكتور_اناليزير_بيبيلين_اناليزير_كالكولات_كومبليكسيتي_ميتريكس` | `kfp_doctor.analyzer.PipelineAnalyzer.calculate_complexity_metrics` | دالة |
| `كفب_دوكتور_اناليزير_بيرفورمانك_ينسيغتس` | `kfp_doctor.analyzer.PerformanceInsights` | دالة |
| `كفب_دوكتور_اناليزير_ريساورك_وساج` | `kfp_doctor.analyzer.ResourceUsage` | دالة |
| `كفب_دوكتور_اناليزير_كومبليكسيتي_ميتريكس` | `kfp_doctor.analyzer.ComplexityMetrics` | دالة |
| `كفب_دوكتور_اوتوفيكس_اوتو_فيكس_بيبيلين` | `kfp_doctor.autofix.auto_fix_pipeline` | دالة |
| `كفب_دوكتور_اوتوفيكس_بيبيلين_اوتو_فيكسير` | `kfp_doctor.autofix.PipelineAutoFixer` | دالة |
| `كفب_دوكتور_اوتوفيكس_بيبيلين_اوتو_فيكسير_ابلي_فيكسيس` | `kfp_doctor.autofix.PipelineAutoFixer.apply_fixes` | دالة |
| `كفب_دوكتور_اوتوفيكس_بيبيلين_اوتو_فيكسير_جينيرات_فيكس_سوماري` | `kfp_doctor.autofix.PipelineAutoFixer.generate_fix_summary` | دالة |
| `كفب_دوكتور_اوتوفيكس_بيبيلين_اوتو_فيكسير_فيكس_إعادة_محاولة_بوليسي` | `kfp_doctor.autofix.PipelineAutoFixer.fix_retry_policy` | دالة |
| `كفب_دوكتور_اوتوفيكس_بيبيلين_اوتو_فيكسير_فيكس_سيكوريتي_كونتيكست` | `kfp_doctor.autofix.PipelineAutoFixer.fix_security_context` | دالة |
| `كفب_دوكتور_اوتوفيكس_بيبيلين_اوتو_فيكسير_فيكس_ميسينج_ريساورسيس` | `kfp_doctor.autofix.PipelineAutoFixer.fix_missing_resources` | دالة |
| `كفب_دوكتور_اوتوفيكس_بيبيلين_اوتو_فيكسير_فيكس_ميسينج_ليميتس` | `kfp_doctor.autofix.PipelineAutoFixer.fix_missing_limits` | دالة |
| `كفب_دوكتور_اوتوفيكس_بيبيلين_اوتو_فيكسير_فيكس_هاردكوديد_سيكريتس` | `kfp_doctor.autofix.PipelineAutoFixer.fix_hardcoded_secrets` | دالة |
| `كفب_دوكتور_اوتوفيكس_بيبيلين_اوتو_فيكسير_فيكس_يماج_تاجس` | `kfp_doctor.autofix.PipelineAutoFixer.fix_image_tags` | دالة |
| `كفب_دوكتور_بارسير_جلب_كومبونينتس_فروم_ارجو_وركفلو` | `kfp_doctor.parser.get_components_from_argo_workflow` | دالة |
| `كفب_دوكتور_كلي_اوتبوت_يسويس` | `kfp_doctor.cli.output_issues` | دالة |
| `كفب_دوكتور_كلي_ديسبلي_اناليسيس_ريسولتس` | `kfp_doctor.cli.display_analysis_results` | دالة |
| `كفب_دوكتور_كلي_ديسبلي_فيكس_سوماري` | `kfp_doctor.cli.display_fix_summary` | دالة |
| `كفب_دوكتور_كلي_شغّل_تشيك` | `kfp_doctor.cli.run_check` | دالة |
| `كفب_دوكتور_كلي_شو_سكان_سوماري` | `kfp_doctor.cli.show_scan_summary` | دالة |
| `كفب_دوكتور_كلي_فورمات_اناليسيس_فور_يكسبورت` | `kfp_doctor.cli.format_analysis_for_export` | دالة |
