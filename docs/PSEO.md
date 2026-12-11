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

## Yayın kuralları ve kalite kapısı (scaled content / doorway önlemi)
- **Kaynaklı yerel içerik şartı:** `data/research/*.json` içinde her bölge için kamu kaynaklarından derlenmiş iki tanıtım paragrafı, hizmet kategorisine göre yerel notlar, bölgeye özel SSS ve kaynak URL'leri bulunur (kaynaklar sayfada listelenir). Bir bölge ve kategori için not yoksa o lokasyon-hizmet sayfası **üretilmez**.
- **Bölge başına kategori başına tek sayfa:** otel (renovasyon / iç mimari / restorasyon), ahşap (deck / pergola / cephe / marina), mobilya ve mimari (ofis / restoran / villa) kategorilerinin her biri için bölgenin tesis tipine göre tek hizmet seçilir (`pick()`).
- **Lokasyon-hizmet kapısı:** SSS hariç ≥220 kelime ve daha önce kabul edilen tüm lokasyon-hizmet sayfalarıyla (aynı bölgenin diğer hizmetleri dahil) 5-kelime shingle Jaccard < 0,45; geçemeyen sayfa üretilmez.
- **Bölge sayfası:** SSS hariç ≥270 kelime ve diğer bölge sayfalarıyla benzerlik < 0,50; geçemezse `noindex,follow`.
- **İl sayfası:** ≥300 kelime ve en az bir indekslenen alt sayfa; geçemezse `noindex,follow` (gezinme için yayında kalır).
- Eski elle yazılmış 6 sayfa başlık, açıklama, H1 ve SSS'leriyle korunur.

## Dürüstlük kuralları
- LocalBusiness / sahte adres yok; her bölge sayfası "bölgede ofisimiz yoktur, İstanbul merkezli ekip" bilgisini içerir.
- "Tipik uygulama örnekleri" tamamlanmış proje referansı değildir ve sayfada bu yazılıdır. Fiyat verilmez.

## Komutlar
```
python3 build.py                       # siteyi dist/ içine üretir
python3 scripts/seo_audit.py --build   # build + teknik SEO denetimi → docs/SEO-AUDIT.md
```

## Faz 2 / 3
- Faz 2: `data/research/` altına yeni bölge veya kategori notları eklendikçe kapıdan geçen sayfa sayısı artar (kod değişikliği gerekmez). Gerçek proje fotoğrafları ve vaka çalışmaları geldiğinde bölge sayfalarına eklenir.
- Faz 3: Arapça (AR) içerik ve `/sitemaps/ar.xml` — çeviri ve yerel doğrulama olmadan üretilmedi.
