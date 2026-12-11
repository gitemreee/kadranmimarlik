# -*- coding: utf-8 -*-
"""KADRAN statik site üretici. Bağımlılık yok: `python3 build.py` → dist/"""
import os, sys, json, shutil, re
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from site_gen.core import *  # noqa
from content.services_tr import SERVICES, GROUP_ORDER
from content.locations_tr import LOCATIONS, OFFICE_NOTE, REGIONS_1, REGIONS_2, REGION_LINKS
from content.blog_tr import POSTS
from content.en import EN_PAGES, INTL_NOTE
from content.gcc import GCC, MODEL
from site_gen import pseo
from data.areas import AREAS, IL_PROFILE
from data.geo import PROVINCES, BY_SLUG

ROOT = os.path.dirname(os.path.abspath(__file__))
DIST = os.path.join(ROOT, "dist")
PAGES = []  # (path, lang, sitemap_group, alternates)

def write(path, html_str, lang="tr", group="pages", alternates=None, index=True):
    if path.endswith("/"):
        fp = os.path.join(DIST, path.strip("/"), "index.html")
    else:
        fp = os.path.join(DIST, path.lstrip("/"))
    os.makedirs(os.path.dirname(fp), exist_ok=True)
    with open(fp, "w", encoding="utf-8") as f:
        f.write(html_str)
    if index:
        PAGES.append((path, lang, group, alternates or {}))

def render(path, title, desc, body, lang="tr", group="pages", alternates=None, schema=None, noindex=False, current=None, extra_js=None, ogtype="website", og_image=None, noindex_follow=True):
    sch = [org_schema()] + (schema or [])
    h = layout(dict(path=path, lang=lang, title=title, desc=desc, body=body, alternates=alternates, schema=sch, noindex=noindex,
                    current=current, extra_js=extra_js or [], ogtype=ogtype, og_image=og_image))
    write(path, h, lang, group, alternates, index=not noindex)

def svc_card(slug, lang="tr", label=None, num=None, go="İncele →"):
    s = SERVICES[slug]
    media = '<div class="svc-img">%s%s</div>' % (img(s["img"], lang, "(max-width: 560px) 135vw, (max-width: 1060px) 60vw, 34vw"), concept_tag(lang))
    n = '<span class="num">%02d</span>' % num if num else ""
    return ('<a class="svc rv" href="%s">%s%s<div class="svc-b"><h3>%s</h3><p>%s</p><span class="go">%s</span></div></a>'
            % (u(slug), media, n, esc(label or s["name"]), esc(s["card"]), go))

def rel_links(slugs, lang="tr"):
    out = []
    for sl in slugs:
        if lang == "en":
            e = EN_PAGES.get(sl)
            if e: out.append('<a href="%s"><b>%s</b><span>%s</span></a>' % (u(sl), esc(e["name"]), esc(e["desc"][:90] + "…")))
        else:
            s = SERVICES.get(sl)
            if s: out.append('<a href="%s"><b>%s</b><span>%s</span></a>' % (u(sl), esc(s["name"]), esc(s["card"])))
    return '<div class="rel">%s</div>' % "".join(out)

STEPS_TR = [("İlk görüşme", "Hedefler, kapsam, bütçe çerçevesi ve teslim tarihi."), ("Yerinde keşif", "Rölöve, fotoğraf, tesisat ve mevcut durum tespiti."),
            ("Mimari konsept", "Konsept, malzeme yönü ve numune önerileri."), ("Teknik proje ve metraj", "Uygulama projeleri, detaylar ve keşif özeti."),
            ("Bütçe ve teklif", "Kalem bazlı, etaplara bölünmüş teklif ve iş programı."), ("Malzeme tedariki", "Uzun tedarikli kalemlerin erken siparişi, lojistik."),
            ("Üretim ve uygulama", "Atölye üretimi, numune oda, etaplı saha uygulaması."), ("Kalite kontrol ve teslim", "Eksik listesi, test, as-built ve bakım dosyası.")]

def steps_html(steps):
    return '<ol class="steps">%s</ol>' % "".join('<li class="rv"><h3>%s</h3><p>%s</p></li>' % (esc(a), esc(b)) for a, b in steps)

# =================================================================== ANA SAYFA (TR)
# eski 6 lokasyon sayfası → yeni pSEO adresleri (içerikleri yeni sayfada ek bölüm olarak korunur)
LEGACY_LOC = {"antalya/otel-renovasyonu": "/antalya/otel-renovasyonu/", "bodrum/otel-renovasyonu": "/mugla/bodrum/otel-renovasyonu/",
              "cesme/otel-renovasyonu": "/izmir/cesme/otel-renovasyonu/", "istanbul/otel-ic-mimari": "/istanbul/otel-ic-mimari/",
              "gocek/marina-decking": "/mugla/gocek/marina-decking/", "kapadokya/otel-restorasyonu": "/nevsehir/kapadokya/otel-restorasyonu/"}
def region_url(name):
    for a in AREAS.values():
        if a["name"] == name or name in a["aliases"]:
            return "/%s/%s/" % (a["il"], a["slug"])
    for p in PROVINCES:
        if p["name"] == name and any(a["il"] == p["slug"] for a in AREAS.values()):
            return "/%s/" % p["slug"]
    return None
def region_chip(name):
    url = region_url(name)
    return ('<li><a href="%s">%s</a></li>' % (url, esc(name))) if url else '<li><span>%s</span></li>' % esc(name)

def build_home():
    hosp = ["otel-renovasyonu", "otel-ic-mimari", "otel-mobilyalari", "iroko-decking", "ahsap-pergola", "anahtar-teslim-otel-renovasyonu", "otel-cephe-renovasyonu", "restoran-renovasyonu"]
    # Brif: 8 hizmet kartı
    labels = {"otel-renovasyonu": "Otel Renovasyonu", "otel-ic-mimari": "Mimari ve İç Mimari", "otel-mobilyalari": "Otel Mobilyaları",
              "iroko-decking": "Ahşap ve Iroko Uygulamaları", "ahsap-pergola": "Decking ve Pergola", "anahtar-teslim-otel-renovasyonu": "Anahtar Teslim Projeler",
              "otel-cephe-renovasyonu": "Cephe Renovasyonu", "restoran-renovasyonu": "Restoran ve Ticari Mekânlar"}
    cards = "".join(svc_card(sl, label=labels[sl], num=i + 1) for i, sl in enumerate(hosp))
    why = [("Tek noktadan yönetim", "Mimari tasarım, üretim, tedarik ve uygulama aynı proje yönetimi altında; tek muhatap, tek sorumluluk."),
           ("Özel üretim kabiliyeti", "Sabit ve hareketli mobilya, ahşap ve iroko uygulamaları projeye göre atölyede üretilir ve numuneyle onaylanır."),
           ("Global tedarik yaklaşımı", "Şartnameye uygun ürünleri farklı kaynaklardan karşılaştırarak tedarik eden, gelişen bir tedarik ağı."),
           ("Projeye özel maliyet optimizasyonu", "Eşdeğer analizi ve kalem bazlı bütçe; değişikliklerin maliyet etkisi uygulamadan önce yazılı."),
           ("Profesyonel proje yönetimi", "Entegre iş programı, haftalık ilerleme ve risk raporu, şeffaf hak ediş."),
           ("Operasyona uygun planlama", "Kat ve blok bazlı etaplama, gürültü ve toz yönetimi; sezon açılışından geriye doğru takvim.")]
    why_html = "".join('<div class="rv"><span class="ix">%02d</span><h3>%s</h3><p>%s</p></div>' % (i + 1, esc(a), esc(b)) for i, (a, b) in enumerate(why))
    r1 = "".join(region_chip(r) for r in REGIONS_1)
    r2 = "".join(region_chip(r) for r in REGIONS_2)
    posts = "".join('<a class="post rv" href="/blog/%s/"><span class="label">Rehber</span><h3>%s</h3><p>%s</p><span class="go">Okuyun →</span></a>' % (p["slug"], esc(p["title"]), esc(p["desc"][:140] + "…")) for p in POSTS)
    body = """
<section class="hero on-dark" aria-labelledby="h-hero">
  <div class="hero-media">%(hero)s</div>
  <div class="wrap hero-c">
    <p class="label" lang="en">Hospitality · Architecture · Renovation</p>
    <h1 id="h-hero">Otelinizi Yeniliyoruz. Yatırımınızın Değerini Artırıyoruz.</h1>
    <p class="hero-alt" lang="en">Redefining Hospitality Spaces.</p>
    <p class="lead" style="margin-top:20px">Mimari tasarımdan özel üretime, malzeme tedarikinden anahtar teslim uygulamaya kadar oteller ve ticari yapılar için bütünleşik renovasyon çözümleri.</p>
    <div class="hero-btns"><a class="btn btn-wood" href="/teklif-al/">Projeniz İçin Teklif Alın <span class="arr">→</span></a><a class="btn btn-line" href="#hizmetler">Hizmetlerimizi İnceleyin</a></div>
  </div>
  %(tag)s
</section>
<div class="hero-sub"><div class="wrap"><ul>
  <li><b>Tasarım</b>Mimari ve iç mimari proje</li><li><b>Üretim</b>Otel mobilyası ve ahşap</li>
  <li><b>Tedarik</b>Şartnameye uygun malzeme</li><li><b>Uygulama</b>Anahtar teslim, etaplı</li>
</ul></div></div>

<section class="sec" id="hizmetler" aria-labelledby="h-svc">
  <div class="wrap">
    <div class="sec-head rv"><div><p class="label">Hizmetler</p><h2 id="h-svc">Oteller ve ticari yapılar için uçtan uca yetkinlik</h2></div>
    <p>Her hizmet ayrı ayrı veya tek bir anahtar teslim sözleşme altında sunulabilir. Tüm hizmetler için <a class="link-arrow" href="/hizmetler/">hizmetler sayfasına →</a></p></div>
    <div class="svc-grid v2">%(cards)s</div>
  </div>
</section>

<section class="sec-tight" style="padding-top:0">
  <div class="wrap">
    <div class="mosaic rv">
      <figure><a href="/otel-lobi-tasarimi/">%(m1)s<figcaption><small>Ortak alanlar</small>Lobi ve resepsiyon</figcaption></a>%(ctag)s</figure>
      <figure><a href="/otel-oda-renovasyonu/">%(m2)s<figcaption><small>Gelir alanları</small>Oda ve suitler</figcaption></a>%(ctag)s</figure>
      <figure><a href="/otel-banyo-renovasyonu/">%(m3)s<figcaption><small>Islak hacim</small>Banyolar</figcaption></a>%(ctag)s</figure>
      <figure><a href="/ahsap-pergola/">%(m4)s<figcaption><small>Dış mekân</small>Teras ve pergola</figcaption></a>%(ctag)s</figure>
      <figure><a href="/otel-mobilyalari/">%(m5)s<figcaption><small>Özel üretim</small>Otel mobilyası</figcaption></a>%(ctag)s</figure>
    </div>
    <p class="muted rv" style="font-size:13px;margin-top:12px">Görseller konsept görselleştirmedir; tamamlanmış KADRAN projesi değildir.</p>
  </div>
</section>

<section class="sec sec-dark on-dark" aria-labelledby="h-why">
  <div class="wrap">
    <div class="sec-head rv"><div><p class="label">Neden KADRAN?</p><h2 id="h-why">Tasarım, üretim ve uygulama tek çatı altında</h2></div>
    <p>KADRAN'ı sıradan bir tadilat firmasından ayıran; tasarımdan teslime kadar tüm arayüzleri tek proje ekibinde yönetmesidir.</p></div>
    <div class="why">%(why)s</div>
  </div>
</section>

<section class="sec" aria-labelledby="h-proc">
  <div class="wrap">
    <div class="sec-head rv"><div><p class="label">Proje süreci</p><h2 id="h-proc">İlk görüşmeden teslime sekiz adım</h2></div>
    <p>Her adımın çıktısı yazılıdır ve bir sonraki adım ancak sizin onayınızla başlar.</p></div>
    %(steps)s
  </div>
</section>

<section class="sec sec-white" aria-labelledby="h-ahsap">
  <div class="wrap split">
    <div class="split-media corner rv">%(img2)s%(tag)s</div>
    <div class="rv"><p class="label">Ahşap uygulamaları</p><h2 id="h-ahsap" style="margin:14px 0 18px">Iroko decking, pergola ve ahşap cephe</h2>
      <p class="lead">Havuz çevresi, teras, iskele ve cephelerde dış mekâna dayanıklı sert ağaçlarla çalışıyoruz: tedarik, alt konstrüksiyon, montaj ve bakım planı.</p>
      <ul class="ticks"><li><a href="/iroko-decking/">Iroko decking</a></li><li><a href="/havuz-kenari-decking/">Havuz kenarı decking</a></li><li><a href="/ahsap-pergola/">Ahşap pergola ve veranda</a></li><li><a href="/marina-decking/">Marina ve iskele decking</a></li></ul>
      <a class="btn btn-ink" href="/araclar/iroko-decking-hesaplayici/">Iroko miktarını hesaplayın <span class="arr">→</span></a></div>
  </div>
</section>

<section class="band on-dark" aria-labelledby="h-gcc">%(gccimg)s%(ctag)s
  <div class="wrap"><p class="label" lang="en">International · GCC</p><h2 id="h-gcc">Dubai, Suudi Arabistan ve Katar'daki otel projelerine Türkiye'den tedarik</h2>
  <p>Otel mobilyası (FF&amp;E), sabit mobilya ve iroko ahşap paketlerini Körfez'deki otel projeleri için Türkiye'de üretip ihraç edebiliyoruz; saha montajı, proje bazında anlaşılan lisanslı yerel yüklenicilerle planlanır.</p>
  <div class="hero-btns"><a class="btn btn-wood" href="/en/gcc/">Körfez projeleri →</a><a class="btn btn-line" href="/en/uae/dubai/hotel-furniture-supply/">Dubai</a><a class="btn btn-line" href="/en/saudi-arabia/hotel-fit-out/">Suudi Arabistan</a></div></div>
</section>

<section class="sec" aria-labelledby="h-reg">
  <div class="wrap">
    <div class="sec-head rv"><div><p class="label">Hizmet bölgeleri</p><h2 id="h-reg">Türkiye'nin turizm ve yatırım bölgelerinde</h2></div>
    <p>İstanbul merkezli ekibimiz projelere özel saha organizasyonu kurar. Bölge sayfalarında iklim, mevzuat ve sezon planlamasına dair notlarımızı bulabilirsiniz.</p></div>
    <div class="regions rv"><div><h3 style="margin-bottom:14px">Öncelikli bölgeler</h3><ul class="chips">%(r1)s</ul></div>
    <div><h3 style="margin-bottom:14px">Diğer bölgeler</h3><ul class="chips">%(r2)s</ul><p class="muted" style="margin-top:18px;font-size:15px">Yurt dışındaki otel projeleri için tasarım, mobilya ve malzeme tedariki: <a class="link-arrow" href="/en/">English →</a></p></div></div>
  </div>
</section>

<section class="sec sec-white" aria-labelledby="h-tools">
  <div class="wrap">
    <div class="sec-head rv"><div><p class="label">Araçlar</p><h2 id="h-tools">Teklif öncesi kapsamınızı netleştirin</h2></div>
    <p>Hesaplayıcıların çıktısı tek tıkla teklif talebinize eklenir.</p></div>
    <div class="rel">
      <a class="rv" href="/araclar/otel-renovasyon-maliyet-hesaplayici/"><b>Otel renovasyon kapsam aracı</b><span>Oda sayısı, kapsam ve segmente göre keşif talebi oluşturun.</span></a>
      <a class="rv" href="/araclar/iroko-decking-hesaplayici/"><b>Iroko decking hesaplayıcı</b><span>Alan ve tahta ölçüsüne göre m³, alt konstrüksiyon ve vida miktarı.</span></a>
      <a class="rv" href="/araclar/otel-mobilyasi-teklif-araci/"><b>Otel mobilyası teklif aracı</b><span>Oda tiplerine göre FF&amp;E kalem listesini çıkarın.</span></a>
    </div>
  </div>
</section>

<section class="sec" aria-labelledby="h-blog">
  <div class="wrap">
    <div class="sec-head rv"><div><p class="label">Rehberler</p><h2 id="h-blog">Otel yatırımcıları için teknik içerikler</h2></div><p><a class="link-arrow" href="/blog/">Tüm yazılar →</a></p></div>
    <div class="posts">%(posts)s</div>
  </div>
</section>

<section class="sec sec-white" id="teklif" aria-labelledby="h-form">
  <div class="wrap split top">
    <div class="rv"><p class="label">Kurumsal teklif talebi</p><h2 id="h-form" style="margin:14px 0 18px">Projenizi anlatın, keşif sürecini başlatalım</h2>
      <p class="lead">Oda sayısı, metraj, hedef tarih ve varsa projelerinizi paylaşın. Proje yöneticimiz bir iş günü içinde dönüş yapar; her talebe bir proje referans numarası verilir.</p>
      <ul class="ticks"><li>Fotoğraf, plan ve teknik dosya yükleyebilirsiniz</li><li>Bilgileriniz yalnızca teklif hazırlığı için kullanılır</li><li>Kapsamlı projeler için <a href="/teklif-al/">detaylı teklif formu</a></li></ul></div>
    <div class="rv">%(qform)s</div>
  </div>
</section>
""" % dict(hero=img("resort", "tr", "(max-width: 700px) 200vw, 100vw", eager=True), tag=concept_tag("tr"), cards=cards, why=why_html, steps=steps_html(STEPS_TR),
           img2=img("pooldeck", "tr"), r1=r1, m1=img("lobby", "tr", "(max-width: 860px) 100vw, 45vw"), m2=img("room", "tr", "(max-width: 860px) 50vw, 25vw"),
           m3=img("bath", "tr", "(max-width: 860px) 50vw, 25vw"), m4=img("pergola", "tr", "(max-width: 860px) 50vw, 25vw"), m5=img("workshop", "tr", "(max-width: 860px) 50vw, 25vw"),
           gccimg=img("dubai", "tr", "100vw"), ctag=concept_tag("tr"), r2=r2, posts=posts, qform=quick_form("tr", "anasayfa"))
    render("/", "KADRAN | Otel Renovasyonu, Otel Mobilyası ve Iroko Uygulamaları",
           "Oteller ve ticari yapılar için mimari tasarım, otel renovasyonu, özel üretim otel mobilyası, iroko decking ve anahtar teslim uygulama. Teklif ve keşif için başvurun.",
           body, alternates={"tr": "/", "en": "/en/"}, schema=[website_schema()], current="")

