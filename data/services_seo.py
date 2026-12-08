# -*- coding: utf-8 -*-
"""Hizmet veri tabanı ve anahtar kelime kümeleri.

CLUSTERS: Briefteki tüm hizmet ifadeleri → tek bir kanonik hizmet sayfasına bağlanır (aynı niyet bölünmez).
LOC_SERVICES: Lokasyon sayfası üretilebilen kanonik hizmetler ve hangi alan tiplerinde anlamlı oldukları.
Lokasyona bağlı metin blokları; iklim, tesis tipi, sezon ve koruma durumuna göre seçilir."""

# ---------------------------------------------------------------- 1. ANAHTAR KELİME KÜMELERİ
# ifade → (kanonik sayfa, kategori)
CLUSTERS = {
    # Otel
    "Otel renovasyonu": ("otel-renovasyonu", "hospitality"), "Otel tadilatı": ("otel-renovasyonu", "hospitality"),
    "Resort renovasyonu": ("otel-renovasyonu", "hospitality"), "Tatil köyü renovasyonu": ("otel-renovasyonu", "hospitality"),
    "Anahtar teslim otel yenileme": ("anahtar-teslim-otel-renovasyonu", "hospitality"),
    "Otel restorasyonu": ("otel-restorasyonu", "hospitality"),
    "Otel mimari proje": ("mimari-proje", "architecture"),
    "Otel iç mimarlık": ("otel-ic-mimari", "hospitality"), "Otel dekorasyonu": ("otel-ic-mimari", "hospitality"),
    "Butik otel tasarımı": ("otel-ic-mimari", "hospitality"), "Otel SPA renovasyonu": ("otel-ic-mimari", "hospitality"),
    "Otel oda renovasyonu": ("otel-oda-renovasyonu", "hospitality"), "Otel banyo renovasyonu": ("otel-banyo-renovasyonu", "hospitality"),
    "Otel lobi renovasyonu": ("otel-lobi-tasarimi", "hospitality"), "Otel restoran renovasyonu": ("restoran-renovasyonu", "architecture"),
    "Otel cephe renovasyonu": ("otel-cephe-renovasyonu", "hospitality"),
    # Mobilya ve ahşap
    "Otel mobilyaları": ("otel-mobilyalari", "furniture"), "Otel mobilyası üretimi": ("otel-mobilyalari", "furniture"),
    "Otel oda mobilyaları": ("otel-sabit-mobilyalari", "furniture"), "Otel sabit mobilyaları": ("otel-sabit-mobilyalari", "furniture"),
    "Özel ölçü mobilya": ("ozel-olcu-mobilya", "furniture"), "Ahşap mobilya üretimi": ("ozel-olcu-mobilya", "furniture"),
    "Iroko decking": ("iroko-decking", "timber"), "Iroko uygulama": ("iroko-decking", "timber"), "Ahşap decking": ("iroko-decking", "timber"),
    "Ahşap teras uygulaması": ("iroko-decking", "timber"), "Dış mekân ahşap uygulamaları": ("iroko-decking", "timber"),
    "Iroko kereste tedariki": ("malzeme-tedariki", "timber"),
    "Havuz kenarı decking": ("havuz-kenari-decking", "timber"),
    "Ahşap pergola": ("ahsap-pergola", "timber"), "Ahşap veranda": ("ahsap-pergola", "timber"),
    "Ahşap cephe kaplama": ("ahsap-cephe-kaplama", "timber"), "Marina decking": ("marina-decking", "timber"),
    "Ahşap bakım ve yenileme": ("ahsap-bakim-ve-yenileme", "timber"),
    # Mimari ve ticari
    "Mimarlık hizmetleri": ("mimari-proje", "architecture"), "Mimari proje": ("mimari-proje", "architecture"),
    "İç mimarlık": ("ic-mimarlik", "architecture"), "Anahtar teslim inşaat": ("anahtar-teslim-projeler", "architecture"),
    "Ticari mekân tasarımı": ("ticari-mekan-tasarimi", "architecture"), "Mağaza dekorasyonu": ("ticari-mekan-tasarimi", "architecture"),
    "Ticari yapı renovasyonu": ("ticari-mekan-tasarimi", "architecture"),
    "Restoran renovasyonu": ("restoran-renovasyonu", "architecture"), "Kafe dekorasyonu": ("restoran-renovasyonu", "architecture"),
    "Villa renovasyonu": ("villa-renovasyonu", "architecture"), "Ofis renovasyonu": ("ofis-renovasyonu", "architecture"),
    "Peyzaj tasarımı": ("otel-dis-mekan-tasarimi", "hospitality"),
}

