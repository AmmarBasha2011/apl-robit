Last updated: 2026-12-28

# مكتبة robit للغة APL

مكتبة robit للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `robit`.

## التثبيت

```
عمار مكتبة تحميل robit
```

أو من داخل مشروعك:

```apl
استورد robit
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `robit`، فلازم تكون متسطبة:

```
pip install robit
```

## الكلمات اللي بتضيفها

**166 عنصراً عربياً** (الدوال: 135، الثوابت: 31).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `روبيت_إعداد_إعداد` | `robit.config.Config` | دالة |
| `روبيت_تيمير_تيمير_تيمير` | `robit.timer.timer.Timer` | دالة |
| `روبيت_تيمير_تيمير_تيمير_إيقاف` | `robit.timer.timer.Timer.stop` | دالة |
| `روبيت_تيمير_تيمير_تيمير_اس_قاموس` | `robit.timer.timer.Timer.as_dict` | دالة |
| `روبيت_تيمير_تيمير_تيمير_بدء` | `robit.timer.timer.Timer.start` | دالة |
| `روبيت_تيمير_تيمير_تيمير_تريم_دوراتيون_قائمة` | `robit.timer.timer.Timer.trim_duration_list` | دالة |
| `روبيت_تيمير_تيمير_تيمير_كالكولات_متوسط_دوراتيون` | `robit.timer.timer.Timer.calculate_average_duration` | دالة |
| `روبيت_تيمير_ديكوراتورس_تيمينج_مزخرف` | `robit.timer.decorators.timing_decorator` | دالة |
| `روبيت_جوب_جمّع_جمّع` | `robit.job.group.Group` | دالة |
| `روبيت_جوب_جمّع_جمّع_أضف_جوب` | `robit.job.group.Group.add_job` | دالة |
| `روبيت_جوب_جمّع_جمّع_اس_قاموس` | `robit.job.group.Group.as_dict` | دالة |
| `روبيت_جوب_جمّع_جمّع_جوب_قائمة_اس_قاموس_فول` | `robit.job.group.Group.job_list_as_dict_full` | دالة |
| `روبيت_جوب_جمّع_جمّع_كالكولات_هيلث` | `robit.job.group.Group.calculate_health` | دالة |
| `روبيت_جوب_جوب_جوب` | `robit.job.job.Job` | دالة |
| `روبيت_جوب_جوب_جوب_اس_قاموس` | `robit.job.job.Job.as_dict` | دالة |
| `روبيت_جوب_جوب_جوب_اس_قاموس_فول` | `robit.job.job.Job.as_dict_full` | دالة |
| `روبيت_جوب_جوب_جوب_التالي_شغّل_تاريخ_ووقت_فيربوس` | `robit.job.job.Job.next_run_datetime_verbose` | دالة |
| `روبيت_جوب_جوب_جوب_توجل_باوس` | `robit.job.job.Job.toggle_pause` | دالة |
| `روبيت_جوب_جوب_جوب_شاولد_شغّل` | `robit.job.job.Job.should_run` | دالة |
| `روبيت_جوب_جوب_جوب_شغّل` | `robit.job.job.Job.run` | دالة |
| `روبيت_جوب_جوب_جوب_شغّل_ميثود` | `robit.job.job.Job.run_method` | دالة |
| `روبيت_جوب_جوب_جوب_ضبط_التالي_شغّل_تاريخ_ووقت` | `robit.job.job.Job.set_next_run_datetime` | دالة |
| `روبيت_جوب_جوب_جوب_ضبط_شغّل_نو` | `robit.job.job.Job.set_run_now` | دالة |
| `روبيت_جوب_جوب_جوب_هاندل_شغّل_استثناء` | `robit.job.job.Job.handle_run_exception` | دالة |
| `روبيت_جوب_جوب_جوب_يكسيكوت_ميثود` | `robit.job.job.Job.execute_method` | دالة |
| `روبيت_جوب_ينومس_جوب_ستاتوس` | `robit.job.enums.JobStatus` | دالة |
| `روبيت_جوب_ينومس_جوب_نتيجة_نوع` | `robit.job.enums.JobResultType` | دالة |
| `روبيت_جوب_ينومس_جوب_يكسيكوتيون_نوع` | `robit.job.enums.JobExecutionType` | دالة |
| `روبيت_دب_تابل_تابل` | `robit.db.table.Table` | دالة |
| `روبيت_دب_تابل_تابل_أدرج` | `robit.db.table.Table.insert` | دالة |
| `روبيت_دب_تابل_تابل_أسقط` | `robit.db.table.Table.drop` | دالة |
| `روبيت_دب_تابل_تابل_سيليكت` | `robit.db.table.Table.select` | دالة |
| `روبيت_دب_تابل_تابل_سيليكت_روس` | `robit.db.table.Table.select_rows` | دالة |
| `روبيت_دب_تابل_تابل_فاليدات_أدرج` | `robit.db.table.Table.validate_insert` | دالة |
| `روبيت_دب_تابل_تابل_فاليدات_فيلدس` | `robit.db.table.Table.validate_fields` | دالة |
| `روبيت_دب_تابل_تابل_كلين` | `robit.db.table.Table.clean` | دالة |
| `روبيت_دب_سقليت_سقليت_DB` | `robit.db.sqlite.SqliteDB` | دالة |
| `روبيت_دب_سقليت_سقليت_DB_أدرج` | `robit.db.sqlite.SqliteDB.insert` | دالة |
| `روبيت_دب_سقليت_سقليت_DB_أسقط_تابل` | `robit.db.sqlite.SqliteDB.drop_table` | دالة |
| `روبيت_دب_سقليت_سقليت_DB_إنشاء_تابل_يف_دويس_نوت_يكسيست` | `robit.db.sqlite.SqliteDB.create_table_if_does_not_exist` | دالة |
| `روبيت_دب_سقليت_سقليت_DB_افتح_كونيكتيون` | `robit.db.sqlite.SqliteDB.open_connection` | دالة |
| `روبيت_دب_سقليت_سقليت_DB_تابل_دويس_نوت_يكسيست` | `robit.db.sqlite.SqliteDB.table_does_not_exist` | دالة |
| `روبيت_دب_سقليت_سقليت_DB_تابل_يكسيستس` | `robit.db.sqlite.SqliteDB.table_exists` | دالة |
| `روبيت_دب_سقليت_سقليت_DB_كوميت_اند_أغلق_كونيكتيون` | `robit.db.sqlite.SqliteDB.commit_and_close_connection` | دالة |
| `روبيت_دب_وتيلس_تاريخ_ووقت_إلى_نص` | `robit.db.utils.datetime_to_string` | دالة |
| `روبيت_دب_وتيلس_نص_إلى_تاريخ_ووقت` | `robit.db.utils.string_to_datetime` | دالة |
| `روبيت_شورتكوتس_ضبط_تيميزون` | `robit.shortcuts.set_timezone` | دالة |
| `روبيت_شورتكوتس_ضبط_داتاباس_تسجيل` | `robit.shortcuts.set_database_logging` | دالة |
| `روبيت_شورتكوتس_ضبط_داتاباس_ملف_اسم` | `robit.shortcuts.set_database_file_name` | دالة |
| `روبيت_شورتكوتس_ضبط_سجل_باكوب_أيام` | `robit.shortcuts.set_log_backup_days` | دالة |
| `روبيت_شورتكوتس_ضبط_سجل_ملف_اسم` | `robit.shortcuts.set_log_file_name` | دالة |
| `روبيت_شورتكوتس_ضبط_كونترولس` | `robit.shortcuts.set_controls` | دالة |
| `روبيت_كرون_فيلدس_كرون_ثانية_فيلد` | `robit.cron.fields.CronSecondField` | دالة |
| `روبيت_كرون_فيلدس_كرون_ثانية_فيلد_هل_فاليد_دت` | `robit.cron.fields.CronSecondField.is_valid_dt` | دالة |
| `روبيت_كرون_فيلدس_كرون_ثانية_فيلد_ينكريمينت_تاريخ_ووقت` | `robit.cron.fields.CronSecondField.increment_datetime` | دالة |
| `روبيت_كرون_فيلدس_كرون_دقيقة_فيلد` | `robit.cron.fields.CronMinuteField` | دالة |
| `روبيت_كرون_فيلدس_كرون_دقيقة_فيلد_هل_فاليد_دت` | `robit.cron.fields.CronMinuteField.is_valid_dt` | دالة |
| `روبيت_كرون_فيلدس_كرون_دقيقة_فيلد_ينكريمينت_تاريخ_ووقت` | `robit.cron.fields.CronMinuteField.increment_datetime` | دالة |
| `روبيت_كرون_فيلدس_كرون_ساعة_فيلد` | `robit.cron.fields.CronHourField` | دالة |
| `روبيت_كرون_فيلدس_كرون_ساعة_فيلد_هل_فاليد_دت` | `robit.cron.fields.CronHourField.is_valid_dt` | دالة |
| `روبيت_كرون_فيلدس_كرون_ساعة_فيلد_ينكريمينت_تاريخ_ووقت` | `robit.cron.fields.CronHourField.increment_datetime` | دالة |
| `روبيت_كرون_فيلدس_كرون_شهر_فيلد` | `robit.cron.fields.CronMonthField` | دالة |
| `روبيت_كرون_فيلدس_كرون_شهر_فيلد_هل_فاليد_دت` | `robit.cron.fields.CronMonthField.is_valid_dt` | دالة |
| `روبيت_كرون_فيلدس_كرون_شهر_فيلد_ينكريمينت_تاريخ_ووقت` | `robit.cron.fields.CronMonthField.increment_datetime` | دالة |
| `روبيت_كرون_فيلدس_كرون_فيلد` | `robit.cron.fields.CronField` | دالة |
| `روبيت_كرون_فيلدس_كرون_فيلد_هل_فاليد_دت` | `robit.cron.fields.CronField.is_valid_dt` | دالة |
| `روبيت_كرون_فيلدس_كرون_فيلد_ينكريمينت_تاريخ_ووقت` | `robit.cron.fields.CronField.increment_datetime` | دالة |
| `روبيت_كرون_فيلدس_كرون_يوم_من_أسبوع_فيلد` | `robit.cron.fields.CronDayOfWeekField` | دالة |
| `روبيت_كرون_فيلدس_كرون_يوم_من_أسبوع_فيلد_هل_فاليد_دت` | `robit.cron.fields.CronDayOfWeekField.is_valid_dt` | دالة |
| `روبيت_كرون_فيلدس_كرون_يوم_من_أسبوع_فيلد_ينكريمينت_تاريخ_ووقت` | `robit.cron.fields.CronDayOfWeekField.increment_datetime` | دالة |
| `روبيت_كرون_فيلدس_كرون_يوم_من_شهر_فيلد` | `robit.cron.fields.CronDayOfMonthField` | دالة |
| `روبيت_كرون_فيلدس_كرون_يوم_من_شهر_فيلد_هل_فاليد_دت` | `robit.cron.fields.CronDayOfMonthField.is_valid_dt` | دالة |
| `روبيت_كرون_فيلدس_كرون_يوم_من_شهر_فيلد_ينكريمينت_تاريخ_ووقت` | `robit.cron.fields.CronDayOfMonthField.increment_datetime` | دالة |
| `روبيت_كرون_كرون_كرون` | `robit.cron.cron.Cron` | دالة |
| `روبيت_كرون_كرون_كرون_التالي_تاريخ_ووقت` | `robit.cron.cron.Cron.next_datetime` | دالة |
| `روبيت_كرون_كرون_كرون_التالي_تاريخ_ووقت_فيربوس` | `robit.cron.cron.Cron.next_datetime_verbose` | دالة |
| `روبيت_كرون_وتيلس_كرون_فيلد_يدينتيفير` | `robit.cron.utils.CronFieldIdentifier` | دالة |
| `روبيت_كرون_وتيلس_كرون_فيلد_يدينتيفير_يدينتيفي` | `robit.cron.utils.CronFieldIdentifier.identify` | دالة |
| `روبيت_كرون_وتيلس_كرون_مدى_فيندير` | `robit.cron.utils.CronRangeFinder` | دالة |
| `روبيت_كرون_وتيلس_كرون_مدى_فيندير_بوسيبل_قيم` | `robit.cron.utils.CronRangeFinder.possible_values` | دالة |
| `روبيت_كرون_ينومس_كرون_فيلد_نوع_ينوم` | `robit.cron.enums.CronFieldTypeEnum` | دالة |
| `روبيت_كور_اسم_اسم` | `robit.core.name.Name` | دالة |
| `روبيت_كور_اسم_اسم_إلى_سلوج` | `robit.core.name.Name.to_slug` | دالة |
| `روبيت_كور_اسم_اسم_إلى_سناك` | `robit.core.name.Name.to_snake` | دالة |
| `روبيت_كور_اليرت_اليرت` | `robit.core.alert.Alert` | دالة |
| `روبيت_كور_اليرت_اليرت_تشيك_هيلث_ثريشولد` | `robit.core.alert.Alert.check_health_threshold` | دالة |
| `روبيت_كور_سجل_سجل` | `robit.core.log.Log` | دالة |
| `روبيت_كور_سجل_سجل_أضف_ميساج` | `robit.core.log.Log.add_message` | دالة |
| `روبيت_كور_سجل_سجل_اس_قاموس` | `robit.core.log.Log.as_dict` | دالة |
| `روبيت_كور_كاونتير_كاونتير` | `robit.core.counter.Counter` | دالة |
| `روبيت_كور_كاونتير_كاونتير_اس_قاموس` | `robit.core.counter.Counter.as_dict` | دالة |
| `روبيت_كور_كاونتير_كاونتير_ديكريس` | `robit.core.counter.Counter.decrease` | دالة |
| `روبيت_كور_كاونتير_كاونتير_ينكريس` | `robit.core.counter.Counter.increase` | دالة |
| `روبيت_كور_كلوك_كلوك` | `robit.core.clock.Clock` | دالة |
| `روبيت_كور_كلوك_كلوك_اس_قاموس` | `robit.core.clock.Clock.as_dict` | دالة |
| `روبيت_كور_هيلث_هيلث` | `robit.core.health.Health` | دالة |
| `روبيت_كور_هيلث_هيلث_أضف_بوسيتيف` | `robit.core.health.Health.add_positive` | دالة |
| `روبيت_كور_هيلث_هيلث_أضف_نيجاتيف` | `robit.core.health.Health.add_negative` | دالة |
| `روبيت_كور_هيلث_هيلث_اس_قاموس` | `robit.core.health.Health.as_dict` | دالة |
| `روبيت_كور_هيلث_هيلث_ريسيت` | `robit.core.health.Health.reset` | دالة |
| `روبيت_كور_هيلث_هيلث_ضبط_بيرسينتاج` | `robit.core.health.Health.set_percentage` | دالة |
| `روبيت_كور_هيلث_هيلث_كالكولات` | `robit.core.health.Health.calculate` | دالة |
| `روبيت_كور_هيلث_هيلث_متوسط` | `robit.core.health.Health.average` | دالة |
| `روبيت_كور_يد_يد` | `robit.core.id.Id` | دالة |
| `روبيت_وركير_وركير_وركير` | `robit.worker.worker.Worker` | دالة |
| `روبيت_وركير_وركير_وركير_أضف_جمّع` | `robit.worker.worker.Worker.add_group` | دالة |
| `روبيت_وركير_وركير_وركير_أضف_جوب` | `robit.worker.worker.Worker.add_job` | دالة |
| `روبيت_وركير_وركير_وركير_أضف_جوبس_إلى_كويوي` | `robit.worker.worker.Worker.add_jobs_to_queue` | دالة |
| `روبيت_وركير_وركير_وركير_إيقاف` | `robit.worker.worker.Worker.stop` | دالة |
| `روبيت_وركير_وركير_وركير_اس_قاموس` | `robit.worker.worker.Worker.as_dict` | دالة |
| `روبيت_وركير_وركير_وركير_بدء` | `robit.worker.worker.Worker.start` | دالة |
| `روبيت_وركير_وركير_وركير_بروسيس_كويوي` | `robit.worker.worker.Worker.process_queue` | دالة |
| `روبيت_وركير_وركير_وركير_بروسيس_ويب_سيرفير_ريكويستس` | `robit.worker.worker.Worker.process_web_server_requests` | دالة |
| `روبيت_وركير_وركير_وركير_جلب_جوب_حسب_يد` | `robit.worker.worker.Worker.get_job_by_id` | دالة |
| `روبيت_وركير_وركير_وركير_جوب_ديتيل_قاموس` | `robit.worker.worker.Worker.job_detail_dict` | دالة |
| `روبيت_وركير_وركير_وركير_حدّث_ويب_سيرفير` | `robit.worker.worker.Worker.update_web_server` | دالة |
| `روبيت_وركير_وركير_وركير_ريستارت` | `robit.worker.worker.Worker.restart` | دالة |
| `روبيت_وركير_وركير_وركير_كالكولات_هيلث` | `robit.worker.worker.Worker.calculate_health` | دالة |
| `روبيت_ويب_سيرفير_ريكويست_هاندلير_ويب_ريكويست_هاندلير` | `robit.web_server.request_handler.WebRequestHandler` | دالة |
| `روبيت_ويب_سيرفير_ريكويست_هاندلير_ويب_ريكويست_هاندلير_دو_GET` | `robit.web_server.request_handler.WebRequestHandler.do_GET` | دالة |
| `روبيت_ويب_سيرفير_ريكويست_هاندلير_ويب_ريكويست_هاندلير_دو_HEAD` | `robit.web_server.request_handler.WebRequestHandler.do_HEAD` | دالة |
| `روبيت_ويب_سيرفير_ريكويست_هاندلير_ويب_ريكويست_هاندلير_دو_POST` | `robit.web_server.request_handler.WebRequestHandler.do_POST` | دالة |
| `روبيت_ويب_سيرفير_ريكويست_هاندلير_ويب_ريكويست_هاندلير_سيرفيد_ستاتيك` | `robit.web_server.request_handler.WebRequestHandler.served_static` | دالة |
| `روبيت_ويب_سيرفير_ريكويست_هاندلير_ويب_ريكويست_هاندلير_سيند_وركير_ريكويست` | `robit.web_server.request_handler.WebRequestHandler.send_worker_request` | دالة |
| `روبيت_ويب_سيرفير_ريكويست_هاندلير_ويب_ريكويست_هاندلير_نوت_فاوند` | `robit.web_server.request_handler.WebRequestHandler.not_found` | دالة |
| `روبيت_ويب_سيرفير_ريكويست_هاندلير_ويب_ريكويست_هاندلير_هل_ين_مسار_قائمة` | `robit.web_server.request_handler.WebRequestHandler.is_in_path_list` | دالة |
| `روبيت_ويب_سيرفير_سيرفير_ويب_سيرفير` | `robit.web_server.server.WebServer` | دالة |
| `روبيت_ويب_سيرفير_سيرفير_ويب_سيرفير_إيقاف` | `robit.web_server.server.WebServer.stop` | دالة |
| `روبيت_ويب_سيرفير_سيرفير_ويب_سيرفير_بدء` | `robit.web_server.server.WebServer.start` | دالة |
| `روبيت_ويب_سيرفير_سيرفير_ويب_سيرفير_حدّث_ابي_قاموس` | `robit.web_server.server.WebServer.update_api_dict` | دالة |
| `روبيت_ويب_سيرفير_سيرفير_ويب_سيرفير_ريستارت` | `robit.web_server.server.WebServer.restart` | دالة |
| `روبيت_ويب_سيرفير_سيرفير_ويب_سيرفير_هتبد_سيرف` | `robit.web_server.server.WebServer.httpd_serve` | دالة |
| `روبيت_ويب_سيرفير_وتيلس_بوست_وركير_بيانات_إلى_مونيتور` | `robit.web_server.utils.post_worker_data_to_monitor` | دالة |
| `روبيت_ويب_سيرفير_وتيلس_جلب_نص_فروم_ملف` | `robit.web_server.utils.get_text_from_file` | دالة |
| `روبيت_ويب_سيرفير_وتيلس_هتمل_ينكود_ملف` | `robit.web_server.utils.html_encode_file` | دالة |
| `روبيت_إعداد_إعداد_LOG_FILE_NAME` | `robit.config.Config.LOG_FILE_NAME` | ثابت |
| `روبيت_إعداد_إعداد_LOG_باكوب_DAYS` | `robit.config.Config.LOG_BACKUP_DAYS` | ثابت |
| `روبيت_إعداد_إعداد_تيميزون` | `robit.config.Config.TIMEZONE` | ثابت |
| `روبيت_إعداد_إعداد_داتاباس_FILE_NAME` | `robit.config.Config.DATABASE_FILE_NAME` | ثابت |
| `روبيت_إعداد_إعداد_داتاباس_باكوب_DAYS` | `robit.config.Config.DATABASE_BACKUP_DAYS` | ثابت |
| `روبيت_إعداد_إعداد_داتاباس_تسجيل` | `robit.config.Config.DATABASE_LOGGING` | ثابت |
| `روبيت_إعداد_إعداد_فيرسيون` | `robit.config.Config.VERSION` | ثابت |
| `روبيت_إعداد_إعداد_كونترولس` | `robit.config.Config.CONTROLS` | ثابت |
| `روبيت_جوب_جوب_كريتيد_DATE_فورمات` | `robit.job.job.CREATED_DATE_FORMAT` | ثابت |
| `روبيت_جوب_ينومس_جوب_ستاتوس_ERROR` | `robit.job.enums.JobStatus.ERROR` | ثابت |
| `روبيت_جوب_ينومس_جوب_ستاتوس_HALT` | `robit.job.enums.JobStatus.HALT` | ثابت |
| `روبيت_جوب_ينومس_جوب_ستاتوس_RETRY` | `robit.job.enums.JobStatus.RETRY` | ثابت |
| `روبيت_جوب_ينومس_جوب_ستاتوس_RUN` | `robit.job.enums.JobStatus.RUN` | ثابت |
| `روبيت_جوب_ينومس_جوب_ستاتوس_RUN_NOW` | `robit.job.enums.JobStatus.RUN_NOW` | ثابت |
| `روبيت_جوب_ينومس_جوب_ستاتوس_START` | `robit.job.enums.JobStatus.START` | ثابت |
| `روبيت_جوب_ينومس_جوب_ستاتوس_STOP` | `robit.job.enums.JobStatus.STOP` | ثابت |
| `روبيت_جوب_ينومس_جوب_ستاتوس_WAIT` | `robit.job.enums.JobStatus.WAIT` | ثابت |
| `روبيت_جوب_ينومس_جوب_ستاتوس_باوسيد` | `robit.job.enums.JobStatus.PAUSED` | ثابت |
| `روبيت_جوب_ينومس_جوب_ستاتوس_كويويد` | `robit.job.enums.JobStatus.QUEUED` | ثابت |
| `روبيت_جوب_ينومس_جوب_نتيجة_نوع_كومبليتيد` | `robit.job.enums.JobResultType.COMPLETED` | ثابت |
| `روبيت_جوب_ينومس_جوب_نتيجة_نوع_يروريد` | `robit.job.enums.JobResultType.ERRORED` | ثابت |
| `روبيت_جوب_ينومس_جوب_يكسيكوتيون_نوع_بروسيس` | `robit.job.enums.JobExecutionType.PROCESS` | ثابت |
| `روبيت_جوب_ينومس_جوب_يكسيكوتيون_نوع_ثريد` | `robit.job.enums.JobExecutionType.THREAD` | ثابت |
| `روبيت_دب_وتيلس_يسو8601_فورمات` | `robit.db.utils.ISO8601_FORMAT` | ثابت |
| `روبيت_كرون_كرون_كريتيد_DATE_فورمات` | `robit.cron.cron.CREATED_DATE_FORMAT` | ثابت |
| `روبيت_كرون_ينومس_كرون_فيلد_نوع_ينوم_EVERY` | `robit.cron.enums.CronFieldTypeEnum.EVERY` | ثابت |
| `روبيت_كرون_ينومس_كرون_فيلد_نوع_ينوم_LIST` | `robit.cron.enums.CronFieldTypeEnum.LIST` | ثابت |
| `روبيت_كرون_ينومس_كرون_فيلد_نوع_ينوم_RANGE` | `robit.cron.enums.CronFieldTypeEnum.RANGE` | ثابت |
| `روبيت_كرون_ينومس_كرون_فيلد_نوع_ينوم_STEP` | `robit.cron.enums.CronFieldTypeEnum.STEP` | ثابت |
| `روبيت_كرون_ينومس_كرون_فيلد_نوع_ينوم_سبيسيفيك` | `robit.cron.enums.CronFieldTypeEnum.SPECIFIC` | ثابت |
| `روبيت_كور_كلوك_كريتيد_DATE_فورمات` | `robit.core.clock.CREATED_DATE_FORMAT` | ثابت |
