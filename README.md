Last updated: 2026-12-08

# مكتبة cronitor للغة APL

مكتبة cronitor للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `cronitor`.

## التثبيت

```
عمار مكتبة تحميل cronitor
```

أو من داخل مشروعك:

```apl
استورد cronitor
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `cronitor`، فلازم تكون متسطبة:

```
pip install cronitor
```

## الكلمات اللي بتضيفها

**103 عنصراً عربياً** (الدوال: 67، الثوابت: 36).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `كرونيتور_API_خطأ` | `cronitor.APIError` | دالة |
| `كرونيتور_API_فاليداتيون_خطأ` | `cronitor.APIValidationError` | دالة |
| `كرونيتور_إعداد_فاليداتيون_خطأ` | `cronitor.ConfigValidationError` | دالة |
| `كرونيتور_ابلي_إعداد` | `cronitor.apply_config` | دالة |
| `كرونيتور_اقرأ_إعداد` | `cronitor.read_config` | دالة |
| `كرونيتور_اوثينتيكاتيون_خطأ` | `cronitor.AuthenticationError` | دالة |
| `كرونيتور_تزامن_مونيتورس` | `cronitor.sync_monitors` | دالة |
| `كرونيتور_جوب` | `cronitor.job` | دالة |
| `كرونيتور_جينيرات_إعداد` | `cronitor.generate_config` | دالة |
| `كرونيتور_حالة` | `cronitor.State` | دالة |
| `كرونيتور_خطأ_اب_نوت_فاوند` | `cronitor.ErrorAppNotFound` | دالة |
| `كرونيتور_خطأ_جمّع_نوت_فاوند` | `cronitor.ErrorGroupNotFound` | دالة |
| `كرونيتور_سيليري_جلب_هيديرس_فروم_تاسك` | `cronitor.celery.get_headers_from_task` | دالة |
| `كرونيتور_سيليري_ينيتياليز` | `cronitor.celery.initialize` | دالة |
| `كرونيتور_فاليدات_إعداد` | `cronitor.validate_config` | دالة |
| `كرونيتور_كابتور_بيند_جوب` | `cronitor.capture.bind_job` | دالة |
| `كرونيتور_كابتور_جوب_كونتيكست` | `cronitor.capture.JobContext` | دالة |
| `كرونيتور_كابتور_كابتور_استثناء` | `cronitor.capture.capture_exception` | دالة |
| `كرونيتور_كابتور_كابتور_ميساج` | `cronitor.capture.capture_message` | دالة |
| `كرونيتور_كابتور_كابتور_ونهاندليد` | `cronitor.capture.capture_unhandled` | دالة |
| `كرونيتور_كابتور_كورينت_جوب` | `cronitor.capture.current_job` | دالة |
| `كرونيتور_كابتور_ونبيند_جوب` | `cronitor.capture.unbind_job` | دالة |
| `كرونيتور_مونيتور_إعادة_محاولة_سيسيون` | `cronitor.monitor.retry_session` | دالة |
| `كرونيتور_مونيتور_ستروكت` | `cronitor.monitor.Struct` | دالة |
| `كرونيتور_مونيتور_مونيتور` | `cronitor.monitor.Monitor` | دالة |
| `كرونيتور_مونيتور_مونيتور_احذف` | `cronitor.monitor.Monitor.delete` | دالة |
| `كرونيتور_مونيتور_مونيتور_اس_يامل` | `cronitor.monitor.Monitor.as_yaml` | دالة |
| `كرونيتور_مونيتور_مونيتور_باوس` | `cronitor.monitor.Monitor.pause` | دالة |
| `كرونيتور_مونيتور_مونيتور_بوت` | `cronitor.monitor.Monitor.put` | دالة |
| `كرونيتور_مونيتور_مونيتور_بينج` | `cronitor.monitor.Monitor.ping` | دالة |
| `كرونيتور_مونيتور_مونيتور_قائمة` | `cronitor.monitor.Monitor.list` | دالة |
| `كرونيتور_مونيتور_مونيتور_كابتور_استثناء` | `cronitor.monitor.Monitor.capture_exception` | دالة |
| `كرونيتور_مونيتور_مونيتور_كابتور_ميساج` | `cronitor.monitor.Monitor.capture_message` | دالة |
| `كرونيتور_مونيتور_مونيتور_وك` | `cronitor.monitor.Monitor.ok` | دالة |
| `كرونيتور_مونيتور_مونيتور_ونباوس` | `cronitor.monitor.Monitor.unpause` | دالة |
| `كرونيتور_مونيتور_نوت_فاوند` | `cronitor.MonitorNotFound` | دالة |
| `كرونيتور_يرورس_خطأ_اب` | `cronitor.errors.ErrorApp` | دالة |
| `كرونيتور_يرورس_خطأ_اب_إنشاء` | `cronitor.errors.ErrorApp.create` | دالة |
| `كرونيتور_يرورس_خطأ_اب_احذف` | `cronitor.errors.ErrorApp.delete` | دالة |
| `كرونيتور_يرورس_خطأ_اب_حدّث` | `cronitor.errors.ErrorApp.update` | دالة |
| `كرونيتور_يرورس_خطأ_اب_دوّر_مفتاح` | `cronitor.errors.ErrorApp.rotate_key` | دالة |
| `كرونيتور_يرورس_خطأ_اب_قائمة` | `cronitor.errors.ErrorApp.list` | دالة |
| `كرونيتور_يرورس_خطأ_جمّع` | `cronitor.errors.ErrorGroup` | دالة |
| `كرونيتور_يرورس_خطأ_جمّع_حدّث` | `cronitor.errors.ErrorGroup.update` | دالة |
| `كرونيتور_يرورس_خطأ_جمّع_قائمة` | `cronitor.errors.ErrorGroup.list` | دالة |
| `كرونيتور_يرورس_خطأ_جمّع_يفينت` | `cronitor.errors.ErrorGroup.event` | دالة |
| `كرونيتور_يرورس_خطأ_جمّع_يفينتس` | `cronitor.errors.ErrorGroup.events` | دالة |
| `كرونيتور_ينجيست_أساس_ورل` | `cronitor.ingest.base_url` | دالة |
| `كرونيتور_ينجيست_اوث_هيدير` | `cronitor.ingest.auth_header` | دالة |
| `كرونيتور_ينجيست_ترانسبورت` | `cronitor.ingest.Transport` | دالة |
| `كرونيتور_ينجيست_ترانسبورت_سوبميت_يفينت` | `cronitor.ingest.Transport.submit_event` | دالة |
| `كرونيتور_ينجيست_ترانسبورت_فلوش` | `cronitor.ingest.Transport.flush` | دالة |
| `كرونيتور_ينجيست_جسون_بايتات` | `cronitor.ingest.json_bytes` | دالة |
| `كرونيتور_ينجيست_جلب_ترانسبورت` | `cronitor.ingest.get_transport` | دالة |
| `كرونيتور_ينجيست_ريكويست_هيديرس` | `cronitor.ingest.request_headers` | دالة |
| `كرونيتور_ينجيست_سدك_معلومات` | `cronitor.ingest.sdk_info` | دالة |
| `كرونيتور_ينجيست_سوبميت_يفينت` | `cronitor.ingest.submit_event` | دالة |
| `كرونيتور_ينجيست_سيرياليز_ينفيلوب` | `cronitor.ingest.serialize_envelope` | دالة |
| `كرونيتور_ينجيست_ضبط_ترانسبورت` | `cronitor.ingest.set_transport` | دالة |
| `كرونيتور_ينجيست_فلوش` | `cronitor.ingest.flush` | دالة |
| `كرونيتور_ينجيست_فورمات_تيميستامب` | `cronitor.ingest.format_timestamp` | دالة |
| `كرونيتور_ينجيست_كريدينتيالس_فروم_مفتاح` | `cronitor.ingest.credentials_from_key` | دالة |
| `كرونيتور_ينجيست_كونفيجوريد` | `cronitor.ingest.configured` | دالة |
| `كرونيتور_ينجيست_مهلة_ثوانٍ` | `cronitor.ingest.timeout_seconds` | دالة |
| `كرونيتور_ينجيست_يفينت_بايتات` | `cronitor.ingest.event_bytes` | دالة |
| `كرونيتور_ينجيست_يفينت_ينفيلوب` | `cronitor.ingest.event_envelope` | دالة |
| `كرونيتور_ينجيست_ينجيست_مهلة` | `cronitor.ingest.ingest_timeout` | دالة |
| `كرونيتور_YAML` | `cronitor.YAML` | ثابت |
| `كرونيتور_حالة_FAIL` | `cronitor.State.FAIL` | ثابت |
| `كرونيتور_حالة_OK` | `cronitor.State.OK` | ثابت |
| `كرونيتور_حالة_RUN` | `cronitor.State.RUN` | ثابت |
| `كرونيتور_حالة_كومبليت` | `cronitor.State.COMPLETE` | ثابت |
| `كرونيتور_سيليري_بيندينج_اتريبوت` | `cronitor.celery.BINDING_ATTRIBUTE` | ثابت |
| `كرونيتور_كابتور_MAX_FIELD_طول` | `cronitor.capture.MAX_FIELD_LENGTH` | ثابت |
| `كرونيتور_كابتور_MAX_LINE_طول` | `cronitor.capture.MAX_LINE_LENGTH` | ثابت |
| `كرونيتور_كابتور_MAX_TAGS` | `cronitor.capture.MAX_TAGS` | ثابت |
| `كرونيتور_كابتور_MAX_TAG_KEY_طول` | `cronitor.capture.MAX_TAG_KEY_LENGTH` | ثابت |
| `كرونيتور_كابتور_MAX_TAG_VALUE_طول` | `cronitor.capture.MAX_TAG_VALUE_LENGTH` | ثابت |
| `كرونيتور_كابتور_MAX_VALUE_طول` | `cronitor.capture.MAX_VALUE_LENGTH` | ثابت |
| `كرونيتور_كابتور_MAX_تشينيد_يكسيبتيونس` | `cronitor.capture.MAX_CHAINED_EXCEPTIONS` | ثابت |
| `كرونيتور_كابتور_MAX_فراميس` | `cronitor.capture.MAX_FRAMES` | ثابت |
| `كرونيتور_كابتور_MAX_فينجيربرينت_PARTS` | `cronitor.capture.MAX_FINGERPRINT_PARTS` | ثابت |
| `كرونيتور_كابتور_MAX_فينجيربرينت_PART_طول` | `cronitor.capture.MAX_FINGERPRINT_PART_LENGTH` | ثابت |
| `كرونيتور_كابتور_MAX_ميساج_طول` | `cronitor.capture.MAX_MESSAGE_LENGTH` | ثابت |
| `كرونيتور_كابتور_سيريس_TAG` | `cronitor.capture.SERIES_TAG` | ثابت |
| `كرونيتور_كابتور_كابتوريد_اتريبوت` | `cronitor.capture.CAPTURED_ATTRIBUTE` | ثابت |
| `كرونيتور_كابتور_كونتيكست_LINES` | `cronitor.capture.CONTEXT_LINES` | ثابت |
| `كرونيتور_كابتور_مونيتور_TAG` | `cronitor.capture.MONITOR_TAG` | ثابت |
| `كرونيتور_مونيتور_JSON` | `cronitor.monitor.JSON` | ثابت |
| `كرونيتور_مونيتور_YAML` | `cronitor.monitor.YAML` | ثابت |
| `كرونيتور_يرورس_API_BASE_URL` | `cronitor.errors.API_BASE_URL` | ثابت |
| `كرونيتور_يرورس_MAX_PAGE_SIZE` | `cronitor.errors.MAX_PAGE_SIZE` | ثابت |
| `كرونيتور_ينجيست_EVENT_كونتينت_TYPE` | `cronitor.ingest.EVENT_CONTENT_TYPE` | ثابت |
| `كرونيتور_ينجيست_MAX_EVENT_BYTES` | `cronitor.ingest.MAX_EVENT_BYTES` | ثابت |
| `كرونيتور_ينجيست_MAX_QUEUE_SIZE` | `cronitor.ingest.MAX_QUEUE_SIZE` | ثابت |
| `كرونيتور_ينجيست_MAX_RETRY_AFTER` | `cronitor.ingest.MAX_RETRY_AFTER` | ثابت |
| `كرونيتور_ينجيست_SDK_NAME` | `cronitor.ingest.SDK_NAME` | ثابت |
| `كرونيتور_ينجيست_SDK_فيرسيون` | `cronitor.ingest.SDK_VERSION` | ثابت |
| `كرونيتور_ينجيست_SEND_ريتريس` | `cronitor.ingest.SEND_RETRIES` | ثابت |
| `كرونيتور_ينجيست_اتيكسيت_FLUSH_مهلة` | `cronitor.ingest.ATEXIT_FLUSH_TIMEOUT` | ثابت |
| `كرونيتور_ينجيست_افتراضي_ينجيست_URL` | `cronitor.ingest.DEFAULT_INGEST_URL` | ثابت |
| `كرونيتور_ينجيست_افتراضي_ينجيست_مهلة` | `cronitor.ingest.DEFAULT_INGEST_TIMEOUT` | ثابت |
| `كرونيتور_ينجيست_تريميد_فراميس` | `cronitor.ingest.TRIMMED_FRAMES` | ثابت |