CATEGORY_LABEL = {"hospitality": "Otel ve hospitality", "timber": "Ahşap uygulamaları", "furniture": "Mobilya ve özel üretim", "architecture": "Mimari ve ticari projeler"}

# ---------------------------------------------------------------- 2. LOKASYON SAYFASI ÜRETİLEN HİZMETLER
# types: hangi alan tiplerinde; need_flags: en az biri gerekli (boşsa koşulsuz)
LOC_SERVICES = {
    "otel-renovasyonu": dict(cat="hospitality", label="Otel Renovasyonu", h1="Otel Renovasyonu ve Anahtar Teslim Yenileme",
        types={"resort", "boutique", "city_business", "city_heritage", "thermal", "ski", "nature", "island"}, need_flags=set(),
        title="{loc} Otel Renovasyonu ve Anahtar Teslim Yenileme | KADRAN",
        desc="{locdaki} oteller ve {tesis} için mimari tasarım, özel mobilya üretimi, ahşap uygulamaları ve anahtar teslim renovasyon çözümleri.",
        scope=["Keşif, rölöve ve mevcut durum analizi", "Oda, banyo ve ortak alan renovasyonu", "Özel üretim sabit ve hareketli mobilya", "Dış mekân, havuz çevresi ve ahşap uygulamalar", "Malzeme tedariki ve saha lojistiği", "Etaplı iş programı ve teslim"],
        cost=["Oda sayısı ve kapsamın derinliği (yüzey yenileme mi, tesisat dahil mi)", "Kalite segmenti ve malzeme sınıfı", "Özel üretim mobilya adedi ve model çeşitliliği", "Otelin açık kalıp kalmayacağı ve etaplama", "Teslim tarihine kalan süre"]),
    "otel-restorasyonu": dict(cat="hospitality", label="Otel Restorasyonu", h1="Tarihi Yapılarda Otel Restorasyonu",
        types={"city_heritage", "cave", "boutique", "island", "bosphorus"}, need_flags={"heritage"},
        title="{loc} Otel Restorasyonu | Tarihi Yapı ve Koruma Alanı — KADRAN",
        desc="{locda} tarihi ve tescilli yapılarda otel restorasyonu ve yeniden kullanım: rölöve, kurul süreci koordinasyonu ve uzman ekiplerle uygulama.",
        scope=["Mevcut durum tespiti ve rölöve koordinasyonu", "Restorasyon projesi ve kurul sürecine teknik destek", "Onaylı projeye uygun uygulama", "Otel kullanımına uygun iç mekân ve özel mobilya", "Görünür ve sökülebilir tesisat çözümleri"],
        cost=["Yapının tescil durumu ve koruma grubu", "Rölöve ve malzeme analizlerinin kapsamı", "Özgün malzemeye uygun işçilik gereksinimi", "Kurul sürecine bağlı takvim belirsizliği", "Yeni kullanımın gerektirdiği tesisat ve yangın önlemleri"]),
    "otel-ic-mimari": dict(cat="hospitality", label="Otel İç Mimarisi", h1="Otel İç Mimarisi ve Renovasyon",
        types={"city_business", "city_heritage", "bosphorus", "boutique", "thermal", "cave", "ski"}, need_flags=set(),
        title="{loc} Otel İç Mimarisi ve Dekorasyonu | KADRAN",
        desc="{locda} otel odaları, lobi, restoran ve ortak alanlar için iç mimari tasarım, FF&E seçimi, özel üretim mobilya ve uygulama.",
        scope=["Konsept ve oda tipi tasarımı", "Lobi, resepsiyon ve restoran tasarımı", "FF&E listeleri ve teknik şartname", "Sabit mobilya ve duvar panelleri", "Numune oda ve uygulama"],
        cost=["Tasarım kapsamı (konsept, uygulama projesi, şartname)", "Marka standartlarına uyum gereksinimi", "Özel üretim kalemlerinin oranı", "Kaplama ve aydınlatma seçimleri", "Uygulamanın gece veya etaplı yapılma ihtiyacı"]),
    "otel-mobilyalari": dict(cat="furniture", label="Otel Mobilyaları", h1="Otel Mobilyası Üretimi ve Tedariki",
        types={"resort", "boutique", "city_business", "thermal", "ski", "cave"}, need_flags=set(),
        title="{loc} Otel Mobilyası Üretimi ve FF&E Tedariki | KADRAN",
        desc="{locdaki} oteller için özel üretim oda, lobi, restoran ve dış mekân mobilyaları: numune onayı, seri üretim, sevkiyat ve montaj.",
        scope=["FF&E listesi analizi ve üretim çizimleri", "Numune üretimi ve onay", "Oda mobilyaları ve sabit mobilya", "Lobi, restoran ve dış mekân mobilyası", "Sevkiyat, montaj ve teslim"],
        cost=["Oda tipi ve adet", "Malzeme ve kaplama seçimleri", "Model sayısı ve özel detaylar", "Sevkiyat mesafesi ve saha erişimi", "Montajın etaplı yapılması"]),
    "iroko-decking": dict(cat="timber", label="Iroko Decking", h1="Iroko Decking ve Ahşap Teras Uygulaması",
        types={"resort", "boutique", "nature", "island", "bosphorus", "city_residential", "thermal"}, need_flags=set(),
        title="{loc} Iroko Decking ve Ahşap Deck Uygulaması | KADRAN",
        desc="{locda} otel havuzu, teras ve iskele alanları için iroko decking: kereste tedariki, alt konstrüksiyon, montaj ve bakım.",
        scope=["Alan keşfi ve metraj", "Iroko kereste seçimi ve tedariki", "Alt konstrüksiyon ve drenaj detayları", "Gizli klips veya paslanmaz vidalı montaj", "Yağlama ve bakım planı"],
        cost=["Uygulama alanı ve tahta kalınlığı", "Alt konstrüksiyon tipi", "Montaj yöntemi (gizli klips / vida)", "Kesim ve fireyi artıran köşe, basamak ve havuz detayları", "Sahaya malzeme erişimi"]),
    "ahsap-pergola": dict(cat="timber", label="Ahşap Pergola", h1="Ahşap Pergola ve Veranda",
        types={"resort", "boutique", "nature", "island", "city_residential", "bosphorus"}, need_flags=set(),
        title="{loc} Ahşap Pergola ve Veranda Uygulaması | KADRAN",
        desc="{locda} otel, restoran ve villa terasları için rüzgâr ve güneşe göre tasarlanmış ahşap pergola ve veranda: tasarım, üretim ve montaj.",
        scope=["Güneş ve rüzgâr analizi", "Pergola tasarımı ve statik koordinasyon", "Masif veya lamine ahşap üretim", "Tente, cam veya çıta örtü seçenekleri", "Montaj ve yüzey koruma"],
        cost=["Pergola alanı ve açıklıklar", "Örtü tipi (çıta, tente, cam)", "Rüzgâr yüküne bağlı kesit ve ankraj", "Aydınlatma ve ısıtıcı entegrasyonu", "İzin gereksinimi"]),
    "ahsap-cephe-kaplama": dict(cat="timber", label="Ahşap Cephe Kaplama", h1="Ahşap Cephe Kaplama",
        types={"ski", "nature", "boutique", "resort"}, need_flags=set(),
        title="{loc} Ahşap Cephe Kaplama | Otel ve Villa Cepheleri — KADRAN",
        desc="{locda} otel, bungalov ve villa cepheleri için havalandırmalı ahşap cephe kaplama: tür seçimi, detay, montaj ve bakım planı.",
        scope=["Cephe tasarımı ve çıta/panel kurgusu", "Tür ve yüzey işlemi seçimi", "Havalandırmalı alt konstrüksiyon", "Pencere, köşe ve parapet detayları", "Montaj ve bakım planı"],
        cost=["Cephe alanı ve yükseklik (iskele)", "Ahşap türü ve yüzey işlemi", "Yangın gereklilikleri", "Detay yoğunluğu", "Bakım beklentisi"]),
    "marina-decking": dict(cat="timber", label="Marina Decking", h1="Marina ve İskele Decking",
        types={"resort", "boutique", "industrial", "city_business"}, need_flags={"marina"},
        title="{loc} Marina ve İskele Decking | Iroko — KADRAN",
        desc="{locdaki} marina, iskele ve deniz platformları için iroko decking: deniz ortamına uygun detay, A4 paslanmaz bağlantı ve etaplı yenileme.",
        scope=["Mevcut iskele zemini tespiti", "Taşıyıcı sisteme uygun decking detayı", "A4 (316) paslanmaz bağlantılar", "Kaymazlık ve yüzey profili", "Kullanım sürerken etaplı yenileme"],
        cost=["İskele uzunluğu ve genişliği", "Taşıyıcı sistemin durumu", "Deniz tarafından erişim ve lojistik", "Etaplama gereksinimi", "Bağlantı elemanı sınıfı"]),
    "villa-renovasyonu": dict(cat="architecture", label="Villa Renovasyonu", h1="Villa Renovasyonu ve Dış Mekân Yenileme",
        types={"boutique", "bosphorus", "city_residential", "nature"}, need_flags={"villa"},
        title="{loc} Villa Renovasyonu | İç ve Dış Mekân — KADRAN",
        desc="{locda} lüks villa renovasyonu: mimari ve iç mimari yenileme, özel mobilya, havuz çevresi decking, pergola ve anahtar teslim uygulama.",
        scope=["Mevcut durum ve tesisat tespiti", "Mimari ve iç mimari yenileme", "Mutfak, banyo ve özel mobilya", "Havuz çevresi, decking ve pergola", "Anahtar teslim uygulama"],
        cost=["Villa büyüklüğü ve kapsam", "Tesisat yenileme ihtiyacı", "Özel üretim oranı", "Dış mekân işleri", "Sahaya erişim ve şantiye kısıtları"]),
    "restoran-renovasyonu": dict(cat="architecture", label="Restoran Renovasyonu", h1="Restoran ve Kafe Renovasyonu",
        types={"city_business", "city_heritage", "city_residential", "bosphorus", "boutique"}, need_flags=set(),
        title="{loc} Restoran ve Kafe Renovasyonu | KADRAN",
        desc="{locda} restoran, kafe ve beach club'lar için kısa kapanışlı renovasyon: mekân kurgusu, özel üretim mobilya, teras ve pergola.",
        scope=["Mekân kurgusu ve masa planı", "Bar ve servis alanları", "Özel üretim masa, banket ve bar tezgâhı", "Akustik ve aydınlatma", "Teras ve pergola"],
        cost=["Mekân büyüklüğü", "Tesisat ve mutfak altyapısı değişikliği", "Özel üretim mobilya oranı", "Kapanış süresi kısıtı", "Ruhsat gerektiren değişiklikler"]),
    "ofis-renovasyonu": dict(cat="architecture", label="Ofis Renovasyonu", h1="Ofis Renovasyonu ve Kurumsal İç Mimari",
        types={"city_business", "industrial"}, need_flags=set(),
        title="{loc} Ofis Renovasyonu ve Kurumsal İç Mimari | KADRAN",
        desc="{locda} ofis renovasyonu: çalışma ve toplantı alanları, akustik, aydınlatma, özel mobilya ve operasyonu durdurmadan etaplı uygulama.",
        scope=["İhtiyaç analizi ve yerleşim planı", "Çalışma, toplantı ve sosyal alanlar", "Akustik, aydınlatma ve teknik altyapı koordinasyonu", "Özel üretim mobilya", "Etaplı veya hafta sonu uygulama"],
        cost=["Ofis alanı ve çalışan sayısı", "Teknik altyapı değişiklikleri", "Bina yönetiminin çalışma saatleri kuralları", "Mobilya ve akustik çözümler", "Taşınma takvimi"]),
}

