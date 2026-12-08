# -*- coding: utf-8 -*-
"""Lokasyon sayfaları — yalnızca bölgeye özgü, özgün içeriği olan eşleşmeler.
KADRAN'ın bu bölgelerde ofisi yoktur; sayfalar bunu açıkça belirtir."""

OFFICE_NOTE = ("<div class=\"note\"><strong>Not:</strong> KADRAN'ın bu bölgede şubesi veya ofisi bulunmamaktadır. "
               "Projeleri İstanbul merkezli ekibimiz, projeye özel kurulan saha organizasyonu ve proje yöneticimiz aracılığıyla yerinde yürütüyoruz.</div>")

L = []
def add(**k): L.append(k)

add(slug="antalya/otel-renovasyonu", city="Antalya", service="otel-renovasyonu", name="Antalya Otel Renovasyonu", img="resort",
    title="Antalya Otel Renovasyonu | Lara, Kundu, Belek, Side, Kemer — KADRAN",
    desc="Antalya, Lara, Kundu, Belek, Side, Manavgat, Alanya ve Kemer'deki oteller ve resortlar için sezon öncesi renovasyon, otel mobilyası ve iroko decking uygulamaları.",
    h1="Antalya Otel Renovasyonu",
    lead="Antalya; Lara ve Kundu'nun büyük kapasiteli otellerinden Belek'in golf ve aile resortlarına, Side, Manavgat, Alanya ve Kemer'in farklı ölçekteki tesislerine kadar Türkiye'nin en yoğun konaklama bölgesidir. Bu çeşitlilik, renovasyon planlamasını tesis tipine göre farklılaştırmayı gerektirir.",
    sections=[
        ("Bölgenin turizm yapısı ve renovasyon ihtiyaçları",
         "<p>Bölgede çok sayıda büyük ölçekli, çok bloklu ve her şey dahil konseptli tesis bulunur. Bu tesislerde renovasyon genellikle oda bloklarının etaplı yenilenmesi, ana restoran ve bar alanları, havuz çevresi ve plaj tesisleri olarak ele alınır. Yoğun kullanım nedeniyle oda mobilyalarında ve dış mekân ahşabında aşınma hızlıdır; dayanım ve bakım kolaylığı malzeme seçiminin ana ölçütüdür.</p>"),
        ("İklim ve malzeme koşulları",
         "<ul><li>Uzun ve sıcak yaz, yüksek UV: dış mekân ahşabında renk kaybı ve yüzey kuruması; düzenli yağlama planı gerekir.</li>"
         "<li>Kıyıya yakın tesislerde tuzlu hava: paslanmaz A4 bağlantı elemanları ve korozyona dayanıklı metal aksam.</li>"
         "<li>Kışın yoğun yağış dönemleri: dış mekân işlerinde hava tahminine göre esnek iş programı.</li></ul>"),
        ("Sezon öncesi çalışma planlaması",
         "<p>Antalya'da tesislerin önemli bir kısmı kış aylarında kapanır veya düşük dolulukla çalışır. Renovasyonun bu pencereye sığması için keşif ve tasarımın sonbahar başında, uzun tedarik süreli kalemlerin (özel mobilya, ithal malzeme) siparişinin ise mümkün olan en erken tarihte verilmesi önerilir. Açılış tarihinden geriye doğru hazırlanan iş programı, kritik kalemleri baştan görünür kılar.</p>"),
        ("Teknik uygulama notları",
         "<p>Çok bloklu tesislerde blok bazlı ekip organizasyonu, malzeme depolama alanı ve tesis içi lojistik güzergâhı baştan planlanmalıdır. Havuz çevresi ve plaj decking işleri, havuz bakım ve dolum takvimiyle birlikte programlanır.</p>"),
    ],
    services=["otel-renovasyonu", "otel-oda-renovasyonu", "otel-mobilyalari", "havuz-kenari-decking", "ahsap-pergola", "otel-dis-mekan-tasarimi"],
    faq=[("Antalya'da hangi bölgelerde çalışıyorsunuz?", "Lara, Kundu, Belek, Side, Manavgat, Alanya ve Kemer başta olmak üzere Antalya genelindeki projeleri değerlendiriyoruz."),
         ("Kış aylarında hangi işler öncelikli olmalı?", "Kapanış gerektiren oda bloğu, ıslak hacim ve ana restoran işleri kapalı dönemde; dış mekân yağlama ve son kat işleri ise havanın ısındığı ilkbaharda planlanmalıdır."),
         ("Büyük otellerde etaplı çalışabilir misiniz?", "Evet; blok ve kat bazlı etaplama ile tesisin açık kalan bölümlerinde operasyonu sürdürmesine imkân veren planlama yapıyoruz.")])

