# -*- coding: utf-8 -*-
"""Books and their toolkits.

Each entry produces /<slug>/ and /<slug>/toolkit, in both languages. The
toolkit URL is printed inside the book with a QR code beside it, so once an
edition ships that path is permanent: it may be redirected later, never removed.

Everything here is taken from the book itself. Nothing about the content,
the counts or the audience is invented.
"""

BOOKS = [
{
  "slug": "win-engine",
  "cover": "assets/img/book/win-engine-cover.webp",
  "cover_w": 820, "cover_h": 1171,

  "title":    {"en": "The Win Engine", "ar": "The Win Engine"},
  "subtitle": {"en": "How to Find, Evaluate and Win Business Opportunities — Tenders, RFPs, "
                     "Proposals, Partnerships and AI-Powered Bidding",
               "ar": "كيف تلاقي فرص الشغل وتقيّمها وتكسبها — المناقصات وطلبات العروض "
                     "والعروض الفنية والشراكات والتقديم بمساعدة الذكاء الاصطناعي"},
  "edition":  {"en": "First edition · 2026", "ar": "الطبعة الأولى · 2026"},

  "lede": {
    "en": "A method for firms that bid for work and have no bid department — "
          "written for the consultancies, contractors, training firms, NGOs and "
          "agencies that want to stop guessing.",
    "ar": "منهج للشركات اللي بتقدّم على شغل ومعندهاش إدارة مناقصات — "
          "مكتوب لبيوت الاستشارات والمقاولين وشركات التدريب والجمعيات والوكالات "
          "اللي عايزة تبطّل تخمين."},

  "stats": [
    ({"en": "chapters", "ar": "فصل"}, "22"),
    ({"en": "parts",    "ar": "أجزاء"}, "8"),
    ({"en": "tools",    "ar": "أداة"}, "22"),
    ({"en": "figures &amp; tables", "ar": "شكل وجدول"}, "38"),
  ],

  "sections": [
    {"h": {"en": "What it is", "ar": "الكتاب ده إيه"},
     "p": {"en": [
       "Most books on bidding are written for firms that already have a capture "
       "organisation, a proposal centre and a colour-team calendar. This one is "
       "for everyone else, which is most of the market.",
       "It follows an opportunity from the first time anyone hears about it to the "
       "award letter, and it does it through one invented firm — DEW Consulting, "
       "sixteen people, good delivery, no system — which builds one over the course "
       "of the book, loses a bid in the middle, and wins the one that matters."],
       "ar": [
       "أغلب الكتب في المناقصات مكتوبة لشركات عندها إدارة متخصصة ومركز عروض وجدول "
       "مراجعات كامل. الكتاب ده مكتوب لكل اللي مش كده، وهم أغلب السوق.",
       "بيتابع الفرصة من أول مرة حد يسمع عنها لحد خطاب الترسية، ومن خلال شركة واحدة "
       "متخيّلة — DEW Consulting، ستاشر فرد، تنفيذ كويس، ومفيش نظام — بتبني نظام على "
       "مدار الكتاب، وبتخسر مناقصة في النص، وبتكسب اللي فارقة."]}},

    {"h": {"en": "Who it is for", "ar": "مكتوب لمين"},
     "items": [
       ({"en": "The owner or managing director", "ar": "صاحب الشركة أو المدير العام"},
        {"en": "who signs off every bid, and has a feeling rather than a number about whether the last five were worth doing.",
         "ar": "اللي بيعتمد كل عرض، وعنده إحساس مش رقم عن إذا كانت آخر خمس عروض كانت تستاهل ولا لأ."}),
       ({"en": "The business development lead", "ar": "مسؤول تطوير الأعمال"},
        {"en": "who inherited the job without inheriting a system — good at something adjacent, and nobody handed over a method.",
         "ar": "اللي ورث الوظيفة من غير ما يورث نظام — شاطر في حاجة قريبة، ومحدش سلّمه منهج."}),
       ({"en": "The technical director", "ar": "المدير الفني"},
        {"en": "who gets asked to write the methodology at eleven at night, two days before submission.",
         "ar": "اللي بيتطلب منه يكتب المنهجية الساعة حداشر بالليل، قبل التسليم بيومين."}),
       ({"en": "The proposal writer", "ar": "كاتب العروض"},
        {"en": "who can already write, and wants the system around the writing: how the tender is read, what is actually scored, and why a good document sometimes loses.",
         "ar": "اللي بيعرف يكتب أصلاً، وعايز النظام اللي حوالين الكتابة: المناقصة بتتقرا إزاي، وبيتحسب إيه فعلاً، وليه مستند كويس بيخسر أحيانًا."}),
     ]},

    {"h": {"en": "The eight parts", "ar": "الأجزاء التمانية"},
     "journey": [
       ({"en": "Discover",  "ar": "اكتشف"},  {"en": "The opportunity mindset — why business development is not sales, and how to build a radar.",
                                              "ar": "عقلية الفرصة — ليه تطوير الأعمال مش مبيعات، وإزاي تبني رادار للفرص."}),
       ({"en": "Evaluate",  "ar": "قيّم"},   {"en": "Find and qualify: opportunity intelligence, capture planning, and the bid/no-bid decision.",
                                              "ar": "اللقط والتأهيل: معلومات الفرصة، وتخطيط الاستحواذ، وقرار نقدّم ولا منقدّمش."}),
       ({"en": "Position",  "ar": "موضع نفسك"}, {"en": "Build your position before the tender exists — capability, evidence, partnerships.",
                                              "ar": "ابني موقعك قبل ما المناقصة تنزل — القدرات، والأدلة، والشراكات."}),
       ({"en": "Decode",    "ar": "فكّ الشفرة"}, {"en": "Read the tender the way the evaluation committee reads it.",
                                              "ar": "اقرا المناقصة بنفس طريقة لجنة التقييم."}),
       ({"en": "Build",     "ar": "ابنِ"},   {"en": "The technical proposal, proposal graphics, pricing, and the red team.",
                                              "ar": "العرض الفني، وجرافيك العرض، والتسعير، ومراجعة الفريق الأحمر."}),
       ({"en": "Win",       "ar": "اكسب"},   {"en": "Run the proposal like a project, then from submission to award.",
                                              "ar": "أدِر العرض كمشروع، وبعدين من التسليم للترسية."}),
       ({"en": "Automate",  "ar": "أتمِت"},  {"en": "The AI toolkit, the prompt framework, and the jobs worth automating properly.",
                                              "ar": "أدوات الذكاء الاصطناعي، وإطار البرومبت، والمهام اللي تستاهل أتمتة فعلاً."}),
       ({"en": "Improve",   "ar": "حسّن"},   {"en": "The pipeline and the learning loop — four numbers, counted the same way every quarter.",
                                              "ar": "خط الفرص وحلقة التعلّم — أربع أرقام، بتتحسب بنفس الطريقة كل ربع سنة."}),
     ]},

    {"h": {"en": "Five things repeat in every chapter", "ar": "خمس حاجات بتتكرر في كل فصل"},
     "items": [
       ({"en": "DEW Consulting", "ar": "DEW Consulting"},
        {"en": "One invented firm carries the whole book. Everything about them is fictional; the mechanics around them are not.",
         "ar": "شركة متخيّلة واحدة شايلة الكتاب كله. كل حاجة عنهم خيالية؛ والآليات اللي حواليهم لأ."}),
       ({"en": "The Action Plan", "ar": "خطة التنفيذ"},
        {"en": "Three to seven things to do this week.",
         "ar": "من تلات لسبع حاجات تعملها الأسبوع ده."}),
       ({"en": "The Tool", "ar": "الأداة"},
        {"en": "Most chapters end with one template, matrix or worksheet. The book shows it filled in; the Toolkit has it blank.",
         "ar": "أغلب الفصول بتنتهي بقالب أو مصفوفة أو ورقة عمل. الكتاب بيوريها متملية؛ والتولكيت فيها فاضية."}),
       ({"en": "Local variation", "ar": "الاختلاف المحلي"},
        {"en": "A boxed warning wherever a number or a formality differs by country or buyer type, with where to look yours up.",
         "ar": "تنبيه في بوكس في أي مكان بيختلف فيه رقم أو إجراء حسب البلد أو نوع الجهة، ومعاه مصدرك فين."}),
       ({"en": "What it cost me", "ar": "اللي كلّفني"},
        {"en": "Rare, and always the author's own — six or seven in the whole book, each a real failure told plainly.",
         "ar": "نادرة، ودايمًا من تجربة المؤلف — ست أو سبع مرات في الكتاب كله، كل واحدة فشل حقيقي متحكي بصراحة."}),
     ]},

    {"h": {"en": "One note on where you are", "ar": "ملاحظة عن مكانك"},
     "p": {"en": [
       "The method is country-agnostic. The paperwork is not. Registration requirements, "
       "bid bond percentages, tax treatment, sealing rules and challenge windows differ by "
       "country and by buyer, and getting them wrong ends bids — so wherever a figure is "
       "local rather than universal, the book says so and tells you where to find yours.",
       "It is written for the donor, United Nations and emerging-market public procurement "
       "world, and for the corporate and state buyers alongside them."],
       "ar": [
       "المنهج مش مرتبط ببلد. الورق مرتبط. شروط التسجيل، ونِسَب خطاب الضمان، والمعاملة "
       "الضريبية، وقواعد التشميع، ومُهل التظلّم بتختلف من بلد لبلد ومن جهة لجهة، والغلط فيها "
       "بينهي العرض — فأي رقم محلي مش عالمي، الكتاب بيقول كده وبيقولك تجيب بتاعك منين.",
       "مكتوب لعالم المشتريات العامة في المنح والأمم المتحدة والأسواق الناشئة، "
       "ومعاهم الجهات المشترية من الشركات والدولة."]}},
  ],
}
]