# ---------------------------------------------------------------- 3. LOKASYONA BAĞLI BLOKLAR
TESIS = {"resort": "resort tesisleri", "boutique": "butik oteller", "city_business": "iş otelleri ve ticari yapılar", "city_heritage": "tarihi binalardaki oteller",
         "bosphorus": "Boğaz kıyısındaki yapılar", "city_residential": "ticari mekânlar ve konutlar", "industrial": "kurumsal ve ticari yapılar",
         "thermal": "termal oteller", "ski": "dağ ve kayak otelleri", "nature": "bungalov ve butik tesisler", "cave": "mağara otelleri", "island": "ada otelleri"}

CUSTOMERS = {
    "resort": ["Resort ve tatil köyü sahipleri", "Otel genel müdürleri ve teknik müdürler", "Satın alma müdürleri", "Turizm yatırımcıları ve otel zincirleri"],
    "boutique": ["Butik otel sahipleri", "Villa sahipleri ve yatırımcılar", "Beach club ve restoran işletmecileri", "Gayrimenkul geliştiricileri"],
    "city_business": ["İş otelleri ve zincir otel yönetimleri", "Ofis kullanıcısı şirketler ve tesis yöneticileri", "Restoran zincirleri", "Kurumsal yatırımcılar"],
    "city_heritage": ["Tarihi binada otel işleten yatırımcılar", "Butik otel sahipleri", "Restoran ve ticari mekân işletmecileri", "Gayrimenkul geliştiricileri"],
    "bosphorus": ["Lüks otel ve restoran işletmecileri", "Yalı ve villa sahipleri", "Kurumsal ofis kullanıcıları", "Yatırımcılar"],
    "city_residential": ["Restoran ve kafe işletmecileri", "Mağaza ve perakende yöneticileri", "Villa ve site sakinleri", "Küçük ve orta ölçekli şirketler"],
    "industrial": ["Sanayi ve lojistik şirketleri", "Tesis ve ofis yöneticileri", "Marina ve tersane işletmeleri", "İş otelleri"],
    "thermal": ["Termal otel sahipleri", "Otel genel müdürleri", "Sağlık turizmi yatırımcıları", "Satın alma müdürleri"],
    "ski": ["Kayak oteli sahipleri ve işletmecileri", "Dağ evi ve bungalov yatırımcıları", "Teknik müdürler", "Satın alma sorumluları"],
    "nature": ["Bungalov ve butik otel işletmecileri", "Doğa turizmi yatırımcıları", "Villa sahipleri", "Restoran işletmecileri"],
    "cave": ["Mağara otel sahipleri", "Butik otel yatırımcıları", "Restorasyon projesi yürüten işverenler", "Otel yöneticileri"],
    "island": ["Ada otelleri ve pansiyon sahipleri", "Butik otel yatırımcıları", "Villa sahipleri", "Restoran işletmecileri"],
}

