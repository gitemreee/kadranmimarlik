# -*- coding: utf-8 -*-
"""Programmatic SEO motoru: lokasyon veri tabanı + hizmet kümeleri → il, bölge ve lokasyon-hizmet sayfaları.

İndeks kararı (kalite kapısı):
  - Ana içerik ≥ MIN_WORDS kelime
  - Aynı hizmetin daha önce indekslenen bir sayfasıyla 5-kelimelik shingle benzerliği (Jaccard) < MAX_SIM
  Kapıdan geçemeyen sayfalar üretilir ama noindex,follow olur ve sitemap'e girmez."""
import re
from site_gen.core import *  # noqa
from data.geo import PROVINCES, BY_SLUG, DISTANCES, slugify
from data.areas import AREAS, IL_PROFILE
from data.services_seo import (LOC_SERVICES, TESIS, CUSTOMERS, NEEDS, climate_key, CLIMATE_TEXT, MATERIALS, SEASON,
                               FLAG_NOTES, EXAMPLES, PROCESS, CATEGORY_LABEL, CLUSTERS)
from data.local_notes import LOCAL

MIN_WORDS = 450
MAX_SIM = 0.50

# ------------------------------------------------------------------ Türkçe ekler
VOWELS = "aıouAIOUeiöüEİÖÜ"
def _last_vowel(w):
    for ch in reversed(w):
        if ch in VOWELS:
            return ch
    return "a"
def _poss(name):
    """İsim tamlaması ile biten adlar (Rize Yaylaları, Ayder Yaylası) ekten önce kaynaştırma 'n' alır."""
    w = name.split()[-1]
    return " " in name and w.endswith(("ları", "leri", "ası", "esi", "ısı", "isi"))
def locda(name):
    w = name.split()[-1]
    if _poss(name):
        return "%s'nd%s" % (name, "a" if _last_vowel(w) in "aıouAIOU" else "e")
    back = _last_vowel(w) in "aıouAIOU"
    hard = w[-1].lower() in "fstkçşhp"
    return "%s'%s%s" % (name, "t" if hard else "d", "a" if back else "e")
def locdaki(name):
    return locda(name) + "ki"
def locun(name):
    """genitif: Bodrum'un, Antalya'nın, Kaş'ın, Çeşme'nin"""
    w = name.split()[-1]
    v = _last_vowel(w)
    harm = {"a": "ı", "ı": "ı", "o": "u", "u": "u", "e": "i", "i": "i", "ö": "ü", "ü": "ü", "A": "ı", "I": "ı", "O": "u", "U": "u", "E": "i", "İ": "i", "Ö": "ü", "Ü": "ü"}[v]
    n = "n" if w[-1] in VOWELS else ""
    if _poss(name):
        return "%s'n%sn" % (name, harm)
    return "%s'%s%s%s" % (name, n, harm, "n")

# ------------------------------------------------------------------ görsel seçimi
def hero_for(svc, a):
    t = a["type"] if a else None
    m = {"iroko-decking": "marina" if a and "marina" in a["flags"] and t == "boutique" else "pooldeck", "marina-decking": "marina", "ahsap-pergola": "pergola",
         "ahsap-cephe-kaplama": "konut", "otel-mobilyalari": "workshop", "villa-renovasyonu": "villa-dusk", "restoran-renovasyonu": "cafe",
         "ofis-renovasyonu": "ofis", "otel-ic-mimari": "lobby" if t != "cave" else "cave", "otel-restorasyonu": "cave" if t == "cave" else "lobby"}
    if svc in m:
        return m[svc]
    return {"resort": "resort", "boutique": "pergola", "city_business": "lobby", "city_heritage": "lobby", "bosphorus": "room", "thermal": "bath",
            "ski": "room", "nature": "pergola", "cave": "cave", "island": "room", "city_residential": "lobby", "industrial": "ofis"}.get(t, "resort")

# ------------------------------------------------------------------ uygunluk
def eligible(svc, a):
    d = LOC_SERVICES[svc]
    if a["type"] not in d["types"]:
        return False
    if d["need_flags"] and not (d["need_flags"] & a["flags"]):
        return False
    if svc == "iroko-decking" and a["type"] in ("city_residential", "bosphorus") and "villa" not in a["flags"]:
        return False
    if svc == "ahsap-pergola" and a["type"] == "city_residential" and "villa" not in a["flags"]:
        return False
    return True

