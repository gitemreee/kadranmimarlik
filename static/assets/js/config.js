/* KADRAN — ölçüm ve iletişim ayarları
   Gerçek kimlikleri aldığınızda yalnızca bu dosyayı güncelleyin.
   Boş bırakılan değerler için ilgili script hiç yüklenmez (sahte kimlik kullanılmaz). */
window.KADRAN_CONFIG = {
  GTM_ID: "",            // ör. "GTM-XXXXXXX"  — GA4, Google Ads ve Meta etiketleri GTM içinden yönetilir
  GA4_ID: "",            // GTM kullanılmıyorsa doğrudan GA4: "G-XXXXXXXXXX"
  META_PIXEL_ID: "",     // ör. "123456789012345"
  PHONE: "+90 553 543 53 42", // boşsa telefon butonları gizlenir
  WHATSAPP: "905535435342",   // ülke kodu ile, + ve boşluksuz
  EMAIL: "info@kadranmimarlik.com",
  QUALIFIED_LEAD: { minRooms: 20, budgets: ["5-15m", "15-50m", "50m+"] } // nitelikli lead eşiği
};