NEEDS = {
    "resort": "Büyük ve çok bloklu tesislerde renovasyon; oda bloklarının sırayla yenilenmesi, ana restoran ve bar alanları, havuz çevresi ile plaj tesisleri üzerinden planlanır. Yoğun kullanım nedeniyle mobilyada aşınma, dış mekân ahşabında renk kaybı ve ıslak hacimlerde tesisat yaşlanması en sık karşılaşılan ihtiyaçlardır.",
    "boutique": "Butik tesislerde oda sayısı görece azdır ancak oda başına beklenti yüksektir. Yatırımın değeri; özel üretim mobilya, doğal malzemeler, karakterli iç mekânlar ve güçlü bir dış mekân kurgusuyla üretilir. Küçük ölçekli şantiyeler, dar erişim yolları ve komşu yapılara yakınlık uygulamayı etkiler.",
    "city_business": "Şehir otelleri ve ticari yapılar yıl boyu açık çalışır; renovasyon kat bazlı etaplama, gece çalışması ve kesintisiz operasyon üzerinden planlanır. Toplantı alanları, lobi ve restoran gibi gelir üreten alanlarda kapanış süresi en aza indirilmelidir.",
    "city_heritage": "Tarihi binalarda; kalın taşıyıcı duvarlar, sınırlı tesisat güzergâhları ve koruma mevzuatı iç mekân ve cephe kararlarını belirler. Islak hacim, yangın güvenliği ve mekanik sistemlerin özgün dokuya zarar vermeden yerleştirilmesi ana teknik başlıklardır.",
    "bosphorus": "Boğaz kıyısındaki yapılarda yapılaşma ve cephe müdahaleleri Boğaziçi Kanunu ve koruma kurallarına tabidir. Nem, deniz etkisi ve yüksek kullanıcı beklentisi malzeme ve detay seçimini doğrudan etkiler.",
    "city_residential": "Yoğun ticari akslarda restoran, kafe ve perakende mekânları sık yenilenir; kapanış süresi kısa tutulmalı, belediye ve bina yönetimi kuralları baştan kontrol edilmelidir. Villa ve site yapılarında ise iç ve dış mekân birlikte ele alınır.",
    "industrial": "Sanayi ve lojistik ağırlıklı bölgelerde ofis, sosyal alan ve misafirhane yenilemeleri, iş güvenliği kuralları ve süren üretim faaliyetiyle uyumlu planlanır.",
    "thermal": "Termal tesislerde yüksek nem, kükürtlü ve mineralli su ile sıcak buhar; malzeme, bağlantı elemanı ve havalandırma seçimini belirleyen başlıca etkenlerdir. Islak hacim ve havuz çevresi detayları korozyona ve neme karşı ayrıca tasarlanmalıdır.",
    "ski": "Kayak otellerinde yoğun dönem kıştır; renovasyon yaz aylarına sığdırılmalıdır. Kar yükü, don-çözülme döngüsü, kayak ekipmanı trafiği ve ıslak zeminler; zemin kaplaması, giriş ve depo alanları ile cephe detaylarında dayanım gerektirir.",
    "nature": "Doğa odaklı bölgelerde bungalov, ahşap yapı ve butik tesisler yaygındır. Yağış, nem ve orman ortamı ahşabın detayını ve bakımını belirler; koruma statüsündeki alanlarda yapılaşma kuralları sıkıdır.",
    "cave": "Kaya oyma ve taş yapılarda nem, havalandırma ve özgün yüzeylerin korunması temel konudur. Tesisat ve mobilya, kayaya minimum müdahale ilkesiyle; görünür, sökülebilir ve yerinde ölçüye göre üretilen çözümlerle uygulanır.",
    "island": "Adalarda tüm malzeme ve ekip feribotla taşınır; lojistik planı, paket boyutları ve feribot takvimi iş programının parçasıdır. Tarihi yerleşimlerde koruma kuralları da malzeme ve cephe seçimini sınırlar.",
}

