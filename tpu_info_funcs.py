"""مولّد تلقائياً — مكتبة tpu_info لـ APL.

مكتبة tpu_info للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية tpu_info، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

TPU_INFO_FUNCS = {
    "تبو_معلومات_ارجس_بارس_ارجومينتس": "tpu_info.args.parse_arguments",
    "تبو_معلومات_ارجس_متري_ريكويست": "tpu_info.args.MetricRequest",
    "تبو_معلومات_ارجس_هيلبير_متري_بارسينج_خطأ": "tpu_info.args_helper.MetricParsingError",
    "تبو_معلومات_ارجس_هيلبير_ميتريكس_بارسير": "tpu_info.args_helper.MetricsParser",
    "تبو_معلومات_ارجس_هيلبير_ميتريكس_بارسير_بارس_متري_ارجس": "tpu_info.args_helper.MetricsParser.parse_metric_args",
    "تبو_معلومات_بروتو_تبو_تيليميتري_ب_2_تبو_كور_عند_تشيب_بروتو": "tpu_info.proto.tpu_telemetry_pb2.TpuCoreOnChipProto",
    "تبو_معلومات_بروتو_تبو_تيليميتري_ب_2_تبو_كور_يدينتيفير": "tpu_info.proto.tpu_telemetry_pb2.TpuCoreIdentifier",
    "تبو_معلومات_بروتو_تبو_تيليميتري_ب_2_سيكوينسير_معلومات": "tpu_info.proto.tpu_telemetry_pb2.SequencerInfo",
    "تبو_معلومات_بروتو_تبو_تيليميتري_ب_2_كل_كور_حالة_سوماريس": "tpu_info.proto.tpu_telemetry_pb2.AllCoreStateSummaries",
    "تبو_معلومات_بروتو_تبو_تيليميتري_ب_2_كورينت_كور_حالة_سوماري": "tpu_info.proto.tpu_telemetry_pb2.CurrentCoreStateSummary",
    "تبو_معلومات_بروتو_تبو_تيليميتري_ب_2_كويويد_بروجرام_معلومات": "tpu_info.proto.tpu_telemetry_pb2.QueuedProgramInfo",
    "تبو_معلومات_بروتو_تبو_متري_سيرفيك_ب_2_TPU_متري": "tpu_info.proto.tpu_metric_service_pb2.TPUMetric",
    "تبو_معلومات_بروتو_تبو_متري_سيرفيك_ب_2_اتر_قيمة": "tpu_info.proto.tpu_metric_service_pb2.AttrValue",
    "تبو_معلومات_بروتو_تبو_متري_سيرفيك_ب_2_اتريبوت": "tpu_info.proto.tpu_metric_service_pb2.Attribute",
    "تبو_معلومات_بروتو_تبو_متري_سيرفيك_ب_2_اري_اتر_قيمة": "tpu_info.proto.tpu_metric_service_pb2.ArrayAttrValue",
    "تبو_معلومات_بروتو_تبو_متري_سيرفيك_ب_2_جاوج": "tpu_info.proto.tpu_metric_service_pb2.Gauge",
    "تبو_معلومات_بروتو_تبو_متري_سيرفيك_ب_2_جربك_أضف_رونتيم_متري_سيرفيك_سيرفيسير_إلى_سيرفير": "tpu_info.proto.tpu_metric_service_pb2_grpc.add_RuntimeMetricServiceServicer_to_server",
    "تبو_معلومات_بروتو_تبو_متري_سيرفيك_ب_2_جربك_رونتيم_متري_سيرفيك": "tpu_info.proto.tpu_metric_service_pb2_grpc.RuntimeMetricService",
    "تبو_معلومات_بروتو_تبو_متري_سيرفيك_ب_2_جربك_رونتيم_متري_سيرفيك_جلب_تبو_رونتيم_ستاتوس": "tpu_info.proto.tpu_metric_service_pb2_grpc.RuntimeMetricService.GetTpuRuntimeStatus",
    "تبو_معلومات_بروتو_تبو_متري_سيرفيك_ب_2_جربك_رونتيم_متري_سيرفيك_جلب_رونتيم_متري": "tpu_info.proto.tpu_metric_service_pb2_grpc.RuntimeMetricService.GetRuntimeMetric",
    "تبو_معلومات_بروتو_تبو_متري_سيرفيك_ب_2_جربك_رونتيم_متري_سيرفيك_ستوب": "tpu_info.proto.tpu_metric_service_pb2_grpc.RuntimeMetricServiceStub",
    "تبو_معلومات_بروتو_تبو_متري_سيرفيك_ب_2_جربك_رونتيم_متري_سيرفيك_سيرفيسير": "tpu_info.proto.tpu_metric_service_pb2_grpc.RuntimeMetricServiceServicer",
    "تبو_معلومات_بروتو_تبو_متري_سيرفيك_ب_2_جربك_رونتيم_متري_سيرفيك_سيرفيسير_جلب_تبو_رونتيم_ستاتوس": "tpu_info.proto.tpu_metric_service_pb2_grpc.RuntimeMetricServiceServicer.GetTpuRuntimeStatus",
    "تبو_معلومات_بروتو_تبو_متري_سيرفيك_ب_2_جربك_رونتيم_متري_سيرفيك_سيرفيسير_جلب_رونتيم_متري": "tpu_info.proto.tpu_metric_service_pb2_grpc.RuntimeMetricServiceServicer.GetRuntimeMetric",
    "تبو_معلومات_بروتو_تبو_متري_سيرفيك_ب_2_جربك_رونتيم_متري_سيرفيك_سيرفيسير_قائمة_سوبورتيد_ميتريكس": "tpu_info.proto.tpu_metric_service_pb2_grpc.RuntimeMetricServiceServicer.ListSupportedMetrics",
    "تبو_معلومات_بروتو_تبو_متري_سيرفيك_ب_2_جربك_رونتيم_متري_سيرفيك_قائمة_سوبورتيد_ميتريكس": "tpu_info.proto.tpu_metric_service_pb2_grpc.RuntimeMetricService.ListSupportedMetrics",
    "تبو_معلومات_بروتو_تبو_متري_سيرفيك_ب_2_جلب_تبو_رونتيم_ستاتوس_ريسبونس": "tpu_info.proto.tpu_metric_service_pb2.GetTpuRuntimeStatusResponse",
    "تبو_معلومات_بروتو_تبو_متري_سيرفيك_ب_2_جلب_تبو_رونتيم_ستاتوس_ريكويست": "tpu_info.proto.tpu_metric_service_pb2.GetTpuRuntimeStatusRequest",
    "تبو_معلومات_بروتو_تبو_متري_سيرفيك_ب_2_ديستريبوتيون": "tpu_info.proto.tpu_metric_service_pb2.Distribution",
    "تبو_معلومات_بروتو_تبو_متري_سيرفيك_ب_2_سوبورتيد_متري": "tpu_info.proto.tpu_metric_service_pb2.SupportedMetric",
    "تبو_معلومات_بروتو_تبو_متري_سيرفيك_ب_2_سوماري": "tpu_info.proto.tpu_metric_service_pb2.Summary",
    "تبو_معلومات_بروتو_تبو_متري_سيرفيك_ب_2_قائمة_سوبورتيد_ميتريكس_ريسبونس": "tpu_info.proto.tpu_metric_service_pb2.ListSupportedMetricsResponse",
    "تبو_معلومات_بروتو_تبو_متري_سيرفيك_ب_2_قائمة_سوبورتيد_ميتريكس_ريكويست": "tpu_info.proto.tpu_metric_service_pb2.ListSupportedMetricsRequest",
    "تبو_معلومات_بروتو_تبو_متري_سيرفيك_ب_2_كاونتير": "tpu_info.proto.tpu_metric_service_pb2.Counter",
    "تبو_معلومات_بروتو_تبو_متري_سيرفيك_ب_2_كوانتيل": "tpu_info.proto.tpu_metric_service_pb2.Quantile",
    "تبو_معلومات_بروتو_تبو_متري_سيرفيك_ب_2_متري": "tpu_info.proto.tpu_metric_service_pb2.Metric",
    "تبو_معلومات_بروتو_تبو_متري_سيرفيك_ب_2_متري_ريسبونس": "tpu_info.proto.tpu_metric_service_pb2.MetricResponse",
    "تبو_معلومات_بروتو_تبو_متري_سيرفيك_ب_2_متري_ريكويست": "tpu_info.proto.tpu_metric_service_pb2.MetricRequest",
    "تبو_معلومات_بروتو_تبو_متري_سيرفيك_ب_2_مفتاح_قيمة_قائمة": "tpu_info.proto.tpu_metric_service_pb2.KeyValueList",
    "تبو_معلومات_بروتو_تبو_متري_سيرفيك_ب_2_يكسيمبلار": "tpu_info.proto.tpu_metric_service_pb2.Exemplar",
    "تبو_معلومات_ديفيك_تبو_تشيب": "tpu_info.device.TpuChip",
    "تبو_معلومات_ديفيك_تبو_تشيب_فروم_بسي_ديفيك_يد": "tpu_info.device.TpuChip.from_pci_device_id",
    "تبو_معلومات_ديفيك_تشيب_مسار": "tpu_info.device.chip_path",
    "تبو_معلومات_ديفيك_تشيب_معلومات": "tpu_info.device.ChipInfo",
    "تبو_معلومات_ديفيك_جلب_تشيب_ونيرس": "tpu_info.device.get_chip_owners",
    "تبو_معلومات_ديفيك_جلب_تشيبس": "tpu_info.device.get_chips",
    "تبو_معلومات_ديفيك_جلب_لوكال_تشيبس": "tpu_info.device.get_local_chips",
    "تبو_معلومات_ديفيك_كور_معلومات": "tpu_info.device.CoreInfo",
    "تبو_معلومات_كلي_برينت_تشيب_معلومات": "tpu_info.cli.print_chip_info",
    "تبو_معلومات_كلي_هيلبير_تبو_تشيبس_تابل": "tpu_info.cli_helper.TpuChipsTable",
    "تبو_معلومات_كلي_هيلبير_تبو_تشيبس_تابل_جلب_ريبريسينتاتيف_كور": "tpu_info.cli_helper.TpuChipsTable.get_representative_core",
    "تبو_معلومات_كلي_هيلبير_تبو_تشيبس_تابل_ريندير": "tpu_info.cli_helper.TpuChipsTable.render",
    "تبو_معلومات_كلي_هيلبير_تبو_رونتيم_وتيليزاتيون_تابل": "tpu_info.cli_helper.TpuRuntimeUtilizationTable",
    "تبو_معلومات_كلي_هيلبير_تبو_رونتيم_وتيليزاتيون_تابل_ريندير": "tpu_info.cli_helper.TpuRuntimeUtilizationTable.render",
    "تبو_معلومات_كلي_هيلبير_ترانسفير_لاتينسي_تابليس": "tpu_info.cli_helper.TransferLatencyTables",
    "تبو_معلومات_كلي_هيلبير_ترانسفير_لاتينسي_تابليس_ريندير": "tpu_info.cli_helper.TransferLatencyTables.render",
    "تبو_معلومات_كلي_هيلبير_تينسور_كور_وتيليزاتيون_تابل": "tpu_info.cli_helper.TensorCoreUtilizationTable",
    "تبو_معلومات_كلي_هيلبير_تينسور_كور_وتيليزاتيون_تابل_ريندير": "tpu_info.cli_helper.TensorCoreUtilizationTable.render",
    "تبو_معلومات_كلي_هيلبير_جلب_بروسيس_اسم": "tpu_info.cli_helper.get_process_name",
    "تبو_معلومات_كلي_هيلبير_جلب_بروميثيوس_متري_تابل": "tpu_info.cli_helper.get_prometheus_metric_table",
    "تبو_معلومات_كلي_هيلبير_جلب_بروميثيوس_متري_تابل_فروم_فاميليس": "tpu_info.cli_helper.get_prometheus_metric_table_from_families",
    "تبو_معلومات_كلي_هيلبير_جلب_بي_كومبات_وارنينج_بانيل": "tpu_info.cli_helper.get_py_compat_warning_panel",
    "تبو_معلومات_كلي_هيلبير_جلب_تبو_كلي_معلومات": "tpu_info.cli_helper.get_tpu_cli_info",
    "تبو_معلومات_كلي_هيلبير_جلب_تبوز_سيكوينسير_حالة": "tpu_info.cli_helper.get_tpuz_sequencer_state",
    "تبو_معلومات_كلي_هيلبير_جلب_تبوز_كور_حالة": "tpu_info.cli_helper.get_tpuz_core_state",
    "تبو_معلومات_كلي_هيلبير_جلب_تبوز_كويويد_بروجرامس": "tpu_info.cli_helper.get_tpuz_queued_programs",
    "تبو_معلومات_كلي_هيلبير_جلب_تينسوركور_يدل_دوراتيون_تابل": "tpu_info.cli_helper.get_tensorcore_idle_duration_table",
    "تبو_معلومات_كلي_هيلبير_جلب_دوتي_دورة_تابل": "tpu_info.cli_helper.get_duty_cycle_table",
    "تبو_معلومات_كلي_هيلبير_جلب_ديفيك_وساج": "tpu_info.cli_helper.get_device_usage",
    "تبو_معلومات_كلي_هيلبير_جلب_رونتيم_هبم_وتيليزاتيون_تابل": "tpu_info.cli_helper.get_runtime_hbm_utilization_table",
    "تبو_معلومات_كلي_هيلبير_جلب_متري_تابل": "tpu_info.cli_helper.get_metric_table",
    "تبو_معلومات_كلي_هيلبير_جلب_هبم_وساج_تابل": "tpu_info.cli_helper.get_hbm_usage_table",
    "تبو_معلومات_كلي_هيلبير_جلب_هلو_كويوي_حجم_تابل": "tpu_info.cli_helper.get_hlo_queue_size_table",
    "تبو_معلومات_كلي_هيلبير_جلب_هلو_يكسيك_تيمينج_تابل": "tpu_info.cli_helper.get_hlo_exec_timing_table",
    "تبو_معلومات_كلي_هيلبير_جلب_ونيت_فروم_اسم": "tpu_info.cli_helper.get_unit_from_name",
    "تبو_معلومات_كلي_هيلبير_ريندير_سينجل_بروميثيوس_سكالار": "tpu_info.cli_helper.render_single_prometheus_scalar",
    "تبو_معلومات_كلي_هيلبير_ريندير_سينجل_بروميثيوس_هيستوجرام": "tpu_info.cli_helper.render_single_prometheus_histogram",
    "تبو_معلومات_كلي_هيلبير_ريندير_يمبتي_تابل_ويث_كولومنس": "tpu_info.cli_helper.render_empty_table_with_columns",
    "تبو_معلومات_كلي_هيلبير_شاولد_فورمات_اس_ينتيجير": "tpu_info.cli_helper.should_format_as_integer",
    "تبو_معلومات_كلي_هيلبير_فورمات_متري_تيتل": "tpu_info.cli_helper.format_metric_title",
    "تبو_معلومات_كلي_هيلبير_فيتش_اكسيليراتور_نوع": "tpu_info.cli_helper.fetch_accelerator_type",
    "تبو_معلومات_كلي_هيلبير_فيتش_بروسيس_تابل": "tpu_info.cli_helper.fetch_process_table",
    "تبو_معلومات_كلي_هيلبير_فيتش_كلي_فيرسيون": "tpu_info.cli_helper.fetch_cli_version",
    "تبو_معلومات_كلي_هيلبير_فيتش_ليبتبو_فيرسيون": "tpu_info.cli_helper.fetch_libtpu_version",
    "تبو_معلومات_كلي_هيلبير_فيتش_متري_تابليس": "tpu_info.cli_helper.fetch_metric_tables",
    "تبو_معلومات_كلي_هيلبير_كالكولات_بيرسينتيل": "tpu_info.cli_helper.calculate_percentile",
    "تبو_معلومات_كلي_هيلبير_هل_ينكومباتيبل_بيثون_فيرسيون": "tpu_info.cli_helper.is_incompatible_python_version",
    "تبو_معلومات_كلي_هيلبير_ينسور_ليبتبو_ينيتياليزيد": "tpu_info.cli_helper.ensure_libtpu_initialized",
    "تبو_معلومات_ميتريكس_بروميثيوس_كونيكتيون_خطأ": "tpu_info.metrics.PrometheusConnectionError",
    "تبو_معلومات_ميتريكس_ترانسفير_لاتينسي_ديستريبوتيون": "tpu_info.metrics.TransferLatencyDistribution",
    "تبو_معلومات_ميتريكس_جلب_بيجرين_ميتريكس": "tpu_info.metrics.get_pygrain_metrics",
    "تبو_معلومات_ميتريكس_جلب_تبوز_معلومات": "tpu_info.metrics.get_tpuz_info",
    "تبو_معلومات_ميتريكس_جلب_ترانسفير_لاتينسي": "tpu_info.metrics.get_transfer_latency",
    "تبو_معلومات_ميتريكس_جلب_تشيب_وساج": "tpu_info.metrics.get_chip_usage",
    "تبو_معلومات_ميتريكس_جلب_تشيب_وساج_جديد": "tpu_info.metrics.get_chip_usage_new",
    "تبو_معلومات_ميتريكس_جلب_تينسوركور_يدل_دوراتيون": "tpu_info.metrics.get_tensorcore_idle_duration",
    "تبو_معلومات_ميتريكس_جلب_رونتيم_هبم_وتيليزاتيون": "tpu_info.metrics.get_runtime_hbm_utilization",
    "تبو_معلومات_ميتريكس_جلب_هلو_كويوي_حجم": "tpu_info.metrics.get_hlo_queue_size",
    "تبو_معلومات_ميتريكس_جلب_هلو_يكسيك_تيمينج": "tpu_info.metrics.get_hlo_exec_timing",
    "تبو_معلومات_ميتريكس_جلب_ورباكس_ميتريكس": "tpu_info.metrics.get_orbax_metrics",
    "تبو_معلومات_ميتريكس_سكراب_بروميثيوس": "tpu_info.metrics.scrape_prometheus",
    "تبو_معلومات_ميتريكس_سيكوينسير_حالة": "tpu_info.metrics.SequencerState",
    "تبو_معلومات_ميتريكس_كور_حالة": "tpu_info.metrics.CoreState",
    "تبو_معلومات_ميتريكس_كويويد_بروجرام": "tpu_info.metrics.QueuedProgram",
    "تبو_معلومات_ميتريكس_متري_اسم": "tpu_info.metrics.MetricName",
    "تبو_معلومات_ميتريكس_هلو_كويوي_حجم": "tpu_info.metrics.HloQueueSize",
    "تبو_معلومات_ميتريكس_هلو_يكسيكوتيون_تيمينج": "tpu_info.metrics.HloExecutionTiming",
    "تبو_معلومات_ميتريكس_وساج": "tpu_info.metrics.Usage",
}

TPU_INFO_CONSTS = {
    "تبو_معلومات_بروتو_تبو_تيليميتري_ب_2_TPU_CORE_TYPE_تينسور_CORE": "tpu_info.proto.tpu_telemetry_pb2.TPU_CORE_TYPE_TENSOR_CORE",
    "تبو_معلومات_بروتو_تبو_تيليميتري_ب_2_TPU_CORE_TYPE_سبارس_CORE": "tpu_info.proto.tpu_telemetry_pb2.TPU_CORE_TYPE_SPARSE_CORE",
    "تبو_معلومات_بروتو_تبو_تيليميتري_ب_2_TPU_CORE_TYPE_سبارس_CORE_V0": "tpu_info.proto.tpu_telemetry_pb2.TPU_CORE_TYPE_SPARSE_CORE_V0",
    "تبو_معلومات_بروتو_تبو_تيليميتري_ب_2_TPU_CORE_TYPE_ينفاليد": "tpu_info.proto.tpu_telemetry_pb2.TPU_CORE_TYPE_INVALID",
    "تبو_معلومات_بروتو_تبو_تيليميتري_ب_2_TPU_سيكوينسير_TYPE_تينسور_CORE_سيكوينسير": "tpu_info.proto.tpu_telemetry_pb2.TPU_SEQUENCER_TYPE_TENSOR_CORE_SEQUENCER",
    "تبو_معلومات_بروتو_تبو_تيليميتري_ب_2_TPU_سيكوينسير_TYPE_سبارس_CORE_TILE_اكسيس_CORE_سيكوينسير": "tpu_info.proto.tpu_telemetry_pb2.TPU_SEQUENCER_TYPE_SPARSE_CORE_TILE_ACCESS_CORE_SEQUENCER",
    "تبو_معلومات_بروتو_تبو_تيليميتري_ب_2_TPU_سيكوينسير_TYPE_سبارس_CORE_TILE_يكسيكوت_CORE_سيكوينسير": "tpu_info.proto.tpu_telemetry_pb2.TPU_SEQUENCER_TYPE_SPARSE_CORE_TILE_EXECUTE_CORE_SEQUENCER",
    "تبو_معلومات_بروتو_تبو_تيليميتري_ب_2_TPU_سيكوينسير_TYPE_سبارس_CORE_V0_ادريس_هاندلير": "tpu_info.proto.tpu_telemetry_pb2.TPU_SEQUENCER_TYPE_SPARSE_CORE_V0_ADDRESS_HANDLER",
    "تبو_معلومات_بروتو_تبو_تيليميتري_ب_2_TPU_سيكوينسير_TYPE_سبارس_CORE_V0_سيكوينسير": "tpu_info.proto.tpu_telemetry_pb2.TPU_SEQUENCER_TYPE_SPARSE_CORE_V0_SEQUENCER",
    "تبو_معلومات_بروتو_تبو_تيليميتري_ب_2_TPU_سيكوينسير_TYPE_سبارس_CORE_سيكوينسير": "tpu_info.proto.tpu_telemetry_pb2.TPU_SEQUENCER_TYPE_SPARSE_CORE_SEQUENCER",
    "تبو_معلومات_بروتو_تبو_تيليميتري_ب_2_TPU_سيكوينسير_TYPE_ينفاليد": "tpu_info.proto.tpu_telemetry_pb2.TPU_SEQUENCER_TYPE_INVALID",
    "تبو_معلومات_بروتو_تبو_متري_سيرفيك_ب_2_جربك_GRPC_جينيراتيد_فيرسيون": "tpu_info.proto.tpu_metric_service_pb2_grpc.GRPC_GENERATED_VERSION",
    "تبو_معلومات_بروتو_تبو_متري_سيرفيك_ب_2_جربك_GRPC_فيرسيون": "tpu_info.proto.tpu_metric_service_pb2_grpc.GRPC_VERSION",
    "تبو_معلومات_بروتو_تبو_متري_سيرفيك_ب_2_جربك_ستشيدوليد_ريليس_DATE": "tpu_info.proto.tpu_metric_service_pb2_grpc.SCHEDULED_RELEASE_DATE",
    "تبو_معلومات_بروتو_تبو_متري_سيرفيك_ب_2_جربك_يكسبيكتيد_ERROR_ريليس": "tpu_info.proto.tpu_metric_service_pb2_grpc.EXPECTED_ERROR_RELEASE",
    "تبو_معلومات_ديفيك_جوجل_PCI_فيندور_ID": "tpu_info.device.GOOGLE_PCI_VENDOR_ID",
    "تبو_معلومات_كلي_MIN_ريفريش_RATE_ثوانٍ": "tpu_info.cli.MIN_REFRESH_RATE_SECONDS",
    "تبو_معلومات_ميتريكس_ORBAX_بروميثيوس_افتراضي_PORT": "tpu_info.metrics.ORBAX_PROMETHEUS_DEFAULT_PORT",
    "تبو_معلومات_ميتريكس_بيجرين_بروميثيوس_افتراضي_PORT": "tpu_info.metrics.PYGRAIN_PROMETHEUS_DEFAULT_PORT",
}

IMPORT_MODULES = ['tpu_info', 'tpu_info.args', 'tpu_info.args_helper', 'tpu_info.cli', 'tpu_info.cli_helper', 'tpu_info.device', 'tpu_info.metrics', 'tpu_info.proto.tpu_metric_service_pb2', 'tpu_info.proto.tpu_metric_service_pb2_grpc', 'tpu_info.proto.tpu_telemetry_pb2']
IMPORT_CHECK = r"(?<![\w.])(?:tpu_info)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

TPU_INFO_HELP = [
    "# tpu_info - مكتبة tpu_info للغة APL",
]

_TPU_INFO_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _tpu_info_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in TPU_INFO_CONSTS:
        return TPU_INFO_CONSTS[word]
    if word in TPU_INFO_FUNCS:
        return TPU_INFO_FUNCS[word] + (open_paren or "")
    return match.group(0)


def TPU_INFO_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _TPU_INFO_TOKEN.sub(_tpu_info_replace, text)
