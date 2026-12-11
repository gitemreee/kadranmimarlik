# -*- coding: utf-8 -*-
"""Programmatic SEO motoru: lokasyon veri tabanı + hizmet kümeleri → il, bölge ve lokasyon-hizmet sayfaları.

Yayın kuralları (scaled content / doorway önlemi):
  1. Bir bölgede kategori başına (otel, ahşap, mobilya, mimari) en fazla BİR lokasyon-hizmet sayfası olur; hizmet,
     bölgenin tesis tipine göre seçilir (pick()).
  2. O bölge ve kategori için kaynaklı yerel not yoksa (data/research, data/local_notes) sayfa üretilmez.
  3. Kalite kapısı: SSS hariç ana metin ≥ MIN_WORDS ve daha önce kabul edilen TÜM lokasyon sayfalarıyla
     (aynı bölgenin diğer hizmetleri dahil) 5-kelime shingle Jaccard benzerliği < MAX_SIM.
  4. Bölge ve il sayfaları kendi kapısından geçemezse noindex,follow olur ve sitemap'e girmez."""
import re
from site_gen.core import *  # noqa
from data.geo import PROVINCES, BY_SLUG, DISTANCES
from data.areas import AREAS, IL_PROFILE
from data.services_seo import (LOC_SERVICES, NEEDS, climate_key, CLIMATE_TEXT, MATERIALS, SEASON, FLAG_NOTES, CATEGORY_LABEL,
                               TYPE_LABEL, EXAMPLES_SVC, PERMIT_SVC, PERMIT_KIND, TEKLIF_SVC, SEASON_SPECIAL)
from data.local_notes import LOCAL
from data.research import RESEARCH

MIN_WORDS = 220
MAX_SIM = 0.45
AREA_MIN_WORDS = 270
AREA_MAX_SIM = 0.50
IL_MIN_WORDS = 300
IL_SERVICE = {"antalya": "otel-renovasyonu", "mugla": "otel-renovasyonu", "izmir": "otel-renovasyonu", "istanbul": "otel-ic-mimari"}

# ------------------------------------------------------------------ Türkçe ekler
VOWELS = "aıouAIOUeiöüEİÖÜ"
POSS_SINGLE = {"Konyaaltı", "Beyoğlu", "Kuşadası", "Türkbükü", "Beylikdüzü", "Göltürkbükü", "Palamutbükü", "Hisarönü", "Kemeraltı"}
def _last_vowel(w):
    for ch in reversed(w):
        if ch in VOWELS:
            return ch
    return "a"
def _poss(name):
    """İsim tamlaması ile biten adlar (Rize Yaylaları, Konyaaltı, Kuşadası) ekten önce kaynaştırma 'n' alır."""
    w = name.split()[-1]
    if w in POSS_SINGLE:
        return True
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
    if _poss(name):
        return "%s'n%sn" % (name, harm)
    n = "n" if w[-1] in VOWELS else ""
    return "%s'%s%s%s" % (name, n, harm, "n")
def low(s):
    return s.replace("İ", "i").replace("I", "ı").lower().replace("ıroko", "iroko")

# ------------------------------------------------------------------ bölge yardımcıları
def inland_nature(a):
    return a and a["type"] == "nature" and climate_key(a, a["il"]) in ("blacksea", "forest", "continental", "mountain")

def hero_for(svc, a):
    if a and a.get("hero"):
        return a["hero"]
    t = a["type"] if a else None
    mountain = t == "ski" or inland_nature(a)
    m = {"iroko-decking": "dagevi" if mountain else ("marina" if a and "marina" in a["flags"] and t == "boutique" else "pooldeck"),
         "marina-decking": "marina", "ahsap-pergola": "dagevi" if mountain else "pergola",
         "ahsap-cephe-kaplama": "dagevi" if mountain else "konut", "otel-mobilyalari": "workshop", "villa-renovasyonu": "villa-dusk",
         "restoran-renovasyonu": "cafe", "ofis-renovasyonu": "ofis", "otel-ic-mimari": "cave" if t == "cave" else "lobby",
         "otel-restorasyonu": "cave" if t == "cave" else "lobby"}
    if svc in m:
        return m[svc]
    if mountain:
        return "dagevi"
    return {"resort": "resort", "boutique": "pergola", "city_business": "lobby", "city_heritage": "lobby", "bosphorus": "lobby", "thermal": "bath",
            "nature": "pergola", "cave": "cave", "island": "room", "city_residential": "lobby", "industrial": "ofis"}.get(t, "resort")