# ------------------------------------------------------------------ sayfa modeli
class P:
    def __init__(self, **k):
        self.__dict__.update(k)
        self.index = True
        self.reason = ""

def pages_model():
    out = []
    il_used = sorted({a["il"] for a in AREAS.values()})
    for il in il_used:
        prof = IL_PROFILE[il]
        out.append(P(kind="il", il=il, area=None, svc=None, path="/%s/" % il, seo=10 if il in ("antalya", "mugla", "istanbul", "izmir") else 6))
        for svc in prof[3]:
            out.append(P(kind="ilsvc", il=il, area=None, svc=svc, path="/%s/%s/" % (il, svc), seo=11))
    for a in sorted(AREAS.values(), key=lambda x: -x["seo"]):
        out.append(P(kind="area", il=a["il"], area=a, svc=None, path="/%s/%s/" % (a["il"], a["slug"]), seo=a["seo"]))
        for svc in LOC_SERVICES:
            if eligible(svc, a):
                out.append(P(kind="svc", il=a["il"], area=a, svc=svc, path="/%s/%s/%s/" % (a["il"], a["slug"], svc), seo=a["seo"]))
    return out

# ------------------------------------------------------------------ yardımcılar
def nearby_areas(a, n=6):
    same = [x for x in AREAS.values() if x["il"] == a["il"] and x["slug"] != a["slug"]]
    same.sort(key=lambda x: (0 if x.get("parent") == a["slug"] or a.get("parent") == x["slug"] else 1, -x["seo"]))
    code = BY_SLUG[a["il"]]["code"]
    others = [x for x in AREAS.values() if x["il"] != a["il"]]
    others.sort(key=lambda x: (DISTANCES.get(code, {}).get(BY_SLUG[x["il"]]["code"], 9999), -x["seo"]))
    return (same + others)[:n]

def loc_name(p):
    return p.area["name"] if p.area else BY_SLUG[p.il]["name"]

def shingles(text, k=5):
    w = re.findall(r"[a-zçğıöşü0-9]+", text.lower())
    return {" ".join(w[i:i + k]) for i in range(max(0, len(w) - k + 1))}

def words(text):
    return len(re.findall(r"\w+", text))

