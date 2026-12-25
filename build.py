#!/usr/bin/env python3
"""
shoura.co static site builder
Reads src/template.html (the bilingual single-page source) and src/content.json,
and emits a real multi-page site: one HTML file per section and per article,
in English (root) and Arabic (/ar/), each with its own <head>, canonical,
hreflang alternates, Open Graph tags and JSON-LD.

    python3 build.py            -> writes ./dist
"""
import json, os, re, shutil, datetime, hashlib, subprocess, sys
from bs4 import BeautifulSoup
from projects import PROJECTS
from books import BOOKS
from toolkit import TOOLKIT
from reference import GLOSSARY, SOURCES, SKILL_PAGE
from bidtool import BIDTOOL

SRC   = "src/template.html"
DIST  = "dist"
# The canonical host. shoura.co itself does not answer: the apex is served by
# Namecheap's URL-redirect box, which has no certificate, so https://shoura.co
# fails outright. Pointing canonicals, hreflang, the sitemap and the structured
# data at a host that does not load would tell Google to index nothing. Move the
# nameservers to Cloudflare and the apex can serve the site directly; then this
# goes back to https://shoura.co and one deploy carries the change everywhere.
SITE  = "https://www.shoura.co"
TODAY = datetime.date.today().isoformat()

CONTACT  = "info@shoura.co"
PHONE    = "+201210103290"
LINKEDIN = "https://www.linkedin.com/in/shoura-george"   # Shoura himself

# The practice's own channels. These identify SHOURA, not Shoura George, so
# they belong to the business entity below and not to the person — a company
# page in a Person's sameAs tells a search engine the two are one thing.
BRAND_LINKEDIN = "https://www.linkedin.com/company/shouraco/"
BRAND_FACEBOOK = "https://www.facebook.com/shouraco/"
BRAND_X        = "https://x.com/shouraco"

# --------------------------------------------------------------------------
# SOCIAL PROFILES
# Fill in the handles you actually use and leave the rest as "".
# Only the filled ones are rendered in the footer and in the JSON-LD sameAs,
# so an empty value is simply skipped — never a dead link.
# --------------------------------------------------------------------------
SOCIAL = [
    # key          url                                              label EN      label AR
    ("linkedin",   BRAND_LINKEDIN,                                  "LinkedIn",   "لينكدإن"),
    ("facebook",   BRAND_FACEBOOK,                                  "Facebook",   "فيسبوك"),
    ("x",          BRAND_X,                                         "X",          "إكس"),
    ("whatsapp",   "https://wa.me/201210103290",                    "WhatsApp",   "واتساب"),
    ("instagram",  "",                                              "Instagram",  "إنستجرام"),
    ("youtube",    "",                                              "YouTube",    "يوتيوب"),
    ("tiktok",     "",                                              "TikTok",     "تيك توك"),
    ("behance",    "",                                              "Behance",    "بيهانس"),
]
ACTIVE_SOCIAL = [x for x in SOCIAL if x[1]]

SOCIAL_ICONS = {
 "linkedin":'<path d="M4.98 3.5a2.5 2.5 0 1 1 0 5 2.5 2.5 0 0 1 0-5zM2.5 21h5V9h-5v12zM10 21h5v-6.5c0-1.6.3-3.2 2.3-3.2 2 0 2 1.9 2 3.3V21h5v-7.3c0-4.3-.9-7-5-7-2 0-3.3 1.1-3.9 2.1h-.1V9H10v12z"/>',
 "whatsapp":'<path d="M12 2a10 10 0 0 0-8.6 15L2 22l5.1-1.3A10 10 0 1 0 12 2zm5.2 14.1c-.2.6-1.3 1.2-1.8 1.2-.5.1-1 .1-1.7-.1a12 12 0 0 1-5.6-4.9c-.4-.7-.9-1.6-.9-2.5 0-1 .5-1.5.7-1.7.2-.2.5-.3.7-.3h.5c.2 0 .4 0 .6.5l.8 2c.1.2 0 .4-.1.5l-.3.4c-.1.2-.3.3-.1.6.2.3.7 1.2 1.6 2 1 .9 1.9 1.2 2.2 1.3.3.1.4.1.6-.1l.8-1c.2-.2.4-.2.6-.1l2 .9c.2.1.4.2.4.3.1.2.1.6 0 1z"/>',
 "facebook":'<path d="M22 12a10 10 0 1 0-11.6 9.9v-7H7.9V12h2.5V9.8c0-2.5 1.5-3.9 3.8-3.9 1.1 0 2.2.2 2.2.2v2.5h-1.3c-1.2 0-1.6.8-1.6 1.6V12h2.8l-.4 2.9h-2.4v7A10 10 0 0 0 22 12z"/>',
 "instagram":'<path d="M12 2.2c3.2 0 3.6 0 4.9.1 1.2.1 1.8.3 2.2.4.6.2 1 .5 1.4.9.4.4.7.8.9 1.4.2.4.4 1 .4 2.2.1 1.3.1 1.7.1 4.9s0 3.6-.1 4.9c-.1 1.2-.3 1.8-.4 2.2-.2.6-.5 1-.9 1.4-.4.4-.8.7-1.4.9-.4.2-1 .4-2.2.4-1.3.1-1.7.1-4.9.1s-3.6 0-4.9-.1c-1.2-.1-1.8-.3-2.2-.4-.6-.2-1-.5-1.4-.9-.4-.4-.7-.8-.9-1.4-.2-.4-.4-1-.4-2.2C2.2 15.6 2.2 15.2 2.2 12s0-3.6.1-4.9c.1-1.2.3-1.8.4-2.2.2-.6.5-1 .9-1.4.4-.4.8-.7 1.4-.9.4-.2 1-.4 2.2-.4 1.3-.1 1.7-.1 4.8-.1zm0 3.2a6.6 6.6 0 1 0 0 13.2 6.6 6.6 0 0 0 0-13.2zm0 10.9a4.3 4.3 0 1 1 0-8.6 4.3 4.3 0 0 1 0 8.6zm8.4-11.2a1.5 1.5 0 1 1-3.1 0 1.5 1.5 0 0 1 3.1 0z"/>',
 "x":'<path d="M18.2 2h3.3l-7.2 8.3L22.7 22h-6.6l-5.2-6.8L4.9 22H1.6l7.7-8.8L1.3 2H8l4.7 6.2L18.2 2zm-1.2 18h1.8L7.1 3.9H5.2L17 20z"/>',
 "youtube":'<path d="M23 7.5s-.2-1.6-.9-2.3c-.9-.9-1.8-.9-2.3-1C17 4 12 4 12 4s-5 0-7.8.2c-.4 0-1.4 0-2.3 1-.7.7-.9 2.3-.9 2.3S.8 9.4.8 11.3v1.4c0 1.9.2 3.8.2 3.8s.2 1.6.9 2.3c.9.9 2 .9 2.5 1 1.8.2 7.6.2 7.6.2s5 0 7.8-.2c.5-.1 1.4-.1 2.3-1 .7-.7.9-2.3.9-2.3s.2-1.9.2-3.8v-1.4c0-1.9-.2-3.8-.2-3.8zM9.7 15.1V8.8l6.4 3.2-6.4 3.1z"/>',
 "tiktok":'<path d="M16.6 2h-3.1v13.1a2.7 2.7 0 1 1-2.7-2.7c.3 0 .5 0 .8.1V9.3a6 6 0 0 0-.8-.1A5.8 5.8 0 1 0 16.6 15V8.6a7 7 0 0 0 4.1 1.3V6.8a4.1 4.1 0 0 1-4.1-4.1V2z"/>',
 "behance":'<path d="M7.8 4.5c.8 0 1.5.1 2.1.2.6.1 1.1.4 1.6.6.4.3.8.7 1 1.2.2.5.4 1.1.4 1.8 0 .8-.2 1.5-.6 2-.3.5-.9 1-1.6 1.3 1 .3 1.7.8 2.2 1.4.5.7.7 1.5.7 2.4 0 .8-.1 1.4-.4 2-.3.5-.7 1-1.2 1.3-.5.4-1.1.6-1.8.8-.6.1-1.3.2-2 .2H1V4.5h6.8zM7.4 10.3c.6 0 1.1-.1 1.5-.4.4-.3.6-.8.6-1.4 0-.4-.1-.7-.2-.9-.1-.3-.3-.4-.5-.6-.2-.1-.5-.2-.8-.3H4.1v3.6h3.3zm.2 6.2c.4 0 .7 0 1-.1.3-.1.6-.2.8-.4.2-.2.4-.4.5-.7.1-.3.2-.6.2-1 0-.8-.2-1.3-.7-1.7-.4-.3-1-.5-1.8-.5H4.1v4.4h3.5zM17.7 16.4c.4.4 1 .6 1.8.6.6 0 1.1-.1 1.5-.4.4-.3.7-.6.8-.9h2.3c-.4 1.1-.9 2-1.7 2.5-.8.5-1.7.8-2.8.8-.8 0-1.5-.1-2.1-.4-.6-.2-1.1-.6-1.6-1-.4-.5-.7-1-1-1.6-.2-.6-.3-1.3-.3-2.1 0-.7.1-1.4.3-2 .2-.6.6-1.2 1-1.6.4-.5 1-.8 1.6-1.1.6-.3 1.3-.4 2-.4.8 0 1.6.2 2.2.5.6.3 1.1.8 1.5 1.3.4.6.7 1.2.8 1.9.2.7.2 1.4.2 2.2H17c0 .8.3 1.4.7 1.7zm3.1-4.7c-.3-.4-.9-.6-1.5-.6-.5 0-.9.1-1.2.2-.3.2-.5.4-.7.6-.2.2-.3.5-.3.7 0 .3-.1.5-.1.6h4.6c-.1-.7-.3-1.2-.8-1.5zM16.3 5.9h5.8v1.4h-5.8V5.9z"/>',
}

PAGES = [
    ("home",     "index.html"),
    ("about",    "about.html"),
    ("services", "services.html"),
    ("nfc",      "nfc-solutions.html"),
    ("work",     "work.html"),
    ("insights", "insights.html"),
    ("shop",     "marketplace.html"),
    ("contact",  "contact.html"),
]