def pick(a):
    """Bölge için kategori başına tek hizmet: {kategori: hizmet}"""
    t, f = a["type"], a["flags"]
    out = {}
    if "heritage" in f and t in ("city_heritage", "cave", "island"):
        out["hospitality"] = "otel-restorasyonu"
    elif t in ("city_business", "city_heritage", "bosphorus"):
        out["hospitality"] = "otel-ic-mimari"
    elif t not in ("city_residential", "industrial"):
        out["hospitality"] = "otel-renovasyonu"
    if t == "ski" or inland_nature(a):
        out["timber"] = "ahsap-cephe-kaplama"
    elif t in ("city_residential", "bosphorus"):
        if "villa" in f:
            out["timber"] = "ahsap-pergola"
    elif "marina" in f and t == "industrial":
        out["timber"] = "marina-decking"
    elif t not in ("city_business", "city_heritage", "industrial", "cave"):
        out["timber"] = "iroko-decking"
    if t in ("city_business", "industrial"):
        out["architecture"] = "ofis-renovasyonu"
    elif t in ("city_residential", "city_heritage"):
        out["architecture"] = "restoran-renovasyonu"
    elif "villa" in f and t in ("boutique", "bosphorus", "nature", "resort"):
        out["architecture"] = "villa-renovasyonu"
    if t in ("resort", "boutique", "city_business", "thermal", "ski", "cave"):
        out["furniture"] = "otel-mobilyalari"
    return out

def local_note(a_slug, cat):
    r = RESEARCH.get(a_slug, {}).get("notlar", {}).get(cat)
    return [x for x in (r, LOCAL.get((a_slug, cat))) if x]

def short_name(name):
    return name.split(" ve ")[0]

# ------------------------------------------------------------------ sayfa modeli
class P:
    def __init__(self, **k):
        self.__dict__.update(k)
        self.index = True
        self.reason = ""

def pages_model(legacy_map):
    out = []
    il_used = sorted({a["il"] for a in AREAS.values()})
    legacy_svc = {}  # (il, area_slug|None) -> {cat: svc}
    for path in legacy_map:
        parts = path.strip("/").split("/")
        svc = parts[-1]
        key = (parts[0], parts[1] if len(parts) == 3 else None)
        legacy_svc.setdefault(key, {})[LOC_SERVICES[svc]["cat"]] = svc
    for il in il_used:
        out.append(P(kind="il", il=il, area=None, svc=None, path="/%s/" % il, seo=10 if il in IL_SERVICE else 6))
        if il in IL_SERVICE:
            out.append(P(kind="ilsvc", il=il, area=None, svc=IL_SERVICE[il], path="/%s/%s/" % (il, IL_SERVICE[il]), seo=11))
    for a in sorted(AREAS.values(), key=lambda x: (-x["seo"], x["slug"])):
        out.append(P(kind="area", il=a["il"], area=a, svc=None, path="/%s/%s/" % (a["il"], a["slug"]), seo=a["seo"]))
        chosen = pick(a)
        chosen.update(legacy_svc.get((a["il"], a["slug"]), {}))
        for cat, svc in chosen.items():
            path = "/%s/%s/%s/" % (a["il"], a["slug"], svc)
            if path in legacy_map or local_note(a["slug"], cat):
                out.append(P(kind="svc", il=a["il"], area=a, svc=svc, path=path, seo=a["seo"]))
    return out

# ------------------------------------------------------------------ yardımcılar
def nearby_areas(a, n=6):
    same = [x for x in AREAS.values() if x["il"] == a["il"] and x["slug"] != a["slug"]]
    same.sort(key=lambda x: (0 if x.get("parent") == a["slug"] or a.get("parent") == x["slug"] else 1, -x["seo"]))
    code = BY_SLUG[a["il"]]["code"]
    others = [x for x in AREAS.values() if x["il"] != a["il"] and x["type"] == a["type"]]
    others.sort(key=lambda x: (DISTANCES.get(code, {}).get(BY_SLUG[x["il"]]["code"], 9999), -x["seo"]))
    return (same + others)[:n]

def loc_name(p):
    return p.area["name"] if p.area else BY_SLUG[p.il]["name"]

def shingles(text, k=5):
    w = re.findall(r"[a-zçğıöşü0-9]+", text.lower())
    return {" ".join(w[i:i + k]) for i in range(max(0, len(w) - k + 1))}

def words(text):
    return len(re.findall(r"\w+", text))

def strip(html_):
    return re.sub(r"<[^>]+>", " ", html_)

def aliases_text(a):
    al = [x for x in a["aliases"] if x not in a["name"]]
    if not al:
        return ""
    if len(al) == 1:
        return "Bu sayfa %s çevresindeki %s yerleşimini de kapsar." % (a["name"], al[0])
    return "Bu sayfa %s çevresindeki %s yerleşimlerini de kapsar." % (a["name"], ", ".join(al[:-1]) + " ve " + al[-1])