# ------------------------------------------------------------------ içerik üretimi
def svc_main(p, legacy=None):
    """Lokasyon-hizmet sayfası ana içeriği (HTML) — bölümler briefteki 15 maddeyi izler."""
    d = LOC_SERVICES[p.svc]
    a = p.area
    il = BY_SLUG[p.il]
    name = loc_name(p)
    if a:
        typ, season, flags, profile = a["type"], a["season"], a["flags"], a["profile"]
    else:
        profile, typ, season, _ = IL_PROFILE[p.il]
        flags = set()
    ck = climate_key(a, p.il)
    cat = d["cat"]
    label = d["label"]
    parts = []
    # 3 — bölgeye özel açıklama
    intro = "<p>%s</p>" % esc(profile)
    svcline = {
        "hospitality": "%s; tesisin operasyonuna, sezonuna ve yapı stokuna göre planlanan tasarım, özel üretim ve uygulama hizmetidir." % (locdaki(name) + " " + TESIS[typ] + " için " + label.replace("İ", "i").lower()),
        "timber": "%s, bölgenin iklim koşullarına göre seçilen tür, alt konstrüksiyon ve bağlantı detaylarıyla tasarlanır; tedarik, montaj ve bakım planı tek ekipten yürütülür." % (locdaki(name) + " " + label.replace("İ", "i").lower() + " uygulamaları"),
        "furniture": "%s, oda tipine ve kullanım yoğunluğuna göre tasarlanıp atölyede üretilir; numune onayından sonra seri üretime geçilir ve sahaya etaplı sevk edilir." % (locdaki(name) + " tesisler için " + label.replace("İ", "i").lower()),
        "architecture": "%s, işletmenin çalışma düzenini bozmadan kısa kapanışla ve ön üretim ağırlıklı yürütülür." % (locda(name) + " " + label.replace("İ", "i").lower()),
    }[cat]
    intro += "<p>%s</p>" % esc(svcline[0].upper() + svcline[1:])
    if a and a["aliases"]:
        intro += "<p>Bu sayfa %s çevresindeki %s bölgelerini de kapsar.</p>" % (esc(name), esc(", ".join(a["aliases"])))
    if not a:
        cov = [x["name"] for x in sorted(AREAS.values(), key=lambda x: -x["seo"]) if x["il"] == p.il and eligible(p.svc, x)]
        if cov:
            intro += "<p>Bu sayfa %s genelini; özellikle %s bölgelerindeki talepleri kapsar. Bölgeye özgü notlar için ilgili bölge sayfalarına aşağıdan ulaşabilirsiniz.</p>" % (esc(il["name"]), esc(", ".join(cov)))
    parts.append(("%s %s" % (name, label), intro))
    # 4 — hedef müşteri
    parts.append(("Kimler için?", '<ul class="ticks cols-2">%s</ul>' % "".join("<li>%s</li>" % esc(x) for x in CUSTOMERS[typ])))
    # 5 — bölgenin ihtiyaçları
    needs = "<p>%s</p>" % esc(NEEDS[typ])
    note = LOCAL.get((a["slug"], cat)) if a else None
    if note:
        needs += "<p>%s</p>" % esc(note)
    fl = [FLAG_NOTES[f] for f in sorted(flags) if f in FLAG_NOTES]
    if fl:
        needs += "<ul>%s</ul>" % "".join("<li>%s</li>" % esc(x) for x in fl)
    parts.append(("%s mimari ve ticari ihtiyaçları" % locun(name), needs))
    # 6 — teknik kapsam
    parts.append(("Teknik hizmet kapsamı", '<ul class="ticks cols-2">%s</ul><p>Hizmetin tüm teknik ayrıntıları için <a href="%s">%s</a> sayfasına bakabilirsiniz.</p>' % (
        "".join("<li>%s</li>" % esc(x) for x in d["scope"]), u(p.svc), esc(label))))
    # 7 — iklim ve malzeme
    parts.append(("İklime uygun malzeme önerileri", "<p><strong>%s iklimi:</strong> %s</p><p>%s</p>" % (esc(name), esc(CLIMATE_TEXT[ck]), esc(MATERIALS[cat][ck]))))
    # 8 — süreç
    parts.append(("Proje ve uygulama süreci", "<ol>%s</ol><p>%s</p>" % ("".join("<li>%s</li>" % esc(x) for x in PROCESS), esc(SEASON[season]))))
    # 9 — maliyet faktörleri
    cost = list(d["cost"])
    if "island" in flags: cost.append("Feribot taşıması ve adada depolama")
    if "protected" in flags or "heritage" in flags: cost.append("Koruma kurallarına bağlı malzeme ve izin süreçleri")
    if typ in ("city_business", "city_heritage", "bosphorus", "city_residential"): cost.append("Şehir içi yükleme saatleri ve gece çalışması")
    if typ == "ski": cost.append("Dağ yolu erişimi ve kısa uygulama penceresi")
    parts.append(("Maliyeti etkileyen faktörler", '<ul class="ticks">%s</ul><p class="muted">Bağlayıcı fiyat yerinde keşif ve teknik şartname sonrasında, kalem bazlı olarak verilir.</p>' % "".join("<li>%s</li>" % esc(x) for x in cost)))
    # 10 — uygulama örnekleri
    ex = EXAMPLES.get((cat, typ)) or EXAMPLES.get((cat, None)) or EXAMPLES[("hospitality", "resort")]
    parts.append(("Bu bölgede tipik uygulama örnekleri", '<ul class="ticks cols-2">%s</ul><p class="muted">Liste, bölgedeki tesis tipine göre sık görülen iş kalemlerini gösterir; tamamlanmış KADRAN projesi referansı değildir.</p>' % "".join("<li>%s</li>" % esc(x) for x in ex)))
    if legacy:
        for h, b in legacy:
            parts.append((h, b))
    html_ = "".join('<h2%s>%s</h2>%s' % (' id="kapsam"' if i == 0 else "", esc(h), b) for i, (h, b) in enumerate(parts))
    return html_

