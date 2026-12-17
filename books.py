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
  "cover_w": 820, "cover_h": 1172,

  "title":    {"en": "The Win Engine", "ar": "The Win Engine"},
  "subtitle": {"en": "How to Find, Evaluate and Win Business Opportunities — Tenders, RFPs, "
                     "Proposals and Partnerships, with AI Used Safely",
               "ar": "كيف تكتشف فرص الأعمال وتقيّمها وتفوز بها — المناقصات وطلبات العروض "
                     "والعروض الفنية والشراكات، مع استخدام آمن للذكاء الاصطناعي"},
  "edition":  {"en": "First edition · 2027", "ar": "الطبعة الأولى · 2027"},

  "lede": {
    "en": "A system for firms that bid for work and have no bid department — "
          "written for the consultancies, contractors, training firms, NGOs and "
          "agencies that bid to UN agencies, donors, governments and corporates, "
          "and want to stop guessing.",
    "ar": "نظامٌ للشركات التي تتقدّم إلى المناقصات ولا تملك إدارةً متخصّصة لها — "
          "كُتب لبيوت الاستشارات والمقاولين وشركات التدريب والمنظمات غير الحكومية "
          "والوكالات التي تتقدّم لوكالات الأمم المتحدة وجهات المنح والحكومات والشركات، "
          "وتريد أن تستبدل بالتخمين نظامًا."},

  "stats": [
    ({"en": "pages",    "ar": "صفحة"}, "256"),
    ({"en": "chapters", "ar": "فصلًا"}, "25"),
    ({"en": "parts",    "ar": "أجزاء"}, "5"),
    ({"en": "tools",    "ar": "أداة"}, "25"),
    ({"en": "figures &amp; tables", "ar": "شكلًا وجدولًا"}, "32"),
  ],

  # Retailers — filled in as each listing goes live. Empty ones are skipped,
  # so the page never shows a dead "buy" button.
  "retailers": [
    ({"en": "Amazon (Kindle)", "ar": "أمازون (كيندل)"},
     "https://www.amazon.com/dp/B0HWG5G78N"),
    ({"en": "Amazon (Paperback)", "ar": "أمازون (نسخة ورقية)"},
     "https://www.amazon.com/dp/B0HWGN14MG"),
    # ("Google Play",  "https://..."),   # add when the Google listing goes live
  ],

  "sections": [
    {"h": {"en": "What it is", "ar": "ما هذا الكتاب"},
     "p": {"en": [
       "Most books on bidding are written for firms that already have a capture "
       "organisation, a proposal centre and a review calendar. This one is for "
       "everyone else, which is most of the market.",
       "It is a system, not a set of tips. It runs from the week before you know an "
       "opportunity exists to the week after the award, and it assumes you have no bid "
       "department, no template library and no spare fortnight.",
       "It follows one year in the life of a small, invented firm — GHSM Consulting. "
       "Maya joins in January as its entire tenders department and leaves in December "
       "with a system the firm can run without her. Along the way she bids to UNICEF, "
       "UNDP, UNOPS, UNHCR, UNIDO and GIZ, compares their rules with those of the UK, "
       "the European Union and the United States, wins some and loses some — and loses "
       "the biggest one before anybody reads a word of it."],
       "ar": [
       "أغلب ما كُتب في المناقصات موجَّهٌ إلى شركات تملك إدارةً للاستحواذ ومركزًا "
       "للعروض وجدولًا كاملًا للمراجعات. وهذا الكتاب موجَّهٌ إلى مَن عداهم، وهم أغلب السوق.",
       "إنه نظام، لا مجموعة نصائح. يمتدّ من الأسبوع الذي يسبق علمك بوجود الفرصة إلى "
       "الأسبوع الذي يلي الترسية، ويفترض أنك بلا إدارة عروض، وبلا مكتبة نماذج، وبلا "
       "أسبوعين فائضين.",
       "يتتبّع عامًا واحدًا في حياة شركة صغيرة متخيَّلة — GHSM Consulting. تنضمّ مايا "
       "إليها في يناير بوصفها قسم المناقصات كلّه، وتغادرها في ديسمبر وقد تركت نظامًا "
       "تستطيع الشركة تشغيله من دونها. وفي الطريق تتقدّم إلى اليونيسف وبرنامج الأمم "
       "المتحدة الإنمائي ومكتب الأمم المتحدة لخدمات المشاريع والمفوضية السامية لشؤون "
       "اللاجئين واليونيدو والوكالة الألمانية للتعاون الدولي (GIZ)، وتقارن قواعدها "
       "بقواعد المملكة المتحدة والاتحاد الأوروبي والولايات المتحدة، فتفوز ببعضها "
       "وتخسر بعضها — وتخسر أكبرها قبل أن يقرأ أحدٌ منها كلمة."]}},

    {"h": {"en": "Who it is for", "ar": "لمن كُتب"},
     "items": [
       ({"en": "The owner or managing director", "ar": "صاحب الشركة أو المدير العام"},
        {"en": "who signs off every bid, and has a feeling rather than a number about whether the last five were worth doing.",
         "ar": "الذي يعتمد كل عرض، ولديه انطباعٌ لا رقم عمّا إذا كانت العروض الخمسة الأخيرة تستحقّ ما أُنفق عليها."}),
       ({"en": "The business development lead", "ar": "مسؤول تطوير الأعمال"},
        {"en": "who inherited the job without inheriting a system — good at something next to it, and nobody handed over a method.",
         "ar": "الذي ورث المهمة ولم يرث معها نظامًا؛ أُسنِدت إليه لإجادته عملًا قريبًا منها، ولم يسلّمه أحدٌ منهجًا."}),
       ({"en": "The technical director", "ar": "المدير الفني"},
        {"en": "who gets asked to write the methodology at eleven at night, two days before submission.",
         "ar": "الذي يُطلَب منه كتابة المنهجية في الحادية عشرة ليلًا، قبل موعد التسليم بيومين."}),
       ({"en": "The proposal writer", "ar": "كاتب العروض"},
        {"en": "who can already write, and wants the system around the writing: how the tender is read, what is actually scored, and why a good document sometimes loses.",
         "ar": "الذي يُحسن الكتابة بالفعل، ويريد النظام المحيط بها: كيف تُقرأ المناقصة، وما الذي يُقيَّم فعلًا، ولماذا يخسر مستندٌ جيّدٌ أحيانًا."}),
     ]},

    {"h": {"en": "The five parts", "ar": "الأجزاء الخمسة"},
     "journey": [
       ({"en": "Understand the tender", "ar": "افهم المناقصة"},
        {"en": "What a tender is, who buys and where they publish — the UN Global Marketplace and the portals behind it — and how to build a radar that finds opportunities early.",
         "ar": "ما المناقصة، ومن يشتري وأين يُعلن — بوابة الأمم المتحدة العالمية للمشتريات (UNGM) والبوابات التي خلفها — وكيف تبني رادارًا يلتقط الفرص مبكرًا."}),
       ({"en": "Choose the right tender", "ar": "اختر المناقصة الصحيحة"},
        {"en": "Researching an opportunity, the signals before a tender exists, and the bid/no-bid decision: gates first, then a score.",
         "ar": "البحث في الفرصة، والإشارات التي تسبق طرح المناقصة، وقرار التقدّم من عدمه: البوّابات أولًا، ثم الدرجات."}),
       ({"en": "How competitions work", "ar": "كيف تُدار المنافسات"},
        {"en": "The methods buyers use to choose a winner, long-term agreements and call-offs, getting registered, and reading the tender documents in four passes.",
         "ar": "الطرق التي تختار بها الجهات الفائز، والاتفاقيات طويلة الأجل وأوامر الشراء تحتها، والتسجيل، وقراءة وثائق المناقصة في أربع مرّات."}),
       ({"en": "Build the bid", "ar": "ابنِ العرض"},
        {"en": "The library, past work, partners, the compliance matrix, win themes, writing for the scoring sheet, graphics, pricing under the buyer's formula, running the bid, AI and review.",
         "ar": "المكتبة، والخبرات السابقة، والشركاء، ومصفوفة الامتثال، ورسائل الفوز، والكتابة لورقة التقييم، والرسوم، والتسعير وفق معادلة الجهة، وإدارة العرض، والذكاء الاصطناعي، والمراجعة."}),
       ({"en": "Win or lose", "ar": "الفوز أو الخسارة"},
        {"en": "What a loss teaches, what happens after submission, what to do when you win — and the record that makes a firm better every year.",
         "ar": "ما تعلّمه الخسارة، وما يحدث بعد التسليم، وماذا تفعل حين تفوز — والسجلّ الذي يجعل الشركة أفضل كل عام."}),
     ]},

    {"h": {"en": "One note on the stories", "ar": "ملاحظة عن القصص"},
     "p": {"en": [
       "The firm and the people in the book are fictional. The organisations, portals "
       "and rules are real, and are named so that readers can find them — every rule "
       "and figure comes from published law, official guidance or a real tender document. "
       "The book is not affiliated with or endorsed by the United Nations, UNICEF or any "
       "organisation named in it, and every mistake in the story is the firm's own.",
       "Rules change. Registration requirements, bid securities, deadlines and challenge "
       "windows differ by buyer and by country, so wherever a figure is local rather than "
       "universal, the book says so and tells you where to find yours."],
       "ar": [
       "الشركة والأشخاص في الكتاب من نسج الخيال. أمّا الجهات والبوابات والقواعد فحقيقية، "
       "وتُذكر بأسمائها ليجدها القارئ — فكل قاعدة ورقم مأخوذٌ من قانون منشور أو إرشاد "
       "رسمي أو وثيقة مناقصة حقيقية. والكتاب غير تابع للأمم المتحدة أو اليونيسف أو أي "
       "جهة مذكورة فيه ولا يحظى باعتمادها، وكل خطأ في القصة هو خطأ الشركة وحدها.",
       "القواعد تتغيّر. فشروط التسجيل وخطابات الضمان والمواعيد ومُهَل التظلّم تختلف من "
       "جهة إلى أخرى ومن بلد إلى آخر، ولذلك يُشار في الكتاب إلى كل رقم محلّي لا عالمي، "
       "ومعه موضع الرجوع إلى ما يخصّك."]}},
  ],

}
]