def sources_html(keys):
    urls = []
    for k in keys:
        for u_ in RESEARCH.get(k, {}).get("kaynaklar", []):
            if u_ not in urls and u_.startswith("http"):
                urls.append(u_)
    if not urls:
        return ""
    def lbl(x):
        rest = re.sub(r"^https?://(www\.)?", "", x).rstrip("/")
        host, _, path = rest.partition("/")
        seg = urllib.parse.unquote(path.split("/")[-1]) if path else ""
        seg = re.sub(r"\.(html?|php|aspx|pdf)$", "", seg).replace("_", " ").replace("-", " ")
        if len(seg) > 48: seg = seg[:46].rsplit(" ", 1)[0] + "…"
        return host + (" — " + seg if seg and not seg.isdigit() else "")
    return ('<h2>Kaynaklar</h2><p class="muted" style="font-size:14.5px">Bu sayfadaki bölgeye ait coğrafi, mevzuat ve erişim bilgileri aşağıdaki kaynaklardan derlenmiştir; '
            'izin ve koruma konuları proje başında yetkili idareden ayrıca teyit edilmelidir.</p><ul class="src">%s</ul>') % "".join(
        '<li><a href="%s" rel="noopener" target="_blank">%s</a></li>' % (esc(x), esc(lbl(x))) for x in urls[:8])

def office_answer(name, il_slug):
    if il_slug == "istanbul":
        return "%s ayrı bir ofisimiz yoktur. KADRAN İstanbul merkezli bir ekiptir; %s projeler proje yöneticisiyle yerinde yürütülür, görüşmeler randevuyla proje sahasında yapılabilir." % (locda(name), locdaki(name))
    return "Hayır. KADRAN İstanbul merkezli bir ekiptir; %s projeler, projeye özel kurulan saha organizasyonu ve proje yöneticisiyle yerinde yürütülür. Keşif ziyareti kapsam netleştikten sonra planlanır." % locdaki(name)

def season_text(a, season):
    if a and a["type"] == "cave":
        return SEASON_SPECIAL["cave"]
    return SEASON[season]

# ------------------------------------------------------------------ lokasyon-hizmet içeriği
def svc_main(p, legacy=None):
    d = LOC_SERVICES[p.svc]
    a = p.area
    il = BY_SLUG[p.il]
    name = loc_name(p)
    season = a["season"] if a else IL_PROFILE[p.il][2]
    flags = a["flags"] if a else set()
    typ = a["type"] if a else IL_PROFILE[p.il][1]
    ck = climate_key(a, p.il)
    cat, label = d["cat"], d["label"]
    parts = []
    # 1 — yerel bağlam
    intro = ""
    if a:
        for n in local_note(a["slug"], cat):
            intro += "<p>%s</p>" % esc(n)
        at = aliases_text(a)
        if at:
            intro += "<p>%s</p>" % esc(at)
    else:
        for para in RESEARCH.get("il:" + p.il, {}).get("bolge", []):
            intro += "<p>%s</p>" % esc(para)
        kids = [x for x in AREAS.values() if x["il"] == p.il]
        if kids:
            intro += "<p>%s bölge bazında hazırlanan rehberlere aşağıdaki bağlantılardan ulaşabilirsiniz: %s.</p>" % (
                esc(locdaki(il["name"]) + " projeler için"), ", ".join('<a href="/%s/%s/">%s</a>' % (x["il"], x["slug"], esc(x["name"])) for x in sorted(kids, key=lambda x: -x["seo"])))
    parts.append(("%s %s" % (name, d["h1"]), intro))
    if a and len(RESEARCH.get(a["slug"], {}).get("bolge", [])) > 1:
        parts.append(("%s proje koşulları" % locdaki(name), "<p>%s</p>" % esc(RESEARCH[a["slug"]]["bolge"][1])))
    # 2 — kapsam
    parts.append(("Hizmet kapsamı", '<ul class="ticks cols-2">%s</ul><p>Yöntem, malzeme ve süreç ayrıntıları <a href="%s">%s</a> sayfasında yer alır.</p>' % (
        "".join("<li>%s</li>" % esc(x) for x in d["scope"]), u(p.svc), esc(label))))
    # 3 — iklim ve malzeme (yalnızca iklimden etkilenen işler)
    if cat in ("timber", "furniture") or p.svc in ("otel-renovasyonu", "villa-renovasyonu"):
        parts.append(("İklim ve malzeme seçimi", "<p>%s</p><p>%s</p>" % (esc(CLIMATE_TEXT[ck]), esc(MATERIALS[cat if cat != "architecture" else "hospitality"][ck]))))
    # 4 — takvim
    st = SEASON_SPECIAL["heritage"] if p.svc == "otel-restorasyonu" and typ != "cave" else season_text(a, season)
    parts.append(("Planlama ve takvim", "<p>%s</p><p>Ön görüşmeden teslime kadar adımlar için <a href=\"/hakkimizda/#surec\">çalışma sürecimize</a> bakabilirsiniz.</p>" % esc(st)))
    # 5 — maliyet
    cost = list(d["cost"])
    if "island" in flags: cost.append("Feribot taşıması ve adada depolama")
    if "protected" in flags or "heritage" in flags: cost.append("Koruma kurallarına bağlı malzeme ve izin süreçleri")
    if typ in ("city_business", "city_heritage", "bosphorus", "city_residential"): cost.append("Şehir içi yükleme saatleri ve mesai dışı çalışma")
    if typ == "ski": cost.append("Dağ yolu erişimi ve kısa uygulama penceresi")
    parts.append(("Maliyeti etkileyen faktörler", '<ul class="ticks">%s</ul><p class="muted">Bağlayıcı fiyat yerinde keşif ve teknik şartname sonrasında, kalem bazlı olarak verilir.</p>' % "".join("<li>%s</li>" % esc(x) for x in cost)))
    # 6 — iş kalemleri
    parts.append(("Bu hizmette tipik iş kalemleri", '<ul class="ticks cols-2">%s</ul><p class="muted">Liste bu hizmette sık görülen iş kalemlerini gösterir; tamamlanmış KADRAN projesi referansı değildir.</p>' % "".join("<li>%s</li>" % esc(x) for x in EXAMPLES_SVC[p.svc])))
    if legacy:
        for h, b in legacy:
            parts.append((h, b))
    return "".join('<h2%s>%s</h2>%s' % (' id="kapsam"' if i == 0 else "", esc(h), b) for i, (h, b) in enumerate(parts))