def local_faq(p):
    d = LOC_SERVICES[p.svc]
    a = p.area
    name = loc_name(p)
    label = d["label"]
    season = a["season"] if a else IL_PROFILE[p.il][2]
    flags = a["flags"] if a else set()
    ck = climate_key(a, p.il)
    if "heritage" in flags or "bosphorus" in flags or "protected" in flags:
        perm = " ".join(FLAG_NOTES[f] for f in ("heritage", "bosphorus", "protected") if f in flags) + " Proje başında yapının ve parselin durumu ilgili idareden teyit edilmelidir."
    else:
        perm = "İç mekân yenilemeleri çoğu durumda yapı ruhsatı gerektirmez; ancak cephe, taşıyıcı sistem, kullanım veya kapasite değişikliği içeren işler belediye ve gerekirse turizm belgesi süreçlerine tabidir. Kapsam belirlenirken birlikte kontrol ediyoruz."
    return [
        ("%s %s için en uygun dönem hangisi?" % (locda(name), label.replace("İ", "i").lower()), SEASON[season]),
        ("%s %s izin gerektirir mi?" % (locda(name), label.replace("İ", "i").lower()), perm),
        ("%s iklimine hangi malzemeler uygundur?" % locun(name), CLIMATE_TEXT[ck] + " " + MATERIALS[d["cat"]][ck]),
        ("%s ofisiniz var mı?" % locda(name), "Hayır. KADRAN İstanbul merkezli bir ekiptir; %s projeleri projeye özel kurulan saha organizasyonu ve proje yöneticisiyle yerinde yürütülür. Keşif ziyaretleri proje kapsamına göre planlanır." % (locdaki(name))),
    ]

# ------------------------------------------------------------------ render yardımcıları (build.py'den çağrılır)
def related_services(p, model_index):
    """Aynı lokasyondaki diğer hizmet sayfaları"""
    out = []
    for q in model_index.get(("loc", p.il, p.area["slug"] if p.area else None), []):
        if q.svc and q.svc != p.svc:
            out.append(q)
    return out

def build_all(render, quick_form_fn, cta_band_fn, legacy_map, write_json):
    model = pages_model()
    idx = {}
    for q in model:
        idx.setdefault(("loc", q.il, q.area["slug"] if q.area else None), []).append(q)
        idx[q.path] = q
    # ---- 1) lokasyon-hizmet sayfalarının ana içeriği ve kalite kapısı
    seen = {}
    svc_pages = sorted([q for q in model if q.svc], key=lambda q: (-(1 if q.path in legacy_map else 0), -q.seo, q.path))
    for q in svc_pages:
        q.main = svc_main(q, legacy_map.get(q.path))
        q.faq = local_faq(q)
        text = re.sub(r"<[^>]+>", " ", q.main) + " " + " ".join(a + " " + b for a, b in q.faq)
        q.words = words(text)
        sh = shingles(text)
        q.maxsim = 0.0
        for other in seen.get(q.svc, []):
            inter = len(sh & other[1]); uni = len(sh | other[1]) or 1
            q.maxsim = max(q.maxsim, inter / uni)
        if q.words < MIN_WORDS:
            q.index, q.reason = False, "içerik yetersiz (%d kelime)" % q.words
        elif q.maxsim >= MAX_SIM:
            q.index, q.reason = False, "aynı hizmetin başka bir bölge sayfasına çok benzer (%.2f)" % q.maxsim
        else:
            seen.setdefault(q.svc, []).append((q.path, sh))
    # ---- 2) render
    # Kapıdan geçemeyen lokasyon-hizmet sayfaları hiç üretilmez (ince/benzer sayfa yayınlamamak için);
    # ilgili talepler bölge sayfasından ana hizmet sayfasına ve lokasyonu seçili teklif formuna yönlenir.
    for q in model:
        if q.kind in ("svc", "ilsvc") and q.index:
            render_svc(q, idx, render, quick_form_fn, cta_band_fn)
    area_seen = []
    for q in model:
        if q.kind == "area":
            render_area(q, idx, render, quick_form_fn, cta_band_fn, area_seen)
        elif q.kind == "il":
            render_il(q, idx, render, quick_form_fn, cta_band_fn)
    return model

