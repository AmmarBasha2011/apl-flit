# مكتبة flit للغة APL

نشر حزم بايثون البسيطة. كلمات عربية للغة APL تلف حزمة Python الحقيقية `flit`.

## التثبيت

```
عمار مكتبة تحميل flit
```

أو من داخل مشروعك:

```apl
استورد flit
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `flit`، فلازم تكون متسطبة:

```
pip install flit
```

## الكلمات اللي بتضيفها

**89 عنصراً عربياً** (الدوال: 84، الثوابت: 5).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `فليت_أضف_شاريد_بويلد_خيارات` | `flit.add_shared_build_options` | دالة |
| `فليت_أضف_شاريد_ينستال_خيارات` | `flit.add_shared_install_options` | دالة |
| `فليت_إعداد_اقرأ_فليت_إعداد` | `flit.config.read_flit_config` | دالة |
| `فليت_بويلد_مين` | `flit.build.main` | دالة |
| `فليت_بويلد_ونباكيد_تاربال` | `flit.build.unpacked_tarball` | دالة |
| `فليت_بيثون_نوت_فاوند_خطأ` | `flit.PythonNotFoundError` | دالة |
| `فليت_تومليفي_كاس_سينسيتيف_إعداد_بارسير` | `flit.tomlify.CaseSensitiveConfigParser` | دالة |
| `فليت_تومليفي_كونفيرت` | `flit.tomlify.convert` | دالة |
| `فليت_تومليفي_مين` | `flit.tomlify.main` | دالة |
| `فليت_جد_بيثون_يكسيكوتابل` | `flit.find_python_executable` | دالة |
| `فليت_سديست_اوتو_باكاجيس` | `flit.sdist.auto_packages` | دالة |
| `فليت_سديست_تضمين_مسار` | `flit.sdist.include_path` | دالة |
| `فليت_سديست_روليس_اقرأ_جيتيجنور` | `flit.sdist_rules.read_gitignore` | دالة |
| `فليت_سديست_روليس_اوتو_استثناء` | `flit.sdist_rules.auto_exclude` | دالة |
| `فليت_سديست_روليس_مين` | `flit.sdist_rules.main` | دالة |
| `فليت_سديست_روليس_يس_يجنوريد` | `flit.sdist_rules.is_ignored` | دالة |
| `فليت_سديست_سديست_بويلدير` | `flit.sdist.SdistBuilder` | دالة |
| `فليت_سديست_سديست_بويلدير_سيليكت_فيليس` | `flit.sdist.SdistBuilder.select_files` | دالة |
| `فليت_سديست_سديست_بويلدير_فروم_يني_مسار` | `flit.sdist.SdistBuilder.from_ini_path` | دالة |
| `فليت_سديست_كونفيرت_ريكويريس` | `flit.sdist.convert_requires` | دالة |
| `فليت_سديست_ناميسباك_باكاجيس` | `flit.sdist.namespace_packages` | دالة |
| `فليت_فاليدات_جلب_ذاكرة_مؤقتة_دير` | `flit.validate.get_cache_dir` | دالة |
| `فليت_فاليدات_فاليدات_إعداد` | `flit.validate.validate_config` | دالة |
| `فليت_فاليدات_فاليدات_اسم` | `flit.validate.validate_name` | دالة |
| `فليت_فاليدات_فاليدات_بروجيكت_ورلس` | `flit.validate.validate_project_urls` | دالة |
| `فليت_فاليدات_فاليدات_ريدم_رست` | `flit.validate.validate_readme_rst` | دالة |
| `فليت_فاليدات_فاليدات_ريكويريس_بيثون` | `flit.validate.validate_requires_python` | دالة |
| `فليت_فاليدات_فاليدات_ريكويريس_ديست` | `flit.validate.validate_requires_dist` | دالة |
| `فليت_فاليدات_فاليدات_كلاسيفيرس` | `flit.validate.validate_classifiers` | دالة |
| `فليت_فاليدات_فاليدات_ورل` | `flit.validate.validate_url` | دالة |
| `فليت_فاليدات_فاليدات_ينتريبوينتس` | `flit.validate.validate_entrypoints` | دالة |
| `فليت_فاليدات_فاليدات_ينفيرونمينت_ماركير` | `flit.validate.validate_environment_marker` | دالة |
| `فليت_فكس_جيت_قائمة_تراكيد_فيليس` | `flit.vcs.git.list_tracked_files` | دالة |
| `فليت_فكس_جيت_قائمة_ونتراكيد_ديليتيد_فيليس` | `flit.vcs.git.list_untracked_deleted_files` | دالة |
| `فليت_فكس_هج_جد_ريبو_روت` | `flit.vcs.hg.find_repo_root` | دالة |
| `فليت_فكس_هج_قائمة_تراكيد_فيليس` | `flit.vcs.hg.list_tracked_files` | دالة |
| `فليت_فكس_هج_قائمة_ونتراكيد_ديليتيد_فيليس` | `flit.vcs.hg.list_untracked_deleted_files` | دالة |
| `فليت_فكس_يدينتيفي_فكس` | `flit.vcs.identify_vcs` | دالة |
| `فليت_فيندوريزيد_ريدم_رست_اقرأ_مي_HTML_ترانسلاتور` | `flit.vendorized.readme.rst.ReadMeHTMLTranslator` | دالة |
| `فليت_فيندوريزيد_ريدم_رست_اقرأ_مي_HTML_ترانسلاتور_يمبتيتاج` | `flit.vendorized.readme.rst.ReadMeHTMLTranslator.emptytag` | دالة |
| `فليت_فيندوريزيد_ريدم_رست_ريندير` | `flit.vendorized.readme.rst.render` | دالة |
| `فليت_مين` | `flit.main` | دالة |
| `فليت_وبلود_اكتب_بيبيرك` | `flit.upload.write_pypirc` | دالة |
| `فليت_وبلود_بويلد_بوست_بيانات` | `flit.upload.build_post_data` | دالة |
| `فليت_وبلود_جد_توكين` | `flit.upload.find_token` | دالة |
| `فليت_وبلود_جلب_باسورد` | `flit.upload.get_password` | دالة |
| `فليت_وبلود_جلب_ريبوسيتوري` | `flit.upload.get_repository` | دالة |
| `فليت_وبلود_جلب_ريبوسيتوريس` | `flit.upload.get_repositories` | دالة |
| `فليت_وبلود_دو_وبلود` | `flit.upload.do_upload` | دالة |
| `فليت_وبلود_ريبو_ديتيلس` | `flit.upload.RepoDetails` | دالة |
| `فليت_وبلود_مين` | `flit.upload.main` | دالة |
| `فليت_وبلود_نورماليز_ريبوسيتوري_ورل` | `flit.upload.normalize_repository_url` | دالة |
| `فليت_وبلود_وبلود_ريجيكتيد_خطأ` | `flit.upload.UploadRejectedError` | دالة |
| `فليت_وبلود_وبلود_ملف` | `flit.upload.upload_file` | دالة |
| `فليت_وهيل_ماك_وهيل_ين` | `flit.wheel.make_wheel_in` | دالة |
| `فليت_وهيل_وهيل_بويلدير` | `flit.wheel.WheelBuilder` | دالة |
| `فليت_ينستال_تيست_وريتابل_دير` | `flit.install.test_writable_dir` | دالة |
| `فليت_ينستال_ديبيندينسي_خطأ` | `flit.install.DependencyError` | دالة |
| `فليت_ينستال_روت_ينستال_خطأ` | `flit.install.RootInstallError` | دالة |
| `فليت_ينستال_ينستالير` | `flit.install.Installer` | دالة |
| `فليت_ينستال_ينستالير_اكتب_ديست_معلومات` | `flit.install.Installer.write_dist_info` | دالة |
| `فليت_ينستال_ينستالير_فروم_يني_مسار` | `flit.install.Installer.from_ini_path` | دالة |
| `فليت_ينستال_ينستالير_ينستال` | `flit.install.Installer.install` | دالة |
| `فليت_ينستال_ينستالير_ينستال_بيانات_دير` | `flit.install.Installer.install_data_dir` | دالة |
| `فليت_ينستال_ينستالير_ينستال_ديريكتلي` | `flit.install.Installer.install_directly` | دالة |
| `فليت_ينستال_ينستالير_ينستال_ريقس_مي_بيثون_يف_نيديد` | `flit.install.Installer.install_reqs_my_python_if_needed` | دالة |
| `فليت_ينستال_ينستالير_ينستال_ريكويريمينتس` | `flit.install.Installer.install_requirements` | دالة |
| `فليت_ينستال_ينستالير_ينستال_سكريبتس` | `flit.install.Installer.install_scripts` | دالة |
| `فليت_ينستال_ينستالير_ينستال_ويث_بيب` | `flit.install.Installer.install_with_pip` | دالة |
| `فليت_ينيت_تيرمينال_ينيتير` | `flit.init.TerminalIniter` | دالة |
| `فليت_ينيت_تيرمينال_ينيتير_برومبت_خيارات` | `flit.init.TerminalIniter.prompt_options` | دالة |
| `فليت_ينيت_تيرمينال_ينيتير_برومبت_نص` | `flit.init.TerminalIniter.prompt_text` | دالة |
| `فليت_ينيت_تيرمينال_ينيتير_ينيتياليس` | `flit.init.TerminalIniter.initialise` | دالة |
| `فليت_ينيت_جلب_بيانات_دير` | `flit.init.get_data_dir` | دالة |
| `فليت_ينيت_جلب_ديفاولتس` | `flit.init.get_defaults` | دالة |
| `فليت_ينيت_ستور_ديفاولتس` | `flit.init.store_defaults` | دالة |
| `فليت_ينيت_ينيتير_أساس` | `flit.init.IniterBase` | دالة |
| `فليت_ينيت_ينيتير_أساس_اكتب_ليسينس` | `flit.init.IniterBase.write_license` | دالة |
| `فليت_ينيت_ينيتير_أساس_جد_ريدم` | `flit.init.IniterBase.find_readme` | دالة |
| `فليت_ينيت_ينيتير_أساس_جويس_مودول_اسم` | `flit.init.IniterBase.guess_module_name` | دالة |
| `فليت_ينيت_ينيتير_أساس_حدّث_ديفاولتس` | `flit.init.IniterBase.update_defaults` | دالة |
| `فليت_ينيت_ينيتير_أساس_فاليدات_مودول_اسم` | `flit.init.IniterBase.validate_module_name` | دالة |
| `فليت_ينيت_ينيتير_أساس_فاليدات_هوميباج` | `flit.init.IniterBase.validate_homepage` | دالة |
| `فليت_ينيت_ينيتير_أساس_فاليدات_يميل` | `flit.init.IniterBase.validate_email` | دالة |
| `فليت_تومليفي_تيمبلات` | `flit.tomlify.TEMPLATE` | ثابت |
| `فليت_سديست_SETUP` | `flit.sdist.SETUP` | ثابت |
| `فليت_وبلود_PYPI` | `flit.upload.PYPI` | ثابت |
| `فليت_وبلود_بيبيرك_افتراضي` | `flit.upload.PYPIRC_DEFAULT` | ثابت |
| `فليت_ينيت_تيمبلات` | `flit.init.TEMPLATE` | ثابت |