META = {
 "home": {
   "en": ("Shoura George — Business Development, Connected to Real Execution",
          "Business development, market research, branding, digital systems and project leadership for companies in Egypt and the Gulf. Strategy that gets delivered."),
   "ar": ("شوره جورج — تطوير الأعمال من الفرصة إلى التنفيذ",
          "تطوير أعمال وأبحاث سوق وعلامات تجارية وأنظمة رقمية وقيادة مشروعات وحلول NFC للشركات في مصر والخليج. من الفرصة إلى التنفيذ.")},
 "about": {
   "en": ("About Shoura George — Business Development Professional in Cairo",
          "Business development professional in Cairo. Background across food science, advertising, operations, hospitality, tourism and consulting. Track record from 2016."),
   "ar": ("نبذة عن شوره جورج — متخصص تطوير أعمال في القاهرة",
          "متخصص تطوير أعمال بخلفية تمتد من علوم الأغذية والإعلان والتشغيل والضيافة والسياحة إلى الاستشارات الإدارية. المسار المهني من 2016 حتى الآن.")},
 "services": {
   "en": ("Services — Business Development, Research and Project Leadership",
          "Six connected tracks: business development, market research and feasibility, branding, digital systems and ERP, project leadership, proposals and tenders."),
   "ar": ("الخدمات — تطوير أعمال وأبحاث وعلامات وقيادة مشروعات",
          "ستة مسارات مترابطة: تطوير الأعمال والنمو، أبحاث السوق ودراسات الجدوى، العلامة والتسويق، الأنظمة الرقمية وERP، قيادة المشروعات، العروض والمناقصات.")},
 "nfc": {
   "en": ("NFC Solutions — Smart Business Cards and Google Review Tools in Egypt",
          "Smart NFC business cards, Google review cards and stands, and digital menu tags for restaurants, clinics and sales teams in Egypt. Tap to share, tap to review."),
   "ar": ("حلول NFC — بطاقات عمل ذكية وأدوات تقييم جوجل في مصر",
          "بطاقات عمل ذكية بتقنية NFC، ولوحات وستاندات تقييم جوجل، ولوحات قوائم طعام رقمية للمطاعم والعيادات وفرق المبيعات في مصر.")},
 "work": {
   "en": ("Selected Work — Projects and Ventures | Shoura George",
          "Eight projects with the role stated honestly: BLI brand and website work, Health Global, Egyptian Pharaonic Cave, Tareek Limousine, Blue Burger and more."),
   "ar": ("أعمال مختارة — مشاريع وعلامات ومشروعات | شوره جورج",
          "ثمانية مشاريع بتوضيح الدور بصدق: تحديث هوية وموقع BLI، وHealth Global، والكهف الفرعوني المصري، وطريق ليموزين، وBlue Burger وغيرها.")},
 "insights": {
   "en": ("Insights — Notes on Proposals, Pricing, Feasibility and Brand",
          "Practical notes on winning technical proposals, food costing, feasibility studies, brand modernization and NFC tools — written from real projects."),
   "ar": ("مقالات — ملاحظات عن العروض والتسعير والجدوى والعلامة",
          "مقالات عملية عن كسب العروض الفنية، وتكلفة الطعام وتسعير القوائم، ودراسات الجدوى، وتحديث العلامات، وأدوات NFC — مكتوبة من مشاريع حقيقية.")},
 "shop": {
   "en": ("Marketplace — Order NFC Cards, Review Tools and Digital Menus",
          "Smart business cards in PVC and metal, Google review cards and stands, digital menu tags, NFC stickers and team packs. Order straight through WhatsApp."),
   "ar": ("المتجر — اطلب بطاقات NFC وأدوات تقييم وقوائم رقمية",
          "بطاقات عمل ذكية PVC ومعدنية، ولوحات وستاندات تقييم جوجل، ولوحات قوائم رقمية، وملصقات NFC، وباقات الفرق. اطلب مباشرة عبر واتساب.")},
 "contact": {
   "en": ("Contact Shoura George — Business Development, Cairo, Egypt",
          "Describe what your business is working on. A short call, then a written scope with costs before anything starts. Email, WhatsApp or the form."),
   "ar": ("تواصل مع شوره جورج — تطوير أعمال، القاهرة، مصر",
          "صِف ما يعمل عليه نشاطك. مكالمة قصيرة، ثم نطاق عمل مكتوب بالتكلفة قبل أن يبدأ أي شيء. بالبريد أو واتساب أو عبر النموذج.")},
}

NAV = [
    ("home",     "index.html",          "Home",          "الرئيسية"),
    ("about",    "about.html",          "About",         "نبذة"),
    ("services", "services.html",       "Services",      "الخدمات"),
    ("nfc",      "nfc-solutions.html",  "NFC Solutions", "حلول NFC"),
    ("work",     "work.html",           "Selected Work", "الأعمال"),
    ("insights", "insights.html",       "Insights",      "مقالات"),
    ("book",     "win-engine/",         "The Book",      "الكتاب"),
    ("shop",     "marketplace.html",    "Marketplace",   "المتجر"),
    ("contact",  "contact.html",        "Contact",       "تواصل"),
]
NAV_PATH = {k: p for k, p, _, _ in NAV}


def esc(s):
    return (str(s).replace("&", "&amp;").replace("<", "&lt;")
            .replace(">", "&gt;").replace('"', "&quot;"))

def strip_tags(s):
    return re.sub(r"<[^>]+>", "", s)

def rel(base, path):
    return base + path

def write(path, text):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    open(path, "w", encoding="utf-8").write(text)

def resolve(node, lang):
    key = "data-ar" if lang == "ar" else "data-en"
    for el in node.select("[data-en]"):
        val = el.get(key)
        if val is None:
            continue
        frag = BeautifulSoup(val, "html.parser")
        el.clear()
        for child in list(frag.contents):
            el.append(child)
        for a in ("data-en", "data-ar"):
            el.attrs.pop(a, None)
    # Alt text is a string on the page like any other, so it switches language
    # with the page. English alt on an Arabic page describes his photographs to
    # a reader, and to an image search, in the wrong language.
    for el in node.select("[data-alt-en]"):
        el["alt"] = el.get("data-alt-ar" if lang == "ar" else "data-alt-en", "")
        for k in ("data-alt-en", "data-alt-ar"):
            el.attrs.pop(k, None)
    for el in node.select("[data-ph-en]"):
        el["placeholder"] = el.get("data-ph-ar" if lang == "ar" else "data-ph-en", "")
    return node

HASH_MAP = {
    "#home": "index.html", "#about": "about.html", "#services": "services.html",
    "#nfc": "nfc-solutions.html", "#work": "work.html", "#insights": "insights.html",
    "#shop": "marketplace.html", "#contact": "contact.html", "#top": "index.html",
}

def rewrite_links(node, lroot, aroot):
    """Turn the single-page #hash links into real page paths."""
    for a in node.select("a[href]"):
        h = a["href"]
        if not h.startswith("#"):
            continue
        if h.startswith("#post-"):
            a["href"] = lroot + "insights/" + h[len("#post-"):] + ".html"
        elif h in HASH_MAP:
            a["href"] = lroot + HASH_MAP[h]
    if aroot:
        for el in node.select("[src]"):
            v = el["src"]
            if v.startswith("assets/"):
                el["src"] = aroot + v
    return node

def fmt_date(iso, lang):
    d = datetime.date.fromisoformat(iso)
    if lang == "ar":
        months = ["يناير","فبراير","مارس","أبريل","مايو","يونيو","يوليو",
                  "أغسطس","سبتمبر","أكتوبر","نوفمبر","ديسمبر"]
        return f"{d.day} {months[d.month-1]} {d.year}"
    return d.strftime("%d %b %Y")

def other_lang_href(lang, aroot, key, slug=None):
    target = f"insights/{slug}.html" if slug else NAV_PATH.get(key, "index.html")
    return aroot + ("" if lang == "ar" else "ar/") + target

def post_card(p, lang, lroot, aroot, feat=False):
    t = p[lang]
    return f'''<a class="post rv{' feat' if feat else ''}" href="{lroot}insights/{p['slug']}.html">
  <div class="post-img"><img src="{aroot}{p['img']}" alt="" loading="lazy" width="800" height="500"></div>
  <div class="post-body">
    <div class="post-meta"><span>{esc(p["topic"][lang])}</span>
      <span class="d">{fmt_date(p["date"], lang)} · {p["read"]} {"د" if lang=="ar" else "min"}</span></div>
    <h3>{esc(t["title"])}</h3>
    <p>{esc(t["excerpt"])}</p>
    <span class="more">{"اقرأ المقال" if lang=="ar" else "Read the article"}
      <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" width="13" height="13"><path d="M5 12h14M13 6l6 6-6 6"/></svg></span>
  </div></a>'''

def posts_grid(posts, lang, lroot, aroot, feature_first):
    return "".join(post_card(p, lang, lroot, aroot, feature_first and i == 0)
                   for i, p in enumerate(posts))

def cats_bar(cats, lang):
    return "".join(
        f'<button class="chip{" on" if c["id"]=="all" else ""}" data-cat="{c["id"]}">{esc(c[lang])}</button>'
        for c in cats)

def money_static(v, lang):
    if not v:
        return "السعر عند الطلب" if lang == "ar" else "Price on request"
    return f"{v:,} <small>{'ج.م' if lang=='ar' else 'EGP'}</small>"

def prods_grid(prods, lang):
    out = []
    for p in prods:
        t = p[lang]
        out.append(f'''<article class="prod rv" data-id="{p["id"]}" data-cat="{p["cat"]}">
  <div class="prod-vis" data-art="{p["id"]}"></div>
  <div class="prod-body">
    <span class="prod-tag">{esc(t["tag"])}</span>
    <h3>{esc(t["name"])}</h3>
    <p>{esc(t["desc"][:118])}…</p>
    <div class="prod-foot">
      <span class="price">{money_static(p["price"], lang)}</span>
      <span class="btn btn-outline btn-sm">{"التفاصيل" if lang=="ar" else "Details"}</span>
    </div>
  </div></article>''')
    return "".join(out)

def article_body(body):
    out = []
    for b in body:
        if isinstance(b, str):
            out.append(f"<p>{esc(b)}</p>")
        elif "h" in b:
            out.append(f"<h2>{esc(b['h'])}</h2>")
        elif "list" in b:
            out.append("<ul>" + "".join(f"<li>{esc(i)}</li>" for i in b["list"]) + "</ul>")
    return "\n".join(out)