def crumbs_for(q):
    il = BY_SLUG[q.il]
    items = [("Ana sayfa", "/"), ("Hizmet Bölgeleri", "/hizmet-bolgeleri/"), (il["name"], "/%s/" % q.il)]
    if q.area:
        items.append((q.area["name"], "/%s/%s/" % (q.il, q.area["slug"])))
    if q.svc:
        items.append((LOC_SERVICES[q.svc]["label"], q.path))
    return items

def chips(pages, label_fn):
    return '<ul class="chips">%s</ul>' % "".join('<li><a href="%s">%s</a></li>' % (x.path, esc(label_fn(x))) for x in pages)

def render_svc(q, idx, render, quick_form_fn, cta_band_fn):
    d = LOC_SERVICES[q.svc]
    name = loc_name(q)
    bc = crumbs_for(q)
    h1 = "%s %s" % (name, d["h1"])
    title = d["title"].format(loc=name)
    if len(title) > 72:
        title = "%s %s | KADRAN" % (name, d["label"])
    desc = d["desc"].format(loc=name, locda=locda(name), locdaki=locdaki(name), tesis=TESIS[q.area["type"] if q.area else IL_PROFILE[q.il][1]])
    if len(desc) > 170:
        desc = desc[:166].rsplit(" ", 1)[0] + "…"
    lead = "%s %s; tasarım, özel üretim, malzeme tedariki ve uygulamayı tek proje ekibiyle yürütüyoruz." % (locdaki(name), TESIS[q.area["type"] if q.area else IL_PROFILE[q.il][1]] + " için " + d["label"].replace("İ", "i").lower())
    loc_param = name
    rel = [x for x in idx.get(("loc", q.il, q.area["slug"] if q.area else None), []) if x.svc and x.svc != q.svc and x.index]
    near = []
    if q.area:
        for na in nearby_areas(q.area, 10):
            x = idx.get("/%s/%s/%s/" % (na["il"], na["slug"], q.svc))
            if x and x.index:
                near.append(x)
        near = near[:6]
    else:
        near = [x for x in idx.values() if isinstance(x, P) and x.kind == "svc" and x.il == q.il and x.svc == q.svc and x.index][:8]
    rel_html = chips(rel, lambda x: LOC_SERVICES[x.svc]["label"]) if rel else '<p class="muted">Bu bölgedeki diğer hizmetler için <a href="%s">bölge sayfasına</a> bakın.</p>' % ("/%s/%s/" % (q.il, q.area["slug"]) if q.area else "/%s/" % q.il)
    near_html = chips(near, lambda x: "%s %s" % (loc_name(x), LOC_SERVICES[x.svc]["label"])) if near else ""
    body = page_hero(bc, CATEGORY_LABEL[d["cat"]] + " · " + name, esc(h1), esc(lead), hero_for(q.svc, q.area), "tr", cta_service=q.svc).replace(
        "?hizmet=%s" % q.svc, "?hizmet=%s&amp;lokasyon=%s" % (q.svc, urllib.parse.quote(loc_param))) + """
<section class="sec"><div class="wrap layout">
  <article class="prose">%(main)s
    <h2>%(name)s için sık sorulan sorular</h2>%(faq)s
    <h2>İlgili hizmetler</h2>%(rel)s
    %(near)s
  </article>
  <aside class="aside">%(form)s</aside>
</div></section>""" % dict(main=q.main, name=esc(name), faq=faq_block(q.faq), rel=rel_html,
                         near=("<h2>Yakın bölgelerde %s</h2>%s" % (esc(d["label"].replace("İ", "i").lower()), near_html)) if near_html else "",
                         form=quick_form_fn("tr", q.svc, name)) + cta_band_fn("tr", "%s %s için keşif planlayalım" % (locdaki(name), d["label"].replace("İ", "i").lower()),
                                                                              "Kapsamınızı paylaşın; proje yöneticimiz bir iş günü içinde dönüş yapsın.", q.svc).replace(
        "?hizmet=%s" % q.svc, "?hizmet=%s&amp;lokasyon=%s" % (q.svc, urllib.parse.quote(loc_param)))
    il = BY_SLUG[q.il]
    area_served = {"@type": "Place", "name": name, "containedInPlace": {"@type": "AdministrativeArea", "name": il["name"], "containedInPlace": {"@type": "Country", "name": "Türkiye"}}}
    sch = [breadcrumb_schema(bc), service_schema("%s — %s" % (d["label"], name), desc, q.path, area=area_served), faq_schema(q.faq)]
    render(q.path, title, desc, body, group="location-services", schema=sch, noindex=not q.index, current="hizmet-bolgeleri", noindex_follow=True)