def local_faq(p):
    d = LOC_SERVICES[p.svc]
    a = p.area
    name = loc_name(p)
    lbl = low(d["label"])
    flags = a["flags"] if a else set()
    perm = PERMIT_SVC[PERMIT_KIND[p.svc]]
    extra = [FLAG_NOTES[f] for f in ("heritage", "bosphorus", "protected") if f in flags]
    if extra:
        perm = " ".join(extra) + " " + perm
    return [
        ("%s %s izin gerektirir mi?" % (locda(name), lbl), perm),
        ("%s %s için teklif hazırlamak için ne gerekir?" % (locda(name), lbl), TEKLIF_SVC[p.svc] + " Ön değerlendirmenin ardından yerinde keşif planlanır; bağlayıcı fiyat keşif ve teknik şartname sonrasında verilir."),
        ("%s ofisiniz var mı?" % locda(name), office_answer(name, p.il)),
    ]

# ------------------------------------------------------------------ plan: içerik + kalite kapısı (render yok)
def plan(legacy_map):
    """legacy_map: {yeni_yol: eski lokasyon sözlüğü (title, desc, h1, lead, sections, faq)}"""
    model = pages_model(legacy_map)
    idx = {}
    for q in model:
        idx.setdefault(("loc", q.il, q.area["slug"] if q.area else None), []).append(q)
        idx[q.path] = q
    accepted = []
    svc_pages = sorted([q for q in model if q.svc], key=lambda q: (-(1 if q.path in legacy_map else 0), -q.seo, q.path))
    for q in svc_pages:
        lg = legacy_map.get(q.path)
        q.legacy = lg
        q.main = svc_main(q, lg["sections"] if lg else None)
        q.faq = local_faq(q)
        if lg and lg.get("faq"):
            q.faq = list(lg["faq"]) + q.faq[2:]
        text = strip(q.main)
        q.words = words(text)
        sh = shingles(text)
        q.maxsim = max([len(sh & o) / (len(sh | o) or 1) for o in accepted] or [0])
        if q.words < MIN_WORDS and not lg:
            q.index, q.reason = False, "içerik yetersiz (%d kelime)" % q.words
        elif q.maxsim >= MAX_SIM and not lg:
            q.index, q.reason = False, "başka bir lokasyon sayfasına çok benzer (%.2f)" % q.maxsim
        else:
            accepted.append(sh)
    for q in model:
        if q.kind == "area":
            plan_area(q, idx)
    area_seen = []
    for q in sorted([q for q in model if q.kind == "area"], key=lambda q: -q.seo):
        q.maxsim = max([len(q.sh & o) / (len(q.sh | o) or 1) for o in area_seen] or [0])
        if q.words < AREA_MIN_WORDS:
            q.index, q.reason = False, "içerik yetersiz (%d kelime)" % q.words
        elif q.maxsim >= AREA_MAX_SIM:
            q.index, q.reason = False, "başka bir bölge sayfasına çok benzer (%.2f)" % q.maxsim
        else:
            area_seen.append(q.sh)
    for q in model:
        if q.kind == "il":
            plan_il(q, idx)
    return model, idx

