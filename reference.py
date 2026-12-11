# -*- coding: utf-8 -*-
"""Reference pages from the toolkit's reference shelf.

These two are the toolkit's only reference documents, and reference is what
people search for and link to — so they are pages, with the DOCX beside them,
rather than downloads alone.

The Arabic is not a translation of the English definition. Each term carries
the word an Arab buyer actually writes in a tender — Egypt's Law 182/2018
vocabulary where it applies — because that is the phrase somebody types into
a search box at eleven at night with a submission due.
"""

GLOSSARY = {
  "slug": "glossary",
  "doc":  "assets/toolkit/09-reference/R2_Glossary.docx",
  "title": {"en": "Glossary of tender terms",
            "ar": "معجم مصطلحات المناقصات"},
  "lede": {"en": "The words that appear in tender documents and mean something specific — "
                 "not what they mean in ordinary business English.",
           "ar": "الكلمات التي ترد في وثائق المناقصات ولها معنًى محدَّد، يختلف عن معناها "
                 "في لغة الأعمال العادية."},
  "note": {"en": "Where a term means different things to different buyers, that is said. When "
                 "in doubt, the tender document's own definitions section outranks everything here.",
           "ar": "حيثما اختلف معنى المصطلح من جهة إلى أخرى، أُشير إلى ذلك. وعند الشك، "
                 "فقسم التعريفات في وثيقة المناقصة نفسها هو المرجع فوق كل ما هنا."},

  "groups": [
    {"t": {"en": "The documents", "ar": "الوثائق"}, "terms": [
      ("ITB / ITT", "كرّاسة الشروط والمواصفات / الدعوة إلى المناقصة",
       "Instructions to bidders, or invitation to tender. The procedural rules: how to submit, in what form, by when. Read before the scope of work, every time.",
       "تعليمات مقدّمي العطاءات أو الدعوة إلى المناقصة. القواعد الإجرائية: كيف تُقدّم، وبأي شكل، وفي أي موعد. تُقرأ قبل نطاق العمل، في كل مرة."),
      ("ToR", "الشروط المرجعية",
       "Terms of reference. What is to be delivered. For services, usually the longest document and the one bidders read first — which is the wrong order.",
       "ما المطلوب تسليمه. في الخدمات تكون عادةً أطول وثيقة، وأول ما يقرؤه المتقدّمون — وهذا ترتيب خاطئ."),
      ("RFP / RFQ / RFB", "طلب عروض / طلب أسعار / طلب عطاءات",
       "Request for proposals, quotations or bids. Broadly: proposals where approach matters, quotations where price alone decides, bids for defined goods or works.",
       "على وجه العموم: العروض حين يهمّ الأسلوب، والأسعار حين يحسم السعر وحده، والعطاءات للتوريدات أو الأعمال المحدَّدة."),
      ("EOI", "إبداء الاهتمام",
       "Expression of interest. Usually a shortlisting step before the real tender. Treat the shortlist as the competition it is.",
       "خطوة لإعداد القائمة القصيرة قبل المناقصة الفعلية. تعامل مع القائمة القصيرة على أنها منافسة، لأنها كذلك."),
      ("Addendum / amendment", "ملحق / تعديل",
       "A formal change to the tender after publication. Binding. If you did not see it, you bid on the wrong document — which is why somebody must own checking the portal.",
       "تغيير رسمي على المناقصة بعد نشرها، وهو مُلزِم. إن فاتك، فقد تقدّمت على وثيقة خاطئة — ولهذا يجب أن يكون متابعة البوابة مسؤولية شخص بعينه."),
      ("Clarification", "استيضاح",
       "A question to the buyer and its published answer. The answers go to every bidder, including the one you were trying not to help.",
       "سؤال إلى الجهة المشترية وإجابته المنشورة. والإجابات تصل إلى كل المتقدّمين، ومنهم من كنت تتجنّب إفادته."),
    ]},
    {"t": {"en": "Money and security", "ar": "المال والضمانات"}, "terms": [
      ("Bid security / bid bond / provisional guarantee", "التأمين الابتدائي / خطاب ضمان دخول المناقصة",
       "A guarantee that you will not withdraw your bid or refuse to sign. Usually a stated percentage of the estimated value, so it also tells you roughly what the buyer expects to spend.",
       "ضمان بألّا تسحب عرضك أو تمتنع عن التوقيع. وعادةً نسبة معلنة من القيمة التقديرية ، ولذلك يدلّك تقريبًا على ما تتوقّع الجهة إنفاقه."),
      ("Performance guarantee / performance bond", "التأمين النهائي / خطاب ضمان حسن التنفيذ",
       "A guarantee issued after award, against delivery. Larger than the bid security, and it ties up facility for the life of the contract.",
       "ضمان يُصدَر بعد الترسية مقابل التنفيذ. أكبر من التأمين الابتدائي، ويُجمِّد جزءًا من تسهيلاتك طوال مدة العقد."),
      ("Advance payment guarantee", "خطاب ضمان الدفعة المقدّمة",
       "A guarantee against money paid before work is done. Usually equal to the advance.",
       "ضمان مقابل مبلغ يُدفَع قبل تنفيذ العمل. وعادةً بقيمة الدفعة نفسها."),
      ("Retention", "محتجَز ضمان الأعمال",
       "A percentage of each payment held back until final acceptance. Affects cash flow for the whole contract, not just the end of it.",
       "نسبة تُحتجَز من كل دفعة حتى الاستلام النهائي. تؤثّر على السيولة طوال العقد، لا في آخره فقط."),
      ("Price schedule / bill of quantities", "جدول الأسعار / جدول الكميات",
       "The buyer's own pricing template. Alter its structure and you can be rejected for non-compliance, however good your arithmetic.",
       "نموذج التسعير الخاص بالجهة. إن غيّرت بنيته جاز استبعادك لعدم المطابقة، مهما كان حسابك سليمًا."),
      ("Arithmetic correction", "تصحيح الأخطاء الحسابية",
       "The buyer's right to correct your own sums, usually with the unit rate prevailing over the total. Your typing error becomes a binding price.",
       "حقّ الجهة في تصحيح حساباتك، ويُرجَّح سعر الوحدة على الإجمالي عادةً. فيصير خطأٌ مطبعيٌّ عندك سعرًا مُلزِمًا."),
    ]},
    {"t": {"en": "How you are judged", "ar": "كيف تُقيَّم"}, "terms": [
      ("Mandatory / pass-fail", "شرط جوهري / يُستوفى أو يُستبعَد",
       "Met or not met. No points. One miss ends the bid, whatever the rest of it says.",
       "إمّا مستوفًى وإمّا لا. بلا درجات. وإخلالٌ واحد يُنهي العرض مهما كان باقيه."),
      ("Technical threshold", "الحد الأدنى للدرجة الفنية",
       "A score you must reach before your price is opened at all. Above it, extra technical quality may be worth nothing — read the selection clause to find out.",
       "درجة يجب بلوغها قبل أن يُفتَح مظروفك المالي أصلًا. وفوقها قد لا تساوي الجودة الفنية الزائدة شيئًا — اقرأ بند الاختيار لتعرف."),
      ("Lowest compliant price", "أقل الأسعار المطابقة",
       "Price decides among everyone who passes. Everything written above the compliance line earns nothing.",
       "السعر يحسم بين كل من اجتاز. وكل ما كُتب فوق خط المطابقة لا يكسب شيئًا."),
      ("Weighted / combined scoring", "التقييم المرجّح",
       "Technical and financial scores combined by stated weights. The financial score is usually 100 × (lowest price ÷ your price), which caps what a discount can buy you.",
       "تُجمَع الدرجتان الفنية والمالية بأوزان معلنة. والدرجة المالية عادةً 100 × (أقل سعر ÷ سعرك)، وهذا يضع سقفًا لما يشتريه الخصم."),
      ("Substantially responsive", "مطابق جوهريًا",
       "Complies with the tender in all material respects. The phrase that lets a buyer reject you for something you thought was minor.",
       "مطابق للمناقصة في كل جوانبها الجوهرية. وهي العبارة التي تتيح للجهة استبعادك لأمرٍ حسبته هيّنًا."),
      ("Abnormally low", "سعر غير معقول الانخفاض",
       "A price the buyer considers too low to be credible. Can be rejected, or you can be asked to justify it.",
       "سعر تراه الجهة أقل من أن يكون جادًّا. وقد يُستبعَد، أو يُطلَب منك تبريره."),
    ]},
    {"t": {"en": "Who is bidding", "ar": "من يتقدّم"}, "terms": [
      ("Consortium / joint venture", "ائتلاف / مشروع مشترك",
       "Two or more firms bidding together. Check whether liability is joint and several — it usually is, and it means you can be pursued for all of it.",
       "شركتان أو أكثر تتقدّمان معًا. تحقّق هل المسؤولية تضامنية — وهي كذلك غالبًا، ومعناها أنه يمكن الرجوع عليك بالكامل."),
      ("Lead partner", "الشريك القائد",
       "The one who signs with the buyer and carries the relationship. Not necessarily the one doing most of the work.",
       "من يوقّع مع الجهة ويحمل العلاقة. وليس بالضرورة من ينفّذ أكبر قدر من العمل."),
      ("Subcontractor", "مقاول من الباطن",
       "Contracted by you, not by the buyer. Many tenders cap the share that may be subcontracted without prior written approval.",
       "متعاقد معك أنت لا مع الجهة. وكثير من المناقصات تضع سقفًا لما يجوز إسناده من الباطن دون موافقة كتابية مسبقة."),
      ("Incumbent", "المورّد الحالي",
       "The firm currently holding the work. Has information you do not and a record you can sometimes read in a published evaluation.",
       "الشركة القائمة على العمل حاليًا. لديها معلومات ليست لديك، وسجلٌّ قد تقرؤه أحيانًا في تقييم منشور."),
      ("Debarment / exclusion", "الحظر / الاستبعاد",
       "A formal bar on bidding, imposed by a buyer or a bank. Applies to your partners too, so screen them before you sign anything.",
       "منع رسمي من التقدّم تفرضه جهة أو بنك. ويسري على شركائك أيضًا، فافحصهم قبل أن توقّع أي شيء."),
    ]},
    {"t": {"en": "After submission", "ar": "بعد التسليم"}, "terms": [
      ("Bid validity", "مدة سريان العرض",
       "How long your offer stands. If the buyer asks to extend it, your guarantee must usually be extended too, and that takes time.",
       "المدة التي يظل عرضك قائمًا خلالها. وإن طلبت الجهة مدّها، لزم عادةً مدّ خطاب الضمان معها، وذلك يستغرق وقتًا."),
      ("Standstill period", "فترة التوقّف",
       "A pause between notifying the award and signing, during which unsuccessful bidders may challenge.",
       "مهلة بين إخطار الترسية والتوقيع، يجوز خلالها لمن لم يفز أن يتظلّم."),
      ("Debrief", "الإفادة بنتيجة التقييم",
       "The buyer's explanation of how you scored. Request it whichever way the result goes, inside the window, in writing.",
       "بيان الجهة لكيفية تقييمك. اطلبه مهما كانت النتيجة، داخل المهلة، وكتابةً."),
      ("BAFO", "أفضل وآخر عرض",
       "Best and final offer. A second round of pricing after evaluation. Not every regime allows it.",
       "جولة تسعير ثانية بعد التقييم. ولا تسمح بها كل الأنظمة."),
      ("Framework agreement", "اتفاقية إطارية",
       "A standing arrangement that pre-qualifies suppliers for call-offs over a term. Miss the competition and you are out for the whole term.",
       "ترتيب قائم يؤهّل موردين مسبقًا لأوامر شراء على مدى مدة. وإن فاتتك المنافسة خرجت طوال المدة كلها."),
    ]},
  ],
}

