# -*- coding: utf-8 -*-
"""KADRAN statik site üretici — çekirdek: ayarlar, görseller, şablon, bileşenler."""
import os, json, html, urllib.parse, datetime

BASE = "https://kadranmimarlik.com"
TODAY = datetime.date.today().isoformat()
BRAND = "KADRAN Yapı & Mimarlık"
EMAIL = "info@kadranmimarlik.com"
INSTAGRAM = "https://www.instagram.com/kadranmimarlik/"
PHONE = "+90 553 543 53 42"
PHONE_TEL = "+905535435342"
WHATSAPP = "905535435342"
# Google Search Console HTML etiketi doğrulama kodu (content="..." içindeki değer)
GSC_TOKEN = "iVBqzHqL8S7HgJca_lIr3Wjrudko5MIrvJ3yjfDWYfE"
def _asset_hash():
    import hashlib, glob as _g
    h = hashlib.sha1()
    root = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "static", "assets")
    for f in sorted(_g.glob(os.path.join(root, "css", "*")) + _g.glob(os.path.join(root, "js", "*"))):
        h.update(open(f, "rb").read())
    return h.hexdigest()[:10]
ASSET_V = _asset_hash()

def esc(s):
    return html.escape(str(s), quote=True)

# ------------------------------------------------------------------ görseller
# Tümü Higgsfield ile üretilmiş KONSEPT görsellerdir; gerçek KADRAN projesi olarak sunulmaz.
CDN = "https://d8j0ntlcm91z4.cloudfront.net/user_3A2ZHIybrDGO1KuyX7FQFS5OPNc/"
IMAGES = {
    "villa-dusk": (CDN + "hf_20260706_211511_71bdc833-d22c-425c-9a52-26051a1ebb72.png", 2752, 1536,
                   "Alacakaranlıkta cam cepheli, havuzlu modern villa — konsept görselleştirme",
                   "Modern villa with glass facade and pool at dusk — concept visualisation"),
    "villa": (CDN + "hf_20260706_211518_82162e8c-fa87-4c69-9b29-fc20d0008dc8.png", 1200, 896,
              "Taş ve ahşap cepheli minimalist villa — konsept görselleştirme",
              "Minimalist villa in stone and timber — concept visualisation"),
    "konut": (CDN + "hf_20260706_211525_34f63ea7-9614-469d-b991-3981e9dadabe.png", 1200, 896,
              "Ahşap panjurlu çok katlı konut cephesi — konsept görselleştirme",
              "Residential facade with timber louvres — concept visualisation"),
    "ofis": (CDN + "hf_20260706_211808_604892d5-49bb-4e3c-aa28-2e008ee3f469.png", 1200, 896,
             "Ceviz panelli, şehir manzaralı yönetici ofisi iç mekânı — konsept görselleştirme",
             "Executive office interior with walnut panelling — concept visualisation"),
    "cephe": (CDN + "hf_20260706_211830_3464bd9b-fee9-4883-9b75-b78b0b35b0b2.png", 1200, 896,
              "Gece aydınlatmalı alüminyum ve cam cephe — konsept görselleştirme",
              "Aluminium and glass facade lit at night — concept visualisation"),
    "cafe": (CDN + "hf_20260706_211545_6402ec7f-5846-4a2b-9d41-be46245febd4.png", 1200, 896,
             "Kemerli açıklıkları ve ahşap terası olan restoran iç mekânı — konsept görselleştirme",
             "Restaurant interior with arches and timber terrace — concept visualisation"),
    "dagevi": (CDN + "hf_20260706_211552_c99e7702-c3b4-4eda-9e0c-56d958f51acd.png", 1200, 896,
               "Karlı ormanda siyah ahşap kaplamalı dağ evi — konsept görselleştirme",
               "Timber-clad mountain cabin in snowy forest — concept visualisation"),
}

