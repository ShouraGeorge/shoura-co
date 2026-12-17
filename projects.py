# -*- coding: utf-8 -*-
"""Project case studies.

One entry per project. build.py turns each into /work/<slug>.html in both
languages and a card on the Selected Work page, so adding the next project
means adding a dict here and nothing else.

Everything in here is drawn from the project's own files. Where a number was
inconsistent across those files it was left out rather than guessed at.
"""

PROJECTS = [
{
  "slug": "monnalisa-egypt",
  "img":  "assets/img/work/monnalisa/card.webp",
  "img_w": 1200, "img_h": 900,
  "date": {"en": "2025", "ar": "٢٠٢٥"},
  "role_class": "led",
  "role": {"en": "Project management &amp; consultancy", "ar": "إدارة المشروع والاستشارة"},
  "status": {"en": "Delivered — full print set produced.",
             "ar": "مُسلَّم — المجموعة المطبوعة كاملة."},

  "title": {"en": "Monnalisa Egypt — A Brand System for a Garment Factory",
            "ar": "موناليزا مصر — نظام هوية لمصنع ملابس جاهزة"},

  "card": {
    "en": "A Cairo garment factory producing for an Italian label had the credentials of an "
          "export supplier and none of the materials to prove it. Won through a tender, then run "
          "end to end as project manager: market and competitor study, photography direction, a "
          "full visual identity, and eighteen print pieces specified to press and seen through production.",
    "ar": "مصنع ملابس في القاهرة يُنتج لعلامة إيطالية، يملك كل مؤهلات المورّد المُصدِّر ولا يملك ما يُثبتها. فُزنا بالمناقصة، وأدرنا المشروع من أوله إلى آخره: دراسة السوق والمنافسين، وإدارة التصوير، وهوية بصرية كاملة، وثماني عشرة مطبوعة بمواصفات طباعة مُتابَعة حتى الإنتاج."},

  "lede": {
    "en": "A factory that exports to Italy and holds ISO 9001 had nothing a buyer could hold in "
          "their hands. This is what we built, and how it was run.",
    "ar": "مصنع يُصدِّر إلى إيطاليا وحاصل على شهادة ISO 9001، ولا يجد المشتري بين يديه ما يدل عليه. هذا ما بنيناه، وهكذا أُديرَ العمل."},

  # label / value pairs shown as the client fact strip
  "facts": [
    ({"en": "Client",       "ar": "العميل"},
     {"en": "Monnalisa Egypt — garment manufacturing, Industrial Zone, Cairo",
      "ar": "موناليزا مصر — تصنيع ملابس جاهزة، المنطقة الصناعية، القاهرة"}),
    ({"en": "Sector",       "ar": "القطاع"},
     {"en": "Full-package garment manufacturing — kidswear, womenswear, menswear, sportswear",
      "ar": "تصنيع ملابس متكامل — ملابس أطفال ونساء ورجال وملابس رياضية"}),
    ({"en": "Produces for", "ar": "يُنتج لـ"},
     {"en": "Monnalisa S.p.A. (Italy) and Magma; exports to Italy",
      "ar": "Monnalisa S.p.A. الإيطالية وMagma؛ ويصدّر لإيطاليا"}),
    ({"en": "Scale",        "ar": "الحجم"},
     {"en": "Founded 2012 · 95 staff · 1,000 m² · ISO 9001:2015",
      "ar": "تأسس 2012 · 95 موظفًا · 1000 م² · ISO 9001:2015"}),
    ({"en": "Our role",     "ar": "دورنا"},
     {"en": "Project manager and branding &amp; print-production consultant",
      "ar": "مدير المشروع واستشاري العلامة والإنتاج الطباعي"}),
    ({"en": "Duration",     "ar": "المدة"},
     {"en": "16 weeks, five phases",
      "ar": "16 أسبوعًا على خمس مراحل"}),
  ],

  "sections": [
    {"h": {"en": "The problem", "ar": "المشكلة"},
     "p": {
       "en": ["A buyer choosing a garment supplier is making a bet on reliability, and they make it "
              "largely on what they can see. Monnalisa Egypt had the substance — ISO certification, "
              "an export relationship with an Italian label, a decade of production — and almost "
              "nothing to show for it. No catalogue, no company profile, stationery that had grown "
              "piece by piece without a system behind it.",
              "The gap was not taste. It was that the factory's real standing was invisible at "
              "exactly the moment it mattered: the meeting, the trade enquiry, the follow-up email "
              "with something attached."],
       "ar": ["المشتري حين يختار مورّد ملابس إنما يراهن على قدرته على الاعتماد عليه، ويبني هذا الرهان في معظمه على ما يراه أمامه. وقد كان لدى موناليزا مصر كل المقومات — شهادة ISO، وعلاقة تصدير مع علامة إيطالية، وعشر سنوات من الإنتاج — ولم يكن لديها ما يكاد يعبّر عن ذلك: لا كتالوج، ولا ملف تعريفي، ومطبوعات تراكمت قطعةً بعد قطعة بلا نظام يجمعها.",
              "لم تكن المشكلة في الذوق، بل في أن مكانة المصنع الحقيقية كانت غائبة عن الأنظار في اللحظة الحاسمة: الاجتماع، أو طلب عرض السعر، أو رسالة المتابعة وما يُرفق بها."]}},

    {"h": {"en": "How the work was won", "ar": "كيف فُزنا بالعمل"},
     "p": {
       "en": ["The project came through a tender. We put together the technical offer and the "
              "delivery team — a print designer and a photography director — and wrote the "
              "methodology, the phase plan, the quality plan and the full technical specification "
              "of every piece, down to paper weight and finish.",
              "That specification is the reason the offer read as a production plan rather than a "
              "design pitch, and it is what the rest of the project was then run against."],
       "ar": ["جاء المشروع عن طريق مناقصة. أعددنا العرض الفني، وكوّنّا فريق التنفيذ — مصمم مطبوعات ومخرج تصوير — وكتبنا المنهجية وخطة المراحل وخطة الجودة والمواصفات الفنية الكاملة لكل قطعة، حتى وزن الورق ونوع التغليف.",
              "بهذه المواصفات قُرئ العرض بوصفه خطة إنتاج لا عرض تصميم، وعليها أُدير المشروع بعد ذلك."]}},

    {"h": {"en": "How it ran", "ar": "كيف نُفِّذ"},
     "phases": [
       ({"en": "Preparation &amp; kick-off", "ar": "التحضير والانطلاق"}, {"en": "2 weeks", "ar": "أسبوعان"},
        {"en": "Client session, market and competitor study, moodboard — closing on a written visual direction.",
         "ar": "جلسة مع العميل، ودراسة السوق والمنافسين، ولوحة اتجاه بصري — تنتهي بتقرير مكتوب يحدد الاتجاه البصري."}),
       ({"en": "Photography", "ar": "التصوير"}, {"en": "4 weeks", "ar": "4 أسابيع"},
        {"en": "Shoot plan, lighting and equipment setup, product and factory-floor photography — a reusable image library.",
         "ar": "خطة تصوير، وتجهيز الإضاءة والمعدات، وتصوير المنتجات وصالات المصنع — مكتبة صور قابلة لإعادة الاستخدام."}),
       ({"en": "Visual identity", "ar": "الهوية البصرية"}, {"en": "4 weeks", "ar": "4 أسابيع"},
        {"en": "Identity development, colour and type system, brand guidelines document.",
         "ar": "تطوير الهوية، ونظام الألوان والخطوط، ودليل هوية مكتوب."}),
       ({"en": "Print design &amp; layout", "ar": "تصميم المطبوعات"}, {"en": "4 weeks", "ar": "4 أسابيع"},
        {"en": "Every piece designed to its specification and prepared as print-ready artwork.",
         "ar": "صُمِّمت كل قطعة وفق مواصفاتها، وجُهِّزت ملفًا جاهزًا للطباعة."}),
       ({"en": "Review &amp; finalisation", "ar": "المراجعة والتسليم"}, {"en": "2 weeks", "ar": "أسبوعان"},
        {"en": "Client review, colour adjustment, final files handed over — open source files and print-ready PDFs.",
         "ar": "مراجعة مع العميل، وضبط الألوان، وتسليم الملفات النهائية — ملفات مفتوحة وملفات PDF جاهزة للطباعة."}),
     ],
     "after": {
       "en": ["Quality control was its own track rather than a final step: colour calibrated between "
              "screen and press, and every piece reviewed internally and with the client before "
              "anything went to print. On a job where a single wrong paper weight means reprinting "
              "a thousand folders, that is where the money is saved."],
       "ar": ["كان ضبط الجودة مسارًا قائمًا بذاته لا خطوة أخيرة: معايرة الألوان بين الشاشة والمطبعة، ومراجعة كل قطعة داخليًا ومع العميل قبل نزولها إلى المطبعة. ففي عمل كهذا، يعني خطأ واحد في وزن الورق إعادة طباعة ألف ملف تعريفي — وهنا تحديدًا تُوفَّر التكلفة."]}},

    {"h": {"en": "What was delivered", "ar": "ما جرى تسليمه"},
     "p": {
       "en": ["Eighteen pieces, each specified to press:"],
       "ar": ["ثماني عشرة قطعة، لكل منها مواصفات طباعة محددة:"]},
     "items": [
       ({"en": "Company profile", "ar": "بروفايل الشركة"},
        {"en": "Arabic and English editions", "ar": "نسخة عربي ونسخة إنجليزي"}),
       ({"en": "Product catalogue", "ar": "كتالوج المنتجات"},
        {"en": "A4, 4-colour, 200gsm coated stock, matt lamination", "ar": "A4، أربعة ألوان، كوشيه 200 جم، تغليف مات"}),
       ({"en": "Presentation folder", "ar": "فولدر العروض"},
        {"en": "A4 with die-cut inner pocket, 300gsm, matt lamination", "ar": "A4 بجيب داخلي مقصوص، 300 جم، تغليف مات"}),
       ({"en": "Business cards", "ar": "كروت الأعمال"},
        {"en": "Arabic and English layouts", "ar": "تصميم عربي وإنجليزي"}),
       ({"en": "Letterhead", "ar": "ورق مراسلات"},
        {"en": "A4, 100gsm, single sided", "ar": "A4، 100 جم، وجه واحد"}),
       ({"en": "Envelopes", "ar": "أظرف"},
        {"en": "C4 at 22.9 × 32.4cm and DL at 11 × 22cm, 120gsm, 4-colour", "ar": "C4 مقاس 22.9 × 32.4 سم، وDL مقاس 11 × 22 سم، 120 جم، أربعة ألوان"}),
       ({"en": "Invoices", "ar": "فواتير"},
        {"en": "A4 and A5, triplicate NCR, 2-colour", "ar": "A4 وA5، ورق NCR ثلاثي النسخ، لونان"}),
       ({"en": "Notepad", "ar": "نوتة"},
        {"en": "A5, 50 sheets, 80gsm, wire bound", "ar": "A5، 50 ورقة، 80 جم، تجليد سلك"}),
       ({"en": "Roll-up banners", "ar": "رول-أب"},
        {"en": "Two at 85 × 200cm, PVC on aluminium base", "ar": "عدد 2 مقاس 85 × 200 سم، طباعة PVC بقاعدة ألومنيوم"}),
       ({"en": "Outdoor banners", "ar": "بانرات"},
        {"en": "Two, factory and brand versions", "ar": "عدد 2، نسخة المصنع ونسخة العلامة"}),
       ({"en": "Flyer", "ar": "فلاير"},
        {"en": "A5, double sided, 150gsm coated, 4-colour", "ar": "A5، وجهين، كوشيه 150 جم، أربعة ألوان"}),
       ({"en": "Brand guidelines", "ar": "دليل الهوية"},
        {"en": "Colour system, type and usage, plus the photography library and open source files",
         "ar": "نظام الألوان والخطوط وقواعد الاستخدام، إضافة إلى مكتبة الصور والملفات المفتوحة"}),
     ]},

    {"h": {"en": "The line that anchored it", "ar": "الجملة التي بُني عليها العمل"},
     "p": {
       "en": ["The factory's whole commercial argument is that it manufactures to an Italian label's "
              "standard, in Egypt, at Egyptian cost. The catalogue opens on exactly that and the rest "
              "of the system follows from it — a palette of soft pinks and muted blues that reads as "
              "apparel rather than industry, and a wordmark that puts <i>Egypt</i> under the name "
              "instead of hiding it."],
       "ar": ["حجة المصنع التجارية كلها أنه يُنتج بمعيار علامة إيطالية، في مصر، وبتكلفة مصرية. والكتالوج يفتتح بهذا تحديدًا، ومنه يتفرع بقية النظام — تدرّج من الوردي الهادئ والأزرق المكسور يُقرأ بوصفه قطاع أزياء لا قطاع صناعة، وعلامة مكتوبة تضع كلمة <i>Egypt</i> تحت الاسم بدل أن تُخفيها."]},
     "quote": {"en": "Italian Heritage… Crafted in Egypt", "ar": "Italian Heritage… Crafted in Egypt"},
     "palette": [("#E9A4B1", "Pink"), ("#C97888", "Deep Pink"), ("#9BC4CE", "Baby Blue"), ("#6FA1AE", "Deep Blue")]},
  ],

  "gallery": [
    ("assets/img/work/monnalisa/photo-cutting.webp", 1400, 933,
     {"en": "Photography — the cutting floor", "ar": "التصوير — صالة القص"},
     {"en": "Four weeks of the schedule went to the shoot. Everything printed afterwards draws on this library.",
      "ar": "خُصِّصت أربعة أسابيع من الجدول للتصوير، واستمدت منه كل مطبوعة أُنتجت بعد ذلك."}),
    ("assets/img/work/monnalisa/photo-floor.webp", 1400, 933,
     {"en": "Photography — the production hall", "ar": "التصوير — صالة الإنتاج"},
     {"en": "Shot as it runs rather than staged. A buyer reads capacity from a frame like this faster than from a paragraph.",
      "ar": "صُوِّرت أثناء التشغيل لا بعد الإعداد. فالمشتري يدرك الطاقة الإنتاجية من صورة كهذه أسرع من أي فقرة مكتوبة."}),
    ("assets/img/work/monnalisa/photo-pressing.webp", 1400, 933,
     {"en": "Photography — finishing and pressing", "ar": "التصوير — التشطيب والكي"},
     {"en": "The end of the line, and where the colour in the identity came from.",
      "ar": "نهاية خط الإنتاج، ومنها جاءت ألوان الهوية."}),
    ("assets/img/work/monnalisa/photo-iso.webp", 900, 1350,
     {"en": "ISO 9001:2015 certification", "ar": "شهادة ISO 9001:2015"},
     {"en": "The credential that most needed to be visible — photographed properly and carried into the profile and the roll-up.",
      "ar": "أكثر ما كان يحتاج إلى الظهور — صُوِّرت الشهادة على نحو لائق وأُدرجت في الملف التعريفي واللوحة الإعلانية."}),
    ("assets/img/work/monnalisa/catalogue.webp", 1200, 849,
     {"en": "Product catalogue — cover", "ar": "كتالوج المنتجات — الغلاف"},
     {"en": "The positioning stated in the first three seconds, over the factory floor itself.",
      "ar": "التموضع معلن في الثواني الثلاث الأولى، وفوق أرض المصنع نفسها."}),
    ("assets/img/work/monnalisa/profile.webp", 1200, 675,
     {"en": "Company profile — cover", "ar": "بروفايل الشركة — الغلاف"},
     {"en": "Arabic and English editions, for trade meetings and export enquiries.",
      "ar": "نسخة عربي وإنجليزي، للاجتماعات التجارية وطلبات التصدير."}),
    ("assets/img/work/monnalisa/folder.webp", 1200, 900,
     {"en": "Presentation folder and letterhead", "ar": "فولدر العروض وورق المراسلات"},
     {"en": "300gsm with a die-cut inner pocket — what a sample pack and a quotation go out in.",
      "ar": "300 جم بجيب داخلي مقصوص — وفيه تُرسَل العينة أو عرض السعر."}),
    ("assets/img/work/monnalisa/envelope.webp", 1200, 800,
     {"en": "DL and C4 envelopes", "ar": "أظرف DL وC4"},
     {"en": "The dot motif carried from the folder lining through to the envelope flap.",
      "ar": "انتقلت نقشة النقاط من بطانة الملف إلى لسان الظرف."}),
    ("assets/img/work/monnalisa/rollup.webp", 800, 1881,
     {"en": "Roll-up banner", "ar": "رول-أب"},
     {"en": "Built for a trade stand: capability, certification and contact, readable at three metres.",
      "ar": "مُعدَّة لجناح معرض: القدرات والشهادة وبيانات الاتصال، تُقرأ من مسافة ثلاثة أمتار."}),
    ("assets/img/work/monnalisa/flyer.webp", 900, 1273,
     {"en": "A5 flyer", "ar": "فلاير A5"},
     {"en": "The short form of the same argument, for handing over at the end of a meeting.",
      "ar": "الصيغة المختصرة من الطرح نفسه، تُسلَّم في ختام الاجتماع."}),
  ],
}
]