# =================================================================== HİZMET SAYFASI
def service_regions(slug):
    kids = pseo.svc_children(PSEO[0]).get(slug, [])
    if not kids:
        return ""
    return '<h2>Öncelikli bölgeler</h2><p>Bu hizmet için bölgeye özel mevzuat, iklim ve lojistik notları içeren sayfalar:</p><ul class="chips">%s</ul><p><a class="link-arrow" href="/hizmet-bolgeleri/">Tüm hizmet bölgeleri →</a></p>' % "".join(
        '<li><a href="%s">%s %s</a></li>' % (q.path, esc(pseo.loc_name(q)), esc(pseo.LOC_SERVICES[q.svc]["label"])) for q in kids[:24])
def build_service(s):
    path = u(s["slug"])
    alts = {"tr": path, "en": u(s["en"])} if s.get("en") else None
    bc = [("Ana sayfa", "/"), ("Hizmetler", "/hizmetler/"), (s["name"], path)]
    secs = "".join('<h2>%s</h2>%s' % (esc(h), b) for h, b in s["sections"])
    scope = '<ul class="ticks cols-2">%s</ul>' % "".join("<li>%s</li>" % esc(x) for x in s["scope"])
    body = page_hero(bc, s["group"], esc(s["h1"]), esc(s["lead"]), s.get("img"), "tr", cta_service=s["slug"]) + """
<section class="sec"><div class="wrap layout">
  <article class="prose">
    <h2 id="kapsam" style="margin-top:0">Hizmet kapsamı</h2>%(scope)s
    %(secs)s
    %(regions)s
    <h2>Proje süreci</h2><p>Tüm projelerimiz aynı sekiz adımlı süreçle yürür: ilk görüşme, yerinde keşif, mimari konsept, teknik proje ve metraj, bütçe ve teklif, malzeme tedariki, üretim ve uygulama, kalite kontrol ve teslim. <a href="/hakkimizda/#surec">Süreci inceleyin →</a></p>
    <h2>Sık sorulan sorular</h2>%(faq)s
  </article>
  <aside class="aside">%(form)s</aside>
</div></section>
<section class="sec-tight sec-white"><div class="wrap"><p class="label">İlgili hizmetler</p><h2 style="margin:14px 0 28px;font-size:clamp(24px,2.6vw,32px)">Birlikte planlanan işler</h2>%(rel)s</div></section>
""" % dict(scope=scope, secs=secs, faq=faq_block(s["faq"]), form=quick_form("tr", s["slug"]), rel=rel_links(s["related"]), regions=service_regions(s["slug"])) + cta_band("tr", service=s["slug"])
    sch = [breadcrumb_schema(bc), service_schema(s["name"], s["desc"], path), faq_schema(s["faq"])]
    render(path, s["title"], s["desc"], body, group=SVC_SITEMAP[s["group"]], alternates=alts, schema=sch, current="hizmetler")

SVC_SITEMAP = {"Hospitality": "hospitality", "Mobilya & Üretim": "furniture", "Ahşap Uygulamaları": "timber", "Mimari & Ticari": "architecture"}

# =================================================================== EN SAYFALARI
def build_en_service(e):
    path = u(e["slug"])
    alts = {"en": path, "tr": u(e["tr"])}
    bc = [("Home", "/en/"), (e["name"], path)]
    secs = "".join('<h2>%s</h2>%s' % (esc(h), b) for h, b in e["sections"])
    scope = '<ul class="ticks cols-2">%s</ul>' % "".join("<li>%s</li>" % esc(x) for x in e["scope"])
    body = page_hero(bc, "Integrated Hospitality & Architectural Solutions", esc(e["h1"]), esc(e["lead"]), e.get("img"), "en") + """
<section class="sec"><div class="wrap layout">
  <article class="prose">
    <h2 id="scope" style="margin-top:0">Scope of work</h2>%(scope)s
    %(secs)s
    %(intl)s
    <h2>Frequently asked questions</h2>%(faq)s
  </article>
  <aside class="aside">%(form)s</aside>
</div></section>
<section class="sec-tight sec-white"><div class="wrap"><p class="label">Related services</p><h2 style="margin:14px 0 28px;font-size:clamp(24px,2.6vw,32px)">Often delivered together</h2>%(rel)s</div></section>
""" % dict(scope=scope, secs=secs, intl=INTL_NOTE, faq=faq_block(e["faq"], "en"), form=quick_form("en", e["slug"].split("/")[-1]), rel=rel_links(e["related"], "en")) + cta_band("en")
    sch = [breadcrumb_schema(bc), service_schema(e["name"], e["desc"], path, lang="en", area=[{"@type": "Country", "name": "Türkiye"}, {"@type": "Place", "name": "Gulf Cooperation Council countries"}]), faq_schema(e["faq"])]
    render(path, e["title"], e["desc"], body, lang="en", group="en", alternates=alts, schema=sch)