AREA_MIN_WORDS = 300
AREA_MAX_SIM = 0.55
def render_area(q, idx, render, quick_form_fn, cta_band_fn, area_seen):
    a = q.area
    il = BY_SLUG[q.il]
    bc = crumbs_for(q)
    name = a["name"]
    allsv = [x for x in idx.get(("loc", q.il, a["slug"]), []) if x.svc]
    svcs = [x for x in allsv if x.index]
    other = [x for x in allsv if not x.index]
    near = nearby_areas(a, 8)
    ck = climate_key(a, q.il)
    cards = "".join('<a href="%s"><b>%s %s</b><span>%s</span></a>' % (x.path, esc(name), esc(LOC_SERVICES[x.svc]["label"]),
                    esc(LOC_SERVICES[x.svc]["scope"][0] + ", " + LOC_SERVICES[x.svc]["scope"][1].lower())) for x in svcs)
    for x in other:
        ilp = idx.get("/%s/%s/" % (q.il, x.svc))
        if ilp is not None and ilp.index:
            cards += '<a href="%s"><b>%s %s</b><span>%s genelindeki hizmet sayfası</span></a>' % (ilp.path, esc(il["name"]), esc(LOC_SERVICES[x.svc]["label"]), esc(il["name"]))
        else:
            cards += '<a href="/%s/"><b>%s</b><span>Genel hizmet sayfası</span></a>' % (x.svc, esc(LOC_SERVICES[x.svc]["label"]))
    notes = [LOCAL[(a["slug"], c)] for c in ("hospitality", "timber", "furniture", "architecture") if (a["slug"], c) in LOCAL]
    fl = [FLAG_NOTES[f] for f in sorted(a["flags"]) if f in FLAG_NOTES]
    mats = MATERIALS["timber"][ck]
    faq = [("%s hangi dönemde çalışıyorsunuz?" % locda(name), SEASON[a["season"]]),
           ("%s ofisiniz var mı?" % locda(name), "Hayır. KADRAN İstanbul merkezli bir ekiptir; %s projeleri projeye özel saha organizasyonu ve proje yöneticisiyle yürütülür. Keşif ziyareti kapsam netleştikten sonra planlanır." % locdaki(name)),
           ("%s için teklif nasıl hazırlanır?" % locdaki(name + " projeler"), "Proje türü, alan veya oda sayısı, mevcut çizim ve fotoğraflar ile hedef teslim tarihini paylaşmanız yeterlidir. Ön değerlendirme sonrası yerinde keşif yapılır; bağlayıcı fiyat keşif ve teknik şartname sonrasında kalem bazlı verilir.")]
    art = """<h2 id="kapsam" style="margin-top:0">%(name_da)s hizmetlerimiz</h2><div class="rel" style="grid-template-columns:1fr 1fr">%(cards)s</div>
<h2>Bölgenin yapısı ve ihtiyaçları</h2><p>%(profile)s</p><p>%(needs)s</p>%(notes)s%(flags)s
<h2>İklim, malzeme ve sezon</h2><p>%(climate)s</p><p>%(mats)s</p><p>%(season)s</p>
%(aliases)s
<h2>%(name)s hakkında sık sorulan sorular</h2>%(faq)s
<h2>Yakın bölgeler</h2>%(near)s""" % dict(
        name=esc(name), name_da=esc(locda(name)), cards=cards, profile=esc(a["profile"]), needs=esc(NEEDS[a["type"]]),
        notes="".join("<p>%s</p>" % esc(n) for n in notes), flags=("<ul>%s</ul>" % "".join("<li>%s</li>" % esc(x) for x in fl)) if fl else "",
        climate=esc(CLIMATE_TEXT[ck]), mats=esc(mats), season=esc(SEASON[a["season"]]),
        aliases=("<h2>Kapsanan yerleşimler</h2><p>Bu bölge sayfası %s yerleşimlerini de kapsar.</p>" % esc(", ".join(a["aliases"]))) if a["aliases"] else "",
        faq=faq_block(faq), near='<ul class="chips">%s</ul>' % "".join('<li><a href="/%s/%s/">%s</a></li>' % (n["il"], n["slug"], esc(n["name"])) for n in near))
    text = re.sub(r"<[^>]+>", " ", art)
    sh = shingles(text)
    q.words = words(text)
    q.maxsim = max([len(sh & o) / (len(sh | o) or 1) for o in area_seen] or [0])
    if q.words < AREA_MIN_WORDS:
        q.index, q.reason = False, "içerik yetersiz (%d kelime)" % q.words
    elif q.maxsim >= AREA_MAX_SIM:
        q.index, q.reason = False, "başka bir bölge sayfasına çok benzer (%.2f)" % q.maxsim
    else:
        area_seen.append(sh)
    body = page_hero(bc, "Hizmet bölgesi · " + il["name"], esc(name + " Otel Renovasyonu, Mimarlık ve Ahşap Uygulamaları"),
                     esc(a["profile"]), hero_for(None, a), "tr").replace("/teklif-al/", "/teklif-al/?lokasyon=" + urllib.parse.quote(name)) + \
        '<section class="sec"><div class="wrap layout"><article class="prose">%s</article><aside class="aside">%s</aside></div></section>' % (art, quick_form_fn("tr", "", name)) + cta_band_fn("tr")
    title = "%s Otel Renovasyonu, İç Mimari ve Ahşap Uygulamaları | KADRAN" % name
    if len(title) > 72: title = "%s Otel Renovasyonu ve Ahşap Uygulamaları | KADRAN" % name
    if len(title) > 72: title = "%s Mimarlık ve Renovasyon Hizmetleri | KADRAN" % name
    desc = "%s %s için otel renovasyonu, özel mobilya, iroko decking ve mimari uygulama. Bölgeye özel iklim, sezon ve mevzuat notları; keşif ve teklif." % (locdaki(name), TESIS[a["type"]])
    if len(desc) > 170: desc = desc[:166].rsplit(" ", 1)[0] + "…"
    render(q.path, title, desc, body, group="districts", schema=[breadcrumb_schema(bc), faq_schema(faq)], noindex=not q.index, current="hizmet-bolgeleri")

