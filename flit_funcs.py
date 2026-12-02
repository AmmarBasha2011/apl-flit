"""مولّد تلقائياً — مكتبة flit لـ APL.

نشر حزم بايثون البسيطة.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية flit، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

FLIT_FUNCS = {
    "فليت_أضف_شاريد_بويلد_خيارات": "flit.add_shared_build_options",
    "فليت_أضف_شاريد_ينستال_خيارات": "flit.add_shared_install_options",
    "فليت_إعداد_اقرأ_فليت_إعداد": "flit.config.read_flit_config",
    "فليت_بويلد_مين": "flit.build.main",
    "فليت_بويلد_ونباكيد_تاربال": "flit.build.unpacked_tarball",
    "فليت_بيثون_نوت_فاوند_خطأ": "flit.PythonNotFoundError",
    "فليت_تومليفي_كاس_سينسيتيف_إعداد_بارسير": "flit.tomlify.CaseSensitiveConfigParser",
    "فليت_تومليفي_كونفيرت": "flit.tomlify.convert",
    "فليت_تومليفي_مين": "flit.tomlify.main",
    "فليت_جد_بيثون_يكسيكوتابل": "flit.find_python_executable",
    "فليت_سديست_اوتو_باكاجيس": "flit.sdist.auto_packages",
    "فليت_سديست_تضمين_مسار": "flit.sdist.include_path",
    "فليت_سديست_روليس_اقرأ_جيتيجنور": "flit.sdist_rules.read_gitignore",
    "فليت_سديست_روليس_اوتو_استثناء": "flit.sdist_rules.auto_exclude",
    "فليت_سديست_روليس_مين": "flit.sdist_rules.main",
    "فليت_سديست_روليس_يس_يجنوريد": "flit.sdist_rules.is_ignored",
    "فليت_سديست_سديست_بويلدير": "flit.sdist.SdistBuilder",
    "فليت_سديست_سديست_بويلدير_سيليكت_فيليس": "flit.sdist.SdistBuilder.select_files",
    "فليت_سديست_سديست_بويلدير_فروم_يني_مسار": "flit.sdist.SdistBuilder.from_ini_path",
    "فليت_سديست_كونفيرت_ريكويريس": "flit.sdist.convert_requires",
    "فليت_سديست_ناميسباك_باكاجيس": "flit.sdist.namespace_packages",
    "فليت_فاليدات_جلب_ذاكرة_مؤقتة_دير": "flit.validate.get_cache_dir",
    "فليت_فاليدات_فاليدات_إعداد": "flit.validate.validate_config",
    "فليت_فاليدات_فاليدات_اسم": "flit.validate.validate_name",
    "فليت_فاليدات_فاليدات_بروجيكت_ورلس": "flit.validate.validate_project_urls",
    "فليت_فاليدات_فاليدات_ريدم_رست": "flit.validate.validate_readme_rst",
    "فليت_فاليدات_فاليدات_ريكويريس_بيثون": "flit.validate.validate_requires_python",
    "فليت_فاليدات_فاليدات_ريكويريس_ديست": "flit.validate.validate_requires_dist",
    "فليت_فاليدات_فاليدات_كلاسيفيرس": "flit.validate.validate_classifiers",
    "فليت_فاليدات_فاليدات_ورل": "flit.validate.validate_url",
    "فليت_فاليدات_فاليدات_ينتريبوينتس": "flit.validate.validate_entrypoints",
    "فليت_فاليدات_فاليدات_ينفيرونمينت_ماركير": "flit.validate.validate_environment_marker",
    "فليت_فكس_جيت_قائمة_تراكيد_فيليس": "flit.vcs.git.list_tracked_files",
    "فليت_فكس_جيت_قائمة_ونتراكيد_ديليتيد_فيليس": "flit.vcs.git.list_untracked_deleted_files",
    "فليت_فكس_هج_جد_ريبو_روت": "flit.vcs.hg.find_repo_root",
    "فليت_فكس_هج_قائمة_تراكيد_فيليس": "flit.vcs.hg.list_tracked_files",
    "فليت_فكس_هج_قائمة_ونتراكيد_ديليتيد_فيليس": "flit.vcs.hg.list_untracked_deleted_files",
    "فليت_فكس_يدينتيفي_فكس": "flit.vcs.identify_vcs",
    "فليت_فيندوريزيد_ريدم_رست_اقرأ_مي_HTML_ترانسلاتور": "flit.vendorized.readme.rst.ReadMeHTMLTranslator",
    "فليت_فيندوريزيد_ريدم_رست_اقرأ_مي_HTML_ترانسلاتور_يمبتيتاج": "flit.vendorized.readme.rst.ReadMeHTMLTranslator.emptytag",
    "فليت_فيندوريزيد_ريدم_رست_ريندير": "flit.vendorized.readme.rst.render",
    "فليت_مين": "flit.main",
    "فليت_وبلود_اكتب_بيبيرك": "flit.upload.write_pypirc",
    "فليت_وبلود_بويلد_بوست_بيانات": "flit.upload.build_post_data",
    "فليت_وبلود_جد_توكين": "flit.upload.find_token",
    "فليت_وبلود_جلب_باسورد": "flit.upload.get_password",
    "فليت_وبلود_جلب_ريبوسيتوري": "flit.upload.get_repository",
    "فليت_وبلود_جلب_ريبوسيتوريس": "flit.upload.get_repositories",
    "فليت_وبلود_دو_وبلود": "flit.upload.do_upload",
    "فليت_وبلود_ريبو_ديتيلس": "flit.upload.RepoDetails",
    "فليت_وبلود_مين": "flit.upload.main",
    "فليت_وبلود_نورماليز_ريبوسيتوري_ورل": "flit.upload.normalize_repository_url",
    "فليت_وبلود_وبلود_ريجيكتيد_خطأ": "flit.upload.UploadRejectedError",
    "فليت_وبلود_وبلود_ملف": "flit.upload.upload_file",
    "فليت_وهيل_ماك_وهيل_ين": "flit.wheel.make_wheel_in",
    "فليت_وهيل_وهيل_بويلدير": "flit.wheel.WheelBuilder",
    "فليت_ينستال_تيست_وريتابل_دير": "flit.install.test_writable_dir",
    "فليت_ينستال_ديبيندينسي_خطأ": "flit.install.DependencyError",
    "فليت_ينستال_روت_ينستال_خطأ": "flit.install.RootInstallError",
    "فليت_ينستال_ينستالير": "flit.install.Installer",
    "فليت_ينستال_ينستالير_اكتب_ديست_معلومات": "flit.install.Installer.write_dist_info",
    "فليت_ينستال_ينستالير_فروم_يني_مسار": "flit.install.Installer.from_ini_path",
    "فليت_ينستال_ينستالير_ينستال": "flit.install.Installer.install",
    "فليت_ينستال_ينستالير_ينستال_بيانات_دير": "flit.install.Installer.install_data_dir",
    "فليت_ينستال_ينستالير_ينستال_ديريكتلي": "flit.install.Installer.install_directly",
    "فليت_ينستال_ينستالير_ينستال_ريقس_مي_بيثون_يف_نيديد": "flit.install.Installer.install_reqs_my_python_if_needed",
    "فليت_ينستال_ينستالير_ينستال_ريكويريمينتس": "flit.install.Installer.install_requirements",
    "فليت_ينستال_ينستالير_ينستال_سكريبتس": "flit.install.Installer.install_scripts",
    "فليت_ينستال_ينستالير_ينستال_ويث_بيب": "flit.install.Installer.install_with_pip",
    "فليت_ينيت_تيرمينال_ينيتير": "flit.init.TerminalIniter",
    "فليت_ينيت_تيرمينال_ينيتير_برومبت_خيارات": "flit.init.TerminalIniter.prompt_options",
    "فليت_ينيت_تيرمينال_ينيتير_برومبت_نص": "flit.init.TerminalIniter.prompt_text",
    "فليت_ينيت_تيرمينال_ينيتير_ينيتياليس": "flit.init.TerminalIniter.initialise",
    "فليت_ينيت_جلب_بيانات_دير": "flit.init.get_data_dir",
    "فليت_ينيت_جلب_ديفاولتس": "flit.init.get_defaults",
    "فليت_ينيت_ستور_ديفاولتس": "flit.init.store_defaults",
    "فليت_ينيت_ينيتير_أساس": "flit.init.IniterBase",
    "فليت_ينيت_ينيتير_أساس_اكتب_ليسينس": "flit.init.IniterBase.write_license",
    "فليت_ينيت_ينيتير_أساس_جد_ريدم": "flit.init.IniterBase.find_readme",
    "فليت_ينيت_ينيتير_أساس_جويس_مودول_اسم": "flit.init.IniterBase.guess_module_name",
    "فليت_ينيت_ينيتير_أساس_حدّث_ديفاولتس": "flit.init.IniterBase.update_defaults",
    "فليت_ينيت_ينيتير_أساس_فاليدات_مودول_اسم": "flit.init.IniterBase.validate_module_name",
    "فليت_ينيت_ينيتير_أساس_فاليدات_هوميباج": "flit.init.IniterBase.validate_homepage",
    "فليت_ينيت_ينيتير_أساس_فاليدات_يميل": "flit.init.IniterBase.validate_email",
}

FLIT_CONSTS = {
    "فليت_تومليفي_تيمبلات": "flit.tomlify.TEMPLATE",
    "فليت_سديست_SETUP": "flit.sdist.SETUP",
    "فليت_وبلود_PYPI": "flit.upload.PYPI",
    "فليت_وبلود_بيبيرك_افتراضي": "flit.upload.PYPIRC_DEFAULT",
    "فليت_ينيت_تيمبلات": "flit.init.TEMPLATE",
}

IMPORT_MODULES = ['flit', 'flit.build', 'flit.config', 'flit.init', 'flit.install', 'flit.log', 'flit.sdist', 'flit.sdist_rules', 'flit.tomlify', 'flit.upload', 'flit.validate', 'flit.vcs', 'flit.vcs.git', 'flit.vcs.hg', 'flit.vendorized.readme.rst', 'flit.wheel']
IMPORT_CHECK = r"(?<![\w.])(?:flit)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

FLIT_HELP = [
    "# flit - نشر حزم بايثون البسيطة",
]

_FLIT_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _flit_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in FLIT_CONSTS:
        return FLIT_CONSTS[word]
    if word in FLIT_FUNCS:
        return FLIT_FUNCS[word] + (open_paren or "")
    return match.group(0)


def FLIT_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _FLIT_TOKEN.sub(_flit_replace, text)
