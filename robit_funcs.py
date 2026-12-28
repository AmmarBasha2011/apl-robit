"""مولّد تلقائياً — مكتبة robit لـ APL.

مكتبة robit للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية robit، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

ROBIT_FUNCS = {
    "روبيت_إعداد_إعداد": "robit.config.Config",
    "روبيت_تيمير_تيمير_تيمير": "robit.timer.timer.Timer",
    "روبيت_تيمير_تيمير_تيمير_إيقاف": "robit.timer.timer.Timer.stop",
    "روبيت_تيمير_تيمير_تيمير_اس_قاموس": "robit.timer.timer.Timer.as_dict",
    "روبيت_تيمير_تيمير_تيمير_بدء": "robit.timer.timer.Timer.start",
    "روبيت_تيمير_تيمير_تيمير_تريم_دوراتيون_قائمة": "robit.timer.timer.Timer.trim_duration_list",
    "روبيت_تيمير_تيمير_تيمير_كالكولات_متوسط_دوراتيون": "robit.timer.timer.Timer.calculate_average_duration",
    "روبيت_تيمير_ديكوراتورس_تيمينج_مزخرف": "robit.timer.decorators.timing_decorator",
    "روبيت_جوب_جمّع_جمّع": "robit.job.group.Group",
    "روبيت_جوب_جمّع_جمّع_أضف_جوب": "robit.job.group.Group.add_job",
    "روبيت_جوب_جمّع_جمّع_اس_قاموس": "robit.job.group.Group.as_dict",
    "روبيت_جوب_جمّع_جمّع_جوب_قائمة_اس_قاموس_فول": "robit.job.group.Group.job_list_as_dict_full",
    "روبيت_جوب_جمّع_جمّع_كالكولات_هيلث": "robit.job.group.Group.calculate_health",
    "روبيت_جوب_جوب_جوب": "robit.job.job.Job",
    "روبيت_جوب_جوب_جوب_اس_قاموس": "robit.job.job.Job.as_dict",
    "روبيت_جوب_جوب_جوب_اس_قاموس_فول": "robit.job.job.Job.as_dict_full",
    "روبيت_جوب_جوب_جوب_التالي_شغّل_تاريخ_ووقت_فيربوس": "robit.job.job.Job.next_run_datetime_verbose",
    "روبيت_جوب_جوب_جوب_توجل_باوس": "robit.job.job.Job.toggle_pause",
    "روبيت_جوب_جوب_جوب_شاولد_شغّل": "robit.job.job.Job.should_run",
    "روبيت_جوب_جوب_جوب_شغّل": "robit.job.job.Job.run",
    "روبيت_جوب_جوب_جوب_شغّل_ميثود": "robit.job.job.Job.run_method",
    "روبيت_جوب_جوب_جوب_ضبط_التالي_شغّل_تاريخ_ووقت": "robit.job.job.Job.set_next_run_datetime",
    "روبيت_جوب_جوب_جوب_ضبط_شغّل_نو": "robit.job.job.Job.set_run_now",
    "روبيت_جوب_جوب_جوب_هاندل_شغّل_استثناء": "robit.job.job.Job.handle_run_exception",
    "روبيت_جوب_جوب_جوب_يكسيكوت_ميثود": "robit.job.job.Job.execute_method",
    "روبيت_جوب_ينومس_جوب_ستاتوس": "robit.job.enums.JobStatus",
    "روبيت_جوب_ينومس_جوب_نتيجة_نوع": "robit.job.enums.JobResultType",
    "روبيت_جوب_ينومس_جوب_يكسيكوتيون_نوع": "robit.job.enums.JobExecutionType",
    "روبيت_دب_تابل_تابل": "robit.db.table.Table",
    "روبيت_دب_تابل_تابل_أدرج": "robit.db.table.Table.insert",
    "روبيت_دب_تابل_تابل_أسقط": "robit.db.table.Table.drop",
    "روبيت_دب_تابل_تابل_سيليكت": "robit.db.table.Table.select",
    "روبيت_دب_تابل_تابل_سيليكت_روس": "robit.db.table.Table.select_rows",
    "روبيت_دب_تابل_تابل_فاليدات_أدرج": "robit.db.table.Table.validate_insert",
    "روبيت_دب_تابل_تابل_فاليدات_فيلدس": "robit.db.table.Table.validate_fields",
    "روبيت_دب_تابل_تابل_كلين": "robit.db.table.Table.clean",
    "روبيت_دب_سقليت_سقليت_DB": "robit.db.sqlite.SqliteDB",
    "روبيت_دب_سقليت_سقليت_DB_أدرج": "robit.db.sqlite.SqliteDB.insert",
    "روبيت_دب_سقليت_سقليت_DB_أسقط_تابل": "robit.db.sqlite.SqliteDB.drop_table",
    "روبيت_دب_سقليت_سقليت_DB_إنشاء_تابل_يف_دويس_نوت_يكسيست": "robit.db.sqlite.SqliteDB.create_table_if_does_not_exist",
    "روبيت_دب_سقليت_سقليت_DB_افتح_كونيكتيون": "robit.db.sqlite.SqliteDB.open_connection",
    "روبيت_دب_سقليت_سقليت_DB_تابل_دويس_نوت_يكسيست": "robit.db.sqlite.SqliteDB.table_does_not_exist",
    "روبيت_دب_سقليت_سقليت_DB_تابل_يكسيستس": "robit.db.sqlite.SqliteDB.table_exists",
    "روبيت_دب_سقليت_سقليت_DB_كوميت_اند_أغلق_كونيكتيون": "robit.db.sqlite.SqliteDB.commit_and_close_connection",
    "روبيت_دب_وتيلس_تاريخ_ووقت_إلى_نص": "robit.db.utils.datetime_to_string",
    "روبيت_دب_وتيلس_نص_إلى_تاريخ_ووقت": "robit.db.utils.string_to_datetime",
    "روبيت_شورتكوتس_ضبط_تيميزون": "robit.shortcuts.set_timezone",
    "روبيت_شورتكوتس_ضبط_داتاباس_تسجيل": "robit.shortcuts.set_database_logging",
    "روبيت_شورتكوتس_ضبط_داتاباس_ملف_اسم": "robit.shortcuts.set_database_file_name",
    "روبيت_شورتكوتس_ضبط_سجل_باكوب_أيام": "robit.shortcuts.set_log_backup_days",
    "روبيت_شورتكوتس_ضبط_سجل_ملف_اسم": "robit.shortcuts.set_log_file_name",
    "روبيت_شورتكوتس_ضبط_كونترولس": "robit.shortcuts.set_controls",
    "روبيت_كرون_فيلدس_كرون_ثانية_فيلد": "robit.cron.fields.CronSecondField",
    "روبيت_كرون_فيلدس_كرون_ثانية_فيلد_هل_فاليد_دت": "robit.cron.fields.CronSecondField.is_valid_dt",
    "روبيت_كرون_فيلدس_كرون_ثانية_فيلد_ينكريمينت_تاريخ_ووقت": "robit.cron.fields.CronSecondField.increment_datetime",
    "روبيت_كرون_فيلدس_كرون_دقيقة_فيلد": "robit.cron.fields.CronMinuteField",
    "روبيت_كرون_فيلدس_كرون_دقيقة_فيلد_هل_فاليد_دت": "robit.cron.fields.CronMinuteField.is_valid_dt",
    "روبيت_كرون_فيلدس_كرون_دقيقة_فيلد_ينكريمينت_تاريخ_ووقت": "robit.cron.fields.CronMinuteField.increment_datetime",
    "روبيت_كرون_فيلدس_كرون_ساعة_فيلد": "robit.cron.fields.CronHourField",
    "روبيت_كرون_فيلدس_كرون_ساعة_فيلد_هل_فاليد_دت": "robit.cron.fields.CronHourField.is_valid_dt",
    "روبيت_كرون_فيلدس_كرون_ساعة_فيلد_ينكريمينت_تاريخ_ووقت": "robit.cron.fields.CronHourField.increment_datetime",
    "روبيت_كرون_فيلدس_كرون_شهر_فيلد": "robit.cron.fields.CronMonthField",
    "روبيت_كرون_فيلدس_كرون_شهر_فيلد_هل_فاليد_دت": "robit.cron.fields.CronMonthField.is_valid_dt",
    "روبيت_كرون_فيلدس_كرون_شهر_فيلد_ينكريمينت_تاريخ_ووقت": "robit.cron.fields.CronMonthField.increment_datetime",
    "روبيت_كرون_فيلدس_كرون_فيلد": "robit.cron.fields.CronField",
    "روبيت_كرون_فيلدس_كرون_فيلد_هل_فاليد_دت": "robit.cron.fields.CronField.is_valid_dt",
    "روبيت_كرون_فيلدس_كرون_فيلد_ينكريمينت_تاريخ_ووقت": "robit.cron.fields.CronField.increment_datetime",
    "روبيت_كرون_فيلدس_كرون_يوم_من_أسبوع_فيلد": "robit.cron.fields.CronDayOfWeekField",
    "روبيت_كرون_فيلدس_كرون_يوم_من_أسبوع_فيلد_هل_فاليد_دت": "robit.cron.fields.CronDayOfWeekField.is_valid_dt",
    "روبيت_كرون_فيلدس_كرون_يوم_من_أسبوع_فيلد_ينكريمينت_تاريخ_ووقت": "robit.cron.fields.CronDayOfWeekField.increment_datetime",
    "روبيت_كرون_فيلدس_كرون_يوم_من_شهر_فيلد": "robit.cron.fields.CronDayOfMonthField",
    "روبيت_كرون_فيلدس_كرون_يوم_من_شهر_فيلد_هل_فاليد_دت": "robit.cron.fields.CronDayOfMonthField.is_valid_dt",
    "روبيت_كرون_فيلدس_كرون_يوم_من_شهر_فيلد_ينكريمينت_تاريخ_ووقت": "robit.cron.fields.CronDayOfMonthField.increment_datetime",
    "روبيت_كرون_كرون_كرون": "robit.cron.cron.Cron",
    "روبيت_كرون_كرون_كرون_التالي_تاريخ_ووقت": "robit.cron.cron.Cron.next_datetime",
    "روبيت_كرون_كرون_كرون_التالي_تاريخ_ووقت_فيربوس": "robit.cron.cron.Cron.next_datetime_verbose",
    "روبيت_كرون_وتيلس_كرون_فيلد_يدينتيفير": "robit.cron.utils.CronFieldIdentifier",
    "روبيت_كرون_وتيلس_كرون_فيلد_يدينتيفير_يدينتيفي": "robit.cron.utils.CronFieldIdentifier.identify",
    "روبيت_كرون_وتيلس_كرون_مدى_فيندير": "robit.cron.utils.CronRangeFinder",
    "روبيت_كرون_وتيلس_كرون_مدى_فيندير_بوسيبل_قيم": "robit.cron.utils.CronRangeFinder.possible_values",
    "روبيت_كرون_ينومس_كرون_فيلد_نوع_ينوم": "robit.cron.enums.CronFieldTypeEnum",
    "روبيت_كور_اسم_اسم": "robit.core.name.Name",
    "روبيت_كور_اسم_اسم_إلى_سلوج": "robit.core.name.Name.to_slug",
    "روبيت_كور_اسم_اسم_إلى_سناك": "robit.core.name.Name.to_snake",
    "روبيت_كور_اليرت_اليرت": "robit.core.alert.Alert",
    "روبيت_كور_اليرت_اليرت_تشيك_هيلث_ثريشولد": "robit.core.alert.Alert.check_health_threshold",
    "روبيت_كور_سجل_سجل": "robit.core.log.Log",
    "روبيت_كور_سجل_سجل_أضف_ميساج": "robit.core.log.Log.add_message",
    "روبيت_كور_سجل_سجل_اس_قاموس": "robit.core.log.Log.as_dict",
    "روبيت_كور_كاونتير_كاونتير": "robit.core.counter.Counter",
    "روبيت_كور_كاونتير_كاونتير_اس_قاموس": "robit.core.counter.Counter.as_dict",
    "روبيت_كور_كاونتير_كاونتير_ديكريس": "robit.core.counter.Counter.decrease",
    "روبيت_كور_كاونتير_كاونتير_ينكريس": "robit.core.counter.Counter.increase",
    "روبيت_كور_كلوك_كلوك": "robit.core.clock.Clock",
    "روبيت_كور_كلوك_كلوك_اس_قاموس": "robit.core.clock.Clock.as_dict",
    "روبيت_كور_هيلث_هيلث": "robit.core.health.Health",
    "روبيت_كور_هيلث_هيلث_أضف_بوسيتيف": "robit.core.health.Health.add_positive",
    "روبيت_كور_هيلث_هيلث_أضف_نيجاتيف": "robit.core.health.Health.add_negative",
    "روبيت_كور_هيلث_هيلث_اس_قاموس": "robit.core.health.Health.as_dict",
    "روبيت_كور_هيلث_هيلث_ريسيت": "robit.core.health.Health.reset",
    "روبيت_كور_هيلث_هيلث_ضبط_بيرسينتاج": "robit.core.health.Health.set_percentage",
    "روبيت_كور_هيلث_هيلث_كالكولات": "robit.core.health.Health.calculate",
    "روبيت_كور_هيلث_هيلث_متوسط": "robit.core.health.Health.average",
    "روبيت_كور_يد_يد": "robit.core.id.Id",
    "روبيت_وركير_وركير_وركير": "robit.worker.worker.Worker",
    "روبيت_وركير_وركير_وركير_أضف_جمّع": "robit.worker.worker.Worker.add_group",
    "روبيت_وركير_وركير_وركير_أضف_جوب": "robit.worker.worker.Worker.add_job",
    "روبيت_وركير_وركير_وركير_أضف_جوبس_إلى_كويوي": "robit.worker.worker.Worker.add_jobs_to_queue",
    "روبيت_وركير_وركير_وركير_إيقاف": "robit.worker.worker.Worker.stop",
    "روبيت_وركير_وركير_وركير_اس_قاموس": "robit.worker.worker.Worker.as_dict",
    "روبيت_وركير_وركير_وركير_بدء": "robit.worker.worker.Worker.start",
    "روبيت_وركير_وركير_وركير_بروسيس_كويوي": "robit.worker.worker.Worker.process_queue",
    "روبيت_وركير_وركير_وركير_بروسيس_ويب_سيرفير_ريكويستس": "robit.worker.worker.Worker.process_web_server_requests",
    "روبيت_وركير_وركير_وركير_جلب_جوب_حسب_يد": "robit.worker.worker.Worker.get_job_by_id",
    "روبيت_وركير_وركير_وركير_جوب_ديتيل_قاموس": "robit.worker.worker.Worker.job_detail_dict",
    "روبيت_وركير_وركير_وركير_حدّث_ويب_سيرفير": "robit.worker.worker.Worker.update_web_server",
    "روبيت_وركير_وركير_وركير_ريستارت": "robit.worker.worker.Worker.restart",
    "روبيت_وركير_وركير_وركير_كالكولات_هيلث": "robit.worker.worker.Worker.calculate_health",
    "روبيت_ويب_سيرفير_ريكويست_هاندلير_ويب_ريكويست_هاندلير": "robit.web_server.request_handler.WebRequestHandler",
    "روبيت_ويب_سيرفير_ريكويست_هاندلير_ويب_ريكويست_هاندلير_دو_GET": "robit.web_server.request_handler.WebRequestHandler.do_GET",
    "روبيت_ويب_سيرفير_ريكويست_هاندلير_ويب_ريكويست_هاندلير_دو_HEAD": "robit.web_server.request_handler.WebRequestHandler.do_HEAD",
    "روبيت_ويب_سيرفير_ريكويست_هاندلير_ويب_ريكويست_هاندلير_دو_POST": "robit.web_server.request_handler.WebRequestHandler.do_POST",
    "روبيت_ويب_سيرفير_ريكويست_هاندلير_ويب_ريكويست_هاندلير_سيرفيد_ستاتيك": "robit.web_server.request_handler.WebRequestHandler.served_static",
    "روبيت_ويب_سيرفير_ريكويست_هاندلير_ويب_ريكويست_هاندلير_سيند_وركير_ريكويست": "robit.web_server.request_handler.WebRequestHandler.send_worker_request",
    "روبيت_ويب_سيرفير_ريكويست_هاندلير_ويب_ريكويست_هاندلير_نوت_فاوند": "robit.web_server.request_handler.WebRequestHandler.not_found",
    "روبيت_ويب_سيرفير_ريكويست_هاندلير_ويب_ريكويست_هاندلير_هل_ين_مسار_قائمة": "robit.web_server.request_handler.WebRequestHandler.is_in_path_list",
    "روبيت_ويب_سيرفير_سيرفير_ويب_سيرفير": "robit.web_server.server.WebServer",
    "روبيت_ويب_سيرفير_سيرفير_ويب_سيرفير_إيقاف": "robit.web_server.server.WebServer.stop",
    "روبيت_ويب_سيرفير_سيرفير_ويب_سيرفير_بدء": "robit.web_server.server.WebServer.start",
    "روبيت_ويب_سيرفير_سيرفير_ويب_سيرفير_حدّث_ابي_قاموس": "robit.web_server.server.WebServer.update_api_dict",
    "روبيت_ويب_سيرفير_سيرفير_ويب_سيرفير_ريستارت": "robit.web_server.server.WebServer.restart",
    "روبيت_ويب_سيرفير_سيرفير_ويب_سيرفير_هتبد_سيرف": "robit.web_server.server.WebServer.httpd_serve",
    "روبيت_ويب_سيرفير_وتيلس_بوست_وركير_بيانات_إلى_مونيتور": "robit.web_server.utils.post_worker_data_to_monitor",
    "روبيت_ويب_سيرفير_وتيلس_جلب_نص_فروم_ملف": "robit.web_server.utils.get_text_from_file",
    "روبيت_ويب_سيرفير_وتيلس_هتمل_ينكود_ملف": "robit.web_server.utils.html_encode_file",
}

ROBIT_CONSTS = {
    "روبيت_إعداد_إعداد_LOG_FILE_NAME": "robit.config.Config.LOG_FILE_NAME",
    "روبيت_إعداد_إعداد_LOG_باكوب_DAYS": "robit.config.Config.LOG_BACKUP_DAYS",
    "روبيت_إعداد_إعداد_تيميزون": "robit.config.Config.TIMEZONE",
    "روبيت_إعداد_إعداد_داتاباس_FILE_NAME": "robit.config.Config.DATABASE_FILE_NAME",
    "روبيت_إعداد_إعداد_داتاباس_باكوب_DAYS": "robit.config.Config.DATABASE_BACKUP_DAYS",
    "روبيت_إعداد_إعداد_داتاباس_تسجيل": "robit.config.Config.DATABASE_LOGGING",
    "روبيت_إعداد_إعداد_فيرسيون": "robit.config.Config.VERSION",
    "روبيت_إعداد_إعداد_كونترولس": "robit.config.Config.CONTROLS",
    "روبيت_جوب_جوب_كريتيد_DATE_فورمات": "robit.job.job.CREATED_DATE_FORMAT",
    "روبيت_جوب_ينومس_جوب_ستاتوس_ERROR": "robit.job.enums.JobStatus.ERROR",
    "روبيت_جوب_ينومس_جوب_ستاتوس_HALT": "robit.job.enums.JobStatus.HALT",
    "روبيت_جوب_ينومس_جوب_ستاتوس_RETRY": "robit.job.enums.JobStatus.RETRY",
    "روبيت_جوب_ينومس_جوب_ستاتوس_RUN": "robit.job.enums.JobStatus.RUN",
    "روبيت_جوب_ينومس_جوب_ستاتوس_RUN_NOW": "robit.job.enums.JobStatus.RUN_NOW",
    "روبيت_جوب_ينومس_جوب_ستاتوس_START": "robit.job.enums.JobStatus.START",
    "روبيت_جوب_ينومس_جوب_ستاتوس_STOP": "robit.job.enums.JobStatus.STOP",
    "روبيت_جوب_ينومس_جوب_ستاتوس_WAIT": "robit.job.enums.JobStatus.WAIT",
    "روبيت_جوب_ينومس_جوب_ستاتوس_باوسيد": "robit.job.enums.JobStatus.PAUSED",
    "روبيت_جوب_ينومس_جوب_ستاتوس_كويويد": "robit.job.enums.JobStatus.QUEUED",
    "روبيت_جوب_ينومس_جوب_نتيجة_نوع_كومبليتيد": "robit.job.enums.JobResultType.COMPLETED",
    "روبيت_جوب_ينومس_جوب_نتيجة_نوع_يروريد": "robit.job.enums.JobResultType.ERRORED",
    "روبيت_جوب_ينومس_جوب_يكسيكوتيون_نوع_بروسيس": "robit.job.enums.JobExecutionType.PROCESS",
    "روبيت_جوب_ينومس_جوب_يكسيكوتيون_نوع_ثريد": "robit.job.enums.JobExecutionType.THREAD",
    "روبيت_دب_وتيلس_يسو8601_فورمات": "robit.db.utils.ISO8601_FORMAT",
    "روبيت_كرون_كرون_كريتيد_DATE_فورمات": "robit.cron.cron.CREATED_DATE_FORMAT",
    "روبيت_كرون_ينومس_كرون_فيلد_نوع_ينوم_EVERY": "robit.cron.enums.CronFieldTypeEnum.EVERY",
    "روبيت_كرون_ينومس_كرون_فيلد_نوع_ينوم_LIST": "robit.cron.enums.CronFieldTypeEnum.LIST",
    "روبيت_كرون_ينومس_كرون_فيلد_نوع_ينوم_RANGE": "robit.cron.enums.CronFieldTypeEnum.RANGE",
    "روبيت_كرون_ينومس_كرون_فيلد_نوع_ينوم_STEP": "robit.cron.enums.CronFieldTypeEnum.STEP",
    "روبيت_كرون_ينومس_كرون_فيلد_نوع_ينوم_سبيسيفيك": "robit.cron.enums.CronFieldTypeEnum.SPECIFIC",
    "روبيت_كور_كلوك_كريتيد_DATE_فورمات": "robit.core.clock.CREATED_DATE_FORMAT",
}

IMPORT_MODULES = ['robit', 'robit.config', 'robit.core.alert', 'robit.core.clock', 'robit.core.counter', 'robit.core.health', 'robit.core.id', 'robit.core.log', 'robit.core.name', 'robit.cron.cron', 'robit.cron.enums', 'robit.cron.fields', 'robit.cron.utils', 'robit.db.sqlite', 'robit.db.table', 'robit.db.utils', 'robit.job.enums', 'robit.job.group', 'robit.job.job', 'robit.shortcuts', 'robit.timer.decorators', 'robit.timer.timer', 'robit.web_server.request_handler', 'robit.web_server.server', 'robit.web_server.utils', 'robit.worker.worker']
IMPORT_CHECK = r"(?<![\w.])(?:robit)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

ROBIT_HELP = [
    "# robit - مكتبة robit للغة APL",
]

_ROBIT_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _robit_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in ROBIT_CONSTS:
        return ROBIT_CONSTS[word]
    if word in ROBIT_FUNCS:
        return ROBIT_FUNCS[word] + (open_paren or "")
    return match.group(0)


def ROBIT_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _ROBIT_TOKEN.sub(_robit_replace, text)
