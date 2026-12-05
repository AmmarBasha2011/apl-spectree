"""مولّد تلقائياً — مكتبة spectree لـ APL.

مكتبة spectree للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية spectree، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

SPECTREE_FUNCS = {
    "سبيكتري_إعداد_كونتاكت": "spectree.config.Contact",
    "سبيكتري_إعداد_كونفيجوراتيون": "spectree.config.Configuration",
    "سبيكتري_إعداد_كونفيجوراتيون_سواجير_وث_2_إعداد": "spectree.config.Configuration.swagger_oauth2_config",
    "سبيكتري_إعداد_كونفيجوراتيون_وبينابي_معلومات": "spectree.config.Configuration.openapi_info",
    "سبيكتري_إعداد_ليسينس": "spectree.config.License",
    "سبيكتري_إعداد_نمط_ينوم": "spectree.config.ModeEnum",
    "سبيكتري_بلوجينس_أساس_أساس_بلوجين": "spectree.plugins.base.BasePlugin",
    "سبيكتري_بلوجينس_أساس_أساس_بلوجين_بارس_فونك": "spectree.plugins.base.BasePlugin.parse_func",
    "سبيكتري_بلوجينس_أساس_أساس_بلوجين_بارس_مسار": "spectree.plugins.base.BasePlugin.parse_path",
    "سبيكتري_بلوجينس_أساس_أساس_بلوجين_بيباس": "spectree.plugins.base.BasePlugin.bypass",
    "سبيكتري_بلوجينس_أساس_أساس_بلوجين_جد_راوتيس": "spectree.plugins.base.BasePlugin.find_routes",
    "سبيكتري_بلوجينس_أساس_أساس_بلوجين_جلب_فونك_وبيراتيون_يد": "spectree.plugins.base.BasePlugin.get_func_operation_id",
    "سبيكتري_بلوجينس_أساس_أساس_بلوجين_ريجيستير_راوت": "spectree.plugins.base.BasePlugin.register_route",
    "سبيكتري_بلوجينس_أساس_أساس_بلوجين_فاليدات": "spectree.plugins.base.BasePlugin.validate",
    "سبيكتري_بلوجينس_أساس_راو_ريسبونس_بيلود": "spectree.plugins.base.RawResponsePayload",
    "سبيكتري_بلوجينس_أساس_ريسبونس_فاليداتيون_نتيجة": "spectree.plugins.base.ResponseValidationResult",
    "سبيكتري_بلوجينس_أساس_فاليدات_ريسبونس": "spectree.plugins.base.validate_response",
    "سبيكتري_بلوجينس_أساس_كونتيكست": "spectree.plugins.base.Context",
    "سبيكتري_بلوجينس_بلوجين": "spectree.plugins.Plugin",
    "سبيكتري_بلوجينس_ستارليت_بلوجين_راوت": "spectree.plugins.starlette_plugin.Route",
    "سبيكتري_بلوجينس_ستارليت_بلوجين_سبيك_تري_ستارليت_ريسبونس": "spectree.plugins.starlette_plugin.SpecTreeStarletteResponse",
    "سبيكتري_بلوجينس_ستارليت_بلوجين_سبيك_تري_ستارليت_ريسبونس_ريندير": "spectree.plugins.starlette_plugin.SpecTreeStarletteResponse.render",
    "سبيكتري_بلوجينس_ستارليت_بلوجين_ستارليت_بلوجين": "spectree.plugins.starlette_plugin.StarlettePlugin",
    "سبيكتري_بلوجينس_ستارليت_بلوجين_ستارليت_بلوجين_بارس_فونك": "spectree.plugins.starlette_plugin.StarlettePlugin.parse_func",
    "سبيكتري_بلوجينس_ستارليت_بلوجين_ستارليت_بلوجين_بارس_مسار": "spectree.plugins.starlette_plugin.StarlettePlugin.parse_path",
    "سبيكتري_بلوجينس_ستارليت_بلوجين_ستارليت_بلوجين_بيباس": "spectree.plugins.starlette_plugin.StarlettePlugin.bypass",
    "سبيكتري_بلوجينس_ستارليت_بلوجين_ستارليت_بلوجين_جد_راوتيس": "spectree.plugins.starlette_plugin.StarlettePlugin.find_routes",
    "سبيكتري_بلوجينس_ستارليت_بلوجين_ستارليت_بلوجين_ريجيستير_راوت": "spectree.plugins.starlette_plugin.StarlettePlugin.register_route",
    "سبيكتري_بلوجينس_ستارليت_بلوجين_ستارليت_بلوجين_ريكويست_فاليداتيون": "spectree.plugins.starlette_plugin.StarlettePlugin.request_validation",
    "سبيكتري_بلوجينس_ستارليت_بلوجين_ستارليت_بلوجين_فاليدات": "spectree.plugins.starlette_plugin.StarlettePlugin.validate",
    "سبيكتري_بلوجينس_فلاسك_بلوجين_فلاسك_بلوجين": "spectree.plugins.flask_plugin.FlaskPlugin",
    "سبيكتري_بلوجينس_فلاسك_بلوجين_فلاسك_بلوجين_جلب_كورينت_اب": "spectree.plugins.flask_plugin.FlaskPlugin.get_current_app",
    "سبيكتري_بلوجينس_فلاسك_بلوجين_فلاسك_بلوجين_ريكويست_فاليداتيون": "spectree.plugins.flask_plugin.FlaskPlugin.request_validation",
    "سبيكتري_بلوجينس_فلاسك_بلوجين_فلاسك_بلوجين_فاليدات": "spectree.plugins.flask_plugin.FlaskPlugin.validate",
    "سبيكتري_بلوجينس_فلاسك_بلوجين_فلاسك_بلوجين_فاليدات_ريسبونس": "spectree.plugins.flask_plugin.FlaskPlugin.validate_response",
    "سبيكتري_بلوجينس_فلاسك_بلوجين_فلاسك_بلوجين_هل_اب_ريسبونس": "spectree.plugins.flask_plugin.FlaskPlugin.is_app_response",
    "سبيكتري_بلوجينس_فلاسك_بلوجين_فلاسك_بلوجين_هل_بلويبرينت": "spectree.plugins.flask_plugin.FlaskPlugin.is_blueprint",
    "سبيكتري_بلوجينس_كوارت_بلوجين_كوارت_بلوجين": "spectree.plugins.quart_plugin.QuartPlugin",
    "سبيكتري_بلوجينس_كوارت_بلوجين_كوارت_بلوجين_جلب_كورينت_اب": "spectree.plugins.quart_plugin.QuartPlugin.get_current_app",
    "سبيكتري_بلوجينس_كوارت_بلوجين_كوارت_بلوجين_ريكويست_فاليداتيون": "spectree.plugins.quart_plugin.QuartPlugin.request_validation",
    "سبيكتري_بلوجينس_كوارت_بلوجين_كوارت_بلوجين_فاليدات": "spectree.plugins.quart_plugin.QuartPlugin.validate",
    "سبيكتري_بلوجينس_كوارت_بلوجين_كوارت_بلوجين_فاليدات_ريسبونس": "spectree.plugins.quart_plugin.QuartPlugin.validate_response",
    "سبيكتري_بلوجينس_كوارت_بلوجين_كوارت_بلوجين_هل_اب_ريسبونس": "spectree.plugins.quart_plugin.QuartPlugin.is_app_response",
    "سبيكتري_بلوجينس_كوارت_بلوجين_كوارت_بلوجين_هل_بلويبرينت": "spectree.plugins.quart_plugin.QuartPlugin.is_blueprint",
    "سبيكتري_بلوجينس_ويركزيوج_وتيلس_فلاسك_ريسبونس_ونباك": "spectree.plugins.werkzeug_utils.flask_response_unpack",
    "سبيكتري_بلوجينس_ويركزيوج_وتيلس_ويركزيوج_بارس_رول": "spectree.plugins.werkzeug_utils.werkzeug_parse_rule",
    "سبيكتري_بلوجينس_ويركزيوج_وتيلس_ويركزيوج_بلوجين": "spectree.plugins.werkzeug_utils.WerkzeugPlugin",
    "سبيكتري_بلوجينس_ويركزيوج_وتيلس_ويركزيوج_بلوجين_بارس_فونك": "spectree.plugins.werkzeug_utils.WerkzeugPlugin.parse_func",
    "سبيكتري_بلوجينس_ويركزيوج_وتيلس_ويركزيوج_بلوجين_بارس_مسار": "spectree.plugins.werkzeug_utils.WerkzeugPlugin.parse_path",
    "سبيكتري_بلوجينس_ويركزيوج_وتيلس_ويركزيوج_بلوجين_بيباس": "spectree.plugins.werkzeug_utils.WerkzeugPlugin.bypass",
    "سبيكتري_بلوجينس_ويركزيوج_وتيلس_ويركزيوج_بلوجين_جد_راوتيس": "spectree.plugins.werkzeug_utils.WerkzeugPlugin.find_routes",
    "سبيكتري_بلوجينس_ويركزيوج_وتيلس_ويركزيوج_بلوجين_جلب_كورينت_اب": "spectree.plugins.werkzeug_utils.WerkzeugPlugin.get_current_app",
    "سبيكتري_بلوجينس_ويركزيوج_وتيلس_ويركزيوج_بلوجين_ريجيستير_راوت": "spectree.plugins.werkzeug_utils.WerkzeugPlugin.register_route",
    "سبيكتري_بلوجينس_ويركزيوج_وتيلس_ويركزيوج_بلوجين_فيل_فورم": "spectree.plugins.werkzeug_utils.WerkzeugPlugin.fill_form",
    "سبيكتري_بلوجينس_ويركزيوج_وتيلس_ويركزيوج_بلوجين_ماك_ريسبونس_ويث_اديتيون": "spectree.plugins.werkzeug_utils.WerkzeugPlugin.make_response_with_addition",
    "سبيكتري_بلوجينس_ويركزيوج_وتيلس_ويركزيوج_بلوجين_هل_اب_ريسبونس": "spectree.plugins.werkzeug_utils.WerkzeugPlugin.is_app_response",
    "سبيكتري_بلوجينس_ويركزيوج_وتيلس_ويركزيوج_بلوجين_هل_بلويبرينت": "spectree.plugins.werkzeug_utils.WerkzeugPlugin.is_blueprint",
    "سبيكتري_داتاكلاس_موديل_ادابتير_باكيد_داتاكلاس": "spectree.dataclass_model.AdapterBackedDataclass",
    "سبيكتري_داتاكلاس_موديل_ادابتير_باكيد_داتاكلاس_إلى_قاموس": "spectree.dataclass_model.AdapterBackedDataclass.to_dict",
    "سبيكتري_داتاكلاس_موديل_ادابتير_باكيد_داتاكلاس_موديل_فاليدات": "spectree.dataclass_model.AdapterBackedDataclass.model_validate",
    "سبيكتري_داتاكلاس_موديل_فاليدات_ورل": "spectree.dataclass_model.validate_url",
    "سبيكتري_داتاكلاس_موديل_قاموس_استثناء_لاشيء_قيمة": "spectree.dataclass_model.dict_exclude_none_value",
    "سبيكتري_داتاكلاس_موديل_نورماليز_مفتاح": "spectree.dataclass_model.normalize_key",
    "سبيكتري_ريسبونس_ريسبونس": "spectree.response.Response",
    "سبيكتري_ريسبونس_ريسبونس_أضف_موديل": "spectree.response.Response.add_model",
    "سبيكتري_ريسبونس_ريسبونس_بيند_موديل_ادابتير": "spectree.response.Response.bind_model_adapter",
    "سبيكتري_ريسبونس_ريسبونس_جد_موديل": "spectree.response.Response.find_model",
    "سبيكتري_ريسبونس_ريسبونس_جلب_كود_ديسكريبتيون": "spectree.response.Response.get_code_description",
    "سبيكتري_ريسبونس_ريسبونس_جينيرات_سبيك": "spectree.response.Response.generate_spec",
    "سبيكتري_ريسبونس_ريسبونس_يملك_موديل": "spectree.response.Response.has_model",
    "سبيكتري_سبيك_سبيك_تري": "spectree.spec.SpecTree",
    "سبيكتري_سبيك_سبيك_تري_بيباس": "spectree.spec.SpecTree.bypass",
    "سبيكتري_سبيك_سبيك_تري_جلب_فونكتيون_ميتاداتا": "spectree.spec.SpecTree.get_function_metadata",
    "سبيكتري_سبيك_سبيك_تري_ريجيستير": "spectree.spec.SpecTree.register",
    "سبيكتري_سبيك_سبيك_تري_فاليدات": "spectree.spec.SpecTree.validate",
    "سبيكتري_موديل_ادابتير_بروتوكول_موديل_ادابتير": "spectree.model_adapter.protocol.ModelAdapter",
    "سبيكتري_موديل_ادابتير_بروتوكول_موديل_ادابتير_جسون_ستشيما": "spectree.model_adapter.protocol.ModelAdapter.json_schema",
    "سبيكتري_موديل_ادابتير_بروتوكول_موديل_ادابتير_فاليدات_جسون": "spectree.model_adapter.protocol.ModelAdapter.validate_json",
    "سبيكتري_موديل_ادابتير_بروتوكول_موديل_ادابتير_فاليدات_وبج": "spectree.model_adapter.protocol.ModelAdapter.validate_obj",
    "سبيكتري_موديل_ادابتير_بروتوكول_موديل_ادابتير_فاليداتيون_يرورس": "spectree.model_adapter.protocol.ModelAdapter.validation_errors",
    "سبيكتري_موديل_ادابتير_بروتوكول_موديل_ادابتير_فرّغ_جسون": "spectree.model_adapter.protocol.ModelAdapter.dump_json",
    "سبيكتري_موديل_ادابتير_بروتوكول_موديل_ادابتير_ماك_روت_موديل": "spectree.model_adapter.protocol.ModelAdapter.make_root_model",
    "سبيكتري_موديل_ادابتير_بروتوكول_موديل_ادابتير_ماك_قائمة_موديل": "spectree.model_adapter.protocol.ModelAdapter.make_list_model",
    "سبيكتري_موديل_ادابتير_بروتوكول_موديل_ادابتير_هل_بارتيال_موديل_ينستانك": "spectree.model_adapter.protocol.ModelAdapter.is_partial_model_instance",
    "سبيكتري_موديل_ادابتير_بروتوكول_موديل_ادابتير_هل_موديل_نوع": "spectree.model_adapter.protocol.ModelAdapter.is_model_type",
    "سبيكتري_موديل_ادابتير_بروتوكول_موديل_ادابتير_هل_موديل_ينستانك": "spectree.model_adapter.protocol.ModelAdapter.is_model_instance",
    "سبيكتري_موديل_ادابتير_بيدانتيك_ادابتير_أساس_ملف": "spectree.model_adapter.pydantic_adapter.BaseFile",
    "سبيكتري_موديل_ادابتير_بيدانتيك_ادابتير_أساس_ملف_فاليدات": "spectree.model_adapter.pydantic_adapter.BaseFile.validate",
    "سبيكتري_موديل_ادابتير_بيدانتيك_ادابتير_بيدانتيك_موديل_ادابتير": "spectree.model_adapter.pydantic_adapter.PydanticModelAdapter",
    "سبيكتري_موديل_ادابتير_بيدانتيك_ادابتير_بيدانتيك_موديل_ادابتير_جسون_ستشيما": "spectree.model_adapter.pydantic_adapter.PydanticModelAdapter.json_schema",
    "سبيكتري_موديل_ادابتير_بيدانتيك_ادابتير_بيدانتيك_موديل_ادابتير_فاليدات_جسون": "spectree.model_adapter.pydantic_adapter.PydanticModelAdapter.validate_json",
    "سبيكتري_موديل_ادابتير_بيدانتيك_ادابتير_بيدانتيك_موديل_ادابتير_فاليدات_وبج": "spectree.model_adapter.pydantic_adapter.PydanticModelAdapter.validate_obj",
    "سبيكتري_موديل_ادابتير_بيدانتيك_ادابتير_بيدانتيك_موديل_ادابتير_فاليداتيون_يرورس": "spectree.model_adapter.pydantic_adapter.PydanticModelAdapter.validation_errors",
    "سبيكتري_موديل_ادابتير_بيدانتيك_ادابتير_بيدانتيك_موديل_ادابتير_فرّغ_جسون": "spectree.model_adapter.pydantic_adapter.PydanticModelAdapter.dump_json",
    "سبيكتري_موديل_ادابتير_بيدانتيك_ادابتير_بيدانتيك_موديل_ادابتير_ماك_روت_موديل": "spectree.model_adapter.pydantic_adapter.PydanticModelAdapter.make_root_model",
    "سبيكتري_موديل_ادابتير_بيدانتيك_ادابتير_بيدانتيك_موديل_ادابتير_ماك_قائمة_موديل": "spectree.model_adapter.pydantic_adapter.PydanticModelAdapter.make_list_model",
    "سبيكتري_موديل_ادابتير_بيدانتيك_ادابتير_بيدانتيك_موديل_ادابتير_هل_بارتيال_موديل_ينستانك": "spectree.model_adapter.pydantic_adapter.PydanticModelAdapter.is_partial_model_instance",
    "سبيكتري_موديل_ادابتير_بيدانتيك_ادابتير_بيدانتيك_موديل_ادابتير_هل_موديل_نوع": "spectree.model_adapter.pydantic_adapter.PydanticModelAdapter.is_model_type",
    "سبيكتري_موديل_ادابتير_بيدانتيك_ادابتير_بيدانتيك_موديل_ادابتير_هل_موديل_ينستانك": "spectree.model_adapter.pydantic_adapter.PydanticModelAdapter.is_model_instance",
    "سبيكتري_موديل_ادابتير_بيدانتيك_ادابتير_روت_موديل_تسلسل_فاليداتيون_خطأ_يليمينت": "spectree.model_adapter.pydantic_adapter.RootModel[Sequence[ValidationErrorElement]]",
    "سبيكتري_موديل_ادابتير_بيدانتيك_ادابتير_فاليداتيون_خطأ_نوع": "spectree.model_adapter.pydantic_adapter.ValidationErrorType",
    "سبيكتري_موديل_ادابتير_مسجسبيك_ادابتير_مسجسبيك_موديل_ادابتير": "spectree.model_adapter.msgspec_adapter.MsgspecModelAdapter",
    "سبيكتري_موديل_ادابتير_مسجسبيك_ادابتير_مسجسبيك_موديل_ادابتير_جسون_ستشيما": "spectree.model_adapter.msgspec_adapter.MsgspecModelAdapter.json_schema",
    "سبيكتري_موديل_ادابتير_مسجسبيك_ادابتير_مسجسبيك_موديل_ادابتير_فاليدات_جسون": "spectree.model_adapter.msgspec_adapter.MsgspecModelAdapter.validate_json",
    "سبيكتري_موديل_ادابتير_مسجسبيك_ادابتير_مسجسبيك_موديل_ادابتير_فاليدات_وبج": "spectree.model_adapter.msgspec_adapter.MsgspecModelAdapter.validate_obj",
    "سبيكتري_موديل_ادابتير_مسجسبيك_ادابتير_مسجسبيك_موديل_ادابتير_فاليداتيون_يرورس": "spectree.model_adapter.msgspec_adapter.MsgspecModelAdapter.validation_errors",
    "سبيكتري_موديل_ادابتير_مسجسبيك_ادابتير_مسجسبيك_موديل_ادابتير_فرّغ_جسون": "spectree.model_adapter.msgspec_adapter.MsgspecModelAdapter.dump_json",
    "سبيكتري_موديل_ادابتير_مسجسبيك_ادابتير_مسجسبيك_موديل_ادابتير_ماك_روت_موديل": "spectree.model_adapter.msgspec_adapter.MsgspecModelAdapter.make_root_model",
    "سبيكتري_موديل_ادابتير_مسجسبيك_ادابتير_مسجسبيك_موديل_ادابتير_ماك_قائمة_موديل": "spectree.model_adapter.msgspec_adapter.MsgspecModelAdapter.make_list_model",
    "سبيكتري_موديل_ادابتير_مسجسبيك_ادابتير_مسجسبيك_موديل_ادابتير_هل_بارتيال_موديل_ينستانك": "spectree.model_adapter.msgspec_adapter.MsgspecModelAdapter.is_partial_model_instance",
    "سبيكتري_موديل_ادابتير_مسجسبيك_ادابتير_مسجسبيك_موديل_ادابتير_هل_موديل_نوع": "spectree.model_adapter.msgspec_adapter.MsgspecModelAdapter.is_model_type",
    "سبيكتري_موديل_ادابتير_مسجسبيك_ادابتير_مسجسبيك_موديل_ادابتير_هل_موديل_ينستانك": "spectree.model_adapter.msgspec_adapter.MsgspecModelAdapter.is_model_instance",
    "سبيكتري_موديلس_تاج": "spectree.models.Tag",
    "سبيكتري_موديلس_سيرفير": "spectree.models.Server",
    "سبيكتري_موديلس_سيكور_نوع": "spectree.models.SecureType",
    "سبيكتري_موديلس_سيكوريتي_ستشيم": "spectree.models.SecurityScheme",
    "سبيكتري_موديلس_سيكوريتي_ستشيم_بيانات": "spectree.models.SecuritySchemeData",
    "سبيكتري_موديلس_فاليداتيون_خطأ_يليمينت": "spectree.models.ValidationErrorElement",
    "سبيكتري_موديلس_يكستيرنال_دوكس": "spectree.models.ExternalDocs",
    "سبيكتري_موديلس_ين_نوع": "spectree.models.InType",
    "سبيكتري_ميتاداتا_تكرار_ورابيد_فونكتيونس": "spectree.metadata.iter_wrapped_functions",
    "سبيكتري_ميتاداتا_ريجيستير_فاليداتيد_فونكتيون": "spectree.metadata.register_validated_function",
    "سبيكتري_ميتاداتا_فونكتيون_مزخرف": "spectree.metadata.FunctionDecorator",
    "سبيكتري_ميتاداتا_فونكتيون_مزخرف_بارس_بارامس": "spectree.metadata.FunctionDecorator.parse_params",
    "سبيكتري_ميتاداتا_فونكتيون_مزخرف_بارس_ريسب": "spectree.metadata.FunctionDecorator.parse_resp",
    "سبيكتري_ميتاداتا_فونكتيون_مزخرف_بارس_ريكويست": "spectree.metadata.FunctionDecorator.parse_request",
    "سبيكتري_ميتاداتا_فونكتيون_مزخرف_يملك_موديل": "spectree.metadata.FunctionDecorator.has_model",
    "سبيكتري_ميتاداتا_هل_فاليداتيد_فونكتيون": "spectree.metadata.is_validated_function",
    "سبيكتري_وتيلس_افتراضي_بعد_هاندلير": "spectree.utils.default_after_handler",
    "سبيكتري_وتيلس_افتراضي_قبل_هاندلير": "spectree.utils.default_before_handler",
    "سبيكتري_وتيلس_بارس_اسم": "spectree.utils.parse_name",
    "سبيكتري_وتيلس_بارس_بارامس": "spectree.utils.parse_params",
    "سبيكتري_وتيلس_بارس_ريسب": "spectree.utils.parse_resp",
    "سبيكتري_وتيلس_بارس_ريكويست": "spectree.utils.parse_request",
    "سبيكتري_وتيلس_بارس_كود": "spectree.utils.parse_code",
    "سبيكتري_وتيلس_بارس_كومينتس": "spectree.utils.parse_comments",
    "سبيكتري_وتيلس_جسون_كومباتيبل_ديبكوبي": "spectree.utils.json_compatible_deepcopy",
    "سبيكتري_وتيلس_جلب_ريكويست_موديل_هينتس": "spectree.utils.get_request_model_hints",
    "سبيكتري_وتيلس_جلب_سيكوريتي": "spectree.utils.get_security",
    "سبيكتري_وتيلس_جلب_موديل_مفتاح": "spectree.utils.get_model_key",
    "سبيكتري_وتيلس_جلب_مولتيديكت_عناصر": "spectree.utils.get_multidict_items",
    "سبيكتري_وتيلس_جلب_مولتيديكت_عناصر_ستارليت": "spectree.utils.get_multidict_items_starlette",
    "سبيكتري_وتيلس_جلب_نيستيد_مفتاح": "spectree.utils.get_nested_key",
    "سبيكتري_وتيلس_هاش_مودول_مسار": "spectree.utils.hash_module_path",
    "سبيكتري_وتيلس_هل_قائمة_عنصر": "spectree.utils.is_list_item",
    "سبيكتري_وتيلس_يملك_موديل": "spectree.utils.has_model",
    "سبيكتري_يرورس_سبيك_تري_استثناء": "spectree.errors.SpecTreeException",
    "سبيكتري_يرورس_سبيك_تري_دوبليكات_فيلد": "spectree.errors.SpecTreeDuplicateField",
    "سبيكتري_يرورس_سبيك_تري_فاليداتيون_خطأ": "spectree.errors.SpecTreeValidationError",
}

SPECTREE_CONSTS = {
    "سبيكتري_بلوجينس_أساس_TYPE_تشيكينج": "spectree.plugins.base.TYPE_CHECKING",
    "سبيكتري_بلوجينس_أساس_أساس_بلوجين_ASYNC": "spectree.plugins.base.BasePlugin.ASYNC",
    "سبيكتري_بلوجينس_ستارليت_بلوجين_ستارليت_بلوجين_ASYNC": "spectree.plugins.starlette_plugin.StarlettePlugin.ASYNC",
    "سبيكتري_بلوجينس_كوارت_بلوجين_كوارت_بلوجين_ASYNC": "spectree.plugins.quart_plugin.QuartPlugin.ASYNC",
    "سبيكتري_موديلس_سيكور_نوع_API_KEY": "spectree.models.SecureType.API_KEY",
    "سبيكتري_موديلس_سيكور_نوع_HTTP": "spectree.models.SecureType.HTTP",
    "سبيكتري_موديلس_سيكور_نوع_OAUTH_TWO": "spectree.models.SecureType.OAUTH_TWO",
    "سبيكتري_موديلس_سيكور_نوع_OPEN_ID_كونيكت": "spectree.models.SecureType.OPEN_ID_CONNECT",
    "سبيكتري_موديلس_ين_نوع_QUERY": "spectree.models.InType.QUERY",
    "سبيكتري_موديلس_ين_نوع_كوكي": "spectree.models.InType.COOKIE",
    "سبيكتري_موديلس_ين_نوع_هيدير": "spectree.models.InType.HEADER",
}

IMPORT_MODULES = ['spectree', 'spectree.config', 'spectree.dataclass_model', 'spectree.errors', 'spectree.metadata', 'spectree.model_adapter.msgspec_adapter', 'spectree.model_adapter.protocol', 'spectree.model_adapter.pydantic_adapter', 'spectree.models', 'spectree.plugins', 'spectree.plugins.base', 'spectree.plugins.flask_plugin', 'spectree.plugins.quart_plugin', 'spectree.plugins.starlette_plugin', 'spectree.plugins.werkzeug_utils', 'spectree.response', 'spectree.spec', 'spectree.utils']
IMPORT_CHECK = r"(?<![\w.])(?:spectree)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

SPECTREE_HELP = [
    "# spectree - مكتبة spectree للغة APL",
]

_SPECTREE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _spectree_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in SPECTREE_CONSTS:
        return SPECTREE_CONSTS[word]
    if word in SPECTREE_FUNCS:
        return SPECTREE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def SPECTREE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _SPECTREE_TOKEN.sub(_spectree_replace, text)