def build_en_home():
    cards = ""
    for sl in ["en/hotel-renovation", "en/hotel-fit-out", "en/hotel-furniture", "en/iroko-decking"]:
        e = EN_PAGES[sl]
        media = '<div class="svc-img">%s</div>' % img(e["img"], "en", "(max-width: 560px) 100vw, 25vw")
        cards += '<a class="svc rv" href="%s">%s<div class="svc-b"><h3>%s</h3><p>%s</p><span class="go">Explore →</span></div></a>' % (u(sl), media, esc(e["name"]), esc(e["lead"][:120] + "…"))
    steps = [("Briefing", "Objectives, scope, outline budget and opening date."), ("Site survey", "Measured survey, photos, services and condition."),
             ("Concept", "Design direction, materials and samples."), ("Technical design", "Drawings, details and quantities."),
             ("Cost plan & quotation", "Itemised, phased quotation and programme."), ("Procurement", "Early ordering of long-lead items, logistics."),
             ("Manufacture & installation", "Workshop production, mock-up room, phased site works."), ("Quality & handover", "Snagging, testing, as-built and O&M files.")]
    body = """
<section class="hero on-dark"><div class="hero-media">%(hero)s</div><div class="wrap hero-c">
<p class="label">Design. Build. Transform.</p><h1>Redefining Hospitality Spaces.</h1>
<p class="lead">Integrated hotel renovation, hospitality interiors, bespoke FF&amp;E manufacturing and iroko timber works — designed, produced and delivered from Türkiye by one project team.</p>
<div class="hero-btns"><a class="btn btn-wood" href="/en/request-a-quote/">Request a Quote <span class="arr">→</span></a><a class="btn btn-line" href="#services">Our services</a></div></div>%(tag)s</section>
<section class="sec" id="services"><div class="wrap"><div class="sec-head rv"><div><p class="label">Services</p><h2>One team from concept to handover</h2></div>
<p>Each service can be contracted separately or as a single turnkey package.</p></div><div class="svc-grid v2">%(cards)s</div></div></section>
<section class="band on-dark">%(gccimg)s%(ctag_en)s<div class="wrap"><p class="label">GCC markets</p><h2>Supplying hotel projects across the Gulf</h2>
<p>Bespoke FF&amp;E, joinery and iroko timber packages manufactured in Türkiye for hotels in the UAE, Saudi Arabia, Qatar, Oman, Kuwait and Bahrain.</p>
<div class="markets" style="margin-top:28px">%(mk)s</div></div></section>
<section class="sec sec-dark on-dark"><div class="wrap"><div class="sec-head rv"><div><p class="label">Process</p><h2>Eight steps, every output in writing</h2></div><p>The next step starts only with your approval.</p></div>
<ol class="steps" style="--c:#fff">%(steps)s</ol></div></section>
<section class="sec"><div class="wrap split top"><div class="rv"><p class="label">International projects</p><h2 style="margin:14px 0 18px">Supplying hotel projects in the GCC from Türkiye</h2>
<p class="lead">We can design, manufacture and supply FF&amp;E, joinery and iroko timber for hotel projects in Saudi Arabia, the UAE, Qatar, Oman, Kuwait and Bahrain.</p>%(intl)s</div>
<div class="rv">%(form)s</div></div></section>
""" % dict(hero=img("resort", "en", "(max-width: 700px) 200vw, 100vw", eager=True), tag=concept_tag("en"), cards=cards, gccimg=img("dubai", "en", "100vw"), ctag_en=concept_tag("en"),
           mk="".join('<a href="%s"><b>%s</b><span>%s</span></a>' % (u(g["slug"]), esc(g["place"].replace("the UAE", "UAE")), esc(g["name"])) for g in GCC.values()),
           steps="".join('<li class="rv"><h3>%s</h3><p style="color:#BDB9B2">%s</p></li>' % (esc(a), esc(b)) for a, b in steps), intl=INTL_NOTE, form=quick_form("en", "en-home")) + cta_band("en")
    render("/en/", "KADRAN | Hotel Renovation, Fit-Out & FF&E Manufacturing in Türkiye",
           "Integrated hotel renovation, hospitality interior fit-out, bespoke hotel furniture (FF&E) and iroko decking — designed, manufactured and delivered from Türkiye.",
           body, lang="en", group="en", alternates={"tr": "/", "en": "/en/"}, schema=[website_schema()])

def gcc_cards(exclude=None):
    return "".join('<a href="%s"><b>%s</b><span>%s</span></a>' % (u(o["slug"]), esc(o["place"].replace("the UAE", "UAE")), esc(o["name"])) for o in GCC.values() if o["slug"] != exclude)

GCC_CTA = ("Planning a hotel project in the Gulf?", "Send your FF&E schedule or drawings; we will reply with a manufacturing and supply proposal from Türkiye.")

def build_gcc():
    for g in GCC.values():
        path = u(g["slug"])
        bc = [("Home", "/en/"), ("GCC", "/en/gcc/"), (g["place"].replace("the UAE", "UAE"), path)]
        secs = "".join('<h2%s>%s</h2>%s' % (' id="scope" style="margin-top:0"' if i == 0 else "", esc(h), b) for i, (h, b) in enumerate(g["sections"]))
        body = page_hero(bc, "GCC · " + g["country"], esc(g["h1"]), esc(g["lead"]), g.get("img", "dubai"), "en") + """
<section class="sec"><div class="wrap layout">
  <article class="prose">
    %(secs)s%(model)s%(intl)s
    <h2>Frequently asked questions</h2>%(faq)s
  </article>
  <aside class="aside">%(form)s</aside>
</div></section>
<section class="sec-tight sec-dark on-dark"><div class="wrap"><p class="label">Other GCC markets</p><h2 style="margin:14px 0 24px;font-size:clamp(24px,2.6vw,32px)">Where we supply</h2><div class="markets">%(others)s</div></div></section>
""" % dict(secs=secs, model=MODEL, intl=INTL_NOTE, faq=faq_block(g["faq"], "en"), form=quick_form("en", g["slug"].replace("en/", "").replace("/", "-")), others=gcc_cards(g["slug"])) + cta_band("en", *GCC_CTA)
        area = {"@type": "Country", "name": g["country"]} if g["place"] in (g["country"], "the UAE") else {"@type": "City", "name": g["place"]}
        sch = [breadcrumb_schema(bc), service_schema(g["name"], g["desc"], path, area=area, lang="en"), faq_schema(g["faq"])]
        render(path, g["title"], g["desc"], body, lang="en", group="en", schema=sch)
    path = "/en/gcc/"
    bc = [("Home", "/en/"), ("GCC", path)]
    body = page_hero(bc, "GCC markets", "Hotel Fit-Out &amp; FF&amp;E Supply for the GCC", "We design, manufacture and supply hotel furniture, joinery and iroko timber works from Türkiye for hotel and resort projects in the UAE, Saudi Arabia, Qatar, Oman, Kuwait and Bahrain.", "dubai", "en") + """
<section class="sec"><div class="wrap layout"><article class="prose">
<h2 style="margin-top:0" id="scope">What we offer Gulf projects</h2>
<ul class="ticks cols-2"><li>Bespoke guestroom casegoods</li><li>Fixed joinery and wall panelling</li><li>Lobby, restaurant and bar furniture</li><li>Upholstered seating</li><li>Iroko decking for pools, beach clubs and marinas</li><li>Timber pergolas and outdoor furniture</li><li>Shop drawings, samples and mock-up rooms</li><li>Export packing, documentation and installation supervision</li></ul>
%(model)s%(intl)s
</article><aside class="aside">%(form)s</aside></div></section>
<section class="sec-tight sec-dark on-dark"><div class="wrap"><p class="label">Markets</p><h2 style="margin:14px 0 24px;font-size:clamp(24px,2.6vw,32px)">Country and city pages</h2><div class="markets">%(cards)s</div></div></section>""" % dict(model=MODEL, intl=INTL_NOTE, form=quick_form("en", "gcc"), cards=gcc_cards()) + cta_band("en", *GCC_CTA)
    render(path, "Hotel FF&E, Fit-Out & Iroko Supply for the GCC | KADRAN",
           "Hotel furniture, joinery and iroko timber manufactured in Türkiye for hotel projects in Dubai, Abu Dhabi, Saudi Arabia, Qatar, Oman, Kuwait and Bahrain.",
           body, lang="en", group="en", schema=[breadcrumb_schema(bc)])

# =================================================================== ANA TEKLİF FORMU
BUDGETS_TR = [("", "Seçiniz"), ("0-1m", "1 milyon TL'ye kadar"), ("1-5m", "1 – 5 milyon TL"), ("5-15m", "5 – 15 milyon TL"), ("15-50m", "15 – 50 milyon TL"), ("50m+", "50 milyon TL üzeri"), ("belirsiz", "Henüz belirlenmedi")]
BUDGETS_EN = [("", "Select"), ("usd-0-250k", "Under USD 250k"), ("usd-250k-1m", "USD 250k – 1m"), ("usd-1m-5m", "USD 1m – 5m"), ("usd-5m+", "Above USD 5m"), ("belirsiz", "Not defined yet")]
SERVICE_CHECKS_TR = [("otel-renovasyonu", "Otel renovasyonu"), ("otel-ic-mimari", "İç mimari tasarım"), ("mimari-proje", "Mimari proje"), ("otel-mobilyalari", "Otel mobilyası / FF&E"),
                     ("iroko-decking", "Iroko / ahşap decking"), ("ahsap-pergola", "Pergola / veranda"), ("ahsap-cephe-kaplama", "Cephe / ahşap kaplama"),
                     ("otel-banyo-renovasyonu", "Banyo / ıslak hacim"), ("malzeme-tedariki", "Malzeme tedariki"), ("proje-yonetimi", "Proje yönetimi")]
SERVICE_CHECKS_EN = [("otel-renovasyonu", "Hotel renovation"), ("otel-ic-mimari", "Interior design / fit-out"), ("mimari-proje", "Architecture"), ("otel-mobilyalari", "Hotel furniture / FF&E"),
                     ("iroko-decking", "Iroko / timber decking"), ("ahsap-pergola", "Pergola / veranda"), ("ahsap-cephe-kaplama", "Facade / timber cladding"),
                     ("otel-banyo-renovasyonu", "Bathrooms / wet areas"), ("malzeme-tedariki", "Procurement"), ("proje-yonetimi", "Project management")]

def main_form(lang):
    EN_ = lang == "en"
    T = (lambda tr, en: en) if EN_ else (lambda tr, en: tr)
    types = PROJECT_TYPES_EN if EN_ else PROJECT_TYPES_TR
    budgets = BUDGETS_EN if EN_ else BUDGETS_TR
    checks = SERVICE_CHECKS_EN if EN_ else SERVICE_CHECKS_TR
    def fld(id_, label, inp, req=False, full=False, hint=""):
        return '<div class="fld%s"><label for="%s">%s%s</label>%s%s</div>' % (" full" if full else "", id_, label, ' <span class="req">*</span>' if req else "", inp, ('<span class="hint">%s</span>' % hint) if hint else "")
    def inp(id_, name, type_="text", req=False, ac="", extra=""):
        return '<input id="%s" name="%s" type="%s"%s%s%s>' % (id_, name, type_, " required" if req else "", (' autocomplete="%s"' % ac) if ac else "", extra)
    s1 = "".join([fld("f-ad", T("Ad soyad", "Full name"), inp("f-ad", "ad_soyad", req=True, ac="name"), True),
                  fld("f-firma", T("Şirket / otel adı", "Company / hotel name"), inp("f-firma", "firma", req=True, ac="organization"), True),
                  fld("f-gorev", T("Görev", "Job title"), inp("f-gorev", "gorev", req=True, ac="organization-title", extra=' placeholder="%s"' % T("ör. Genel Müdür, Teknik Müdür", "e.g. General Manager, Director of Engineering")), True),
                  fld("f-tel", T("Telefon", "Phone"), inp("f-tel", "telefon", "tel", True, "tel", ' inputmode="tel"'), True),
                  fld("f-ep", T("E-posta", "Email"), inp("f-ep", "eposta", "email", True, "email"), True),
                  fld("f-sehir", T("Şehir", "City"), inp("f-sehir", "sehir", req=True, ac="address-level2"), True),
                  fld("f-ulke", T("Ülke", "Country"), inp("f-ulke", "ulke", req=True, ac="country-name", extra=' value="%s"' % T("Türkiye", "")), True)])
    s2 = "".join([fld("f-tur", T("Proje türü", "Project type"), '<select id="f-tur" name="proje_turu" required><option value="">%s</option>%s</select>' % (T("Seçiniz", "Select"), "".join('<option value="%s">%s</option>' % (v, esc(t)) for v, t in types)), True),
                  fld("f-oda", T("Oda sayısı", "Number of rooms"), inp("f-oda", "oda_sayisi", "number", extra=' min="0" step="1" inputmode="numeric"')),
                  fld("f-m2", T("Toplam metrekare", "Total area (m²)"), inp("f-m2", "toplam_m2", "number", extra=' min="0" step="1" inputmode="numeric"')),
                  fld("f-butce", T("Tahmini bütçe", "Estimated budget"), '<select id="f-butce" name="butce">%s</select>' % "".join('<option value="%s">%s</option>' % (v, esc(t)) for v, t in budgets)),
                  fld("f-bas", T("Proje başlangıç tarihi", "Project start date"), inp("f-bas", "baslangic_tarihi", "date")),
                  fld("f-tes", T("Hedef teslim tarihi", "Target completion date"), inp("f-tes", "teslim_tarihi", "date")),
                  '<div class="fld full"><span class="lbl">%s</span><div class="checks">%s</div></div>' % (T("İlgili hizmetler", "Services required"),
                      "".join('<label class="chk"><input type="checkbox" name="hizmetler[]" value="%s"> %s</label>' % (v, esc(t)) for v, t in checks))])
    s3 = ('<div class="f-grid">' + fld("f-acik", T("Proje açıklaması", "Project description"), '<textarea id="f-acik" name="proje_aciklamasi" required rows="6" placeholder="%s"></textarea>' %
          T("Mevcut durum, yapılmasını istediğiniz işler, kalite beklentisi, çalışma kısıtları (otel açık mı?)…", "Current condition, required works, quality level, constraints (will the hotel stay open?)…"), True, True) +
          '<div class="fld full calc-note" hidden><span class="lbl">%s</span><pre style="white-space:pre-wrap;font-family:var(--mono);font-size:13px;background:var(--paper);padding:14px;border:1px solid var(--line);margin:0"></pre></div>' % T("Hesaplayıcıdan eklenen özet", "Summary added from calculator") +
          '<div class="fld full files"><span class="lbl">%s</span>' % T("Fotoğraf ve teknik dosyalar", "Photos and technical files") +
          "".join('<div class="fld"><label class="sr-only" for="f-d%d">%s %d</label><input id="f-d%d" type="file" name="dosya_%d" accept=".pdf,.jpg,.jpeg,.png,.webp,.heic,.dwg,.dxf,.zip,.xlsx,.docx"></div>' % (i, T("Dosya", "File"), i, i, i) for i in (1, 2, 3)) +
          '<span class="hint">%s</span></div></div>' % T("PDF, JPG, PNG, DWG, DXF, ZIP, XLSX, DOCX · toplam en fazla 8 MB. Daha büyük dosyalar için bağlantı paylaşabilirsiniz.", "PDF, JPG, PNG, DWG, DXF, ZIP, XLSX, DOCX · max. 8 MB in total. For larger files, share a link in the description."))
    s4 = ('<div class="f-grid" style="grid-template-columns:1fr">' +
          '<div class="fld"><label class="chk consent"><input type="checkbox" name="kvkk" value="evet" required> <span>%s</span></label></div>' % (KVKK_EN if EN_ else KVKK_TR) +
          '<div class="fld"><label class="chk consent"><input type="checkbox" name="iletisim_izni" value="evet"> <span>%s</span></label></div></div>' %
          T("KADRAN'ın proje ve hizmetleriyle ilgili bilgilendirme e-postaları göndermesine izin veriyorum (isteğe bağlı).", "I agree to receive occasional updates about KADRAN projects and services (optional).") +
          '<p class="muted" style="font-size:14.5px;margin-top:18px">%s</p>' % T("Talebiniz alındığında ekranda bir proje referans numarası gösterilir. Bu numarayı yazışmalarınızda kullanabilirsiniz.", "Once received, a project reference number is shown on screen. Please quote it in further correspondence."))
    names = [T("İletişim", "Contact"), T("Proje", "Project"), T("Detay & dosyalar", "Details & files"), T("Onay", "Confirm")]
    titles = [T("Size nasıl ulaşalım?", "How can we reach you?"), T("Projenizi tanımlayın", "Describe the project"), T("Detaylar ve dosyalar", "Details and files"), T("Gönderim ve onay", "Review and send")]
    steps = [s1, s2, s3, s4]
    body = ""
    for i, sbody in enumerate(steps):
        nav = '<div class="f-actions">' + ('<button class="btn btn-line" type="button" data-prev>← %s</button>' % T("Geri", "Back") if i else "<span></span>")
        nav += ('<button class="btn btn-ink" type="button" data-next>%s →</button>' % T("Devam", "Continue")) if i < 3 else ('<button class="btn btn-wood" type="submit">%s</button>' % T("Teklif talebini gönder", "Send quote request"))
        nav += "</div>"
        inner = sbody if i in (2, 3) else '<div class="f-grid">%s</div>' % sbody
        body += '<fieldset class="ms-step%s" style="border:0;padding:0;margin:0"><legend class="sr-only">%s</legend><h2>%s</h2><p class="muted">%s %d / 4</p>%s%s</fieldset>' % (
            " active" if i == 0 else "", names[i], titles[i], T("Adım", "Step"), i + 1, inner, nav)
    bar = "".join('<li%s><b>%02d</b>%s</li>' % (' aria-current="step"' if i == 0 else "", i + 1, n) for i, n in enumerate(names))
    return ('<form class="ms" name="teklif" method="POST" action="%s" enctype="multipart/form-data" data-netlify="true" netlify-honeypot="bot-field" novalidate>'
            '<input type="hidden" name="form-name" value="teklif"><input type="hidden" name="hesaplayici_ozeti" value=""><input type="hidden" name="ilgili_hizmet" value="">%s'
            '<p class="hp"><label>Bu alanı boş bırakın <input name="bot-field" tabindex="-1" autocomplete="off"></label></p>'
            '<ol class="ms-bar">%s</ol><div class="ms-body">%s</div></form>') % ("/en/thank-you/" if EN_ else "/tesekkurler/", '<input type="hidden" name="lokasyon" value="">' + hidden_fields(lang), bar, body)

