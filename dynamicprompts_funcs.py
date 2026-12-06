"""مولّد تلقائياً — مكتبة dynamicprompts لـ APL.

مكتبة dynamicprompts للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية dynamicprompts، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

DYNAMICPROMPTS_FUNCS = {
    "ديناميكبرومبتس_أنواع_إلى_نتيجة_جين": "dynamicprompts.types.to_result_gen",
    "ديناميكبرومبتس_أنواع_إلى_نص_جين": "dynamicprompts.types.to_string_gen",
    "ديناميكبرومبتس_بارسير_إعداد_بارسير_إعداد": "dynamicprompts.parser.config.ParserConfig",
    "ديناميكبرومبتس_بارسير_بارس_إنشاء_بارسير": "dynamicprompts.parser.parse.create_parser",
    "ديناميكبرومبتس_بارسير_بارس_بارس": "dynamicprompts.parser.parse.parse",
    "ديناميكبرومبتس_بارسير_بارس_تري_بارس": "dynamicprompts.parser.parse.try_parse",
    "ديناميكبرومبتس_بارسير_بارس_جلب_مخزّن_بارسير": "dynamicprompts.parser.parse.get_cached_parser",
    "ديناميكبرومبتس_جينجا_يكستينسيونس_برومبت_يكستينسيون": "dynamicprompts.jinja_extensions.PromptExtension",
    "ديناميكبرومبتس_جينجا_يكستينسيونس_برومبت_يكستينسيون_بارس": "dynamicprompts.jinja_extensions.PromptExtension.parse",
    "ديناميكبرومبتس_جينجا_يكستينسيونس_بيرموتاتيون": "dynamicprompts.jinja_extensions.permutation",
    "ديناميكبرومبتس_جينجا_يكستينسيونس_بيك_مولتيبل": "dynamicprompts.jinja_extensions.pick_multiple",
    "ديناميكبرومبتس_جينجا_يكستينسيونس_تشويك": "dynamicprompts.jinja_extensions.choice",
    "ديناميكبرومبتس_جينجا_يكستينسيونس_راندينت": "dynamicprompts.jinja_extensions.randint",
    "ديناميكبرومبتس_جينجا_يكستينسيونس_عشوائي_صفّي": "dynamicprompts.jinja_extensions.random_filter",
    "ديناميكبرومبتس_جينجا_يكستينسيونس_عشوائي_عشري": "dynamicprompts.jinja_extensions.random_float",
    "ديناميكبرومبتس_جينجا_يكستينسيونس_عشوائي_عينة": "dynamicprompts.jinja_extensions.random_sample",
    "ديناميكبرومبتس_جينجا_يكستينسيونس_فليب_كوين": "dynamicprompts.jinja_extensions.flip_coin",
    "ديناميكبرومبتس_جينجا_يكستينسيونس_كومبيناتوريال_عينة": "dynamicprompts.jinja_extensions.combinatorial_sample",
    "ديناميكبرومبتس_جينجا_يكستينسيونس_ويغتيد_تشويك": "dynamicprompts.jinja_extensions.weighted_choice",
    "ديناميكبرومبتس_جينجا_يكستينسيونس_ويلدكارد": "dynamicprompts.jinja_extensions.wildcard",
    "ديناميكبرومبتس_جينيراتورس_اتينتيونجينيراتور_اتينتيون_جينيراتور": "dynamicprompts.generators.attentiongenerator.AttentionGenerator",
    "ديناميكبرومبتس_جينيراتورس_اتينتيونجينيراتور_اتينتيون_جينيراتور_جينيرات": "dynamicprompts.generators.attentiongenerator.AttentionGenerator.generate",
    "ديناميكبرومبتس_جينيراتورس_اتينتيونجينيراتور_تشيب_تشونكير": "dynamicprompts.generators.attentiongenerator.cheap_chunker",
    "ديناميكبرومبتس_جينيراتورس_اتينتيونجينيراتور_جلب_سباسي_تشونكير": "dynamicprompts.generators.attentiongenerator.get_spacy_chunker",
    "ديناميكبرومبتس_جينيراتورس_اتينتيونجينيراتور_هل_فاليد_مقطع": "dynamicprompts.generators.attentiongenerator.is_valid_chunk",
    "ديناميكبرومبتس_جينيراتورس_باتشيد_كومبيناتوريال_باتشيد_كومبيناتوريال_برومبت_جينيراتور": "dynamicprompts.generators.batched_combinatorial.BatchedCombinatorialPromptGenerator",
    "ديناميكبرومبتس_جينيراتورس_باتشيد_كومبيناتوريال_باتشيد_كومبيناتوريال_برومبت_جينيراتور_جينيرات": "dynamicprompts.generators.batched_combinatorial.BatchedCombinatorialPromptGenerator.generate",
    "ديناميكبرومبتس_جينيراتورس_برومبتجينيراتور_برومبت_جينيراتور": "dynamicprompts.generators.promptgenerator.PromptGenerator",
    "ديناميكبرومبتس_جينيراتورس_برومبتجينيراتور_برومبت_جينيراتور_جينيرات": "dynamicprompts.generators.promptgenerator.PromptGenerator.generate",
    "ديناميكبرومبتس_جينيراتورس_برومبتجينيراتور_جينيراتور_استثناء": "dynamicprompts.generators.promptgenerator.GeneratorException",
    "ديناميكبرومبتس_جينيراتورس_جينجاجينيراتور_جينجا_جينيراتور": "dynamicprompts.generators.jinjagenerator.JinjaGenerator",
    "ديناميكبرومبتس_جينيراتورس_جينجاجينيراتور_جينجا_جينيراتور_جينيرات": "dynamicprompts.generators.jinjagenerator.JinjaGenerator.generate",
    "ديناميكبرومبتس_جينيراتورس_دوميجينيراتور_دومي_جينيراتور": "dynamicprompts.generators.dummygenerator.DummyGenerator",
    "ديناميكبرومبتس_جينيراتورس_دوميجينيراتور_دومي_جينيراتور_جينيرات": "dynamicprompts.generators.dummygenerator.DummyGenerator.generate",
    "ديناميكبرومبتس_جينيراتورس_راندومبرومبت_عشوائي_برومبت_جينيراتور": "dynamicprompts.generators.randomprompt.RandomPromptGenerator",
    "ديناميكبرومبتس_جينيراتورس_راندومبرومبت_عشوائي_برومبت_جينيراتور_جينيرات": "dynamicprompts.generators.randomprompt.RandomPromptGenerator.generate",
    "ديناميكبرومبتس_جينيراتورس_فيلينجلوكي_فيلينج_لوكي_جينيراتور": "dynamicprompts.generators.feelinglucky.FeelingLuckyGenerator",
    "ديناميكبرومبتس_جينيراتورس_فيلينجلوكي_فيلينج_لوكي_جينيراتور_جينيرات": "dynamicprompts.generators.feelinglucky.FeelingLuckyGenerator.generate",
    "ديناميكبرومبتس_جينيراتورس_فيلينجلوكي_كويري_ليكسيكا": "dynamicprompts.generators.feelinglucky.query_lexica",
    "ديناميكبرومبتس_جينيراتورس_كومبيناتوريال_كومبيناتوريال_برومبت_جينيراتور": "dynamicprompts.generators.combinatorial.CombinatorialPromptGenerator",
    "ديناميكبرومبتس_جينيراتورس_كومبيناتوريال_كومبيناتوريال_برومبت_جينيراتور_برومبت_عند": "dynamicprompts.generators.combinatorial.CombinatorialPromptGenerator.prompt_at",
    "ديناميكبرومبتس_جينيراتورس_كومبيناتوريال_كومبيناتوريال_برومبت_جينيراتور_جينيرات": "dynamicprompts.generators.combinatorial.CombinatorialPromptGenerator.generate",
    "ديناميكبرومبتس_جينيراتورس_كومبيناتوريال_كومبيناتوريال_برومبت_جينيراتور_عدد": "dynamicprompts.generators.combinatorial.CombinatorialPromptGenerator.count",
    "ديناميكبرومبتس_جينيراتورس_ماجيكبرومبت_كلين_وب_ماجيك_برومبت": "dynamicprompts.generators.magicprompt.clean_up_magic_prompt",
    "ديناميكبرومبتس_جينيراتورس_ماجيكبرومبت_ماجيك_برومبت_جينيراتور": "dynamicprompts.generators.magicprompt.MagicPromptGenerator",
    "ديناميكبرومبتس_جينيراتورس_ماجيكبرومبت_ماجيك_برومبت_جينيراتور_جينيرات": "dynamicprompts.generators.magicprompt.MagicPromptGenerator.generate",
    "ديناميكبرومبتس_جينيراتورس_ماجيكبرومبت_ماجيك_برومبت_جينيراتور_ضبط_موديل": "dynamicprompts.generators.magicprompt.MagicPromptGenerator.set_model",
    "ديناميكبرومبتس_سامبليرس_أساس_ريسولف_فاريابل": "dynamicprompts.samplers.base.resolve_variable",
    "ديناميكبرومبتس_سامبليرس_أساس_سامبلير": "dynamicprompts.samplers.base.Sampler",
    "ديناميكبرومبتس_سامبليرس_أساس_سامبلير_جينيراتور_فروم_كوماند": "dynamicprompts.samplers.base.Sampler.generator_from_command",
    "ديناميكبرومبتس_سامبليرس_دورة_جلب_ارس": "dynamicprompts.samplers.cycle.get_arrs",
    "ديناميكبرومبتس_سامبليرس_دورة_سيكليكال_سامبلير": "dynamicprompts.samplers.cycle.CyclicalSampler",
    "ديناميكبرومبتس_سامبليرس_عدد_عدد_توافيق": "dynamicprompts.samplers.count.count_combinations",
    "ديناميكبرومبتس_سامبليرس_عدد_كومبيناتيون_عند": "dynamicprompts.samplers.count.combination_at",
    "ديناميكبرومبتس_سامبليرس_عدد_ونباونديد_عدد": "dynamicprompts.samplers.count.UnboundedCount",
    "ديناميكبرومبتس_سامبليرس_عدد_يكساكت_عدد": "dynamicprompts.samplers.count.ExactCount",
    "ديناميكبرومبتس_سامبليرس_عشوائي_عشوائي_سامبلير": "dynamicprompts.samplers.random.RandomSampler",
    "ديناميكبرومبتس_سامبليرس_كوماند_كوليكتيون_كوماند_كوليكتيون": "dynamicprompts.samplers.command_collection.CommandCollection",
    "ديناميكبرومبتس_سامبليرس_كوماند_كوليكتيون_كوماند_كوليكتيون_جلب_قيمة": "dynamicprompts.samplers.command_collection.CommandCollection.get_value",
    "ديناميكبرومبتس_سامبليرس_كومبيناتوريال_كومبيناتوريال_سامبلير": "dynamicprompts.samplers.combinatorial.CombinatorialSampler",
    "ديناميكبرومبتس_سامبليرس_وتيلس_جلب_ويلدكارد_نوت_فاوند_فالباك": "dynamicprompts.samplers.utils.get_wildcard_not_found_fallback",
    "ديناميكبرومبتس_سامبليرس_وتيلس_سول_ويلدكارد": "dynamicprompts.samplers.utils.sole_wildcard",
    "ديناميكبرومبتس_سامبليرس_وتيلس_ويلدكارد_إلى_فاريانت": "dynamicprompts.samplers.utils.wildcard_to_variant",
    "ديناميكبرومبتس_سامبلينج_كونتيكست_سامبلينج_كونتيكست": "dynamicprompts.sampling_context.SamplingContext",
    "ديناميكبرومبتس_سامبلينج_كونتيكست_سامبلينج_كونتيكست_بروسيس_فاريابل_اسيجنمينت": "dynamicprompts.sampling_context.SamplingContext.process_variable_assignment",
    "ديناميكبرومبتس_سامبلينج_كونتيكست_سامبلينج_كونتيكست_بروسيس_فاريابل_اسيجنمينتس": "dynamicprompts.sampling_context.SamplingContext.process_variable_assignments",
    "ديناميكبرومبتس_سامبلينج_كونتيكست_سامبلينج_كونتيكست_جلب_سامبلير_اند_كونتيكست": "dynamicprompts.sampling_context.SamplingContext.get_sampler_and_context",
    "ديناميكبرومبتس_سامبلينج_كونتيكست_سامبلينج_كونتيكست_جلب_يفيكتيف_سامبلينج_ميثود": "dynamicprompts.sampling_context.SamplingContext.get_effective_sampling_method",
    "ديناميكبرومبتس_سامبلينج_كونتيكست_سامبلينج_كونتيكست_جينيراتور_فروم_كوماند": "dynamicprompts.sampling_context.SamplingContext.generator_from_command",
    "ديناميكبرومبتس_سامبلينج_كونتيكست_سامبلينج_كونتيكست_عينة_برومبتس": "dynamicprompts.sampling_context.SamplingContext.sample_prompts",
    "ديناميكبرومبتس_سامبلينج_كونتيكست_سامبلينج_كونتيكست_فور_سامبلينج_فاريابل": "dynamicprompts.sampling_context.SamplingContext.for_sampling_variable",
    "ديناميكبرومبتس_سامبلينج_كونتيكست_سامبلينج_كونتيكست_ويث_سامبلينج_ميثود": "dynamicprompts.sampling_context.SamplingContext.with_sampling_method",
    "ديناميكبرومبتس_سامبلينج_كونتيكست_سامبلينج_كونتيكست_ويث_فاريابليس": "dynamicprompts.sampling_context.SamplingContext.with_variables",
    "ديناميكبرومبتس_سامبلينج_كونتيكست_سامبلينج_كونتيكست_يلدس_ونك": "dynamicprompts.sampling_context.SamplingContext.yields_once",
    "ديناميكبرومبتس_سامبلينج_نتيجة_سامبلينج_نتيجة": "dynamicprompts.sampling_result.SamplingResult",
    "ديناميكبرومبتس_سامبلينج_نتيجة_سامبلينج_نتيجة_اس_غلاف": "dynamicprompts.sampling_result.SamplingResult.as_wrapper",
    "ديناميكبرومبتس_سامبلينج_نتيجة_سامبلينج_نتيجة_جوينيد": "dynamicprompts.sampling_result.SamplingResult.joined",
    "ديناميكبرومبتس_سامبلينج_نتيجة_سامبلينج_نتيجة_نص_ريبلاسيد": "dynamicprompts.sampling_result.SamplingResult.text_replaced",
    "ديناميكبرومبتس_سامبلينج_نتيجة_سامبلينج_نتيجة_وهيتيسباك_سكواشيد": "dynamicprompts.sampling_result.SamplingResult.whitespace_squashed",
    "ديناميكبرومبتس_كوماندس_أساس_كوماند": "dynamicprompts.commands.base.Command",
    "ديناميكبرومبتس_كوماندس_تسلسل_كوماند_تسلسل_كوماند": "dynamicprompts.commands.sequence_command.SequenceCommand",
    "ديناميكبرومبتس_كوماندس_تسلسل_كوماند_تسلسل_كوماند_فروم_ليتيرالس": "dynamicprompts.commands.sequence_command.SequenceCommand.from_literals",
    "ديناميكبرومبتس_كوماندس_فاريابل_كوماندس_فاريابل_اسيجنمينت_كوماند": "dynamicprompts.commands.variable_commands.VariableAssignmentCommand",
    "ديناميكبرومبتس_كوماندس_فاريابل_كوماندس_فاريابل_اكسيس_كوماند": "dynamicprompts.commands.variable_commands.VariableAccessCommand",
    "ديناميكبرومبتس_كوماندس_فاريانت_كوماند_ريسولف_أقصى_باوند": "dynamicprompts.commands.variant_command.resolve_max_bound",
    "ديناميكبرومبتس_كوماندس_فاريانت_كوماند_فاريانت_خيار": "dynamicprompts.commands.variant_command.VariantOption",
    "ديناميكبرومبتس_كوماندس_فاريانت_كوماند_فاريانت_كوماند": "dynamicprompts.commands.variant_command.VariantCommand",
    "ديناميكبرومبتس_كوماندس_فاريانت_كوماند_فاريانت_كوماند_ادجوست_مدى": "dynamicprompts.commands.variant_command.VariantCommand.adjust_range",
    "ديناميكبرومبتس_كوماندس_فاريانت_كوماند_فاريانت_كوماند_جلب_قيمة_توافيق": "dynamicprompts.commands.variant_command.VariantCommand.get_value_combinations",
    "ديناميكبرومبتس_كوماندس_فاريانت_كوماند_فاريانت_كوماند_فروم_ليتيرالس_اند_ويغتس": "dynamicprompts.commands.variant_command.VariantCommand.from_literals_and_weights",
    "ديناميكبرومبتس_كوماندس_ليتيرال_كوماند_ليتيرال_كوماند": "dynamicprompts.commands.literal_command.LiteralCommand",
    "ديناميكبرومبتس_كوماندس_وراب_كوماند_قسّم_غلاف_نص": "dynamicprompts.commands.wrap_command.split_wrapper_string",
    "ديناميكبرومبتس_كوماندس_وراب_كوماند_وراب_كوماند": "dynamicprompts.commands.wrap_command.WrapCommand",
    "ديناميكبرومبتس_كوماندس_ويلدكارد_كوماند_ويلدكارد_كوماند": "dynamicprompts.commands.wildcard_command.WildcardCommand",
    "ديناميكبرومبتس_وتيلس_التالي_سامبلير_التالي_قيمة": "dynamicprompts.utils.next_sampler_next_value",
    "ديناميكبرومبتس_وتيلس_تشوس_ويثاوت_ريبلاسيمينت": "dynamicprompts.utils.choose_without_replacement",
    "ديناميكبرومبتس_وتيلس_دوّر_اند_اربط": "dynamicprompts.utils.rotate_and_join",
    "ديناميكبرومبتس_وتيلس_دوّر_كل": "dynamicprompts.utils.rotate_all",
    "ديناميكبرومبتس_وتيلس_ديدوب": "dynamicprompts.utils.dedupe",
    "ديناميكبرومبتس_وتيلس_ريموفيبريفيكس": "dynamicprompts.utils.removeprefix",
    "ديناميكبرومبتس_وتيلس_ريموفيسوفيكس": "dynamicprompts.utils.removesuffix",
    "ديناميكبرومبتس_وتيلس_سكواش_وهيتيسباك": "dynamicprompts.utils.squash_whitespace",
    "ديناميكبرومبتس_وتيلس_كروس": "dynamicprompts.utils.cross",
    "ديناميكبرومبتس_وتيلس_هل_يمبتي_سطر": "dynamicprompts.utils.is_empty_line",
    "ديناميكبرومبتس_ويلدكاردس_تري_بويلد_بويلد_تري_فروم_روت_طبّق": "dynamicprompts.wildcards.tree.build.build_tree_from_root_map",
    "ديناميكبرومبتس_ويلدكاردس_تري_بويلد_بويلد_تري_فروم_مسار": "dynamicprompts.wildcards.tree.build.build_tree_from_path",
    "ديناميكبرومبتس_ويلدكاردس_تري_تري_ويلدكارد_تري": "dynamicprompts.wildcards.tree.tree.WildcardTree",
    "ديناميكبرومبتس_ويلدكاردس_تري_تري_ويلدكارد_تري_جلب_كوليكتيون": "dynamicprompts.wildcards.tree.tree.WildcardTree.get_collection",
    "ديناميكبرومبتس_ويلدكاردس_تري_تري_ويلدكارد_تري_جلب_كوليكتيون_ناميس": "dynamicprompts.wildcards.tree.tree.WildcardTree.get_collection_names",
    "ديناميكبرومبتس_ويلدكاردس_تري_تري_ويلدكارد_تري_حدّث_ملف_طبّق": "dynamicprompts.wildcards.tree.tree.WildcardTree.update_file_map",
    "ديناميكبرومبتس_ويلدكاردس_تري_تري_ويلدكارد_تري_طابق_كوليكتيونس": "dynamicprompts.wildcards.tree.tree.WildcardTree.match_collections",
    "ديناميكبرومبتس_ويلدكاردس_تري_تري_ويلدكارد_تري_فروم_طبّق": "dynamicprompts.wildcards.tree.tree.WildcardTree.from_map",
    "ديناميكبرومبتس_ويلدكاردس_تري_نود_ويلدكارد_تري_نود": "dynamicprompts.wildcards.tree.node.WildcardTreeNode",
    "ديناميكبرومبتس_ويلدكاردس_تري_نود_ويلدكارد_تري_نود_جلب_عناصر": "dynamicprompts.wildcards.tree.node.WildcardTreeNode.get_items",
    "ديناميكبرومبتس_ويلدكاردس_تري_نود_ويلدكارد_تري_نود_جلب_فول_ناميس": "dynamicprompts.wildcards.tree.node.WildcardTreeNode.get_full_names",
    "ديناميكبرومبتس_ويلدكاردس_تري_نود_ويلدكارد_تري_نود_كواليفي_اسم": "dynamicprompts.wildcards.tree.node.WildcardTreeNode.qualify_name",
    "ديناميكبرومبتس_ويلدكاردس_تري_نود_ويلدكارد_تري_نود_والك_عناصر": "dynamicprompts.wildcards.tree.node.WildcardTreeNode.walk_items",
    "ديناميكبرومبتس_ويلدكاردس_تري_نود_ويلدكارد_تري_نود_والك_فول_ناميس": "dynamicprompts.wildcards.tree.node.WildcardTreeNode.walk_full_names",
    "ديناميكبرومبتس_ويلدكاردس_عنصر_ويلدكارد_عنصر": "dynamicprompts.wildcards.item.WildcardItem",
    "ديناميكبرومبتس_ويلدكاردس_قيم_ويلدكارد_قيم": "dynamicprompts.wildcards.values.WildcardValues",
    "ديناميكبرومبتس_ويلدكاردس_قيم_ويلدكارد_قيم_انسخ": "dynamicprompts.wildcards.values.WildcardValues.copy",
    "ديناميكبرومبتس_ويلدكاردس_قيم_ويلدكارد_قيم_جلب_ويغتيد_عشوائي_جينيراتور": "dynamicprompts.wildcards.values.WildcardValues.get_weighted_random_generator",
    "ديناميكبرومبتس_ويلدكاردس_قيم_ويلدكارد_قيم_شوفليد": "dynamicprompts.wildcards.values.WildcardValues.shuffled",
    "ديناميكبرومبتس_ويلدكاردس_قيم_ويلدكارد_قيم_فروم_عناصر": "dynamicprompts.wildcards.values.WildcardValues.from_items",
    "ديناميكبرومبتس_ويلدكاردس_قيم_ويلدكارد_قيم_كرر_نص_قيم_ويغتيد": "dynamicprompts.wildcards.values.WildcardValues.iterate_string_values_weighted",
    "ديناميكبرومبتس_ويلدكاردس_قيم_ويلدكارد_قيم_كوم_ويغت_قيم": "dynamicprompts.wildcards.values.WildcardValues.cum_weight_values",
    "ديناميكبرومبتس_ويلدكاردس_قيم_ويلدكارد_قيم_نص_قيم": "dynamicprompts.wildcards.values.WildcardValues.string_values",
    "ديناميكبرومبتس_ويلدكاردس_قيم_ويلدكارد_قيم_يملك_فاريد_ويغتس": "dynamicprompts.wildcards.values.WildcardValues.has_varied_weights",
    "ديناميكبرومبتس_ويلدكاردس_كوليكتيون_أساس_ويلدكارد_كوليكتيون": "dynamicprompts.wildcards.collection.base.WildcardCollection",
    "ديناميكبرومبتس_ويلدكاردس_كوليكتيون_أساس_ويلدكارد_كوليكتيون_جلب_قيم": "dynamicprompts.wildcards.collection.base.WildcardCollection.get_values",
    "ديناميكبرومبتس_ويلدكاردس_كوليكتيون_ستروكتوريد_بارس_ستروكتوريد_ملف": "dynamicprompts.wildcards.collection.structured.parse_structured_file",
    "ديناميكبرومبتس_ويلدكاردس_كوليكتيون_قائمة_قائمة_ويلدكارد_كوليكتيون": "dynamicprompts.wildcards.collection.list.ListWildcardCollection",
    "ديناميكبرومبتس_ويلدكاردس_كوليكتيون_قائمة_قائمة_ويلدكارد_كوليكتيون_جلب_قيم": "dynamicprompts.wildcards.collection.list.ListWildcardCollection.get_values",
    "ديناميكبرومبتس_ويلدكاردس_كوليكتيون_نص_ملف_ويلدكارد_نص_ملف": "dynamicprompts.wildcards.collection.text_file.WildcardTextFile",
    "ديناميكبرومبتس_ويلدكاردس_كوليكتيون_نص_ملف_ويلدكارد_نص_ملف_اقرأ_نص": "dynamicprompts.wildcards.collection.text_file.WildcardTextFile.read_text",
    "ديناميكبرومبتس_ويلدكاردس_كوليكتيون_نص_ملف_ويلدكارد_نص_ملف_اكتب_نص": "dynamicprompts.wildcards.collection.text_file.WildcardTextFile.write_text",
    "ديناميكبرومبتس_ويلدكاردس_كوليكتيون_نص_ملف_ويلدكارد_نص_ملف_جلب_قيم": "dynamicprompts.wildcards.collection.text_file.WildcardTextFile.get_values",
    "ديناميكبرومبتس_ويلدكاردس_وتيلس_كلين_ويلدكارد": "dynamicprompts.wildcards.utils.clean_wildcard",
    "ديناميكبرومبتس_ويلدكاردس_وتيلس_كومبين_اسم_أجزاء": "dynamicprompts.wildcards.utils.combine_name_parts",
    "ديناميكبرومبتس_ويلدكاردس_ويلدكارد_ماناجير_ويلدكارد_ماناجير": "dynamicprompts.wildcards.wildcard_manager.WildcardManager",
    "ديناميكبرومبتس_ويلدكاردس_ويلدكارد_ماناجير_ويلدكارد_ماناجير_إلى_ويلدكارد": "dynamicprompts.wildcards.wildcard_manager.WildcardManager.to_wildcard",
    "ديناميكبرومبتس_ويلدكاردس_ويلدكارد_ماناجير_ويلدكارد_ماناجير_امسح_ذاكرة_مؤقتة": "dynamicprompts.wildcards.wildcard_manager.WildcardManager.clear_cache",
    "ديناميكبرومبتس_ويلدكاردس_ويلدكارد_ماناجير_ويلدكارد_ماناجير_جلب_قيم": "dynamicprompts.wildcards.wildcard_manager.WildcardManager.get_values",
    "ديناميكبرومبتس_ويلدكاردس_ويلدكارد_ماناجير_ويلدكارد_ماناجير_جلب_كل_قيم": "dynamicprompts.wildcards.wildcard_manager.WildcardManager.get_all_values",
    "ديناميكبرومبتس_ويلدكاردس_ويلدكارد_ماناجير_ويلدكارد_ماناجير_جلب_كوليكتيون_ناميس": "dynamicprompts.wildcards.wildcard_manager.WildcardManager.get_collection_names",
    "ديناميكبرومبتس_ويلدكاردس_ويلدكارد_ماناجير_ويلدكارد_ماناجير_جلب_ملف": "dynamicprompts.wildcards.wildcard_manager.WildcardManager.get_file",
    "ديناميكبرومبتس_ويلدكاردس_ويلدكارد_ماناجير_ويلدكارد_ماناجير_طابق_كوليكتيونس": "dynamicprompts.wildcards.wildcard_manager.WildcardManager.match_collections",
    "ديناميكبرومبتس_ويلدكاردس_ويلدكارد_ماناجير_ويلدكارد_ماناجير_فروم_طبّق": "dynamicprompts.wildcards.wildcard_manager.WildcardManager.from_map",
    "ديناميكبرومبتس_ويلدكاردس_ويلدكارد_ماناجير_ويلدكارد_ماناجير_هل_ويلدكارد": "dynamicprompts.wildcards.wildcard_manager.WildcardManager.is_wildcard",
    "ديناميكبرومبتس_ينومس_سامبلينج_ميثود": "dynamicprompts.enums.SamplingMethod",
    "ديناميكبرومبتس_ينومس_سامبلينج_ميثود_هل_نونفينيت": "dynamicprompts.enums.SamplingMethod.is_nonfinite",
}

DYNAMICPROMPTS_CONSTS = {
    "ديناميكبرومبتس_جينيراتورس_ماجيكبرومبت_MAX_SEED": "dynamicprompts.generators.magicprompt.MAX_SEED",
    "ديناميكبرومبتس_جينيراتورس_ماجيكبرومبت_TYPE_تشيكينج": "dynamicprompts.generators.magicprompt.TYPE_CHECKING",
    "ديناميكبرومبتس_جينيراتورس_ماجيكبرومبت_افتراضي_MODEL_NAME": "dynamicprompts.generators.magicprompt.DEFAULT_MODEL_NAME",
    "ديناميكبرومبتس_سامبليرس_عدد_ونباونديد_ميساج": "dynamicprompts.samplers.count.UNBOUNDED_MESSAGE",
    "ديناميكبرومبتس_سامبلينج_كونتيكست_TYPE_تشيكينج": "dynamicprompts.sampling_context.TYPE_CHECKING",
    "ديناميكبرومبتس_كونستانتس_MAX_يماجيس": "dynamicprompts.constants.MAX_IMAGES",
    "ديناميكبرومبتس_كونستانتس_افتراضي_COMBO_جوينير": "dynamicprompts.constants.DEFAULT_COMBO_JOINER",
    "ديناميكبرومبتس_كونستانتس_افتراضي_ينكودينج": "dynamicprompts.constants.DEFAULT_ENCODING",
    "ديناميكبرومبتس_ويلدكاردس_أنواع_TYPE_تشيكينج": "dynamicprompts.wildcards.types.TYPE_CHECKING",
    "ديناميكبرومبتس_ويلدكاردس_تري_بويلد_TYPE_تشيكينج": "dynamicprompts.wildcards.tree.build.TYPE_CHECKING",
    "ديناميكبرومبتس_ويلدكاردس_كوليكتيون_ستروكتوريد_افتراضي_ينكودينج": "dynamicprompts.wildcards.collection.structured.DEFAULT_ENCODING",
    "ديناميكبرومبتس_ويلدكاردس_كوليكتيون_نص_ملف_افتراضي_ينكودينج": "dynamicprompts.wildcards.collection.text_file.DEFAULT_ENCODING",
    "ديناميكبرومبتس_ويلدكاردس_ويلدكارد_ماناجير_TYPE_تشيكينج": "dynamicprompts.wildcards.wildcard_manager.TYPE_CHECKING",
}

IMPORT_MODULES = ['dynamicprompts', 'dynamicprompts.commands.base', 'dynamicprompts.commands.literal_command', 'dynamicprompts.commands.sequence_command', 'dynamicprompts.commands.variable_commands', 'dynamicprompts.commands.variant_command', 'dynamicprompts.commands.wildcard_command', 'dynamicprompts.commands.wrap_command', 'dynamicprompts.constants', 'dynamicprompts.enums', 'dynamicprompts.generators.attentiongenerator', 'dynamicprompts.generators.batched_combinatorial', 'dynamicprompts.generators.combinatorial', 'dynamicprompts.generators.dummygenerator', 'dynamicprompts.generators.feelinglucky', 'dynamicprompts.generators.jinjagenerator', 'dynamicprompts.generators.magicprompt', 'dynamicprompts.generators.promptgenerator', 'dynamicprompts.generators.randomprompt', 'dynamicprompts.jinja_extensions', 'dynamicprompts.parser.config', 'dynamicprompts.parser.parse', 'dynamicprompts.samplers.base', 'dynamicprompts.samplers.combinatorial', 'dynamicprompts.samplers.command_collection', 'dynamicprompts.samplers.count', 'dynamicprompts.samplers.cycle', 'dynamicprompts.samplers.random', 'dynamicprompts.samplers.utils', 'dynamicprompts.sampling_context', 'dynamicprompts.sampling_result', 'dynamicprompts.types', 'dynamicprompts.utils', 'dynamicprompts.wildcards.collection.base', 'dynamicprompts.wildcards.collection.list', 'dynamicprompts.wildcards.collection.structured', 'dynamicprompts.wildcards.collection.text_file', 'dynamicprompts.wildcards.item', 'dynamicprompts.wildcards.tree.build', 'dynamicprompts.wildcards.tree.node', 'dynamicprompts.wildcards.tree.tree', 'dynamicprompts.wildcards.types', 'dynamicprompts.wildcards.utils', 'dynamicprompts.wildcards.values', 'dynamicprompts.wildcards.wildcard_manager']
IMPORT_CHECK = r"(?<![\w.])(?:dynamicprompts)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

DYNAMICPROMPTS_HELP = [
    "# dynamicprompts - مكتبة dynamicprompts للغة APL",
]

_DYNAMICPROMPTS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _dynamicprompts_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in DYNAMICPROMPTS_CONSTS:
        return DYNAMICPROMPTS_CONSTS[word]
    if word in DYNAMICPROMPTS_FUNCS:
        return DYNAMICPROMPTS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def DYNAMICPROMPTS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _DYNAMICPROMPTS_TOKEN.sub(_dynamicprompts_replace, text)