CDN2 = "https://d2ol7oe51mr4n9.cloudfront.net/user_3A2ZHIybrDGO1KuyX7FQFS5OPNc/"
def _c(i, tr, en): return (CDN2 + i + ".png", 2400, 1350, tr + " — konsept görselleştirme", en + " — concept visualisation")
IMAGES.update({
    "resort": _c("3917ad82-0802-41e4-9797-6b8b9b468dee", "Gün batımında iroko deck çevrili sonsuzluk havuzlu Akdeniz resort oteli", "Mediterranean resort with infinity pool and iroko decking at sunset"),
    "lobby": _c("3dced52e-b574-4d73-bc5a-e0ded57c1d99", "Ahşap panelli, traverten zeminli otel lobisi ve resepsiyon", "Hotel lobby with timber panelling and travertine floor"),
    "room": _c("a94e5999-379a-4adc-9f1a-210b2d749dfb", "Ahşap yatak başlığı duvarı ve deniz manzaralı otel odası", "Hotel guestroom with timber headboard wall and sea view"),
    "pooldeck": _c("5d314f5d-4a07-4ec5-bd69-2fe735f7d8cc", "Havuz kenarında iroko decking uygulaması", "Iroko decking at a hotel pool edge"),
    "pergola": _c("f3742809-4828-4573-9fbc-9d6d1311843f", "Ahşap pergolalı otel restoran terası, gün batımı", "Hotel restaurant terrace under a timber pergola at sunset"),
    "bath": _c("47ffb2e5-5b8b-4ba8-9bd0-746a1f4b4b96", "Doğal taş ve ahşap lavabo dolaplı otel banyosu", "Hotel bathroom with natural stone and timber vanity"),
    "marina": _c("7018b936-e136-451f-a734-1b18875fe4c3", "Ege koyunda ahşap marina iskelesi", "Timber marina pier in an Aegean bay"),
    "workshop": _c("d64a20f9-ba94-49af-b1b6-dcf07a825373", "Otel mobilyası üretilen ahşap atölyesi", "Joinery workshop producing hotel furniture"),
    "dubai": _c("fee5a37a-a91e-493d-bebc-73fb1d034c7c", "Ahşap panjur cepheli, havuzlu Körfez oteli, akşam", "Gulf hotel with timber louvres and pool at dusk"),
    "cave": _c("3c358f35-47fc-48da-9a17-30839e73609a", "Kaya oyma mağara otel süiti", "Rock-cut cave hotel suite"),
})

def img_url(key, w):
    src = IMAGES[key][0]
    return "/.netlify/images?url=" + urllib.parse.quote(src, safe="") + "&w=%d&q=72" % w

def img(key, lang="tr", sizes="(max-width: 900px) 100vw, 50vw", eager=False, cls=""):
    src, W, H, alt_tr, alt_en = IMAGES[key]
    alt = alt_en if lang == "en" else alt_tr
    widths = [w for w in (480, 800, 1200, 1600, 2000) if w <= W] or [W]
    srcset = ", ".join("%s %dw" % (img_url(key, w), w) for w in widths)
    load = 'fetchpriority="high" loading="eager"' if eager else 'loading="lazy"'
    return ('<img src="%s" srcset="%s" sizes="%s" width="%d" height="%d" alt="%s" %s decoding="async"%s>'
            % (img_url(key, min(1200, W)), srcset, sizes, W, H, esc(alt), load, (' class="%s"' % cls) if cls else ""))

def concept_tag(lang):
    return '<span class="concept-tag">%s</span>' % ("Concept visualisation" if lang == "en" else "Konsept görselleştirme")

# ------------------------------------------------------------------ navigasyon
NAV_TR = [
    ("Hospitality", [("otel-renovasyonu", "Otel Renovasyonu"), ("anahtar-teslim-otel-renovasyonu", "Anahtar Teslim Otel Renovasyonu"),
                     ("otel-restorasyonu", "Otel Restorasyonu"), ("otel-ic-mimari", "Otel İç Mimarisi"),
                     ("otel-oda-renovasyonu", "Otel Oda Renovasyonu"), ("otel-banyo-renovasyonu", "Otel Banyo Renovasyonu"),
                     ("otel-lobi-tasarimi", "Lobi ve Resepsiyon Tasarımı"), ("otel-cephe-renovasyonu", "Otel Cephe Renovasyonu"),
                     ("otel-dis-mekan-tasarimi", "Otel Dış Mekân Tasarımı")]),
    ("Mobilya & Üretim", [("otel-mobilyalari", "Otel Mobilyaları"), ("otel-sabit-mobilyalari", "Otel Sabit Mobilyaları"),
                          ("ozel-olcu-mobilya", "Özel Ölçü Mobilya"), ("malzeme-tedariki", "Malzeme Tedariki")]),
    ("Ahşap Uygulamaları", [("iroko-decking", "Iroko Decking"), ("havuz-kenari-decking", "Havuz Kenarı Decking"),
                            ("ahsap-pergola", "Ahşap Pergola ve Veranda"), ("ahsap-cephe-kaplama", "Ahşap Cephe Kaplama"),
                            ("marina-decking", "Marina Decking"), ("ahsap-bakim-ve-yenileme", "Ahşap Bakım ve Yenileme")]),
    ("Mimari & Ticari", [("mimari-proje", "Mimari Proje"), ("ic-mimarlik", "İç Mimarlık"),
                         ("anahtar-teslim-projeler", "Anahtar Teslim Projeler"), ("restoran-renovasyonu", "Restoran ve Kafe Renovasyonu"),
                         ("ticari-mekan-tasarimi", "Ticari Mekân Tasarımı"), ("ofis-renovasyonu", "Ofis Renovasyonu"), ("villa-renovasyonu", "Villa Renovasyonu"),
                         ("proje-yonetimi", "Proje Yönetimi")]),
]
NAV_EN = [
    ("Hospitality", [("en/hotel-renovation", "Hotel Renovation"), ("en/hotel-fit-out", "Hotel Fit-Out")]),
    ("Manufacturing", [("en/hotel-furniture", "Hotel Furniture & FF&E")]),
    ("Timber", [("en/iroko-decking", "Iroko Decking")]),
    ("GCC markets", [("en/gcc", "Supplying the GCC"), ("en/uae/dubai/hotel-furniture-supply", "Dubai"), ("en/uae/abu-dhabi/hotel-fit-out", "Abu Dhabi"), ("en/saudi-arabia/hotel-fit-out", "Saudi Arabia"), ("en/qatar/hotel-renovation", "Qatar"), ("en/oman/hotel-renovation", "Oman"), ("en/kuwait/hotel-furniture-supply", "Kuwait"), ("en/bahrain/hotel-furniture-supply", "Bahrain")]),
]