def build_quote():
    bc = [("Ana sayfa", "/"), ("Teklif al", "/teklif-al/")]
    body = page_hero(bc, "Kurumsal teklif talebi", "Projeniz İçin Teklif Alın",
                     "Oteller, resortlar ve ticari projeler için detaylı teklif formu. Dört adımda proje bilgilerinizi, bütçe çerçevenizi ve teknik dosyalarınızı paylaşın; proje yöneticimiz bir iş günü içinde dönüş yapsın.", None, "tr", ctas=False) + \
        '<section class="sec"><div class="wrap layout"><div>%s</div><aside class="aside"><div class="card"><p class="label">Sonraki adımlar</p><ol class="prose" style="padding-left:1.2em;margin:14px 0 0;font-size:15.5px"><li>Talebiniz proje referans numarasıyla kaydedilir.</li><li>Proje yöneticimiz bir iş günü içinde sizi arar ve kapsamı netleştirir.</li><li>Gerekirse yerinde keşif planlanır.</li><li>Teknik şartname, metraj ve kalem bazlı teklif hazırlanır.</li></ol><p class="muted" style="font-size:14px;margin-top:18px">E-posta: <a href="mailto:%s">%s</a></p></div></aside></div></section>' % (main_form("tr"), EMAIL, EMAIL)
    render("/teklif-al/", "Teklif Al | Otel ve Ticari Projeler İçin Kurumsal Teklif — KADRAN",
           "Otel renovasyonu, otel mobilyası, iroko decking ve anahtar teslim projeler için çok adımlı kurumsal teklif formu. Dosya yükleyin, proje referans numaranızı alın.",
           body, alternates={"tr": "/teklif-al/", "en": "/en/request-a-quote/"}, schema=[breadcrumb_schema(bc)], current="")
    bc = [("Home", "/en/"), ("Request a quote", "/en/request-a-quote/")]
    body = page_hero(bc, "Project enquiry", "Request a Quote", "A four-step form for hotels, resorts and commercial projects. Share your scope, outline budget and drawings; a project manager will respond within one business day.", None, "en", ctas=False) + \
        '<section class="sec"><div class="wrap layout"><div>%s</div><aside class="aside"><div class="card"><p class="label">What happens next</p><ol style="padding-left:1.2em;margin:14px 0 0;font-size:15.5px"><li>Your request is logged with a project reference number.</li><li>A project manager contacts you within one business day.</li><li>A site survey is arranged if required.</li><li>We prepare a technical specification, quantities and an itemised quotation.</li></ol><p class="muted" style="font-size:14px;margin-top:18px">Email: <a href="mailto:%s">%s</a></p></div></aside></div></section>' % (main_form("en"), EMAIL, EMAIL)
    render("/en/request-a-quote/", "Request a Quote | Hotel Renovation, FF&E and Iroko Decking — KADRAN",
           "Four-step project enquiry form for hotel renovation, fit-out, hotel furniture (FF&E) and iroko decking. Upload drawings and receive a project reference number.",
           body, lang="en", group="en", alternates={"tr": "/teklif-al/", "en": "/en/request-a-quote/"}, schema=[breadcrumb_schema(bc)])

def build_thanks():
    for lang, path, t, h, p, back in [
        ("tr", "/tesekkurler/", "Talebiniz alındı — KADRAN", "Talebiniz alındı.", "Proje yöneticimiz bir iş günü içinde sizinle iletişime geçecek. Yazışmalarınızda aşağıdaki referans numarasını kullanabilirsiniz.", ('/', "Ana sayfaya dön")),
        ("en", "/en/thank-you/", "Request received — KADRAN", "Thank you — your request has been received.", "A project manager will contact you within one business day. Please quote the reference below in further correspondence.", ('/en/', "Back to home"))]:
        body = ('<section class="sec"><div class="wrap-narrow"><p class="label">%s</p><h1 style="font-size:clamp(30px,4vw,48px);margin:16px 0 18px">%s</h1><p class="lead">%s</p>'
                '<p><span class="ref-box" id="ref-out">—</span></p><a class="btn btn-ink" href="%s">%s</a></div></section>') % (
                "KADRAN", h, p, back[0], back[1])
        render(path, t, p, body, lang=lang, noindex=True)