def climate_key(area, il_slug):
    from data.areas import WINDY
    t = area["type"] if area else None
    sea = (area or {}).get("sea")
    if t == "ski": return "mountain"
    if il_slug in ("trabzon", "rize"): return "blacksea"
    if il_slug in ("sakarya", "bolu", "kocaeli"): return "forest"
    if il_slug in ("nevsehir", "ankara", "kayseri", "erzurum"): return "continental"
    if il_slug == "istanbul": return "marmara"
    if area and area["slug"] in WINDY: return "windy"
    if sea == "Akdeniz" or il_slug == "antalya": return "med"
    return "aegean"

CLIMATE_TEXT = {
    "med": "Uzun ve sıcak yaz, yüksek UV ve kıyıda tuzlu hava; dış mekânda renk kaybı, yüzey kuruması ve metal aksamda korozyon riskini artırır.",
    "aegean": "Sıcak ve kuru yaz, ılık ve yağışlı kış; kıyıya yakın alanlarda tuz etkisi, iç kesimlerde ise yaz-kış sıcaklık farkı malzeme davranışını etkiler.",
    "windy": "Kuvvetli ve sürekli rüzgâr, tuzlu hava ve yoğun güneş; dış mekân yapılarında ankraj, örtü ve bağlantı detaylarını, cephede sızdırmazlığı belirleyici hale getirir.",
    "marmara": "Nemli ve ılıman iklim, yağışlı kış ve kıyıda deniz etkisi; cephe, doğrama ve dış mekân ahşabında nem yönetimi önemlidir.",
    "blacksea": "Yıl boyu yağış ve yüksek nem; ahşapta havalandırma, su yönetimi ve mantar/küf riskine karşı detay ve bakım öne çıkar.",
    "forest": "Göl ve orman çevresinde yüksek nem, yağışlı kış ve zaman zaman kar; ahşap yapılarda alt havalandırma ve yüzey koruması önemlidir.",
    "continental": "Soğuk kış, don-çözülme döngüsü ve kuru yaz; dış mekân malzemelerinde dona dayanım, harç ve sıva işlerinde mevsim kısıtı vardır.",
    "mountain": "Ağır kar yükü, uzun don dönemi ve yüksek irtifada UV; cephe, çatı birleşimleri ve dış mekân malzemelerinde dona ve neme dayanım şarttır.",
}

