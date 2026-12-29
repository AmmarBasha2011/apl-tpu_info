Last updated: 2026-12-05

# مكتبة tpu_info للغة APL

مكتبة tpu_info للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `tpu_info`.

## التثبيت

```
عمار مكتبة تحميل tpu_info
```

أو من داخل مشروعك:

```apl
استورد tpu_info
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `tpu_info`، فلازم تكون متسطبة:

```
pip install tpu-info
```

## الكلمات اللي بتضيفها

**127 عنصراً عربياً** (الدوال: 108، الثوابت: 19).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `تبو_معلومات_ارجس_بارس_ارجومينتس` | `tpu_info.args.parse_arguments` | دالة |
| `تبو_معلومات_ارجس_متري_ريكويست` | `tpu_info.args.MetricRequest` | دالة |
| `تبو_معلومات_ارجس_هيلبير_متري_بارسينج_خطأ` | `tpu_info.args_helper.MetricParsingError` | دالة |
| `تبو_معلومات_ارجس_هيلبير_ميتريكس_بارسير` | `tpu_info.args_helper.MetricsParser` | دالة |
| `تبو_معلومات_ارجس_هيلبير_ميتريكس_بارسير_بارس_متري_ارجس` | `tpu_info.args_helper.MetricsParser.parse_metric_args` | دالة |
| `تبو_معلومات_بروتو_تبو_تيليميتري_ب_2_تبو_كور_عند_تشيب_بروتو` | `tpu_info.proto.tpu_telemetry_pb2.TpuCoreOnChipProto` | دالة |
| `تبو_معلومات_بروتو_تبو_تيليميتري_ب_2_تبو_كور_يدينتيفير` | `tpu_info.proto.tpu_telemetry_pb2.TpuCoreIdentifier` | دالة |
| `تبو_معلومات_بروتو_تبو_تيليميتري_ب_2_سيكوينسير_معلومات` | `tpu_info.proto.tpu_telemetry_pb2.SequencerInfo` | دالة |
| `تبو_معلومات_بروتو_تبو_تيليميتري_ب_2_كل_كور_حالة_سوماريس` | `tpu_info.proto.tpu_telemetry_pb2.AllCoreStateSummaries` | دالة |
| `تبو_معلومات_بروتو_تبو_تيليميتري_ب_2_كورينت_كور_حالة_سوماري` | `tpu_info.proto.tpu_telemetry_pb2.CurrentCoreStateSummary` | دالة |
| `تبو_معلومات_بروتو_تبو_تيليميتري_ب_2_كويويد_بروجرام_معلومات` | `tpu_info.proto.tpu_telemetry_pb2.QueuedProgramInfo` | دالة |
| `تبو_معلومات_بروتو_تبو_متري_سيرفيك_ب_2_TPU_متري` | `tpu_info.proto.tpu_metric_service_pb2.TPUMetric` | دالة |
| `تبو_معلومات_بروتو_تبو_متري_سيرفيك_ب_2_اتر_قيمة` | `tpu_info.proto.tpu_metric_service_pb2.AttrValue` | دالة |
| `تبو_معلومات_بروتو_تبو_متري_سيرفيك_ب_2_اتريبوت` | `tpu_info.proto.tpu_metric_service_pb2.Attribute` | دالة |
| `تبو_معلومات_بروتو_تبو_متري_سيرفيك_ب_2_اري_اتر_قيمة` | `tpu_info.proto.tpu_metric_service_pb2.ArrayAttrValue` | دالة |
| `تبو_معلومات_بروتو_تبو_متري_سيرفيك_ب_2_جاوج` | `tpu_info.proto.tpu_metric_service_pb2.Gauge` | دالة |
| `تبو_معلومات_بروتو_تبو_متري_سيرفيك_ب_2_جربك_أضف_رونتيم_متري_سيرفيك_سيرفيسير_إلى_سيرفير` | `tpu_info.proto.tpu_metric_service_pb2_grpc.add_RuntimeMetricServiceServicer_to_server` | دالة |
| `تبو_معلومات_بروتو_تبو_متري_سيرفيك_ب_2_جربك_رونتيم_متري_سيرفيك` | `tpu_info.proto.tpu_metric_service_pb2_grpc.RuntimeMetricService` | دالة |
| `تبو_معلومات_بروتو_تبو_متري_سيرفيك_ب_2_جربك_رونتيم_متري_سيرفيك_جلب_تبو_رونتيم_ستاتوس` | `tpu_info.proto.tpu_metric_service_pb2_grpc.RuntimeMetricService.GetTpuRuntimeStatus` | دالة |
| `تبو_معلومات_بروتو_تبو_متري_سيرفيك_ب_2_جربك_رونتيم_متري_سيرفيك_جلب_رونتيم_متري` | `tpu_info.proto.tpu_metric_service_pb2_grpc.RuntimeMetricService.GetRuntimeMetric` | دالة |
| `تبو_معلومات_بروتو_تبو_متري_سيرفيك_ب_2_جربك_رونتيم_متري_سيرفيك_ستوب` | `tpu_info.proto.tpu_metric_service_pb2_grpc.RuntimeMetricServiceStub` | دالة |
| `تبو_معلومات_بروتو_تبو_متري_سيرفيك_ب_2_جربك_رونتيم_متري_سيرفيك_سيرفيسير` | `tpu_info.proto.tpu_metric_service_pb2_grpc.RuntimeMetricServiceServicer` | دالة |
| `تبو_معلومات_بروتو_تبو_متري_سيرفيك_ب_2_جربك_رونتيم_متري_سيرفيك_سيرفيسير_جلب_تبو_رونتيم_ستاتوس` | `tpu_info.proto.tpu_metric_service_pb2_grpc.RuntimeMetricServiceServicer.GetTpuRuntimeStatus` | دالة |
| `تبو_معلومات_بروتو_تبو_متري_سيرفيك_ب_2_جربك_رونتيم_متري_سيرفيك_سيرفيسير_جلب_رونتيم_متري` | `tpu_info.proto.tpu_metric_service_pb2_grpc.RuntimeMetricServiceServicer.GetRuntimeMetric` | دالة |
| `تبو_معلومات_بروتو_تبو_متري_سيرفيك_ب_2_جربك_رونتيم_متري_سيرفيك_سيرفيسير_قائمة_سوبورتيد_ميتريكس` | `tpu_info.proto.tpu_metric_service_pb2_grpc.RuntimeMetricServiceServicer.ListSupportedMetrics` | دالة |
| `تبو_معلومات_بروتو_تبو_متري_سيرفيك_ب_2_جربك_رونتيم_متري_سيرفيك_قائمة_سوبورتيد_ميتريكس` | `tpu_info.proto.tpu_metric_service_pb2_grpc.RuntimeMetricService.ListSupportedMetrics` | دالة |
| `تبو_معلومات_بروتو_تبو_متري_سيرفيك_ب_2_جلب_تبو_رونتيم_ستاتوس_ريسبونس` | `tpu_info.proto.tpu_metric_service_pb2.GetTpuRuntimeStatusResponse` | دالة |
| `تبو_معلومات_بروتو_تبو_متري_سيرفيك_ب_2_جلب_تبو_رونتيم_ستاتوس_ريكويست` | `tpu_info.proto.tpu_metric_service_pb2.GetTpuRuntimeStatusRequest` | دالة |
| `تبو_معلومات_بروتو_تبو_متري_سيرفيك_ب_2_ديستريبوتيون` | `tpu_info.proto.tpu_metric_service_pb2.Distribution` | دالة |
| `تبو_معلومات_بروتو_تبو_متري_سيرفيك_ب_2_سوبورتيد_متري` | `tpu_info.proto.tpu_metric_service_pb2.SupportedMetric` | دالة |
| `تبو_معلومات_بروتو_تبو_متري_سيرفيك_ب_2_سوماري` | `tpu_info.proto.tpu_metric_service_pb2.Summary` | دالة |
| `تبو_معلومات_بروتو_تبو_متري_سيرفيك_ب_2_قائمة_سوبورتيد_ميتريكس_ريسبونس` | `tpu_info.proto.tpu_metric_service_pb2.ListSupportedMetricsResponse` | دالة |
| `تبو_معلومات_بروتو_تبو_متري_سيرفيك_ب_2_قائمة_سوبورتيد_ميتريكس_ريكويست` | `tpu_info.proto.tpu_metric_service_pb2.ListSupportedMetricsRequest` | دالة |
| `تبو_معلومات_بروتو_تبو_متري_سيرفيك_ب_2_كاونتير` | `tpu_info.proto.tpu_metric_service_pb2.Counter` | دالة |
| `تبو_معلومات_بروتو_تبو_متري_سيرفيك_ب_2_كوانتيل` | `tpu_info.proto.tpu_metric_service_pb2.Quantile` | دالة |
| `تبو_معلومات_بروتو_تبو_متري_سيرفيك_ب_2_متري` | `tpu_info.proto.tpu_metric_service_pb2.Metric` | دالة |
| `تبو_معلومات_بروتو_تبو_متري_سيرفيك_ب_2_متري_ريسبونس` | `tpu_info.proto.tpu_metric_service_pb2.MetricResponse` | دالة |
| `تبو_معلومات_بروتو_تبو_متري_سيرفيك_ب_2_متري_ريكويست` | `tpu_info.proto.tpu_metric_service_pb2.MetricRequest` | دالة |
| `تبو_معلومات_بروتو_تبو_متري_سيرفيك_ب_2_مفتاح_قيمة_قائمة` | `tpu_info.proto.tpu_metric_service_pb2.KeyValueList` | دالة |
| `تبو_معلومات_بروتو_تبو_متري_سيرفيك_ب_2_يكسيمبلار` | `tpu_info.proto.tpu_metric_service_pb2.Exemplar` | دالة |
| `تبو_معلومات_ديفيك_تبو_تشيب` | `tpu_info.device.TpuChip` | دالة |
| `تبو_معلومات_ديفيك_تبو_تشيب_فروم_بسي_ديفيك_يد` | `tpu_info.device.TpuChip.from_pci_device_id` | دالة |
| `تبو_معلومات_ديفيك_تشيب_مسار` | `tpu_info.device.chip_path` | دالة |
| `تبو_معلومات_ديفيك_تشيب_معلومات` | `tpu_info.device.ChipInfo` | دالة |
| `تبو_معلومات_ديفيك_جلب_تشيب_ونيرس` | `tpu_info.device.get_chip_owners` | دالة |
| `تبو_معلومات_ديفيك_جلب_تشيبس` | `tpu_info.device.get_chips` | دالة |
| `تبو_معلومات_ديفيك_جلب_لوكال_تشيبس` | `tpu_info.device.get_local_chips` | دالة |
| `تبو_معلومات_ديفيك_كور_معلومات` | `tpu_info.device.CoreInfo` | دالة |
| `تبو_معلومات_كلي_برينت_تشيب_معلومات` | `tpu_info.cli.print_chip_info` | دالة |
| `تبو_معلومات_كلي_هيلبير_تبو_تشيبس_تابل` | `tpu_info.cli_helper.TpuChipsTable` | دالة |
| `تبو_معلومات_كلي_هيلبير_تبو_تشيبس_تابل_جلب_ريبريسينتاتيف_كور` | `tpu_info.cli_helper.TpuChipsTable.get_representative_core` | دالة |
| `تبو_معلومات_كلي_هيلبير_تبو_تشيبس_تابل_ريندير` | `tpu_info.cli_helper.TpuChipsTable.render` | دالة |
| `تبو_معلومات_كلي_هيلبير_تبو_رونتيم_وتيليزاتيون_تابل` | `tpu_info.cli_helper.TpuRuntimeUtilizationTable` | دالة |
| `تبو_معلومات_كلي_هيلبير_تبو_رونتيم_وتيليزاتيون_تابل_ريندير` | `tpu_info.cli_helper.TpuRuntimeUtilizationTable.render` | دالة |
| `تبو_معلومات_كلي_هيلبير_ترانسفير_لاتينسي_تابليس` | `tpu_info.cli_helper.TransferLatencyTables` | دالة |
| `تبو_معلومات_كلي_هيلبير_ترانسفير_لاتينسي_تابليس_ريندير` | `tpu_info.cli_helper.TransferLatencyTables.render` | دالة |
| `تبو_معلومات_كلي_هيلبير_تينسور_كور_وتيليزاتيون_تابل` | `tpu_info.cli_helper.TensorCoreUtilizationTable` | دالة |
| `تبو_معلومات_كلي_هيلبير_تينسور_كور_وتيليزاتيون_تابل_ريندير` | `tpu_info.cli_helper.TensorCoreUtilizationTable.render` | دالة |
| `تبو_معلومات_كلي_هيلبير_جلب_بروسيس_اسم` | `tpu_info.cli_helper.get_process_name` | دالة |
| `تبو_معلومات_كلي_هيلبير_جلب_بروميثيوس_متري_تابل` | `tpu_info.cli_helper.get_prometheus_metric_table` | دالة |
| `تبو_معلومات_كلي_هيلبير_جلب_بروميثيوس_متري_تابل_فروم_فاميليس` | `tpu_info.cli_helper.get_prometheus_metric_table_from_families` | دالة |
| `تبو_معلومات_كلي_هيلبير_جلب_بي_كومبات_وارنينج_بانيل` | `tpu_info.cli_helper.get_py_compat_warning_panel` | دالة |
| `تبو_معلومات_كلي_هيلبير_جلب_تبو_كلي_معلومات` | `tpu_info.cli_helper.get_tpu_cli_info` | دالة |
| `تبو_معلومات_كلي_هيلبير_جلب_تبوز_سيكوينسير_حالة` | `tpu_info.cli_helper.get_tpuz_sequencer_state` | دالة |
| `تبو_معلومات_كلي_هيلبير_جلب_تبوز_كور_حالة` | `tpu_info.cli_helper.get_tpuz_core_state` | دالة |
| `تبو_معلومات_كلي_هيلبير_جلب_تبوز_كويويد_بروجرامس` | `tpu_info.cli_helper.get_tpuz_queued_programs` | دالة |
| `تبو_معلومات_كلي_هيلبير_جلب_تينسوركور_يدل_دوراتيون_تابل` | `tpu_info.cli_helper.get_tensorcore_idle_duration_table` | دالة |
| `تبو_معلومات_كلي_هيلبير_جلب_دوتي_دورة_تابل` | `tpu_info.cli_helper.get_duty_cycle_table` | دالة |
| `تبو_معلومات_كلي_هيلبير_جلب_ديفيك_وساج` | `tpu_info.cli_helper.get_device_usage` | دالة |
| `تبو_معلومات_كلي_هيلبير_جلب_رونتيم_هبم_وتيليزاتيون_تابل` | `tpu_info.cli_helper.get_runtime_hbm_utilization_table` | دالة |
| `تبو_معلومات_كلي_هيلبير_جلب_متري_تابل` | `tpu_info.cli_helper.get_metric_table` | دالة |
| `تبو_معلومات_كلي_هيلبير_جلب_هبم_وساج_تابل` | `tpu_info.cli_helper.get_hbm_usage_table` | دالة |
| `تبو_معلومات_كلي_هيلبير_جلب_هلو_كويوي_حجم_تابل` | `tpu_info.cli_helper.get_hlo_queue_size_table` | دالة |
| `تبو_معلومات_كلي_هيلبير_جلب_هلو_يكسيك_تيمينج_تابل` | `tpu_info.cli_helper.get_hlo_exec_timing_table` | دالة |
| `تبو_معلومات_كلي_هيلبير_جلب_ونيت_فروم_اسم` | `tpu_info.cli_helper.get_unit_from_name` | دالة |
| `تبو_معلومات_كلي_هيلبير_ريندير_سينجل_بروميثيوس_سكالار` | `tpu_info.cli_helper.render_single_prometheus_scalar` | دالة |
| `تبو_معلومات_كلي_هيلبير_ريندير_سينجل_بروميثيوس_هيستوجرام` | `tpu_info.cli_helper.render_single_prometheus_histogram` | دالة |
| `تبو_معلومات_كلي_هيلبير_ريندير_يمبتي_تابل_ويث_كولومنس` | `tpu_info.cli_helper.render_empty_table_with_columns` | دالة |
| `تبو_معلومات_كلي_هيلبير_شاولد_فورمات_اس_ينتيجير` | `tpu_info.cli_helper.should_format_as_integer` | دالة |
| `تبو_معلومات_كلي_هيلبير_فورمات_متري_تيتل` | `tpu_info.cli_helper.format_metric_title` | دالة |
| `تبو_معلومات_كلي_هيلبير_فيتش_اكسيليراتور_نوع` | `tpu_info.cli_helper.fetch_accelerator_type` | دالة |
| `تبو_معلومات_كلي_هيلبير_فيتش_بروسيس_تابل` | `tpu_info.cli_helper.fetch_process_table` | دالة |
| `تبو_معلومات_كلي_هيلبير_فيتش_كلي_فيرسيون` | `tpu_info.cli_helper.fetch_cli_version` | دالة |
| `تبو_معلومات_كلي_هيلبير_فيتش_ليبتبو_فيرسيون` | `tpu_info.cli_helper.fetch_libtpu_version` | دالة |
| `تبو_معلومات_كلي_هيلبير_فيتش_متري_تابليس` | `tpu_info.cli_helper.fetch_metric_tables` | دالة |
| `تبو_معلومات_كلي_هيلبير_كالكولات_بيرسينتيل` | `tpu_info.cli_helper.calculate_percentile` | دالة |
| `تبو_معلومات_كلي_هيلبير_هل_ينكومباتيبل_بيثون_فيرسيون` | `tpu_info.cli_helper.is_incompatible_python_version` | دالة |
| `تبو_معلومات_كلي_هيلبير_ينسور_ليبتبو_ينيتياليزيد` | `tpu_info.cli_helper.ensure_libtpu_initialized` | دالة |
| `تبو_معلومات_ميتريكس_بروميثيوس_كونيكتيون_خطأ` | `tpu_info.metrics.PrometheusConnectionError` | دالة |
| `تبو_معلومات_ميتريكس_ترانسفير_لاتينسي_ديستريبوتيون` | `tpu_info.metrics.TransferLatencyDistribution` | دالة |
| `تبو_معلومات_ميتريكس_جلب_بيجرين_ميتريكس` | `tpu_info.metrics.get_pygrain_metrics` | دالة |
| `تبو_معلومات_ميتريكس_جلب_تبوز_معلومات` | `tpu_info.metrics.get_tpuz_info` | دالة |
| `تبو_معلومات_ميتريكس_جلب_ترانسفير_لاتينسي` | `tpu_info.metrics.get_transfer_latency` | دالة |
| `تبو_معلومات_ميتريكس_جلب_تشيب_وساج` | `tpu_info.metrics.get_chip_usage` | دالة |
| `تبو_معلومات_ميتريكس_جلب_تشيب_وساج_جديد` | `tpu_info.metrics.get_chip_usage_new` | دالة |
| `تبو_معلومات_ميتريكس_جلب_تينسوركور_يدل_دوراتيون` | `tpu_info.metrics.get_tensorcore_idle_duration` | دالة |
| `تبو_معلومات_ميتريكس_جلب_رونتيم_هبم_وتيليزاتيون` | `tpu_info.metrics.get_runtime_hbm_utilization` | دالة |
| `تبو_معلومات_ميتريكس_جلب_هلو_كويوي_حجم` | `tpu_info.metrics.get_hlo_queue_size` | دالة |
| `تبو_معلومات_ميتريكس_جلب_هلو_يكسيك_تيمينج` | `tpu_info.metrics.get_hlo_exec_timing` | دالة |
| `تبو_معلومات_ميتريكس_جلب_ورباكس_ميتريكس` | `tpu_info.metrics.get_orbax_metrics` | دالة |
| `تبو_معلومات_ميتريكس_سكراب_بروميثيوس` | `tpu_info.metrics.scrape_prometheus` | دالة |
| `تبو_معلومات_ميتريكس_سيكوينسير_حالة` | `tpu_info.metrics.SequencerState` | دالة |
| `تبو_معلومات_ميتريكس_كور_حالة` | `tpu_info.metrics.CoreState` | دالة |
| `تبو_معلومات_ميتريكس_كويويد_بروجرام` | `tpu_info.metrics.QueuedProgram` | دالة |
| `تبو_معلومات_ميتريكس_متري_اسم` | `tpu_info.metrics.MetricName` | دالة |
| `تبو_معلومات_ميتريكس_هلو_كويوي_حجم` | `tpu_info.metrics.HloQueueSize` | دالة |
| `تبو_معلومات_ميتريكس_هلو_يكسيكوتيون_تيمينج` | `tpu_info.metrics.HloExecutionTiming` | دالة |
| `تبو_معلومات_ميتريكس_وساج` | `tpu_info.metrics.Usage` | دالة |
| `تبو_معلومات_بروتو_تبو_تيليميتري_ب_2_TPU_CORE_TYPE_تينسور_CORE` | `tpu_info.proto.tpu_telemetry_pb2.TPU_CORE_TYPE_TENSOR_CORE` | ثابت |
| `تبو_معلومات_بروتو_تبو_تيليميتري_ب_2_TPU_CORE_TYPE_سبارس_CORE` | `tpu_info.proto.tpu_telemetry_pb2.TPU_CORE_TYPE_SPARSE_CORE` | ثابت |
| `تبو_معلومات_بروتو_تبو_تيليميتري_ب_2_TPU_CORE_TYPE_سبارس_CORE_V0` | `tpu_info.proto.tpu_telemetry_pb2.TPU_CORE_TYPE_SPARSE_CORE_V0` | ثابت |
| `تبو_معلومات_بروتو_تبو_تيليميتري_ب_2_TPU_CORE_TYPE_ينفاليد` | `tpu_info.proto.tpu_telemetry_pb2.TPU_CORE_TYPE_INVALID` | ثابت |
| `تبو_معلومات_بروتو_تبو_تيليميتري_ب_2_TPU_سيكوينسير_TYPE_تينسور_CORE_سيكوينسير` | `tpu_info.proto.tpu_telemetry_pb2.TPU_SEQUENCER_TYPE_TENSOR_CORE_SEQUENCER` | ثابت |
| `تبو_معلومات_بروتو_تبو_تيليميتري_ب_2_TPU_سيكوينسير_TYPE_سبارس_CORE_TILE_اكسيس_CORE_سيكوينسير` | `tpu_info.proto.tpu_telemetry_pb2.TPU_SEQUENCER_TYPE_SPARSE_CORE_TILE_ACCESS_CORE_SEQUENCER` | ثابت |
| `تبو_معلومات_بروتو_تبو_تيليميتري_ب_2_TPU_سيكوينسير_TYPE_سبارس_CORE_TILE_يكسيكوت_CORE_سيكوينسير` | `tpu_info.proto.tpu_telemetry_pb2.TPU_SEQUENCER_TYPE_SPARSE_CORE_TILE_EXECUTE_CORE_SEQUENCER` | ثابت |
| `تبو_معلومات_بروتو_تبو_تيليميتري_ب_2_TPU_سيكوينسير_TYPE_سبارس_CORE_V0_ادريس_هاندلير` | `tpu_info.proto.tpu_telemetry_pb2.TPU_SEQUENCER_TYPE_SPARSE_CORE_V0_ADDRESS_HANDLER` | ثابت |
| `تبو_معلومات_بروتو_تبو_تيليميتري_ب_2_TPU_سيكوينسير_TYPE_سبارس_CORE_V0_سيكوينسير` | `tpu_info.proto.tpu_telemetry_pb2.TPU_SEQUENCER_TYPE_SPARSE_CORE_V0_SEQUENCER` | ثابت |
| `تبو_معلومات_بروتو_تبو_تيليميتري_ب_2_TPU_سيكوينسير_TYPE_سبارس_CORE_سيكوينسير` | `tpu_info.proto.tpu_telemetry_pb2.TPU_SEQUENCER_TYPE_SPARSE_CORE_SEQUENCER` | ثابت |
| `تبو_معلومات_بروتو_تبو_تيليميتري_ب_2_TPU_سيكوينسير_TYPE_ينفاليد` | `tpu_info.proto.tpu_telemetry_pb2.TPU_SEQUENCER_TYPE_INVALID` | ثابت |
| `تبو_معلومات_بروتو_تبو_متري_سيرفيك_ب_2_جربك_GRPC_جينيراتيد_فيرسيون` | `tpu_info.proto.tpu_metric_service_pb2_grpc.GRPC_GENERATED_VERSION` | ثابت |
| `تبو_معلومات_بروتو_تبو_متري_سيرفيك_ب_2_جربك_GRPC_فيرسيون` | `tpu_info.proto.tpu_metric_service_pb2_grpc.GRPC_VERSION` | ثابت |
| `تبو_معلومات_بروتو_تبو_متري_سيرفيك_ب_2_جربك_ستشيدوليد_ريليس_DATE` | `tpu_info.proto.tpu_metric_service_pb2_grpc.SCHEDULED_RELEASE_DATE` | ثابت |
| `تبو_معلومات_بروتو_تبو_متري_سيرفيك_ب_2_جربك_يكسبيكتيد_ERROR_ريليس` | `tpu_info.proto.tpu_metric_service_pb2_grpc.EXPECTED_ERROR_RELEASE` | ثابت |
| `تبو_معلومات_ديفيك_جوجل_PCI_فيندور_ID` | `tpu_info.device.GOOGLE_PCI_VENDOR_ID` | ثابت |
| `تبو_معلومات_كلي_MIN_ريفريش_RATE_ثوانٍ` | `tpu_info.cli.MIN_REFRESH_RATE_SECONDS` | ثابت |
| `تبو_معلومات_ميتريكس_ORBAX_بروميثيوس_افتراضي_PORT` | `tpu_info.metrics.ORBAX_PROMETHEUS_DEFAULT_PORT` | ثابت |
| `تبو_معلومات_ميتريكس_بيجرين_بروميثيوس_افتراضي_PORT` | `tpu_info.metrics.PYGRAIN_PROMETHEUS_DEFAULT_PORT` | ثابت |