# =================================================================== ARAÇLAR
def build_tools():
    hub_bc = [("Ana sayfa", "/"), ("Araçlar", "/araclar/")]
    hub = page_hero(hub_bc, "Hesaplama araçları", "Teklif Öncesi Hesaplama Araçları",
                    "Kapsamınızı ve miktarlarınızı hızlıca netleştirin; araç çıktısını tek tıkla teklif talebinize ekleyin. Doğrulanmış birim maliyet parametresi olmadan fiyat göstermiyoruz.", None, "tr", ctas=False) + \
        '<section class="sec"><div class="wrap"><div class="rel">' + \
        '<a href="/araclar/otel-renovasyon-maliyet-hesaplayici/"><b>Otel renovasyon kapsam ve maliyet aracı</b><span>Konum, oda sayısı, kategori, kapsam ve kalite segmenti → keşif talebi.</span></a>' + \
        '<a href="/araclar/iroko-decking-hesaplayici/"><b>Iroko decking hesaplayıcı</b><span>m², tahta ölçüsü, fire ve alt konstrüksiyon → m³, metraj, vida ve yağ.</span></a>' + \
        '<a href="/araclar/otel-mobilyasi-teklif-araci/"><b>Otel mobilyası teklif aracı</b><span>Oda tipleri ve kalemler → FF&amp;E miktar listesi.</span></a></div></div></section>'
    render("/araclar/", "Hesaplama Araçları | Otel Renovasyonu, Iroko, FF&E — KADRAN",
           "Otel renovasyon kapsam aracı, iroko decking m³ hesaplayıcı ve otel mobilyası (FF&E) teklif aracı. Sonuçları teklif talebinize ekleyin.", hub, schema=[breadcrumb_schema(hub_bc)], current="araclar")

    # ---------- iroko
    bc = hub_bc + [("Iroko decking hesaplayıcı", "/araclar/iroko-decking-hesaplayici/")]
    def opt(vals, sel): return "".join('<option value="%s"%s>%s</option>' % (v, " selected" if str(v) == str(sel) else "", t) for v, t in vals)
    form = """
<div class="card" id="deck-calc"><div class="f-grid">
<div class="fld full"><label for="d-area">Uygulama alanı (m²)</label><input id="d-area" type="number" min="0" step="0.5" value="100" inputmode="decimal"></div>
<div class="fld"><label for="d-th">Tahta kalınlığı</label><select id="d-th">%(th)s</select></div>
<div class="fld"><label for="d-w">Tahta genişliği</label><select id="d-w">%(w)s</select></div>
<div class="fld"><label for="d-gap">Derz aralığı (mm)</label><input id="d-gap" type="number" min="3" max="12" step="1" value="6"></div>
<div class="fld"><label for="d-waste">Fire oranı (%%)</label><input id="d-waste" type="number" min="0" max="30" step="1" value="10"><span class="hint">Düzgün alanlarda %%5–10, çok köşeli ve kesimli alanlarda daha yüksek.</span></div>
<div class="fld"><label for="d-sp">Kiriş aralığı (cm)</label><select id="d-sp">%(sp)s</select><span class="hint">Kesin aralık tahta kalınlığına ve üreticinin talimatına göre belirlenir.</span></div>
<div class="fld"><label for="d-js">Alt konstrüksiyon kesiti (mm)</label><select id="d-js">%(js)s</select></div>
<div class="fld"><label for="d-fix">Montaj tipi</label><select id="d-fix"><option value="klips">Gizli klips</option><option value="vida">Görünür paslanmaz vida</option></select></div>
<div class="fld full"><div class="checks">
<label class="chk"><input type="checkbox" id="d-sub" checked> Alt konstrüksiyon (ahşap kiriş) dahil</label>
<label class="chk"><input type="checkbox" id="d-inst" checked> Montaj talep ediyorum</label>
<label class="chk"><input type="checkbox" id="d-oil" checked> Koruyucu yağ (2 kat) dahil</label></div></div>
</div></div>""" % dict(th=opt([(19, "19 mm"), (21, "21 mm"), (25, "25 mm"), (28, "28 mm")], 21), w=opt([(90, "90 mm"), (120, "120 mm"), (140, "140 mm"), (145, "145 mm")], 140),
                       sp=opt([(35, "35 cm"), (40, "40 cm"), (45, "45 cm"), (50, "50 cm")], 40), js=opt([("45x70", "45 × 70"), ("45x95", "45 × 95"), ("50x50", "50 × 50")], "45x70"))
    res = """
<div class="result" aria-live="polite"><h3>Tahmini ihtiyaç</h3><p style="margin:0;color:#BDB9B2;font-size:14px">Deck tahtası hacmi</p><div class="big"><span id="r-m3">0</span> m³</div>
<dl><dt>Deck tahtası metrajı</dt><dd id="r-lm">—</dd><dt>Kiriş metrajı</dt><dd id="r-jlm">—</dd><dt>Kiriş hacmi</dt><dd id="r-jm3">—</dd>
<dt>Toplam ahşap</dt><dd id="r-tot">—</dd><dt>Klips / vida</dt><dd id="r-fix">—</dd><dt>Koruyucu yağ</dt><dd id="r-oil">—</dd><dt>Yaklaşık ağırlık</dt><dd id="r-kg">—</dd></dl>
<a class="btn btn-wood" id="deck-send" href="/teklif-al/?hizmet=iroko-decking&amp;tur=ahsap">Bu hesapla teklif iste →</a>
<p class="small">Sonuçlar ön tahmindir. Ağırlık için iroko yoğunluğu yaklaşık 640 kg/m³ alınmıştır; gerçek değer kereste kaynağına ve nem oranına göre değişir. Yağ sarfiyatı 15 m²/L/kat varsayımıyla hesaplanır. Kesin metraj yerinde keşifle belirlenir.</p></div>"""
    body = page_hero(bc, "Araç · Ahşap", "Iroko Decking Hesaplayıcı", "Alanınıza ve tahta ölçünüze göre gereken iroko miktarını (m³), alt konstrüksiyonu, klips/vida adedini ve koruyucu yağı tahmin edin.", None, "tr", ctas=False) + \
        '<section class="sec"><div class="wrap tool"><div>%s<div class="prose" style="margin-top:36px"><h2>Hesaplama yöntemi</h2><p>Deck hacmi = alan × (tahta genişliği ÷ (genişlik + derz)) × kalınlık × (1 + fire). Kiriş metrajı = alan ÷ kiriş aralığı × (1 + fire). Bağlantı adedi, tahta–kiriş kesişim sayısı üzerinden hesaplanır (vidalı montajda kesişim başına 2 vida). Detaylar için: <a href="/iroko-decking/">iroko decking uygulaması</a>.</p></div></div>%s</div></section>' % (form, res)
    render("/araclar/iroko-decking-hesaplayici/", "Iroko Decking Hesaplayıcı | m³, Kiriş ve Vida Miktarı — KADRAN",
           "Iroko decking için gereken ahşap hacmini (m³), tahta ve kiriş metrajını, klips/vida adedini ve koruyucu yağ miktarını hesaplayın; sonucu teklif talebinize ekleyin.",
           body, group="pages", schema=[breadcrumb_schema(bc), {"@context": "https://schema.org", "@type": "WebApplication", "name": "Iroko Decking Hesaplayıcı", "applicationCategory": "UtilitiesApplication", "operatingSystem": "Web", "url": BASE + "/araclar/iroko-decking-hesaplayici/", "offers": {"@type": "Offer", "price": "0", "priceCurrency": "TRY"}}],
           current="araclar", extra_js=["/assets/js/calc.js"])

    # ---------- renovasyon
    bc = hub_bc + [("Otel renovasyon maliyet aracı", "/araclar/otel-renovasyon-maliyet-hesaplayici/")]
    parts = [("oda", "Oda yenilemesi"), ("banyo", "Banyo yenilemesi"), ("mobilya", "Mobilya yenilemesi"), ("lobi", "Lobi ve ortak alanlar"), ("dis", "Dış mekân uygulamaları"), ("cephe", "Cephe")]
    form = """
<div class="card" id="reno-calc"><div class="f-grid">
<div class="fld"><label for="rc-loc">Otel konumu</label><input id="rc-loc" type="text" placeholder="ör. Belek, Antalya"></div>
<div class="fld"><label for="rc-star">Otel kategorisi</label><select id="rc-star"><option>5 yıldız</option><option>4 yıldız</option><option>Butik otel</option><option>Resort / tatil köyü</option><option>Diğer</option></select></div>
<div class="fld"><label for="rc-rooms">Oda sayısı</label><input id="rc-rooms" type="number" min="0" step="1" value="120" inputmode="numeric"></div>
<div class="fld"><label for="rc-m2">Ortalama oda m²</label><input id="rc-m2" type="number" min="0" step="1" value="32" inputmode="numeric"></div>
<div class="fld"><label for="rc-scope">Renovasyon kapsamı</label><select id="rc-scope"><option>Yüzey yenileme</option><option selected>Orta kapsam (sabit mobilya, zemin, aydınlatma)</option><option>Derin kapsam (tesisat dahil)</option></select></div>
<div class="fld"><label for="rc-seg">Kalite segmenti</label><select id="rc-seg"><option value="standart">Standart</option><option value="ust" selected>Üst segment</option><option value="luks">Lüks</option></select></div>
<div class="fld full"><span class="lbl">Kapsama dahil kalemler</span><div class="checks">%(parts)s</div></div>
<div class="fld"><label for="rc-date">Hedef tamamlanma tarihi</label><input id="rc-date" type="date"></div>
</div></div>""" % dict(parts="".join('<label class="chk"><input type="checkbox" name="rc-part" value="%s"%s> %s</label>' % (v, " checked" if v in ("oda", "banyo", "mobilya") else "", t) for v, t in parts))
    res = """
<div class="result" aria-live="polite"><h3>Kapsam özeti</h3>
<dl><dt>Toplam oda alanı</dt><dd id="rc-r-area">—</dd><dt>Yenilenecek banyo</dt><dd id="rc-r-bath">—</dd><dt>Kapsam kalemi</dt><dd id="rc-r-parts">—</dd></dl>
<div id="rc-price" hidden><p style="margin:16px 0 0;color:#BDB9B2;font-size:14px">Ön maliyet aralığı</p><div class="big"></div></div>
<p class="small" id="rc-note"></p>
<a class="btn btn-wood" id="reno-send" href="/teklif-al/?hizmet=otel-renovasyonu&amp;tur=otel-renovasyonu">Keşif ve teklif talebi oluştur →</a></div>"""
    body = page_hero(bc, "Araç · Hospitality", "Otel Renovasyon Kapsam ve Maliyet Aracı", "Otelinizin konumu, oda sayısı, kategori ve kapsamına göre renovasyon kapsamınızı derleyin. Bölge ve segmente göre doğrulanmış birim maliyet parametreleri tanımlanmadan fiyat aralığı göstermiyoruz; bunun yerine kapsamınızı keşif ve teklif talebine dönüştürüyoruz.", None, "tr", ctas=False) + \
        '<section class="sec"><div class="wrap tool"><div>%s<div class="prose" style="margin-top:36px"><h2>Neden doğrudan fiyat göstermiyoruz?</h2><p>Otel renovasyon maliyeti; mevcut yapının durumu, tesisat yaşı, etaplama, malzeme segmenti, bölgesel işçilik ve lojistik koşullarına göre büyük farklılık gösterir. Doğrulanmamış bir ortalama, yatırım kararında yanıltıcı olur. Keşif sonrası kalem bazlı teklif hazırlıyoruz. Planlama rehberi: <a href="/blog/otel-renovasyonu-nasil-planlanir/">otel renovasyonu nasıl planlanır?</a></p></div></div>%s</div></section>' % (form, res)
    render("/araclar/otel-renovasyon-maliyet-hesaplayici/", "Otel Renovasyon Maliyet ve Kapsam Aracı — KADRAN",
           "Oda sayısı, kategori, ortalama oda metrekaresi, kapsam ve kalite segmentine göre otel renovasyon kapsamınızı derleyin; keşif ve teklif talebine dönüştürün.",
           body, schema=[breadcrumb_schema(bc)], current="araclar", extra_js=["/assets/js/calc.js"])

    # ---------- mobilya
    bc = hub_bc + [("Otel mobilyası teklif aracı", "/araclar/otel-mobilyasi-teklif-araci/")]
    cats = [("standart", "Standart oda", 80), ("deluxe", "Deluxe oda", 30), ("suit", "Suit", 8), ("aile", "Aile odası", 0)]
    items = [("Yatak başlığı / başlık duvarı", 1), ("Gardırop", 1), ("Komodin", 2), ("TV ünitesi", 1), ("Çalışma masası", 1), ("Sandalye", 1), ("Minibar ünitesi", 1), ("Bavul sehpası", 1), ("Banyo mobilyası (lavabo dolabı)", 1), ("Berjer / koltuk", 1)]
    form = """
<div class="card" id="ffe-calc"><h3 style="margin-bottom:14px">1. Oda kategorileri</h3><div class="tbl-wrap"><table class="tbl"><thead><tr><th>Kategori</th><th>Oda adedi</th></tr></thead><tbody>%(cats)s</tbody></table></div>
<h3 style="margin:28px 0 14px">2. Kalemler</h3><div class="checks">%(items)s</div>
<div class="fld" style="margin-top:22px"><label for="ffe-custom">3. Özel üretim ihtiyaçları</label><textarea id="ffe-custom" rows="3" placeholder="ör. resepsiyon bankosu, lobi oturma grubu, restoran masaları, dış mekân şezlong…"></textarea></div></div>""" % dict(
        cats="".join('<tr data-cat="%s" data-label="%s"><td><label for="c-%s">%s</label></td><td><input id="c-%s" type="number" min="0" step="1" value="%d" inputmode="numeric"></td></tr>' % (k, t, k, t, k, n) for k, t, n in cats),
        items="".join('<label class="chk"><input type="checkbox" name="ffe-item" data-label="%s" data-per="%s" checked> %s <span class="muted">(%s/oda)</span></label>' % (esc(t), p, esc(t), p) for t, p in items))
    res = """
<div class="result" aria-live="polite"><h3>FF&amp;E listesi</h3><dl><dt>Toplam oda</dt><dd id="ffe-total">0</dd><dt>Kalem sayısı</dt><dd id="ffe-lines">0</dd></dl>
<div style="max-height:260px;overflow:auto;margin-top:12px"><table class="tbl" style="color:#fff;font-size:14px"><tbody id="ffe-out"></tbody></table></div>
<a class="btn btn-wood" id="ffe-send" href="/teklif-al/?hizmet=otel-mobilyalari&amp;tur=otel-mobilyasi">Bu liste ile teklif iste →</a>
<p class="small">Miktarlar oda başına standart varsayımlarla hesaplanır; oda tiplerine göre farklılıklar teklif aşamasında netleştirilir. Çizim ve şartnamelerinizi teklif formunda yükleyebilirsiniz.</p></div>"""
    body = page_hero(bc, "Araç · Mobilya", "Otel Mobilyası Teklif Aracı", "Oda kategorilerinizi ve mobilya kalemlerinizi seçin; FF&E miktar listesini oluşturup kurumsal teklif talebine dönüştürün.", None, "tr", ctas=False) + \
        '<section class="sec"><div class="wrap tool"><div>%s<div class="prose" style="margin-top:36px"><h2>Teklif için ek olarak gerekenler</h2><p>Oda tiplerine ait ölçülü planlar, referans görseller veya tasarım dosyaları; malzeme ve renk tercihleri; teslim yeri ve hedef tarih. Ayrıntılar: <a href="/otel-mobilyalari/">otel mobilyaları</a>.</p></div></div>%s</div></section>' % (form, res)
    render("/araclar/otel-mobilyasi-teklif-araci/", "Otel Mobilyası Teklif Aracı | FF&E Miktar Listesi — KADRAN",
           "Oda kategorilerine ve mobilya kalemlerine göre otel mobilyası (FF&E) miktar listesini oluşturun ve kurumsal teklif talebine dönüştürün.",
           body, schema=[breadcrumb_schema(bc)], current="araclar", extra_js=["/assets/js/calc.js"])