MATERIALS = {
    "timber": {
        "med": "Iroko gibi doğal dayanımı yüksek sert ağaçlar, A4 (316) paslanmaz bağlantılar ve UV dayanımlı yağlar önerilir. Güneşe açık decklerde yılda en az bir, yoğun kullanımda iki kez bakım yağı planlanmalıdır.",
        "aegean": "Sert ağaç decking, havalandırmalı alt konstrüksiyon ve paslanmaz bağlantılar önerilir; kıyıya yakın uygulamalarda A4 sınıfı tercih edilmelidir.",
        "windy": "Pergola ve gölgelendirmelerde statik hesaba dayalı kesit ve ankraj, rüzgârda titreşmeyen çıta aralıkları, decklerde ise gizli klips yerine gerektiğinde vidalı sabitleme değerlendirilmelidir. Tüm bağlantılarda A4 paslanmaz kullanılmalıdır.",
        "marmara": "Nem yönetimi için havalandırmalı detaylar, uç kesitlerin mühürlenmesi ve suyu tutmayan birleşimler önemlidir; kıyı uygulamalarında paslanmaz bağlantı kullanılmalıdır.",
        "blacksea": "Yüksek nemde boyutsal kararlılığı iyi türler, bol havalandırmalı alt konstrüksiyon, eğimli üst yüzeyler ve mantara karşı koruyucu yüzey işlemleri önerilir.",
        "forest": "Orman ortamında yaprak ve nem birikimini önleyen derzler, yerden yükseltilmiş alt konstrüksiyon ve düzenli temizlik planı önerilir.",
        "continental": "Donma-çözülme döngüsüne dayanıklı detaylar, yerle temastan kaçınan alt konstrüksiyon ve kış öncesi yüzey bakımı önerilir.",
        "mountain": "Kar yüküne göre hesaplanmış kesitler, kar ve buz birikimini azaltan detaylar ve kış öncesi koruyucu bakım önerilir.",
    },
    "hospitality": {
        "med": "Dış cephe ve balkonlarda UV dayanımlı boya ve kaplamalar, iç mekânda klimalı ortam ile dış sıcaklık arasında çalışmayan kararlı malzemeler, ıslak hacimlerde kireçlenmeye dayanıklı armatürler tercih edilmelidir.",
        "aegean": "Doğal taş, açık tonlu yüzeyler ve gölgelendirme ile ısıl konfor desteklenmeli; ıslak hacimlerde su verimli armatürler değerlendirilmelidir.",
        "windy": "Doğrama ve cephede hava ve su sızdırmazlığı, dış mekân mobilyasında ağırlık ve sabitleme, tekstillerde rüzgâra dayanıklı çözümler öne çıkar.",
        "marmara": "Nem kontrolü için havalandırma, neme dayanıklı mobilya gövdeleri ve kıyıya yakın yapılarda korozyona dayanıklı metal aksam önerilir.",
        "blacksea": "Nem ve yoğuşmaya karşı havalandırma, ıslak hacimlerde güçlü egzoz ve neme dayanıklı gövde malzemeleri önerilir.",
        "forest": "Nemli ortama uygun mobilya ve kaplamalar, ısıtma sistemiyle uyumlu ahşap seçimleri ve kış kullanımına uygun giriş alanları önerilir.",
        "continental": "Isı yalıtımı, kaliteli doğrama ve ısıtma sistemiyle uyumlu malzemeler; ahşap mobilyada kuru kış havasına uygun nem dengesi önerilir.",
        "mountain": "Kayak ekipmanına ve ıslak zemine dayanıklı kaplamalar, güçlü ısı yalıtımı ve yoğun ısıtma altında çatlamayan ahşap ürünler önerilir.",
    },
}
MATERIALS["furniture"] = {k: v + " Mobilya gövdesinde neme uygun levha, masif çerçeve ve ağır kullanıma uygun donanım kullanılmalıdır." for k, v in MATERIALS["hospitality"].items()}
MATERIALS["architecture"] = MATERIALS["hospitality"]