SOURCES = {
  "slug": "where-tenders-are-published",
  "doc":  "assets/toolkit/09-reference/R1_Where_Tenders_Are_Published.docx",
  "title": {"en": "Where tenders are published",
            "ar": "أين تُنشر المناقصات"},
  "lede": {"en": "A directory of the places that actually publish, by buyer type — not a list "
                 "of aggregators that resell what is already free.",
           "ar": "دليل بالجهات التي تنشر فعلًا، مرتَّبًا بنوع الجهة المشترية — لا قائمة "
                 "بوسطاء يعيدون بيع ما هو منشور مجانًا بالفعل."},
  "intro": {"en": [
      "Three things make a source list useful, and most published lists have none of them. "
      "First: the page that holds the notices, not the organisation's home page. Second: what "
      "else that source publishes — award records and forward plans are worth more than the "
      "notices. Third: how often it is worth checking, because a daily check on an annual "
      "source is wasted time.",
      "Portals move. If an address has changed, search for the organisation's name plus "
      "“procurement notices” rather than trusting a link you have had for two years.",
      "Two warnings. Most commercial tender aggregators resell notices published free on the "
      "portals below; before paying one, check whether it covers anything you could not reach "
      "yourself. And registration is not the same as eligibility."],
    "ar": [
      "ثلاثة أمور تجعل قائمة المصادر مفيدة، وأغلب القوائم المنشورة تخلو منها جميعًا. "
      "الأول: الصفحة التي تحمل الإعلانات نفسها، لا الصفحة الرئيسية للجهة. والثاني: ماذا ينشر "
      "ذلك المصدر غير الإعلانات — فسجلّات الترسية والخطط المستقبلية أثمن من الإعلانات. "
      "والثالث: كل كم يستحقّ أن يُراجَع، لأن مراجعة يومية لمصدر سنوي وقتٌ مُهدَر.",
      "البوّابات تتغيّر. فإن تغيّر عنوان، ابحث باسم الجهة مع عبارة «إعلانات المشتريات» بدل "
      "الاعتماد على رابط عندك منذ سنتين.",
      "تحذيران. أغلب مواقع تجميع المناقصات التجارية تعيد بيع إعلانات منشورة مجانًا على "
      "البوّابات أدناه؛ فقبل أن تدفع لأحدها، تحقّق هل يغطّي شيئًا لا تصل إليه بنفسك. "
      "والتسجيل ليس هو الأهلية."]},

  "groups": [
    {"t": {"en": "UN agencies", "ar": "وكالات الأمم المتحدة"}, "rows": [
      ("UNGM", "https://www.ungm.org",
       "The common procurement portal of the UN system. One registration reaches most agencies. Tender notices and a category alert service. Contract awards are published here too.",
       "بوّابة المشتريات المشتركة لمنظومة الأمم المتحدة. تسجيل واحد يصل إلى معظم الوكالات. إعلانات المناقصات وخدمة تنبيهات بالفئة. وتُنشر هنا أيضًا عقود الترسية.",
       {"en": "Daily, or subscribe to the alert", "ar": "يوميًا، أو اشترك في التنبيهات"}),
      ("UN Development Business", "https://devbusiness.un.org",
       "Notices and contract awards for development-bank and UN-financed projects, plus operational summaries at the earliest stages. Subscription.",
       "إعلانات وعقود ترسية لمشروعات تموّلها بنوك التنمية والأمم المتحدة، ومعها ملخّصات تشغيلية في أبكر المراحل. باشتراك.",
       {"en": "Weekly", "ar": "أسبوعيًا"}),
      ("The agency's own supplier page", None,
       "Several agencies run a separate supplier portal alongside UNGM and require registration on both. Find the one for the agencies you target.",
       "عدة وكالات تدير بوّابة موردين مستقلة إلى جانب UNGM وتشترط التسجيل في الاثنتين. ابحث عن بوّابة الوكالات التي تستهدفها.",
       {"en": "Once, then on renewal", "ar": "مرة، ثم عند التجديد"}),
    ]},
    {"t": {"en": "Development banks", "ar": "بنوك التنمية"},
     "warn": {"en": "These regimes have their own procurement rules, which differ from each "
                    "other and from national law. Read the bank's own framework before your "
                    "first bid into one.",
              "ar": "لهذه الجهات أنظمة مشتريات خاصة بها، تختلف فيما بينها وعن القانون الوطني. "
                    "اقرأ إطار البنك نفسه قبل أول تقدّم لديه."},
     "rows": [
      ("World Bank", "https://projects.worldbank.org",
       "Procurement notices, general procurement notices, requests for expressions of interest and project documents. Email alerts can be filtered by country and category.",
       "إعلانات المشتريات، والإعلانات العامة، وطلبات إبداء الاهتمام، ووثائق المشروعات. ويمكن تصفية تنبيهات البريد بالبلد والفئة.",
       {"en": "Subscribe; sweep weekly", "ar": "اشترك، وراجع أسبوعيًا"}),
      ("EBRD — ECEPP", None,
       "Procurement for EBRD-financed contracts is conducted through the EBRD Client eProcurement Portal, and notices posted by EBRD clients are published only there.",
       "تتم مشتريات العقود الممولة من البنك عبر بوّابة المشتريات الإلكترونية لعملائه، ولا تُنشر إعلانات عملائه إلا هناك.",
       {"en": "Register once; sweep weekly", "ar": "سجّل مرة، وراجع أسبوعيًا"}),
      ("African Development Bank", None,
       "General and specific procurement notices, and expressions of interest, on the bank's own procurement pages.",
       "إعلانات مشتريات عامة ومحدَّدة، وطلبات إبداء اهتمام، على صفحات المشتريات لدى البنك.",
       {"en": "Weekly", "ar": "أسبوعيًا"}),
      ("Islamic Development Bank", None,
       "General and specific procurement notices by country, with a separate consultants portal.",
       "إعلانات مشتريات عامة ومحدَّدة بحسب البلد، ومعها بوّابة مستقلة للاستشاريين.",
       {"en": "Weekly", "ar": "أسبوعيًا"}),
    ]},
    {"t": {"en": "National public buyers", "ar": "الجهات العامة الوطنية"}, "rows": [
      ("Your country's public procurement portal", "https://etenders.gov.eg",
       "In Egypt, the portal defined in Law 182 of 2018 — etenders.gov.eg — carries notices from ministries, governorates and public entities. Equivalents exist in most countries; find the one named in your own procurement law rather than a commercial mirror.",
       "في مصر، البوّابة المنصوص عليها في القانون 182 لسنة 2018 — etenders.gov.eg — تحمل إعلانات الوزارات والمحافظات والجهات العامة. ولها نظائر في معظم الدول؛ ابحث عن المنصوص عليها في قانون المشتريات عندك لا عن نسخة تجارية.",
       {"en": "Daily", "ar": "يوميًا"}),
      ("The official gazette", None,
       "Many procurement laws still require publication in the gazette as well as online, and occasionally it carries something the portal does not.",
       "ما زالت قوانين مشتريات كثيرة تشترط النشر في الجريدة الرسمية إلى جانب الإنترنت، وقد تحمل أحيانًا ما لا تحمله البوّابة.",
       {"en": "Weekly", "ar": "أسبوعيًا"}),
      ("The buyer's own website", None,
       "Large buyers publish their own notices, and sometimes their forward plans, before anything reaches the central portal.",
       "الجهات الكبيرة تنشر إعلاناتها، وأحيانًا خططها المستقبلية، قبل أن يصل شيء إلى البوّابة المركزية.",
       {"en": "Weekly, for named targets", "ar": "أسبوعيًا، لجهاتك المستهدَفة"}),
    ]},
    {"t": {"en": "Bilateral donors and INGOs", "ar": "الجهات المانحة والمنظمات الدولية"}, "rows": [
      ("The donor's country office page", None,
       "Local calls for proposals are often published only on the country office page, never centrally. This is the source most bidders miss.",
       "كثيرًا ما تُنشر الدعوات المحلية لتقديم العروض على صفحة المكتب القُطري وحدها، ولا تُنشر مركزيًا أبدًا. وهذا المصدر هو أكثر ما يفوت المتقدّمين.",
       {"en": "Weekly", "ar": "أسبوعيًا"}),
      ("The INGO's procurement or partnership page", None,
       "Tenders, calls for proposals and framework competitions. Framework competitions are the ones worth a reminder — miss one and you are locked out for its whole term.",
       "مناقصات ودعوات لتقديم العروض ومنافسات اتفاقيات إطارية. والمنافسات الإطارية تستحقّ تذكيرًا مؤرَّخًا — إن فاتتك واحدة خرجت طوال مدتها.",
       {"en": "Weekly, plus a dated reminder", "ar": "أسبوعيًا، مع تذكير مؤرَّخ"}),
      ("Published evaluations", None,
       "Mid-term and final evaluations of predecessor programmes. Not a tender source — the single best intelligence source there is.",
       "تقييمات منتصف المدة والتقييمات النهائية للبرامج السابقة. ليست مصدر مناقصات — بل أفضل مصدر معلومات على الإطلاق.",
       {"en": "Before every bid", "ar": "قبل كل عرض"}),
    ]},
  ],
}


