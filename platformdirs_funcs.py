"""مولّد تلقائياً — مكتبة platformdirs لـ APL.

مسارات النظام القياسية لكل منصة.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية platformdirs، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PLATFORMDIRS_FUNCS = {
    "بلاتفورمديرز_ابي_بلاتفورم_ديرس_ABC": "platformdirs.api.PlatformDirsABC",
    "بلاتفورمديرز_ابي_بلاتفورم_ديرس_ABC_بلاك_إعداد_ملف": "platformdirs.api.PlatformDirsABC.place_config_file",
    "بلاتفورمديرز_ابي_بلاتفورم_ديرس_ABC_بلاك_بيانات_ملف": "platformdirs.api.PlatformDirsABC.place_data_file",
    "بلاتفورمديرز_ابي_بلاتفورم_ديرس_ABC_بلاك_حالة_ملف": "platformdirs.api.PlatformDirsABC.place_state_file",
    "بلاتفورمديرز_ابي_بلاتفورم_ديرس_ABC_بلاك_ذاكرة_مؤقتة_ملف": "platformdirs.api.PlatformDirsABC.place_cache_file",
    "بلاتفورمديرز_ابي_بلاتفورم_ديرس_ABC_بلاك_رونتيم_ملف": "platformdirs.api.PlatformDirsABC.place_runtime_file",
    "بلاتفورمديرز_ابي_بلاتفورم_ديرس_ABC_بلاك_سجل_ملف": "platformdirs.api.PlatformDirsABC.place_log_file",
    "بلاتفورمديرز_ابي_بلاتفورم_ديرس_ABC_تكرار_إعداد_باثس": "platformdirs.api.PlatformDirsABC.iter_config_paths",
    "بلاتفورمديرز_ابي_بلاتفورم_ديرس_ABC_تكرار_إعداد_ديرس": "platformdirs.api.PlatformDirsABC.iter_config_dirs",
    "بلاتفورمديرز_ابي_بلاتفورم_ديرس_ABC_تكرار_بيانات_باثس": "platformdirs.api.PlatformDirsABC.iter_data_paths",
    "بلاتفورمديرز_ابي_بلاتفورم_ديرس_ABC_تكرار_بيانات_ديرس": "platformdirs.api.PlatformDirsABC.iter_data_dirs",
    "بلاتفورمديرز_ابي_بلاتفورم_ديرس_ABC_تكرار_حالة_باثس": "platformdirs.api.PlatformDirsABC.iter_state_paths",
    "بلاتفورمديرز_ابي_بلاتفورم_ديرس_ABC_تكرار_حالة_ديرس": "platformdirs.api.PlatformDirsABC.iter_state_dirs",
    "بلاتفورمديرز_ابي_بلاتفورم_ديرس_ABC_تكرار_ذاكرة_مؤقتة_باثس": "platformdirs.api.PlatformDirsABC.iter_cache_paths",
    "بلاتفورمديرز_ابي_بلاتفورم_ديرس_ABC_تكرار_ذاكرة_مؤقتة_ديرس": "platformdirs.api.PlatformDirsABC.iter_cache_dirs",
    "بلاتفورمديرز_ابي_بلاتفورم_ديرس_ABC_تكرار_رونتيم_باثس": "platformdirs.api.PlatformDirsABC.iter_runtime_paths",
    "بلاتفورمديرز_ابي_بلاتفورم_ديرس_ABC_تكرار_رونتيم_ديرس": "platformdirs.api.PlatformDirsABC.iter_runtime_dirs",
    "بلاتفورمديرز_ابي_بلاتفورم_ديرس_ABC_تكرار_سجل_باثس": "platformdirs.api.PlatformDirsABC.iter_log_paths",
    "بلاتفورمديرز_ابي_بلاتفورم_ديرس_ABC_تكرار_سجل_ديرس": "platformdirs.api.PlatformDirsABC.iter_log_dirs",
    "بلاتفورمديرز_ابي_بلاتفورم_ديرس_ABC_جد_إعداد_فيليس": "platformdirs.api.PlatformDirsABC.find_config_files",
    "بلاتفورمديرز_ابي_بلاتفورم_ديرس_ABC_جد_إعداد_ملف": "platformdirs.api.PlatformDirsABC.find_config_file",
    "بلاتفورمديرز_ابي_بلاتفورم_ديرس_ABC_جد_بيانات_فيليس": "platformdirs.api.PlatformDirsABC.find_data_files",
    "بلاتفورمديرز_ابي_بلاتفورم_ديرس_ABC_جد_بيانات_ملف": "platformdirs.api.PlatformDirsABC.find_data_file",
    "بلاتفورمديرز_ابي_بلاتفورم_ديرس_ABC_جد_حالة_فيليس": "platformdirs.api.PlatformDirsABC.find_state_files",
    "بلاتفورمديرز_ابي_بلاتفورم_ديرس_ABC_جد_حالة_ملف": "platformdirs.api.PlatformDirsABC.find_state_file",
    "بلاتفورمديرز_ابي_بلاتفورم_ديرس_ABC_جد_ذاكرة_مؤقتة_فيليس": "platformdirs.api.PlatformDirsABC.find_cache_files",
    "بلاتفورمديرز_ابي_بلاتفورم_ديرس_ABC_جد_ذاكرة_مؤقتة_ملف": "platformdirs.api.PlatformDirsABC.find_cache_file",
    "بلاتفورمديرز_ابي_بلاتفورم_ديرس_ABC_جد_رونتيم_فيليس": "platformdirs.api.PlatformDirsABC.find_runtime_files",
    "بلاتفورمديرز_ابي_بلاتفورم_ديرس_ABC_جد_رونتيم_ملف": "platformdirs.api.PlatformDirsABC.find_runtime_file",
    "بلاتفورمديرز_ابي_بلاتفورم_ديرس_ABC_جد_سجل_فيليس": "platformdirs.api.PlatformDirsABC.find_log_files",
    "بلاتفورمديرز_ابي_بلاتفورم_ديرس_ABC_جد_سجل_ملف": "platformdirs.api.PlatformDirsABC.find_log_file",
    "بلاتفورمديرز_ابي_رونتيم_دير_وارنينج": "platformdirs.api.RuntimeDirWarning",
    "بلاتفورمديرز_اندرويد_اندرويد": "platformdirs.android.Android",
    "بلاتفورمديرز_سيت_إعداد_دير": "platformdirs.site_config_dir",
    "بلاتفورمديرز_سيت_إعداد_مسار": "platformdirs.site_config_path",
    "بلاتفورمديرز_سيت_ابليكاتيونس_دير": "platformdirs.site_applications_dir",
    "بلاتفورمديرز_سيت_ابليكاتيونس_مسار": "platformdirs.site_applications_path",
    "بلاتفورمديرز_سيت_بيانات_دير": "platformdirs.site_data_dir",
    "بلاتفورمديرز_سيت_بيانات_مسار": "platformdirs.site_data_path",
    "بلاتفورمديرز_سيت_بين_دير": "platformdirs.site_bin_dir",
    "بلاتفورمديرز_سيت_بين_مسار": "platformdirs.site_bin_path",
    "بلاتفورمديرز_سيت_حالة_دير": "platformdirs.site_state_dir",
    "بلاتفورمديرز_سيت_حالة_مسار": "platformdirs.site_state_path",
    "بلاتفورمديرز_سيت_ذاكرة_مؤقتة_دير": "platformdirs.site_cache_dir",
    "بلاتفورمديرز_سيت_ذاكرة_مؤقتة_مسار": "platformdirs.site_cache_path",
    "بلاتفورمديرز_سيت_رونتيم_دير": "platformdirs.site_runtime_dir",
    "بلاتفورمديرز_سيت_رونتيم_مسار": "platformdirs.site_runtime_path",
    "بلاتفورمديرز_سيت_سجل_دير": "platformdirs.site_log_dir",
    "بلاتفورمديرز_سيت_سجل_مسار": "platformdirs.site_log_path",
    "بلاتفورمديرز_ماكوس_ماك_OS": "platformdirs.macos.MacOS",
    "بلاتفورمديرز_ماكوس_ماك_OS_بلاك_رونتيم_ملف": "platformdirs.macos.MacOS.place_runtime_file",
    "بلاتفورمديرز_نوافذ_جلب_وين_فولدير": "platformdirs.windows.get_win_folder",
    "بلاتفورمديرز_نوافذ_جلب_وين_فولدير_فروم_ريجيستري": "platformdirs.windows.get_win_folder_from_registry",
    "بلاتفورمديرز_نوافذ_جلب_وين_فولدير_فروم_ينف_فارس": "platformdirs.windows.get_win_folder_from_env_vars",
    "بلاتفورمديرز_نوافذ_جلب_وين_فولدير_فيا_كتيبيس": "platformdirs.windows.get_win_folder_via_ctypes",
    "بلاتفورمديرز_نوافذ_جلب_وين_فولدير_يف_كسيدل_اسم_نوت_ينف_فار": "platformdirs.windows.get_win_folder_if_csidl_name_not_env_var",
    "بلاتفورمديرز_نوافذ_نوافذ": "platformdirs.windows.Windows",
    "بلاتفورمديرز_وسير_إعداد_دير": "platformdirs.user_config_dir",
    "بلاتفورمديرز_وسير_إعداد_مسار": "platformdirs.user_config_path",
    "بلاتفورمديرز_وسير_ابليكاتيونس_دير": "platformdirs.user_applications_dir",
    "بلاتفورمديرز_وسير_ابليكاتيونس_مسار": "platformdirs.user_applications_path",
    "بلاتفورمديرز_وسير_بروجيكتس_دير": "platformdirs.user_projects_dir",
    "بلاتفورمديرز_وسير_بروجيكتس_مسار": "platformdirs.user_projects_path",
    "بلاتفورمديرز_وسير_بريفيرينك_دير": "platformdirs.user_preference_dir",
    "بلاتفورمديرز_وسير_بريفيرينك_مسار": "platformdirs.user_preference_path",
    "بلاتفورمديرز_وسير_بوبليكشار_دير": "platformdirs.user_publicshare_dir",
    "بلاتفورمديرز_وسير_بوبليكشار_مسار": "platformdirs.user_publicshare_path",
    "بلاتفورمديرز_وسير_بيانات_دير": "platformdirs.user_data_dir",
    "بلاتفورمديرز_وسير_بيانات_مسار": "platformdirs.user_data_path",
    "بلاتفورمديرز_وسير_بيكتوريس_دير": "platformdirs.user_pictures_dir",
    "بلاتفورمديرز_وسير_بيكتوريس_مسار": "platformdirs.user_pictures_path",
    "بلاتفورمديرز_وسير_بين_دير": "platformdirs.user_bin_dir",
    "بلاتفورمديرز_وسير_بين_مسار": "platformdirs.user_bin_path",
    "بلاتفورمديرز_وسير_تيمبلاتيس_دير": "platformdirs.user_templates_dir",
    "بلاتفورمديرز_وسير_تيمبلاتيس_مسار": "platformdirs.user_templates_path",
    "بلاتفورمديرز_وسير_حالة_دير": "platformdirs.user_state_dir",
    "بلاتفورمديرز_وسير_حالة_مسار": "platformdirs.user_state_path",
    "بلاتفورمديرز_وسير_دوكومينتس_دير": "platformdirs.user_documents_dir",
    "بلاتفورمديرز_وسير_دوكومينتس_مسار": "platformdirs.user_documents_path",
    "بلاتفورمديرز_وسير_دونلودس_دير": "platformdirs.user_downloads_dir",
    "بلاتفورمديرز_وسير_دونلودس_مسار": "platformdirs.user_downloads_path",
    "بلاتفورمديرز_وسير_ديسكتوب_دير": "platformdirs.user_desktop_dir",
    "بلاتفورمديرز_وسير_ديسكتوب_مسار": "platformdirs.user_desktop_path",
    "بلاتفورمديرز_وسير_ذاكرة_مؤقتة_دير": "platformdirs.user_cache_dir",
    "بلاتفورمديرز_وسير_ذاكرة_مؤقتة_مسار": "platformdirs.user_cache_path",
    "بلاتفورمديرز_وسير_رونتيم_دير": "platformdirs.user_runtime_dir",
    "بلاتفورمديرز_وسير_رونتيم_مسار": "platformdirs.user_runtime_path",
    "بلاتفورمديرز_وسير_سجل_دير": "platformdirs.user_log_dir",
    "بلاتفورمديرز_وسير_سجل_مسار": "platformdirs.user_log_path",
    "بلاتفورمديرز_وسير_فونتس_دير": "platformdirs.user_fonts_dir",
    "بلاتفورمديرز_وسير_فونتس_مسار": "platformdirs.user_fonts_path",
    "بلاتفورمديرز_وسير_فيديوس_دير": "platformdirs.user_videos_dir",
    "بلاتفورمديرز_وسير_فيديوس_مسار": "platformdirs.user_videos_path",
    "بلاتفورمديرز_وسير_موسيك_دير": "platformdirs.user_music_dir",
    "بلاتفورمديرز_وسير_موسيك_مسار": "platformdirs.user_music_path",
    "بلاتفورمديرز_ونيكس_ونيكس": "platformdirs.unix.Unix",
    "بلاتفورمديرز_ونيكس_ونيكس_بلاك_رونتيم_ملف": "platformdirs.unix.Unix.place_runtime_file",
    "بلاتفورمديرز_يوس_IOS": "platformdirs.ios.IOS",
}

PLATFORMDIRS_CONSTS = {
    "بلاتفورمديرز_TYPE_تشيكينج": "platformdirs.TYPE_CHECKING",
    "بلاتفورمديرز_ابي_TYPE_تشيكينج": "platformdirs.api.TYPE_CHECKING",
    "بلاتفورمديرز_اندرويد_TYPE_تشيكينج": "platformdirs.android.TYPE_CHECKING",
    "بلاتفورمديرز_ماكوس_TYPE_تشيكينج": "platformdirs.macos.TYPE_CHECKING",
    "بلاتفورمديرز_نوافذ_TYPE_تشيكينج": "platformdirs.windows.TYPE_CHECKING",
    "بلاتفورمديرز_ونيكس_TYPE_تشيكينج": "platformdirs.unix.TYPE_CHECKING",
    "بلاتفورمديرز_ونيكس_رونتيم_DIR_MODE": "platformdirs.unix.RUNTIME_DIR_MODE",
}

IMPORT_MODULES = ['platformdirs', 'platformdirs.android', 'platformdirs.api', 'platformdirs.ios', 'platformdirs.macos', 'platformdirs.unix', 'platformdirs.windows']
IMPORT_CHECK = r"(?<![\w.])(?:platformdirs)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PLATFORMDIRS_HELP = [
    "# platformdirs - مسارات النظام القياسية لكل منصة",
]

_PLATFORMDIRS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _platformdirs_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PLATFORMDIRS_CONSTS:
        return PLATFORMDIRS_CONSTS[word]
    if word in PLATFORMDIRS_FUNCS:
        return PLATFORMDIRS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PLATFORMDIRS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PLATFORMDIRS_TOKEN.sub(_platformdirs_replace, text)