# =================================================================== HUB SAYFALARI
def build_hubs():
    bc = [("Ana sayfa", "/"), ("Hizmetler", "/hizmetler/")]
    groups = ""
    for g in GROUP_ORDER:
        slugs = [s for s, v in SERVICES.items() if v["group"] == g]
        groups += '<section class="sec-tight"><div class="wrap"><p class="label"%s</p><h2 style="margin:12px 0 28px">%s</h2><div class="svc-grid v2">%s</div></div></section>' % (lab(g, "tr"), esc(g), "".join(svc_card(s) for s in slugs))
    body = page_hero(bc, "Hizmetler", "Hizmetlerimiz", "Otel renovasyonundan özel üretim mobilyaya, iroko ve ahşap uygulamalarından ticari mekân tasarımına; tüm hizmetler ayrı ayrı veya tek anahtar teslim sözleşmeyle.", None, "tr", ctas=False) + groups + cta_band("tr")
    render("/hizmetler/", "Hizmetler | Otel Renovasyonu, Mobilya, Ahşap ve Mimari — KADRAN",
           "Otel renovasyonu ve restorasyonu, otel iç mimarisi, otel mobilyaları, iroko decking, pergola, ahşap cephe, mimari proje ve anahtar teslim ticari projeler.",
           body, group="services", schema=[breadcrumb_schema(bc)], current="hizmetler")

    bc = [("Ana sayfa", "/"), ("Blog", "/blog/")]
    posts = "".join('<a class="post" href="/blog/%s/"><span class="label">Rehber</span><h3>%s</h3><p>%s</p><span class="go">Okuyun →</span></a>' % (p["slug"], esc(p["title"]), esc(p["desc"])) for p in POSTS)
    body = page_hero(bc, "Rehberler", "Blog ve Rehberler", "Otel sahipleri, yatırımcılar ve satın alma yöneticileri için renovasyon, ahşap uygulamaları ve otel mobilyası üzerine teknik rehberler.", None, "tr", ctas=False) + '<section class="sec"><div class="wrap"><div class="posts">%s</div></div></section>' % posts
    render("/blog/", "Blog | Otel Renovasyonu, Iroko ve Otel Mobilyası Rehberleri — KADRAN",
           "Otel renovasyonu planlama, iroko ve teak karşılaştırması, otel kapanmadan renovasyon gibi teknik rehberler.", body, schema=[breadcrumb_schema(bc)], current="blog")

    for p in POSTS:
        path = "/blog/%s/" % p["slug"]
        bc = [("Ana sayfa", "/"), ("Blog", "/blog/"), (p["title"], path)]
        toc = re.findall(r'<h2 id="([^"]+)">([^<]+)</h2>', p["body"])
        toc_html = '<nav class="toc" aria-label="İçindekiler"><b>İçindekiler</b><ol>%s</ol></nav>' % "".join('<li><a href="#%s">%s</a></li>' % (i, esc(t)) for i, t in toc)
        body = page_hero(bc, "Rehber · " + p["date"][:4], esc(p["title"]), esc(p["lead"]), None, "tr", ctas=False) + \
            '<section class="sec"><div class="wrap layout"><article class="prose">%s%s<p class="muted" style="font-size:14px;margin-top:36px">Yayın tarihi: <time datetime="%s">%s</time> · KADRAN Yapı &amp; Mimarlık</p><h2>İlgili hizmetler</h2>%s</article><aside class="aside">%s</aside></div></section>' % (
                toc_html, p["body"], p["date"], p["date"], rel_links(p["related"]), quick_form("tr", "blog-" + p["slug"])) + cta_band("tr")
        render(path, p["seo_title"], p["desc"], body, group="blog", ogtype="article", schema=[breadcrumb_schema(bc), article_schema(p["title"], p["desc"], path, p["date"])], current="blog")

# =================================================================== HİZMET BÖLGELERİ (pSEO)
TR_ORDER = "abcçdefgğhıijklmnoöprsştuüvyz"
def tr_key(s):
    s = s.replace("İ", "i").replace("I", "ı").lower()
    return [TR_ORDER.index(c) if c in TR_ORDER else 100 + ord(c) for c in s]

PSEO = None
def plan_pseo():
    global PSEO
    legacy = {LEGACY_LOC[k]: l for k, l in LOCATIONS.items()}
    PSEO = pseo.plan(legacy)
    return PSEO

def build_pseo():
    model, pidx = PSEO
    pseo.render_all(model, pidx, render, quick_form, cta_band)
    rows = pseo.directory_data(model)
    os.makedirs(os.path.join(DIST, "veri"), exist_ok=True)
    json.dump(rows, open(os.path.join(DIST, "veri", "lokasyonlar.json"), "w", encoding="utf-8"), ensure_ascii=False, separators=(",", ":"))
    # merkezi hizmet bölgeleri sayfası
    bc = [("Ana sayfa", "/"), ("Hizmet Bölgeleri", "/hizmet-bolgeleri/")]
    idx = [q for q in model if q.index]
    ils = [q for q in model if q.kind == "il"]
    pri = [q for q in model if q.kind == "area"]
    by_il = {}
    for q in pri:
        by_il.setdefault(q.il, []).append(q)
    blocks = "".join('<div class="rb"><h3><a href="/%s/">%s</a></h3><ul class="chips">%s</ul></div>' % (
        il.il, esc(BY_SLUG[il.il]["name"]), "".join('<li><a href="%s">%s</a></li>' % (a.path, esc(a.area["name"])) for a in sorted(by_il.get(il.il, []), key=lambda x: -x.seo)))
        for il in sorted(ils, key=lambda x: (-x.seo, tr_key(BY_SLUG[x.il]["name"]))))
    svc_opts = "".join('<option value="%s">%s</option>' % (k, esc(v["label"])) for k, v in pseo.LOC_SERVICES.items())
    svc_links = [{"u": q.path, "n": "%s %s" % (pseo.loc_name(q), pseo.LOC_SERVICES[q.svc]["label"]), "s": q.svc, "il": BY_SLUG[q.il]["name"]} for q in idx if q.svc]
    json.dump(svc_links, open(os.path.join(DIST, "veri", "bolge-hizmet.json"), "w", encoding="utf-8"), ensure_ascii=False, separators=(",", ":"))
    body = page_hero(bc, "Hizmet bölgeleri", "Hizmet Bölgeleri", "Öncelikli turizm ve ticaret bölgeleri için hazırlanmış bölge rehberleri; diğer il ve ilçelerden gelen talepler teklif formuyla alınır. İstanbul merkezli ekibimiz projeye özel saha organizasyonuyla çalışır; diğer illerde şubemiz yoktur.", "resort", "tr", ctas=False) + """
<section class="sec"><div class="wrap">
  <div class="loc-search card" role="search">
    <label for="loc-q"><b>İl, ilçe veya bölge arayın</b></label>
    <div class="loc-row"><input id="loc-q" data-v="%(v)s" type="search" placeholder="Örn. Bodrum, Belek, Kadıköy, Ürgüp…" autocomplete="off" aria-describedby="loc-help">
    <select id="loc-svc" aria-label="Hizmete göre filtrele"><option value="">Tüm hizmetler</option>%(svc_opts)s</select></div>
    <p id="loc-help" class="muted" style="font-size:14px;margin:8px 0 0">81 il ve %(ilce)d ilçe aranabilir. Bölge sayfası olmayan lokasyonlar için sonuç, lokasyonu seçilmiş teklif formunu açar.</p>
    <ul id="loc-res" class="loc-res" aria-live="polite"></ul>
  </div>
  <h2 style="margin:56px 0 24px">Öncelikli turizm ve ticaret bölgeleri</h2>
  <div class="rgrid">%(blocks)s</div>
  <div class="prose" style="margin-top:48px"><h2>Bölge sayfaları nasıl hazırlanıyor?</h2>
  <p>Her bölge sayfası; o bölgenin tesis tipi, sezonu, iklimi ve koruma mevzuatı için kamu kaynaklarından derlenen bilgilerle hazırlanır ve kaynakları sayfada listelenir. Bölgede ofisimiz olduğunu, orada tamamlanmış projelerimiz bulunduğunu veya sabit fiyat verdiğimizi ima etmeyiz; fiyat yalnızca keşif sonrasında verilir. Bir bölge için hizmete özgü yerel bilgi yoksa o bölgede ayrı hizmet sayfası açmayız.</p></div>
</div></section>""" % dict(v=ASSET_V, svc_opts=svc_opts, ilce=sum(len(p["districts"]) for p in PROVINCES), blocks=blocks) + cta_band("tr")
    render("/hizmet-bolgeleri/", "Hizmet Bölgeleri | 81 İl, Turizm Bölgeleri ve İlçeler — KADRAN",
           "Antalya, Muğla, İstanbul, İzmir ve Türkiye'nin turizm bölgelerinde otel renovasyonu, iç mimari, otel mobilyası ve iroko decking hizmet bölgeleri. İl ve ilçe arayın.",
           body, group="cities", schema=[breadcrumb_schema(bc)], current="hizmet-bolgeleri", extra_js=["/assets/js/bolgeler.js"])
    return model

# =================================================================== PORTFÖY
CAT_TR = {"hospitality": "Hospitality", "architecture": "Mimari", "interior": "İç Mimari", "renovation": "Renovasyon", "timber": "Ahşap Uygulamaları",
          "furniture": "Özel Mobilya", "commercial": "Ticari", "residential": "Konut", "outdoor": "Dış Mekân"}
def build_portfolio():
    data = json.load(open(os.path.join(ROOT, "data", "projects.json"), encoding="utf-8"))
    projects = data["projects"]
    bc = [("Ana sayfa", "/"), ("Projeler", "/projeler/")]
    used = sorted({c for p in projects for c in p["categories"]}, key=lambda c: list(CAT_TR).index(c))
    filters = '<div class="filters" role="group" aria-label="Kategori filtresi"><button type="button" data-f="all" aria-pressed="true">Tümü</button>%s</div>' % "".join('<button type="button" data-f="%s" aria-pressed="false">%s</button>' % (c, CAT_TR[c]) for c in used)
    items = ""
    for p in projects:
        concept = p["type"] != "gercek"
        meta = [x for x in [p.get("location"), p.get("scope"), (p["area_m2"] + " m²") if p.get("area_m2") else "", p.get("delivery")] if x]
        items += ('<article class="pf-item rv" data-cat="%s"><div class="pf-img corner">%s<span class="badge%s">%s</span></div><div class="pf-b">'
                  '<p class="label" style="font-size:11px">%s</p><h3>%s</h3><p>%s</p>%s</div></article>') % (
            " ".join(p["categories"]), img(p["image"], "tr", "(max-width: 600px) 100vw, (max-width: 960px) 50vw, 33vw"), " concept" if concept else "",
            "Konsept çalışma" if concept else "Tamamlanan proje", esc(" · ".join(CAT_TR[c] for c in p["categories"])), esc(p["title"]),
            esc(p["approach"]), ('<p style="margin-top:10px;font-size:13.5px">%s</p>' % esc(" · ".join(meta))) if meta else "")
    body = page_hero(bc, "Portföy", "Projeler", "Hospitality, mimari, iç mimari, renovasyon, ahşap uygulamaları ve özel mobilya kategorilerinde çalışmalarımız.", None, "tr", ctas=False) + \
        '<section class="sec"><div class="wrap"><div class="note" style="margin:0 0 32px"><strong>Şeffaflık notu:</strong> Bu sayfadaki görseller <strong>konsept görselleştirmelerdir</strong>; tamamlanmış KADRAN projeleri olarak sunulmaz. Gerçekleşen projeler, konum, kapsam, metraj, öncesi-sonrası görselleri ve teslim tarihiyle birlikte "Tamamlanan proje" etiketiyle eklenecektir.</div>%s<div class="pf">%s</div></div></section>' % (filters, items) + cta_band("tr")
    render("/projeler/", "Projeler ve Konsept Çalışmalar | KADRAN Yapı & Mimarlık",
           "KADRAN proje portföyü: hospitality, mimari, iç mimari, renovasyon, ahşap uygulamaları ve özel mobilya. Konsept çalışmalar açıkça etiketlenmiştir.",
           body, schema=[breadcrumb_schema(bc)], current="projeler")