SEASON = {
    "yaz": "Bölgedeki tesislerin yoğun dönemi yazdır. Kapanış gerektiren işlerin sonbahar ve kış aylarına, dış mekân yağlama ve son kat işlerinin ise havanın ısındığı ilkbahara planlanması önerilir; uzun tedarik süreli kalemlerin siparişi sezon kapanmadan verilmelidir.",
    "kis": "Bölgedeki tesislerin yoğun dönemi kıştır. Renovasyonun yaz ve sonbahar aylarına sığdırılması, malzemenin kar ve yol kısıtları başlamadan sahaya taşınması önerilir.",
    "yil": "Tesisler yıl boyu açık çalıştığından renovasyon kat veya alan bazlı etaplama, gürültülü işler için saat planlaması ve gece çalışmasıyla yürütülür. Talebin görece düştüğü dönemler kapanış gerektiren işler için seçilmelidir.",
}

FLAG_NOTES = {
    "heritage": "Bölgedeki bazı yapılar tescilli veya kentsel/arkeolojik sit alanı içindedir; bu yapılarda cephe ve iç mekân müdahaleleri ilgili koruma bölge kurulu onayına tabi olabilir.",
    "protected": "Bölge doğal sit veya özel çevre koruma kapsamındaki alanlar içerir; yapılaşma, dış mekân uygulamaları ve malzeme seçimi ilgili idarenin kurallarıyla sınırlanabilir.",
    "bosphorus": "Boğaz öngörünüm ve geri görünüm bölgelerinde 2960 sayılı Boğaziçi Kanunu hükümleri uygulanır; dış görünümü etkileyen işler öncesinde izin süreci netleştirilmelidir.",
    "marina": "Bölgedeki marina ve iskeleler, deniz ortamına uygun ahşap ve bağlantı detayları gerektiren uygulama alanları sunar.",
    "island": "Malzeme ve ekip ulaşımı feribot takvimine bağlıdır; paket boyutları ve depolama alanı önceden planlanmalıdır.",
    "golf": "Golf ve geniş peyzajlı resortlarda dış mekân işleri, peyzaj ve sulama sistemleriyle koordineli planlanmalıdır.",
    "thermal": "Termal kaynaklı tesislerde mineralli su ve buhara dayanıklı malzeme ve bağlantı elemanları kullanılmalıdır.",
    "airport": "Havalimanına yakınlık malzeme ve ekip lojistiğini kolaylaştırır; aynı zamanda yıl boyu misafir trafiği, etaplı çalışmayı gerektirir.",
    "cruise": "Kurvaziyer trafiği olan bölgelerde ticari mekânlarda yoğun dönemler gemi takvimine bağlıdır; kapanış gerektiren işler buna göre planlanmalıdır.",
    "villa": "Bölgede yaygın villa yapıları, iç ve dış mekânın birlikte yenilendiği projelere uygun bir yapı stoku oluşturur.",
}