def breadcrumb(key, lang, canon, title=None):
    root = SITE + ("/ar/" if lang == "ar" else "/")
    items = [{"@type": "ListItem", "position": 1,
              "name": "الرئيسية" if lang == "ar" else "Home", "item": root}]
    if key == "book":
        items.append({"@type": "ListItem", "position": 2, "name": title, "item": canon})
    elif key == "project":
        items.append({"@type": "ListItem", "position": 2,
                      "name": "الأعمال" if lang == "ar" else "Selected Work",
                      "item": root + "work.html"})
        items.append({"@type": "ListItem", "position": 3, "name": title, "item": canon})
    elif key == "post":
        items.append({"@type": "ListItem", "position": 2,
                      "name": "مقالات" if lang == "ar" else "Insights",
                      "item": root + "insights.html"})
        items.append({"@type": "ListItem", "position": 3, "name": title, "item": canon})
    elif key != "home":
        label = {k: (ar if lang == "ar" else en) for k, p, en, ar in NAV}.get(key, key)
        items.append({"@type": "ListItem", "position": 2, "name": label, "item": canon})
    return {"@context": "https://schema.org", "@type": "BreadcrumbList",
            "itemListElement": items}


# Widths that tools/make-variants.py writes next to each photograph, and the
# slot each kind of picture actually occupies. Measured in a browser rather
# than guessed: a "sizes" that overstates the slot hands phones a desktop
# file, which is the whole problem this is here to fix.
SIZES = (
    ("plate",    "(max-width: 900px) 92vw, 1260px"),
    ("case-img", "(max-width: 700px) 78vw, (max-width: 1100px) 46vw, 570px"),
    ("work",     "(max-width: 700px) 78vw, (max-width: 1100px) 46vw, 570px"),
    ("figure",   "(max-width: 900px) 92vw, 610px"),
)
DEFAULT_SIZES = "(max-width: 900px) 92vw, 800px"


def responsive_images():
    """Point every photograph at its WebP variants.

    A phone was downloading the same file a desktop gets. The variants exist
    on disk; this writes them into srcset and leaves the browser to choose.
    Images with no variants (logos, icons, og cards) are left alone.
    """
    import glob
    for root, _dirs, files in os.walk(DIST):
        for f in files:
            if not f.endswith(".html"):
                continue
            path = os.path.join(root, f)
            doc = BeautifulSoup(open(path, encoding="utf-8").read(), "html.parser")
            touched = False
            first = True
            for img in doc.find_all("img"):
                src = (img.get("src") or "").strip()
                if "assets/img/" not in src or src.endswith(".svg"):
                    continue
                rel = src.split("assets/img/", 1)[1]
                stem, _ext = os.path.splitext(rel)
                disk = sorted(glob.glob(os.path.join("src/assets/img",
                                                     stem + "-[0-9]*.webp")))
                widths = []
                for d in disk:
                    tail = os.path.basename(d).rsplit("-", 1)[1][:-5]
                    if tail.isdigit():
                        widths.append(int(tail))
                if not widths:
                    continue
                widths.sort()
                base = src.split("assets/img/", 1)[0] + "assets/img/"
                img["srcset"] = ", ".join(f"{base}{stem}-{w}.webp {w}w" for w in widths)
                img["src"] = f"{base}{stem}-{widths[-1]}.webp"
                cls = " ".join(img.parent.get("class", []) or []) + " " + \
                      " ".join((img.parent.parent.get("class", []) or [])
                               if img.parent.parent else [])
                img["sizes"] = next((v for k, v in SIZES if k in cls), DEFAULT_SIZES)
                if not img.get("decoding"):
                    img["decoding"] = "async"
                # The first photograph on a page is the one the visitor waits
                # for. Deferring it costs a round trip at exactly the wrong
                # moment, which is what lazy-loading the opening work card did.
                if first:
                    del img["loading"]
                    img["fetchpriority"] = "high"
                    first = False
                touched = True
            if touched:
                write(path, str(doc))