def svc_children(model):
    """hizmet slug'ı → indekslenen lokasyon sayfaları (hizmet sayfalarındaki 'Öncelikli bölgeler' bloğu için)"""
    out = {}
    for q in model:
        if q.svc and q.index:
            out.setdefault(q.svc, []).append(q)
    for v in out.values():
        v.sort(key=lambda q: (0 if q.kind == "ilsvc" else 1, -q.seo, q.path))
    return out

def render_all(model, idx, render, quick_form_fn, cta_band_fn):
    for q in model:
        if q.svc and q.index:
            render_svc(q, idx, render, quick_form_fn, cta_band_fn)
        elif q.kind == "area":
            render_area(q, idx, render, quick_form_fn, cta_band_fn)
        elif q.kind == "il":
            render_il(q, idx, render, quick_form_fn, cta_band_fn)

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

def fit_title(core, name, suffix=" | KADRAN"):
    for n in (name, short_name(name)):
        t = "%s %s%s" % (n, core, suffix)
        if len(t) <= 62:
            return t
    return "%s %s%s" % (short_name(name), core, suffix) if len(short_name(name) + core) < 70 else "%s %s" % (short_name(name), core)

def fit_desc(s, limit=158):
    if len(s) <= limit:
        return s
    cut = s[:limit].rsplit(" ", 1)[0].rstrip(",;:")
    return cut + "."

def cta_for(season):
    return None if season != "yil" else "Projeniz için keşif planlayalım"

def render_svc(q, idx, render, quick_form_fn, cta_band_fn):
    d = LOC_SERVICES[q.svc]
    name = loc_name(q)
    bc = crumbs_for(q)
    lg = q.legacy
    h1 = (lg or {}).get("h1") or "%s %s" % (name, d["h1"])
    title = (lg or {}).get("title") or fit_title(d["h1"], name)
    desc = (lg or {}).get("desc") or fit_desc(d["desc"].format(loc=name, locda=locda(name), locdaki=locdaki(name)))
    lead = (lg or {}).get("lead") or "%s %s için tasarım, özel üretim, malzeme tedariki ve uygulamayı tek proje ekibiyle yürütüyoruz." % (locda(name), low(d["label"]))
    rel = [x for x in idx.get(("loc", q.il, q.area["slug"] if q.area else None), []) if x.svc and x.svc != q.svc and x.index]
    near = []
    if q.area:
        for na in nearby_areas(q.area, 12):
            for x in idx.get(("loc", na["il"], na["slug"]), []):
                if x.svc == q.svc and x.index:
                    near.append(x)
        near = near[:6]
        hub = "/%s/%s/" % (q.il, q.area["slug"])
    else:
        near = [x for x in idx.values() if isinstance(x, P) and x.kind == "svc" and x.il == q.il and x.svc == q.svc and x.index][:8]
        hub = "/%s/" % q.il
    same_il = near and all(x.il == q.il for x in near)
    rel_html = chips(rel, lambda x: "%s %s" % (name, LOC_SERVICES[x.svc]["label"])) if rel else ""
    rel_html += '<p><a class="link-arrow" href="%s">%s bölge sayfası →</a></p>' % (hub, esc(name))
    near_title = ("%s içindeki diğer bölgelerde %s" % (BY_SLUG[q.il]["name"], low(d["label"]))) if same_il else ("Diğer bölgelerde %s" % low(d["label"]))
    near_html = chips(near, lambda x: "%s %s" % (loc_name(x), LOC_SERVICES[x.svc]["label"])) if near else ""
    loc_q = urllib.parse.quote(name)
    body = page_hero(bc, CATEGORY_LABEL[d["cat"]] + " · " + name, esc(h1), esc(lead), hero_for(q.svc, q.area or top_area(q.il)), "tr", cta_service=q.svc).replace(
        "?hizmet=%s" % q.svc, "?hizmet=%s&amp;lokasyon=%s" % (q.svc, loc_q)) + """
<section class="sec"><div class="wrap layout">
  <article class="prose">%(main)s
    <h2>%(name)s için sık sorulan sorular</h2>%(faq)s
    <h2>İlgili sayfalar</h2>%(rel)s
    %(near)s
    %(src)s
  </article>
  <aside class="aside">%(form)s</aside>
</div></section>""" % dict(main=q.main, name=esc(name), faq=faq_block(q.faq), rel=rel_html,
                         near=("<h2>%s</h2>%s" % (esc(near_title), near_html)) if near_html else "",
                         src=sources_html([q.area["slug"]] if q.area else ["il:" + q.il]),
                         form=quick_form_fn("tr", q.svc, name)) + cta_band_fn("tr", "%s %s için keşif planlayalım" % (locda(name), low(d["label"])),
                                                                              "Kapsamınızı paylaşın; proje yöneticimiz size dönüş yapsın.", q.svc).replace(
        "?hizmet=%s" % q.svc, "?hizmet=%s&amp;lokasyon=%s" % (q.svc, loc_q))
    il = BY_SLUG[q.il]
    area_served = {"@type": "Place", "name": name, "containedInPlace": {"@type": "AdministrativeArea", "name": il["name"], "containedInPlace": {"@type": "Country", "name": "Türkiye"}}}
    sch = [breadcrumb_schema(bc), service_schema("%s — %s" % (d["label"], name), desc, q.path, area=area_served), faq_schema(q.faq)]
    render(q.path, title, desc, body, group="location-services", schema=sch, noindex=not q.index, current="hizmet-bolgeleri")