add(slug="bodrum/otel-renovasyonu", city="Bodrum", service="otel-renovasyonu", name="Bodrum Otel Renovasyonu", img="pergola",
    title="Bodrum Otel Renovasyonu | Yalıkavak, Türkbükü, Gündoğan — KADRAN",
    desc="Bodrum, Yalıkavak, Türkbükü ve Gündoğan'daki butik oteller, beach club'lar ve resortlar için renovasyon, ahşap pergola, decking ve özel mobilya.",
    h1="Bodrum Otel Renovasyonu",
    lead="Bodrum yarımadası; butik oteller, üst segment resortlar, beach club'lar ve marina çevresindeki konaklama tesisleriyle karakterize olur. Bölgenin beyaz kübik mimari dokusu ve yüksek misafir beklentisi, renovasyonda tasarım hassasiyetini öne çıkarır.",
    sections=[
        ("Bölgenin turizm yapısı",
         "<p>Yalıkavak, Türkbükü, Gündoğan ve Torba çevresinde oda sayısı görece az, ancak oda başına yatırım değeri yüksek tesisler yoğunlaşır. Bu tesislerde renovasyon; özel üretim mobilya, doğal malzemeler ve güçlü bir dış mekân kurgusu üzerinden değer üretir.</p>"),
        ("Yerel mimari doku ve izinler",
         "<p>Bodrum'da yapılaşma ve cephe görünümüne ilişkin yerel imar koşulları ve bazı bölgelerde koruma statüleri bulunur. Cephe, renk ve kat ilavesi içeren değişikliklerde ilgili belediye ve gerekiyorsa koruma kurulu süreçleri proje başında kontrol edilmelidir.</p>"),
        ("İklim ve malzeme",
         "<ul><li>Güçlü rüzgâr: pergola ve gölgelendirme sistemlerinde statik hesap ve sağlam ankraj</li>"
         "<li>Tuz ve UV: paslanmaz bağlantılar, dış mekân sınıfı kumaşlar ve düzenli ahşap bakımı</li>"
         "<li>Su kısıtı: banyo yenilemelerinde su verimli armatür seçimi</li></ul>"),
        ("Sezon öncesi planlama",
         "<p>Bodrum'da sezon erken açılır ve özel etkinliklerle uzar. Uygulamaların büyük kısmının kış ve erken ilkbaharda tamamlanması gerekir; bölgedeki yoğun inşaat sezonunda ekip ve lojistik kapasitesinin önceden rezerve edilmesi önemlidir.</p>"),
    ],
    services=["otel-renovasyonu", "ahsap-pergola", "iroko-decking", "ozel-olcu-mobilya", "otel-dis-mekan-tasarimi", "villa-renovasyonu"],
    faq=[("Beach club ve restoran projeleri yapıyor musunuz?", "Evet; teras, pergola, bar ve decking ağırlıklı projeleri tasarım ve uygulama olarak üstleniyoruz."),
         ("Bodrum'da ahşap pergola için rüzgâr önemli mi?", "Çok önemlidir; pergola ve örtü sistemleri bölgedeki rüzgâr yükleri dikkate alınarak yetkili mühendisçe hesaplanmalıdır."),
         ("Villa projelerinde de çalışıyor musunuz?", "Evet; bkz. <a href=\"/villa-renovasyonu/\">villa renovasyonu</a>.")])