def main():
    data = json.load(open("src/content.json", encoding="utf-8"))
    POSTS, PRODUCTS, CATS = data["POSTS"], data["PRODUCTS"], data["SHOP_CATS"]
    src = BeautifulSoup(open(SRC, encoding="utf-8").read(), "html.parser")

    if os.path.exists(DIST):
        shutil.rmtree(DIST)
    os.makedirs(DIST)
    # Variants first: a photograph added since the last build would otherwise
    # ship at full size with no srcset, and nothing would say so.
    # The variants are committed, so a missing Pillow must not take the whole
    # deploy down — it only means nothing new was generated this run.
    r = subprocess.run([sys.executable, "-I", "tools/make-variants.py"],
                       stdout=subprocess.DEVNULL, stderr=subprocess.PIPE, text=True)
    if r.returncode:
        print("  note: image variants not regenerated —",
              (r.stderr or "").strip().splitlines()[-1:] or "unknown error")

    # The original JPEGs stay in src as the masters the variant script reads,
    # but shipping them too would put a second copy of every photograph on the
    # CDN that nothing requests.
    def superseded(folder, names):
        drop = set()
        for n in names:
            stem, ext = os.path.splitext(n)
            if ext.lower() in (".jpg", ".jpeg", ".png") and \
                    any(x.startswith(stem + "-") and x.endswith(".webp") for x in names):
                drop.add(n)
        return drop

    shutil.copytree("src/assets", os.path.join(DIST, "assets"), ignore=superseded)

    # Content-hash the three assets that change under a fixed name. Without this
    # a returning visitor keeps whatever app.css their browser cached — the
    # Cache-Control fix only helps responses served after it, and anyone who
    # visited earlier is pinned for a year. A new filename sidesteps all of it.
    ASSETS = {}
    for name in ("app.css", "app.js", "content.js", "bidtool.js"):
        path = os.path.join(DIST, "assets", name)
        with open(path, "rb") as fh:
            digest = hashlib.sha256(fh.read()).hexdigest()[:10]
        stem, ext = os.path.splitext(name)
        hashed = f"{stem}.{digest}{ext}"
        os.rename(path, os.path.join(DIST, "assets", hashed))
        ASSETS[name] = hashed
    print("  assets: " + ", ".join(ASSETS.values()))
    if os.path.exists("src/studio.html"):
        studio = open("src/studio.html", encoding="utf-8").read()
        studio = studio.replace("assets/content.js", "assets/" + ASSETS["content.js"])
        with open(os.path.join(DIST, "studio.html"), "w", encoding="utf-8") as fh:
            fh.write(studio)

    # The admin is the same editor wired to the repository: it signs in with
    # GitHub and commits, so an edit publishes itself. It lives at /admin/ so
    # the Pages Functions under /api sit beside it.
    if os.path.exists("src/admin.html"):
        os.makedirs(os.path.join(DIST, "admin"), exist_ok=True)
        with open(os.path.join(DIST, "admin", "index.html"), "w", encoding="utf-8") as fh:
            fh.write(open("src/admin.html", encoding="utf-8").read())
    urls = []

    person = {
        "@context": "https://schema.org", "@type": "Person",
        "@id": SITE + "/#person", "name": "Shoura George",
        # Arabic writes this name several ways — the ه / ة / ى / ي ending is
        # interchangeable in everyday Egyptian spelling, and Google currently
        # "corrects" شوره to سورة. Listing the real variants tells it these are
        # one person rather than four strangers.
        "alternateName": ["شوره جورج", "شورة جورج", "شورى جورج", "شوري جورج",
                          "Shoura", "شوره"],
        "url": SITE, "email": CONTACT, "telephone": PHONE,
        # A bare URL leaves a search engine to fetch the file before it knows
        # whether the picture is worth showing. Declared size and caption let it
        # decide from the markup, and name whose face this is.
        "image": {"@type": "ImageObject",
                  "url": SITE + "/assets/img/shoura-george-portrait.jpg",
                  "width": 1500, "height": 1000,
                  "caption": "Shoura George"},
        "jobTitle": "Business Development & Project Manager",
        "sameAs": [LINKEDIN],
        "address": {"@type": "PostalAddress", "addressLocality": "Cairo", "addressCountry": "EG"},
        "knowsLanguage": ["ar", "en"],
        "knowsAbout": ["Business Development", "Market Research", "Feasibility Studies",
                       "Tenders and Proposals", "Brand Development", "Project Management",
                       "NFC Solutions", "ERP Selection"],
    }
    biz = {
        "@context": "https://schema.org", "@type": "ProfessionalService",
        "@id": SITE + "/#business", "name": "Shoura George — Business Development",
        "url": SITE, "email": CONTACT, "telephone": PHONE,
        "image": SITE + "/assets/img/og-cover.jpg",
        "address": {"@type": "PostalAddress", "addressLocality": "Cairo", "addressCountry": "EG"},
        "areaServed": [{"@type": "Country", "name": "Egypt"},
                       {"@type": "Country", "name": "United Arab Emirates"},
                       {"@type": "Country", "name": "Saudi Arabia"}],
        "founder": {"@id": SITE + "/#person"},
        "sameAs": [u for _, u, _, _ in ACTIVE_SOCIAL if "wa.me" not in u],
        "hasOfferCatalog": {
            "@type": "OfferCatalog", "name": "Services",
            "itemListElement": [
                {"@type": "Offer", "itemOffered": {"@type": "Service", "name": n}}
                for n in ["Business Development & Growth", "Market Research & Feasibility",
                          "Branding & Marketing Development", "Digital Solutions & Business Systems",
                          "Project Leadership & Execution", "Proposals, Tenders & Business Launch",
                          "NFC Solutions"]]},
    }

    def tidy(u):
        """The served URL, not the file name.

        Pages answers /about.html with a redirect to /about, so a canonical of
        /about.html points at a URL that redirects — the page nominates an
        address it does not sit at. Canonical, hreflang, og:url and the sitemap
        all name the address the visitor actually lands on."""
        if u.endswith("/index.html"):
            return u[: -len("index.html")]
        if u.endswith(".html") and not u.endswith("/404.html"):
            return u[: -len(".html")]
        return u

    def shell(lang, lroot, aroot, title, desc, canon, alt_abs, alt_local, body,
              jsonld=None, og_type="website", page_key=""):
        rtl = lang == "ar"
        # The page that is about the person carries the card with his face;
        # every other page carries the house cover.
        og_file = "og-about.jpg" if page_key == "about" else "og-cover.jpg"
        canon, alt_abs = tidy(canon), tidy(alt_abs)
        CSS_FILE, APP_FILE, CONTENT_FILE = (
            ASSETS["app.css"], ASSETS["app.js"], ASSETS["content.js"])
        nav = "".join(
            '<a href="{}"{}>{}</a>'.format(
                lroot + p, ' class="on"' if k == page_key else "",
                esc(ar if rtl else en))
            for k, p, en, ar in NAV)
        ld = "\n".join(
            f'<script type="application/ld+json">{json.dumps(j, ensure_ascii=False)}</script>'
            for j in (jsonld or []))
        return f'''<!DOCTYPE html>
<html lang="{lang}" dir="{"rtl" if rtl else "ltr"}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="{canon}">
<link rel="alternate" hreflang="{lang}" href="{canon}">
<link rel="alternate" hreflang="{'en' if rtl else 'ar'}" href="{alt_abs}">
<link rel="alternate" hreflang="x-default" href="{alt_abs if rtl else canon}">
<meta name="author" content="Shoura George">
<meta name="robots" content="index,follow,max-image-preview:large,max-snippet:-1">
<meta property="og:site_name" content="Shoura George">
<meta property="og:locale" content="{'ar_EG' if rtl else 'en_US'}">
<meta property="og:type" content="{og_type}">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{canon}">
<meta property="og:image" content="{SITE}/assets/img/{og_file}">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{title}">
<meta name="twitter:description" content="{desc}">
<meta name="twitter:image" content="{SITE}/assets/img/{og_file}">
<meta name="theme-color" content="#0E2A29">
<link rel="icon" href="{aroot}assets/img/favicon.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="{aroot}assets/img/apple-touch-icon.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Spectral:ital,wght@0,300;0,400;0,500;0,600;1,400&family=Inter:wght@300;400;500;600&family=IBM+Plex+Sans+Arabic:wght@300;400;500;600&display=swap" rel="stylesheet">
<link rel="stylesheet" href="{aroot}assets/{CSS_FILE}">
{ld}
</head>
<body data-lang="{lang}" data-root="{aroot}">
<div id="progress"></div>
<header>
<div class="wrap nav">
  <a class="brand" href="{lroot}index.html" aria-label="SHOURA"><span class="wm" aria-hidden="true"></span><span class="wm-rule" aria-hidden="true"></span></a>
  <nav class="nav-links" id="navLinks">{nav}</nav>
  <div class="nav-tools">
    <a class="lang" href="{alt_local}" hreflang="{'en' if rtl else 'ar'}">{'EN' if rtl else 'عربي'}</a>
    <button class="cart-btn" id="cartBtn" aria-label="{'السلة' if rtl else 'Basket'}">
      <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5"><path d="M6 2 3 6v14a2 2 0 0 0 2 2h14a2 2 0 0 0 2-2V6l-3-4z"/><path d="M3 6h18M16 10a4 4 0 0 1-8 0"/></svg>
      <span class="cart-count zero" id="cartCount">0</span>
    </button>
    <a class="btn btn-brass btn-sm" href="{lroot}contact.html">{'ابدأ محادثة' if rtl else 'Start a conversation'}</a>
  </div>
  <button class="nav-toggle" id="navToggle" aria-label="{'القائمة' if rtl else 'Menu'}">
    <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6"><path d="M3 6h18M3 12h18M3 18h18"/></svg>
  </button>
</div>
</header>
<main>{body}</main>
{footer(lang, lroot, aroot)}
{drawer_modal(lang)}
<script src="{aroot}assets/{CONTENT_FILE}"></script>
<script src="{aroot}assets/{APP_FILE}"></script>
</body>
</html>'''

    def footer(lang, lroot, aroot):
        rtl = lang == "ar"
        links = "".join(
            f'<li><a href="{lroot}{p}">{esc(ar if rtl else en)}</a></li>'
            for k, p, en, ar in NAV if k != "contact")
        return f'''<footer>
<div class="wrap">
  <div class="foot-grid">
    <div>
      <img src="{aroot}assets/img/wordmark-white.svg" alt="Shoura George" width="249" height="46">
      <p style="color:rgba(244,241,233,.6);font-size:.88rem;max-width:34ch">{'تطوير أعمال واستراتيجية وتنفيذ — بشبكة متخصصين خلف العمل.' if rtl else 'Business development, strategy and execution — with a specialist network behind the work.'}</p>
    </div>
    <div><p class="foot-h">{'تصفح' if rtl else 'Navigate'}</p><ul>{links}</ul></div>
    <div><p class="foot-h">{'تواصل' if rtl else 'Contact'}</p><ul>
      <li><a href="mailto:{CONTACT}">{CONTACT}</a></li>
      <li><a href="https://wa.me/{PHONE.lstrip('+')}">{'+20 12 1010 3290' if not rtl else '+20 12 1010 3290'}</a></li>
    </ul>
    <div class="social">{social_row(lang)}</div></div>
  </div>
  <div class="foot-bot">
    <span>© 2026 {'شوره جورج' if rtl else 'Shoura George'} · shoura.co</span>
    <span>{'القاهرة، مصر' if rtl else 'Cairo, Egypt'}</span>
  </div>
</div>
</footer>'''

    def social_row(lang):
        rtl = lang == "ar"
        out = []
        for key, url, en, ar in ACTIVE_SOCIAL:
            icon = SOCIAL_ICONS.get(key, "")
            label = ar if rtl else en
            out.append(f'<a href="{url}" target="_blank" rel="noopener" aria-label="{label}" title="{label}">'
                       f'<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true">{icon}</svg></a>')
        return "".join(out)

    def drawer_modal(lang):
        rtl = lang == "ar"
        return f'''<div class="overlay" id="overlay"></div>
<aside class="drawer" id="drawer" aria-label="{'السلة' if rtl else 'Basket'}">
  <div class="drawer-head"><p class="drawer-title">{'سلتك' if rtl else 'Your basket'}</p>
    <button id="cartClose" aria-label="{'إغلاق' if rtl else 'Close'}"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" width="20" height="20"><path d="M18 6 6 18M6 6l12 12"/></svg></button></div>
  <div class="drawer-items" id="cartItems"></div>
  <div class="drawer-foot">
    <div class="drawer-total"><span>{'الإجمالي' if rtl else 'Total'}</span><span class="price" id="cartTotal">0</span></div>
    <p class="drawer-note">{'إرسال السلة يفتح واتساب وطلبك جاهز. لا يُخصم أي مبلغ هنا — التصميم والتسليم والدفع تُؤكَّد في المحادثة.' if rtl else 'Sending the basket opens WhatsApp with your order ready. Nothing is charged here — design, delivery and payment are confirmed in the conversation.'}</p>
    <a class="btn btn-dark" id="checkout" href="https://wa.me/{PHONE.lstrip('+')}" target="_blank" rel="noopener" style="width:100%;justify-content:center">{'إرسال الطلب على واتساب' if rtl else 'Send order on WhatsApp'}</a>
  </div>
</aside>
<div class="modal" id="modal" role="dialog" aria-modal="true">
  <div class="modal-bg" id="modalBg"></div>
  <div class="modal-box">
    <button class="modal-close" id="modalClose" aria-label="{'إغلاق' if rtl else 'Close'}"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" width="18" height="18"><path d="M18 6 6 18M6 6l12 12"/></svg></button>
    <div class="modal-vis" id="modalVis"></div>
    <div class="modal-body" id="modalBody"></div>
  </div>
</div>'''

    # ------------------------------------------------ section pages
    for key, out in PAGES:
        view = src.find(id="v-" + key)
        for lang in ("en", "ar"):
            lroot, aroot = "", ("" if lang == "en" else "../")
            node = resolve(BeautifulSoup(str(view), "html.parser"), lang)
            node = rewrite_links(node, lroot, aroot)
            inner = node.find(id="v-" + key)
            body = "".join(str(c) for c in inner.contents)

            prefix = "" if lang == "en" else "ar/"
            tail   = "" if out == "index.html" else out
            canon  = f"{SITE}/{prefix}{tail}"
            alt_abs = f"{SITE}/{'' if lang == 'ar' else 'ar/'}{tail}"
            alt_local = other_lang_href(lang, aroot, key)
            title, desc = META[key][lang]

            if key == "insights":
                body = body.replace('<div class="posts" id="postGrid"></div>',
                    ('<h2 class="sr-only">%s</h2>' % ("المقالات" if lang == "ar" else "Articles"))
                    + '<div class="posts" id="postGrid">' + posts_grid(POSTS, lang, lroot, aroot, True) + '</div>')
            if key == "services":
                body = body.replace('<div class="svc rv">',
                    ('<h2 class="sr-only">%s</h2>' % ("المسارات الستة" if lang == "ar" else "The six tracks"))
                    + '<div class="svc rv">', 1)
            if key == "work":
                body = body.replace('<div class="work rv">',
                    ('<h2 class="sr-only">%s</h2>' % ("المشاريع" if lang == "ar" else "Projects"))
                    + '<div class="work rv">', 1)
            if key == "home":
                body = body.replace('<div class="posts rv" id="homePosts"></div>',
                    '<div class="posts rv" id="homePosts">' + posts_grid(POSTS[:3], lang, lroot, aroot, False) + '</div>')
            if key == "shop":
                body = body.replace('<div class="shop-bar" id="shopBar"></div>',
                    '<div class="shop-bar" id="shopBar">' + cats_bar(CATS, lang) + '</div>')
                body = body.replace('<div class="prods" id="shopGrid"></div>',
                    ('<h2 class="sr-only">%s</h2>' % ("المنتجات" if lang == "ar" else "Products"))
                    + '<div class="prods" id="shopGrid">' + prods_grid(PRODUCTS, lang) + '</div>')

            ld = [person, biz] if key == "home" else []
            if key == "shop":
                ld = [{"@context": "https://schema.org", "@type": "ItemList",
                       "itemListElement": [
                           {"@type": "ListItem", "position": i + 1,
                            "item": {"@type": "Product", "name": p[lang]["name"],
                                     "description": p[lang]["desc"][:300],
                                     "brand": {"@type": "Brand", "name": "Shoura George"},
                                     "offers": {"@type": "Offer", "price": p["price"],
                                                "priceCurrency": "EGP",
                                                "availability": "https://schema.org/InStock",
                                                "url": canon}}}
                           for i, p in enumerate(PRODUCTS)]}]
            if key == "contact":
                ld = [{"@context": "https://schema.org", "@type": "ContactPage",
                       "url": canon, "mainEntity": {"@id": SITE + "/#person"}}]
            ld.append(breadcrumb(key, lang, canon))

            write(os.path.join(DIST, prefix, out),
                  shell(lang, lroot, aroot, esc(strip_tags(title)), esc(strip_tags(desc)),
                        canon, alt_abs, alt_local, body, jsonld=ld, page_key=key))
            urls.append((tidy(canon), "weekly" if key in ("home", "insights", "shop") else "monthly",
                         "1.0" if key == "home" else "0.8"))

    # ------------------------------------------------ article pages
    for p in POSTS:
        for lang in ("en", "ar"):
            lroot, aroot = "../", ("../" if lang == "en" else "../../")
            prefix = "" if lang == "en" else "ar/"
            canon  = f"{SITE}/{prefix}insights/{p['slug']}.html"
            alt_abs = f"{SITE}/{'' if lang == 'ar' else 'ar/'}insights/{p['slug']}.html"
            alt_local = other_lang_href(lang, aroot, "insights", p["slug"])
            t = p[lang]
            others = [o for o in POSTS if o["slug"] != p["slug"]][:2]
            ld = [{
                "@context": "https://schema.org", "@type": "Article",
                "headline": t["title"][:110], "description": t["excerpt"],
                "inLanguage": lang, "datePublished": p["date"], "dateModified": p["date"],
                "author": {"@id": SITE + "/#person"},
                "publisher": {"@id": SITE + "/#business"},
                "image": f"{SITE}/{p['img']}", "url": canon,
                "mainEntityOfPage": {"@type": "WebPage", "@id": canon},
                "articleSection": p["topic"][lang],
                "timeRequired": f"PT{p['read']}M",
            }, breadcrumb("post", lang, canon, t["title"])]

            body = f'''
<div class="art-hero">
  <div class="narrow">
    <div class="post-meta"><span>{esc(p["topic"][lang])}</span>
      <span class="d">{fmt_date(p["date"], lang)} · {p["read"]} {"د" if lang=="ar" else "min"}</span></div>
    <h1>{esc(t["title"])}</h1>
    <p class="lede">{esc(t["excerpt"])}</p>
  </div>
</div>
<div class="article"><div class="narrow art-body">
{article_body(t["body"])}
  <div class="art-foot">
    <a class="btn btn-outline" href="{lroot}insights.html">{"كل المقالات" if lang=="ar" else "All articles"}</a>
    <a class="btn btn-dark" href="{lroot}contact.html">{"ناقش مشروعك" if lang=="ar" else "Discuss your project"}</a>
  </div>
  <div style="margin-top:56px">
    <span class="eyebrow">{"اقرأ أيضًا" if lang=="ar" else "Read next"}</span>
    <div class="posts" style="grid-template-columns:repeat(2,1fr);margin-top:8px">
      {"".join(post_card(o, lang, lroot, aroot) for o in others)}
    </div>
  </div>
</div></div>'''
            write(os.path.join(DIST, prefix, "insights", p["slug"] + ".html"),
                  shell(lang, lroot, aroot,
                        esc(t["title"] + (" — شوره جورج" if lang == "ar" else " — Shoura George")),
                        esc(t["excerpt"]),
                        canon, alt_abs, alt_local, body, jsonld=ld,
                        og_type="article", page_key="insights"))
            urls.append((tidy(canon), "yearly", "0.7"))

    # ------------------------------------------------ project case studies
    for pr in PROJECTS:
        for lang in ("en", "ar"):
            lroot, aroot = "../", ("../" if lang == "en" else "../../")
            prefix = "" if lang == "en" else "ar/"
            canon = f"{SITE}/{prefix}work/{pr['slug']}.html"
            alt_abs = f"{SITE}/{'' if lang == 'ar' else 'ar/'}work/{pr['slug']}.html"
            alt_local = ("../work/" if lang == "en" else "../../ar/work/")
            alt_local = (aroot + ("ar/" if lang == "en" else "") + "work/" + pr["slug"] + ".html")
            L = lambda d: d[lang]

            ld = [{
                "@context": "https://schema.org", "@type": "CreativeWork",
                "name": strip_tags(L(pr["title"])), "description": strip_tags(L(pr["lede"])),
                "inLanguage": lang, "url": canon,
                "image": f"{SITE}/{pr['img']}",
                "author": {"@id": SITE + "/#person"},
                "creator": {"@id": SITE + "/#person"},
                "mainEntityOfPage": {"@type": "WebPage", "@id": canon},
            }, breadcrumb("project", lang, canon, strip_tags(L(pr["title"])))]

            facts = "".join(
                f'<div class="pf"><dt>{L(k)}</dt><dd>{L(v)}</dd></div>'
                for k, v in pr["facts"])

            secs = []
            for sec in pr["sections"]:
                out = [f'<h2>{L(sec["h"])}</h2>']
                for para in sec.get("p", {}).get(lang, []):
                    out.append(f"<p>{para}</p>")
                if "phases" in sec:
                    out.append('<ol class="phases">')
                    for name, dur, desc in sec["phases"]:
                        out.append(f'<li><div class="ph-top"><b>{L(name)}</b>'
                                   f'<span>{L(dur)}</span></div><p>{L(desc)}</p></li>')
                    out.append("</ol>")
                for para in sec.get("after", {}).get(lang, []):
                    out.append(f"<p>{para}</p>")
                if "items" in sec:
                    out.append('<dl class="specs">')
                    for name, spec in sec["items"]:
                        out.append(f"<dt>{L(name)}</dt><dd>{L(spec)}</dd>")
                    out.append("</dl>")
                if "quote" in sec:
                    out.append(f'<blockquote class="pq">{L(sec["quote"])}</blockquote>')
                if "palette" in sec:
                    sw = "".join(
                        f'<div class="sw"><span style="background:{hx}"></span>'
                        f'<code>{hx}</code></div>' for hx, _ in sec["palette"])
                    out.append(f'<div class="palette">{sw}</div>')
                secs.append("\n".join(out))

            gal = "".join(
                f'<figure class="pg"><img src="{aroot}{src_}" alt="{L(cap)}" loading="lazy" '
                f'width="{w}" height="{h}"><figcaption><b>{L(cap)}</b> {L(note)}</figcaption></figure>'
                for src_, w, h, cap, note in pr["gallery"])

            body = f'''
<div class="art-hero">
  <div class="narrow">
    <div class="post-meta"><span>{"مشروع" if lang=="ar" else "Project"}</span>
      <span class="d">{L(pr["date"])}</span></div>
    <h1>{L(pr["title"])}</h1>
    <p class="lede">{L(pr["lede"])}</p>
  </div>
</div>
<div class="article"><div class="narrow art-body">
  <dl class="pfacts">{facts}</dl>
  {"".join(secs)}
  <h2>{"العمل نفسه" if lang=="ar" else "The work"}</h2>
  <div class="pgal">{gal}</div>
  <div class="status pstat"><b>{"الحالة:" if lang=="ar" else "Status:"}</b>
    <span> {L(pr["status"])}</span></div>
  <div class="art-foot">
    <a class="btn btn-outline" href="{lroot}work.html">{"كل الأعمال" if lang=="ar" else "All work"}</a>
    <a class="btn btn-dark" href="{lroot}contact.html">{"ناقش مشروعك" if lang=="ar" else "Discuss your project"}</a>
  </div>
</div></div>'''

            write(os.path.join(DIST, prefix, "work", pr["slug"] + ".html"),
                  shell(lang, lroot, aroot,
                        esc(strip_tags(L(pr["title"])) +
                            (" — شوره جورج" if lang == "ar" else " — Shoura George")),
                        esc(strip_tags(L(pr["lede"]))),
                        canon, alt_abs, alt_local, body, jsonld=ld,
                        og_type="article", page_key="work"))
            urls.append((tidy(canon), "yearly", "0.8"))

    # ------------------------------------------------ books and their toolkits
    for bk in BOOKS:
        for lang in ("en", "ar"):
            lroot, aroot = "../", ("../" if lang == "en" else "../../")
            prefix = "" if lang == "en" else "ar/"
            L = lambda d: d[lang]
            base  = f"{SITE}/{prefix}{bk['slug']}"
            abase = f"{SITE}/{'' if lang == 'ar' else 'ar/'}{bk['slug']}"

            title = strip_tags(L(bk["title"]))
            sub   = strip_tags(L(bk["subtitle"]))

            # ---------- the book page ----------
            canon, alt_abs = base + "/", abase + "/"
            alt_local = aroot + ("ar/" if lang == "en" else "") + bk["slug"] + "/"
            ld = [{
                "@context": "https://schema.org", "@type": "Book",
                "name": title, "alternativeHeadline": sub,
                "author": {"@id": SITE + "/#person"},
                "inLanguage": "en", "bookEdition": "First edition",
                "datePublished": "2027", "url": canon,
                "image": f"{SITE}/{bk['cover']}",
                "numberOfPages": 256,
                "about": ["Tenders", "Requests for Proposal", "Business Development",
                          "Proposal Writing", "Public Procurement", "Bid Management",
                          "United Nations Procurement", "UNGM"],
                "mainEntityOfPage": {"@type": "WebPage", "@id": canon},
                "workExample": [
                    {"@type": "Book", "bookFormat": "https://schema.org/EBook",
                     "url": "https://www.amazon.com/dp/B0HWG5G78N",
                     "offers": {"@type": "Offer", "price": "9.99", "priceCurrency": "USD",
                                "availability": "https://schema.org/InStock",
                                "url": "https://www.amazon.com/dp/B0HWG5G78N"}},
                    {"@type": "Book", "bookFormat": "https://schema.org/Paperback",
                     "isbn": "9798152636727", "numberOfPages": 256,
                     "url": "https://www.amazon.com/dp/B0HWGN14MG",
                     "offers": {"@type": "Offer", "price": "24.99", "priceCurrency": "USD",
                                "availability": "https://schema.org/InStock",
                                "url": "https://www.amazon.com/dp/B0HWGN14MG"}},
                ],
            }, breadcrumb("book", lang, canon, title)]

            stats = "".join(f'<div class="bk-st"><b>{n}</b><span>{L(lab)}</span></div>'
                            for lab, n in bk["stats"])

            secs = []
            for sec in bk["sections"]:
                out = [f'<h2>{L(sec["h"])}</h2>']
                for para in sec.get("p", {}).get(lang, []):
                    out.append(f"<p>{para}</p>")
                if "items" in sec:
                    out.append('<dl class="specs">')
                    for n, d in sec["items"]:
                        out.append(f"<dt>{L(n)}</dt><dd>{L(d)}</dd>")
                    out.append("</dl>")
                if "journey" in sec:
                    out.append('<ol class="phases">')
                    for n, d in sec["journey"]:
                        out.append(f'<li><div class="ph-top"><b>{L(n)}</b></div><p>{L(d)}</p></li>')
                    out.append("</ol>")
                secs.append("\n".join(out))

            # Retailer buttons once the listings exist; until then the page asks
            # to be told rather than offering a button that goes nowhere.
            if bk.get("retailers"):
                buy = "".join(
                    f'<a class="btn btn-brass" href="{u}" target="_blank" rel="noopener">'
                    f'{("اشترِ من " if lang == "ar" else "Buy on ") + (L(n) if isinstance(n, dict) else n)}</a>'
                    for n, u in bk["retailers"])
                buy += (f'<a class="btn btn-ghost" href="{lroot}contact.html">'
                        f'{"تواصل مع المؤلف" if lang == "ar" else "Contact the author"}</a>')
            else:
                buy = (f'<a class="btn btn-brass" href="{lroot}contact.html">'
                       f'{"أبلِغني عند صدوره" if lang == "ar" else "Tell me when it is out"}</a>')

            body = f'''
<div class="art-hero bk-hero">
  <div class="wrap bk-top">
    <div class="bk-cover"><img src="{aroot}{bk['cover']}" alt="{title} — cover"
      width="{bk['cover_w']}" height="{bk['cover_h']}"></div>
    <div class="bk-intro">
      <div class="post-meta"><span>{"كتاب" if lang=="ar" else "Book"}</span>
        <span class="d">{L(bk["edition"])}</span></div>
      <h1>{L(bk["title"])}</h1>
      <p class="bk-sub">{sub}</p>
      <p class="lede">{L(bk["lede"])}</p>
      <div class="bk-stats">{stats}</div>
      <div class="bk-cta">{buy}</div>
    </div>
  </div>
</div>
<div class="article"><div class="narrow art-body">
  {"".join(secs)}
  <h2>{"حقيبة الأدوات" if lang=="ar" else "The Toolkit"}</h2>
  <p>{"يأتي مع الكتاب كل نموذج وأمرٍ نصّي وورقة عمل وردت فيه، فارغةً وجاهزةً للاستخدام. "
      "رابطها مطبوع داخل الكتاب، وهي متاحة هنا أيضًا."
      if lang=="ar" else
      "Every template, prompt and worksheet in the book comes with it, blank and ready to "
      "use. The link is printed inside the book, and they are here too."}</p>
  <p><a class="btn btn-brass" href="{lroot}win-engine/toolkit">{
      "افتح حقيبة الأدوات" if lang=="ar" else "Open the toolkit"}</a></p>
  <h2>{"صفحات مرجعية" if lang=="ar" else "Reference pages"}</h2>
  <p>{"صفحات مفتوحة للجميع، تُقرأ وحدها ولا تحتاج الكتاب."
      if lang=="ar" else
      "Open pages. Each stands on its own and needs no copy of the book."}</p>
  <ul>
    <li><a href="{lroot}win-engine/bid-no-bid">{
      "نتقدّم أم لا؟ بطاقة لقرار دخول المناقصة" if lang=="ar" else "Bid or no bid? An interactive scorecard"}</a></li>
    <li><a href="{lroot}win-engine/glossary">{
      "معجم مصطلحات المناقصات" if lang=="ar" else "Glossary of tender terms"}</a></li>
    <li><a href="{lroot}win-engine/where-tenders-are-published">{
      "أين تُنشر المناقصات" if lang=="ar" else "Where tenders are published"}</a></li>
    <li><a href="{lroot}win-engine/claude-skill">{
      "مهارة The Win Engine لـClaude" if lang=="ar" else "The Win Engine skill for Claude"}</a></li>
  </ul>
</div></div>'''

            write(os.path.join(DIST, prefix, bk["slug"], "index.html"),
                  shell(lang, lroot, aroot,
                        esc(f"{title} — {'شوره جورج' if lang=='ar' else 'Shoura George'}"),
                        esc(sub), canon, alt_abs, alt_local, body,
                        jsonld=ld, og_type="book", page_key="book"))
            urls.append((tidy(canon), "monthly", "0.9"))

            # ---------- the toolkit page ----------
            tcanon = base + "/toolkit"
            talt   = abase + "/toolkit"
            talt_local = aroot + ("ar/" if lang == "en" else "") + bk["slug"] + "/toolkit"
            zip_kb = round(os.path.getsize(os.path.join(DIST, TOOLKIT["zip"])) / 1024)
            spath, sname, sdesc = TOOLKIT["start"]
            groups = []
            for g in TOOLKIT["groups"]:
                rows = "".join(
                    f'<a class="tk-row" href="{aroot}assets/toolkit/{g["slug"]}/{fn}" download>'
                    f'<span class="tk-ext">{fn.rsplit(".", 1)[1].upper()}</span>'
                    f'<span class="tk-main"><b>{nen if lang == "en" else nar}</b>'
                    f'<span>{("الفصل " if lang == "ar" else "Chapter ") + str(chn)} &middot; '
                    f'{den if lang == "en" else dar}</span></span>'
                    f'<span class="tk-dl" aria-hidden="true">&#8595;</span></a>'
                    for fn, nen, nar, den, dar, chn in g["tools"])
                groups.append(
                    f'<section class="tk-grp"><h2><span class="tk-n">{g["n"]}</span>'
                    f'{g["t"][lang]}</h2><div class="tk-list">{rows}</div></section>')

            free_line = ("لا شيء هنا يطلب بريدك الإلكتروني، ولا شيء هنا بمقابل. إن كان الكتاب معك، فهذه لك."
                         if lang == "ar" else
                         "Nothing here asks for an email address and nothing here costs anything. "
                         "If you have the book, these are yours.")
            lede_line = ("خمس وعشرون أداة، واحدة في نهاية كل فصل، مرتّبة بأجزاء الكتاب الخمسة — "
                         "قابلة للتعديل، ومُحدَّثة هنا كلما تغيّرت القواعد والبوابات."
                         if lang == "ar" else
                         "Twenty-five tools, one at the end of every chapter, arranged by the book's "
                         "five parts — editable, and kept up to date here as rules and portals change.")
            calc_line = ("الجداول تحسب تلقائيًا: ضع أرقامك في الخلايا المظلّلة واترك الباقي. وأوراق العمل "
                         "للملء بخطّ اليد أو على الشاشة، أيّهما أنسب لك."
                         if lang == "ar" else
                         "The spreadsheets calculate. Put your own numbers in the shaded cells and "
                         "leave the rest alone. The worksheets are for filling in by hand or on "
                         "screen, whichever suits you.")
            fail_line = ("إن خذلتك أداة، قل كيف. النسخ المنشورة هنا لا تتحسّن إلا بملاحظات ممّن استعملها في ميدان حقيقي."
                         if lang == "ar" else
                         "If a tool fails you, say how. The versions online only get better because "
                         "people who used them in anger said what broke.")

            tbody = f'''
<div class="art-hero">
  <div class="narrow">
    <div class="post-meta"><span>{"حقيبة الأدوات" if lang == "ar" else "Toolkit"}</span>
      <span class="d">{L(bk["title"])}</span></div>
    <h1>{"حقيبة أدوات The Win Engine" if lang == "ar" else "The Win Engine Toolkit"}</h1>
    <p class="lede">{lede_line}</p>
    <p class="tk-free">{free_line}</p>
    <p class="tk-free">{"الإصدار 2027 · آخر مراجعة: ديسمبر 2026" if lang == "ar" else "2027 edition · last checked December 2026"}</p>
    <div class="tk-cta">
      <a class="btn btn-brass" href="{aroot}{TOOLKIT["zip"]}" download>{"نزّل كل شيء" if lang == "ar" else "Download everything"} &middot; ZIP {zip_kb} KB</a>
      <a class="btn btn-ghost" href="{aroot}{spath}" download>{sname[lang]} &middot; DOCX</a>
    </div>
  </div>
</div>
<div class="article"><div class="narrow art-body tk-body">
  <p class="tk-start">{sdesc[lang]}</p>
  {"".join(groups)}
  <div class="tk-foot">
    <p>{calc_line}</p>
    <p>{fail_line}</p>
    <p><a class="btn btn-outline" href="{lroot}contact.html">{"أرسل ملاحظة" if lang == "ar" else "Send a note"}</a>
       <a class="btn btn-dark" href="./">{"عن الكتاب" if lang == "ar" else "About the book"}</a></p>
  </div>
</div></div>'''
            write(os.path.join(DIST, prefix, bk["slug"], "toolkit.html"),
                  shell(lang, lroot, aroot,
                        esc(("تولكيت The Win Engine — شوره جورج") if lang=="ar"
                            else "The Win Engine Toolkit — Shoura George"),
                        esc("كل قالب وبرومبت وورقة عمل في كتاب The Win Engine — فاضية "
                            "وجاهزة للاستخدام، مجانًا مع الكتاب."
                            if lang == "ar" else
                            "Every template, prompt and worksheet from The Win Engine — blank "
                            "and ready to use, free with the book."),
                        tcanon, talt, talt_local, tbody,
                        jsonld=[breadcrumb("book", lang, tcanon, "The Win Engine Toolkit")],
                        page_key="book"))
            urls.append((tidy(tcanon), "monthly", "0.9"))

    # ------------------------------------------------ reference pages
    # Each of these can be the first page of the site somebody ever sees, arriving
    # on a search for one term. Every one of them ends by pointing at the book.
    for ref, kind in ((GLOSSARY, "glossary"), (SOURCES, "sources"), (SKILL_PAGE, "skill"),
                      (BIDTOOL, "tool")):
        for lang in ("en", "ar"):
            lroot, aroot = "../", ("../" if lang == "en" else "../../")
            prefix = "" if lang == "en" else "ar/"
            L = lambda d: d[lang]
            canon = f"{SITE}/{prefix}win-engine/{ref['slug']}"
            alt_abs = f"{SITE}/{'' if lang == 'ar' else 'ar/'}win-engine/{ref['slug']}"
            alt_local = aroot + ("ar/" if lang == "en" else "") + "win-engine/" + ref["slug"]
            title = strip_tags(L(ref.get("seo", ref["title"])))

            back = (
                f'<div class="ref-book">'
                f'<img src="{aroot}assets/img/book/win-engine-cover-sm.webp" alt="The Win Engine" '
                f'loading="lazy" width="440" height="629">'
                f'<div><span class="eyebrow">{"من الكتاب" if lang == "ar" else "From the book"}</span>'
                f'<h2>The Win Engine</h2>'
                f'<p>{"هذه الصفحة جزء من حقيبة أدوات الكتاب. والكتاب نفسه هو المنهج الذي تأتي منه — "
                      "من أول فرصة تصادفها إلى خطاب الترسية."
                      if lang == "ar" else
                      "This page is part of the book's toolkit. The book is the method it comes "
                      "from — from the first opportunity you hear about to the award letter."}</p>'
                + (f'<p><a class="btn btn-brass" href="https://www.amazon.com/dp/B0HWG5G78N" target="_blank" '
                   f'rel="noopener">{"الكتاب على أمازون" if lang == "ar" else "Get it on Amazon"}</a></p>'
                   if kind == "tool" else "") +
                f'<p><a class="btn {"btn-ghost" if kind == "tool" else "btn-brass"}" href="{lroot}win-engine/">'
                f'{"عن الكتاب" if lang == "ar" else "About the book"}</a> '
                f'<a class="btn btn-ghost" href="{lroot}win-engine/toolkit">'
                f'{"كل الأدوات" if lang == "ar" else "The whole toolkit"}</a></p></div></div>')

            if kind == "glossary":
                blocks, terms_ld = [], []
                for g in ref["groups"]:
                    rows = ""
                    for en_t, ar_t, en_d, ar_d in g["terms"]:
                        tid = re.sub(r"[^a-z0-9]+", "-", en_t.lower()).strip("-")
                        term = en_t if lang == "en" else ar_t
                        sub = (f'<span class="gl-alt">{ar_t}</span>' if lang == "en"
                               else f'<span class="gl-alt" dir="ltr">{en_t}</span>')
                        rows += (f'<div class="gl-row" id="{tid}">'
                                 f'<dt><a href="#{tid}">{term}</a>{sub}</dt>'
                                 f'<dd>{en_d if lang == "en" else ar_d}</dd></div>')
                        terms_ld.append({"@type": "DefinedTerm", "name": en_t,
                                         "alternateName": ar_t,
                                         "description": en_d, "url": canon + "#" + tid})
                    blocks.append(f'<section class="gl-grp"><h2>{L(g["t"])}</h2>'
                                  f'<dl class="gl-list">{rows}</dl></section>')
                inner = "".join(blocks)
                ld = [{"@context": "https://schema.org", "@type": "DefinedTermSet",
                       "name": title, "description": strip_tags(L(ref["lede"])),
                       "inLanguage": lang, "url": canon,
                       "author": {"@id": SITE + "/#person"},
                       "hasDefinedTerm": terms_ld},
                      breadcrumb("book", lang, canon, title)]
                head_extra = f'<p class="ref-note">{L(ref["note"])}</p>'

            elif kind == "sources":
                blocks = []
                for g in ref["groups"]:
                    rows = ""
                    for name, url, en_d, ar_d, cad in g["rows"]:
                        nm = (f'<a href="{url}" target="_blank" rel="noopener">{name}</a>'
                              if url else name)
                        rows += (f'<div class="src-row"><div class="src-n">{nm}</div>'
                                 f'<div class="src-d">{en_d if lang == "en" else ar_d}</div>'
                                 f'<div class="src-c">{L(cad)}</div></div>')
                    warn = (f'<div class="warn">{L(g["warn"])}</div>' if g.get("warn") else "")
                    blocks.append(f'<section class="src-grp"><h2>{L(g["t"])}</h2>{warn}'
                                  f'<div class="src-list"><div class="src-row src-head">'
                                  f'<div>{"المصدر" if lang == "ar" else "Source"}</div>'
                                  f'<div>{"ماذا يُنشر فيه" if lang == "ar" else "What is published there"}</div>'
                                  f'<div>{"كل كم" if lang == "ar" else "Check"}</div></div>'
                                  f'{rows}</div></section>')
                inner = "".join(blocks)
                ld = [breadcrumb("book", lang, canon, title)]
                head_extra = "".join(f"<p>{x}</p>" for x in ref["intro"][lang]) + (
                    '<p class="ref-note">آخر مراجعة: ديسمبر 2026.</p>' if lang == "ar"
                    else '<p class="ref-note">Last checked December 2026.</p>')

            elif kind == "tool":
                T = ref["ui"][lang]
                i0 = 0 if lang == "en" else 2
                gates = "".join(
                    f'<fieldset class="bt-row" data-name="{esc(g[i0])}"><legend><b>{g[i0]}</b>'
                    f'<span>{g[i0+1]}</span></legend><div class="bt-opts">'
                    f'<label for="g{n}y"><input type="radio" id="g{n}y" name="g{n}" value="1"><span>{T["yes"]}</span></label>'
                    f'<label for="g{n}n"><input type="radio" id="g{n}n" name="g{n}" value="0"><span>{T["no"]}</span></label>'
                    f'</div></fieldset>' for n, g in enumerate(ref["gates"]))
                qs = "".join(
                    f'<fieldset class="bt-row" data-name="{esc(q[i0])}"><legend><b>{q[i0]}</b>'
                    f'<span>{q[i0+1]}</span></legend><div class="bt-opts">'
                    + "".join(f'<label for="q{n}v{v}"><input type="radio" id="q{n}v{v}" name="q{n}" value="{v}"><span>{v}</span></label>'
                              for v in range(4))
                    + '</div></fieldset>' for n, q in enumerate(ref["questions"]))
                inner = (
                    f'<form id="bidtool" class="bt" data-ui="{esc(json.dumps(T, ensure_ascii=False))}">'
                    f'<h2>{L(ref["gates_h"])}</h2><p>{L(ref["gates_p"])}</p>{gates}'
                    f'<h2>{L(ref["score_h"])}</h2><p>{L(ref["score_p"])}</p>{qs}'
                    f'<div class="bt-out" role="status" aria-live="polite"><span class="eyebrow">{T["res"]}</span>'
                    f'<div class="bt-line"><strong id="btD">{T["left"]}</strong>'
                    f'<span class="bt-tot"><b id="btT">0</b> {T["of"]}</span></div><p id="btP"></p></div>'
                    f'<p class="bt-act"><button type="reset" class="btn btn-outline">{T["reset"]}</button> '
                    f'<a class="btn btn-dark" href="{aroot}{ref["sheet"]}" download>{L(ref["dl"])}</a></p></form>'
                    f'<h2>{L(ref["how_h"])}</h2><ul>' + "".join(f"<li>{x}</li>" for x in ref["how"][lang])
                    + f'</ul><p>{L(ref["how_p"])}</p>'
                    + f'<script src="{aroot}assets/{ASSETS["bidtool.js"]}"></script>')
                ld = [{"@context": "https://schema.org", "@type": "WebApplication",
                       "name": title, "description": strip_tags(L(ref["lede"])),
                       "applicationCategory": "BusinessApplication", "operatingSystem": "Any",
                       "inLanguage": lang, "url": canon, "author": {"@id": SITE + "/#person"},
                       "offers": {"@type": "Offer", "price": "0", "priceCurrency": "USD"}},
                      breadcrumb("book", lang, canon, title)]
                head_extra = f'<p class="ref-note">{L(ref["privacy"])}</p>'

            else:  # the Claude skill
                steps = "".join(
                    f'<div class="ph-top"><b>{L(n)}</b></div><p>{L(d)}</p>'
                    for n, d in ref["install"])
                inner = (
                    "".join(f"<p>{x}</p>" for x in ref["body"][lang])
                    + f'<h2>{"طريقة التثبيت" if lang == "ar" else "How to install it"}</h2>'
                    + f'<div class="skill-steps">{steps}</div>'
                    + f'<div class="warn">{L(ref["format_note"])}</div>'
                    + f'<h2>{"ما لا تفعله" if lang == "ar" else "What it does not do"}</h2>'
                    + f'<p>{L(ref["limits"])}</p>'
                    + f'<p><a class="btn btn-brass" href="{aroot}{ref["doc"]}" download>SKILL.md</a> '
                      f'<a class="btn btn-outline" href="{aroot}{ref["doc2"]}" download>README.txt</a></p>')
                ld = [breadcrumb("book", lang, canon, title)]
                head_extra = ""

            dl = ""  # the 2027 toolkit has no Word copies of the reference pages

            rbody = f'''
<div class="art-hero">
  <div class="narrow">
    <div class="post-meta"><span>{"مرجع" if lang == "ar" else "Reference"}</span>
      <span class="d">The Win Engine</span></div>
    <h1>{L(ref["title"])}</h1>
    <p class="lede">{L(ref["lede"])}</p>
  </div>
</div>
<div class="article"><div class="narrow art-body ref-body">
  {head_extra}{dl}
  {inner}
  {back}
</div></div>'''

            write(os.path.join(DIST, prefix, "win-engine", ref["slug"] + ".html"),
                  shell(lang, lroot, aroot,
                        esc(f"{title} — {'شوره جورج' if lang == 'ar' else 'Shoura George'}"),
                        esc(strip_tags(L(ref["lede"]))),
                        canon, alt_abs, alt_local, rbody,
                        jsonld=ld, og_type="article", page_key="book"))
            urls.append((canon, "yearly", "0.8"))

    # ------------------------------------------------ _redirects
    # The toolkit URL is printed inside the book beside a QR code. Once an
    # edition ships, every spelling a reader might type has to land somewhere
    # real — including the one the About the Author page got wrong.
    write(os.path.join(DIST, "_redirects"), "\n".join([
        "/winengine/toolkit   /win-engine/toolkit   301",
        "/winengine           /win-engine/          301",
        "/win/toolkit         /win-engine/toolkit   301",
        "/win                 /win-engine/          301",
        "/toolkit             /win-engine/toolkit   301",
        "/the-win-engine      /win-engine/          301",
        "/book                /win-engine/          301",
        "/ar/winengine/toolkit /ar/win-engine/toolkit 301",
        "/ar/toolkit          /ar/win-engine/toolkit 301",
        # The 2026 draft toolkit lived in other folders. Its files are gone;
        # anything that still points at them lands on the current toolkit.
        "/assets/toolkit/01-discover/*          /win-engine/toolkit   301",
        "/assets/toolkit/02-evaluate/*          /win-engine/toolkit   301",
        "/assets/toolkit/03-position/*          /win-engine/toolkit   301",
        "/assets/toolkit/04-decode/*            /win-engine/toolkit   301",
        "/assets/toolkit/05-build/*             /win-engine/toolkit   301",
        "/assets/toolkit/06-win/*               /win-engine/toolkit   301",
        "/assets/toolkit/07-automate-improve/*  /win-engine/toolkit   301",
        "/assets/toolkit/08-worked-examples/*   /win-engine/toolkit   301",
        "/assets/toolkit/09-reference/R1_Where_Tenders_Are_Published.docx /win-engine/where-tenders-are-published 301",
        "/assets/toolkit/09-reference/R2_Glossary.docx /win-engine/glossary 301",
        "",
    ]))

    # ------------------------------------------------ 404
    # Without this, Pages answers an unknown path with the home page, so a
    # mistyped link looks like the site and Google records a soft 404.
    body404 = ('<div class="wrap" style="padding:120px 0;text-align:center">'
               '<p class="eyebrow">404</p>'
               '<h1 style="margin:.2em 0">Page not found</h1>'
               '<p style="color:var(--muted);max-width:50ch;margin:0 auto 26px">'
               'This link does not exist on the site — it may have moved, '
               'or a character may be missing from the address.</p>'
               '<p><a class="btn btn-brass" href="/index.html">Home</a> '
               '<a class="btn btn-outline" href="/marketplace.html">Marketplace</a></p>'
               '<hr style="margin:44px auto;max-width:280px;border:0;'
               'border-top:1px solid rgba(0,0,0,.12)">'
               '<div dir="rtl" lang="ar" style="color:var(--muted)">'
               '<p>اللينك ده مش موجود على الموقع — يمكن اتغيّر أو فيه حرف ناقص.</p>'
               '<p><a href="/ar/index.html">الرئيسية</a> · '
               '<a href="/ar/marketplace.html">المتجر</a></p></div>'
               '</div>')
    html404 = shell("en", "/", "/",  # absolute roots: a 404 is served at any depth
                    "Page not found — Shoura George",
                    "This link does not exist on shoura.co. Go to the home page or the marketplace.",
                    SITE + "/404.html", SITE + "/404.html", "/404.html",
                    body404, page_key="home")
    html404, n = re.subn(r'<meta name="robots" content="[^"]*">',
                         '<meta name="robots" content="noindex, follow">', html404, count=1)
    if not n:
        html404 = html404.replace(
            "</title>", '</title>\n  <meta name="robots" content="noindex, follow">', 1)
    write(os.path.join(DIST, "404.html"), html404)

    # ------------------------------------------------ sitemap / robots / llms
    responsive_images()

    # Pictures were reachable only by crawling the pages that hold them, so the
    # sitemap now names them too, read back out of the files just written rather
    # than kept in a second list that would drift from the markup.
    by_page = {}
    for root, _dirs, files in os.walk(DIST):
        for f in files:
            if not f.endswith(".html"):
                continue
            doc = BeautifulSoup(open(os.path.join(root, f), encoding="utf-8").read(),
                                "html.parser")
            link = doc.find("link", rel="canonical")
            if not link:
                continue
            seen = []
            for img in doc.find_all("img"):
                s = (img.get("src") or "").strip()
                if not s or s.startswith("data:"):
                    continue
                s = SITE + "/assets/" + s.split("assets/", 1)[1] if "assets/" in s else s
                if s.startswith("http") and s not in seen:
                    seen.append(s)
            if seen:
                by_page[link["href"]] = seen

    sm = ['<?xml version="1.0" encoding="UTF-8"?>',
          '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9"',
          '        xmlns:image="http://www.google.com/schemas/sitemap-image/1.1">']
    for u, freq, pri in urls:
        row = [f"  <url><loc>{u}</loc><lastmod>{TODAY}</lastmod>",
               f"<changefreq>{freq}</changefreq><priority>{pri}</priority>"]
        for src in by_page.get(u, [])[:24]:
            row.append(f"<image:image><image:loc>{src}</image:loc></image:image>")
        row.append("</url>")
        sm.append("".join(row))
    sm.append("</urlset>")
    write(os.path.join(DIST, "sitemap.xml"), "\n".join(sm))

    write(os.path.join(DIST, "robots.txt"),
          "User-agent: *\nAllow: /\nDisallow: /studio.html\nDisallow: /admin/\nDisallow: /api/\n\n"
          "# AI answer engines are welcome to read and cite this site\n"
          "User-agent: GPTBot\nAllow: /\n"
          "User-agent: ClaudeBot\nAllow: /\n"
          "User-agent: PerplexityBot\nAllow: /\n"
          "User-agent: Google-Extended\nAllow: /\n\n"
          f"Sitemap: {SITE}/sitemap.xml\n")

    write(os.path.join(DIST, "llms.txt"), llms_txt(POSTS, PRODUCTS, PROJECTS))
    # Every asset under /assets/ is now safe to pin: the stylesheet and the
    # scripts carry a content hash in their filename, so a change produces a
    # new name rather than a stale cache, and images never change under a
    # given name. Pages themselves are not pinned — they must pick up the new
    # asset names on the next visit.
    write(os.path.join(DIST, "_headers"),
          # css/js carry a content hash in the filename, so a change is a new URL
          # and they can be cached forever. Images keep their names when the
          # artwork is replaced, so marking them immutable would leave the old
          # picture on screen for everyone who had already loaded it.
          "/assets/*.css\n  Cache-Control: public, max-age=31536000, immutable\n"
          "/assets/*.js\n  Cache-Control: public, max-age=31536000, immutable\n"
          "/assets/img/*\n  Cache-Control: public, max-age=86400\n"
          "/assets/*\n  Cache-Control: public, max-age=86400\n"
          "/*\n  Cache-Control: public, max-age=0, must-revalidate\n"
          "  X-Content-Type-Options: nosniff\n  Referrer-Policy: strict-origin-when-cross-origin\n")
    print(f"built {len(urls)} pages -> {DIST}/")


