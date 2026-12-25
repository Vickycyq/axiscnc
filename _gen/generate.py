# -*- coding: utf-8 -*-
"""Generate i18n TOML files and per-language content files for the Axis CNC Hugo site."""
import os, json
from _gen import i18n_data as d
from _gen import i18n_data2 as d2
from _gen import i18n_data3 as d3
from _gen import i18n_extra
from _gen import i18n_ind
from _gen import i18n_blog

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

ALL = {"en": d.EN}
ALL.update(d.TRANS)
ALL.update(d2.TRANS)
ALL.update(d3.TRANS)

def toml_escape(s):
    return (s.replace("\\", "\\\\").replace('"', '\\"')
             .replace("\n", "\\n").replace("\r", ""))

# ---------- write i18n/<lang>.toml ----------
i18n_dir = os.path.join(ROOT, "i18n")
os.makedirs(i18n_dir, exist_ok=True)
for code, tr in ALL.items():
    merged = dict(i18n_extra.EN)  # English base for all detail strings
    merged.update(tr)             # language-specific overrides
    extra = getattr(i18n_extra, code, {})
    merged.update(extra)          # language-specific detail overrides
    merged.update(i18n_ind.i18n_for(code))  # 8 revised industry names + tags
    merged.update(i18n_blog.cat_i18n(code))  # 6 blog categories
    merged.update(i18n_blog.sub_i18n(code))  # blog subcategories
    merged["footer_desc"] = i18n_extra.FOOTER_DESC.get(code, i18n_extra.FOOTER_DESC["en"])
    merged["footer_mainmenu"] = i18n_extra.FOOTER_MAINMENU.get(code, i18n_extra.FOOTER_MAINMENU["en"])
    # Ensure every base key exists
    for key, val in d.EN.items():
        merged.setdefault(key, val)
    lines = ["# Axis CNC UI translations — " + code.upper()]
    for key, val in merged.items():
        lines.append('%s = "%s"' % (key, toml_escape(val)))
    with open(os.path.join(i18n_dir, code + ".toml"), "w", encoding="utf-8") as f:
        f.write("\n".join(lines) + "\n")

# ---------- page definitions ----------
# Each page: (basename, i18n title key, i18n desc key, weight, layout)
PAGES = [
    ("_index",   "hero_title",     "hero_lead",   1, "home"),
    ("services", "title_services", "hero_lead",   2, "services"),
    ("industries","title_industries","hero_lead", 3, "industries"),
    ("quality",  "title_quality",  "hero_lead",   4, "quality"),
    ("about",    "title_why",      "hero_lead",   5, "about"),
    ("gallery",  "title_work",     "hero_lead",   6, "gallery"),
    ("blog",     "title_blog",     "blog_intro",  7, "blog"),
    ("contact",  "cta_title",      "cta_desc",    8, "contact"),
]

def front_matter(title, desc, weight, layout, lang):
    return ("---\n"
            'title: "%s"\n'
            'description: "%s"\n'
            'weight: %d\n'
            'layout: "%s"\n'
            'lang: "%s"\n'
            '---\n' % (toml_escape(title), toml_escape(desc), weight, layout, lang))

# ---------- write content/<lang>/<page>.md ----------
for code, tr in ALL.items():
    cdir = os.path.join(ROOT, "content", code)
    os.makedirs(cdir, exist_ok=True)
    TR_ALL = dict(d.EN); TR_ALL.update(tr)
    TR_ALL.update(i18n_blog.cat_i18n(code))
    for basename, tkey, dkey, weight, layout in PAGES:
        EN_ALL = dict(d.EN); EN_ALL.update(i18n_extra.EN)
        EN_ALL.update(i18n_blog.cat_i18n("en"))
        title = TR_ALL.get(tkey) or EN_ALL.get(tkey, "")
        desc = TR_ALL.get(dkey) or EN_ALL.get(dkey, "")
        fname = "_index.md" if basename == "_index" else basename + ".md"
        with open(os.path.join(cdir, fname), "w", encoding="utf-8") as f:
            f.write(front_matter(title, desc, weight, layout, code))

# ---------- write data files (structure only; text via i18n) ----------
data_dir = os.path.join(ROOT, "data")
os.makedirs(data_dir, exist_ok=True)

BENEFITS = ["nomoq", "quote", "tol", "shipping", "nda"]
INDUSTRIES = i18n_ind.IND_KEYS  # 8 revised industries, order matters
MATERIALS = {"aluminium": ("AL", "6061/7075"), "stainless": ("SS", "304/316"),
             "titanium": ("TI", "Grade 5"), "brass": ("BR", "C360"),
             "carbon": ("CF", "Composite"), "peek": ("PE", "High-perf"),
             "delrin": ("DE", "Engineering"), "inconel": ("IN", "Exotic")}

