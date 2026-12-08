# Programmatic SEO / lokasyon SEO — Faz 1

## Veri katmanı
| Dosya | İçerik |
|---|---|
| `data/source/*.json` | 81 il, 973 ilçe ve iller arası mesafeler (MIT lisanslı açık veri, `LICENSE-turkey-neighbourhoods.txt`) |
| `data/geo.py` | İl/ilçe tablosu: slug, coğrafi bölge, kıyı, iklim, turizm ve ticari potansiyel puanı |
| `data/areas.py` | 63 öncelikli turizm/ticaret bölgesi: tesis tipi, sezon, profil, kapsanan yerleşimler, bayraklar (marina, sit, Boğaz, ada…), SEO önceliği; il profilleri |
| `data/services_seo.py` | Anahtar kelime kümeleri (aynı niyet → tek kanonik sayfa), 11 lokasyon hizmeti, uygunluk kuralları, iklim/malzeme, sezon, maliyet faktörleri, tipik iş kalemleri |
| `data/local_notes.py` | Bölgeye özgü el yazımı notlar |

## URL mimarisi
- Hizmet: `/otel-renovasyonu/` (mevcut URL'ler korundu; `/hizmetler/*` → `/:splat` 301)
- İl: `/antalya/` · İl + hizmet: `/antalya/otel-renovasyonu/`
- Bölge: `/mugla/bodrum/` · Bölge + hizmet: `/mugla/bodrum/otel-renovasyonu/`
- Merkezi dizin: `/hizmet-bolgeleri/` (81 il + 973 ilçe aranabilir; sayfası olmayan lokasyon → lokasyonu seçili teklif formu)
- GCC: `/en/uae/dubai/hotel-furniture-supply/`, `/en/uae/abu-dhabi/hotel-fit-out/` (eski adresler 301)

## Kalite kapısı (scaled content / doorway önlemi)
- Lokasyon-hizmet sayfası: ≥450 kelime ve aynı hizmetin daha önce kabul edilen bir bölge sayfasıyla 5-kelime shingle Jaccard benzerliği < 0,50. Geçemeyen sayfa **üretilmez**; bölge sayfası o hizmet için il geneli sayfasına veya ana hizmet sayfasına bağlanır.
- Bölge sayfası: ≥300 kelime ve diğer bölge sayfalarıyla benzerlik < 0,55; geçemeyen sayfa `noindex,follow` olur ve sitemap'e girmez.
- Sıralama: eski elle yazılmış sayfalar → il geneli sayfalar → SEO önceliği yüksek bölgeler.

## Dürüstlük kuralları
- LocalBusiness / sahte adres yok; her bölge sayfası "bölgede ofisimiz yoktur, İstanbul merkezli ekip" bilgisini içerir.
- "Tipik uygulama örnekleri" tamamlanmış proje referansı değildir ve sayfada bu yazılıdır. Fiyat verilmez.

## Komutlar
```
python3 build.py                       # siteyi dist/ içine üretir
python3 scripts/seo_audit.py --build   # build + teknik SEO denetimi → docs/SEO-AUDIT.md
```

## Faz 2 / 3
- Faz 2: `data/local_notes.py` içine bölge × hizmet notları eklendikçe kapıdan geçen sayfa sayısı artar (kod değişikliği gerekmez). Gerçek proje fotoğrafları ve vaka çalışmaları geldiğinde bölge sayfalarına eklenir.
- Faz 3: Arapça (AR) içerik ve `/sitemaps/ar.xml` — çeviri ve yerel doğrulama olmadan üretilmedi.
