# kadranmimarlik.com

KADRAN Yapı & Mimarlık kurumsal sitesi — otel renovasyonu, otel mobilyası (FF&E), iroko/ahşap uygulamaları ve anahtar teslim ticari projeler için B2B teklif platformu.

## Yapı

Bağımlılıksız Python statik site üretici. Netlify her push'ta `python3 build.py` çalıştırır ve `dist/` klasörünü yayınlar.

```
build.py                 sayfa üretimi, sitemap, robots, _redirects, URL envanteri
site_gen/core.py         şablon, menü, formlar, şema (JSON-LD), görsel yardımcıları
content/services_tr.py   TR hizmet sayfaları (23)
content/locations_tr.py  lokasyon sayfaları (6) ve bölge listeleri
content/blog_tr.py       rehber yazıları
content/en.py            İngilizce sayfalar
data/projects.json       portföy (konsept / gerçek proje ayrımı)
static/                  CSS, JS, logo ve ikonlar (dist'e kopyalanır)
docs/                    rapor, URL envanteri, Ads ve SEO planları
```

Yerelde: `python3 build.py && python3 -m http.server -d dist 8000`
(Görseller Netlify Image CDN üzerinden sunulduğu için yerelde yüklenmez.)

## Sık yapılan işler

- **Ölçüm kimlikleri, telefon, WhatsApp:** `static/assets/js/config.js` — boş bırakılan alanlar için ilgili script/buton hiç yüklenmez.
- **Gerçek proje ekleme:** `data/projects.json` içine `"type": "gercek"` ile kayıt ekleyin, görseli `site_gen/core.py` → `IMAGES` sözlüğüne tanımlayın.
- **Yeni hizmet sayfası:** `content/services_tr.py` içine `add(...)` bloğu ekleyin; menüye eklemek için `site_gen/core.py` → `NAV_TR`.
- **Yönlendirme:** `build.py` → `REDIRECTS`.
- **Renovasyon fiyat aralığı:** Doğrulanmış birim maliyetler hazır olduğunda `window.KADRAN_COST_PARAMS` tanımlayan bir dosya eklenir (bkz. `static/assets/js/calc.js`). Tanımlanmadıkça araç fiyat göstermez.

## Formlar

Netlify Forms: `teklif` (çok adımlı, dosya yüklemeli) ve `hizli-teklif`. Bildirim e-postaları Netlify panelinden ayarlanır: Project configuration → Notifications → Form submission notifications.