CHEV = '<svg width="10" height="7" viewBox="0 0 10 7" aria-hidden="true"><path d="M1 1l4 4 4-4" fill="none" stroke="currentColor" stroke-width="1.5"/></svg>'
BURGER = '<svg width="26" height="18" viewBox="0 0 26 18" aria-hidden="true"><path d="M0 1h26M0 9h26M0 17h26" stroke="currentColor" stroke-width="1.6"/></svg>'

def u(slug):
    return "/" if not slug else "/" + slug.strip("/") + "/"

def header(lang, alt_url, current):
    if lang == "en":
        groups, home, quote, qlabel = NAV_EN, "/en/", "/en/request-a-quote/", "Request a Quote"
        items = [("en/gcc", "GCC Projects"), ("en/hotel-furniture", "FF&E"), ("en/iroko-decking", "Iroko Decking"), ("en/catalogue", "Catalogue")]
        dd_label, lang_lbl, lang_title = "Services", "TR", "Türkçe"
        burger_lbl = "Menu"
    else:
        groups, home, quote, qlabel = NAV_TR, "/", "/teklif-al/", "Teklif Alın"
        items = [("hizmet-bolgeleri", "Hizmet Bölgeleri"), ("projeler", "Projeler"), ("araclar", "Araçlar"), ("blog", "Blog"), ("hakkimizda", "Hakkımızda"), ("iletisim", "İletişim")]
        dd_label, lang_lbl, lang_title = "Hizmetler", "EN", "English"
        burger_lbl = "Menü"
    mega = "".join('<div><h4%s</h4><ul>%s</ul></div>' % (lab(g, lang), "".join('<li><a href="%s">%s</a></li>' % (u(s), esc(t)) for s, t in links)) for g, links in groups)
    li = "".join('<li><a href="%s"%s>%s</a></li>' % (u(s), ' aria-current="page"' if current == s else "", esc(t)) for s, t in items)
    return ('<a class="skip" href="#main">%s</a>' % ("Skip to content" if lang == "en" else "İçeriğe geç") +
        '<header class="hdr"><div class="wrap hdr-in">'
        '<a class="brand" href="%s" aria-label="%s"><picture><source srcset="/logo.webp" type="image/webp"><img src="/logo.png" alt="KADRAN Yapı &amp; Mimarlık" width="860" height="370"></picture></a>'
        '<nav class="nav" id="nav" aria-label="%s"><ul>'
        '<li class="dd" data-open="false"><button class="dd-t" type="button" aria-expanded="false" aria-controls="mega">%s %s</button>'
        '<div class="mega" id="mega">%s</div></li>%s</ul>'
        '<a class="btn btn-wood m-cta" href="%s">%s</a></nav>'
        '<div class="hdr-cta"><a class="hdr-tel" href="tel:%s" aria-label="Telefon %s"><svg width="15" height="15" viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="M6.6 10.8a15.1 15.1 0 006.6 6.6l2.2-2.2a1 1 0 011-.25 11.4 11.4 0 003.6.57 1 1 0 011 1V20a1 1 0 01-1 1A17 17 0 013 4a1 1 0 011-1h3.5a1 1 0 011 1c0 1.25.2 2.45.57 3.6a1 1 0 01-.25 1z"/></svg><span>%s</span></a><a class="lang" href="%s" hreflang="%s" lang="%s" title="%s">%s</a>'
        '<a class="btn btn-wood" href="%s">%s</a>'
        '<button class="burger" type="button" aria-controls="nav" aria-expanded="false" aria-label="%s">%s</button></div>'
        '</div></header>') % (home, esc(BRAND), "Main" if lang == "en" else "Ana menü", dd_label, CHEV, mega, li, quote, qlabel,
                              PHONE_TEL, PHONE, PHONE, alt_url, "tr" if lang == "en" else "en", "tr" if lang == "en" else "en", lang_title, lang_lbl, quote, qlabel, burger_lbl, BURGER)

