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
               "ar": "كيف تكتشف فرص الأعمال وتقيّمها وتفوز بها — المناقصات وطلبات العروض "
                     "والعروض الفنية والشراكات والتقديم بمعاونة الذكاء الاصطناعي"},
  "edition":  {"en": "First edition · 2026", "ar": "الطبعة الأولى · 2026"},

  "lede": {
    "en": "A method for firms that bid for work and have no bid department — "
          "written for the consultancies, contractors, training firms, NGOs and "
          "agencies that want to stop guessing.",
    "ar": "منهجٌ للشركات التي تتقدّم إلى المناقصات ولا تملك إدارةً متخصّصة لها — "
          "كُتب لبيوت الاستشارات والمقاولين وشركات التدريب والمنظمات غير الحكومية "
          "والوكالات التي تريد أن تستبدل بالتخمين نظامًا."},

  "stats": [
    ({"en": "chapters", "ar": "فصلًا"}, "22"),
    ({"en": "parts",    "ar": "أجزاء"}, "8"),
    ({"en": "tools",    "ar": "أداة"}, "22"),
    ({"en": "figures &amp; tables", "ar": "شكلًا وجدولًا"}, "38"),
  ],

  # Retailers — filled in as each listing goes live. Empty ones are skipped,
  # so the page never shows a dead "buy" button.
  "retailers": [
    # ("Amazon",       "https://..."),
    # ("Google Books", "https://..."),
  ],

  "sections": [
    {"h": {"en": "What it is", "ar": "ما هذا الكتاب"},
     "p": {"en": [
       "Most books on bidding are written for firms that already have a capture "
       "organisation, a proposal centre and a colour-team calendar. This one is "
       "for everyone else, which is most of the market.",
       "It follows an opportunity from the first time anyone hears about it to the "
       "award letter, and it does it through one invented firm — DEW Consulting, "
       "sixteen people, good delivery, no system — which builds one over the course "
       "of the book, loses a bid in the middle, and wins the one that matters."],
       "ar": [
       "أغلب ما كُتب في المناقصات موجَّهٌ إلى شركات تملك إدارةً للاستحواذ ومركزًا "
       "للعروض وجدولًا كاملًا للمراجعات. وهذا الكتاب موجَّهٌ إلى مَن عداهم، وهم أغلب السوق.",
       "يتتبّع الفرصة من أول خبرٍ يُسمَع عنها إلى خطاب الترسية، من خلال شركة واحدة "
       "متخيَّلة — DEW Consulting، ستة عشر موظفًا، وتنفيذٌ جيّد، وبلا نظام — تبني "
       "نظامها على مدار الكتاب، وتخسر مناقصةً في منتصفه، وتفوز بالمناقصة التي تَعنيها."]}},

    {"h": {"en": "Who it is for", "ar": "لمن كُتب"},
     "items": [
       ({"en": "The owner or managing director", "ar": "صاحب الشركة أو المدير العام"},
        {"en": "who signs off every bid, and has a feeling rather than a number about whether the last five were worth doing.",
         "ar": "الذي يعتمد كل عرض، ولديه انطباعٌ لا رقم عمّا إذا كانت العروض الخمسة الأخيرة تستحقّ ما أُنفق عليها."}),
       ({"en": "The business development lead", "ar": "مسؤول تطوير الأعمال"},
        {"en": "who inherited the job without inheriting a system — good at something adjacent, and nobody handed over a method.",
         "ar": "الذي ورث المهمة ولم يرث معها نظامًا؛ أُسنِدت إليه لإجادته عملًا قريبًا منها، ولم يسلّمه أحدٌ منهجًا."}),
       ({"en": "The technical director", "ar": "المدير الفني"},
        {"en": "who gets asked to write the methodology at eleven at night, two days before submission.",
         "ar": "الذي يُطلَب منه كتابة المنهجية في الحادية عشرة ليلًا، قبل موعد التسليم بيومين."}),
       ({"en": "The proposal writer", "ar": "كاتب العروض"},
        {"en": "who can already write, and wants the system around the writing: how the tender is read, what is actually scored, and why a good document sometimes loses.",
         "ar": "الذي يُحسن الكتابة بالفعل، ويريد النظام المحيط بها: كيف تُقرأ المناقصة، وما الذي يُقيَّم فعلًا، ولماذا يخسر مستندٌ جيّدٌ أحيانًا."}),
     ]},

    {"h": {"en": "The eight parts", "ar": "الأجزاء الثمانية"},
     "journey": [
       ({"en": "Discover",  "ar": "الاكتشاف"},
        {"en": "The opportunity mindset — why business development is not sales, and how to build a radar.",
         "ar": "عقلية الفرصة — لماذا ليس تطوير الأعمال مبيعات، وكيف تبني رادارًا للفرص."}),
       ({"en": "Evaluate",  "ar": "التقييم"},
        {"en": "Find and qualify: opportunity intelligence, capture planning, and the bid/no-bid decision.",
         "ar": "الرصد والتأهيل: معلومات الفرصة، وتخطيط الاستحواذ، وقرار التقدّم من عدمه."}),
       ({"en": "Position",  "ar": "التموضع"},
        {"en": "Build your position before the tender exists — capability, evidence, partnerships.",
         "ar": "ابنِ موقعك قبل أن تُطرَح المناقصة — القدرات، والأدلة، والشراكات."}),
       ({"en": "Decode",    "ar": "فكّ الشفرة"},
        {"en": "Read the tender the way the evaluation committee reads it.",
         "ar": "اقرأ كرّاسة الشروط بالطريقة التي تقرأها بها لجنة التقييم."}),
       ({"en": "Build",     "ar": "البناء"},
        {"en": "The technical proposal, proposal graphics, pricing, and the red team.",
         "ar": "العرض الفني، ورسوم العرض، والتسعير، ومراجعة الفريق المضادّ."}),
       ({"en": "Win",       "ar": "الفوز"},
        {"en": "Run the proposal like a project, then from submission to award.",
         "ar": "أدِر إعداد العرض بوصفه مشروعًا، ثم من التسليم إلى الترسية."}),
       ({"en": "Automate",  "ar": "الأتمتة"},
        {"en": "The AI toolkit, the prompt framework, and the jobs worth automating properly.",
         "ar": "أدوات الذكاء الاصطناعي، وإطار كتابة الأوامر، والمهام التي يستحقّ أتمتتها."}),
       ({"en": "Improve",   "ar": "التحسين"},
        {"en": "The pipeline and the learning loop — four numbers, counted the same way every quarter.",
         "ar": "خطّ الفرص وحلقة التعلّم — أربعة أرقام تُحسَب بالطريقة نفسها كل ربع سنة."}),
     ]},

    {"h": {"en": "Five things repeat in every chapter", "ar": "خمسة عناصر تتكرّر في كل فصل"},
     "items": [
       ({"en": "DEW Consulting", "ar": "DEW Consulting"},
        {"en": "One invented firm carries the whole book. Everything about them is fictional; the mechanics around them are not.",
         "ar": "شركةٌ متخيَّلة واحدة تحمل الكتاب كلّه. كل ما يتعلّق بها خيال، والآليات من حولها ليست كذلك."}),
       ({"en": "The Action Plan", "ar": "خطة العمل"},
        {"en": "Three to seven things to do this week.",
         "ar": "من ثلاثة إلى سبعة إجراءات تُنفَّذ هذا الأسبوع."}),
       ({"en": "The Tool", "ar": "الأداة"},
        {"en": "Most chapters end with one template, matrix or worksheet. The book shows it filled in; the Toolkit has it blank.",
         "ar": "ينتهي أغلب الفصول بنموذج أو مصفوفة أو ورقة عمل. يعرضها الكتاب ممتلئة، وتأتي في حقيبة الأدوات فارغة."}),
       ({"en": "Local variation", "ar": "الاختلاف المحلي"},
        {"en": "A boxed warning wherever a number or a formality differs by country or buyer type, with where to look yours up.",
         "ar": "تنبيهٌ مؤطَّر عند كل رقم أو إجراء يختلف باختلاف البلد أو نوع الجهة المشترية، ومعه أين تجد ما يخصّك."}),
       ({"en": "What it cost me", "ar": "ما كلّفني"},
        {"en": "Rare, and always the author's own — six or seven in the whole book, each a real failure told plainly.",
         "ar": "نادرة، ومن تجربة المؤلف وحده — ستّ أو سبع مرات في الكتاب كلّه، كلٌّ منها إخفاقٌ حقيقي يُروى بصراحة."}),
     ]},

    {"h": {"en": "One note on where you are", "ar": "ملاحظة عن موقعك"},
     "p": {"en": [
       "The method is country-agnostic. The paperwork is not. Registration requirements, "
       "bid bond percentages, tax treatment, sealing rules and challenge windows differ by "
       "country and by buyer, and getting them wrong ends bids — so wherever a figure is "
       "local rather than universal, the book says so and tells you where to find yours.",
       "It is written for the donor, United Nations and emerging-market public procurement "
       "world, and for the corporate and state buyers alongside them."],
       "ar": [
       "المنهج لا يرتبط ببلد، أمّا الإجراءات فترتبط. فشروط التسجيل، ونسب خطابات الضمان، "
       "والمعالجة الضريبية، وقواعد الإغلاق، ومُهَل التظلّم تختلف من بلد إلى آخر ومن جهة "
       "إلى أخرى، والخطأ فيها يُنهي العرض — ولذلك يُشار في الكتاب إلى كل رقم محلّي لا "
       "عالمي، ومعه موضع الرجوع إلى ما يخصّك.",
       "كُتب الكتاب لعالم المشتريات العامة في جهات المنح والأمم المتحدة والأسواق الناشئة، "
       "ولمن يجاورها من جهات الشراء في الشركات والدولة."]}},
  ],

}
]