def llms_txt(posts, products, projects):
    lines = [
        "# Shoura George — shoura.co", "",
        "> Business development professional based in Cairo, Egypt, working across Egypt,",
        "> the Gulf and beyond. Helps companies identify opportunities, work through",
        "> practical challenges, and turn plans into coordinated projects — executing some",
        "> work directly and leading specialist partners for the rest.", "",
        f"Contact: {CONTACT} · WhatsApp {PHONE} · {LINKEDIN}",
        f"Languages: English and Arabic. Every page exists in both ({SITE}/ and {SITE}/ar/).",
        "", "## What he does",
        "- Business development and growth: opportunity identification, market positioning,",
        "  pricing and commercial model review, partnership development.",
        "- Market research and feasibility studies.",
        "- Branding and marketing development: brand strategy, logo and visual identity,",
        "  print, campaign assets, product visualization.",
        "- Digital solutions and business systems: website planning and coordination,",
        "  ERP selection, workflow automation.",
        "- Project leadership and execution: scoping, partner sourcing, delivery follow-up.",
        "- Proposals and tenders: tender and TOR analysis, technical offers, methodology,",
        "  financial offers and pricing models, expert selection.",
        "- NFC solutions: smart business cards, Google review cards and stands,",
        "  digital menu tags, NFC stickers, team packs.",
        "", "## Experience",
        "- 2025-present: BLI Group — Business Development & Project Manager (Egypt).",
        "- 2025-present: IMC — Business & Brand Development Consultant (Abu Dhabi, UAE).",
        "- 2024-2025: Egyptian Pharaonic Cave — Growth & Business Development Consultant.",
        "- 2020-2024: Tareek Limousine — Founder & Operations Manager.",
        "- 2019-2024: NewCraft — Business Development & Operations Coordinator.",
        "- 2014-2019: Ain Shams University — BSc Food Science & Technology.",
        "", "## Book"]
    for bk in BOOKS:
        lines.append(f"- [{strip_tags(bk['title']['en'])}]({SITE}/{bk['slug']}/) — "
                     f"{strip_tags(bk['subtitle']['en'])}. {strip_tags(bk['lede']['en'])} "
                     f"25 chapters, 5 parts, 25 tools. First edition 2027. "
                     f"Toolkit: {SITE}/{bk['slug']}/toolkit")
    lines += ["", "## Selected work (case studies)"]
    for pr in projects:
        t = strip_tags(pr["title"]["en"])
        lines.append(f"- [{t}]({SITE}/work/{pr['slug']}.html) — {pr['date']['en']}. "
                     f"{strip_tags(pr['card']['en'])}")
    lines += ["", "## Articles"]
    for p in posts:
        lines.append(f"- [{p['en']['title']}]({SITE}/insights/{p['slug']}.html): {p['en']['excerpt']}")
    lines += ["", "## Products (NFC)"]
    for p in products:
        lines.append(f"- {p['en']['name']} — {p['en']['tag']}. {p['en']['desc'][:140]}")
    lines += ["", "## Notes for citation",
              "Project descriptions on this site state the role honestly: executed directly,",
              "led and coordinated, or delivered with specialist partners. Client names and",
              "commercial details are published only with permission, so some projects are",
              "described by sector rather than by client name.", ""]
    return "\n".join(lines)


if __name__ == "__main__":
    main()
