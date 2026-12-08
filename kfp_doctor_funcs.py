"""مولّد تلقائياً — مكتبة kfp_doctor لـ APL.

مكتبة kfp_doctor للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية kfp_doctor، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

KFP_DOCTOR_FUNCS = {
    "كفب_دوكتور_إعداد_جينيراتور_إعداد_تيمبلات": "kfp_doctor.config_generator.ConfigTemplate",
    "كفب_دوكتور_إعداد_جينيراتور_إعداد_جينيراتور": "kfp_doctor.config_generator.ConfigGenerator",
    "كفب_دوكتور_إعداد_جينيراتور_إعداد_جينيراتور_اناليز_بيبيلين_فور_إعداد": "kfp_doctor.config_generator.ConfigGenerator.analyze_pipeline_for_config",
    "كفب_دوكتور_إعداد_جينيراتور_إعداد_جينيراتور_جلب_افيلابل_تيمبلاتيس": "kfp_doctor.config_generator.ConfigGenerator.get_available_templates",
    "كفب_دوكتور_إعداد_جينيراتور_إعداد_جينيراتور_جينيرات_إعداد": "kfp_doctor.config_generator.ConfigGenerator.generate_config",
    "كفب_دوكتور_إعداد_جينيراتور_إعداد_جينيراتور_ساف_إعداد": "kfp_doctor.config_generator.ConfigGenerator.save_config",
    "كفب_دوكتور_إعداد_جينيراتور_جينيرات_وبتيمال_إعداد": "kfp_doctor.config_generator.generate_optimal_config",
    "كفب_دوكتور_إعداد_حمّل_إعداد": "kfp_doctor.config.load_config",
    "كفب_دوكتور_اناليزير_اناليز_بيبيلين": "kfp_doctor.analyzer.analyze_pipeline",
    "كفب_دوكتور_اناليزير_بيبيلين_اناليزير": "kfp_doctor.analyzer.PipelineAnalyzer",
    "كفب_دوكتور_اناليزير_بيبيلين_اناليزير_اناليز_بيرفورمانك": "kfp_doctor.analyzer.PipelineAnalyzer.analyze_performance",
    "كفب_دوكتور_اناليزير_بيبيلين_اناليزير_اناليز_ريساورك_وساج": "kfp_doctor.analyzer.PipelineAnalyzer.analyze_resource_usage",
    "كفب_دوكتور_اناليزير_بيبيلين_اناليزير_بارس_كبو_قيمة": "kfp_doctor.analyzer.PipelineAnalyzer.parse_cpu_value",
    "كفب_دوكتور_اناليزير_بيبيلين_اناليزير_بارس_ميموري_قيمة": "kfp_doctor.analyzer.PipelineAnalyzer.parse_memory_value",
    "كفب_دوكتور_اناليزير_بيبيلين_اناليزير_جينيرات_كوست_ريبورت": "kfp_doctor.analyzer.PipelineAnalyzer.generate_cost_report",
    "كفب_دوكتور_اناليزير_بيبيلين_اناليزير_كالكولات_كومبليكسيتي_ميتريكس": "kfp_doctor.analyzer.PipelineAnalyzer.calculate_complexity_metrics",
    "كفب_دوكتور_اناليزير_بيرفورمانك_ينسيغتس": "kfp_doctor.analyzer.PerformanceInsights",
    "كفب_دوكتور_اناليزير_ريساورك_وساج": "kfp_doctor.analyzer.ResourceUsage",
    "كفب_دوكتور_اناليزير_كومبليكسيتي_ميتريكس": "kfp_doctor.analyzer.ComplexityMetrics",
    "كفب_دوكتور_اوتوفيكس_اوتو_فيكس_بيبيلين": "kfp_doctor.autofix.auto_fix_pipeline",
    "كفب_دوكتور_اوتوفيكس_بيبيلين_اوتو_فيكسير": "kfp_doctor.autofix.PipelineAutoFixer",
    "كفب_دوكتور_اوتوفيكس_بيبيلين_اوتو_فيكسير_ابلي_فيكسيس": "kfp_doctor.autofix.PipelineAutoFixer.apply_fixes",
    "كفب_دوكتور_اوتوفيكس_بيبيلين_اوتو_فيكسير_جينيرات_فيكس_سوماري": "kfp_doctor.autofix.PipelineAutoFixer.generate_fix_summary",
    "كفب_دوكتور_اوتوفيكس_بيبيلين_اوتو_فيكسير_فيكس_إعادة_محاولة_بوليسي": "kfp_doctor.autofix.PipelineAutoFixer.fix_retry_policy",
    "كفب_دوكتور_اوتوفيكس_بيبيلين_اوتو_فيكسير_فيكس_سيكوريتي_كونتيكست": "kfp_doctor.autofix.PipelineAutoFixer.fix_security_context",
    "كفب_دوكتور_اوتوفيكس_بيبيلين_اوتو_فيكسير_فيكس_ميسينج_ريساورسيس": "kfp_doctor.autofix.PipelineAutoFixer.fix_missing_resources",
    "كفب_دوكتور_اوتوفيكس_بيبيلين_اوتو_فيكسير_فيكس_ميسينج_ليميتس": "kfp_doctor.autofix.PipelineAutoFixer.fix_missing_limits",
    "كفب_دوكتور_اوتوفيكس_بيبيلين_اوتو_فيكسير_فيكس_هاردكوديد_سيكريتس": "kfp_doctor.autofix.PipelineAutoFixer.fix_hardcoded_secrets",
    "كفب_دوكتور_اوتوفيكس_بيبيلين_اوتو_فيكسير_فيكس_يماج_تاجس": "kfp_doctor.autofix.PipelineAutoFixer.fix_image_tags",
    "كفب_دوكتور_بارسير_جلب_كومبونينتس_فروم_ارجو_وركفلو": "kfp_doctor.parser.get_components_from_argo_workflow",
    "كفب_دوكتور_كلي_اوتبوت_يسويس": "kfp_doctor.cli.output_issues",
    "كفب_دوكتور_كلي_ديسبلي_اناليسيس_ريسولتس": "kfp_doctor.cli.display_analysis_results",
    "كفب_دوكتور_كلي_ديسبلي_فيكس_سوماري": "kfp_doctor.cli.display_fix_summary",
    "كفب_دوكتور_كلي_شغّل_تشيك": "kfp_doctor.cli.run_check",
    "كفب_دوكتور_كلي_شو_سكان_سوماري": "kfp_doctor.cli.show_scan_summary",
    "كفب_دوكتور_كلي_فورمات_اناليسيس_فور_يكسبورت": "kfp_doctor.cli.format_analysis_for_export",
}

KFP_DOCTOR_CONSTS = {
}

IMPORT_MODULES = ['kfp_doctor', 'kfp_doctor.analyzer', 'kfp_doctor.autofix', 'kfp_doctor.cli', 'kfp_doctor.config', 'kfp_doctor.config_generator', 'kfp_doctor.parser']
IMPORT_CHECK = r"(?<![\w.])(?:kfp_doctor)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

KFP_DOCTOR_HELP = [
    "# kfp_doctor - مكتبة kfp_doctor للغة APL",
]

_KFP_DOCTOR_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _kfp_doctor_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in KFP_DOCTOR_CONSTS:
        return KFP_DOCTOR_CONSTS[word]
    if word in KFP_DOCTOR_FUNCS:
        return KFP_DOCTOR_FUNCS[word] + (open_paren or "")
    return match.group(0)


def KFP_DOCTOR_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _KFP_DOCTOR_TOKEN.sub(_kfp_doctor_replace, text)