SKILL_PAGE = {
  "slug": "claude-skill",
  "doc":  "assets/toolkit/10-claude-skill/SKILL.md",
  "doc2": "assets/toolkit/10-claude-skill/README.txt",
  "title": {"en": "The Win Engine skill for Claude",
            "ar": "مهارة The Win Engine لـClaude"},
  "lede": {"en": "A skill file that teaches Claude the method in the book, so it applies it to "
                 "your actual tender instead of giving generic proposal advice.",
           "ar": "ملف مهارة يُعلِّم Claude منهج الكتاب، فيطبّقه على مناقصتك أنت بدلًا من أن "
                 "يعطيك نصائح عامة عن كتابة العروض."},
  "body": {"en": [
      "With it installed, you can say “I've got a tender pack, where do I start” and Claude "
      "will run the four passes in the right order, quote clauses instead of inventing them, "
      "mark what it could not find as NOT STATED, and tell you which parts you still have to "
      "verify yourself.",
      "It also refuses one thing on purpose: it will not draft a message to a person you are "
      "building a relationship with. Those messages are read closely by one person, and generic wording does the most damage there."],
    "ar": [
      "بعد تثبيتها تستطيع أن تقول «عندي كرّاسة مناقصة، أبدأ من أين؟» فيجري Claude القراءات "
      "الأربع بترتيبها الصحيح، ويقتبس البنود بدل أن يخترعها، ويضع علامة «غير مذكور» على ما لم "
      "يجده، ويخبرك بما يبقى عليك أنت التحقّق منه.",
      "وترفض شيئًا واحدًا عن عمد: لن تصوغ رسالة إلى شخص تبني معه علاقة. فهذا نوع الرسائل "
      "الذي يقرؤه شخص واحد بعناية، وفيه تضرّ الصياغة العامة أكثر من أي مكان آخر."]},
  "install": [
    ({"en": "Claude apps and claude.ai", "ar": "تطبيقات Claude وclaude.ai"},
     {"en": "Settings → Capabilities → Skills → upload SKILL.md. Wording varies between versions; look for Skills.",
      "ar": "الإعدادات ← القدرات ← المهارات ← ارفع ملف SKILL.md. والصياغة تختلف بين الإصدارات؛ ابحث عن «المهارات»."}),
    ({"en": "Claude Code", "ar": "Claude Code"},
     {"en": "Put the file at .claude/skills/win-engine/SKILL.md in your project, or in ~/.claude/skills/win-engine/SKILL.md to have it everywhere.",
      "ar": "ضع الملف في ‎.claude/skills/win-engine/SKILL.md داخل مشروعك، أو في ‎~/.claude/skills/win-engine/SKILL.md ليعمل في كل مكان."}),
    ({"en": "Any other assistant", "ar": "أي مساعد آخر"},
     {"en": "SKILL.md is plain text. Open it, copy the whole thing, and paste it at the start of a conversation as your instructions. You lose the automatic triggering and keep the method.",
      "ar": "الملف نصّ عادي. افتحه وانسخه كاملًا والصقه في أول المحادثة بوصفه تعليماتك. تفقد التشغيل التلقائي وتبقى معك الطريقة."}),
  ],
  "limits": {"en": "It does not decide whether to bid, price anything, contact anyone, or submit. "
                   "Those are decisions and relationships. It reads, extracts, drafts and "
                   "criticises — and everything it produces is something you read before "
                   "anything irreversible happens.",
             "ar": "لا تقرّر التقدّم من عدمه، ولا تسعّر، ولا تتواصل مع أحد، ولا تسلّم. فتلك قرارات "
                   "وعلاقات. هي تقرأ وتستخرج وتصوغ وتنقد — وكل ما تنتجه تقرؤه أنت قبل أن يحدث "
                   "أي شيء لا رجعة فيه."},
  "format_note": {"en": "SKILL.md has to be a .md file — that is the format skills load from, and "
                        "renaming it stops it working. It is plain text: Notepad, TextEdit or any "
                        "code editor will open it.",
                  "ar": "يجب أن يظلّ الملف بامتداد ‎.md — فهذه هي الصيغة التي تُحمَّل منها المهارات، "
                        "وتغيير الاسم يوقفها عن العمل. وهو نصّ عادي يفتحه Notepad أو أي محرّر."},
}