def footer(lang):
    if lang == "en":
        cols = [("Services", [("en/hotel-renovation", "Hotel Renovation"), ("en/hotel-fit-out", "Hotel Fit-Out"), ("en/hotel-furniture", "Hotel Furniture & FF&E"), ("en/iroko-decking", "Iroko Decking")]),
                ("Company", [("en/request-a-quote", "Request a Quote"), ("", "Türkçe")]),
                ("Legal", [("en/privacy", "Privacy & Cookies")])]
        tag, rights, cookie = "Integrated Hospitality & Architectural Solutions", "All rights reserved.", "Cookie settings"
        quote, ql, mob_contact = "/en/request-a-quote/", "Request a Quote", "Call"
    else:
        cols = [("Hospitality", [("otel-renovasyonu", "Otel Renovasyonu"), ("otel-restorasyonu", "Otel Restorasyonu"), ("otel-ic-mimari", "Otel İç Mimarisi"), ("otel-mobilyalari", "Otel Mobilyaları"), ("anahtar-teslim-otel-renovasyonu", "Anahtar Teslim")]),
                ("Ahşap", [("iroko-decking", "Iroko Decking"), ("havuz-kenari-decking", "Havuz Kenarı Decking"), ("ahsap-pergola", "Ahşap Pergola"), ("ahsap-cephe-kaplama", "Ahşap Cephe Kaplama"), ("marina-decking", "Marina Decking")]),
                ("Kurumsal", [("hakkimizda", "Hakkımızda"), ("projeler", "Projeler"), ("hizmet-bolgeleri", "Hizmet Bölgeleri"), ("araclar", "Hesaplama Araçları"), ("katalog", "Kurumsal Katalog"), ("blog", "Blog"), ("iletisim", "İletişim")]),
                ("Yasal", [("kvkk-aydinlatma-metni", "KVKK Aydınlatma Metni"), ("cerez-politikasi", "Çerez Politikası")])]
        tag, rights, cookie = "Mimari Vizyon. Güçlü Uygulama. Kalıcı Değer.", "Tüm hakları saklıdır.", "Çerez tercihleri"
        quote, ql, mob_contact = "/teklif-al/", "Teklif Alın", "Ara"
    colh = "".join('<div><h4%s</h4><ul>%s</ul></div>' % (lab(h, lang), "".join('<li><a href="%s">%s</a></li>' % (u(s), esc(t)) for s, t in links)) for h, links in cols)
    contact = ('<p style="margin:0 0 6px"><a href="mailto:%s">%s</a></p><p style="margin:0 0 6px"><a href="tel:%s">%s</a></p>'
               '<p style="margin:0"><a href="%s" rel="noopener" target="_blank">Instagram · @kadranmimarlik</a></p>') % (EMAIL, EMAIL, PHONE_TEL, PHONE, INSTAGRAM)
    return ('<footer class="ftr"><div class="wrap ftr-top"><div><picture><source srcset="/logo.webp" type="image/webp"><img src="/logo.png" alt="KADRAN Yapı &amp; Mimarlık" width="860" height="370" loading="lazy"></picture>'
            '<p class="slogan">Design. Build. Transform.</p><p style="max-width:34ch">%s</p>%s</div>%s</div>'
            '<div class="wrap ftr-bot"><span>© %d KADRAN Yapı &amp; Mimarlık. %s</span><a href="#" data-open-consent>%s</a></div></footer>'
            '<div class="mbar" aria-label="%s"><a class="btn btn-line" style="color:#fff" href="tel:+905535435342">%s</a>'
            '<a class="btn btn-line" style="color:#fff" data-wa href="https://wa.me/905535435342" rel="noopener">WhatsApp</a><a class="btn btn-wood" href="%s">%s</a></div>'
            '<a class="wa-float" data-wa href="https://wa.me/905535435342" rel="noopener" aria-label="WhatsApp"><svg width="28" height="28" viewBox="0 0 32 32" aria-hidden="true"><path fill="currentColor" d="M16 3a13 13 0 00-11.2 19.6L3 29l6.6-1.7A13 13 0 1016 3zm0 23.6a10.6 10.6 0 01-5.4-1.5l-.4-.2-3.9 1 1-3.8-.2-.4A10.6 10.6 0 1116 26.6zm5.8-7.9c-.3-.2-1.9-.9-2.2-1s-.5-.2-.7.2-.8 1-1 1.2-.4.2-.7 0a8.7 8.7 0 01-4.3-3.8c-.3-.6.3-.5.9-1.7a.6.6 0 000-.5l-1-2.4c-.3-.6-.5-.5-.7-.5h-.6a1.2 1.2 0 00-.9.4 3.6 3.6 0 00-1.1 2.7 6.3 6.3 0 001.3 3.3 14.4 14.4 0 005.5 4.9c2 .9 2.8.9 3.8.8a3.2 3.2 0 002.1-1.5 2.6 2.6 0 00.2-1.5c-.1-.1-.3-.2-.6-.3z"/></svg></a>'
            ) % (esc(tag), contact, colh, datetime.date.today().year, rights, cookie,
                 "Quick contact" if lang == "en" else "Hızlı iletişim", mob_contact, quote, ql)

