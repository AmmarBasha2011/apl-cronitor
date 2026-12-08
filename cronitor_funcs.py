"""مولّد تلقائياً — مكتبة cronitor لـ APL.

مكتبة cronitor للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية cronitor، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

CRONITOR_FUNCS = {
    "كرونيتور_API_خطأ": "cronitor.APIError",
    "كرونيتور_API_فاليداتيون_خطأ": "cronitor.APIValidationError",
    "كرونيتور_إعداد_فاليداتيون_خطأ": "cronitor.ConfigValidationError",
    "كرونيتور_ابلي_إعداد": "cronitor.apply_config",
    "كرونيتور_اقرأ_إعداد": "cronitor.read_config",
    "كرونيتور_اوثينتيكاتيون_خطأ": "cronitor.AuthenticationError",
    "كرونيتور_تزامن_مونيتورس": "cronitor.sync_monitors",
    "كرونيتور_جوب": "cronitor.job",
    "كرونيتور_جينيرات_إعداد": "cronitor.generate_config",
    "كرونيتور_حالة": "cronitor.State",
    "كرونيتور_خطأ_اب_نوت_فاوند": "cronitor.ErrorAppNotFound",
    "كرونيتور_خطأ_جمّع_نوت_فاوند": "cronitor.ErrorGroupNotFound",
    "كرونيتور_سيليري_جلب_هيديرس_فروم_تاسك": "cronitor.celery.get_headers_from_task",
    "كرونيتور_سيليري_ينيتياليز": "cronitor.celery.initialize",
    "كرونيتور_فاليدات_إعداد": "cronitor.validate_config",
    "كرونيتور_كابتور_بيند_جوب": "cronitor.capture.bind_job",
    "كرونيتور_كابتور_جوب_كونتيكست": "cronitor.capture.JobContext",
    "كرونيتور_كابتور_كابتور_استثناء": "cronitor.capture.capture_exception",
    "كرونيتور_كابتور_كابتور_ميساج": "cronitor.capture.capture_message",
    "كرونيتور_كابتور_كابتور_ونهاندليد": "cronitor.capture.capture_unhandled",
    "كرونيتور_كابتور_كورينت_جوب": "cronitor.capture.current_job",
    "كرونيتور_كابتور_ونبيند_جوب": "cronitor.capture.unbind_job",
    "كرونيتور_مونيتور_إعادة_محاولة_سيسيون": "cronitor.monitor.retry_session",
    "كرونيتور_مونيتور_ستروكت": "cronitor.monitor.Struct",
    "كرونيتور_مونيتور_مونيتور": "cronitor.monitor.Monitor",
    "كرونيتور_مونيتور_مونيتور_احذف": "cronitor.monitor.Monitor.delete",
    "كرونيتور_مونيتور_مونيتور_اس_يامل": "cronitor.monitor.Monitor.as_yaml",
    "كرونيتور_مونيتور_مونيتور_باوس": "cronitor.monitor.Monitor.pause",
    "كرونيتور_مونيتور_مونيتور_بوت": "cronitor.monitor.Monitor.put",
    "كرونيتور_مونيتور_مونيتور_بينج": "cronitor.monitor.Monitor.ping",
    "كرونيتور_مونيتور_مونيتور_قائمة": "cronitor.monitor.Monitor.list",
    "كرونيتور_مونيتور_مونيتور_كابتور_استثناء": "cronitor.monitor.Monitor.capture_exception",
    "كرونيتور_مونيتور_مونيتور_كابتور_ميساج": "cronitor.monitor.Monitor.capture_message",
    "كرونيتور_مونيتور_مونيتور_وك": "cronitor.monitor.Monitor.ok",
    "كرونيتور_مونيتور_مونيتور_ونباوس": "cronitor.monitor.Monitor.unpause",
    "كرونيتور_مونيتور_نوت_فاوند": "cronitor.MonitorNotFound",
    "كرونيتور_يرورس_خطأ_اب": "cronitor.errors.ErrorApp",
    "كرونيتور_يرورس_خطأ_اب_إنشاء": "cronitor.errors.ErrorApp.create",
    "كرونيتور_يرورس_خطأ_اب_احذف": "cronitor.errors.ErrorApp.delete",
    "كرونيتور_يرورس_خطأ_اب_حدّث": "cronitor.errors.ErrorApp.update",
    "كرونيتور_يرورس_خطأ_اب_دوّر_مفتاح": "cronitor.errors.ErrorApp.rotate_key",
    "كرونيتور_يرورس_خطأ_اب_قائمة": "cronitor.errors.ErrorApp.list",
    "كرونيتور_يرورس_خطأ_جمّع": "cronitor.errors.ErrorGroup",
    "كرونيتور_يرورس_خطأ_جمّع_حدّث": "cronitor.errors.ErrorGroup.update",
    "كرونيتور_يرورس_خطأ_جمّع_قائمة": "cronitor.errors.ErrorGroup.list",
    "كرونيتور_يرورس_خطأ_جمّع_يفينت": "cronitor.errors.ErrorGroup.event",
    "كرونيتور_يرورس_خطأ_جمّع_يفينتس": "cronitor.errors.ErrorGroup.events",
    "كرونيتور_ينجيست_أساس_ورل": "cronitor.ingest.base_url",
    "كرونيتور_ينجيست_اوث_هيدير": "cronitor.ingest.auth_header",
    "كرونيتور_ينجيست_ترانسبورت": "cronitor.ingest.Transport",
    "كرونيتور_ينجيست_ترانسبورت_سوبميت_يفينت": "cronitor.ingest.Transport.submit_event",
    "كرونيتور_ينجيست_ترانسبورت_فلوش": "cronitor.ingest.Transport.flush",
    "كرونيتور_ينجيست_جسون_بايتات": "cronitor.ingest.json_bytes",
    "كرونيتور_ينجيست_جلب_ترانسبورت": "cronitor.ingest.get_transport",
    "كرونيتور_ينجيست_ريكويست_هيديرس": "cronitor.ingest.request_headers",
    "كرونيتور_ينجيست_سدك_معلومات": "cronitor.ingest.sdk_info",
    "كرونيتور_ينجيست_سوبميت_يفينت": "cronitor.ingest.submit_event",
    "كرونيتور_ينجيست_سيرياليز_ينفيلوب": "cronitor.ingest.serialize_envelope",
    "كرونيتور_ينجيست_ضبط_ترانسبورت": "cronitor.ingest.set_transport",
    "كرونيتور_ينجيست_فلوش": "cronitor.ingest.flush",
    "كرونيتور_ينجيست_فورمات_تيميستامب": "cronitor.ingest.format_timestamp",
    "كرونيتور_ينجيست_كريدينتيالس_فروم_مفتاح": "cronitor.ingest.credentials_from_key",
    "كرونيتور_ينجيست_كونفيجوريد": "cronitor.ingest.configured",
    "كرونيتور_ينجيست_مهلة_ثوانٍ": "cronitor.ingest.timeout_seconds",
    "كرونيتور_ينجيست_يفينت_بايتات": "cronitor.ingest.event_bytes",
    "كرونيتور_ينجيست_يفينت_ينفيلوب": "cronitor.ingest.event_envelope",
    "كرونيتور_ينجيست_ينجيست_مهلة": "cronitor.ingest.ingest_timeout",
}

CRONITOR_CONSTS = {
    "كرونيتور_YAML": "cronitor.YAML",
    "كرونيتور_حالة_FAIL": "cronitor.State.FAIL",
    "كرونيتور_حالة_OK": "cronitor.State.OK",
    "كرونيتور_حالة_RUN": "cronitor.State.RUN",
    "كرونيتور_حالة_كومبليت": "cronitor.State.COMPLETE",
    "كرونيتور_سيليري_بيندينج_اتريبوت": "cronitor.celery.BINDING_ATTRIBUTE",
    "كرونيتور_كابتور_MAX_FIELD_طول": "cronitor.capture.MAX_FIELD_LENGTH",
    "كرونيتور_كابتور_MAX_LINE_طول": "cronitor.capture.MAX_LINE_LENGTH",
    "كرونيتور_كابتور_MAX_TAGS": "cronitor.capture.MAX_TAGS",
    "كرونيتور_كابتور_MAX_TAG_KEY_طول": "cronitor.capture.MAX_TAG_KEY_LENGTH",
    "كرونيتور_كابتور_MAX_TAG_VALUE_طول": "cronitor.capture.MAX_TAG_VALUE_LENGTH",
    "كرونيتور_كابتور_MAX_VALUE_طول": "cronitor.capture.MAX_VALUE_LENGTH",
    "كرونيتور_كابتور_MAX_تشينيد_يكسيبتيونس": "cronitor.capture.MAX_CHAINED_EXCEPTIONS",
    "كرونيتور_كابتور_MAX_فراميس": "cronitor.capture.MAX_FRAMES",
    "كرونيتور_كابتور_MAX_فينجيربرينت_PARTS": "cronitor.capture.MAX_FINGERPRINT_PARTS",
    "كرونيتور_كابتور_MAX_فينجيربرينت_PART_طول": "cronitor.capture.MAX_FINGERPRINT_PART_LENGTH",
    "كرونيتور_كابتور_MAX_ميساج_طول": "cronitor.capture.MAX_MESSAGE_LENGTH",
    "كرونيتور_كابتور_سيريس_TAG": "cronitor.capture.SERIES_TAG",
    "كرونيتور_كابتور_كابتوريد_اتريبوت": "cronitor.capture.CAPTURED_ATTRIBUTE",
    "كرونيتور_كابتور_كونتيكست_LINES": "cronitor.capture.CONTEXT_LINES",
    "كرونيتور_كابتور_مونيتور_TAG": "cronitor.capture.MONITOR_TAG",
    "كرونيتور_مونيتور_JSON": "cronitor.monitor.JSON",
    "كرونيتور_مونيتور_YAML": "cronitor.monitor.YAML",
    "كرونيتور_يرورس_API_BASE_URL": "cronitor.errors.API_BASE_URL",
    "كرونيتور_يرورس_MAX_PAGE_SIZE": "cronitor.errors.MAX_PAGE_SIZE",
    "كرونيتور_ينجيست_EVENT_كونتينت_TYPE": "cronitor.ingest.EVENT_CONTENT_TYPE",
    "كرونيتور_ينجيست_MAX_EVENT_BYTES": "cronitor.ingest.MAX_EVENT_BYTES",
    "كرونيتور_ينجيست_MAX_QUEUE_SIZE": "cronitor.ingest.MAX_QUEUE_SIZE",
    "كرونيتور_ينجيست_MAX_RETRY_AFTER": "cronitor.ingest.MAX_RETRY_AFTER",
    "كرونيتور_ينجيست_SDK_NAME": "cronitor.ingest.SDK_NAME",
    "كرونيتور_ينجيست_SDK_فيرسيون": "cronitor.ingest.SDK_VERSION",
    "كرونيتور_ينجيست_SEND_ريتريس": "cronitor.ingest.SEND_RETRIES",
    "كرونيتور_ينجيست_اتيكسيت_FLUSH_مهلة": "cronitor.ingest.ATEXIT_FLUSH_TIMEOUT",
    "كرونيتور_ينجيست_افتراضي_ينجيست_URL": "cronitor.ingest.DEFAULT_INGEST_URL",
    "كرونيتور_ينجيست_افتراضي_ينجيست_مهلة": "cronitor.ingest.DEFAULT_INGEST_TIMEOUT",
    "كرونيتور_ينجيست_تريميد_فراميس": "cronitor.ingest.TRIMMED_FRAMES",
}

IMPORT_MODULES = ['cronitor', 'cronitor.capture', 'cronitor.celery', 'cronitor.errors', 'cronitor.ingest', 'cronitor.monitor']
IMPORT_CHECK = r"(?<![\w.])(?:cronitor)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

CRONITOR_HELP = [
    "# cronitor - مكتبة cronitor للغة APL",
]

_CRONITOR_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _cronitor_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in CRONITOR_CONSTS:
        return CRONITOR_CONSTS[word]
    if word in CRONITOR_FUNCS:
        return CRONITOR_FUNCS[word] + (open_paren or "")
    return match.group(0)


def CRONITOR_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _CRONITOR_TOKEN.sub(_cronitor_replace, text)