def top_area(il_slug):
    xs = sorted([a for a in AREAS.values() if a["il"] == il_slug], key=lambda x: -x["seo"])
    return xs[0] if xs else None

# ------------------------------------------------------------------ bölge sayfası
def plan_area(q, idx):
    a = q.area
    il = BY_SLUG[q.il]
    name = a["name"]
    allsv = [x for x in idx.get(("loc", q.il, a["slug"]), []) if x.svc]
    svcs = [x for x in allsv if x.index]
    have = {LOC_SERVICES[x.svc]["cat"] for x in svcs}
    ck = climate_key(a, q.il)
    cards = "".join('<a href="%s"><b>%s %s</b><span>%s</span></a>' % (x.path, esc(name), esc(LOC_SERVICES[x.svc]["h1"]),
                    esc(LOC_SERVICES[x.svc]["scope"][0] + ", " + low(LOC_SERVICES[x.svc]["scope"][1]))) for x in svcs)
    for cat, svc in pick(a).items():
        if cat in have:
            continue
        ilp = idx.get("/%s/%s/" % (q.il, svc))
        if ilp is not None and ilp.index:
            cards += '<a href="%s"><b>%s %s</b><span>%s genelindeki hizmet sayfası</span></a>' % (ilp.path, esc(il["name"]), esc(LOC_SERVICES[svc]["h1"]), esc(il["name"]))
        else:
            cards += '<a href="/%s/"><b>%s</b><span>Hizmetin genel sayfası</span></a>' % (svc, esc(LOC_SERVICES[svc]["h1"]))
    r = RESEARCH.get(a["slug"], {})
    bolge = "".join("<p>%s</p>" % esc(x) for x in r.get("bolge", []))
    notes = [n for c in ("hospitality", "timber", "furniture", "architecture") if c not in have for n in local_note(a["slug"], c)]
    fl = [FLAG_NOTES[f] for f in sorted(a["flags"]) if f in FLAG_NOTES]
    faq = [tuple(x) for x in r.get("sss", [])[:3]]
    faq += [("%s ofisiniz var mı?" % locda(name), office_answer(name, q.il)),
            ("%s projeler için teklif nasıl hazırlanır?" % locdaki(name), "Proje türü, alan veya oda sayısı, mevcut çizim ve fotoğraflar ile hedef teslim tarihini paylaşmanız yeterlidir. Ön değerlendirme sonrası yerinde keşif yapılır; bağlayıcı fiyat keşif ve teknik şartname sonrasında kalem bazlı verilir.")]
    near = nearby_areas(a, 8)
    at = aliases_text(a)
    n_cards = cards.count("<a ")
    q.art = """<h2 id="kapsam" style="margin-top:0">%(name_da)s hizmetlerimiz</h2><div class="rel two%(one)s">%(cards)s</div>
%(bolge_h)s%(notes)s
<h2>Tesis tipi ve ihtiyaçlar</h2><p>%(needs)s</p>%(flags)s
<h2>İklim ve sezon</h2><p>%(climate)s</p><p>%(season)s</p>
%(aliases)s
<h2>%(name)s hakkında sık sorulan sorular</h2>%(faq)s
<h2>Yakın ve benzer bölgeler</h2>%(near)s
%(src)s""" % dict(
        name=esc(name), name_da=esc(locda(name)), cards=cards, one=" one" if n_cards == 1 else "",
        bolge_h=("<h2>%s hakkında</h2>%s" % (esc(name), bolge)) if bolge else "",
        notes="".join("<p>%s</p>" % esc(n) for n in notes), needs=esc(NEEDS[a["type"]]),
        flags=("<ul>%s</ul>" % "".join("<li>%s</li>" % esc(x) for x in fl)) if fl else "",
        climate=esc(CLIMATE_TEXT[ck]), season=esc(season_text(a, a["season"])),
        aliases=("<p>%s</p>" % esc(at)) if at else "",
        faq=faq_block(faq), near='<ul class="chips">%s</ul>' % "".join('<li><a href="/%s/%s/">%s</a></li>' % (n["il"], n["slug"], esc(n["name"])) for n in near),
        src=sources_html([a["slug"]]))
    q.area_faq = faq
    text = strip(q.art.split("sık sorulan sorular</h2>")[0])
    q.sh = shingles(text)
    q.words = words(text)