add(slug="cesme/otel-renovasyonu", city="Çeşme", service="otel-renovasyonu", name="Çeşme ve Alaçatı Otel Renovasyonu", img="room",
    title="Çeşme ve Alaçatı Otel Renovasyonu | Butik Otel Yenileme — KADRAN",
    desc="Çeşme ve Alaçatı'daki butik oteller ve taş evlerden dönüştürülmüş konaklama tesisleri için renovasyon, özel mobilya, avlu ve teras düzenlemeleri.",
    h1="Çeşme ve Alaçatı Otel Renovasyonu",
    lead="Çeşme ve Alaçatı'da konaklama arzının önemli bir kısmı, geleneksel taş yapılardan dönüştürülmüş butik oteller ve sezonluk çalışan tesislerden oluşur. Bu yapılarda renovasyon, yerel dokuyu korurken konfor standardını yükseltmeyi gerektirir.",
    sections=[
        ("Bölgeye özgü ihtiyaçlar",
         "<p>Alaçatı'nın tarihi dokusundaki taş yapılarda kalın duvarlar, nem sorunları ve sınırlı tesisat güzergâhları renovasyonun ana teknik başlıklarıdır. Bazı yapılar ve sokaklar koruma alanı içinde yer alır; bu durumda müdahaleler koruma kurulu kararlarına tabidir. Tescilli yapılar için bkz. <a href=\"/otel-restorasyonu/\">otel restorasyonu</a>.</p>"),
        ("Rüzgâr ve iklim",
         "<p>Bölge kuvvetli ve sürekli rüzgârlarıyla bilinir. Avlu ve teras gölgelendirmelerinde rüzgâr yükü, açık alan mobilyalarında ağırlık ve sabitleme, cephe doğramalarında hava sızdırmazlığı öncelikli konulardır.</p>"),
        ("Sezon planlaması",
         "<p>Tesislerin çoğu sezonluk çalıştığı için renovasyon penceresi kış aylarıdır. Yağışlı dönemde ıslak işlerin kuruma süresi uzayabilir; iş programı buna göre tampon süre içermelidir.</p>"),
        ("Teknik notlar",
         "<p>Taş duvarlarda nefes alan sıva ve boya sistemleri, kapilar nem önlemleri, ıslak hacimlerde yükseltilmiş döşeme çözümleri ve dar sokaklarda malzeme lojistiği (küçük araç, el taşıma) önceden planlanmalıdır.</p>"),
    ],
    services=["otel-renovasyonu", "otel-restorasyonu", "ozel-olcu-mobilya", "ahsap-pergola", "otel-banyo-renovasyonu", "otel-ic-mimari"],
    faq=[("Taş binada banyo eklemek mümkün mü?", "Çoğu durumda mümkündür; döşeme yapısı, atık su güzergâhı ve yapının koruma statüsü keşifte değerlendirilir."),
         ("Alaçatı'da cephe değişikliği yapılabilir mi?", "Koruma alanındaki yapılarda cephe değişiklikleri kurul kararlarına tabidir; uygulama öncesi izin süreci netleştirilmelidir."),
         ("Butik otel mobilyalarını siz mi üretiyorsunuz?", "Evet; özel ölçü ve masif ahşap mobilyaları projeye göre üretiyoruz.")])

add(slug="istanbul/otel-ic-mimari", city="İstanbul", service="otel-ic-mimari", name="İstanbul Otel İç Mimarisi", img="lobby",
    title="İstanbul Otel İç Mimarisi | Şehir ve Butik Oteller — KADRAN",
    desc="İstanbul'daki şehir otelleri, butik oteller ve iş otelleri için iç mimari tasarım ve renovasyon: oda, lobi, restoran, toplantı alanları ve sabit mobilya.",
    h1="İstanbul Otel İç Mimarisi",
    lead="İstanbul'da konaklama; iş seyahati odaklı şehir otelleri, tarihi yarımadadaki butik oteller ve Boğaz çevresindeki üst segment tesislerden oluşur. Yıl boyu açık çalışan bu otellerde iç mimari yenileme, kesintisiz operasyonla birlikte planlanmalıdır.",
    sections=[
        ("Şehir otellerinin farkı",
         "<p>Kıyı resortlarının aksine İstanbul otelleri sezonluk kapanmaz; renovasyon genellikle kat bazlı ve gece çalışmalı yürütülür. Toplantı ve etkinlik alanları, lobi bar ve restoranlar gelir açısından kritik olduğundan kapanış süreleri en aza indirilmelidir.</p>"),
        ("Dar alan, yüksek beklenti",
         "<p>Şehir otellerinde oda metrekareleri görece küçüktür. Sabit mobilya ile depolama ve çalışma alanını verimli çözmek, aydınlatma ve ayna kullanımıyla mekânı ferahlatmak iç mimarinin ana konularıdır. Bkz. <a href=\"/otel-sabit-mobilyalari/\">otel sabit mobilyaları</a>.</p>"),
        ("Tarihi yarımada ve koruma alanları",
         "<p>Sultanahmet, Beyoğlu ve benzeri bölgelerdeki pek çok otel tescilli veya koruma alanındaki yapılarda yer alır. Bu yapılarda iç mekân müdahaleleri dahi kurul onayı gerektirebilir; süreç proje başında netleştirilmelidir.</p>"),
        ("Lojistik",
         "<p>Trafik kısıtları, yükleme saatleri ve dar sokaklar malzeme sevkiyatını etkiler. Ön üretim, numaralı paketleme ve kat bazlı sevk ile saha depolama ihtiyacını azaltıyoruz.</p>"),
    ],
    services=["otel-ic-mimari", "otel-oda-renovasyonu", "otel-lobi-tasarimi", "otel-sabit-mobilyalari", "restoran-renovasyonu", "otel-restorasyonu"],
    faq=[("Otel açıkken iç mimari yenileme yapılabilir mi?", "Evet; kat bazlı etaplama, gürültülü işlerin saat planlaması ve ayrı servis güzergâhı ile çalışılır."),
         ("Toplantı salonu yenilemesi yapıyor musunuz?", "Evet; akustik, aydınlatma ve teknik altyapıyı birlikte ele alan yenilemeler yapıyoruz."),
         ("İstanbul'da ofisiniz var mı?", "KADRAN İstanbul merkezli bir ekiptir. Toplantılar proje sahasında veya talep edilen yerde planlanır.")])

