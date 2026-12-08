# Google Ads lansman planı

Bütçe ve teklif stratejisi işletme kararıdır; aşağıdaki yapı ve sıralama önerilir. Rakamlar tahmin değil, başlangıç ayarıdır.

## Ön koşullar (lansmandan önce)
1. GTM kimliğini `config.js`'e ekleyin; GTM'de GA4 + Google Ads dönüşüm etiketleri ve Consent Mode v2 (site varsayılanı "denied" gönderiyor).
2. Dönüşümler: **Birincil** `generate_lead` (form gönderimi), `qualified_lead` (≥20 oda veya ≥5 mn TL bütçe). **İkincil** `phone_click`, `whatsapp_click`, `lead_with_files`, `calculator_to_quote`.
3. Netlify Forms e-posta bildirimi açık olmalı; her lead 1 iş günü içinde aranmalı.
4. Offline dönüşüm: Teklif verilen / sözleşme imzalanan lead'lerin gclid'leri (form kaydında var) aylık Google Ads'e yüklenmeli → teklif stratejisi gerçek satışa göre öğrenir.

## Kampanya yapısı (Search, Türkiye, Türkçe)

| Kampanya | Reklam grupları | Açılış sayfası |
|---|---|---|
| 1 · Otel renovasyonu | otel renovasyon firmaları · otel tadilat firmaları · anahtar teslim otel yenileme | /otel-renovasyonu/ · /anahtar-teslim-otel-renovasyonu/ |
| | Antalya otel renovasyonu | /antalya/otel-renovasyonu/ |
| | Bodrum otel renovasyonu | /bodrum/otel-renovasyonu/ |
| 2 · Ahşap uygulamaları | iroko decking · iroko uygulama | /iroko-decking/ |
| | otel havuz decking | /havuz-kenari-decking/ |
| | ahşap pergola | /ahsap-pergola/ |
| | ahşap cephe kaplama | /ahsap-cephe-kaplama/ |
| 3 · Otel mobilyaları | otel mobilyası üreticisi · özel üretim otel mobilyası | /otel-mobilyalari/ |
| | otel odası mobilyaları | /otel-sabit-mobilyalari/ |
| | hotel furniture manufacturer turkey (EN, ayrı kampanya) | /en/hotel-furniture/ |
| 4 · Mimari projeler | otel mimarlık firmaları · otel iç mimari · resort tasarımı | /otel-ic-mimari/ · /mimari-proje/ |
| | ticari mekân mimarlığı | /ticari-mekan-tasarimi/ |

Her açılış sayfasında hızlı teklif formu, telefon/WhatsApp (numara eklenince) ve detaylı forma bağlantı var. Reklam URL'lerine `?hizmet=<slug>` eklenirse form ilgili hizmeti ön seçer.

## Kurulum notları
- Eşleme: başlangıçta tam ve sıralı eşleme; arama terimi raporuyla genişletme.
- Negatif kelimeler (başlangıç listesi): ev, daire, banyo tadilatı fiyat, mutfak dolabı, ikinci el, iş ilanı, kariyer, staj, ücretsiz, nasıl yapılır, diy, ikea, kiralık, satılık otel.
- Konum: kampanya 1–3 Türkiye geneli, lokasyon reklam grupları için ilgili iller + "ilgilenen kişiler" yerine **"bulunan veya düzenli olarak bulunan"**.
- Zamanlama: Otel renovasyon talebi sezon dışında artar; Eylül–Mart arası bütçe ağırlığı önerilir, ahşap/decking kampanyaları Ocak–Nisan.
- Teklif: İlk 30–50 dönüşüme kadar "Dönüşümleri en üst düzeye çıkar" (hedef EBM'siz), sonra hedef EBM veya offline dönüşüm verisiyle değere göre.
- Reklam metinleri yalnızca doğrulanabilir iddialar içermeli (ör. "Tasarım, üretim ve uygulama tek ekipte", "Numune oda ile onay"); doğrulanmamış rakam kullanılmamalı.

## İlk 30 gün kontrol listesi
- [ ] Haftalık arama terimi raporu → negatif liste
- [ ] Lead kalitesi: her lead'e "nitelikli / değil" etiketi (Netlify CSV'ye kolon)
- [ ] Açılış sayfası başına dönüşüm oranı; en düşük 2 sayfada başlık/form konumu testi
- [ ] Meta: yalnızca yeniden pazarlama (site ziyaretçileri, 30 gün) + lead form yerine siteye yönlendirme