# =================================================================== KURUMSAL
def build_corporate():
    bc = [("Ana sayfa", "/"), ("Hakkımızda", "/hakkimizda/")]
    body = page_hero(bc, "Kurumsal", "Hakkımızda", "KADRAN Yapı & Mimarlık; mimari tasarım, iç mimari, özel üretim, malzeme tedariki ve uygulamayı tek proje yönetimi altında birleştiren, İstanbul merkezli bir tasarım ve uygulama firmasıdır.", "ofis", "tr", ctas=False) + """
<section class="sec"><div class="wrap layout"><article class="prose">
<h2 style="margin-top:0">Ne yapıyoruz?</h2>
<p>Odak alanımız oteller, resortlar, turizm tesisleri ve yüksek bütçeli ticari yapılardır. Bir otelin yenilenmesini; tasarım ofisi, mobilya üreticisi, tedarikçi ve müteahhit arasında bölmek yerine tek bir ekipte topluyoruz. Böylece işveren için muhatap sayısı azalır, sorumluluk netleşir ve kararların maliyet ve süre etkisi baştan görünür olur.</p>
<h2>Kabiliyetlerimiz</h2>
<ul class="ticks cols-2"><li>Mimari proje tasarımı</li><li>İç mimari tasarım</li><li>Otel renovasyonu</li><li>Anahtar teslim uygulamalar</li><li>Ahşap üretimi ve montajı</li><li>Iroko ve doğal ahşap uygulamaları</li><li>Özel ölçülü mobilya üretimi</li><li>Pergola ve veranda sistemleri</li><li>Decking uygulamaları</li><li>Ahşap cephe kaplamaları</li><li>Ticari mekân tasarımı</li><li>Restoran ve kafe renovasyonu</li><li>Villa renovasyonu</li><li>Malzeme tedariki</li><li>Proje yönetimi</li></ul>
<h2>Adımız</h2><p>Kadran, açıları ölçen hassas bir alettir. "Doğru açı, doğru yapı" ilkemiz; her projeye ölçerek, belgeleyerek ve doğru kararı doğru zamanda vererek yaklaşmamızı anlatır.</p>
<h2>Uluslararası tedarik</h2><p>Global malzeme tedarik kabiliyetimizi geliştirerek rekabetçi maliyetli proje çözümleri üretmeyi hedefliyoruz. Dış ticaret ve uluslararası malzeme tedariki tarafında ayrı bir ticari organizasyon olan <strong>Global Innovation Distribution (GID)</strong> ile iş birliği imkânımız bulunmaktadır.</p>
<h2 id="surec">Proje sürecimiz</h2>
</article><aside class="aside">%(form)s</aside></div>
<div class="wrap" style="margin-top:8px">%(steps)s</div></section>
""" % dict(form=quick_form("tr", "hakkimizda"), steps=steps_html(STEPS_TR)) + cta_band("tr")
    render("/hakkimizda/", "Hakkımızda | KADRAN Yapı & Mimarlık — Design. Build. Transform.",
           "KADRAN; mimari tasarım, iç mimari, özel üretim, malzeme tedariki ve uygulamayı tek proje yönetimi altında birleştiren İstanbul merkezli tasarım ve uygulama firmasıdır.",
           body, schema=[breadcrumb_schema(bc)], current="hakkimizda")

    bc = [("Ana sayfa", "/"), ("İletişim", "/iletisim/")]
    body = page_hero(bc, "İletişim", "İletişim", "Proje talepleri, iş birlikleri ve tedarik konuları için bize ulaşın. Detaylı proje talepleri için teklif formunu kullanmanızı öneririz.", None, "tr", ctas=False) + """
<section class="sec"><div class="wrap split top"><div class="prose">
<h2 style="margin-top:0">İletişim bilgileri</h2>
<ul class="ticks"><li>E-posta: <a href="mailto:%(e)s">%(e)s</a></li><li><span>Telefon: <a data-phone data-show href="#">—</a></span></li><li><a data-wa href="#" rel="noopener">WhatsApp ile yazın</a></li><li>Instagram: <a href="%(ig)s" rel="noopener" target="_blank">@kadranmimarlik</a></li><li>Merkez: İstanbul, Türkiye</li></ul>
<p class="muted">Projeler sahada veya talep edilen yerde yapılan toplantılarla yürütülür. Toplantı için önceden randevu alınız.</p>
<a class="btn btn-wood" href="/teklif-al/">Detaylı teklif formu →</a></div><div>%(form)s</div></div></section>""" % dict(e=EMAIL, ig=INSTAGRAM, form=quick_form("tr", "iletisim"))
    render("/iletisim/", "İletişim | KADRAN Yapı & Mimarlık", "KADRAN Yapı & Mimarlık iletişim bilgileri. Otel renovasyonu, otel mobilyası ve ahşap uygulamaları için teklif talebi gönderin.",
           body, schema=[breadcrumb_schema(bc), {"@context": "https://schema.org", "@type": "ContactPage", "url": BASE + "/iletisim/", "about": {"@id": ORG_ID}}], current="iletisim")

def build_catalog():
    for lang in ("tr", "en"):
        EN_ = lang == "en"
        T = (lambda tr, en: en) if EN_ else (lambda tr, en: tr)
        path = "/en/catalogue/" if EN_ else "/katalog/"
        sections = [
            (T("KADRAN hakkında", "About KADRAN"), T("Mimari tasarım, iç mimari, özel üretim, malzeme tedariki ve uygulamayı tek proje yönetimi altında birleştiren İstanbul merkezli tasarım ve uygulama firması. Odak: oteller, resortlar ve yüksek bütçeli ticari yapılar.", "An Istanbul-based design-and-build firm combining architecture, interior design, bespoke manufacturing, procurement and site delivery under one project management structure. Focus: hotels, resorts and high-value commercial buildings.")),
            (T("Mimari ve teknik kabiliyetler", "Architectural & technical capabilities"), T("Konsept, avan, ruhsat ve uygulama projeleri; iç mimari; teknik şartname ve metraj; 3B görselleştirme.", "Concept, scheme, permit and technical design; interior design; specifications and quantities; 3D visualisation.")),
            (T("Otel renovasyonu", "Hotel renovation"), T("Oda, banyo, lobi, restoran, cephe ve dış mekân yenilemesi; numune oda; operasyona uygun etaplama; anahtar teslim model.", "Guestrooms, bathrooms, lobbies, restaurants, facades and outdoor areas; mock-up rooms; phasing around operation; turnkey delivery.")),
            (T("Mobilya üretimi", "Furniture manufacturing"), T("Özel üretim otel mobilyası (FF&E), sabit mobilya, resepsiyon bankosu, restoran ve dış mekân mobilyası; numune onayı ve kalite kontrol.", "Bespoke hotel FF&E, fixed joinery, reception desks, restaurant and outdoor furniture; prototype approval and quality control.")),
            (T("Iroko ve ahşap uygulamaları", "Iroko & timber works"), T("Iroko decking, havuz kenarı ve marina decking, ahşap pergola ve veranda, ahşap cephe kaplama, bakım ve yenileme.", "Iroko decking, pool and marina decks, timber pergolas and verandas, timber facade cladding, maintenance and renewal.")),
            (T("Malzeme tedariki", "Procurement"), T("Şartnameye uygun ürün seçimi, eşdeğer analizi, numune onayı, uzun tedarikli kalemlerin erken siparişi, lojistik.", "Specification-compliant sourcing, alternative product review, sample approval, early ordering of long-lead items, logistics.")),
            (T("Proje yönetimi", "Project management"), T("Entegre iş programı, maliyet ve hak ediş takibi, tedarik planı, kalite ve İSG organizasyonu, haftalık raporlama.", "Integrated programme, cost and valuation control, procurement plan, quality and H&S organisation, weekly reporting.")),
            (T("Hizmet bölgeleri", "Service regions"), T("Antalya, Bodrum, Muğla kıyıları, İzmir–Çeşme, İstanbul, Kapadokya, Sapanca ve Türkiye'nin diğer turizm bölgeleri. Yurt dışı projelere tasarım, mobilya ve malzeme tedariki.", "Antalya, Bodrum, the Muğla coast, İzmir–Çeşme, Istanbul, Cappadocia, Sapanca and other Turkish tourism regions. Design, FF&E and materials supply for projects abroad.")),
            (T("Kurumsal iletişim", "Contact"), T("E-posta: %s · Instagram: @kadranmimarlik · kadranmimarlik.com" % EMAIL, "Email: %s · Instagram: @kadranmimarlik · kadranmimarlik.com" % EMAIL)),
            (T("Teklif talebi", "Request a quote"), T("kadranmimarlik.com/teklif-al — proje referans numarasıyla kayıt, bir iş günü içinde dönüş.", "kadranmimarlik.com/en/request-a-quote — logged with a project reference, response within one business day.")),
        ]
        sec = "".join('<section class="sec-tight%s" style="border-top:1px solid var(--line)"><div class="wrap-narrow"><p class="label">%02d</p><h2 style="margin:10px 0 14px;font-size:clamp(24px,2.6vw,32px)">%s</h2><p class="lead">%s</p></div></section>' % (" print-page" if i in (2, 6) else "", i + 1, esc(h), esc(t)) for i, (h, t) in enumerate(sections))
        bc = [(T("Ana sayfa", "Home"), "/en/" if EN_ else "/"), (T("Kurumsal katalog", "Company catalogue"), path)]
        body = ('<section class="phero on-dark"><div class="wrap phero-in" style="grid-template-columns:1fr"><div>%s<p class="label" style="margin-top:22px">Design. Build. Transform.</p><h1>%s</h1><p class="lead">%s</p>'
                '<div class="hero-btns no-print"><button class="btn btn-wood" type="button" onclick="window.print()">%s</button><a class="btn btn-line" style="color:#fff" href="%s">%s</a></div></div></div></section>%s') % (
            crumbs(bc, lang), T("Kurumsal Katalog", "Company Catalogue"), T("Integrated Hospitality & Architectural Solutions — KADRAN'ı ve hizmetlerimizi tek dokümanda inceleyin. PDF olarak kaydetmek için yazdır seçeneğini kullanın.", "Integrated Hospitality & Architectural Solutions — KADRAN and our services in one document. Use print to save it as a PDF."),
            T("PDF olarak indir / yazdır", "Download as PDF / print"), "/katalog/" if EN_ else "/en/catalogue/", T("English version", "Türkçe sürüm"), sec)
        render(path, T("Kurumsal Katalog | KADRAN Yapı & Mimarlık", "Company Catalogue | KADRAN"),
               T("KADRAN kurumsal kataloğu: otel renovasyonu, mobilya üretimi, iroko ve ahşap uygulamaları, malzeme tedariki ve proje yönetimi. PDF olarak indirin.", "KADRAN company catalogue: hotel renovation, FF&E manufacturing, iroko and timber works, procurement and project management. Save as PDF."),
               body, lang=lang, group="en" if EN_ else "pages", alternates={"tr": "/katalog/", "en": "/en/catalogue/"}, schema=[breadcrumb_schema(bc)])

LEGAL_DESC = {"/kvkk-aydinlatma-metni/": "KADRAN Yapı & Mimarlık KVKK aydınlatma metni: teklif ve iletişim formlarıyla toplanan kişisel verilerin işlenme amaçları, hukuki sebepleri ve haklarınız.",
              "/cerez-politikasi/": "KADRAN çerez politikası: zorunlu, analitik ve reklam çerezleri, Google Consent Mode v2 ve çerez tercihlerinizi nasıl değiştireceğiniz.",
              "/en/privacy/": "KADRAN privacy and cookie notice: how enquiry data is processed under KVKK and GDPR, consent-based analytics and advertising cookies, and your rights."}