def render_area(q, idx, render, quick_form_fn, cta_band_fn):
    a = q.area
    il = BY_SLUG[q.il]
    bc = crumbs_for(q)
    name = a["name"]
    h1 = "%s %s" % (name, TYPE_LABEL[a["type"]])
    body = page_hero(bc, "Hizmet bölgesi · " + il["name"], esc(h1), esc(a["profile"]), hero_for(None, a), "tr").replace(
        "/teklif-al/", "/teklif-al/?lokasyon=" + urllib.parse.quote(name)) + \
        '<section class="sec"><div class="wrap layout"><article class="prose">%s</article><aside class="aside">%s</aside></div></section>' % (q.art, quick_form_fn("tr", "", name)) + \
        cta_band_fn("tr", cta_for(a["season"]))
    title = fit_title(TYPE_LABEL[a["type"]], name)
    if len(title) > 62:
        title = "%s Hizmet Bölgesi | KADRAN" % name
    svcs = [LOC_SERVICES[x.svc]["label"] for x in idx.get(("loc", q.il, a["slug"]), []) if x.svc and x.index]
    lst = ", ".join(low(x) for x in svcs[:3]) if svcs else "otel renovasyonu, ahşap uygulamaları ve mimari projeler"
    desc = fit_desc("%s %s: %s. Bölgeye özel mevzuat, iklim ve sezon notları." % (locda(name), low(TYPE_LABEL[a["type"]]), lst))
    render(q.path, title, desc, body, group="districts", schema=[breadcrumb_schema(bc), faq_schema(q.area_faq)], noindex=not q.index, current="hizmet-bolgeleri")

# ------------------------------------------------------------------ il sayfası
def plan_il(q, idx):
    il = BY_SLUG[q.il]
    prof = IL_PROFILE[q.il]
    areas = sorted([a for a in AREAS.values() if a["il"] == q.il], key=lambda x: -x["seo"])
    q.areas = areas
    kids = [idx["/%s/%s/" % (q.il, a["slug"])] for a in areas]
    q.ilsvcs = [x for x in idx.get(("loc", q.il, None), []) if x.svc and x.index]
    r = RESEARCH.get("il:" + q.il, {})
    q.bolge = r.get("bolge", [])
    text = prof[0] + " " + " ".join(q.bolge) + " " + " ".join(a["profile"] for a in areas)
    q.words = words(text)
    n_index = sum(1 for k in kids if k.index) + len(q.ilsvcs)
    if q.words < IL_MIN_WORDS:
        q.index, q.reason = False, "içerik yetersiz (%d kelime)" % q.words
    elif n_index == 0:
        q.index, q.reason = False, "indekslenen alt sayfa yok"