add(slug="gocek/marina-decking", city="Göcek", service="marina-decking", name="Göcek Marina Decking", img="marina",
    title="Göcek Marina ve İskele Decking | Iroko Uygulama — KADRAN",
    desc="Göcek ve Fethiye körfezindeki marinalar, iskeleler, koy restoranları ve oteller için iroko decking, bakım ve yenileme uygulamaları.",
    h1="Göcek Marina ve İskele Decking",
    lead="Göcek körfezi, marinaları, koy restoranları ve iskeleleriyle Türkiye'nin yat turizminde öne çıkan bölgelerinden biridir. İskele ve rıhtım zeminleri burada deniz ortamının en ağır koşullarına maruz kalır.",
    sections=[
        ("Bölgeye özgü kullanım",
         "<p>Marina iskeleleri, koy restoranlarının yüzer ve sabit iskeleleri ve otellerin deniz platformları; yoğun yaya trafiği, sürekli nem ve tuzlu su ile çalışır. Ahşap zeminlerin kaymazlığı, kıymık riskinin düşüklüğü ve kolay parça değişimi birincil ölçütlerdir.</p>"),
        ("Erişim ve lojistik",
         "<p>Koylardaki bazı işletmelere yalnızca deniz yoluyla erişilir. Bu projelerde malzemenin tekne ile taşınacağı paket boyutları, sahada kesim imkânları ve atık yönetimi önceden planlanmalıdır.</p>"),
        ("Çevresel hassasiyet",
         "<p>Bölge özel çevre koruma statüsüne sahip alanlar içerir. Deniz kenarında yapılacak her uygulamada ilgili izinler ve çevre kuralları gözetilmeli; yağ ve kimyasal uygulamalarda denize karışmayı önleyen önlemler alınmalıdır.</p>"),
        ("Sezon planlaması",
         "<p>Yat sezonu boyunca iskeleler yoğun kullanıldığından yenileme işleri genellikle sezon dışında, iskele bölümlerine ayrılarak yapılır.</p>"),
    ],
    services=["marina-decking", "iroko-decking", "ahsap-bakim-ve-yenileme", "ahsap-pergola", "restoran-renovasyonu", "otel-dis-mekan-tasarimi"],
    faq=[("Koy restoranlarının iskelelerinde çalışıyor musunuz?", "Evet; erişim ve lojistik koşullarına göre özel bir uygulama planı hazırlıyoruz."),
         ("Iroko deniz kenarında ne kadar dayanır?", "Dayanım; detay, havalandırma ve bakım düzenine bağlıdır. Doğru detay ve paslanmaz bağlantılarla deniz kenarında yaygın olarak kullanılır."),
         ("Fethiye ve Dalaman'da da çalışıyor musunuz?", "Evet; Fethiye, Dalaman ve çevresindeki projeleri de değerlendiriyoruz.")])