def cookie_banner(lang):
    if lang == "en":
        t = ("We use necessary cookies to run this site. With your consent we also use analytics and advertising cookies (Google, Meta) to measure campaigns. "
             'See our <a href="/en/privacy/">privacy &amp; cookie notice</a>.', "Accept all", "Reject", "Preferences", "Analytics cookies", "Advertising cookies")
    else:
        t = ("Sitenin çalışması için zorunlu çerezleri kullanıyoruz. Onay verirseniz kampanya ölçümü için analitik ve reklam çerezleri (Google, Meta) de kullanılır. "
             'Ayrıntılar: <a href="/cerez-politikasi/">Çerez Politikası</a>.', "Tümünü kabul et", "Reddet", "Tercihler", "Analitik çerezler", "Reklam çerezleri")
    return ('<div class="ck" id="ck" role="dialog" aria-live="polite" aria-label="%s"><p>%s</p>'
            '<div class="ck-prefs"><label class="chk"><input type="checkbox" id="ck-a"> %s</label><label class="chk"><input type="checkbox" id="ck-m"> %s</label></div>'
            '<div class="row"><button class="btn btn-ink" data-ck="all" type="button">%s</button><button class="btn btn-line" data-ck="none" type="button">%s</button>'
            '<button class="btn btn-line" data-ck="prefs" type="button">%s</button></div></div>') % (
            "Cookies" if lang == "en" else "Çerez onayı", t[0], t[4], t[5], t[1], t[2], t[3])

HEAD_SCRIPT = """<script src="/assets/js/config.js?v=%s"></script>
<script>
window.dataLayer=window.dataLayer||[];function gtag(){dataLayer.push(arguments);}
gtag('consent','default',{ad_storage:'denied',analytics_storage:'denied',ad_user_data:'denied',ad_personalization:'denied',functionality_storage:'granted',security_storage:'granted',wait_for_update:500});
(function(){var c=window.KADRAN_CONFIG||{};
if(c.GTM_ID){(function(w,d,s,l,i){w[l]=w[l]||[];w[l].push({'gtm.start':new Date().getTime(),event:'gtm.js'});var f=d.getElementsByTagName(s)[0],j=d.createElement(s);j.async=true;j.src='https://www.googletagmanager.com/gtm.js?id='+i;f.parentNode.insertBefore(j,f);})(window,document,'script','dataLayer',c.GTM_ID);}
else if(c.GA4_ID){var j=document.createElement('script');j.async=true;j.src='https://www.googletagmanager.com/gtag/js?id='+c.GA4_ID;document.head.appendChild(j);gtag('js',new Date());gtag('config',c.GA4_ID);}
})();
</script>""" % ASSET_V

def layout(p):
    """p: dict(path, lang, title, desc, body, alternates{lang:path}, schema[list], og_image, noindex, current, extra_js)"""
    lang = p.get("lang", "tr")
    path = p["path"]
    canonical = BASE + path
    alts = p.get("alternates") or {}
    alt_links = ""
    if alts:
        for l, ap in sorted(alts.items()):
            alt_links += '<link rel="alternate" hreflang="%s" href="%s">\n' % (l, BASE + ap)
        alt_links += '<link rel="alternate" hreflang="x-default" href="%s">\n' % (BASE + alts.get("tr", path))
    other = "tr" if lang == "en" else "en"
    alt_url = alts.get(other, "/" if lang == "en" else "/en/")
    og = p.get("og_image") or (BASE + "/og-kadran.jpg")
    schema = p.get("schema") or []
    ld = "".join('<script type="application/ld+json">%s</script>\n' % json.dumps(s, ensure_ascii=False, separators=(",", ":")) for s in schema)
    robots = '<meta name="robots" content="noindex,follow">\n' if p.get("noindex") else '<meta name="robots" content="index,follow,max-image-preview:large">\n'
    extra = "".join('<script src="%s?v=%s" defer></script>' % (s, ASSET_V) for s in p.get("extra_js", []))
    title = p["title"]
    return """<!doctype html>
<html lang="%(lang)s" class="no-js"%(dir)s>
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>%(title)s</title>
<meta name="description" content="%(desc)s">
%(robots)s<link rel="canonical" href="%(canonical)s">
%(alt_links)s<meta property="og:type" content="%(ogtype)s">
<meta property="og:site_name" content="KADRAN Yapı &amp; Mimarlık">
<meta property="og:locale" content="%(oglocale)s">
<meta property="og:title" content="%(title)s">
<meta property="og:description" content="%(desc)s">
<meta property="og:url" content="%(canonical)s">
<meta property="og:image" content="%(og)s">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="%(title)s">
<meta name="twitter:description" content="%(desc)s">
<meta name="twitter:image" content="%(og)s">
%(gsc)s<meta name="theme-color" content="#1E2023">
<link rel="icon" href="/favicon.png" type="image/png">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
<link rel="manifest" href="/site.webmanifest">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Archivo:wdth,wght@100..125,400..700&family=IBM+Plex+Mono:wght@400;500&display=swap">
<link rel="stylesheet" href="/assets/css/main.css?v=%(v)s">
%(head_script)s
%(ld)s</head>
<body>
%(header)s
<main id="main">
%(body)s
</main>
%(footer)s
%(cookie)s
<script src="/assets/js/main.js?v=%(v)s" defer></script>%(extra)s
</body>
</html>
""" % dict(lang=lang, dir=' dir="rtl"' if lang == "ar" else "", title=esc(title), desc=esc(p["desc"]), robots=robots, canonical=canonical,
           alt_links=alt_links, ogtype=p.get("ogtype", "website"), oglocale="en_GB" if lang == "en" else "tr_TR", og=og, v=ASSET_V,
           head_script=HEAD_SCRIPT, ld=ld, header=header(lang, alt_url, p.get("current")), body=p["body"], footer=footer(lang),
           cookie=cookie_banner(lang), extra=extra,
           gsc=('<meta name="google-site-verification" content="%s">\n' % esc(GSC_TOKEN)) if GSC_TOKEN else "")