def render_il(q, idx, render, quick_form_fn, cta_band_fn):
    il = BY_SLUG[q.il]
    prof = IL_PROFILE[q.il]
    bc = crumbs_for(q)
    areas = q.areas
    by_dist = {}
    for a in sorted(areas, key=lambda a: (0 if a["name"] in a["district"] else 1, -a["seo"])):
        for dname in a["district"].split(" / "):
            by_dist.setdefault(dname.strip(), a)
    dist_html = "".join(('<li><a href="/%s/%s/">%s</a></li>' % (q.il, by_dist[d["name"]]["slug"], esc(d["name"])) if d["name"] in by_dist else
                         '<li><span>%s</span></li>' % esc(d["name"])) for d in il["districts"])
    area_cards = "".join('<a href="/%s/%s/"><b>%s</b><span>%s</span></a>' % (q.il, a["slug"], esc(a["name"]), esc(TYPE_LABEL[a["type"]])) for a in areas)
    cls = "rel" + (" one" if len(areas) == 1 else " two" if len(areas) == 2 else "")
    svc_cards = chips(q.ilsvcs, lambda x: "%s %s" % (il["name"], LOC_SERVICES[x.svc]["h1"])) if q.ilsvcs else ""
    if q.il == "istanbul":
        office = "İstanbul projeleri merkez ekibimizce yürütülür; görüşmeler randevuyla proje sahasında veya talep edilen yerde yapılabilir."
    else:
        office = "%s projeleri İstanbul merkezli ekibimiz ve projeye özel saha organizasyonuyla yürütüyoruz; bölgede şube veya ofisimiz bulunmamaktadır." % locdaki(il["name"])
    body = page_hero(bc, "%s · %s Bölgesi" % (il["name"], il["region"]), esc(il["name"] + ": Otel, Ahşap ve Mimari Proje Hizmetleri"), esc(prof[0]),
                     hero_for(None, areas[0] if areas else None), "tr").replace("/teklif-al/", "/teklif-al/?lokasyon=" + urllib.parse.quote(il["name"])) + """
<section class="sec"><div class="wrap">
<h2 id="kapsam" style="margin-bottom:24px">%(il)s içindeki hizmet bölgelerimiz</h2><div class="%(cls)s">%(areas)s</div>
%(svc)s
<div class="split top" style="margin-top:56px"><div class="prose"><h2 style="margin-top:0">%(il)s hakkında</h2>
%(bolge)s
<p><strong>Coğrafi bölge:</strong> %(region)s · <strong>İklim:</strong> %(climate)s%(sea)s</p>
<p>%(office)s</p>
<h3>%(il)s ilçeleri</h3><p class="muted" style="font-size:14.5px">Bölge sayfası bulunan ilçeler bağlantılıdır; diğer ilçelerdeki projeler için teklif formuna konumu yazmanız yeterlidir.</p><ul class="chips">%(dist)s</ul>
%(src)s</div>
<div>%(form)s</div></div></div></section>""" % dict(il=esc(il["name"]), cls=cls, areas=area_cards,
            svc=("<h2 style=\"margin:56px 0 20px\">%s genelinde hizmetler</h2>%s" % (esc(il["name"]), svc_cards)) if svc_cards else "",
            bolge="".join("<p>%s</p>" % esc(x) for x in q.bolge),
            region=il["region"], climate=esc(il["climate"]), sea=(" · <strong>Kıyı:</strong> " + esc(il["sea"])) if il["sea"] else "", office=esc(office), dist=dist_html,
            src=sources_html(["il:" + q.il]), form=quick_form_fn("tr", "", il["name"])) + cta_band_fn("tr", cta_for(prof[2]))
    title = "%s Otel, Ahşap ve Mimari Projeler | KADRAN" % il["name"]
    names = ", ".join(a["name"] for a in areas[:4])
    desc = fit_desc("%s otel renovasyonu, iç mimari, ahşap uygulamaları ve ticari projeler için bölge rehberi: %s." % (locda(il["name"]), names))
    if len(desc) < 90:
        desc += " Bölgeye özel mevzuat, iklim ve sezon notları."
    render(q.path, title, desc, body, group="cities", schema=[breadcrumb_schema(bc)], noindex=not q.index, current="hizmet-bolgeleri")

# ------------------------------------------------------------------ hizmet bölgeleri dizini
def directory_data(model):
    pages = {q.path for q in model if q.index}
    area_by = {}
    for a in sorted(AREAS.values(), key=lambda a: (0 if a["name"] in a["district"] else 1, -a["seo"])):
        for dname in a["district"].split(" / "):
            area_by.setdefault((a["il"], dname.strip()), "/%s/%s/" % (a["il"], a["slug"]))
    rows = []
    for p in PROVINCES:
        il_url = "/%s/" % p["slug"] if "/%s/" % p["slug"] in pages else None
        rows.append({"t": "il", "n": p["name"], "il": p["name"], "r": p["region"], "u": il_url, "s": 10 if il_url else p["tourism"] + p["commercial"]})
        for d in p["districts"]:
            rows.append({"t": "ilce", "n": d["name"], "il": p["name"], "r": p["region"], "u": area_by.get((p["slug"], d["name"])), "s": 0})
    for a in AREAS.values():
        rows.append({"t": "bolge", "n": a["name"], "il": BY_SLUG[a["il"]]["name"], "r": BY_SLUG[a["il"]]["region"], "u": "/%s/%s/" % (a["il"], a["slug"]), "s": a["seo"]})
        for al in a["aliases"]:
            if al not in a["name"]:
                rows.append({"t": "bolge", "n": al, "il": BY_SLUG[a["il"]]["name"], "r": BY_SLUG[a["il"]]["region"], "u": "/%s/%s/" % (a["il"], a["slug"]), "s": 1})
    return rows
