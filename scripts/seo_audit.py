#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""KADRAN teknik SEO denetimi — dist/ çıktısı üzerinde çalışır, bağımlılık gerektirmez.

Kullanım:  python3 scripts/seo_audit.py [--build] [--out docs/SEO-AUDIT.md]
Rapor: toplam/indekslenebilir/noindex sayfa, durum kodları (statik + 301), yinelenen başlık/açıklama,
canonical hataları, eksik H1, kırık iç bağlantılar, yetim sayfalar, eksik şema, sitemap uyumsuzlukları,
hreflang hataları, düşük içerik, lokasyon kapsama oranı ve build süresi."""
import os, re, sys, json, time, html as H, subprocess, collections, xml.etree.ElementTree as ET

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DIST = os.path.join(ROOT, "dist")
BASE = "https://kadranmimarlik.com"
LOW_WORDS = 300

def main():
    args = sys.argv[1:]
    out = args[args.index("--out") + 1] if "--out" in args else os.path.join(ROOT, "docs", "SEO-AUDIT.md")
    build_s = None
    if "--build" in args:
        t = time.time()
        subprocess.run([sys.executable, os.path.join(ROOT, "build.py")], check=True, cwd=ROOT, stdout=subprocess.DEVNULL)
        build_s = time.time() - t

    # ---------------------------------------------------------------- sayfaları oku
    pages = {}
    for dp, _, fs in os.walk(DIST):
        for f in fs:
            if not f.endswith(".html"):
                continue
            fp = os.path.join(dp, f)
            rel = "/" + os.path.relpath(fp, DIST).replace(os.sep, "/")
            path = rel[:-len("index.html")] if rel.endswith("/index.html") else rel
            h = open(fp, encoding="utf-8").read()
            main_ = re.search(r'<main[^>]*>(.*)</main>', h, re.S)
            text = re.sub(r"<script.*?</script>|<style.*?</style>", " ", main_.group(1) if main_ else h, flags=re.S)
            text = re.sub(r"<[^>]+>", " ", text)
            pages[path] = dict(
                html=h,
                title=H.unescape((re.search(r"<title>(.*?)</title>", h, re.S) or [None, ""])[1].strip()),
                desc=H.unescape((re.search(r'<meta name="description" content="([^"]*)"', h) or [None, ""])[1]),
                canonical=(re.search(r'<link rel="canonical" href="([^"]+)"', h) or [None, None])[1],
                noindex='name="robots" content="noindex' in h,
                h1=len(re.findall(r"<h1[\s>]", h)),
                hreflang=re.findall(r'<link rel="alternate" hreflang="([^"]+)" href="([^"]+)"', h),
                links={l.split("#")[0].split("?")[0] for l in re.findall(r'href="(/[^"]*)"', h)} - {""},
                schema=re.findall(r'"@type":\s*"([A-Za-z]+)"', h),
                words=len(re.findall(r"\w+", text)),
                lang=(re.search(r'<html lang="([^"]+)"', h) or [None, ""])[1],
            )
    redirects = {}
    rf = os.path.join(DIST, "_redirects")
    if os.path.exists(rf):
        for line in open(rf, encoding="utf-8"):
            p = line.split()
            if len(p) >= 3 and not line.startswith("#") and p[0].startswith("/"):
                redirects[p[0].rstrip("/") or "/"] = (p[1], p[2])
    assets = set()
    for dp, _, fs in os.walk(DIST):
        for f in fs:
            assets.add("/" + os.path.relpath(os.path.join(dp, f), DIST).replace(os.sep, "/"))

    def resolve(link):
        if link in pages: return 200
        if link.rstrip("/") in redirects or link in redirects: return 301
        if link in assets: return 200
        if not link.endswith("/") and link + "/" in pages: return 200
        return 404

    # ---------------------------------------------------------------- sitemap
    sm_urls, sm_files = set(), []
    try:
        idx = ET.parse(os.path.join(DIST, "sitemap.xml")).getroot()
        ns = {"s": "http://www.sitemaps.org/schemas/sitemap/0.9"}
        for loc in idx.findall("s:sitemap/s:loc", ns):
            fn = loc.text.replace(BASE, "")
            sm_files.append(fn)
            for u in ET.parse(os.path.join(DIST, fn.lstrip("/"))).getroot().findall("s:url/s:loc", ns):
                sm_urls.add(u.text.replace(BASE, ""))
    except Exception as e:
        sm_files.append("HATA: %s" % e)

    # ---------------------------------------------------------------- kontroller
    real = {p: v for p, v in pages.items() if p != "/404.html"}
    indexable = {p for p, v in real.items() if not v["noindex"]}
    noindex = {p for p, v in real.items() if v["noindex"]}
    broken, redirected_links = [], []
    inbound = collections.Counter()
    for p, v in real.items():
        for l in v["links"]:
            st = resolve(l)
            if st == 404: broken.append((p, l))
            elif st == 301: redirected_links.append((p, l))
            if l in pages and l != p: inbound[l] += 1
    dup_t = {t: ps for t, ps in _group(indexable, real, "title").items() if len(ps) > 1}
    dup_d = {t: ps for t, ps in _group(indexable, real, "desc").items() if len(ps) > 1}
    canon_err = [p for p in indexable if real[p]["canonical"] != BASE + p]
    no_h1 = [p for p in real if real[p]["h1"] != 1]
    orphans = [p for p in indexable if inbound[p] == 0 and p != "/"]
    no_schema = [p for p in indexable if "Organization" not in real[p]["schema"]]
    loc_no_service_schema = [p for p in indexable if p.count("/") >= 3 and not p.startswith(("/en/", "/blog/", "/araclar/")) and "Service" not in real[p]["schema"] and "BreadcrumbList" not in real[p]["schema"]]
    sm_missing = sorted(indexable - sm_urls)
    sm_extra = sorted(sm_urls - indexable)
    href_err = []
    for p in indexable:
        for lang, href in real[p]["hreflang"]:
            tp = href.replace(BASE, "")
            if tp not in pages: href_err.append((p, lang, href, "hedef yok"))
            elif lang not in ("x-default",) and not any(h == BASE + p for _, h in real[tp]["hreflang"]):
                href_err.append((p, lang, href, "karşılıklı değil"))
    low = sorted([(real[p]["words"], p) for p in indexable if real[p]["words"] < LOW_WORDS])
    title_len = [p for p in indexable if not (20 <= len(real[p]["title"]) <= 75)]
    desc_len = [p for p in indexable if not (70 <= len(real[p]["desc"]) <= 170)]

    # ---------------------------------------------------------------- lokasyon kapsamı
    sys.path.insert(0, ROOT)
    from data.geo import PROVINCES
    from data.areas import AREAS
    from data.services_seo import LOC_SERVICES
    n_il, n_ilce = len(PROVINCES), sum(len(p["districts"]) for p in PROVINCES)
    il_pages = {p for p in indexable if re.fullmatch(r"/[a-z0-9-]+/", p) and p.strip("/") in {x["slug"] for x in PROVINCES}}
    area_pages = {p for p in indexable if any(p == "/%s/%s/" % (a["il"], a["slug"]) for a in AREAS.values())}
    locsvc = {p for p in indexable if not p.startswith("/en/") and p.rstrip("/").split("/")[-1] in LOC_SERVICES and p.count("/") >= 3}
    try:
        dirrows = json.load(open(os.path.join(DIST, "assets", "data", "lokasyonlar.json"), encoding="utf-8"))
        reach = sum(1 for r in dirrows if r["t"] in ("il", "ilce"))
        with_page = sum(1 for r in dirrows if r["t"] in ("il", "ilce") and r["u"])
    except Exception:
        reach = with_page = 0

    # ---------------------------------------------------------------- rapor
    L = []
    w = L.append
    w("# SEO denetim raporu\n")
    w("Kaynak: `dist/` (build çıktısı). Komut: `python3 scripts/seo_audit.py --build`.\n")
    w("## Özet\n")
    w("| Ölçüt | Değer |\n|---|---|")
    rows = [("HTML sayfa (404 hariç)", len(real)), ("İndekslenebilir", len(indexable)), ("noindex", len(noindex)),
            ("301 yönlendirme kuralı", len(redirects)), ("Sitemap dosyası", len(sm_files)), ("Sitemap URL", len(sm_urls)),
            ("Kırık iç bağlantı (404)", len(broken)), ("Yönlendirmeye giden iç bağlantı", len(redirected_links)),
            ("Yinelenen başlık", len(dup_t)), ("Yinelenen açıklama", len(dup_d)), ("Canonical hatası", len(canon_err)),
            ("H1 sayısı ≠ 1", len(no_h1)), ("Yetim sayfa (iç bağlantı almayan)", len(orphans)), ("Organization şeması eksik", len(no_schema)),
            ("Sitemap'te olmayan indekslenebilir", len(sm_missing)), ("Sitemap'te olup indekslenemeyen", len(sm_extra)),
            ("hreflang hatası", len(href_err)), ("Düşük içerik (<%d kelime)" % LOW_WORDS, len(low)),
            ("Başlık uzunluğu dışı (20–75)", len(title_len)), ("Açıklama uzunluğu dışı (70–170)", len(desc_len))]
    if build_s is not None:
        rows.append(("Build süresi", "%.1f sn" % build_s))
    for k, v in rows:
        w("| %s | %s |" % (k, v))
    w("\n## Durum kodları\n")
    w("Statik çıktıdaki tüm sayfalar 200 döner; `_redirects` içindeki %d kural 301'dir (www → apex dahil). noindex sayfalar: teşekkür sayfaları ve içerik/benzerlik kapısından geçemeyen bölge sayfalarıdır.\n" % len(redirects))
    w("## Lokasyon kapsamı\n")
    w("| Ölçüt | Değer |\n|---|---|")
    for k, v in [("Veri tabanındaki il", n_il), ("Veri tabanındaki ilçe", n_ilce), ("Öncelikli turizm/ticaret bölgesi", len(AREAS)),
                 ("Tanımlı lokasyon hizmeti", len(LOC_SERVICES)), ("İndekslenebilir il sayfası", len(il_pages)),
                 ("İndekslenebilir bölge sayfası", len(area_pages)), ("İndekslenebilir lokasyon-hizmet sayfası", len(locsvc)),
                 ("Aramada bulunabilen il+ilçe", reach), ("Kendi sayfasına bağlanan il+ilçe", with_page),
                 ("Sayfa kapsama oranı (il+ilçe)", "%%%.1f" % (100.0 * with_page / reach) if reach else "-")]:
        w("| %s | %s |" % (k, v))
    w("\nSayfası olmayan il ve ilçeler `/hizmet-bolgeleri/` aramasında bulunur ve lokasyonu seçili teklif formuna yönlenir (ince sayfa üretilmez).\n")
    for title, items in [("Kırık iç bağlantılar", broken), ("Yönlendirmeye giden iç bağlantılar", redirected_links[:50]),
                         ("Yinelenen başlıklar", list(dup_t.items())), ("Yinelenen açıklamalar", list(dup_d.items())),
                         ("Canonical hataları", canon_err), ("H1 sorunları", no_h1), ("Yetim sayfalar", orphans),
                         ("Şema eksikleri", no_schema + loc_no_service_schema), ("Sitemap'te eksik", sm_missing), ("Sitemap'te fazla", sm_extra),
                         ("hreflang hataları", href_err), ("Düşük içerik", low), ("Başlık uzunluğu", title_len), ("Açıklama uzunluğu", desc_len)]:
        w("## %s (%d)\n" % (title, len(items)))
        w("\n".join("- %s" % (x,) for x in items[:100]) if items else "Sorun yok.")
        w("")
    w("## Sitemap dosyaları\n")
    w("\n".join("- %s" % f for f in sm_files))
    os.makedirs(os.path.dirname(out), exist_ok=True)
    open(out, "w", encoding="utf-8").write("\n".join(L) + "\n")
    crit = len(broken) + len(dup_t) + len(canon_err) + len(no_h1) + len(sm_extra) + len(href_err)
    print("\n".join("%s: %s" % r for r in rows))
    print("rapor →", out)
    sys.exit(1 if crit else 0)

def _group(keys, real, field):
    g = collections.defaultdict(list)
    for p in keys:
        g[real[p][field]].append(p)
    return g

if __name__ == "__main__":
    main()