add(slug="kapadokya/otel-restorasyonu", city="Kapadokya", service="otel-restorasyonu", name="Kapadokya Otel Restorasyonu", img="cave",
    title="Kapadokya Mağara Otel Restorasyonu ve Renovasyonu — KADRAN",
    desc="Kapadokya'daki kaya oyma ve taş yapılardan dönüştürülmüş mağara otelleri için restorasyon ve renovasyon: koruma kurulu süreci, nem, ısı ve tesisat çözümleri.",
    h1="Kapadokya Otel Restorasyonu",
    lead="Kapadokya'nın mağara otelleri, volkanik tüfe oyulmuş mekânlar ve geleneksel kesme taş yapılarda hizmet verir. Bu yapılarda her müdahale hem fiziksel olarak hassas hem de koruma mevzuatına tabidir.",
    sections=[
        ("Koruma statüsü",
         "<p>Göreme Milli Parkı ve Kapadokya Kayalık Alanları UNESCO Dünya Mirası Listesi'ndedir; bölgedeki pek çok yapı tescilli veya koruma alanı içindedir. Bölgede alan yönetimi ve izin süreçleri özel kurallara tabidir; restorasyon ve dönüşüm projelerinde ilgili kurul ve idarelerin onayı esastır. Bu nedenle uygulama, onaylı projeler ve yetkin restorasyon uzmanlarıyla birlikte yürütülmelidir.</p>"),
        ("Teknik başlıklar",
         "<ul><li><strong>Nem:</strong> Kaya oyma mekânlarda yoğuşma ve kapilar nem; havalandırma ve nefes alan malzeme seçimi.</li>"
         "<li><strong>Isı:</strong> Kalın kaya kütlesi ısıl ataleti yüksek bir ortam sağlar; ısıtma ve soğutma sistemleri yüzeye zarar vermeyecek şekilde konumlandırılmalıdır.</li>"
         "<li><strong>Tesisat:</strong> Tüfe yeni oyma yapmak yerine görünür, sökülebilir tesisat güzergâhları tercih edilmelidir.</li>"
         "<li><strong>Yüzey:</strong> Özgün oyma izlerinin korunması; kimyasal içerikli kaplamalardan kaçınılması.</li></ul>"),
        ("İklim ve sezon",
         "<p>Karasal iklimde kışlar soğuk ve dondurucudur. Harç, sıva ve dış mekân uygulamaları don riski olmayan dönemlerde yapılmalı; iç mekân işleri ise kış aylarında ısıtmalı ortamda planlanabilir.</p>"),
        ("Mobilya ve iç mekân",
         "<p>Kemerli ve düzensiz yüzeyli mekânlarda standart mobilya nadiren uyar. Yerinde ölçüye göre üretilen, duvara zarar vermeden sabitlenen ahşap mobilyalar ve el işi tekstillerle bölgenin karakterini koruyan iç mekânlar tasarlıyoruz.</p>"),
    ],
    services=["otel-restorasyonu", "otel-ic-mimari", "ozel-olcu-mobilya", "otel-banyo-renovasyonu", "otel-renovasyonu", "proje-yonetimi"],
    faq=[("Mağara odasına banyo eklemek mümkün mü?", "Yapının koruma statüsüne ve kurul onayına bağlıdır; mümkün olan durumlarda kayaya minimum müdahale ile yükseltilmiş döşeme ve görünür tesisat çözümleri uygulanır."),
         ("Kurul onayı olmadan iç mekân yenilemesi yapılabilir mi?", "Tescilli veya koruma alanındaki yapılarda iç mekân müdahaleleri de izne tabi olabilir. Yapının durumu proje başında ilgili idareden teyit edilmelidir."),
         ("Restorasyon projesini kim hazırlar?", "Rölöve, restitüsyon ve restorasyon projeleri mevzuatın öngördüğü yetkin uzmanlar tarafından hazırlanır; KADRAN bu ekiplerle koordineli çalışır.")])

LOCATIONS = {l["slug"]: l for l in L}

REGIONS_1 = ["Antalya", "Belek", "Lara", "Kundu", "Side", "Manavgat", "Alanya", "Kemer", "Bodrum", "Yalıkavak", "Türkbükü", "Marmaris",
             "Fethiye", "Göcek", "İstanbul", "Çeşme", "Alaçatı", "Kuşadası", "Didim", "Kapadokya", "Sapanca"]
REGIONS_2 = ["İzmir", "Ankara", "Bursa", "Kocaeli", "Sakarya", "Mersin", "Adana", "Trabzon", "Rize", "Balıkesir", "Ayvalık", "Çanakkale",
             "Assos", "Dalaman", "Kaş", "Kalkan"]
# bölge adı → var olan lokasyon sayfası
REGION_LINKS = {"Antalya": "antalya/otel-renovasyonu", "Belek": "antalya/otel-renovasyonu", "Lara": "antalya/otel-renovasyonu", "Kundu": "antalya/otel-renovasyonu",
                "Side": "antalya/otel-renovasyonu", "Manavgat": "antalya/otel-renovasyonu", "Alanya": "antalya/otel-renovasyonu", "Kemer": "antalya/otel-renovasyonu",
                "Bodrum": "bodrum/otel-renovasyonu", "Yalıkavak": "bodrum/otel-renovasyonu", "Türkbükü": "bodrum/otel-renovasyonu",
                "Göcek": "gocek/marina-decking", "Fethiye": "gocek/marina-decking", "İstanbul": "istanbul/otel-ic-mimari",
                "Çeşme": "cesme/otel-renovasyonu", "Alaçatı": "cesme/otel-renovasyonu", "Kapadokya": "kapadokya/otel-restorasyonu"}