# ------------------------------------------------------------------ şema
ORG_ID = BASE + "/#organization"
def org_schema():
    return {"@context": "https://schema.org", "@type": "Organization", "@id": ORG_ID, "name": BRAND, "alternateName": "KADRAN",
            "url": BASE + "/", "logo": BASE + "/icon-512.png", "email": EMAIL, "telephone": PHONE_TEL, "sameAs": [INSTAGRAM],
            "slogan": "Design. Build. Transform.",
            "knowsAbout": ["Otel renovasyonu", "Otel iç mimarisi", "Otel mobilyası üretimi", "Iroko decking", "Ahşap pergola", "Anahtar teslim ticari projeler"]}

def website_schema():
    return {"@context": "https://schema.org", "@type": "WebSite", "@id": BASE + "/#website", "url": BASE + "/", "name": BRAND,
            "inLanguage": ["tr-TR", "en"], "publisher": {"@id": ORG_ID}}

def breadcrumb_schema(items):
    return {"@context": "https://schema.org", "@type": "BreadcrumbList",
            "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": n, "item": BASE + p} for i, (n, p) in enumerate(items)]}

def service_schema(name, desc, path, area=None, lang="tr"):
    s = {"@context": "https://schema.org", "@type": "Service", "name": name, "description": desc, "url": BASE + path,
         "provider": {"@id": ORG_ID}, "inLanguage": "en" if lang == "en" else "tr-TR"}
    s["areaServed"] = area or {"@type": "Country", "name": "Türkiye" if lang != "en" else "Türkiye"}
    return s

def faq_schema(faq):
    return {"@context": "https://schema.org", "@type": "FAQPage",
            "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": strip_tags(a)}} for q, a in faq]}

def article_schema(title, desc, path, date):
    return {"@context": "https://schema.org", "@type": "Article", "headline": title, "description": desc, "url": BASE + path,
            "datePublished": date, "dateModified": date, "inLanguage": "tr-TR", "author": {"@id": ORG_ID}, "publisher": {"@id": ORG_ID},
            "image": BASE + "/og-kadran.jpg", "mainEntityOfPage": BASE + path}

def strip_tags(s):
    import re
    return re.sub(r"<[^>]+>", "", s)

# ------------------------------------------------------------------ bileşenler
def crumbs(items, lang="tr"):
    li = []
    for i, (n, p) in enumerate(items):
        if i == len(items) - 1:
            li.append('<li aria-current="page">%s</li>' % esc(n))
        else:
            li.append('<li><a href="%s">%s</a></li>' % (p, esc(n)))
    return '<nav class="crumbs" aria-label="%s"><ol>%s</ol></nav>' % ("Breadcrumb" if lang == "en" else "Sayfa yolu", "".join(li))

EN_WORDS = ("Hospitality", "Integrated", "Design.")
def lab(label, lang):
    """Etiket metni İngilizce ise lang=en ver (Türkçe büyük harf dönüşümünde İ sorununu önler)."""
    return (' lang="en">' if lang != "en" and label.startswith(EN_WORDS) else ">") + esc(label)