def yq(s):
    return '"' + toml_escape(s) + '"'

with open(os.path.join(data_dir, "benefits.yaml"), "w", encoding="utf-8") as f:
    f.write("\n".join("%s: %s" % (k, yq(k)) for k in BENEFITS) + "\n")
with open(os.path.join(data_dir, "industries.yaml"), "w", encoding="utf-8") as f:
    for k in INDUSTRIES:
        f.write("%s:\n  image: %s\n" % (k, yq("/assets/img/industries/" + i18n_ind.IND_IMAGES[k])))
with open(os.path.join(data_dir, "industries-order.yaml"), "w", encoding="utf-8") as f:
    f.write("\n".join("- %s" % k for k in INDUSTRIES) + "\n")

# services -> image + badge tag (badge text is technical/universal)
SERVICES = [
 ("milling","service-milling.png","±0.01 MM"),
 ("turning","svc-turning.jpg","SHAFTS & BORES"),
 ("5axis","service-5axis.png","5-AXIS"),
 ("prototype","svc-prototype.webp","1–500 PCS"),
 ("laser","svc-laser.webp","LASER / WATERJET"),
 ("fabrication","svc-fabrication.webp","WELD / BEND / FINISH"),
]
with open(os.path.join(data_dir, "services.yaml"), "w", encoding="utf-8") as f:
    for k, img, tag in SERVICES:
        f.write("%s:\n  image: %s\n  tag: %s\n" % (
            k, yq("/assets/img/" + img), yq(tag)))
with open(os.path.join(data_dir, "services-order.yaml"), "w", encoding="utf-8") as f:
    f.write("\n".join("- %s" % k for k, _, _ in SERVICES) + "\n")
with open(os.path.join(data_dir, "materials.yaml"), "w", encoding="utf-8") as f:
    for k, (short, grade) in MATERIALS.items():
        f.write("%s:\n  short: %s\n  grade: %s\n" % (k, yq(short), yq(grade)))
with open(os.path.join(data_dir, "faqs.yaml"), "w", encoding="utf-8") as f:
    f.write("\n".join("- q%d" % i for i in range(6)) + "\n")

# blog categories -> subcategory slugs
BLOG_ICONS = {"materials":"layers","processes":"gear","design":"ruler",
              "applications":"globe","finishing":"sparkle","insights":"chart"}
BLOG_COUNTS = {"materials":24,"processes":18,"design":15,
               "applications":16,"finishing":12,"insights":12}
with open(os.path.join(data_dir, "blog.yaml"), "w", encoding="utf-8") as f:
    for cat in i18n_blog.CAT_KEYS:
        f.write("%s:\n  icon: %s\n  count: %d\n  subs:\n" % (
            cat, BLOG_ICONS[cat], BLOG_COUNTS[cat]))
        for i, (slug, en) in enumerate(i18n_blog.SUBS[cat]):
            f.write('    - slug: "%s"\n      count: %d\n' % (slug, 6 - i))
with open(os.path.join(data_dir, "blog-order.yaml"), "w", encoding="utf-8") as f:
    f.write("\n".join("- %s" % c for c in i18n_blog.CAT_KEYS) + "\n")

# ---------- Revised homepage data ----------
with open(os.path.join(data_dir, "home-strip.yaml"), "w", encoding="utf-8") as f:
    for key, icon in [("reliable", "shield"), ("custom", "ruler"), ("engineering", "engineer")]:
        f.write('- key: "%s"\n  icon: "%s"\n' % (key, icon))

with open(os.path.join(data_dir, "home-products.yaml"), "w", encoding="utf-8") as f:
    for i in range(1, 9):
        f.write('- key: %d\n  image: %s\n' % (i, yq("/assets/img/placeholders/product-%d.svg" % i)))

with open(os.path.join(data_dir, "home-services.yaml"), "w", encoding="utf-8") as f:
    for key, icon in [("idea", "bulb"), ("design", "draft"), ("quality", "quality")]:
        f.write('- key: "%s"\n  icon: "%s"\n' % (key, icon))

with open(os.path.join(data_dir, "home-testimonials.yaml"), "w", encoding="utf-8") as f:
    f.write("\n".join('- key: "t%d"' % i for i in range(1, 7)) + "\n")

print("Generated i18n for", len(ALL), "languages")
print("Generated content pages:", len(PAGES) * len(ALL))
print("Generated data files in", data_dir)
