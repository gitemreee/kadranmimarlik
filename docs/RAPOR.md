# KADRAN — Yeniden yapılandırma raporu (Faz 1)

Tarih: 8 Aralık 2026 · Repo: `gitemreee/kadranmimarlik` · Netlify projesi: `kadranmimarlik`

## 1. Başlangıç durumu

| Konu | Önceki durum |
|---|---|
| Altyapı | Tek `index.html`, git reposu yok, Netlify'a elle yükleme |
| Sayfa sayısı | 1 (bölümler `#hizmetler`, `#projeler` gibi çapalarla) |
| SEO | Sitemap, robots, şema, hreflang yok; tek başlık/açıklama |
| Formlar | Netlify Forms etiketi vardı, ancak projede Forms **kapalı** — gönderimler kaydedilmiyordu |
| Görseller | AI konsept görselleri gerçek proje gibi sunuluyordu |
| İçerik | "1000+ proje, 20+ yıl, %100 anahtar teslim" gibi doğrulanmamış rakamlar |

Korunan URL'ler: `/`, `/logo.png`, `/k-amblem.png`, `/favicon.png` (aynı yollarda duruyor).

## 2. Teknoloji

Bağımlılıksız Python statik site üretici → tamamen statik HTML (sunucu tarafında hazır sayfa, JS'siz okunabilir). Netlify her push'ta `python3 build.py` çalıştırır. Görseller Netlify Image CDN ile otomatik WebP/AVIF ve boyutlandırılarak sunulur.

## 3. Oluşturulan sayfalar (58 indekslenebilir + 3 noindex)

**Ana sayfalar:** `/`, `/hizmetler/`, `/bolgeler/`, `/projeler/`, `/araclar/`, `/blog/`, `/hakkimizda/`, `/iletisim/`, `/teklif-al/`, `/katalog/`

**Hospitality (9):** otel-renovasyonu · anahtar-teslim-otel-renovasyonu · otel-restorasyonu · otel-ic-mimari · otel-oda-renovasyonu · otel-banyo-renovasyonu · otel-lobi-tasarimi · otel-cephe-renovasyonu · otel-dis-mekan-tasarimi

**Mobilya ve üretim (4):** otel-mobilyalari · otel-sabit-mobilyalari · ozel-olcu-mobilya · malzeme-tedariki

**Ahşap (6):** iroko-decking · havuz-kenari-decking · ahsap-pergola · ahsap-cephe-kaplama · marina-decking · ahsap-bakim-ve-yenileme

**Mimari ve ticari (7):** mimari-proje · ic-mimarlik · anahtar-teslim-projeler · restoran-renovasyonu · ticari-mekan-tasarimi · villa-renovasyonu · proje-yonetimi

**Lokasyon (6):** antalya/otel-renovasyonu · bodrum/otel-renovasyonu · cesme/otel-renovasyonu · istanbul/otel-ic-mimari · gocek/marina-decking · kapadokya/otel-restorasyonu

**Araçlar (3):** iroko decking hesaplayıcı · otel renovasyon kapsam/maliyet aracı · otel mobilyası (FF&E) teklif aracı

**Blog (3):** otel renovasyonu nasıl planlanır · iroko ve teak farkı · otel kapanmadan renovasyon

**İngilizce (9):** /en/ · hotel-renovation · hotel-fit-out · hotel-furniture · iroko-decking · request-a-quote · catalogue · privacy · thank-you (noindex)

**Yasal:** KVKK aydınlatma metni · çerez politikası · /en/privacy/ · 404

Tam liste: `docs/URL-ENVANTERI.md` (her build'de yeniden üretilir).

## 4. Birleştirilen sayfalar (301)

Aynı arama niyetini taşıyan URL'ler tek güçlü sayfada toplandı; zayıf kopyalar üretilmedi:

| İstenen URL | Yönlendiği sayfa | Gerekçe |
|---|---|---|
| /otel-tadilati | /otel-renovasyonu/ | aynı niyet |
| /otel-resepsiyon-tasarimi | /otel-lobi-tasarimi/ | aynı mekân grubu |
| /otel-havuz-decking | /havuz-kenari-decking/ | aynı niyet |
| /otel-pergola, /ahsap-veranda | /ahsap-pergola/ | aynı ürün ailesi |
| /iroko-uygulama, /ahsap-decking | /iroko-decking/ | aynı niyet |
| /otel-mobilyasi-uretimi | /otel-mobilyalari/ | aynı niyet |
| /otel-oda-mobilyalari | /otel-sabit-mobilyalari/ | aynı ürün grubu |
| /ahsap-mobilya-uretimi | /ozel-olcu-mobilya/ | aynı niyet |
| /kafe-tasarimi, /otel-restoran-renovasyonu | /restoran-renovasyonu/ | aynı niyet |
| /ofis-renovasyonu, /magaza-dekorasyonu | /ticari-mekan-tasarimi/ | faz 1'de tek sayfa |

Ayrıca `www.kadranmimarlik.com` → `kadranmimarlik.com` (301).

**Faz 2'ye bırakılanlar** (yeterli özgün içerik ve gerçek referans gelince): otel-spa-tasarimi, resort-renovasyonu, butik-otel-tasarimi, otel-lobi-mobilyalari, otel-bahce-mobilyalari, restoran-mobilyalari, iroko-kereste, ahsap-teras, dis-mekan-ahsap-uygulamalari; Belek/Side/Alanya gibi alt bölgeler (şimdilik Antalya sayfası kapsıyor). Programatik "her hizmet × her şehir" üretimi bilinçli olarak yapılmadı.

## 5. SEO iyileştirmeleri

- Her sayfada özgün `title` (≤75 karakter) ve `meta description` (70–170) — tekrar yok (otomatik kontrol edildi)
- Tek H1, düzenli H2/H3 hiyerarşisi; kırık iç link: **0**
- Canonical, hreflang (tr / en / x-default — yalnızca gerçek karşılığı olan sayfalarda)
- Open Graph + Twitter Card, 1200×630 OG görseli
- JSON-LD: Organization, WebSite, Service, BreadcrumbList, FAQPage, Article, WebApplication, ContactPage. **LocalBusiness eklenmedi** — doğrulanmış adres yok
- Sitemap index → pages / services / locations / blog / en alt sitemap'leri (hreflang dahil)
- robots.txt, 404 sayfası, `_redirects`, web manifest
- Görsel: genişlik/yükseklik (CLS), `srcset` + Netlify Image CDN (WebP/AVIF), lazy loading, hero `fetchpriority=high`
- Güvenlik başlıkları (HSTS, nosniff, frame, referrer, permissions), varlıklarda uzun süreli önbellek

## 6. Performans, mobil ve erişilebilirlik testleri

| Test | Sonuç |
|---|---|
| Kırık iç link / çapa | 0 |
| JSON-LD ayrıştırma | Tüm bloklar geçerli JSON |
| Masaüstü 1440px / mobil 390px | Yatay taşma yok (5 şablon tipi Playwright ile) |
| JavaScript hata | 0 |
| Iroko hesaplayıcı | 100 m², 21×140 mm, 6 mm derz, %10 fire → 2,22 m³; 1.798 klips (elle doğrulandı) |
| Form doğrulama | Boş adımda ilerleme engelleniyor, hatalı alanlar `aria-invalid` ile işaretleniyor |
| Erişilebilirlik | İçeriğe geç bağlantısı, klavye ile menü (Esc kapatır), görünür odak, form etiketleri, `prefers-reduced-motion` |
| Sayfa ağırlığı | JS framework yok; CSS ~26 KB, JS ~23 KB (sıkıştırmasız, gzip ile çok daha küçük) |

**Yapılamayan:** Bu oturumun ağ kısıtı nedeniyle canlı sitede Lighthouse/PageSpeed ölçümü yapılamadı. Yayından sonra PageSpeed Insights ile LCP/CLS/INP ölçülmeli (beklenti: statik HTML olduğu için iyi; en büyük risk hero görseli).

## 7. Formlar ve dönüşüm sistemi — gerçek durum

| Özellik | Durum |
|---|---|
| Çok adımlı teklif formu (`teklif`) — 4 adım, tüm brif alanları | ✅ Kurulu |
| Dosya yükleme (3 dosya, toplam 8 MB) | ✅ Netlify Forms ile |
| Hızlı teklif formu (`hizli-teklif`) — tüm hizmet/lokasyon sayfalarında | ✅ |
| Benzersiz proje referans numarası (KDR-YYAAGG-XXXX) | ✅ Tarayıcıda üretilir, kayda ve teşekkür sayfasına yazılır |
| Lead kaydı | ✅ Netlify Forms paneli (CSV dışa aktarım CRM'e uygun) |
| UTM, gclid/gbraid/wbraid, fbclid, landing page, referrer, ilk temas | ✅ Gizli alanlarla her kayda eklenir |
| Hesaplayıcı çıktısının forma aktarılması | ✅ |
| Spam koruması | ✅ Honeypot + Netlify spam filtresi |
| KVKK onayı, çerez banner'ı, Consent Mode v2 | ✅ |
| **Yetkili e-posta bildirimi** | ⚠️ Netlify panelinden açılmalı (aşağıda) |
| **Müşteriye otomatik alındı e-postası** | ❌ Kurulu değil — bir e-posta servisi (ör. Resend/Postmark) + Netlify Function gerekir |
| CRM'e otomatik aktarım | ❌ CRM seçilmedi; Netlify webhook/Zapier ile bağlanabilir |

## 8. Eksik hesap ve bağlantılar (sizden gerekenler)

1. **Netlify Forms bildirimi:** Project configuration → Notifications → Form submission → e-posta adresi
2. **Telefon ve WhatsApp numarası** → `static/assets/js/config.js` (boşken butonlar gizli)
3. **GTM / GA4 / Google Ads / Meta Pixel kimlikleri** → `config.js` (GTM önerilir; dönüşüm etiketleri GTM'de `generate_lead`, `qualified_lead`, `lead_with_files`, `phone_click`, `whatsapp_click` olaylarıyla kurulur)
4. **Google Search Console:** alan adı doğrulaması (DNS TXT) ve `https://kadranmimarlik.com/sitemap.xml` gönderimi
5. **Şirket ticari unvanı, adres, MERSİS** → KVKK metni ve gizlilik sayfası (yer tutucu cümle var)
6. **info@kadranmimarlik.com** posta kutusunun gerçekten çalıştığının teyidi
7. **Higgsfield kredisi:** Otel konsept görselleri (lobi, oda, havuz decking, pergola, marina, atölye) üretilecekti; hesapta kredi bittiği için üretilemedi

## 9. Sizin sağlamanız gereken gerçek içerikler

- Tamamlanmış projeler: ad, konum, kapsam, m², malzemeler, öncesi/sonrası fotoğraflar, teslim tarihi → `data/projects.json`
- Atölye / üretim tesisi fotoğrafları (özel üretim iddiasını görselle destekler)
- Ekip: kurucu ortaklar ve uzmanlıkları (Hakkımızda'ya)
- "1000+ proje / yılların deneyimi" ifadesi: doğrulanabilir şekilde (ör. "ekibimizin geçmiş deneyimi") kullanılacaksa onay
- Varsa sertifikalar, üye olunan meslek kuruluşları, referans mektupları
- Renovasyon birim maliyet parametreleri (segment × kalem, TL/oda) — maliyet aracının fiyat göstermesi için

## 10. Sonraki geliştirme önerileri

1. Netlify Function + e-posta servisi ile müşteriye otomatik alındı e-postası ve CRM webhook'u
2. Gerçek projeler geldikçe proje detay sayfaları (`/projeler/<slug>/`) ve Organization şemasına referanslar
3. Arapça (RTL altyapısı hazır) ve Almanca sayfalar — profesyonel çevirmenle; makine çevirisi yayınlanmamalı
4. Faz 2 hizmet sayfaları ve alt-bölge sayfaları (bölüm 4)
5. Görselleri Higgsfield CDN'inden repoya taşımak (bağımlılığı azaltır)
6. Yönetim paneli: Decap CMS yerine, ihtiyaç netleşince Netlify DB + basit admin; RFQ/ihale takibi bu panelde ayrı modül olarak

## Güncelleme — 8 Aralık 2026 (v2)

- **Telefon / WhatsApp:** +90 553 543 53 42 header, footer, mobil alt bar, yüzen WhatsApp butonu ve Organization şemasında.
- **Tasarım v2:** Tüm hizmet, bölge ve EN sayfalarında tam genişlik fotoğraflı başlık; fotoğraf üzerine başlıklı hizmet kartları; ana sayfada lobi/oda/banyo/teras/atölye mozaiği ve Körfez bandı. Görselsiz koyu kutular kaldırıldı.
- **Yeni konsept görseller (10):** resort, lobi, oda, havuz decking, pergola, banyo, marina, atölye, Körfez oteli, Kapadokya — Canva ile üretildi, kalıcı CDN'e taşındı; hepsi "konsept görselleştirme" etiketli.
- **GCC sayfaları (9):** /en/gcc/ · /en/dubai/hotel-furniture-supply/ · /en/abu-dhabi/hotel-fit-out/ · /en/saudi-arabia/hotel-fit-out/ · /en/qatar/hotel-renovation/ · /en/oman/hotel-renovation/ · /en/kuwait/hotel-furniture-supply/ · /en/bahrain/hotel-furniture-supply/ · /en/uae/iroko-decking-supply/. Her sayfa yurt dışında ofis olmadığını ve montajın lisanslı yerel ortaklarla yapıldığını açıkça belirtir; yerel onay kurumları (Civil Defence, SASO/SABER, QCDD vb.) genel çerçevede anılır.
- Toplam indekslenebilir sayfa: 67.