def page_hero(crumb_items, label, h1, lead, img_key=None, lang="tr", ctas=True, cta_service=None):
    q = "/en/request-a-quote/" if lang == "en" else "/teklif-al/"
    if cta_service:
        q += "?hizmet=" + cta_service
    btns = ""
    if ctas:
        if lang == "en":
            btns = '<div class="hero-btns"><a class="btn btn-wood" href="%s">Request a Quote <span class="arr">→</span></a><a class="btn btn-line" style="color:#fff" href="#scope">Scope of work</a></div>' % q
        else:
            btns = '<div class="hero-btns"><a class="btn btn-wood" href="%s">Projeniz İçin Teklif Alın <span class="arr">→</span></a><a class="btn btn-line" style="color:#fff" href="#kapsam">Hizmet kapsamı</a></div>' % q
    if img_key:
        return ('<section class="phero photo on-dark"><div class="ph-bg">%s</div><div class="wrap phero-in"><div>%s<p class="label" style="margin-top:22px"%s</p><h1>%s</h1>'
                '<p class="lead">%s</p>%s</div></div>%s</section>') % (img(img_key, lang, "(max-width: 700px) 200vw, 100vw", eager=True), crumbs(crumb_items, lang), lab(label, lang), h1, lead, btns, concept_tag(lang))
    return ('<section class="phero noimg on-dark"><div class="wrap phero-in"><div>%s<p class="label" style="margin-top:22px"%s</p><h1>%s</h1>'
            '<p class="lead">%s</p>%s</div></div></section>') % (crumbs(crumb_items, lang), lab(label, lang), h1, lead, btns)

def faq_block(faq, lang="tr"):
    items = "".join('<details><summary>%s</summary><div class="ans">%s</div></details>' % (esc(q), a) for q, a in faq)
    return '<div class="faq">%s</div>' % items

KVKK_TR = '<a href="/kvkk-aydinlatma-metni/" target="_blank">KVKK Aydınlatma Metni</a>\'ni okudum; bilgilerimin teklif hazırlanması amacıyla işleneceği konusunda bilgilendirildim.'
KVKK_EN = 'I have read the <a href="/en/privacy/" target="_blank">privacy notice</a> and agree that my data is processed to prepare a quotation (KVKK / GDPR).'

def hidden_fields(lang):
    keys = ["utm_source", "utm_medium", "utm_campaign", "utm_term", "utm_content", "gclid", "gbraid", "wbraid", "fbclid", "landing_page", "referrer", "first_touch", "form_page"]
    return ('<input type="hidden" name="referans_no" value=""><input type="hidden" name="form_lang" value="%s">' % lang +
            "".join('<input type="hidden" name="%s" value="">' % k for k in keys))

PROJECT_TYPES_TR = [("otel-renovasyonu", "Otel / resort renovasyonu"), ("otel-restorasyonu", "Tarihi / tescilli otel restorasyonu"),
                    ("yeni-otel", "Yeni otel / resort projesi"), ("otel-mobilyasi", "Otel mobilyası / FF&E"),
                    ("ahsap", "Iroko & ahşap uygulama (decking, pergola, cephe)"), ("restoran", "Restoran / kafe"),
                    ("ticari", "Ticari mekân / ofis / mağaza"), ("villa", "Villa / lüks konut"), ("marina", "Marina / iskele"), ("diger", "Diğer")]
PROJECT_TYPES_EN = [("otel-renovasyonu", "Hotel / resort renovation"), ("otel-restorasyonu", "Historic hotel restoration"),
                    ("yeni-otel", "New hotel / resort project"), ("otel-mobilyasi", "Hotel furniture / FF&E"),
                    ("ahsap", "Iroko & timber works (decking, pergola, facade)"), ("restoran", "Restaurant / café"),
                    ("ticari", "Commercial / office / retail"), ("villa", "Villa / luxury residence"), ("marina", "Marina / pier"), ("diger", "Other")]

BUDGETS = [("", "Seçiniz", "Select"), ("0-1m", "1 milyon TL'ye kadar", "Up to TRY 1m"), ("1-5m", "1 – 5 milyon TL", "TRY 1–5m"), ("5-15m", "5 – 15 milyon TL", "TRY 5–15m"),
           ("15-50m", "15 – 50 milyon TL", "TRY 15–50m"), ("50m+", "50 milyon TL üzeri", "Above TRY 50m"), ("belirsiz", "Henüz belirlenmedi", "Not defined yet")]
BUDGETS_EN = [("", "Select"), ("usd-0-250k", "Under USD 250k"), ("usd-250k-1m", "USD 250k – 1m"), ("usd-1m-5m", "USD 1m – 5m"), ("usd-5m+", "Above USD 5m"), ("belirsiz", "Not defined yet")]
def budget_opts(lang):
    if lang == "en":
        return "".join('<option value="%s">%s</option>' % (v, esc(t)) for v, t in BUDGETS_EN)
    return "".join('<option value="%s">%s</option>' % (v, esc(tr)) for v, tr, en in BUDGETS)