LEGAL_DATE = "2026-12-08"  # yasal metinler gerçekten değiştiğinde güncellenir
def build_legal():
    kvkk = """
<h2>1. Veri sorumlusu</h2><p>Kişisel verileriniz, 6698 sayılı Kişisel Verilerin Korunması Kanunu ("KVKK") kapsamında veri sorumlusu sıfatıyla KADRAN Yapı &amp; Mimarlık tarafından işlenmektedir. <em>Veri sorumlusunun ticari unvanı, MERSİS numarası ve adres bilgileri bu bölüme eklenecektir.</em> İletişim: <a href="mailto:%(e)s">%(e)s</a></p>
<h2>2. İşlenen veriler</h2><p>Teklif ve iletişim formları aracılığıyla: ad soyad, şirket/otel adı, görev, telefon, e-posta, şehir/ülke, proje bilgileri (proje türü, oda sayısı, metraj, bütçe aralığı, tarihler, açıklama), yüklediğiniz dosyalar; ayrıca form gönderiminin hangi sayfadan ve hangi kampanya bağlantısıyla (UTM, tıklama kimlikleri) yapıldığına dair kaynak bilgileri ve onay vermeniz halinde çerez verileri.</p>
<h2>3. İşleme amaçları</h2><ul><li>Teklif talebinizin değerlendirilmesi, keşif ve teklif hazırlanması</li><li>Sizinle iletişime geçilmesi ve sözleşme öncesi süreçlerin yürütülmesi</li><li>Reklam ve pazarlama faaliyetlerinin etkinliğinin ölçülmesi (yalnızca onayınızla)</li><li>Hukuki yükümlülüklerin yerine getirilmesi</li></ul>
<h2>4. Hukuki sebepler</h2><p>KVKK m.5/2-c (sözleşmenin kurulması veya ifasıyla doğrudan ilgili olması), m.5/2-f (meşru menfaat), m.5/2-ç (hukuki yükümlülük) ve gerekli hallerde m.5/1 (açık rıza).</p>
<h2>5. Aktarım</h2><p>Verileriniz; web sitesi barındırma ve form hizmeti (Netlify, Inc. — ABD), e-posta hizmet sağlayıcıları ve onay vermeniz halinde ölçüm/reklam hizmetleri (Google, Meta) ile hizmetin gerektirdiği ölçüde paylaşılabilir. Bu hizmet sağlayıcıların bir kısmının sunucuları yurt dışında bulunduğundan, yurt dışına aktarım KVKK m.9'da öngörülen usullere uygun olarak gerçekleştirilir.</p>
<h2>6. Saklama süresi</h2><p>Teklif talepleri, talebin sonuçlanmasından itibaren makul bir süre ve ilgili mevzuatın öngördüğü süreler boyunca saklanır, ardından silinir veya anonim hale getirilir.</p>
<h2>7. Haklarınız</h2><p>KVKK m.11 kapsamında; verilerinizin işlenip işlenmediğini öğrenme, bilgi talep etme, düzeltme, silme, aktarıldığı üçüncü kişileri bilme, itiraz ve zararın giderilmesini talep etme haklarına sahipsiniz. Başvurularınızı <a href="mailto:%(e)s">%(e)s</a> adresine iletebilirsiniz.</p>
<p class="muted">Son güncelleme: %(d)s</p>""" % dict(e=EMAIL, d=LEGAL_DATE)
    for path, title, h1, content, lang in [
        ("/kvkk-aydinlatma-metni/", "KVKK Aydınlatma Metni | KADRAN", "KVKK Aydınlatma Metni", kvkk, "tr"),
        ("/cerez-politikasi/", "Çerez Politikası | KADRAN", "Çerez Politikası", """
<h2>Çerez nedir?</h2><p>Çerezler, ziyaret ettiğiniz sitenin tarayıcınıza kaydettiği küçük metin dosyalarıdır.</p>
<h2>Kullandığımız çerez türleri</h2><table class="tbl"><thead><tr><th>Tür</th><th>Amaç</th><th>Onay</th></tr></thead><tbody>
<tr><td>Zorunlu</td><td>Sitenin çalışması, çerez tercihlerinizin ve form kaynak bilgisinin hatırlanması (tarayıcı depolaması)</td><td>Gerekmez</td></tr>
<tr><td>Analitik</td><td>Google Analytics 4 ile ziyaret istatistikleri</td><td>Onayınızla</td></tr>
<tr><td>Reklam</td><td>Google Ads ve Meta dönüşüm ölçümü, yeniden pazarlama</td><td>Onayınızla</td></tr></tbody></table>
<h2>Google Consent Mode</h2><p>Sitemiz Google Consent Mode v2 kullanır: onay vermediğiniz sürece analitik ve reklam depolaması "reddedildi" durumunda kalır.</p>
<h2>Tercihlerinizi değiştirme</h2><p>Sayfanın en altındaki <a href="#" data-open-consent>Çerez tercihleri</a> bağlantısıyla seçiminizi istediğiniz zaman değiştirebilirsiniz. Ayrıntılar için <a href="/kvkk-aydinlatma-metni/">KVKK Aydınlatma Metni</a>.</p>
<p class="muted">Son güncelleme: %s</p>""" % LEGAL_DATE, "tr"),
        ("/en/privacy/", "Privacy & Cookie Notice | KADRAN", "Privacy & Cookie Notice", """
<h2>Controller</h2><p>Personal data submitted on this website is processed by KADRAN Yapı &amp; Mimarlık under Turkish Law No. 6698 (KVKK) and, where applicable, the EU GDPR. <em>Registered company name and address will be added here.</em> Contact: <a href="mailto:%(e)s">%(e)s</a>.</p>
<h2>Data and purposes</h2><p>Contact and project details you submit (name, company, job title, phone, email, location, project information and files) are used to assess your enquiry and prepare a quotation. Campaign source data (UTM parameters, click IDs) is stored with your enquiry. Analytics and advertising cookies are used only with your consent (Google Consent Mode v2).</p>
<h2>Processors and transfers</h2><p>Website hosting and form handling (Netlify, Inc., USA), email providers and — with consent — Google and Meta measurement services. Transfers abroad follow the applicable legal mechanisms.</p>
<h2>Your rights</h2><p>You may request access, rectification, erasure or object to processing by writing to <a href="mailto:%(e)s">%(e)s</a>. You can change cookie preferences at any time via "Cookie settings" in the footer.</p>
<p class="muted">Last updated: %(d)s</p>""" % dict(e=EMAIL, d=LEGAL_DATE), "en")]:
        bc = [("Ana sayfa" if lang == "tr" else "Home", "/" if lang == "tr" else "/en/"), (h1, path)]
        body = page_hero(bc, "Yasal" if lang == "tr" else "Legal", esc(h1), "", None, lang, ctas=False).replace('<p class="lead"></p>', "") + '<section class="sec"><div class="wrap-narrow prose">%s</div></section>' % content
        render(path, title, LEGAL_DESC[path], body, lang=lang, group="en" if lang == "en" else "pages", schema=[breadcrumb_schema(bc)])

def build_404():
    body = ('<section class="sec"><div class="wrap-narrow"><p class="label">404</p><h1 style="font-size:clamp(30px,4vw,48px);margin:16px 0 18px">Aradığınız sayfa bulunamadı.</h1>'
            '<p class="lead">Sayfa taşınmış veya kaldırılmış olabilir. Aşağıdaki bağlantılardan devam edebilirsiniz.</p>'
            '<ul class="ticks"><li><a href="/">Ana sayfa</a></li><li><a href="/hizmetler/">Hizmetler</a></li><li><a href="/otel-renovasyonu/">Otel renovasyonu</a></li><li><a href="/iroko-decking/">Iroko decking</a></li><li><a href="/teklif-al/">Teklif alın</a></li><li><a href="/en/" lang="en">English</a></li></ul></div></section>')
    h = layout(dict(path="/404.html", lang="tr", title="Sayfa bulunamadı — KADRAN", desc="Aradığınız sayfa bulunamadı. Hizmetlerimize, otel renovasyonu sayfamıza veya teklif formuna buradan ulaşabilirsiniz.", body=body, schema=[], noindex=True))
    with open(os.path.join(DIST, "404.html"), "w", encoding="utf-8") as f:
        f.write(h)

# =================================================================== SEO DOSYALARI
REDIRECTS = [
    # aynı arama niyetindeki sayfalar → tek güçlü sayfa
    ("/otel-tadilati", "/otel-renovasyonu/"), ("/otel-resepsiyon-tasarimi", "/otel-lobi-tasarimi/"), ("/otel-havuz-decking", "/havuz-kenari-decking/"),
    ("/otel-pergola", "/ahsap-pergola/"), ("/ahsap-veranda", "/ahsap-pergola/"), ("/iroko-uygulama", "/iroko-decking/"), ("/ahsap-decking", "/iroko-decking/"),
    ("/otel-mobilyasi-uretimi", "/otel-mobilyalari/"), ("/otel-oda-mobilyalari", "/otel-sabit-mobilyalari/"), ("/ahsap-mobilya-uretimi", "/ozel-olcu-mobilya/"),
    ("/kafe-tasarimi", "/restoran-renovasyonu/"), ("/otel-restoran-renovasyonu", "/restoran-renovasyonu/"), ("/magaza-dekorasyonu", "/ticari-mekan-tasarimi/"), ("/otel-ic-mimarlik", "/otel-ic-mimari/"),
    # eski tek sayfa sitenin bölüm adresleri / olası eski yollar
    ("/iletisim.html", "/iletisim/"), ("/hakkimizda.html", "/hakkimizda/"), ("/projeler.html", "/projeler/"),
    ("/en/contact", "/en/request-a-quote/"),
]

SITEMAP_FILES = ["services", "hospitality", "furniture", "timber", "architecture", "cities", "districts", "location-services", "blog", "en", "pages"]
# pSEO geçişi ve arama niyeti kümeleri (aynı niyet → tek kanonik sayfa)
PSEO_REDIRECTS = [("/" + k, v) for k, v in LEGACY_LOC.items() if "/" + k + "/" != v] + [
    ("/bolgeler", "/hizmet-bolgeleri/"),
    ("/sitemap-pages.xml", "/sitemaps/pages.xml"), ("/sitemap-blog.xml", "/sitemaps/blog.xml"), ("/sitemap-en.xml", "/sitemaps/en.xml"),
    ("/sitemap-locations.xml", "/sitemaps/location-services.xml"), ("/sitemap-services.xml", "/sitemap.xml"), ("/hizmetler/*", "/:splat"),
    ("/en/dubai/hotel-furniture-supply", "/en/uae/dubai/hotel-furniture-supply/"), ("/en/abu-dhabi/hotel-fit-out", "/en/uae/abu-dhabi/hotel-fit-out/"),
    ("/otel-dekorasyonu", "/otel-ic-mimari/"), ("/butik-otel-tasarimi", "/otel-ic-mimari/"), ("/otel-lobi-renovasyonu", "/otel-lobi-tasarimi/"),
    ("/resort-renovasyonu", "/otel-renovasyonu/"), ("/tatil-koyu-renovasyonu", "/otel-renovasyonu/"), ("/otel-spa-renovasyonu", "/otel-renovasyonu/"),
    ("/anahtar-teslim-otel-yenileme", "/anahtar-teslim-otel-renovasyonu/"), ("/iroko-kereste-tedariki", "/iroko-decking/"),
    ("/ahsap-teras-uygulamasi", "/iroko-decking/"), ("/dis-mekan-ahsap-uygulamalari", "/ahsap-pergola/"), ("/mimarlik-hizmetleri", "/mimari-proje/"),
    ("/otel-mimari-proje", "/mimari-proje/"), ("/anahtar-teslim-insaat", "/anahtar-teslim-projeler/"), ("/kafe-dekorasyonu", "/restoran-renovasyonu/"),
    ("/ticari-yapi-renovasyonu", "/ticari-mekan-tasarimi/"),
]

def build_seo(model):
    groups = {g: [] for g in SITEMAP_FILES}
    for path, lang, grp, alts in PAGES:
        groups[grp].append((path, alts))
    os.makedirs(os.path.join(DIST, "sitemaps"), exist_ok=True)
    written = []
    for grp in SITEMAP_FILES:
        items = groups[grp]
        if not items:
            continue
        urls = []
        for path, alts in sorted(items):
            alt = "".join('<xhtml:link rel="alternate" hreflang="%s" href="%s"/>' % (l, BASE + p) for l, p in sorted(alts.items()))
            if alts:
                alt += '<xhtml:link rel="alternate" hreflang="x-default" href="%s"/>' % (BASE + alts.get("tr", path))
            urls.append("<url><loc>%s</loc><lastmod>%s</lastmod>%s</url>" % (BASE + path, TODAY, alt))
        xml = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">\n%s\n</urlset>\n' % "\n".join(urls)
        open(os.path.join(DIST, "sitemaps", grp + ".xml"), "w", encoding="utf-8").write(xml)
        written.append(grp)
    idx = "".join("<sitemap><loc>%s/sitemaps/%s.xml</loc><lastmod>%s</lastmod></sitemap>" % (BASE, g, TODAY) for g in written)
    open(os.path.join(DIST, "sitemap.xml"), "w", encoding="utf-8").write('<?xml version="1.0" encoding="UTF-8"?>\n<sitemapindex xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">%s</sitemapindex>\n' % idx)
    open(os.path.join(DIST, "robots.txt"), "w").write("User-agent: *\nAllow: /\nDisallow: /veri/\nDisallow: /teklif-al/?\nDisallow: /en/request-a-quote/?\n\nSitemap: %s/sitemap.xml\n" % BASE)
    REDIRECTS.extend(PSEO_REDIRECTS)
    red = "# KADRAN — 301 yönlendirmeleri (build.py tarafından üretilir)\n" + "".join("%s  %s  301\n" % (a, b) for a, b in REDIRECTS)
    red += "https://www.kadranmimarlik.com/*  https://kadranmimarlik.com/:splat  301!\n"
    open(os.path.join(DIST, "_redirects"), "w").write(red)
    manifest = {"name": BRAND, "short_name": "KADRAN", "start_url": "/", "display": "standalone", "background_color": "#1E2023", "theme_color": "#1E2023",
                "icons": [{"src": "/icon-512.png", "sizes": "512x512", "type": "image/png"}, {"src": "/apple-touch-icon.png", "sizes": "180x180", "type": "image/png"}]}
    json.dump(manifest, open(os.path.join(DIST, "site.webmanifest"), "w"), ensure_ascii=False)
    # Netlify form algılama için yedek gizli form tanımları (JS ile oluşturulmayan, statik)
    # URL envanteri
    with open(os.path.join(ROOT, "docs", "URL-ENVANTERI.md"), "w", encoding="utf-8") as f:
        f.write("# URL envanteri (build: %s)\n\n| URL | Dil | Grup | Alternatif |\n|---|---|---|---|\n" % TODAY)
        for path, lang, grp, alts in sorted(PAGES):
            f.write("| %s | %s | %s | %s |\n" % (path, lang, grp, ", ".join("%s:%s" % kv for kv in sorted(alts.items())) or "-"))
        f.write("\n## 301 yönlendirmeleri\n\n| Eski | Yeni |\n|---|---|\n" + "".join("| %s | %s |\n" % r for r in REDIRECTS))

def main():
    if os.path.exists(DIST):
        shutil.rmtree(DIST)
    shutil.copytree(os.path.join(ROOT, "static"), DIST)
    build_home()
    plan_pseo()
    for s in SERVICES.values(): build_service(s)
    model = build_pseo()
    build_en_home()
    for e in EN_PAGES.values(): build_en_service(e)
    build_gcc()
    build_quote(); build_thanks(); build_tools(); build_hubs(); build_portfolio(); build_corporate(); build_catalog(); build_legal(); build_404()
    build_seo(model)
    print("OK: %d indekslenebilir sayfa → %s" % (len(PAGES), DIST))

if __name__ == "__main__":
    main()