def render_il(q, idx, render, quick_form_fn, cta_band_fn):
    il = BY_SLUG[q.il]
    prof = IL_PROFILE[q.il]
    bc = crumbs_for(q)
    areas = sorted([a for a in AREAS.values() if a["il"] == q.il], key=lambda x: -x["seo"])
    ilsvcs = [x for x in idx.get(("loc", q.il, None), []) if x.svc and x.index]
    by_dist = {}
    for a in areas:
        for dname in a["district"].split(" / "):
            by_dist.setdefault(dname.strip(), a)
    dist_html = "".join(('<li><a href="/%s/%s/">%s</a></li>' % (q.il, by_dist[d["name"]]["slug"], esc(d["name"])) if d["name"] in by_dist else
                         '<li><a href="/teklif-al/?lokasyon=%s">%s</a></li>' % (urllib.parse.quote(d["name"] + ", " + il["name"]), esc(d["name"]))) for d in il["districts"])
    area_cards = "".join('<a href="/%s/%s/"><b>%s</b><span>%s</span></a>' % (q.il, a["slug"], esc(a["name"]), esc(a["profile"][:120] + "…")) for a in areas)
    svc_cards = chips(ilsvcs, lambda x: "%s %s" % (il["name"], LOC_SERVICES[x.svc]["label"])) if ilsvcs else ""
    body = page_hero(bc, "%s · %s Bölgesi" % (il["name"], il["region"]), esc(il["name"] + " Otel Renovasyonu, Mimarlık ve Ahşap Uygulamaları"), esc(prof[0]),
                     hero_for(None, areas[0] if areas else None), "tr").replace("/teklif-al/", "/teklif-al/?lokasyon=" + urllib.parse.quote(il["name"])) + """
<section class="sec"><div class="wrap">
<h2 id="kapsam" style="margin-bottom:24px">%(il)s içindeki hizmet bölgelerimiz</h2><div class="rel">%(areas)s</div>
%(svc)s
<div class="split top" style="margin-top:56px"><div class="prose"><h2 style="margin-top:0">%(il)s hakkında</h2>
<p><strong>Coğrafi bölge:</strong> %(region)s · <strong>İklim:</strong> %(climate)s%(sea)s</p>
<p>%(il_da)s projeleri İstanbul merkezli ekibimiz ve projeye özel saha organizasyonuyla yürütüyoruz; bölgede şube veya ofisimiz bulunmamaktadır.</p>
<h3>%(il)s ilçeleri</h3><p class="muted" style="font-size:14.5px">Ayrı sayfası olmayan ilçeler için bağlantı, lokasyonu önceden seçilmiş teklif formunu açar.</p><ul class="chips">%(dist)s</ul></div>
<div>%(form)s</div></div></div></section>""" % dict(il=esc(il["name"]), areas=area_cards, svc=("<h2 style=\"margin:56px 0 20px\">%s genelinde hizmetler</h2>%s" % (esc(il["name"]), svc_cards)) if svc_cards else "",
            region=il["region"], climate=esc(il["climate"]), sea=(" · <strong>Kıyı:</strong> " + esc(il["sea"])) if il["sea"] else "", il_da=esc(locdaki(il["name"])), dist=dist_html,
            form=quick_form_fn("tr", "", il["name"])) + cta_band_fn("tr")
    title = "%s Otel Renovasyonu, Mimarlık ve Ahşap Uygulamaları | KADRAN" % il["name"]
    if len(title) > 72: title = "%s Mimarlık ve Renovasyon | KADRAN" % il["name"]
    desc = "%s otel renovasyonu, iç mimari, otel mobilyası ve iroko decking hizmetleri: %s." % (locda(il["name"]), ", ".join(a["name"] for a in areas[:4]))
    if len(desc) > 170: desc = desc[:166].rsplit(" ", 1)[0] + "…"
    if len(desc) < 80: desc += " Bölgeye özel iklim, sezon ve mevzuat notlarıyla keşif ve teklif."
    render(q.path, title, desc, body, group="cities", schema=[breadcrumb_schema(bc)], current="hizmet-bolgeleri")