def quick_form(lang="tr", service="", location=""):
    """Her hizmet/lokasyon sayfasında aynı alan setiyle çalışan kısa form (Netlify: hizli-teklif)."""
    T = (lambda tr, en: en) if lang == "en" else (lambda tr, en: tr)
    types = PROJECT_TYPES_EN if lang == "en" else PROJECT_TYPES_TR
    opts = '<option value="">%s</option>' % T("Seçiniz", "Select") + "".join('<option value="%s">%s</option>' % (v, esc(t)) for v, t in types)
    return ('<div class="card" id="hizli-teklif"><p class="label">%s</p><h3>%s</h3><p class="muted">%s</p>'
            '<form name="hizli-teklif" method="POST" action="%s" data-netlify="true" netlify-honeypot="bot-field" data-service="%s" novalidate>'
            '<input type="hidden" name="form-name" value="hizli-teklif"><input type="hidden" name="ilgili_hizmet" value="%s"><input type="hidden" name="lokasyon" value="%s">%s'
            '<p class="hp"><label>Bu alanı boş bırakın <input name="bot-field" tabindex="-1" autocomplete="off"></label></p>'
            '<div class="f-grid" style="grid-template-columns:1fr">'
            '<div class="fld"><label for="q-ad">%s <span class="req">*</span></label><input id="q-ad" name="ad_soyad" type="text" required autocomplete="name"></div>'
            '<div class="fld"><label for="q-firma">%s <span class="req">*</span></label><input id="q-firma" name="firma" type="text" required autocomplete="organization"></div>'
            '<div class="fld"><label for="q-tel">%s <span class="req">*</span></label><input id="q-tel" name="telefon" type="tel" required autocomplete="tel" inputmode="tel"></div>'
            '<div class="fld"><label for="q-ep">%s <span class="req">*</span></label><input id="q-ep" name="eposta" type="email" required autocomplete="email"></div>'
            '<div class="fld"><label for="q-tur">%s</label><select id="q-tur" name="proje_turu">%s</select></div>'
            '<div class="fld"><label for="q-sehir">%s</label><input id="q-sehir" name="sehir" type="text" value="%s" autocomplete="address-level2"></div>'
            '<div class="f-grid" style="gap:12px"><div class="fld"><label for="q-m2">%s</label><input id="q-m2" name="toplam_m2" type="number" min="0" inputmode="numeric"></div>'
            '<div class="fld"><label for="q-butce">%s</label><select id="q-butce" name="butce">%s</select></div></div>'
            '<div class="fld"><label for="q-msj">%s</label><textarea id="q-msj" name="mesaj" rows="4" placeholder="%s"></textarea></div>'
            '<div class="fld"><label class="chk consent"><input type="checkbox" name="kvkk" value="evet" required> <span>%s</span></label></div>'
            '</div><button class="btn btn-wood" type="submit" style="width:100%%;margin-top:16px">%s</button>'
            '<p class="muted" style="font-size:13px;margin:12px 0 0">%s <a class="link-arrow" href="%s">%s</a></p></form></div>') % (
        T("Hızlı teklif", "Quick quote"), T("Projenizi kısaca anlatın", "Tell us about your project"),
        T("Bir iş günü içinde proje yöneticimiz size dönüş yapar.", "A project manager will get back to you within one business day."),
        "/en/thank-you/" if lang == "en" else "/tesekkurler/", esc(service), esc(service), esc(location), hidden_fields(lang),
        T("Ad soyad", "Full name"), T("Şirket / otel adı", "Company / hotel"), T("Telefon", "Phone"), T("E-posta", "Email"),
        T("Proje türü", "Project type"), opts,
        T("Proje konumu (il / ilçe)", "Project location"), esc(location), T("Alan (m²)", "Area (m²)"), T("Bütçe aralığı", "Budget range"), budget_opts(lang),
        T("Proje notu", "Project notes"),
        T("Konum, oda sayısı, metraj, hedef tarih…", "Location, number of rooms, area, target date…"),
        KVKK_EN if lang == "en" else KVKK_TR, T("Teklif talebini gönder", "Send request"),
        T("Dosya eklemek veya detaylı brif için:", "To attach drawings or a full brief:"),
        "/en/request-a-quote/" if lang == "en" else "/teklif-al/", T("Detaylı teklif formu", "Detailed quote form"))

def cta_band(lang="tr", title=None, text=None, service=""):
    q = ("/en/request-a-quote/" if lang == "en" else "/teklif-al/") + ("?hizmet=" + service if service else "")
    if lang == "en":
        title = title or "Planning a renovation before next season?"
        text = text or "Share your scope; we will plan a site survey, a technical brief and a phased programme around your operation."
        b = "Request a Quote"
    else:
        title = title or "Sezon öncesi renovasyon mu planlıyorsunuz?"
        text = text or "Kapsamı paylaşın; tesisinizin operasyonuna göre keşif, teknik brif ve etaplı iş programını birlikte planlayalım."
        b = "Projeniz İçin Teklif Alın"
    return ('<section class="cta-band"><div class="wrap"><div><h2>%s</h2><p>%s</p></div>'
            '<a class="btn btn-ink" href="%s">%s <span class="arr">→</span></a></div></section>') % (esc(title), esc(text), q, b)
