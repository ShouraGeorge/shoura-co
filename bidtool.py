# -*- coding: utf-8 -*-
"""The bid / no-bid decision, usable on the page.

The same five gates, seven questions and thresholds as chapter 6 and tool 06.
If the book's scorecard changes, change it here too. Nothing typed on the page
is sent anywhere: it is all worked out in the browser and forgotten on reload.
"""

BIDTOOL = {
  "slug": "bid-no-bid",
  "sheet": "assets/toolkit/02-choose/06_Bid_Decision_Scorecard.xlsx",
  "title": {"en": "Bid or no bid? A scorecard for deciding",
            "ar": "نتقدّم أم لا؟ بطاقة لقرار دخول المناقصة"},
  "seo": {"en": "Bid / No-Bid Decision Scorecard (free, interactive)",
          "ar": "قرار دخول المناقصة: بطاقة تقييم مجانية وتفاعلية"},
  "lede": {"en": "Five gates and seven questions to decide whether a tender or RFP is worth "
                 "your time, before you spend weeks writing the proposal.",
           "ar": "خمس بوّابات وسبعة أسئلة تقرّر بها إن كانت المناقصة تستحق وقتك، قبل أن تنفق "
                 "أسابيع في كتابة العرض."},
  "privacy": {"en": "Your answers stay in this page. Nothing is sent or saved.",
              "ar": "إجاباتك تبقى في هذه الصفحة. لا يُرسَل شيء ولا يُحفَظ."},

  "gates_h": {"en": "1. The gates", "ar": "١. البوّابات"},
  "gates_p": {"en": "Answer yes or no. One no ends the discussion, unless you can change the "
                    "answer before the deadline.",
              "ar": "أجب بنعم أو لا. «لا» واحدة تُنهي النقاش، إلا إن كان بوسعك تغيير الإجابة "
                    "قبل الموعد النهائي."},
  "gates": [
    ("Eligible", "The buyer accepts bidders like us: legal form, country, type of organisation.",
     "مؤهَّلون", "الجهة تقبل متقدّمين مثلنا: الشكل القانوني، والبلد، ونوع المؤسسة."),
    ("Registered", "We are on the buyer's portal at the level it asks, or can be in time.",
     "مسجَّلون", "نحن على بوّابة الجهة بالمستوى المطلوب، أو يمكننا ذلك قبل الموعد."),
    ("Free of conflicts", "We did not help prepare the requirements, and have no relationship that could disqualify us.",
     "بلا تعارض مصالح", "لم نشارك في إعداد المتطلبات، وليست لنا علاقة قد تستبعدنا."),
    ("Pass/fail items", "We can supply every mandatory document, licence, reference and form.",
     "الشروط الإلزامية", "نستطيع تقديم كل مستند وترخيص وخبرة سابقة ونموذج إلزامي."),
    ("Enough time", "The days left are enough for the proposal this tender needs.",
     "وقت كافٍ", "الأيام المتبقية تكفي للعرض الذي تحتاجه هذه المناقصة."),
  ],

  "score_h": {"en": "2. The score", "ar": "٢. الدرجات"},
  "score_p": {"en": "Score each question from 0 to 3, where 3 means the sentence is fully true. "
                    "Be ready to name the fact behind every number.",
              "ar": "أعطِ كل سؤال درجة من 0 إلى 3، حيث 3 تعني أن الجملة صحيحة تمامًا. وكن مستعدًا "
                    "لذكر الحقيقة وراء كل رقم."},
  "questions": [
    ("Fit", "This is exactly the work we do best.",
     "الملاءمة", "هذا بالضبط أفضل ما نجيده."),
    ("The buyer", "We know the buyer, its programme and what it bought before.",
     "الجهة", "نعرف الجهة وبرنامجها وما اشترته من قبل."),
    ("Compliance", "We can meet every requirement and pass/fail item.",
     "الامتثال", "نستطيع استيفاء كل متطلب وكل شرط إلزامي."),
    ("Capacity", "The people and time exist without damaging other work.",
     "القدرة", "الأشخاص والوقت متاحون دون الإضرار بأعمال أخرى."),
    ("Position", "We have an edge over the likely competitors.",
     "الموقف التنافسي", "لدينا ميزة على المنافسين المحتملين."),
    ("Commercial", "The price can be competitive and still make money.",
     "الجدوى التجارية", "يمكن أن يكون السعر منافسًا ويحقّق ربحًا."),
    ("Strategy", "Winning moves us where we want to go.",
     "الاستراتيجية", "الفوز ينقلنا إلى حيث نريد."),
  ],

  "ui": {
    "en": {"yes": "Yes", "no": "No", "left": "Answer everything to see the decision",
           "remain": "left to answer", "stop": "No bid", "stop_p": "You answered no to: {g}. Unless you can change that before the deadline, stop here.",
           "go": "Go", "go_p": "Strong enough to bid. Write down the reason behind each number and start.",
           "cond": "Go, with conditions", "cond_p": "Bid only with named conditions, each with an owner and a stop date. Your weakest points: {w}.",
           "nob": "No bid", "nob_p": "The score is too low to justify the work. Your weakest points: {w}. Log the reason, because it is useful next time.",
           "of": "of 21", "reset": "Start again", "res": "Result"},
    "ar": {"yes": "نعم", "no": "لا", "left": "أجب عن كل شيء ليظهر القرار",
           "remain": "متبقٍّ للإجابة", "stop": "لا نتقدّم", "stop_p": "أجبت بـ«لا» على: {g}. إن لم تستطع تغيير ذلك قبل الموعد النهائي، فتوقّف هنا.",
           "go": "نتقدّم", "go_p": "الفرصة قوية بما يكفي. اكتب السبب وراء كل رقم وابدأ.",
           "cond": "نتقدّم بشروط", "cond_p": "تقدّم فقط بشروط محدَّدة، لكلٍّ منها مسؤول وموعد توقّف. أضعف نقاطك: {w}.",
           "nob": "لا نتقدّم", "nob_p": "الدرجة أقل من أن تبرّر الجهد. أضعف نقاطك: {w}. سجّل السبب، فسيفيدك في المرة القادمة.",
           "of": "من 21", "reset": "ابدأ من جديد", "res": "النتيجة"},
  },

  "how_h": {"en": "How the thresholds work", "ar": "كيف تعمل الحدود"},
  "how": {"en": ["15 or more: go.", "11 to 14: go, only with named conditions that must be met by a set date.", "10 or less: no."],
          "ar": ["15 فأكثر: تقدّم.", "من 11 إلى 14: تقدّم فقط بشروط محدَّدة تُستوفى قبل تاريخ معيّن.", "10 فأقل: لا تتقدّم."]},
  "how_p": {"en": "A score is an argument, not a verdict. Its real use is the conversation it "
                  "forces: every number has to be defended with a fact. Agree the thresholds before you "
                  "have a tender you want, or you will set them to fit it.",
            "ar": "الدرجة حجّة وليست حكمًا. وفائدتها الحقيقية في النقاش الذي تفرضه: كل رقم يجب أن "
                  "تدافع عنه بحقيقة. واتفقوا على الحدود قبل أن تظهر مناقصة تريدونها، وإلا "
                  "ضبطتموها على مقاسها."},
  "dl": {"en": "Download the Excel version", "ar": "نزّل نسخة Excel"},
}