# ------------------------------------------------------------------ hizmet bölgeleri dizini
def directory_data(model):
    pages = {q.path for q in model if q.index}
    area_by = {}
    for a in AREAS.values():
        for dname in a["district"].split(" / "):
            area_by[(a["il"], dname.strip())] = "/%s/%s/" % (a["il"], a["slug"])
    rows = []
    for p in PROVINCES:
        il_url = "/%s/" % p["slug"] if "/%s/" % p["slug"] in pages else None
        rows.append({"t": "il", "n": p["name"], "il": p["name"], "r": p["region"], "u": il_url, "s": 10 if il_url else p["tourism"] + p["commercial"]})
        for d in p["districts"]:
            rows.append({"t": "ilce", "n": d["name"], "il": p["name"], "r": p["region"], "u": area_by.get((p["slug"], d["name"])), "s": 0})
    for a in AREAS.values():
        rows.append({"t": "bolge", "n": a["name"], "il": BY_SLUG[a["il"]]["name"], "r": BY_SLUG[a["il"]]["region"], "u": "/%s/%s/" % (a["il"], a["slug"]), "s": a["seo"]})
        for al in a["aliases"]:
            rows.append({"t": "bolge", "n": al, "il": BY_SLUG[a["il"]]["name"], "r": BY_SLUG[a["il"]]["region"], "u": "/%s/%s/" % (a["il"], a["slug"]), "s": 1})
    return rows
