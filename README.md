# مكتبة spectree للغة APL

مكتبة spectree للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `spectree`.

## التثبيت

```
عمار مكتبة تحميل spectree
```

أو من داخل مشروعك:

```apl
استورد spectree
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `spectree`، فلازم تكون متسطبة:

```
pip install spectree
```

## الكلمات اللي بتضيفها

**160 عنصراً عربياً** (الدوال: 149، الثوابت: 11).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `سبيكتري_إعداد_كونتاكت` | `spectree.config.Contact` | دالة |
| `سبيكتري_إعداد_كونفيجوراتيون` | `spectree.config.Configuration` | دالة |
| `سبيكتري_إعداد_كونفيجوراتيون_سواجير_وث_2_إعداد` | `spectree.config.Configuration.swagger_oauth2_config` | دالة |
| `سبيكتري_إعداد_كونفيجوراتيون_وبينابي_معلومات` | `spectree.config.Configuration.openapi_info` | دالة |
| `سبيكتري_إعداد_ليسينس` | `spectree.config.License` | دالة |
| `سبيكتري_إعداد_نمط_ينوم` | `spectree.config.ModeEnum` | دالة |
| `سبيكتري_بلوجينس_أساس_أساس_بلوجين` | `spectree.plugins.base.BasePlugin` | دالة |
| `سبيكتري_بلوجينس_أساس_أساس_بلوجين_بارس_فونك` | `spectree.plugins.base.BasePlugin.parse_func` | دالة |
| `سبيكتري_بلوجينس_أساس_أساس_بلوجين_بارس_مسار` | `spectree.plugins.base.BasePlugin.parse_path` | دالة |
| `سبيكتري_بلوجينس_أساس_أساس_بلوجين_بيباس` | `spectree.plugins.base.BasePlugin.bypass` | دالة |
| `سبيكتري_بلوجينس_أساس_أساس_بلوجين_جد_راوتيس` | `spectree.plugins.base.BasePlugin.find_routes` | دالة |
| `سبيكتري_بلوجينس_أساس_أساس_بلوجين_جلب_فونك_وبيراتيون_يد` | `spectree.plugins.base.BasePlugin.get_func_operation_id` | دالة |
| `سبيكتري_بلوجينس_أساس_أساس_بلوجين_ريجيستير_راوت` | `spectree.plugins.base.BasePlugin.register_route` | دالة |
| `سبيكتري_بلوجينس_أساس_أساس_بلوجين_فاليدات` | `spectree.plugins.base.BasePlugin.validate` | دالة |
| `سبيكتري_بلوجينس_أساس_راو_ريسبونس_بيلود` | `spectree.plugins.base.RawResponsePayload` | دالة |
| `سبيكتري_بلوجينس_أساس_ريسبونس_فاليداتيون_نتيجة` | `spectree.plugins.base.ResponseValidationResult` | دالة |
| `سبيكتري_بلوجينس_أساس_فاليدات_ريسبونس` | `spectree.plugins.base.validate_response` | دالة |
| `سبيكتري_بلوجينس_أساس_كونتيكست` | `spectree.plugins.base.Context` | دالة |
| `سبيكتري_بلوجينس_بلوجين` | `spectree.plugins.Plugin` | دالة |
| `سبيكتري_بلوجينس_ستارليت_بلوجين_راوت` | `spectree.plugins.starlette_plugin.Route` | دالة |
| `سبيكتري_بلوجينس_ستارليت_بلوجين_سبيك_تري_ستارليت_ريسبونس` | `spectree.plugins.starlette_plugin.SpecTreeStarletteResponse` | دالة |
| `سبيكتري_بلوجينس_ستارليت_بلوجين_سبيك_تري_ستارليت_ريسبونس_ريندير` | `spectree.plugins.starlette_plugin.SpecTreeStarletteResponse.render` | دالة |
| `سبيكتري_بلوجينس_ستارليت_بلوجين_ستارليت_بلوجين` | `spectree.plugins.starlette_plugin.StarlettePlugin` | دالة |
| `سبيكتري_بلوجينس_ستارليت_بلوجين_ستارليت_بلوجين_بارس_فونك` | `spectree.plugins.starlette_plugin.StarlettePlugin.parse_func` | دالة |
| `سبيكتري_بلوجينس_ستارليت_بلوجين_ستارليت_بلوجين_بارس_مسار` | `spectree.plugins.starlette_plugin.StarlettePlugin.parse_path` | دالة |
| `سبيكتري_بلوجينس_ستارليت_بلوجين_ستارليت_بلوجين_بيباس` | `spectree.plugins.starlette_plugin.StarlettePlugin.bypass` | دالة |
| `سبيكتري_بلوجينس_ستارليت_بلوجين_ستارليت_بلوجين_جد_راوتيس` | `spectree.plugins.starlette_plugin.StarlettePlugin.find_routes` | دالة |
| `سبيكتري_بلوجينس_ستارليت_بلوجين_ستارليت_بلوجين_ريجيستير_راوت` | `spectree.plugins.starlette_plugin.StarlettePlugin.register_route` | دالة |
| `سبيكتري_بلوجينس_ستارليت_بلوجين_ستارليت_بلوجين_ريكويست_فاليداتيون` | `spectree.plugins.starlette_plugin.StarlettePlugin.request_validation` | دالة |
| `سبيكتري_بلوجينس_ستارليت_بلوجين_ستارليت_بلوجين_فاليدات` | `spectree.plugins.starlette_plugin.StarlettePlugin.validate` | دالة |
| `سبيكتري_بلوجينس_فلاسك_بلوجين_فلاسك_بلوجين` | `spectree.plugins.flask_plugin.FlaskPlugin` | دالة |
| `سبيكتري_بلوجينس_فلاسك_بلوجين_فلاسك_بلوجين_جلب_كورينت_اب` | `spectree.plugins.flask_plugin.FlaskPlugin.get_current_app` | دالة |
| `سبيكتري_بلوجينس_فلاسك_بلوجين_فلاسك_بلوجين_ريكويست_فاليداتيون` | `spectree.plugins.flask_plugin.FlaskPlugin.request_validation` | دالة |
| `سبيكتري_بلوجينس_فلاسك_بلوجين_فلاسك_بلوجين_فاليدات` | `spectree.plugins.flask_plugin.FlaskPlugin.validate` | دالة |
| `سبيكتري_بلوجينس_فلاسك_بلوجين_فلاسك_بلوجين_فاليدات_ريسبونس` | `spectree.plugins.flask_plugin.FlaskPlugin.validate_response` | دالة |
| `سبيكتري_بلوجينس_فلاسك_بلوجين_فلاسك_بلوجين_هل_اب_ريسبونس` | `spectree.plugins.flask_plugin.FlaskPlugin.is_app_response` | دالة |
| `سبيكتري_بلوجينس_فلاسك_بلوجين_فلاسك_بلوجين_هل_بلويبرينت` | `spectree.plugins.flask_plugin.FlaskPlugin.is_blueprint` | دالة |
| `سبيكتري_بلوجينس_كوارت_بلوجين_كوارت_بلوجين` | `spectree.plugins.quart_plugin.QuartPlugin` | دالة |
| `سبيكتري_بلوجينس_كوارت_بلوجين_كوارت_بلوجين_جلب_كورينت_اب` | `spectree.plugins.quart_plugin.QuartPlugin.get_current_app` | دالة |
| `سبيكتري_بلوجينس_كوارت_بلوجين_كوارت_بلوجين_ريكويست_فاليداتيون` | `spectree.plugins.quart_plugin.QuartPlugin.request_validation` | دالة |
| `سبيكتري_بلوجينس_كوارت_بلوجين_كوارت_بلوجين_فاليدات` | `spectree.plugins.quart_plugin.QuartPlugin.validate` | دالة |
| `سبيكتري_بلوجينس_كوارت_بلوجين_كوارت_بلوجين_فاليدات_ريسبونس` | `spectree.plugins.quart_plugin.QuartPlugin.validate_response` | دالة |
| `سبيكتري_بلوجينس_كوارت_بلوجين_كوارت_بلوجين_هل_اب_ريسبونس` | `spectree.plugins.quart_plugin.QuartPlugin.is_app_response` | دالة |
| `سبيكتري_بلوجينس_كوارت_بلوجين_كوارت_بلوجين_هل_بلويبرينت` | `spectree.plugins.quart_plugin.QuartPlugin.is_blueprint` | دالة |
| `سبيكتري_بلوجينس_ويركزيوج_وتيلس_فلاسك_ريسبونس_ونباك` | `spectree.plugins.werkzeug_utils.flask_response_unpack` | دالة |
| `سبيكتري_بلوجينس_ويركزيوج_وتيلس_ويركزيوج_بارس_رول` | `spectree.plugins.werkzeug_utils.werkzeug_parse_rule` | دالة |
| `سبيكتري_بلوجينس_ويركزيوج_وتيلس_ويركزيوج_بلوجين` | `spectree.plugins.werkzeug_utils.WerkzeugPlugin` | دالة |
| `سبيكتري_بلوجينس_ويركزيوج_وتيلس_ويركزيوج_بلوجين_بارس_فونك` | `spectree.plugins.werkzeug_utils.WerkzeugPlugin.parse_func` | دالة |
| `سبيكتري_بلوجينس_ويركزيوج_وتيلس_ويركزيوج_بلوجين_بارس_مسار` | `spectree.plugins.werkzeug_utils.WerkzeugPlugin.parse_path` | دالة |
| `سبيكتري_بلوجينس_ويركزيوج_وتيلس_ويركزيوج_بلوجين_بيباس` | `spectree.plugins.werkzeug_utils.WerkzeugPlugin.bypass` | دالة |
| `سبيكتري_بلوجينس_ويركزيوج_وتيلس_ويركزيوج_بلوجين_جد_راوتيس` | `spectree.plugins.werkzeug_utils.WerkzeugPlugin.find_routes` | دالة |
| `سبيكتري_بلوجينس_ويركزيوج_وتيلس_ويركزيوج_بلوجين_جلب_كورينت_اب` | `spectree.plugins.werkzeug_utils.WerkzeugPlugin.get_current_app` | دالة |
| `سبيكتري_بلوجينس_ويركزيوج_وتيلس_ويركزيوج_بلوجين_ريجيستير_راوت` | `spectree.plugins.werkzeug_utils.WerkzeugPlugin.register_route` | دالة |
| `سبيكتري_بلوجينس_ويركزيوج_وتيلس_ويركزيوج_بلوجين_فيل_فورم` | `spectree.plugins.werkzeug_utils.WerkzeugPlugin.fill_form` | دالة |
| `سبيكتري_بلوجينس_ويركزيوج_وتيلس_ويركزيوج_بلوجين_ماك_ريسبونس_ويث_اديتيون` | `spectree.plugins.werkzeug_utils.WerkzeugPlugin.make_response_with_addition` | دالة |
| `سبيكتري_بلوجينس_ويركزيوج_وتيلس_ويركزيوج_بلوجين_هل_اب_ريسبونس` | `spectree.plugins.werkzeug_utils.WerkzeugPlugin.is_app_response` | دالة |
| `سبيكتري_بلوجينس_ويركزيوج_وتيلس_ويركزيوج_بلوجين_هل_بلويبرينت` | `spectree.plugins.werkzeug_utils.WerkzeugPlugin.is_blueprint` | دالة |
| `سبيكتري_داتاكلاس_موديل_ادابتير_باكيد_داتاكلاس` | `spectree.dataclass_model.AdapterBackedDataclass` | دالة |
| `سبيكتري_داتاكلاس_موديل_ادابتير_باكيد_داتاكلاس_إلى_قاموس` | `spectree.dataclass_model.AdapterBackedDataclass.to_dict` | دالة |
| `سبيكتري_داتاكلاس_موديل_ادابتير_باكيد_داتاكلاس_موديل_فاليدات` | `spectree.dataclass_model.AdapterBackedDataclass.model_validate` | دالة |
| `سبيكتري_داتاكلاس_موديل_فاليدات_ورل` | `spectree.dataclass_model.validate_url` | دالة |
| `سبيكتري_داتاكلاس_موديل_قاموس_استثناء_لاشيء_قيمة` | `spectree.dataclass_model.dict_exclude_none_value` | دالة |
| `سبيكتري_داتاكلاس_موديل_نورماليز_مفتاح` | `spectree.dataclass_model.normalize_key` | دالة |
| `سبيكتري_ريسبونس_ريسبونس` | `spectree.response.Response` | دالة |
| `سبيكتري_ريسبونس_ريسبونس_أضف_موديل` | `spectree.response.Response.add_model` | دالة |
| `سبيكتري_ريسبونس_ريسبونس_بيند_موديل_ادابتير` | `spectree.response.Response.bind_model_adapter` | دالة |
| `سبيكتري_ريسبونس_ريسبونس_جد_موديل` | `spectree.response.Response.find_model` | دالة |
| `سبيكتري_ريسبونس_ريسبونس_جلب_كود_ديسكريبتيون` | `spectree.response.Response.get_code_description` | دالة |
| `سبيكتري_ريسبونس_ريسبونس_جينيرات_سبيك` | `spectree.response.Response.generate_spec` | دالة |
| `سبيكتري_ريسبونس_ريسبونس_يملك_موديل` | `spectree.response.Response.has_model` | دالة |
| `سبيكتري_سبيك_سبيك_تري` | `spectree.spec.SpecTree` | دالة |
| `سبيكتري_سبيك_سبيك_تري_بيباس` | `spectree.spec.SpecTree.bypass` | دالة |
| `سبيكتري_سبيك_سبيك_تري_جلب_فونكتيون_ميتاداتا` | `spectree.spec.SpecTree.get_function_metadata` | دالة |
| `سبيكتري_سبيك_سبيك_تري_ريجيستير` | `spectree.spec.SpecTree.register` | دالة |
| `سبيكتري_سبيك_سبيك_تري_فاليدات` | `spectree.spec.SpecTree.validate` | دالة |
| `سبيكتري_موديل_ادابتير_بروتوكول_موديل_ادابتير` | `spectree.model_adapter.protocol.ModelAdapter` | دالة |
| `سبيكتري_موديل_ادابتير_بروتوكول_موديل_ادابتير_جسون_ستشيما` | `spectree.model_adapter.protocol.ModelAdapter.json_schema` | دالة |
| `سبيكتري_موديل_ادابتير_بروتوكول_موديل_ادابتير_فاليدات_جسون` | `spectree.model_adapter.protocol.ModelAdapter.validate_json` | دالة |
| `سبيكتري_موديل_ادابتير_بروتوكول_موديل_ادابتير_فاليدات_وبج` | `spectree.model_adapter.protocol.ModelAdapter.validate_obj` | دالة |
| `سبيكتري_موديل_ادابتير_بروتوكول_موديل_ادابتير_فاليداتيون_يرورس` | `spectree.model_adapter.protocol.ModelAdapter.validation_errors` | دالة |
| `سبيكتري_موديل_ادابتير_بروتوكول_موديل_ادابتير_فرّغ_جسون` | `spectree.model_adapter.protocol.ModelAdapter.dump_json` | دالة |
| `سبيكتري_موديل_ادابتير_بروتوكول_موديل_ادابتير_ماك_روت_موديل` | `spectree.model_adapter.protocol.ModelAdapter.make_root_model` | دالة |
| `سبيكتري_موديل_ادابتير_بروتوكول_موديل_ادابتير_ماك_قائمة_موديل` | `spectree.model_adapter.protocol.ModelAdapter.make_list_model` | دالة |
| `سبيكتري_موديل_ادابتير_بروتوكول_موديل_ادابتير_هل_بارتيال_موديل_ينستانك` | `spectree.model_adapter.protocol.ModelAdapter.is_partial_model_instance` | دالة |
| `سبيكتري_موديل_ادابتير_بروتوكول_موديل_ادابتير_هل_موديل_نوع` | `spectree.model_adapter.protocol.ModelAdapter.is_model_type` | دالة |
| `سبيكتري_موديل_ادابتير_بروتوكول_موديل_ادابتير_هل_موديل_ينستانك` | `spectree.model_adapter.protocol.ModelAdapter.is_model_instance` | دالة |
| `سبيكتري_موديل_ادابتير_بيدانتيك_ادابتير_أساس_ملف` | `spectree.model_adapter.pydantic_adapter.BaseFile` | دالة |
| `سبيكتري_موديل_ادابتير_بيدانتيك_ادابتير_أساس_ملف_فاليدات` | `spectree.model_adapter.pydantic_adapter.BaseFile.validate` | دالة |
| `سبيكتري_موديل_ادابتير_بيدانتيك_ادابتير_بيدانتيك_موديل_ادابتير` | `spectree.model_adapter.pydantic_adapter.PydanticModelAdapter` | دالة |
| `سبيكتري_موديل_ادابتير_بيدانتيك_ادابتير_بيدانتيك_موديل_ادابتير_جسون_ستشيما` | `spectree.model_adapter.pydantic_adapter.PydanticModelAdapter.json_schema` | دالة |
| `سبيكتري_موديل_ادابتير_بيدانتيك_ادابتير_بيدانتيك_موديل_ادابتير_فاليدات_جسون` | `spectree.model_adapter.pydantic_adapter.PydanticModelAdapter.validate_json` | دالة |
| `سبيكتري_موديل_ادابتير_بيدانتيك_ادابتير_بيدانتيك_موديل_ادابتير_فاليدات_وبج` | `spectree.model_adapter.pydantic_adapter.PydanticModelAdapter.validate_obj` | دالة |
| `سبيكتري_موديل_ادابتير_بيدانتيك_ادابتير_بيدانتيك_موديل_ادابتير_فاليداتيون_يرورس` | `spectree.model_adapter.pydantic_adapter.PydanticModelAdapter.validation_errors` | دالة |
| `سبيكتري_موديل_ادابتير_بيدانتيك_ادابتير_بيدانتيك_موديل_ادابتير_فرّغ_جسون` | `spectree.model_adapter.pydantic_adapter.PydanticModelAdapter.dump_json` | دالة |
| `سبيكتري_موديل_ادابتير_بيدانتيك_ادابتير_بيدانتيك_موديل_ادابتير_ماك_روت_موديل` | `spectree.model_adapter.pydantic_adapter.PydanticModelAdapter.make_root_model` | دالة |
| `سبيكتري_موديل_ادابتير_بيدانتيك_ادابتير_بيدانتيك_موديل_ادابتير_ماك_قائمة_موديل` | `spectree.model_adapter.pydantic_adapter.PydanticModelAdapter.make_list_model` | دالة |
| `سبيكتري_موديل_ادابتير_بيدانتيك_ادابتير_بيدانتيك_موديل_ادابتير_هل_بارتيال_موديل_ينستانك` | `spectree.model_adapter.pydantic_adapter.PydanticModelAdapter.is_partial_model_instance` | دالة |
| `سبيكتري_موديل_ادابتير_بيدانتيك_ادابتير_بيدانتيك_موديل_ادابتير_هل_موديل_نوع` | `spectree.model_adapter.pydantic_adapter.PydanticModelAdapter.is_model_type` | دالة |
| `سبيكتري_موديل_ادابتير_بيدانتيك_ادابتير_بيدانتيك_موديل_ادابتير_هل_موديل_ينستانك` | `spectree.model_adapter.pydantic_adapter.PydanticModelAdapter.is_model_instance` | دالة |
| `سبيكتري_موديل_ادابتير_بيدانتيك_ادابتير_روت_موديل_تسلسل_فاليداتيون_خطأ_يليمينت` | `spectree.model_adapter.pydantic_adapter.RootModel[Sequence[ValidationErrorElement]]` | دالة |
| `سبيكتري_موديل_ادابتير_بيدانتيك_ادابتير_فاليداتيون_خطأ_نوع` | `spectree.model_adapter.pydantic_adapter.ValidationErrorType` | دالة |
| `سبيكتري_موديل_ادابتير_مسجسبيك_ادابتير_مسجسبيك_موديل_ادابتير` | `spectree.model_adapter.msgspec_adapter.MsgspecModelAdapter` | دالة |
| `سبيكتري_موديل_ادابتير_مسجسبيك_ادابتير_مسجسبيك_موديل_ادابتير_جسون_ستشيما` | `spectree.model_adapter.msgspec_adapter.MsgspecModelAdapter.json_schema` | دالة |
| `سبيكتري_موديل_ادابتير_مسجسبيك_ادابتير_مسجسبيك_موديل_ادابتير_فاليدات_جسون` | `spectree.model_adapter.msgspec_adapter.MsgspecModelAdapter.validate_json` | دالة |
| `سبيكتري_موديل_ادابتير_مسجسبيك_ادابتير_مسجسبيك_موديل_ادابتير_فاليدات_وبج` | `spectree.model_adapter.msgspec_adapter.MsgspecModelAdapter.validate_obj` | دالة |
| `سبيكتري_موديل_ادابتير_مسجسبيك_ادابتير_مسجسبيك_موديل_ادابتير_فاليداتيون_يرورس` | `spectree.model_adapter.msgspec_adapter.MsgspecModelAdapter.validation_errors` | دالة |
| `سبيكتري_موديل_ادابتير_مسجسبيك_ادابتير_مسجسبيك_موديل_ادابتير_فرّغ_جسون` | `spectree.model_adapter.msgspec_adapter.MsgspecModelAdapter.dump_json` | دالة |
| `سبيكتري_موديل_ادابتير_مسجسبيك_ادابتير_مسجسبيك_موديل_ادابتير_ماك_روت_موديل` | `spectree.model_adapter.msgspec_adapter.MsgspecModelAdapter.make_root_model` | دالة |
| `سبيكتري_موديل_ادابتير_مسجسبيك_ادابتير_مسجسبيك_موديل_ادابتير_ماك_قائمة_موديل` | `spectree.model_adapter.msgspec_adapter.MsgspecModelAdapter.make_list_model` | دالة |
| `سبيكتري_موديل_ادابتير_مسجسبيك_ادابتير_مسجسبيك_موديل_ادابتير_هل_بارتيال_موديل_ينستانك` | `spectree.model_adapter.msgspec_adapter.MsgspecModelAdapter.is_partial_model_instance` | دالة |
| `سبيكتري_موديل_ادابتير_مسجسبيك_ادابتير_مسجسبيك_موديل_ادابتير_هل_موديل_نوع` | `spectree.model_adapter.msgspec_adapter.MsgspecModelAdapter.is_model_type` | دالة |
| `سبيكتري_موديل_ادابتير_مسجسبيك_ادابتير_مسجسبيك_موديل_ادابتير_هل_موديل_ينستانك` | `spectree.model_adapter.msgspec_adapter.MsgspecModelAdapter.is_model_instance` | دالة |
| `سبيكتري_موديلس_تاج` | `spectree.models.Tag` | دالة |
| `سبيكتري_موديلس_سيرفير` | `spectree.models.Server` | دالة |
| `سبيكتري_موديلس_سيكور_نوع` | `spectree.models.SecureType` | دالة |
| `سبيكتري_موديلس_سيكوريتي_ستشيم` | `spectree.models.SecurityScheme` | دالة |
| `سبيكتري_موديلس_سيكوريتي_ستشيم_بيانات` | `spectree.models.SecuritySchemeData` | دالة |
| `سبيكتري_موديلس_فاليداتيون_خطأ_يليمينت` | `spectree.models.ValidationErrorElement` | دالة |
| `سبيكتري_موديلس_يكستيرنال_دوكس` | `spectree.models.ExternalDocs` | دالة |
| `سبيكتري_موديلس_ين_نوع` | `spectree.models.InType` | دالة |
| `سبيكتري_ميتاداتا_تكرار_ورابيد_فونكتيونس` | `spectree.metadata.iter_wrapped_functions` | دالة |
| `سبيكتري_ميتاداتا_ريجيستير_فاليداتيد_فونكتيون` | `spectree.metadata.register_validated_function` | دالة |
| `سبيكتري_ميتاداتا_فونكتيون_مزخرف` | `spectree.metadata.FunctionDecorator` | دالة |
| `سبيكتري_ميتاداتا_فونكتيون_مزخرف_بارس_بارامس` | `spectree.metadata.FunctionDecorator.parse_params` | دالة |
| `سبيكتري_ميتاداتا_فونكتيون_مزخرف_بارس_ريسب` | `spectree.metadata.FunctionDecorator.parse_resp` | دالة |
| `سبيكتري_ميتاداتا_فونكتيون_مزخرف_بارس_ريكويست` | `spectree.metadata.FunctionDecorator.parse_request` | دالة |
| `سبيكتري_ميتاداتا_فونكتيون_مزخرف_يملك_موديل` | `spectree.metadata.FunctionDecorator.has_model` | دالة |
| `سبيكتري_ميتاداتا_هل_فاليداتيد_فونكتيون` | `spectree.metadata.is_validated_function` | دالة |
| `سبيكتري_وتيلس_افتراضي_بعد_هاندلير` | `spectree.utils.default_after_handler` | دالة |
| `سبيكتري_وتيلس_افتراضي_قبل_هاندلير` | `spectree.utils.default_before_handler` | دالة |
| `سبيكتري_وتيلس_بارس_اسم` | `spectree.utils.parse_name` | دالة |
| `سبيكتري_وتيلس_بارس_بارامس` | `spectree.utils.parse_params` | دالة |
| `سبيكتري_وتيلس_بارس_ريسب` | `spectree.utils.parse_resp` | دالة |
| `سبيكتري_وتيلس_بارس_ريكويست` | `spectree.utils.parse_request` | دالة |
| `سبيكتري_وتيلس_بارس_كود` | `spectree.utils.parse_code` | دالة |
| `سبيكتري_وتيلس_بارس_كومينتس` | `spectree.utils.parse_comments` | دالة |
| `سبيكتري_وتيلس_جسون_كومباتيبل_ديبكوبي` | `spectree.utils.json_compatible_deepcopy` | دالة |
| `سبيكتري_وتيلس_جلب_ريكويست_موديل_هينتس` | `spectree.utils.get_request_model_hints` | دالة |
| `سبيكتري_وتيلس_جلب_سيكوريتي` | `spectree.utils.get_security` | دالة |
| `سبيكتري_وتيلس_جلب_موديل_مفتاح` | `spectree.utils.get_model_key` | دالة |
| `سبيكتري_وتيلس_جلب_مولتيديكت_عناصر` | `spectree.utils.get_multidict_items` | دالة |
| `سبيكتري_وتيلس_جلب_مولتيديكت_عناصر_ستارليت` | `spectree.utils.get_multidict_items_starlette` | دالة |
| `سبيكتري_وتيلس_جلب_نيستيد_مفتاح` | `spectree.utils.get_nested_key` | دالة |
| `سبيكتري_وتيلس_هاش_مودول_مسار` | `spectree.utils.hash_module_path` | دالة |
| `سبيكتري_وتيلس_هل_قائمة_عنصر` | `spectree.utils.is_list_item` | دالة |
| `سبيكتري_وتيلس_يملك_موديل` | `spectree.utils.has_model` | دالة |
| `سبيكتري_يرورس_سبيك_تري_استثناء` | `spectree.errors.SpecTreeException` | دالة |
| `سبيكتري_يرورس_سبيك_تري_دوبليكات_فيلد` | `spectree.errors.SpecTreeDuplicateField` | دالة |
| `سبيكتري_يرورس_سبيك_تري_فاليداتيون_خطأ` | `spectree.errors.SpecTreeValidationError` | دالة |
| `سبيكتري_بلوجينس_أساس_TYPE_تشيكينج` | `spectree.plugins.base.TYPE_CHECKING` | ثابت |
| `سبيكتري_بلوجينس_أساس_أساس_بلوجين_ASYNC` | `spectree.plugins.base.BasePlugin.ASYNC` | ثابت |
| `سبيكتري_بلوجينس_ستارليت_بلوجين_ستارليت_بلوجين_ASYNC` | `spectree.plugins.starlette_plugin.StarlettePlugin.ASYNC` | ثابت |
| `سبيكتري_بلوجينس_كوارت_بلوجين_كوارت_بلوجين_ASYNC` | `spectree.plugins.quart_plugin.QuartPlugin.ASYNC` | ثابت |
| `سبيكتري_موديلس_سيكور_نوع_API_KEY` | `spectree.models.SecureType.API_KEY` | ثابت |
| `سبيكتري_موديلس_سيكور_نوع_HTTP` | `spectree.models.SecureType.HTTP` | ثابت |
| `سبيكتري_موديلس_سيكور_نوع_OAUTH_TWO` | `spectree.models.SecureType.OAUTH_TWO` | ثابت |
| `سبيكتري_موديلس_سيكور_نوع_OPEN_ID_كونيكت` | `spectree.models.SecureType.OPEN_ID_CONNECT` | ثابت |
| `سبيكتري_موديلس_ين_نوع_QUERY` | `spectree.models.InType.QUERY` | ثابت |
| `سبيكتري_موديلس_ين_نوع_كوكي` | `spectree.models.InType.COOKIE` | ثابت |
| `سبيكتري_موديلس_ين_نوع_هيدير` | `spectree.models.InType.HEADER` | ثابت |
