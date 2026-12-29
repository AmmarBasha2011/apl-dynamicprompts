Last updated: 2026-12-06

# مكتبة dynamicprompts للغة APL

مكتبة dynamicprompts للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `dynamicprompts`.

## التثبيت

```
عمار مكتبة تحميل dynamicprompts
```

أو من داخل مشروعك:

```apl
استورد dynamicprompts
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `dynamicprompts`، فلازم تكون متسطبة:

```
pip install dynamicprompts
```

## الكلمات اللي بتضيفها

**164 عنصراً عربياً** (الدوال: 151، الثوابت: 13).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `ديناميكبرومبتس_أنواع_إلى_نتيجة_جين` | `dynamicprompts.types.to_result_gen` | دالة |
| `ديناميكبرومبتس_أنواع_إلى_نص_جين` | `dynamicprompts.types.to_string_gen` | دالة |
| `ديناميكبرومبتس_بارسير_إعداد_بارسير_إعداد` | `dynamicprompts.parser.config.ParserConfig` | دالة |
| `ديناميكبرومبتس_بارسير_بارس_إنشاء_بارسير` | `dynamicprompts.parser.parse.create_parser` | دالة |
| `ديناميكبرومبتس_بارسير_بارس_بارس` | `dynamicprompts.parser.parse.parse` | دالة |
| `ديناميكبرومبتس_بارسير_بارس_تري_بارس` | `dynamicprompts.parser.parse.try_parse` | دالة |
| `ديناميكبرومبتس_بارسير_بارس_جلب_مخزّن_بارسير` | `dynamicprompts.parser.parse.get_cached_parser` | دالة |
| `ديناميكبرومبتس_جينجا_يكستينسيونس_برومبت_يكستينسيون` | `dynamicprompts.jinja_extensions.PromptExtension` | دالة |
| `ديناميكبرومبتس_جينجا_يكستينسيونس_برومبت_يكستينسيون_بارس` | `dynamicprompts.jinja_extensions.PromptExtension.parse` | دالة |
| `ديناميكبرومبتس_جينجا_يكستينسيونس_بيرموتاتيون` | `dynamicprompts.jinja_extensions.permutation` | دالة |
| `ديناميكبرومبتس_جينجا_يكستينسيونس_بيك_مولتيبل` | `dynamicprompts.jinja_extensions.pick_multiple` | دالة |
| `ديناميكبرومبتس_جينجا_يكستينسيونس_تشويك` | `dynamicprompts.jinja_extensions.choice` | دالة |
| `ديناميكبرومبتس_جينجا_يكستينسيونس_راندينت` | `dynamicprompts.jinja_extensions.randint` | دالة |
| `ديناميكبرومبتس_جينجا_يكستينسيونس_عشوائي_صفّي` | `dynamicprompts.jinja_extensions.random_filter` | دالة |
| `ديناميكبرومبتس_جينجا_يكستينسيونس_عشوائي_عشري` | `dynamicprompts.jinja_extensions.random_float` | دالة |
| `ديناميكبرومبتس_جينجا_يكستينسيونس_عشوائي_عينة` | `dynamicprompts.jinja_extensions.random_sample` | دالة |
| `ديناميكبرومبتس_جينجا_يكستينسيونس_فليب_كوين` | `dynamicprompts.jinja_extensions.flip_coin` | دالة |
| `ديناميكبرومبتس_جينجا_يكستينسيونس_كومبيناتوريال_عينة` | `dynamicprompts.jinja_extensions.combinatorial_sample` | دالة |
| `ديناميكبرومبتس_جينجا_يكستينسيونس_ويغتيد_تشويك` | `dynamicprompts.jinja_extensions.weighted_choice` | دالة |
| `ديناميكبرومبتس_جينجا_يكستينسيونس_ويلدكارد` | `dynamicprompts.jinja_extensions.wildcard` | دالة |
| `ديناميكبرومبتس_جينيراتورس_اتينتيونجينيراتور_اتينتيون_جينيراتور` | `dynamicprompts.generators.attentiongenerator.AttentionGenerator` | دالة |
| `ديناميكبرومبتس_جينيراتورس_اتينتيونجينيراتور_اتينتيون_جينيراتور_جينيرات` | `dynamicprompts.generators.attentiongenerator.AttentionGenerator.generate` | دالة |
| `ديناميكبرومبتس_جينيراتورس_اتينتيونجينيراتور_تشيب_تشونكير` | `dynamicprompts.generators.attentiongenerator.cheap_chunker` | دالة |
| `ديناميكبرومبتس_جينيراتورس_اتينتيونجينيراتور_جلب_سباسي_تشونكير` | `dynamicprompts.generators.attentiongenerator.get_spacy_chunker` | دالة |
| `ديناميكبرومبتس_جينيراتورس_اتينتيونجينيراتور_هل_فاليد_مقطع` | `dynamicprompts.generators.attentiongenerator.is_valid_chunk` | دالة |
| `ديناميكبرومبتس_جينيراتورس_باتشيد_كومبيناتوريال_باتشيد_كومبيناتوريال_برومبت_جينيراتور` | `dynamicprompts.generators.batched_combinatorial.BatchedCombinatorialPromptGenerator` | دالة |
| `ديناميكبرومبتس_جينيراتورس_باتشيد_كومبيناتوريال_باتشيد_كومبيناتوريال_برومبت_جينيراتور_جينيرات` | `dynamicprompts.generators.batched_combinatorial.BatchedCombinatorialPromptGenerator.generate` | دالة |
| `ديناميكبرومبتس_جينيراتورس_برومبتجينيراتور_برومبت_جينيراتور` | `dynamicprompts.generators.promptgenerator.PromptGenerator` | دالة |
| `ديناميكبرومبتس_جينيراتورس_برومبتجينيراتور_برومبت_جينيراتور_جينيرات` | `dynamicprompts.generators.promptgenerator.PromptGenerator.generate` | دالة |
| `ديناميكبرومبتس_جينيراتورس_برومبتجينيراتور_جينيراتور_استثناء` | `dynamicprompts.generators.promptgenerator.GeneratorException` | دالة |
| `ديناميكبرومبتس_جينيراتورس_جينجاجينيراتور_جينجا_جينيراتور` | `dynamicprompts.generators.jinjagenerator.JinjaGenerator` | دالة |
| `ديناميكبرومبتس_جينيراتورس_جينجاجينيراتور_جينجا_جينيراتور_جينيرات` | `dynamicprompts.generators.jinjagenerator.JinjaGenerator.generate` | دالة |
| `ديناميكبرومبتس_جينيراتورس_دوميجينيراتور_دومي_جينيراتور` | `dynamicprompts.generators.dummygenerator.DummyGenerator` | دالة |
| `ديناميكبرومبتس_جينيراتورس_دوميجينيراتور_دومي_جينيراتور_جينيرات` | `dynamicprompts.generators.dummygenerator.DummyGenerator.generate` | دالة |
| `ديناميكبرومبتس_جينيراتورس_راندومبرومبت_عشوائي_برومبت_جينيراتور` | `dynamicprompts.generators.randomprompt.RandomPromptGenerator` | دالة |
| `ديناميكبرومبتس_جينيراتورس_راندومبرومبت_عشوائي_برومبت_جينيراتور_جينيرات` | `dynamicprompts.generators.randomprompt.RandomPromptGenerator.generate` | دالة |
| `ديناميكبرومبتس_جينيراتورس_فيلينجلوكي_فيلينج_لوكي_جينيراتور` | `dynamicprompts.generators.feelinglucky.FeelingLuckyGenerator` | دالة |
| `ديناميكبرومبتس_جينيراتورس_فيلينجلوكي_فيلينج_لوكي_جينيراتور_جينيرات` | `dynamicprompts.generators.feelinglucky.FeelingLuckyGenerator.generate` | دالة |
| `ديناميكبرومبتس_جينيراتورس_فيلينجلوكي_كويري_ليكسيكا` | `dynamicprompts.generators.feelinglucky.query_lexica` | دالة |
| `ديناميكبرومبتس_جينيراتورس_كومبيناتوريال_كومبيناتوريال_برومبت_جينيراتور` | `dynamicprompts.generators.combinatorial.CombinatorialPromptGenerator` | دالة |
| `ديناميكبرومبتس_جينيراتورس_كومبيناتوريال_كومبيناتوريال_برومبت_جينيراتور_برومبت_عند` | `dynamicprompts.generators.combinatorial.CombinatorialPromptGenerator.prompt_at` | دالة |
| `ديناميكبرومبتس_جينيراتورس_كومبيناتوريال_كومبيناتوريال_برومبت_جينيراتور_جينيرات` | `dynamicprompts.generators.combinatorial.CombinatorialPromptGenerator.generate` | دالة |
| `ديناميكبرومبتس_جينيراتورس_كومبيناتوريال_كومبيناتوريال_برومبت_جينيراتور_عدد` | `dynamicprompts.generators.combinatorial.CombinatorialPromptGenerator.count` | دالة |
| `ديناميكبرومبتس_جينيراتورس_ماجيكبرومبت_كلين_وب_ماجيك_برومبت` | `dynamicprompts.generators.magicprompt.clean_up_magic_prompt` | دالة |
| `ديناميكبرومبتس_جينيراتورس_ماجيكبرومبت_ماجيك_برومبت_جينيراتور` | `dynamicprompts.generators.magicprompt.MagicPromptGenerator` | دالة |
| `ديناميكبرومبتس_جينيراتورس_ماجيكبرومبت_ماجيك_برومبت_جينيراتور_جينيرات` | `dynamicprompts.generators.magicprompt.MagicPromptGenerator.generate` | دالة |
| `ديناميكبرومبتس_جينيراتورس_ماجيكبرومبت_ماجيك_برومبت_جينيراتور_ضبط_موديل` | `dynamicprompts.generators.magicprompt.MagicPromptGenerator.set_model` | دالة |
| `ديناميكبرومبتس_سامبليرس_أساس_ريسولف_فاريابل` | `dynamicprompts.samplers.base.resolve_variable` | دالة |
| `ديناميكبرومبتس_سامبليرس_أساس_سامبلير` | `dynamicprompts.samplers.base.Sampler` | دالة |
| `ديناميكبرومبتس_سامبليرس_أساس_سامبلير_جينيراتور_فروم_كوماند` | `dynamicprompts.samplers.base.Sampler.generator_from_command` | دالة |
| `ديناميكبرومبتس_سامبليرس_دورة_جلب_ارس` | `dynamicprompts.samplers.cycle.get_arrs` | دالة |
| `ديناميكبرومبتس_سامبليرس_دورة_سيكليكال_سامبلير` | `dynamicprompts.samplers.cycle.CyclicalSampler` | دالة |
| `ديناميكبرومبتس_سامبليرس_عدد_عدد_توافيق` | `dynamicprompts.samplers.count.count_combinations` | دالة |
| `ديناميكبرومبتس_سامبليرس_عدد_كومبيناتيون_عند` | `dynamicprompts.samplers.count.combination_at` | دالة |
| `ديناميكبرومبتس_سامبليرس_عدد_ونباونديد_عدد` | `dynamicprompts.samplers.count.UnboundedCount` | دالة |
| `ديناميكبرومبتس_سامبليرس_عدد_يكساكت_عدد` | `dynamicprompts.samplers.count.ExactCount` | دالة |
| `ديناميكبرومبتس_سامبليرس_عشوائي_عشوائي_سامبلير` | `dynamicprompts.samplers.random.RandomSampler` | دالة |
| `ديناميكبرومبتس_سامبليرس_كوماند_كوليكتيون_كوماند_كوليكتيون` | `dynamicprompts.samplers.command_collection.CommandCollection` | دالة |
| `ديناميكبرومبتس_سامبليرس_كوماند_كوليكتيون_كوماند_كوليكتيون_جلب_قيمة` | `dynamicprompts.samplers.command_collection.CommandCollection.get_value` | دالة |
| `ديناميكبرومبتس_سامبليرس_كومبيناتوريال_كومبيناتوريال_سامبلير` | `dynamicprompts.samplers.combinatorial.CombinatorialSampler` | دالة |
| `ديناميكبرومبتس_سامبليرس_وتيلس_جلب_ويلدكارد_نوت_فاوند_فالباك` | `dynamicprompts.samplers.utils.get_wildcard_not_found_fallback` | دالة |
| `ديناميكبرومبتس_سامبليرس_وتيلس_سول_ويلدكارد` | `dynamicprompts.samplers.utils.sole_wildcard` | دالة |
| `ديناميكبرومبتس_سامبليرس_وتيلس_ويلدكارد_إلى_فاريانت` | `dynamicprompts.samplers.utils.wildcard_to_variant` | دالة |
| `ديناميكبرومبتس_سامبلينج_كونتيكست_سامبلينج_كونتيكست` | `dynamicprompts.sampling_context.SamplingContext` | دالة |
| `ديناميكبرومبتس_سامبلينج_كونتيكست_سامبلينج_كونتيكست_بروسيس_فاريابل_اسيجنمينت` | `dynamicprompts.sampling_context.SamplingContext.process_variable_assignment` | دالة |
| `ديناميكبرومبتس_سامبلينج_كونتيكست_سامبلينج_كونتيكست_بروسيس_فاريابل_اسيجنمينتس` | `dynamicprompts.sampling_context.SamplingContext.process_variable_assignments` | دالة |
| `ديناميكبرومبتس_سامبلينج_كونتيكست_سامبلينج_كونتيكست_جلب_سامبلير_اند_كونتيكست` | `dynamicprompts.sampling_context.SamplingContext.get_sampler_and_context` | دالة |
| `ديناميكبرومبتس_سامبلينج_كونتيكست_سامبلينج_كونتيكست_جلب_يفيكتيف_سامبلينج_ميثود` | `dynamicprompts.sampling_context.SamplingContext.get_effective_sampling_method` | دالة |
| `ديناميكبرومبتس_سامبلينج_كونتيكست_سامبلينج_كونتيكست_جينيراتور_فروم_كوماند` | `dynamicprompts.sampling_context.SamplingContext.generator_from_command` | دالة |
| `ديناميكبرومبتس_سامبلينج_كونتيكست_سامبلينج_كونتيكست_عينة_برومبتس` | `dynamicprompts.sampling_context.SamplingContext.sample_prompts` | دالة |
| `ديناميكبرومبتس_سامبلينج_كونتيكست_سامبلينج_كونتيكست_فور_سامبلينج_فاريابل` | `dynamicprompts.sampling_context.SamplingContext.for_sampling_variable` | دالة |
| `ديناميكبرومبتس_سامبلينج_كونتيكست_سامبلينج_كونتيكست_ويث_سامبلينج_ميثود` | `dynamicprompts.sampling_context.SamplingContext.with_sampling_method` | دالة |
| `ديناميكبرومبتس_سامبلينج_كونتيكست_سامبلينج_كونتيكست_ويث_فاريابليس` | `dynamicprompts.sampling_context.SamplingContext.with_variables` | دالة |
| `ديناميكبرومبتس_سامبلينج_كونتيكست_سامبلينج_كونتيكست_يلدس_ونك` | `dynamicprompts.sampling_context.SamplingContext.yields_once` | دالة |
| `ديناميكبرومبتس_سامبلينج_نتيجة_سامبلينج_نتيجة` | `dynamicprompts.sampling_result.SamplingResult` | دالة |
| `ديناميكبرومبتس_سامبلينج_نتيجة_سامبلينج_نتيجة_اس_غلاف` | `dynamicprompts.sampling_result.SamplingResult.as_wrapper` | دالة |
| `ديناميكبرومبتس_سامبلينج_نتيجة_سامبلينج_نتيجة_جوينيد` | `dynamicprompts.sampling_result.SamplingResult.joined` | دالة |
| `ديناميكبرومبتس_سامبلينج_نتيجة_سامبلينج_نتيجة_نص_ريبلاسيد` | `dynamicprompts.sampling_result.SamplingResult.text_replaced` | دالة |
| `ديناميكبرومبتس_سامبلينج_نتيجة_سامبلينج_نتيجة_وهيتيسباك_سكواشيد` | `dynamicprompts.sampling_result.SamplingResult.whitespace_squashed` | دالة |
| `ديناميكبرومبتس_كوماندس_أساس_كوماند` | `dynamicprompts.commands.base.Command` | دالة |
| `ديناميكبرومبتس_كوماندس_تسلسل_كوماند_تسلسل_كوماند` | `dynamicprompts.commands.sequence_command.SequenceCommand` | دالة |
| `ديناميكبرومبتس_كوماندس_تسلسل_كوماند_تسلسل_كوماند_فروم_ليتيرالس` | `dynamicprompts.commands.sequence_command.SequenceCommand.from_literals` | دالة |
| `ديناميكبرومبتس_كوماندس_فاريابل_كوماندس_فاريابل_اسيجنمينت_كوماند` | `dynamicprompts.commands.variable_commands.VariableAssignmentCommand` | دالة |
| `ديناميكبرومبتس_كوماندس_فاريابل_كوماندس_فاريابل_اكسيس_كوماند` | `dynamicprompts.commands.variable_commands.VariableAccessCommand` | دالة |
| `ديناميكبرومبتس_كوماندس_فاريانت_كوماند_ريسولف_أقصى_باوند` | `dynamicprompts.commands.variant_command.resolve_max_bound` | دالة |
| `ديناميكبرومبتس_كوماندس_فاريانت_كوماند_فاريانت_خيار` | `dynamicprompts.commands.variant_command.VariantOption` | دالة |
| `ديناميكبرومبتس_كوماندس_فاريانت_كوماند_فاريانت_كوماند` | `dynamicprompts.commands.variant_command.VariantCommand` | دالة |
| `ديناميكبرومبتس_كوماندس_فاريانت_كوماند_فاريانت_كوماند_ادجوست_مدى` | `dynamicprompts.commands.variant_command.VariantCommand.adjust_range` | دالة |
| `ديناميكبرومبتس_كوماندس_فاريانت_كوماند_فاريانت_كوماند_جلب_قيمة_توافيق` | `dynamicprompts.commands.variant_command.VariantCommand.get_value_combinations` | دالة |
| `ديناميكبرومبتس_كوماندس_فاريانت_كوماند_فاريانت_كوماند_فروم_ليتيرالس_اند_ويغتس` | `dynamicprompts.commands.variant_command.VariantCommand.from_literals_and_weights` | دالة |
| `ديناميكبرومبتس_كوماندس_ليتيرال_كوماند_ليتيرال_كوماند` | `dynamicprompts.commands.literal_command.LiteralCommand` | دالة |
| `ديناميكبرومبتس_كوماندس_وراب_كوماند_قسّم_غلاف_نص` | `dynamicprompts.commands.wrap_command.split_wrapper_string` | دالة |
| `ديناميكبرومبتس_كوماندس_وراب_كوماند_وراب_كوماند` | `dynamicprompts.commands.wrap_command.WrapCommand` | دالة |
| `ديناميكبرومبتس_كوماندس_ويلدكارد_كوماند_ويلدكارد_كوماند` | `dynamicprompts.commands.wildcard_command.WildcardCommand` | دالة |
| `ديناميكبرومبتس_وتيلس_التالي_سامبلير_التالي_قيمة` | `dynamicprompts.utils.next_sampler_next_value` | دالة |
| `ديناميكبرومبتس_وتيلس_تشوس_ويثاوت_ريبلاسيمينت` | `dynamicprompts.utils.choose_without_replacement` | دالة |
| `ديناميكبرومبتس_وتيلس_دوّر_اند_اربط` | `dynamicprompts.utils.rotate_and_join` | دالة |
| `ديناميكبرومبتس_وتيلس_دوّر_كل` | `dynamicprompts.utils.rotate_all` | دالة |
| `ديناميكبرومبتس_وتيلس_ديدوب` | `dynamicprompts.utils.dedupe` | دالة |
| `ديناميكبرومبتس_وتيلس_ريموفيبريفيكس` | `dynamicprompts.utils.removeprefix` | دالة |
| `ديناميكبرومبتس_وتيلس_ريموفيسوفيكس` | `dynamicprompts.utils.removesuffix` | دالة |
| `ديناميكبرومبتس_وتيلس_سكواش_وهيتيسباك` | `dynamicprompts.utils.squash_whitespace` | دالة |
| `ديناميكبرومبتس_وتيلس_كروس` | `dynamicprompts.utils.cross` | دالة |
| `ديناميكبرومبتس_وتيلس_هل_يمبتي_سطر` | `dynamicprompts.utils.is_empty_line` | دالة |
| `ديناميكبرومبتس_ويلدكاردس_تري_بويلد_بويلد_تري_فروم_روت_طبّق` | `dynamicprompts.wildcards.tree.build.build_tree_from_root_map` | دالة |
| `ديناميكبرومبتس_ويلدكاردس_تري_بويلد_بويلد_تري_فروم_مسار` | `dynamicprompts.wildcards.tree.build.build_tree_from_path` | دالة |
| `ديناميكبرومبتس_ويلدكاردس_تري_تري_ويلدكارد_تري` | `dynamicprompts.wildcards.tree.tree.WildcardTree` | دالة |
| `ديناميكبرومبتس_ويلدكاردس_تري_تري_ويلدكارد_تري_جلب_كوليكتيون` | `dynamicprompts.wildcards.tree.tree.WildcardTree.get_collection` | دالة |
| `ديناميكبرومبتس_ويلدكاردس_تري_تري_ويلدكارد_تري_جلب_كوليكتيون_ناميس` | `dynamicprompts.wildcards.tree.tree.WildcardTree.get_collection_names` | دالة |
| `ديناميكبرومبتس_ويلدكاردس_تري_تري_ويلدكارد_تري_حدّث_ملف_طبّق` | `dynamicprompts.wildcards.tree.tree.WildcardTree.update_file_map` | دالة |
| `ديناميكبرومبتس_ويلدكاردس_تري_تري_ويلدكارد_تري_طابق_كوليكتيونس` | `dynamicprompts.wildcards.tree.tree.WildcardTree.match_collections` | دالة |
| `ديناميكبرومبتس_ويلدكاردس_تري_تري_ويلدكارد_تري_فروم_طبّق` | `dynamicprompts.wildcards.tree.tree.WildcardTree.from_map` | دالة |
| `ديناميكبرومبتس_ويلدكاردس_تري_نود_ويلدكارد_تري_نود` | `dynamicprompts.wildcards.tree.node.WildcardTreeNode` | دالة |
| `ديناميكبرومبتس_ويلدكاردس_تري_نود_ويلدكارد_تري_نود_جلب_عناصر` | `dynamicprompts.wildcards.tree.node.WildcardTreeNode.get_items` | دالة |
| `ديناميكبرومبتس_ويلدكاردس_تري_نود_ويلدكارد_تري_نود_جلب_فول_ناميس` | `dynamicprompts.wildcards.tree.node.WildcardTreeNode.get_full_names` | دالة |
| `ديناميكبرومبتس_ويلدكاردس_تري_نود_ويلدكارد_تري_نود_كواليفي_اسم` | `dynamicprompts.wildcards.tree.node.WildcardTreeNode.qualify_name` | دالة |
| `ديناميكبرومبتس_ويلدكاردس_تري_نود_ويلدكارد_تري_نود_والك_عناصر` | `dynamicprompts.wildcards.tree.node.WildcardTreeNode.walk_items` | دالة |
| `ديناميكبرومبتس_ويلدكاردس_تري_نود_ويلدكارد_تري_نود_والك_فول_ناميس` | `dynamicprompts.wildcards.tree.node.WildcardTreeNode.walk_full_names` | دالة |
| `ديناميكبرومبتس_ويلدكاردس_عنصر_ويلدكارد_عنصر` | `dynamicprompts.wildcards.item.WildcardItem` | دالة |
| `ديناميكبرومبتس_ويلدكاردس_قيم_ويلدكارد_قيم` | `dynamicprompts.wildcards.values.WildcardValues` | دالة |
| `ديناميكبرومبتس_ويلدكاردس_قيم_ويلدكارد_قيم_انسخ` | `dynamicprompts.wildcards.values.WildcardValues.copy` | دالة |
| `ديناميكبرومبتس_ويلدكاردس_قيم_ويلدكارد_قيم_جلب_ويغتيد_عشوائي_جينيراتور` | `dynamicprompts.wildcards.values.WildcardValues.get_weighted_random_generator` | دالة |
| `ديناميكبرومبتس_ويلدكاردس_قيم_ويلدكارد_قيم_شوفليد` | `dynamicprompts.wildcards.values.WildcardValues.shuffled` | دالة |
| `ديناميكبرومبتس_ويلدكاردس_قيم_ويلدكارد_قيم_فروم_عناصر` | `dynamicprompts.wildcards.values.WildcardValues.from_items` | دالة |
| `ديناميكبرومبتس_ويلدكاردس_قيم_ويلدكارد_قيم_كرر_نص_قيم_ويغتيد` | `dynamicprompts.wildcards.values.WildcardValues.iterate_string_values_weighted` | دالة |
| `ديناميكبرومبتس_ويلدكاردس_قيم_ويلدكارد_قيم_كوم_ويغت_قيم` | `dynamicprompts.wildcards.values.WildcardValues.cum_weight_values` | دالة |
| `ديناميكبرومبتس_ويلدكاردس_قيم_ويلدكارد_قيم_نص_قيم` | `dynamicprompts.wildcards.values.WildcardValues.string_values` | دالة |
| `ديناميكبرومبتس_ويلدكاردس_قيم_ويلدكارد_قيم_يملك_فاريد_ويغتس` | `dynamicprompts.wildcards.values.WildcardValues.has_varied_weights` | دالة |
| `ديناميكبرومبتس_ويلدكاردس_كوليكتيون_أساس_ويلدكارد_كوليكتيون` | `dynamicprompts.wildcards.collection.base.WildcardCollection` | دالة |
| `ديناميكبرومبتس_ويلدكاردس_كوليكتيون_أساس_ويلدكارد_كوليكتيون_جلب_قيم` | `dynamicprompts.wildcards.collection.base.WildcardCollection.get_values` | دالة |
| `ديناميكبرومبتس_ويلدكاردس_كوليكتيون_ستروكتوريد_بارس_ستروكتوريد_ملف` | `dynamicprompts.wildcards.collection.structured.parse_structured_file` | دالة |
| `ديناميكبرومبتس_ويلدكاردس_كوليكتيون_قائمة_قائمة_ويلدكارد_كوليكتيون` | `dynamicprompts.wildcards.collection.list.ListWildcardCollection` | دالة |
| `ديناميكبرومبتس_ويلدكاردس_كوليكتيون_قائمة_قائمة_ويلدكارد_كوليكتيون_جلب_قيم` | `dynamicprompts.wildcards.collection.list.ListWildcardCollection.get_values` | دالة |
| `ديناميكبرومبتس_ويلدكاردس_كوليكتيون_نص_ملف_ويلدكارد_نص_ملف` | `dynamicprompts.wildcards.collection.text_file.WildcardTextFile` | دالة |
| `ديناميكبرومبتس_ويلدكاردس_كوليكتيون_نص_ملف_ويلدكارد_نص_ملف_اقرأ_نص` | `dynamicprompts.wildcards.collection.text_file.WildcardTextFile.read_text` | دالة |
| `ديناميكبرومبتس_ويلدكاردس_كوليكتيون_نص_ملف_ويلدكارد_نص_ملف_اكتب_نص` | `dynamicprompts.wildcards.collection.text_file.WildcardTextFile.write_text` | دالة |
| `ديناميكبرومبتس_ويلدكاردس_كوليكتيون_نص_ملف_ويلدكارد_نص_ملف_جلب_قيم` | `dynamicprompts.wildcards.collection.text_file.WildcardTextFile.get_values` | دالة |
| `ديناميكبرومبتس_ويلدكاردس_وتيلس_كلين_ويلدكارد` | `dynamicprompts.wildcards.utils.clean_wildcard` | دالة |
| `ديناميكبرومبتس_ويلدكاردس_وتيلس_كومبين_اسم_أجزاء` | `dynamicprompts.wildcards.utils.combine_name_parts` | دالة |
| `ديناميكبرومبتس_ويلدكاردس_ويلدكارد_ماناجير_ويلدكارد_ماناجير` | `dynamicprompts.wildcards.wildcard_manager.WildcardManager` | دالة |
| `ديناميكبرومبتس_ويلدكاردس_ويلدكارد_ماناجير_ويلدكارد_ماناجير_إلى_ويلدكارد` | `dynamicprompts.wildcards.wildcard_manager.WildcardManager.to_wildcard` | دالة |
| `ديناميكبرومبتس_ويلدكاردس_ويلدكارد_ماناجير_ويلدكارد_ماناجير_امسح_ذاكرة_مؤقتة` | `dynamicprompts.wildcards.wildcard_manager.WildcardManager.clear_cache` | دالة |
| `ديناميكبرومبتس_ويلدكاردس_ويلدكارد_ماناجير_ويلدكارد_ماناجير_جلب_قيم` | `dynamicprompts.wildcards.wildcard_manager.WildcardManager.get_values` | دالة |
| `ديناميكبرومبتس_ويلدكاردس_ويلدكارد_ماناجير_ويلدكارد_ماناجير_جلب_كل_قيم` | `dynamicprompts.wildcards.wildcard_manager.WildcardManager.get_all_values` | دالة |
| `ديناميكبرومبتس_ويلدكاردس_ويلدكارد_ماناجير_ويلدكارد_ماناجير_جلب_كوليكتيون_ناميس` | `dynamicprompts.wildcards.wildcard_manager.WildcardManager.get_collection_names` | دالة |
| `ديناميكبرومبتس_ويلدكاردس_ويلدكارد_ماناجير_ويلدكارد_ماناجير_جلب_ملف` | `dynamicprompts.wildcards.wildcard_manager.WildcardManager.get_file` | دالة |
| `ديناميكبرومبتس_ويلدكاردس_ويلدكارد_ماناجير_ويلدكارد_ماناجير_طابق_كوليكتيونس` | `dynamicprompts.wildcards.wildcard_manager.WildcardManager.match_collections` | دالة |
| `ديناميكبرومبتس_ويلدكاردس_ويلدكارد_ماناجير_ويلدكارد_ماناجير_فروم_طبّق` | `dynamicprompts.wildcards.wildcard_manager.WildcardManager.from_map` | دالة |
| `ديناميكبرومبتس_ويلدكاردس_ويلدكارد_ماناجير_ويلدكارد_ماناجير_هل_ويلدكارد` | `dynamicprompts.wildcards.wildcard_manager.WildcardManager.is_wildcard` | دالة |
| `ديناميكبرومبتس_ينومس_سامبلينج_ميثود` | `dynamicprompts.enums.SamplingMethod` | دالة |
| `ديناميكبرومبتس_ينومس_سامبلينج_ميثود_هل_نونفينيت` | `dynamicprompts.enums.SamplingMethod.is_nonfinite` | دالة |
| `ديناميكبرومبتس_جينيراتورس_ماجيكبرومبت_MAX_SEED` | `dynamicprompts.generators.magicprompt.MAX_SEED` | ثابت |
| `ديناميكبرومبتس_جينيراتورس_ماجيكبرومبت_TYPE_تشيكينج` | `dynamicprompts.generators.magicprompt.TYPE_CHECKING` | ثابت |
| `ديناميكبرومبتس_جينيراتورس_ماجيكبرومبت_افتراضي_MODEL_NAME` | `dynamicprompts.generators.magicprompt.DEFAULT_MODEL_NAME` | ثابت |
| `ديناميكبرومبتس_سامبليرس_عدد_ونباونديد_ميساج` | `dynamicprompts.samplers.count.UNBOUNDED_MESSAGE` | ثابت |
| `ديناميكبرومبتس_سامبلينج_كونتيكست_TYPE_تشيكينج` | `dynamicprompts.sampling_context.TYPE_CHECKING` | ثابت |
| `ديناميكبرومبتس_كونستانتس_MAX_يماجيس` | `dynamicprompts.constants.MAX_IMAGES` | ثابت |
| `ديناميكبرومبتس_كونستانتس_افتراضي_COMBO_جوينير` | `dynamicprompts.constants.DEFAULT_COMBO_JOINER` | ثابت |
| `ديناميكبرومبتس_كونستانتس_افتراضي_ينكودينج` | `dynamicprompts.constants.DEFAULT_ENCODING` | ثابت |
| `ديناميكبرومبتس_ويلدكاردس_أنواع_TYPE_تشيكينج` | `dynamicprompts.wildcards.types.TYPE_CHECKING` | ثابت |
| `ديناميكبرومبتس_ويلدكاردس_تري_بويلد_TYPE_تشيكينج` | `dynamicprompts.wildcards.tree.build.TYPE_CHECKING` | ثابت |
| `ديناميكبرومبتس_ويلدكاردس_كوليكتيون_ستروكتوريد_افتراضي_ينكودينج` | `dynamicprompts.wildcards.collection.structured.DEFAULT_ENCODING` | ثابت |
| `ديناميكبرومبتس_ويلدكاردس_كوليكتيون_نص_ملف_افتراضي_ينكودينج` | `dynamicprompts.wildcards.collection.text_file.DEFAULT_ENCODING` | ثابت |
| `ديناميكبرومبتس_ويلدكاردس_ويلدكارد_ماناجير_TYPE_تشيكينج` | `dynamicprompts.wildcards.wildcard_manager.TYPE_CHECKING` | ثابت |