EXAMPLES = {  # tipik uygulama örnekleri (KADRAN referansı değildir)
    ("hospitality", "resort"): ["Oda bloklarının kat bazlı yenilenmesi", "Ana restoran ve havuz bar renovasyonu", "Havuz çevresi deck ve pergola yenilemesi", "Animasyon ve ortak alanların güncellenmesi"],
    ("hospitality", "boutique"): ["Az sayıda odanın tamamen özel üretimle yenilenmesi", "Lobi-bar-restoran bütünleşik yeniden tasarımı", "Teras ve havuz alanının yeniden kurgulanması", "Taş yapıda ıslak hacim eklenmesi"],
    ("hospitality", "city_business"): ["Kat bazlı oda yenilemesi", "Lobi ve toplantı salonlarının gece çalışmalı yenilenmesi", "Restoran ve kahvaltı salonu dönüşümü", "Marka standardına uyum renovasyonu"],
    ("hospitality", "city_heritage"): ["Tarihi binada otel dönüşümü", "Özgün doku korunarak banyo ekleme", "Cephe ve doğrama restorasyonu", "Dar kat planlarına özel mobilya"],
    ("hospitality", "bosphorus"): ["Kıyı restoranı ve teras yenilemesi", "Tarihi yapıda iç mekân yenilemesi", "Lüks suit renovasyonu", "Kıyı iskelesi ve deck yenilemesi"],
    ("hospitality", "thermal"): ["Termal havuz çevresi ve SPA yenilemesi", "Islak hacimlerin korozyona dayanıklı malzemeyle yenilenmesi", "Oda yenilemesi", "Havalandırma ve nem kontrolü iyileştirmesi"],
    ("hospitality", "ski"): ["Kayak odası ve ekipman depolarının yenilenmesi", "Lobi ve şömineli ortak alan tasarımı", "Oda yenilemesi", "Ahşap cephe ve giriş saçakları"],
    ("hospitality", "nature"): ["Bungalov iç mekân yenilemesi", "Ahşap teras ve deck uygulamaları", "Restoran ve ortak alan yenilemesi", "Ahşap cephe bakımı ve yenilemesi"],
    ("hospitality", "cave"): ["Mağara süitlerinde iç mekân yenilemesi", "Kayaya minimum müdahaleli banyo çözümleri", "Yerinde ölçüye göre ahşap mobilya", "Teras ve avlu düzenlemesi"],
    ("hospitality", "island"): ["Taş evden butik otel dönüşümü", "Avlu ve teras düzenlemesi", "Ön üretimli mobilya ile hızlı montaj", "Restoran yenilemesi"],
    ("timber", None): ["Havuz çevresi iroko decking", "Teras ve yürüyüş yolu deck uygulaması", "Pergola ve gölgelendirme", "Mevcut deck bakım ve yenilemesi"],
    ("furniture", None): ["Oda tipine göre sabit mobilya seti", "Lobi ve resepsiyon bankosu", "Restoran masa ve bar tezgâhı", "Dış mekân ahşap mobilya"],
    ("architecture", None): ["Restoran ve kafe yeniden tasarımı", "Ofis yerleşim ve iç mimari yenilemesi", "Villa iç ve dış mekân renovasyonu", "Ticari mekân dönüşümü"],
}

PROCESS = ["Ön görüşme ve brif", "Yerinde keşif ve ölçü", "Konsept ve teknik detaylar", "Metraj, bütçe ve teklif", "Üretim ve malzeme tedariki", "Uygulama, kalite kontrol ve teslim"]
