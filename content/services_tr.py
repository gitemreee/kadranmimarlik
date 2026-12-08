# -*- coding: utf-8 -*-
"""Türkçe hizmet sayfaları. Her sayfa farklı bir arama niyetine karşılık gelir.
Sahte istatistik, fiyat, sertifika veya referans içermez."""

S = []
def add(**k): S.append(k)

# ======================================================================= HOSPITALITY
add(slug="otel-renovasyonu", group="Hospitality", name="Otel Renovasyonu", img="resort", en="en/hotel-renovation",
    title="Otel Renovasyonu | Tasarımdan Teslimata Bütünleşik Çözüm — KADRAN",
    desc="Oteller ve resortlar için mimari tasarım, özel üretim, malzeme tedariki ve uygulamayı tek elden yöneten otel renovasyonu hizmeti. Keşif ve teklif için başvurun.",
    h1="Otel Renovasyonu", card="Oda, banyo, lobi, restoran ve dış mekânlar için tasarım ve uygulamayı tek sözleşmede toplayan renovasyon.",
    lead="Mimari tasarımdan özel üretime, malzeme tedarikinden anahtar teslim uygulamaya kadar otelinizin yenilenmesini tek proje ekibiyle yönetiyoruz. Hedef; yatırımın değerini artıran, operasyonu en az etkileyen ve sezona yetişen bir renovasyon.",
    scope=["Mevcut durum tespiti, rölöve ve metraj", "Konsept ve uygulama projeleri (mimari, iç mimari)", "Oda ve suit renovasyonu",
           "Banyo yenileme ve ıslak hacim detayları", "Lobi, resepsiyon ve ortak alanlar", "Restoran, bar ve mutfak önü alanları",
           "Özel üretim sabit ve hareketli mobilya", "Havuz çevresi, decking, pergola ve peyzaj ile ilişkili dış mekân işleri",
           "Cephe yenileme ve ahşap kaplamalar", "Malzeme tedariki, sevkiyat ve saha lojistiği", "Etaplı iş programı ve şantiye yönetimi", "Teslim, eksik listesi ve dokümantasyon"],
    sections=[
        ("Renovasyon, tadilat ve restorasyon arasındaki fark",
         "<p><strong>Tadilat</strong> genellikle tek bir alanın onarımı ya da yüzeysel yenilenmesidir. <strong>Renovasyon</strong> ise mevcut yapının kullanım değerini artırmak için mekânların, malzemelerin ve çoğu zaman tesisat altyapısının birlikte yeniden ele alındığı kapsamlı bir yenilemedir. <strong>Restorasyon</strong>, tarihi veya tescilli yapılarda özgün değeri korumaya yönelik, ilgili koruma kurulunun onayına tabi ayrı bir uzmanlık alanıdır; bu konuyu <a href=\"/otel-restorasyonu/\">otel restorasyonu</a> sayfamızda ayrıca anlatıyoruz.</p>"),
        ("Otel operasyonunu durdurmadan çalışmak",
         "<p>Bir otelde renovasyonun başarısı yalnızca kaliteyle değil, iş programının tesis operasyonuyla uyumuyla ölçülür. Bu nedenle işe doluluk takvimi, kapatılabilecek kat ve bloklar, misafir sirkülasyonu, gürültü ve toz yönetimi ile teslim edilmesi gereken sezon tarihini birlikte inceleyerek başlıyoruz.</p>"
         "<ul><li>Kat veya blok bazlı etaplama; açık kalan alanlarda misafir güvenliği ve ayrı servis güzergâhı</li>"
         "<li>Gürültülü işlerin saat planlaması, toz bariyerleri ve günlük saha temizliği</li>"
         "<li>Uzun tedarik süreli kalemlerin (özel mobilya, ithal malzeme, armatür) proje başında siparişe bağlanması</li>"
         "<li>Numune oda (mock-up room) ile malzeme ve detay onayının seri üretimden önce alınması</li></ul>"),
        ("Bütünleşik model: tasarım, üretim, tedarik ve uygulama",
         "<p>Tasarımcı, mobilya üreticisi, tedarikçiler ve uygulama ekipleri ayrı sözleşmelerle çalıştığında arayüz sorunları ve sorumluluk boşlukları oluşur. KADRAN'da mimari ve iç mimari tasarım, ahşap ve mobilya üretimi, malzeme tedariki ve saha uygulaması aynı proje yönetimi altında planlanır. Bu yaklaşım, değişikliklerin maliyet ve süre etkisini erken görmeyi ve muhatap sayısını azaltmayı sağlar.</p>"),
        ("Teklif nasıl hazırlanır?",
         "<p>Bağlayıcı bir teklif için yerinde keşif, mevcut proje ve fotoğraflar, oda tipleri ve adetleri, hedef kalite segmenti ve teslim tarihi gerekir. Keşif sonrası teknik şartname ve metraj hazırlanır; bütçe, kalem bazlı ve etaplara bölünmüş olarak sunulur. Ön bilgi toplamak için <a href=\"/araclar/otel-renovasyon-maliyet-hesaplayici/\">renovasyon kapsam aracımızı</a> kullanabilirsiniz.</p>"),
    ],
    faq=[("Otel renovasyonu ne kadar sürer?", "Süre; oda sayısına, kapsamın derinliğine (yüzey yenileme mi, tesisat dahil mi), etaplama kararına ve özel üretim kalemlerinin tedarik süresine bağlıdır. Keşif sonrası iş programını haftalık detayda paylaşıyoruz; sezon açılışına yetişmesi gereken projelerde planlamaya mümkün olduğunca erken başlanmasını öneriyoruz."),
         ("Otel açıkken renovasyon yapılabilir mi?", "Çoğu durumda evet; kat veya blok bazlı etaplama, ayrı şantiye güzergâhı, gürültü saatleri ve toz kontrolü ile çalışılabilir. Bazı işler (merkezi tesisat değişimi, lobi yıkımları gibi) kısa süreli kapanış gerektirebilir; bunu keşifte birlikte değerlendiriyoruz."),
         ("Yalnızca uygulama veya yalnızca tasarım hizmeti alabilir miyiz?", "Evet. Bütünleşik modeli öneriyoruz ancak mevcut tasarım ekibinizin projesini uygulayabilir veya tasarım ve teknik şartname hazırlığını ayrı bir hizmet olarak verebiliriz."),
         ("Renovasyon sonrası turizm belgesinde değişiklik gerekir mi?", "Oda sayısı, yatak kapasitesi veya tesis niteliğini etkileyen değişiklikler, Kültür ve Turizm Bakanlığı belgelerinin ve yapı ruhsatı süreçlerinin güncellenmesini gerektirebilir. Proje başında mevzuat etkisini sizin ve danışmanlarınızla birlikte kontrol ediyoruz.")],
    related=["anahtar-teslim-otel-renovasyonu", "otel-oda-renovasyonu", "otel-mobilyalari", "havuz-kenari-decking", "otel-ic-mimari", "proje-yonetimi"])

add(slug="anahtar-teslim-otel-renovasyonu", group="Hospitality", name="Anahtar Teslim Otel Renovasyonu", img="room", en=None,
    title="Anahtar Teslim Otel Renovasyonu | Tek Sözleşme, Tek Sorumlu — KADRAN",
    desc="Tasarım, üretim, tedarik ve uygulamayı tek sözleşmede toplayan anahtar teslim otel renovasyonu. Kapsam, bütçe ve takvim tek proje ekibinin sorumluluğunda.",
    h1="Anahtar Teslim Otel Renovasyonu", card="Tek sözleşme, tek sorumlu: kapsam, bütçe ve takvimi tek ekipte toplayan teslim modeli.",
    lead="Anahtar teslim modelde otel yatırımcısı tek bir muhatapla çalışır: tasarım, malzeme seçimi, özel üretim, tedarik, saha uygulaması ve teslim aynı sözleşmenin parçasıdır. Siz operasyona odaklanırsınız; arayüz riskini biz yönetiriz.",
    scope=["Kapsam tanımı ve teknik şartname", "Tasarım ve uygulama projeleri", "Numune oda üretimi ve onay süreci", "Mobilya ve ahşap imalatı",
           "Malzeme tedariki ve lojistik", "Taşeron koordinasyonu ve saha yönetimi", "İş sağlığı ve güvenliği organizasyonu", "Test, devreye alma ve teslim dosyası"],
    sections=[
        ("Anahtar teslim ile parça parça ihale arasındaki fark",
         "<p>Parçalı ihalede her paket (mobilya, ıslak hacim, elektrik, zemin) farklı firmaya verilir; paketler arasındaki ölçü, sıra ve sorumluluk uyumsuzlukları işverenin yükü olur. Anahtar teslim modelde bu arayüzler tek ekipte çözülür ve teslim kriterleri baştan tanımlanır.</p>"
         "<table class=\"tbl\"><thead><tr><th>Konu</th><th>Parçalı ihale</th><th>Anahtar teslim</th></tr></thead><tbody>"
         "<tr><td>Muhatap</td><td>Paket sayısı kadar firma</td><td>Tek proje yöneticisi</td></tr>"
         "<tr><td>Arayüz riski</td><td>İşverende</td><td>Yüklenicide</td></tr>"
         "<tr><td>Değişiklik yönetimi</td><td>Her firmayla ayrı</td><td>Tek değişiklik kaydı</td></tr>"
         "<tr><td>Takvim</td><td>Birbirine bağımlı ayrı programlar</td><td>Tek entegre iş programı</td></tr></tbody></table>"),
        ("Sözleşme öncesi netleştirdiğimiz konular",
         "<ul><li>Kapsam sınırları: hangi tesisat işleri dahil, hangileri mevcut haliyle korunuyor</li><li>Kalite segmenti ve malzeme eşdeğerlik kuralları</li>"
         "<li>Etaplama ve teslim tarihleri; gecikme ve hak ediş mekanizması</li><li>Numune oda onayı ve seri üretim başlangıcı</li>"
         "<li>Otelin sağlayacağı alanlar: depo, şantiye ofisi, enerji ve su</li><li>Teslim belgeleri: as-built çizimler, garanti ve bakım talimatları</li></ul>"),
        ("Kimler için uygun?",
         "<p>Kendi bünyesinde büyük bir teknik ekip bulunmayan otel sahipleri, sezon öncesi sıkı bir takvimle çalışan işletmeler ve yatırımı belirli bir bütçe sınırında tutmak isteyen yatırımcılar için anahtar teslim model en net sorumluluk yapısını sunar.</p>"),
    ],
    faq=[("Anahtar teslim fiyat sabit mi olur?", "Kapsam ve teknik şartname netleştikten sonra götürü bedel veya birim fiyat esaslı sözleşme yapılabilir. Mevcut yapıda keşifte görülemeyen durumlar (gizli tesisat hasarı gibi) için sözleşmede şeffaf bir değişiklik prosedürü tanımlarız."),
         ("Kendi mimarımızın projesiyle anahtar teslim çalışılır mı?", "Evet. Tasarım sizin ekibinizden gelir; biz uygulama projesini, üretim çizimlerini, tedariki ve sahayı üstleniriz. Tasarım sorumluluğu sözleşmede açıkça ayrılır."),
         ("Teslimde neler verilir?", "Eksik listesi kapatılmış alanlar, as-built çizimler, malzeme ve ürün föyleri, garanti belgeleri ile ahşap ve mobilya bakım talimatları teslim dosyasında yer alır.")],
    related=["otel-renovasyonu", "proje-yonetimi", "malzeme-tedariki", "otel-sabit-mobilyalari", "anahtar-teslim-projeler", "otel-oda-renovasyonu"])

add(slug="otel-restorasyonu", group="Hospitality", name="Otel Restorasyonu", img="cave", en=None,
    title="Otel Restorasyonu | Tarihi ve Tescilli Yapılarda Otel Projeleri — KADRAN",
    desc="Tarihi ve tescilli yapıların otel olarak yeniden kullanımı: rölöve, restitüsyon ve restorasyon projeleri, koruma kurulu süreci ve uzman ekiplerle uygulama.",
    h1="Otel Restorasyonu", card="Tescilli ve tarihi yapılarda koruma kurulu süreciyle yürüyen otel restorasyonu ve yeniden kullanım.",
    lead="Tarihi bir konak, han veya kaya oyma yapının otele dönüştürülmesi, sıradan bir renovasyondan farklı yasal ve teknik kurallara tabidir. Özgün değeri koruyan, onaylı projelere dayanan ve konusunda yetkin uzmanlarla yürütülen bir süreç gerekir.",
    scope=["Mevcut durum tespiti ve rölöve", "Restitüsyon ve restorasyon projelerinin hazırlanmasında koordinasyon", "Koruma bölge kurulu başvuru sürecine teknik destek",
           "Malzeme analizleri için laboratuvar ve uzman koordinasyonu", "Onaylı projeye uygun uygulama", "Yeni kullanıma uygun iç mekân ve mobilya tasarımı", "Geri dönüşümlü (reversible) müdahale detayları"],
    sections=[
        ("Restorasyon ile renovasyon neden aynı şey değildir?",
         "<p>Renovasyon, mevcut bir yapıyı güncel ihtiyaçlara göre yeniler; malzemeler ve mekân düzeni serbestçe değiştirilebilir. Restorasyon ise <strong>2863 sayılı Kültür ve Tabiat Varlıklarını Koruma Kanunu</strong> kapsamındaki tescilli yapılarda ya da korunması gerekli tarihi dokuda, özgün malzeme, teknik ve mekân kurgusunu belgeleyerek korumayı amaçlar. Bu yapılarda yapılacak her müdahale için ilgili <strong>Kültür Varlıklarını Koruma Bölge Kurulu</strong>'nun onayladığı projeler esastır.</p>"),
        ("Süreç: belgeleme, proje, onay, uygulama",
         "<ol><li><strong>Rölöve:</strong> Yapının mevcut halinin ölçekli çizimlerle belgelenmesi.</li>"
         "<li><strong>Restitüsyon:</strong> Yapının özgün halinin araştırma ve bulgularla ortaya konması.</li>"
         "<li><strong>Restorasyon projesi:</strong> Önerilen müdahalelerin, yeni kullanımın (otel) gereklerini de kapsayacak şekilde projelendirilmesi.</li>"
         "<li><strong>Kurul onayı:</strong> Projelerin koruma bölge kurulunca değerlendirilmesi ve onaylanması.</li>"
         "<li><strong>Uygulama:</strong> Onaylı projeye uygun, kayıt altında ve gerekli uzman denetimiyle uygulama.</li></ol>"
         "<div class=\"note\">Rölöve, restitüsyon ve restorasyon projeleri ile uygulama denetimi, mevzuatın öngördüğü yetki ve uzmanlığa sahip meslek insanları tarafından yürütülmelidir. KADRAN bu projelerde uzman restorasyon ekipleriyle birlikte çalışır; tescilli yapılarda yetkisi olmayan bir müdahaleyi üstlenmez.</div>"),
        ("Otel kullanımına uyarlamada kritik başlıklar",
         "<ul><li>Islak hacimlerin özgün döşeme ve duvarlara zarar vermeden yerleştirilmesi</li><li>Yangın güvenliği ve kaçış gereklerinin tarihi dokuyla uzlaştırılması</li>"
         "<li>Mekanik ve elektrik tesisatının görünmez ve sökülebilir güzergâhlarla geçirilmesi</li><li>Akustik ve ısıl konforun özgün cephe korunarak sağlanması</li>"
         "<li>Yeni eklerin özgün yapıdan okunur biçimde ayrılması</li></ul>"),
    ],
    faq=[("Tescilli bir yapıyı otele dönüştürmek mümkün mü?", "Yeni kullanım, yapının özgün değerine zarar vermiyorsa ve ilgili koruma bölge kurulu onaylarsa mümkündür. Uygunluk; yapının tescil durumu, koruma grubu ve önerilen müdahalelerin niteliğine göre değerlendirilir."),
         ("Kurul onayı ne kadar sürer?", "Süre; başvuru dosyasının eksiksizliğine, kurulun gündemine ve ek bilgi taleplerine göre değişir. Bu nedenle restorasyon projelerinde iş programı onay süreci tamamlanmadan kesinleştirilmez."),
         ("Kapadokya'daki kaya oyma otellerde de çalışıyor musunuz?", "Evet; bu yapılar özel koruma kuralları ve malzeme hassasiyeti gerektirir. Bölgeye özgü notlarımızı <a href=\"/nevsehir/kapadokya/otel-restorasyonu/\">Kapadokya otel restorasyonu</a> sayfasında bulabilirsiniz.")],
    related=["otel-renovasyonu", "otel-ic-mimari", "mimari-proje", "ozel-olcu-mobilya", "proje-yonetimi", "otel-cephe-renovasyonu"])

add(slug="otel-ic-mimari", group="Hospitality", name="Otel İç Mimarisi", img="lobby", en="en/hotel-fit-out",
    title="Otel İç Mimarisi | Konseptten Uygulama Detayına — KADRAN",
    desc="Otel odaları, lobi, restoran ve ortak alanlar için iç mimari tasarım: konsept, malzeme ve FF&E seçimi, uygulama projeleri ve üretim detayları.",
    h1="Otel İç Mimarisi", card="Marka kimliğine uygun konsept, dayanıklı malzeme seçimi ve üretime hazır detaylar.",
    lead="Otel iç mimarisi estetik kadar dayanıklılık, bakım kolaylığı ve operasyon verimliliği sorunudur. Konsepti; housekeeping süresine, malzeme ömrüne ve misafir deneyimine göre değerlendirerek üretime hazır detaylara dönüştürüyoruz.",
    scope=["Konsept ve moodboard", "Oda tipleri ve tipik oda planları", "Malzeme, renk ve aydınlatma kurguları", "FF&E (mobilya, donanım, ekipman) listeleri ve şartnameleri",
           "Uygulama projeleri ve üretim detayları", "Islak hacim ve mutfak önü detayları", "Yönlendirme (wayfinding) ve grafik uygulama koordinasyonu", "Numune oda tasarımı"],
    sections=[
        ("Otel iç mekânında tasarım kararlarını belirleyen ölçütler",
         "<ul><li><strong>Dayanıklılık:</strong> Yüksek kullanım yoğunluğunda aşınma, darbe, nem ve UV'ye dayanımı bilinen malzemeler.</li>"
         "<li><strong>Bakım:</strong> Temizliği hızlı, lokal tamiri mümkün yüzeyler; değiştirilebilir döşeme kumaşları.</li>"
         "<li><strong>Yangın ve güvenlik:</strong> Mevzuata uygun yangın sınıfına sahip kaplama ve döşemeler.</li>"
         "<li><strong>Akustik:</strong> Oda arası ve koridor ses yalıtımı, sert yüzeylerde yankı kontrolü.</li>"
         "<li><strong>Operasyon:</strong> Bavul alanı, priz ve şarj noktaları, aydınlatma senaryoları ve kat hizmetleri erişimi.</li></ul>"),
        ("FF&E ve OS&E ayrımı",
         "<p>FF&E (Furniture, Fixtures & Equipment) mobilya, aydınlatma armatürleri, perdeler ve sabit donanımı kapsar. OS&E (Operating Supplies & Equipment) ise tekstil, tabak-çatal, buklet gibi operasyon malzemeleridir. İç mimari kapsamında FF&E kalemlerini tasarlar ve şartnameye bağlarız; OS&E tedariki talebe göre ayrıca planlanır.</p>"),
        ("Tasarımdan üretime kesintisiz geçiş",
         "<p>Kendi üretim ve tedarik organizasyonumuz sayesinde çizimde kalan detaylar atölyede test edilir. Mobilya ve ahşap detayları için hazırladığımız üretim çizimleri, montaj toleranslarını ve saha ölçüsünü de dikkate alır. Ayrıntılar: <a href=\"/otel-mobilyalari/\">otel mobilyaları</a>.</p>"),
    ],
    faq=[("Otel markasının standartlarına göre çalışabiliyor musunuz?", "Evet. Zincir otellerin marka standartları (brand standards) ve teknik şartnameleri varsa tasarım ve malzeme seçimlerini bu dokümanlara göre yapar, onay süreçlerini buna göre planlarız."),
         ("Sadece konsept tasarım alabilir miyiz?", "Evet. Konsept, uygulama projesi ve şartname hazırlığı ayrı aşamalar olarak sözleşmelendirilebilir."),
         ("Numune oda neden önemli?", "Seri üretimden önce tüm malzeme, ölçü, aydınlatma ve montaj detaylarının gerçek koşulda onaylanmasını sağlar; çok odalı projelerde hatanın çoğalmasını önler.")],
    related=["otel-oda-renovasyonu", "otel-lobi-tasarimi", "otel-mobilyalari", "ic-mimarlik", "otel-banyo-renovasyonu", "otel-renovasyonu"])

add(slug="otel-oda-renovasyonu", group="Hospitality", name="Otel Oda Renovasyonu", img="room", en=None,
    title="Otel Oda Renovasyonu | Etaplı Oda Yenileme ve Sabit Mobilya — KADRAN",
    desc="Otel odası ve suitlerin etaplı renovasyonu: numune oda, sabit mobilya, zemin, aydınlatma, ıslak hacim ve kat bazlı iş programı.",
    h1="Otel Oda Renovasyonu", card="Numune odayla başlayan, kat bazlı etaplanan ve oda satışını en az etkileyen yenileme.",
    lead="Odalar bir otelin gelir üreten alanıdır; renovasyonda her kapalı gün kayıptır. Oda renovasyonunu numune oda, ön üretim ve kat bazlı etaplama ile planlayarak odaların servis dışı kalma süresini kısaltmayı hedefliyoruz.",
    scope=["Oda tipi analizi ve ölçü alımı", "Numune oda", "Sabit mobilya: yatak başlığı, gardırop, TV ve çalışma ünitesi, minibar ünitesi", "Zemin, duvar kaplamaları ve tavan",
           "Aydınlatma senaryoları ve priz/şarj noktaları", "Kapı ve kasa yenileme", "Islak hacim yenileme", "Perde ve tekstil koordinasyonu", "Kat bazlı montaj ve teslim"],
    sections=[
        ("Ön üretim ile sahada geçen süreyi kısaltmak",
         "<p>Sabit mobilyalar, kaplama panelleri ve kapı-kasa grupları atölyede ölçüsüne göre üretilir, numaralandırılır ve kat bazlı sevk edilir. Sahada kesim ve boya işinin azalması hem süreyi kısaltır hem de toz ve gürültüyü düşürür.</p>"),
        ("Tipik bir oda paketinde karar verilmesi gerekenler",
         "<table class=\"tbl\"><thead><tr><th>Kalem</th><th>Karar noktası</th></tr></thead><tbody>"
         "<tr><td>Yatak başlığı</td><td>Entegre aydınlatma, priz/USB, döşemeli veya ahşap panel</td></tr>"
         "<tr><td>Gardırop</td><td>Açık/kapalı, kasa yeri, ütü ve bavul alanı</td></tr>"
         "<tr><td>Zemin</td><td>Halı, LVT veya ahşap; akustik altlık</td></tr>"
         "<tr><td>Aydınlatma</td><td>Senaryolar, renk sıcaklığı, kart sistemi ile ilişki</td></tr>"
         "<tr><td>Kaplamalar</td><td>Darbe ve leke dayanımı, yangın sınıfı</td></tr></tbody></table>"),
        ("Etaplama örneği",
         "<p>Örneğin bir blokta katlar sırayla kapatılabilir: bir katta söküm yapılırken bir önceki katta montaj, bir öncekinde ise son temizlik ve teslim yapılır. Böylece aynı anda yalnızca sınırlı sayıda kat satış dışı kalır. Gerçek etaplama planı; asansör, servis merdiveni ve tesisat şaftlarının konumuna göre keşifte belirlenir.</p>"),
    ],
    faq=[("Oda renovasyonunda banyolar da yenilenmeli mi?", "Banyonun durumu, tesisat yaşı ve hedef segment belirleyicidir. Islak hacim tesisatı eskimişse oda ile birlikte yenilemek, odayı ikinci kez kapatma ihtiyacını ortadan kaldırır. Bkz. <a href=\"/otel-banyo-renovasyonu/\">otel banyo renovasyonu</a>."),
         ("Mevcut mobilyalar yeniden kullanılabilir mi?", "Taşıyıcı gövdesi sağlam mobilyalar kapak, kaplama ve döşeme yenilemesiyle değerlendirilebilir. Hangi kalemlerin yenileneceğini keşifte birlikte belirleriz."),
         ("Kaç oda için çalışıyorsunuz?", "Butik otellerin az sayıdaki odasından büyük resortların çok bloklu oda stoklarına kadar; kapasite planlaması proje bazında yapılır.")],
    related=["otel-sabit-mobilyalari", "otel-banyo-renovasyonu", "otel-ic-mimari", "otel-mobilyalari", "otel-renovasyonu", "anahtar-teslim-otel-renovasyonu"])

add(slug="otel-banyo-renovasyonu", group="Hospitality", name="Otel Banyo Renovasyonu", img="bath", en=None,
    title="Otel Banyo Renovasyonu | Islak Hacim Yenileme ve Su Yalıtımı — KADRAN",
    desc="Otel banyolarının yenilenmesi: su yalıtımı, tesisat, seramik ve doğal taş, duş sistemleri, özel ölçü banyo mobilyası ve etaplı uygulama.",
    h1="Otel Banyo Renovasyonu", card="Su yalıtımından armatüre, özel ölçü tezgâhtan duş sistemine ıslak hacim yenileme.",
    lead="Banyo, misafirin kaliteyi en çabuk fark ettiği ve teknik hatanın en pahalıya mal olduğu alandır. Otel banyolarında yalıtım, tesisat ve yüzey işlerini aynı detay disiplininde ele alıyoruz.",
    scope=["Tesisat durumu tespiti", "Söküm ve atık yönetimi", "Su yalıtımı ve test", "Temiz ve pis su tesisatı yenileme", "Seramik, porselen ve doğal taş kaplama",
           "Duş tekneleri / zemin seviyesinde duş detayları", "Özel ölçü lavabo dolabı ve tezgâh", "Armatür, vitrifiye ve aksesuar montajı", "Ayna, aydınlatma ve havalandırma"],
    sections=[
        ("Otel banyosunda sık görülen sorunlar",
         "<ul><li>Duş çevresinde yalıtım ve derz kaynaklı sızıntılar, alt kat tavanlarında hasar</li><li>Yetersiz eğim nedeniyle su göllenmesi</li>"
         "<li>Havalandırma yetersizliğine bağlı küf ve koku</li><li>Kalitesiz armatürlerde kireç ve erken arıza</li></ul>"
         "<p>Bu nedenle yenilemede yüzeyden önce altyapıyı ele alır, yalıtımı kaplama öncesi su testiyle kontrol ederiz.</p>"),
        ("Malzeme seçiminde otel ölçütleri",
         "<p>Kaymazlık sınıfı uygun zemin kaplaması, bakımı kolay derz malzemeleri, yedek parçası bulunabilen armatür markaları ve neme dayanıklı mobilya gövdesi seçimleri, kullanım ömrü boyunca bakım maliyetini doğrudan etkiler. Özel ölçü lavabo dolabı ve tezgâhları kendi üretimimizle yapıyoruz.</p>"),
        ("Odaları ikinci kez kapatmamak için",
         "<p>Banyo yenilemesini <a href=\"/otel-oda-renovasyonu/\">oda renovasyonu</a> ile aynı etapta planlamak, odanın tek seferde servis dışı kalmasını sağlar. Yalnızca banyo yenilemesi yapılacaksa iş sırası, tesisat şaftı ve alt kat odaların durumu birlikte değerlendirilir.</p>"),
    ],
    faq=[("Küvetten duşa dönüşüm yapılabilir mi?", "Çoğu durumda evet; zemin seviyesinde duş için mevcut döşeme kotu, tesisat eğimi ve alt kattaki tavan durumu keşifte kontrol edilir."),
         ("Bir banyo kaç günde yenilenir?", "Kapsama, kuruma süresi gereken yalıtım ve şap işlerine ve ön üretim oranına göre değişir. Seri banyolarda iş, ekiplerin sırayla ilerlediği bir akış olarak planlanır."),
         ("Doğal taş otel banyosunda uygun mu?", "Uygun taş türü, doğru yüzey işlemi ve düzenli bakımla uygundur. Lekelenme ve kayma riskine karşı yüzey işlemi ve koruyucu uygulama şarttır.")],
    related=["otel-oda-renovasyonu", "ozel-olcu-mobilya", "otel-ic-mimari", "otel-renovasyonu", "malzeme-tedariki", "anahtar-teslim-otel-renovasyonu"])

add(slug="otel-lobi-tasarimi", group="Hospitality", name="Otel Lobi ve Resepsiyon Tasarımı", img="lobby", en=None,
    title="Otel Lobi ve Resepsiyon Tasarımı | İlk İzlenim Alanları — KADRAN",
    desc="Otel lobisi ve resepsiyon alanı için tasarım ve uygulama: karşılama akışı, özel üretim resepsiyon bankosu, oturma grupları, akustik ve aydınlatma.",
    h1="Otel Lobi ve Resepsiyon Tasarımı", card="Karşılama akışını, özel üretim resepsiyon bankosunu ve oturma alanlarını birlikte ele alan tasarım.",
    lead="Lobi, otelin markasını ilk saniyede anlatan alandır; aynı zamanda check-in yoğunluğunun, bagaj trafiğinin ve bekleme alanlarının yönetildiği bir operasyon merkezidir. Tasarımı bu iki işlevi birlikte çözecek şekilde kuruyoruz.",
    scope=["Misafir ve servis akış analizi", "Resepsiyon bankosu tasarımı ve özel üretimi", "Lobi oturma grupları ve lobby bar", "Akustik panel ve tavan çözümleri",
           "Aydınlatma kurgusu ve sahne senaryoları", "Duvar kaplamaları, doğal taş ve ahşap uygulamalar", "Yönlendirme ve marka uygulamaları", "Gece çalışmalı uygulama planı"],
    sections=[
        ("Resepsiyon bankosu: mobilyadan fazlası",
         "<p>Banko; personelin ergonomisi, ekipman ve kablo yönetimi, misafir tarafında bagaj ve belge rafı, erişilebilir alçak bölüm ve güvenlik gereksinimleriyle birlikte tasarlanır. Doğal taş, masif ahşap ve metal birleşimlerini atölyede ön montajla test ediyoruz.</p>"),
        ("Akustik ve aydınlatma",
         "<p>Sert yüzeylerin baskın olduğu lobilerde yankı, konuşma anlaşılırlığını düşürür. Ahşap çıtalı akustik paneller, kumaş kaplı yüzeyler ve uygun tavan çözümleriyle yankı süresini kontrol ediyoruz. Aydınlatmayı gün ışığı, akşam ve gece senaryolarıyla planlıyoruz.</p>"),
        ("Lobi açık kalırken çalışmak",
         "<p>Lobi otelin kapatılamayan alanıdır. Geçici resepsiyon noktası, gece vardiyalı çalışma, modüler ön üretim ve alan bölme panelleriyle işi misafir akışını kesmeden ilerletiriz.</p>"),
    ],
    faq=[("Resepsiyon tasarımına lobby bar da dahil edilebilir mi?", "Evet; lobi, bar ve bekleme alanlarını tek bir mekân kurgusu içinde tasarlamak hem görsel bütünlük hem de personel verimliliği sağlar."),
         ("Lobi yenilemesi ne kadar sürede tamamlanır?", "Kapsam ve gece çalışma imkânına göre değişir; özel üretim kalemlerin atölyede hazırlanması saha süresini belirgin biçimde kısaltır."),
         ("Mevcut zemin korunarak yenileme yapılabilir mi?", "Zemin sağlamsa korunabilir; doğal taş zeminlerde silim ve kristalizasyon ile yenileme seçeneği de değerlendirilir.")],
    related=["otel-ic-mimari", "ozel-olcu-mobilya", "otel-mobilyalari", "otel-renovasyonu", "restoran-renovasyonu", "otel-sabit-mobilyalari"])

add(slug="otel-cephe-renovasyonu", group="Hospitality", name="Otel Cephe Renovasyonu", img="dubai", en=None,
    title="Otel Cephe Renovasyonu | Kaplama, Doğrama ve Ahşap Cephe — KADRAN",
    desc="Otel cephelerinin yenilenmesi: cephe kaplamaları, doğrama değişimi, ahşap ve kompozit kaplamalar, aydınlatma, balkon ve korkuluk detayları.",
    h1="Otel Cephe Renovasyonu", card="Kaplama, doğrama, balkon ve cephe aydınlatmasıyla otelin dış kimliğini yenileme.",
    lead="Cephe, otelin dışarıdan algılanan değerini ve enerji performansını aynı anda belirler. Cephe renovasyonunu estetik, yalıtım, su yönetimi ve misafir konforunu birlikte gözeterek planlıyoruz.",
    scope=["Cephe mevcut durum ve hasar tespiti", "Cephe tasarımı ve renk/malzeme önerisi", "Isı yalıtımı ve mantolama", "Doğrama ve cam değişimi",
           "Ahşap, kompozit veya metal cephe kaplamaları", "Balkon, korkuluk ve güneş kırıcılar", "Cephe aydınlatması", "İskele ve çalışma güvenliği planı"],
    sections=[
        ("Kıyı otellerinde cephe malzemesi seçimi",
         "<p>Tuzlu hava, yoğun UV ve rüzgârla taşınan nem, cephe malzemelerini ve bağlantı elemanlarını hızla yıpratır. Kıyı bölgelerinde korozyona dayanıklı paslanmaz bağlantılar, UV dayanımlı yüzey işlemleri ve havalandırmalı cephe detayları tercih edilmelidir. Doğal ahşap kullanılacaksa tür seçimi ve bakım planı baştan yapılmalıdır; bkz. <a href=\"/ahsap-cephe-kaplama/\">ahşap cephe kaplama</a>.</p>"),
        ("Misafirler konaklarken cephe işi",
         "<p>Cephe işleri iskele, gürültü ve mahremiyet sorunları yaratır. Cepheyi bölümlere ayırarak, ilgili odaları etap bazında satış dışı bırakarak ve iskele örtüsüyle görsel etkiyi azaltarak çalışırız. Sezon dışı dönem, cephe işleri için en uygun zamandır.</p>"),
        ("Yasal süreç",
         "<p>Cephe görünümünü değiştiren işler belediye izin süreçlerine; tescilli yapılarda ise koruma kurulu onayına tabidir. Proje başında gerekli izinleri sizinle birlikte belirliyoruz.</p>"),
    ],
    faq=[("Cephe yenilemesi enerji tüketimini etkiler mi?", "Yalıtım, doğrama ve gölgeleme önlemleri birlikte ele alındığında ısıtma ve soğutma yükünü etkiler. Etkinin büyüklüğü mevcut yapının durumuna bağlıdır ve enerji uzmanınca hesaplanmalıdır."),
         ("Ahşap cephe kıyıda dayanıklı mı?", "Doğru tür (ör. iroko), doğru detay (havalandırmalı alt konstrüksiyon, paslanmaz bağlantı) ve düzenli bakımla uzun ömürlüdür. Bakım istenmiyorsa doğal grileşme kabul edilmelidir."),
         ("Cephe işi hangi mevsimde yapılmalı?", "Sezon dışı ve yağışın görece az olduğu dönemler idealdir; ıslak işler ve yüzey uygulamaları sıcaklık ve nem koşullarına bağlıdır.")],
    related=["ahsap-cephe-kaplama", "otel-renovasyonu", "mimari-proje", "otel-dis-mekan-tasarimi", "malzeme-tedariki", "otel-restorasyonu"])

add(slug="otel-dis-mekan-tasarimi", group="Hospitality", name="Otel Dış Mekân Tasarımı", img="pergola", en=None,
    title="Otel Dış Mekân Tasarımı | Havuz, Teras, Pergola ve Peyzaj — KADRAN",
    desc="Resort ve oteller için dış mekân tasarımı ve uygulaması: havuz çevresi, ahşap decking, pergola ve gölgelendirme, plaj ve teras alanları, dış mekân mobilyası.",
    h1="Otel Dış Mekân Tasarımı", card="Havuz çevresi, teras, pergola ve gölgelendirme alanlarını bütün olarak tasarlama.",
    lead="Türkiye'nin kıyı otellerinde misafirin gününün büyük kısmı dış mekânda geçer. Havuz çevresi, plaj ve teras alanlarını; gölge, sirkülasyon, servis ve dayanıklı malzeme ölçütleriyle birlikte tasarlayıp uyguluyoruz.",
    scope=["Dış mekân master planı ve sirkülasyon", "Havuz çevresi ve iroko decking", "Pergola, veranda ve gölgelendirme sistemleri", "Plaj, iskele ve teras alanları",
           "Dış mekân bar ve servis istasyonları", "Dış mekân mobilyası seçimi ve özel üretimi", "Aydınlatma ve elektrik altyapı koordinasyonu", "Peyzaj mimarı ile koordinasyon"],
    sections=[
        ("İklime göre tasarım",
         "<p>Akdeniz ve Ege kıyısında yaz sıcaklığı, UV ve tuz; Kapadokya ve iç bölgelerde ise don-çözülme döngüsü malzeme seçimini belirler. Gölge ve rüzgâr yönü analizi pergolaların yerini, yüksekliğini ve çıta aralığını belirlemekte kullanılır.</p>"),
        ("Malzeme ailesi",
         "<ul><li><strong>Zemin:</strong> Iroko gibi dış mekâna dayanıklı sert ağaçlar, doğal taş veya teknik kompozitler</li>"
         "<li><strong>Gölgelendirme:</strong> Masif ahşap pergola, alüminyum bioklimatik sistemler, gergi tenteler</li>"
         "<li><strong>Mobilya:</strong> Dış mekân sınıfı kumaş ve süngerler, paslanmaz veya toz boyalı metal, tik ve iroko ahşap</li></ul>"),
        ("Sezon öncesi planlama",
         "<p>Dış mekân işlerinin büyük kısmı sezon açılışından önce tamamlanmalıdır. Ahşap malzemenin tedarik ve kuruma durumu, alt yapı işleri ve hava koşulları göz önüne alınarak planlamaya kış aylarında başlanmasını öneriyoruz.</p>"),
    ],
    faq=[("Havuz çevresinde hangi ahşap kullanılmalı?", "Yüksek doğal dayanıma sahip, reçine ve kıymık riski düşük sert ağaçlar tercih edilir; iroko bu kullanımda yaygın bir türdür. Ayrıntılar: <a href=\"/havuz-kenari-decking/\">havuz kenarı decking</a>."),
         ("Dış mekân mobilyalarını da üretiyor musunuz?", "Ahşap ağırlıklı dış mekân mobilyalarını üretiyor, diğer kalemleri tedarik ağımız üzerinden sağlıyoruz."),
         ("Bioklimatik pergola mı, ahşap pergola mı?", "Bioklimatik sistemler ayarlanabilir gölge ve yağmur koruması sağlar; ahşap pergola ise doğal doku ve mimari karakter verir. Seçim; kullanım, rüzgâr yükü ve bütçeye göre yapılır.")],
    related=["havuz-kenari-decking", "ahsap-pergola", "iroko-decking", "marina-decking", "otel-renovasyonu", "ahsap-bakim-ve-yenileme"])

# ======================================================================= MOBİLYA
add(slug="otel-mobilyalari", group="Mobilya & Üretim", name="Otel Mobilyaları", img="workshop", en="en/hotel-furniture",
    title="Otel Mobilyaları | Özel Üretim Otel Mobilyası ve FF&E — KADRAN",
    desc="Oteller için özel üretim mobilya: oda, lobi, restoran ve dış mekân mobilyaları, numune üretim, kalite kontrol, sevkiyat ve montaj. FF&E listesine göre teklif.",
    h1="Otel Mobilyaları ve Özel Üretim", card="Projeye özel ölçü, numune onayı ve seri üretimle otel mobilyası (FF&E).",
    lead="Otel mobilyası, ev mobilyasından farklı olarak yıllarca yoğun kullanıma, sık temizliğe ve taşınmaya dayanmak zorundadır. Proje çizimlerine ve FF&E listelerine göre üretim yapıyor, numune onayından sonra seri üretime geçiyoruz.",
    scope=["FF&E listesi ve şartname analizi", "Üretim çizimleri (shop drawings)", "Numune (prototip) üretimi ve onay", "Oda mobilyaları: yatak başlığı, gardırop, komodin, TV ve çalışma ünitesi",
           "Lobi ve restoran mobilyaları", "Döşemeli ürünler ve kumaş koordinasyonu", "Kalite kontrol ve paketleme", "Sevkiyat, montaj ve teslim"],
    sections=[
        ("Otel mobilyasında dayanıklılık nasıl sağlanır?",
         "<ul><li><strong>Gövde:</strong> Neme dayanımı uygun levhalar, masif ahşap çerçeveler ve güçlendirilmiş birleşimler</li>"
         "<li><strong>Yüzey:</strong> Aşınma ve çizilmeye dayanımlı vernik ve laminatlar, darbe alan köşelerde koruma</li>"
         "<li><strong>Donanım:</strong> Ağır kullanıma uygun menteşe, ray ve bağlantı elemanları</li>"
         "<li><strong>Döşeme:</strong> Kullanım yoğunluğuna uygun aşınma dayanımlı kumaşlar ve yangın gereklerine uygun malzemeler</li></ul>"),
        ("Teklif için hangi bilgiler gerekir?",
         "<p>Oda tipleri ve adetleri, her oda tipindeki mobilya kalemleri, ölçülü çizimler veya referans görseller, malzeme ve renk tercihleri, teslim yeri ve tarihi. Bu bilgileri hızlıca derlemek için <a href=\"/araclar/otel-mobilyasi-teklif-araci/\">otel mobilyası teklif aracını</a> kullanabilirsiniz.</p>"),
        ("Yurt içi ve yurt dışı projeler",
         "<p>Türkiye'deki otel projelerinin yanında, yurt dışındaki otel projelerine mobilya tedariki de değerlendirilebilir. İhracat projelerinde paketleme, gümrük ve yerel montaj ortaklığı proje bazında planlanır.</p>"),
    ],
    faq=[("Minimum sipariş adedi var mı?", "Sabit bir alt sınır yok; ancak özel üretimde birim maliyet, aynı modelden üretilen adet arttıkça düşer. Butik oteller için de üretim yapıyoruz."),
         ("Numune üretimi ücretli mi?", "Numune maliyeti ve bunun sipariş bedelinden mahsup edilip edilmeyeceği teklif aşamasında netleştirilir."),
         ("Teslim süresi ne kadar?", "Adet, model sayısı, malzeme tedarik süresi ve numune onay tarihine göre değişir; iş programında üretim, sevkiyat ve montaj ayrı kalemler olarak gösterilir.")],
    related=["otel-sabit-mobilyalari", "ozel-olcu-mobilya", "otel-oda-renovasyonu", "otel-ic-mimari", "malzeme-tedariki", "restoran-renovasyonu"])

add(slug="otel-sabit-mobilyalari", group="Mobilya & Üretim", name="Otel Sabit Mobilyaları", img="room", en=None,
    title="Otel Sabit Mobilyaları | Yatak Başlığı, Gardırop, Duvar Panelleri — KADRAN",
    desc="Otel odası ve ortak alanlar için sabit mobilya üretimi ve montajı: yatak başlığı duvarı, gardırop, TV ünitesi, ahşap duvar panelleri ve resepsiyon bankosu.",
    h1="Otel Sabit Mobilyaları", card="Yatak başlığı duvarından gardıroba, duvar panelinden bankoya yerinde ölçülü sabit üretim.",
    lead="Sabit mobilya (built-in / joinery), duvara ve tesisata entegre çalışan, ölçüsü sahaya göre belirlenen üretimdir. Bu nedenle ölçü alımı, elektrik ve aydınlatma koordinasyonu ve montaj toleransları tasarım kadar önemlidir.",
    scope=["Saha ölçüsü ve tolerans analizi", "Yatak başlığı duvarı ve entegre aydınlatma", "Gardırop ve bavul nişleri", "TV, çalışma ve minibar üniteleri",
           "Ahşap ve kaplamalı duvar panelleri", "Resepsiyon bankosu ve bar tezgâhı", "Kapı, kasa ve süpürgelikler", "Montaj ve son ayar"],
    sections=[
        ("Elektrik ve aydınlatma ile koordinasyon",
         "<p>Yatak başlığındaki okuma lambaları, priz ve USB noktaları, gardırop içi aydınlatma ve TV ünitesi kablo yolları mobilya üretilmeden önce elektrik projesiyle eşleştirilmelidir. Aksi halde sahada delik açma ve kaplama hasarı kaçınılmaz olur.</p>"),
        ("Ölçü ve tolerans yönetimi",
         "<p>Eski otellerde duvarlar nadiren gönyesindedir. Ölçüyü her oda tipinde örnekleme ile alır, ayar payı (filler) ve gizli bağlantı detaylarıyla üretimi sahadaki sapmalara uyumlu hale getiririz.</p>"),
        ("Malzeme seçenekleri",
         "<p>Ahşap kaplama (meşe, ceviz ve benzeri), lake, yüksek basınçlı laminat (HPL), döşemeli paneller ve metal detaylar kullanım yoğunluğuna göre birlikte değerlendirilir. Islak hacimlere yakın kalemlerde neme dayanımlı gövde malzemesi şarttır.</p>"),
    ],
    faq=[("Sabit mobilya ile hareketli mobilya aynı üreticiden mi alınmalı?", "Zorunlu değil, ancak renk, kaplama ve detay uyumu açısından avantajlıdır. Biz her iki grubu da üretebiliyoruz."),
         ("Montaj sırasında oda ne kadar kapalı kalır?", "Ön üretim oranı yükseldikçe saha süresi kısalır; tipik oda montajları kat bazlı akış içinde planlanır."),
         ("Mevcut sabit mobilyaların yüzeyi yenilenebilir mi?", "Gövdesi sağlam ünitelerde kapak ve kaplama değişimi ekonomik bir seçenek olabilir.")],
    related=["otel-mobilyalari", "ozel-olcu-mobilya", "otel-oda-renovasyonu", "otel-lobi-tasarimi", "otel-ic-mimari", "anahtar-teslim-otel-renovasyonu"])

add(slug="ozel-olcu-mobilya", group="Mobilya & Üretim", name="Özel Ölçü Mobilya", img="workshop", en=None,
    title="Özel Ölçü Mobilya ve Ahşap Mobilya Üretimi | Ticari Projeler — KADRAN",
    desc="Otel, restoran, ofis ve villa projeleri için özel ölçü ve masif ahşap mobilya üretimi: tasarım, üretim çizimi, numune ve montaj.",
    h1="Özel Ölçü Mobilya ve Ahşap Üretimi", card="Projeye özel tasarlanan, ölçüsünde üretilen masif ve kaplamalı ahşap mobilya.",
    lead="Standart ürünlerin karşılayamadığı ölçü, malzeme ve detay ihtiyaçları için özel üretim yapıyoruz. Masif ahşap masalardan özel tasarım banko ve rafa, ticari mekânların karakterini belirleyen mobilyaları projeye göre üretiyoruz.",
    scope=["Tasarım geliştirme ve üretim çizimi", "Masif ahşap masa ve tezgâhlar", "Restoran ve kafe mobilyaları", "Raf, vitrin ve teşhir sistemleri",
           "Banyo dolabı ve tezgâhları", "Dış mekân ahşap mobilya", "Numune ve yüzey işlemi onayı", "Montaj"],
    sections=[
        ("Masif ahşapta dikkat edilmesi gerekenler",
         "<p>Masif ahşap canlı bir malzemedir; nem değişimiyle çalışır. Doğru nem oranında kurutulmuş kereste, harekete izin veren birleşim detayları ve kullanım yerine uygun yüzey işlemi (yağ, vernik, dış mekân koruyucusu) çatlama ve çarpılma riskini azaltır.</p>"),
        ("Ticari mekânlarda özel üretim",
         "<p>Restoran masaları, bar tezgâhları ve banko gibi kalemlerde dayanıklılık, temizlik kolaylığı ve metal-ahşap-taş birleşimleri birlikte düşünülmelidir. Atölyede ön montaj yaparak sahada sürpriz yaşanmasını önlüyoruz.</p>"),
    ],
    faq=[("Tek parça veya az adetli üretim yapıyor musunuz?", "Proje kapsamında tek parça özel üretimler de yapıyoruz; ancak önceliğimiz ticari ve otel projeleridir."),
         ("Hangi ahşap türleriyle çalışıyorsunuz?", "Kullanım yerine göre meşe, ceviz, iroko ve benzeri türlerle çalışıyoruz; tür seçimi dayanım, görünüm ve tedarik edilebilirliğe göre yapılır."),
         ("Dış mekân masası için hangi ahşap uygun?", "Doğal dayanımı yüksek sert ağaçlar (ör. iroko, tik) ve dış mekân sınıfı yüzey koruması önerilir.")],
    related=["otel-mobilyalari", "otel-sabit-mobilyalari", "restoran-renovasyonu", "iroko-decking", "villa-renovasyonu", "ticari-mekan-tasarimi"])

add(slug="malzeme-tedariki", group="Mobilya & Üretim", name="Malzeme Tedariki", img="workshop", en=None,
    title="Proje Malzeme Tedariki | Otel ve Ticari Projeler İçin — KADRAN",
    desc="Otel ve ticari projeler için malzeme tedariki: şartnameye uygun ürün seçimi, eşdeğer analizi, numune onayı, lojistik ve sahaya teslim planlaması.",
    h1="Proje Malzeme Tedariki", card="Şartnameye uygun ürün, eşdeğer analizi ve sahaya zamanında teslim için tedarik yönetimi.",
    lead="Bir renovasyonun takvimini çoğu zaman en uzun tedarik süreli kalem belirler. Malzeme tedarikini proje başında planlıyor; şartnameye uygunluk, maliyet ve teslim süresini birlikte değerlendirerek proje bütçesini optimize etmeye çalışıyoruz.",
    scope=["Şartname ve metraj analizi", "Eşdeğer ürün karşılaştırması", "Numune ve teknik föy onayı", "Uzun tedarik süreli kalemlerin erken siparişi",
           "Yurt içi ve uluslararası tedarik seçenekleri", "Lojistik, depolama ve sahaya etaplı sevkiyat", "Teslim kontrolü ve hasar yönetimi"],
    sections=[
        ("Maliyet optimizasyonu nasıl yapılır?",
         "<p>Aynı performansı sağlayan alternatif ürünler, farklı tedarik kaynakları ve toplu alım seçenekleri karşılaştırılır. Eşdeğer önerileri her zaman teknik föy ve numune ile sunar, onayınız olmadan şartnameden sapmayız.</p>"),
        ("Uluslararası tedarik",
         "<p>Global malzeme tedarik ağımızı geliştirme yaklaşımıyla, projeye uygun olduğunda farklı ülkelerden malzeme temini değerlendirilir. Dış ticaret ve uluslararası tedarik tarafında ayrı bir ticari organizasyon olan Global Innovation Distribution (GID) ile iş birliği imkânı bulunmaktadır. İthalat süreçlerinde gümrük, belge ve süre etkileri teklif aşamasında açıkça belirtilir.</p>"),
        ("Ahşapta yasal kaynak",
         "<p>Iroko ve diğer tropikal sert ağaçlarda yasal kaynaklı ve izlenebilir tedarik önemlidir. Talep edilmesi halinde tedarikçinin menşe ve sertifika belgelerini (ör. FSC veya PEFC zincirleme gözetim belgeleri, mevcutsa) proje dosyasına ekliyoruz.</p>"),
    ],
    faq=[("Yalnızca malzeme tedariki için çalışıyor musunuz?", "Öncelikle tasarım veya uygulamasını üstlendiğimiz projelerde tedarik yapıyoruz; büyük ölçekli projelerde yalnızca tedarik talepleri ayrıca değerlendirilir."),
         ("Iroko kereste tedarik ediyor musunuz?", "Iroko decking ve uygulama projelerimiz kapsamında tedarik ediyoruz. Miktar hesabı için <a href=\"/araclar/iroko-decking-hesaplayici/\">iroko decking hesaplayıcı</a>yı kullanabilirsiniz."),
         ("Eşdeğer ürün önerisi kaliteyi düşürür mü?", "Eşdeğer, yalnızca teknik değerleri ve görünümü şartnameyi karşıladığında ve sizin onayınızla uygulanır.")],
    related=["anahtar-teslim-otel-renovasyonu", "proje-yonetimi", "iroko-decking", "otel-mobilyalari", "otel-renovasyonu", "anahtar-teslim-projeler"])

# ======================================================================= AHŞAP
add(slug="iroko-decking", group="Ahşap Uygulamaları", name="Iroko Decking", img="pooldeck", en="en/iroko-decking", woodcard=True,
    title="Iroko Decking | Tedarik, Alt Konstrüksiyon ve Montaj — KADRAN",
    desc="Otel, villa ve marina projeleri için iroko decking: kereste seçimi, alt konstrüksiyon, gizli veya vidalı montaj, yağlama ve bakım. Miktar hesaplayıcı ile teklif alın.",
    h1="Iroko Decking Uygulaması", card="Sert ağaç iroko ile dış mekân zemini: tedarik, alt konstrüksiyon, montaj ve bakım.",
    lead="Iroko (Milicia excelsa), Batı ve Orta Afrika kökenli, dış mekânda doğal dayanımı yüksek bir sert ağaçtır. Havuz çevresi, teras, iskele ve yürüyüş yollarında sıcak rengi ve stabil yapısı nedeniyle tercih edilir. Tedarikten montaja ve bakıma kadar tüm süreci yürütüyoruz.",
    scope=["Uygulama alanı keşfi ve metraj", "Kereste seçimi (kalınlık, genişlik, yüzey profili)", "Alt konstrüksiyon: ahşap, alüminyum veya ayarlı ayak sistemleri",
           "Gizli klips veya paslanmaz vida ile montaj", "Havuz kenarı ve basamak detayları", "Yağlama ve koruyucu uygulama", "Periyodik bakım ve yenileme"],
    sections=[
        ("Iroko neden dış mekânda tercih edilir?",
         "<ul><li>Doğal dayanıklılığı yüksektir; çürüme ve böceklere karşı dirençlidir (kaynaklarda genellikle dayanıklı–çok dayanıklı sınıfta gösterilir).</li>"
         "<li>Boyutsal kararlılığı iyidir; nem değişiminde çalışması görece sınırlıdır.</li>"
         "<li>Altın-kahve tonundadır; zamanla koyulaşır, bakım yapılmazsa gümüş griye döner.</li>"
         "<li>Tik ağacına göre genellikle daha erişilebilir bir alternatiftir. Karşılaştırma: <a href=\"/blog/iroko-ve-teak-farki/\">Iroko ve teak arasındaki farklar</a>.</li></ul>"),
        ("Doğru detay, uzun ömür",
         "<p>Decking'in ömrünü malzeme kadar detay belirler:</p>"
         "<table class=\"tbl\"><thead><tr><th>Detay</th><th>Neden önemli</th></tr></thead><tbody>"
         "<tr><td>Tahtalar arası derz (genellikle 5–8 mm)</td><td>Suyun akması, ahşabın genleşmesi ve kirin temizlenmesi</td></tr>"
         "<tr><td>Kiriş aralığı (tahta kalınlığına göre)</td><td>Esneme ve titreşimi sınırlar; kalın tahtada aralık artabilir</td></tr>"
         "<tr><td>Alt havalandırma</td><td>Alt yüzeyin kuruması, çarpılma ve çürümenin önlenmesi</td></tr>"
         "<tr><td>Paslanmaz bağlantı (kıyıda A4 sınıfı)</td><td>Korozyon ve iroko taninleriyle lekelenmenin önlenmesi</td></tr>"
         "<tr><td>Uç kesitlerin mühürlenmesi</td><td>Uç çatlaklarını azaltır</td></tr></tbody></table>"),
        ("Miktar ve teklif",
         "<p>Alanınızı, tahta ölçüsünü ve alt konstrüksiyon tercihinizi girerek gereken m³ miktarını <a href=\"/araclar/iroko-decking-hesaplayici/\">iroko decking hesaplayıcı</a> ile tahmin edebilir, sonucu doğrudan teklif talebinize ekleyebilirsiniz.</p>"),
    ],
    faq=[("Iroko decking kaç yıl dayanır?", "Ömür; detay kalitesine, alt havalandırmaya, iklim koşullarına ve bakıma bağlıdır. Doğru uygulanmış ve bakımı yapılan iroko decking uzun yıllar kullanılır; kesin bir süre taahhüdü yerine bakım planı ile birlikte değerlendirme yapıyoruz."),
         ("Iroko ilk yıllarda renk değiştirir mi?", "Evet. Kesimden sonra açık tonludur, gün ışığıyla birkaç ay içinde koyulaşır. Yağlanmazsa zamanla gümüş griye döner; bu doğal bir süreçtir ve dayanımı doğrudan azaltmaz."),
         ("Gizli montaj mı vidalı montaj mı?", "Gizli klips sistemleri temiz bir yüzey verir; vidalı montaj ise bakım ve tahta değişimini kolaylaştırır. Havuz çevresinde vida başlarının yüzeyden gömülü olması gerekir."),
         ("Iroko kesimi sağlık açısından dikkat gerektirir mi?", "Iroko tozu bazı kişilerde hassasiyet yapabilir; atölye ve sahada kesim sırasında toz emme ve kişisel koruyucu ekipman kullanılmalıdır.")],
    related=["havuz-kenari-decking", "marina-decking", "ahsap-pergola", "ahsap-bakim-ve-yenileme", "ahsap-cephe-kaplama", "otel-dis-mekan-tasarimi"])

add(slug="havuz-kenari-decking", group="Ahşap Uygulamaları", name="Havuz Kenarı Decking", img="pooldeck", en=None, woodcard=True,
    title="Havuz Kenarı ve Otel Havuz Decking | Iroko Uygulama — KADRAN",
    desc="Otel ve villa havuzları için ahşap decking: kaymazlık, klor ve tuzlu suya dayanım, havuz taşı birleşimi, drenaj ve çıplak ayakla kullanıma uygun detaylar.",
    h1="Havuz Kenarı Decking", card="Klorlu ve tuzlu suya, yoğun güneşe ve çıplak ayak kullanımına uygun havuz çevresi.",
    lead="Havuz çevresi, decking'in en zorlu kullanıldığı yerdir: sürekli ıslanma, klor veya tuzlu su, yoğun güneş ve çıplak ayak. Bu nedenle tür seçimi, yüzey profili, drenaj ve bağlantı detayları havuz kenarında ayrıca önem kazanır.",
    scope=["Havuz çevresi kot ve drenaj analizi", "Havuz taşı / ızgara ile birleşim detayları", "Kaymazlığa uygun yüzey seçimi", "Alt konstrüksiyon ve su yalıtımı ile ilişki",
           "Gömme vida veya gizli klips montaj", "Şezlong alanları ve basamaklar", "Sezon öncesi bakım"],
    sections=[
        ("Havuz kenarında dikkat edilmesi gerekenler",
         "<ul><li><strong>Kayma:</strong> Islak yüzeyde kayma direncini artıran yüzey profilleri veya fırçalı yüzeyler; düzenli temizlikle yosun ve biyofilm kontrolü.</li>"
         "<li><strong>Isınma:</strong> Açık tonlu ve yoğunluğu uygun türler çıplak ayakta daha konforludur; renk tercihi bunu etkiler.</li>"
         "<li><strong>Kıymık:</strong> Kenar pahları ve düzenli bakım kıymık riskini azaltır.</li>"
         "<li><strong>Su:</strong> Havuz suyunun decking altına yönlenmemesi için eğim ve drenaj çözülmelidir.</li></ul>"),
        ("Otel havuzlarında iş programı",
         "<p>Havuz çevresi işleri genellikle havuz bakım dönemleriyle birlikte, sezon açılışından önce yapılır. Mevcut decking yenileniyorsa sağlam alt konstrüksiyonun korunup korunamayacağı keşifte belirlenir.</p>"),
    ],
    faq=[("Tuzlu su havuzlarında iroko kullanılır mı?", "Evet; bu durumda bağlantı elemanlarının paslanmaz çelik A4 (316) sınıfında olması ve düzenli tatlı su ile yıkama önerilir."),
         ("Havuz decking'i ne sıklıkla yağlanmalı?", "Renk korunmak isteniyorsa yoğun kullanılan otel havuzlarında yılda en az bir, tercihen iki kez bakım yağı uygulanması önerilir."),
         ("Kompozit decking daha mı iyi?", "Kompozitler bakım ihtiyacını azaltır ancak güneşte ısınma, görünüm ve tamir edilebilirlik açısından farklıdır. Seçimi kullanım ve beklentiye göre birlikte yaparız.")],
    related=["iroko-decking", "otel-dis-mekan-tasarimi", "ahsap-bakim-ve-yenileme", "ahsap-pergola", "villa-renovasyonu", "otel-renovasyonu"])

add(slug="ahsap-pergola", group="Ahşap Uygulamaları", name="Ahşap Pergola ve Veranda", img="pergola", en=None, woodcard=True,
    title="Ahşap Pergola ve Veranda | Otel ve Restoran Terasları — KADRAN",
    desc="Otel, restoran ve villa terasları için ahşap pergola ve veranda: statik tasarım, rüzgâr yükü, masif ahşap konstrüksiyon, gölgelendirme ve montaj.",
    h1="Ahşap Pergola ve Veranda", card="Rüzgâr ve güneşe göre tasarlanan, statik hesabı yapılmış masif ahşap gölgelendirme.",
    lead="Pergola, dış mekânda gölge sağlarken terasa mimari bir çerçeve de kazandırır. Otel ve restoran pergolalarını; rüzgâr yükü, güneş açısı, yağmur suyu yönetimi ve masa düzenine göre tasarlayıp üretiyor ve monte ediyoruz.",
    scope=["Yerinde ölçü ve güneş/rüzgâr analizi", "Pergola ve veranda tasarımı", "Statik hesap ve bağlantı detayları (yetkili mühendis koordinasyonu)", "Masif veya lamine ahşap konstrüksiyon",
           "Çıta, tente veya cam örtü seçenekleri", "Aydınlatma ve ısıtıcı entegrasyonu", "Montaj ve yüzey koruma"],
    sections=[
        ("Rüzgâr ve statik",
         "<p>Kıyı bölgelerinde pergolalar ciddi rüzgâr yüklerine maruz kalır. Kolon kesitleri, ankraj ve bağlantılar statik hesaba dayanmalıdır; örtü olarak tente veya cam kullanılacaksa yükler büyük ölçüde artar. Statik projeler yetkili inşaat mühendisi tarafından hazırlanır.</p>"),
        ("Gölgeyi tasarlamak",
         "<p>Çıta aralığı, yönü ve yüksekliği, günün farklı saatlerinde zemine düşen gölgeyi belirler. Restoran terasında öğle ve akşam servis saatlerinin gölge ihtiyacı farklıdır; çizim aşamasında bunu güneş açılarıyla kontrol ederiz.</p>"),
        ("Malzeme",
         "<p>Dış mekâna dayanıklı sert ağaçlar veya uygun şekilde emprenye edilmiş, lamine ahşap kesitler kullanılır. Bağlantı elemanları paslanmaz çelik veya galvanizli olmalı, ahşabın su tutmasını önleyen detaylar uygulanmalıdır.</p>"),
    ],
    faq=[("Otel pergolası için izin gerekir mi?", "Yapının imar durumu, kalıcı/sökülebilir olması ve örtü tipine göre belediye izni gerekebilir; tescilli yapılarda kurul onayı aranır. Proje başında birlikte kontrol ederiz."),
         ("Pergolaya kapanabilir örtü eklenebilir mi?", "Evet; tente, cam veya bioklimatik panel seçenekleri pergolanın statiği buna göre tasarlanarak uygulanabilir."),
         ("Ahşap pergola ne sıklıkla bakım ister?", "Güneş ve yağmura doğrudan maruz kalan yüzeylerde yıllık kontrol ve gerektiğinde koruyucu yenileme önerilir.")],
    related=["otel-dis-mekan-tasarimi", "iroko-decking", "restoran-renovasyonu", "ahsap-bakim-ve-yenileme", "ahsap-cephe-kaplama", "villa-renovasyonu"])

add(slug="ahsap-cephe-kaplama", group="Ahşap Uygulamaları", name="Ahşap Cephe Kaplama", img="konut", en=None,
    title="Ahşap Cephe Kaplama | Havalandırmalı Cephe ve Ahşap Çıta — KADRAN",
    desc="Otel, villa ve ticari yapılar için ahşap cephe kaplama: havalandırmalı cephe detayı, çıta ve panel sistemleri, yangın ve bakım planlaması, uygulama.",
    h1="Ahşap Cephe Kaplama", card="Havalandırmalı detayla uygulanan, bakım planı baştan yapılmış ahşap çıta ve panel cepheler.",
    lead="Ahşap cephe, yapıya sıcak ve doğal bir karakter kazandırır; ancak uzun ömür için doğru tür, havalandırmalı alt konstrüksiyon ve gerçekçi bir bakım planı gerektirir. Tasarım, üretim ve montajı birlikte yürütüyoruz.",
    scope=["Cephe tasarımı ve çıta/panel kurgusu", "Tür ve yüzey işlemi seçimi", "Havalandırmalı alt konstrüksiyon", "Su yalıtımı membranı ve böcek teli detayları",
           "Pencere, köşe ve parapet birleşimleri", "Paslanmaz bağlantılar", "Montaj ve bakım planı"],
    sections=[
        ("Havalandırmalı cephe neden şart?",
         "<p>Kaplamanın arkasında hava boşluğu bırakmak, ahşabın her iki yüzünün de kurumasını sağlar ve nem birikmesini önler. Alt ve üst açıklıklar böcek teliyle korunur, yapı yüzeyi su yalıtım membranıyla kaplanır.</p>"),
        ("Yangın gereklilikleri",
         "<p>Bina yüksekliği, kullanım sınıfı ve kaçış yolları, ahşap cephe kullanımında Binaların Yangından Korunması Hakkında Yönetmelik kapsamındaki sınırlamalara tabidir. Gerekli durumlarda yangın geciktirici işlemli ürünler ve yangın bariyeri detayları uygulanır; uygunluk projesi aşamasında kontrol edilir.</p>"),
        ("Grileşme: bakım mı, kabul mü?",
         "<p>Bakımsız bırakılan ahşap cephe zamanla gümüş griye döner. Bu doğal patinayı kabul etmek bakım yükünü azaltır; özgün rengin korunması isteniyorsa periyodik yüzey bakımı planlanmalıdır. Kararı tasarım aşamasında vermek, cephenin zamanla düzensiz görünmesini önler.</p>"),
    ],
    faq=[("Ahşap cephe kaplama kıyı otellerinde kullanılabilir mi?", "Evet; doğru tür, paslanmaz bağlantı ve havalandırmalı detayla kullanılabilir. Tuz ve UV etkisi bakım periyodunu kısaltabilir."),
         ("Mevcut binaya ahşap cephe uygulanabilir mi?", "Mevcut cephenin taşıma kapasitesi ve yalıtım durumu kontrol edilerek uygulanabilir; bu bir cephe renovasyonu olarak planlanır."),
         ("Ahşap mı, ahşap görünümlü kompozit mi?", "Kompozit ve alüminyum ahşap görünümlü ürünler bakım ihtiyacını azaltır; doğal ahşap ise doku ve karakter açısından farklıdır. Karar, bakım kapasitesi ve yangın gereklerine göre verilmelidir.")],
    related=["otel-cephe-renovasyonu", "ahsap-pergola", "iroko-decking", "ahsap-bakim-ve-yenileme", "villa-renovasyonu", "mimari-proje"])

add(slug="marina-decking", group="Ahşap Uygulamaları", name="Marina Decking", img="marina", en=None, woodcard=True,
    title="Marina Decking ve İskele Ahşap Kaplama | Iroko — KADRAN",
    desc="Marina, iskele ve yüzer platformlar için ahşap decking: deniz ortamına uygun tür ve bağlantılar, yüksek trafik, bakım ve yenileme uygulamaları.",
    h1="Marina ve İskele Decking", card="Deniz suyu, yoğun yürüyüş trafiği ve tuzlu hava için tasarlanan iskele zemini.",
    lead="Marina ve iskele decking'i; deniz suyu sıçraması, tuzlu hava, yoğun yaya trafiği ve sürekli nem altında çalışır. Bu ortamda tür seçimi, bağlantı elemanlarının korozyon sınıfı ve yenilenebilir detaylar belirleyicidir.",
    scope=["Mevcut iskele zemini tespiti", "Taşıyıcı sisteme uygun decking detayı", "Deniz ortamına uygun tür seçimi", "A4 (316) paslanmaz bağlantılar",
           "Kaymazlık ve yüzey profili", "Etaplı yenileme (iskele kullanımda iken)", "Bakım ve parça değişim planı"],
    sections=[
        ("Deniz ortamında ahşap",
         "<p>Iroko gibi doğal dayanımı yüksek sert ağaçlar iskele zeminlerinde kullanılır. Deniz canlılarının etkisinin yoğun olduğu su altı ve dalga bölgesindeki taşıyıcı elemanlar ise ayrı malzeme ve mühendislik değerlendirmesi gerektirir; bu elemanların tasarımı yetkili mühendislerce yapılmalıdır.</p>"),
        ("Kullanımı durdurmadan yenileme",
         "<p>Marina iskeleleri genellikle tamamen kapatılamaz. Yenilemeyi iskele bölümlerine ayırarak, tekne hareketlerini ve işletme planını gözeterek etaplı yürütüyoruz.</p>"),
    ],
    faq=[("Marina decking'te hangi vida kullanılmalı?", "Deniz ortamında paslanmaz çelik A4 (316) sınıfı bağlantı elemanları önerilir; daha düşük sınıflar kısa sürede korozyona uğrayabilir."),
         ("Yüzer iskelelere decking uygulanır mı?", "Yüzer platformların taşıyıcı sistemine uygun hafiflikte ve bağlantı detayında decking uygulanabilir; sistem üreticisinin talimatlarına göre çalışılır."),
         ("Göcek'te çalışıyor musunuz?", "Evet; bölgeye özgü notlar için <a href=\"/mugla/gocek/marina-decking/\">Göcek marina decking</a> sayfasına bakabilirsiniz.")],
    related=["iroko-decking", "havuz-kenari-decking", "ahsap-bakim-ve-yenileme", "otel-dis-mekan-tasarimi", "malzeme-tedariki", "proje-yonetimi"])

add(slug="ahsap-bakim-ve-yenileme", group="Ahşap Uygulamaları", name="Ahşap Bakım ve Yenileme", img="pooldeck", en=None, woodcard=True,
    title="Ahşap Decking ve Pergola Bakımı, Yenileme | Oteller İçin — KADRAN",
    desc="Otel ve resortlarda ahşap decking, pergola ve cephe bakımı: temizlik, zımpara, yağlama, hasarlı tahta değişimi ve sezon öncesi bakım planı.",
    h1="Ahşap Bakım ve Yenileme", card="Sezon öncesi temizlik, zımpara, yağlama ve hasarlı tahta değişimi.",
    lead="Ahşap dış mekân uygulamalarının ömrü ve görünümü bakımla doğrudan ilişkilidir. Otel ve resortlar için sezon öncesi bakım, onarım ve yenileme işlerini planlı bir program olarak sunuyoruz.",
    scope=["Durum tespiti ve hasar haritası", "Derin temizlik ve kir/yosun giderme", "Zımpara ve yüzey yenileme", "Koruyucu yağ veya dış cephe koruyucu uygulaması",
           "Hasarlı tahta ve çıta değişimi", "Gevşemiş vida ve bağlantıların yenilenmesi", "Yıllık bakım planı"],
    sections=[
        ("Bakım ne zaman yapılmalı?",
         "<p>Kıyı otellerinde en uygun dönem, yağışların azaldığı ve sezon açılışından önceki aylardır. Yağ uygulaması için ahşabın kuru olması ve uygulama sonrası yağmur almaması gerekir; bu nedenle iş programı hava tahminiyle birlikte esnek tutulur.</p>"),
        ("Tipik bakım döngüsü",
         "<ol><li>Yüzey temizliği ve uygun temizleyiciyle kir ve gri tabakanın alınması</li><li>Gerekiyorsa zımpara ve kıymık kontrolü</li>"
         "<li>Hasarlı parçaların değiştirilmesi, bağlantıların kontrolü</li><li>Koruyucu yağın üreticinin talimatına uygun kat sayısında uygulanması</li></ol>"),
    ],
    faq=[("Grileşmiş iroko eski rengine döner mi?", "Uygun temizleyici ve zımpara ile yüzeydeki gri tabaka alınıp yağlandığında sıcak tonuna büyük ölçüde geri döner."),
         ("Bakım için ne kadar yağ gerekir?", "Ürünün sarfiyat değerine, ahşabın emiciliğine ve kat sayısına bağlıdır. Ön tahmin için <a href=\"/araclar/iroko-decking-hesaplayici/\">hesaplayıcıdaki</a> yağ seçeneğini kullanabilirsiniz."),
         ("Bakım sözleşmesi yapıyor musunuz?", "Evet; yıllık periyodik bakım planı proje bazında teklif edilir.")],
    related=["iroko-decking", "havuz-kenari-decking", "ahsap-pergola", "marina-decking", "ahsap-cephe-kaplama", "otel-dis-mekan-tasarimi"])

# ======================================================================= MİMARİ & TİCARİ
add(slug="mimari-proje", group="Mimari & Ticari", name="Mimari Proje", img="villa", en=None,
    title="Mimari Proje | Konseptten Uygulama Projesine — KADRAN",
    desc="Otel, ticari yapı ve villa projeleri için mimari proje hizmeti: konsept, avan, ruhsat ve uygulama projeleri, disiplinler arası koordinasyon.",
    h1="Mimari Proje", card="Konsept, avan, ruhsat ve uygulama projeleri; mühendislik disiplinleriyle koordinasyon.",
    lead="Mimari proje, yatırımın fizibilitesinden uygulama detayına kadar tüm kararların zeminidir. Otel ve ticari yapılarda işletme senaryosunu, maliyeti ve uygulanabilirliği tasarımın en başından hesaba katıyoruz.",
    scope=["İhtiyaç programı ve fizibiliteye destek", "Konsept ve avan proje", "Ruhsat projeleri ve belediye süreci koordinasyonu", "Uygulama projeleri ve detaylar",
           "Statik, mekanik ve elektrik projeleriyle koordinasyon", "3B görselleştirme", "Metraj ve teknik şartname", "Şantiye sürecinde proje desteği"],
    sections=[
        ("Otel projelerinde mimari kararlar",
         "<p>Oda modülü, kat planı verimliliği, servis ve misafir sirkülasyonunun ayrılması, mutfak ve depo ilişkileri, teknik hacimler ve gelecekteki renovasyonlara uygun esneklik; bir otelin işletme maliyetini yıllarca etkiler. Bu kararları işletme ve teknik ekiple birlikte veriyoruz.</p>"),
        ("Tasarım ile uygulama arasındaki köprü",
         "<p>Üretim ve uygulama ekibimizle aynı organizasyonda çalışmak, çizimde kalan detayların sahada gerçekçi olmasını sağlar. Uygulama projelerini üretim çizimine ve metraja kolayca dönüşecek şekilde hazırlıyoruz.</p>"),
    ],
    faq=[("Ruhsat süreçlerini siz mi yürütüyorsunuz?", "Ruhsat projelerini hazırlıyor ve süreç boyunca koordinasyon sağlıyoruz; imza ve başvuru yetkileri mevzuattaki yetkili meslek insanları ve yapı sahibi üzerinden yürür."),
         ("Sadece konsept çalışma yapıyor musunuz?", "Yatırım kararı öncesi konsept ve fizibilite çalışmaları ayrı bir hizmet olarak verilebilir."),
         ("3B görselleştirme dahil mi?", "Konsept ve sunum aşamalarında 3B görselleştirme hazırlıyoruz; kapsamı teklifte belirtilir.")],
    related=["ic-mimarlik", "otel-ic-mimari", "anahtar-teslim-projeler", "otel-restorasyonu", "proje-yonetimi", "ticari-mekan-tasarimi"])

add(slug="ic-mimarlik", group="Mimari & Ticari", name="İç Mimarlık", img="ofis", en=None,
    title="İç Mimarlık | Ticari ve Konut Projeleri İçin İç Mekân Tasarımı — KADRAN",
    desc="Ofis, restoran, mağaza ve villa projeleri için iç mimari tasarım: mekân kurgusu, malzeme, aydınlatma, özel mobilya ve uygulama projeleri.",
    h1="İç Mimarlık", card="Mekân kurgusundan malzeme ve aydınlatmaya, uygulamaya hazır iç mimari projeler.",
    lead="İç mimarlıkta iyi bir sonuç; kullanıcı ihtiyacını doğru okuyan bir mekân kurgusu, gerçekçi bir malzeme bütçesi ve uygulanabilir detaylarla elde edilir. Ticari ve konut projelerinde tasarımı uygulama ve özel üretimle birlikte planlıyoruz.",
    scope=["Mekân analizi ve programlama", "Konsept tasarım ve moodboard", "Plan, kesit ve görünüşler", "Malzeme, renk ve aydınlatma tasarımı",
           "Özel mobilya tasarımı", "Uygulama projeleri ve detaylar", "Metraj ve şartname", "Uygulama denetimi"],
    sections=[
        ("Ticari iç mekânda tasarım = işletme verimi",
         "<p>Bir restoranın masa düzeni, bir ofisin toplantı-odaklanma alanları dengesi ya da bir mağazanın müşteri akışı doğrudan işletme performansını etkiler. Tasarımı bu ölçütlerle test ediyoruz.</p>"),
        ("Hizmet verdiğimiz alanlar",
         "<p>Otel ve hospitality projeleri için <a href=\"/otel-ic-mimari/\">otel iç mimarisi</a> sayfamıza bakabilirsiniz. Ticari projeler: <a href=\"/ticari-mekan-tasarimi/\">ticari mekân tasarımı</a>, <a href=\"/restoran-renovasyonu/\">restoran ve kafe</a>; konut: <a href=\"/villa-renovasyonu/\">villa renovasyonu</a>.</p>"),
    ],
    faq=[("İç mimari tasarım ücreti nasıl belirlenir?", "Alan büyüklüğü, proje aşamaları (konsept, uygulama, denetim) ve detay seviyesine göre belirlenir; teklifte aşama bazlı gösterilir."),
         ("Uygulamayı da siz mi yapıyorsunuz?", "Evet; tasarım ve uygulamayı birlikte veya ayrı ayrı üstlenebiliyoruz."),
         ("Mevcut mobilyaları projeye dahil edebilir miyiz?", "Evet; korunacak kalemler envanterlenip tasarıma dahil edilir.")],
    related=["otel-ic-mimari", "ticari-mekan-tasarimi", "restoran-renovasyonu", "villa-renovasyonu", "ozel-olcu-mobilya", "mimari-proje"])

add(slug="anahtar-teslim-projeler", group="Mimari & Ticari", name="Anahtar Teslim Projeler", img="villa-dusk", en=None,
    title="Anahtar Teslim Ticari Projeler | Tasarım ve Uygulama — KADRAN",
    desc="Restoran, ofis, mağaza, villa ve otel projelerinde anahtar teslim hizmet: tasarım, tedarik, özel üretim, uygulama ve teslimin tek sözleşmede yönetimi.",
    h1="Anahtar Teslim Projeler", card="Ticari mekân ve villa projelerinde tasarımdan teslime tek sorumlu.",
    lead="Anahtar teslim projelerde işveren; tasarım, tedarik, imalat ve uygulama için tek muhatapla çalışır. Kapsamı, kalite seviyesini ve takvimi baştan tanımlayıp tek proje yönetimi altında teslim ediyoruz.",
    scope=["Keşif, kapsam ve bütçe çerçevesi", "Tasarım ve uygulama projeleri", "Teknik şartname ve metraj", "Malzeme tedariki", "Özel üretim mobilya ve ahşap",
           "Saha uygulaması ve taşeron koordinasyonu", "Test, temizlik ve teslim"],
    sections=[
        ("Hangi projeler için uygun?",
         "<p>Restoran ve kafe açılışları, ofis taşınmaları, mağaza yenilemeleri, villa renovasyonları ve otel projeleri. Otel projelerine özel model için: <a href=\"/anahtar-teslim-otel-renovasyonu/\">anahtar teslim otel renovasyonu</a>.</p>"),
        ("Şeffaf maliyet yönetimi",
         "<p>Bütçeyi kalem bazında açıyor, değişiklik taleplerinin maliyet ve süre etkisini uygulamadan önce yazılı olarak paylaşıyoruz. Böylece projenin sonunda sürpriz bir bütçe farkıyla karşılaşma riski azalır.</p>"),
    ],
    faq=[("Anahtar teslim projede tasarım değişikliği yapılabilir mi?", "Evet; değişiklikler yazılı değişiklik kaydıyla, maliyet ve süre etkisi onaylandıktan sonra uygulanır."),
         ("Ödeme planı nasıl olur?", "Genellikle iş programındaki aşamalara bağlı hak ediş planı uygulanır; detaylar sözleşmede belirlenir."),
         ("Garanti veriyor musunuz?", "Uygulama ve ürünlere ilişkin garanti koşulları sözleşmede ve teslim dosyasında yazılı olarak belirtilir.")],
    related=["anahtar-teslim-otel-renovasyonu", "proje-yonetimi", "restoran-renovasyonu", "ticari-mekan-tasarimi", "villa-renovasyonu", "malzeme-tedariki"])

add(slug="restoran-renovasyonu", group="Mimari & Ticari", name="Restoran ve Kafe Renovasyonu", img="cafe", en=None,
    title="Restoran ve Kafe Renovasyonu | Tasarım ve Anahtar Teslim — KADRAN",
    desc="Restoran, kafe ve otel restoranları için renovasyon: mekân kurgusu, bar ve servis alanları, özel üretim mobilya, teras ve pergola, kısa kapanışla uygulama.",
    h1="Restoran ve Kafe Renovasyonu", card="Kapalı kalınan günleri azaltan, servis akışını iyileştiren restoran yenilemesi.",
    lead="Restoran renovasyonunda her kapalı gün ciro kaybıdır. Tasarımı servis akışı ve masa verimliliği üzerinden kuruyor, mobilya ve ahşap işlerini önceden üreterek sahadaki süreyi kısaltmayı hedefliyoruz.",
    scope=["Mekân kurgusu ve masa planı", "Bar, servis ve paso alanları", "Özel üretim masa, banket ve bar tezgâhı", "Duvar, zemin ve akustik çözümler",
           "Aydınlatma tasarımı", "Teras, pergola ve dış mekân", "Mutfak ekipman tedarikçisiyle koordinasyon", "Kısa kapanışlı uygulama planı"],
    sections=[
        ("Servis akışından başlayan tasarım",
         "<p>Mutfak çıkışı, garson güzergâhı, bar konumu, kasa ve bekleme alanı arasındaki ilişki; hem misafir deneyimini hem personel verimini belirler. Yeni yerleşimi mevcut tesisat noktalarını da gözeterek kurarız.</p>"),
        ("Otel restoranları",
         "<p>Otel restoranlarında kahvaltı, a la carte ve özel etkinlik kullanımlarının aynı mekânda çözülmesi gerekebilir. Esnek masa düzenleri ve bölünebilir alanlar bu çok işlevliliği destekler. Ayrıntılı bilgi: <a href=\"/otel-renovasyonu/\">otel renovasyonu</a>.</p>"),
    ],
    faq=[("Restoran kaç günde yenilenir?", "Kapsama ve ön üretim oranına göre değişir. Ruhsat ve tesisat değişikliği gerektirmeyen yüzey ve mobilya yenilemeleri, gerektirenlere göre çok daha kısa sürede tamamlanabilir."),
         ("Mutfak tasarımı da yapıyor musunuz?", "Endüstriyel mutfak ekipman planlamasını uzman tedarikçilerle koordineli yürütüyoruz; mimari ve tesisat altyapısını biz hazırlıyoruz."),
         ("Teras için pergola yapıyor musunuz?", "Evet; bkz. <a href=\"/ahsap-pergola/\">ahşap pergola ve veranda</a>.")],
    related=["ticari-mekan-tasarimi", "ozel-olcu-mobilya", "ahsap-pergola", "ic-mimarlik", "anahtar-teslim-projeler", "otel-renovasyonu"])

add(slug="ofis-renovasyonu", group="Mimari & Ticari", name="Ofis Renovasyonu", img="ofis", en=None,
    title="Ofis Renovasyonu | Kurumsal Ofis Yenileme ve Uygulama — KADRAN",
    desc="Kurumsal ofis renovasyonu: çalışma düzeni analizi, yerleşim planı, akustik, aydınlatma, özel üretim mobilya ve hafta sonu etaplarıyla kesintisiz uygulama.",
    h1="Ofis Renovasyonu", card="Çalışma düzenini bozmadan, etaplı ve ön üretim ağırlıklı ofis yenilemesi.",
    lead="Ofis renovasyonunda en büyük maliyet çoğu zaman görünmeyendir: kesintiye uğrayan iş. Yerleşimi ekiplerin çalışma biçimine göre kuruyor, mobilya ve ahşap işlerini atölyede önceden üreterek sahadaki süreyi kısaltıyoruz.",
    scope=["Mevcut durum analizi, rölöve ve kullanıcı ihtiyaç programı", "Yerleşim planı: açık ofis, odak alanları, toplantı odaları", "Akustik çözümler ve bölme sistemleri",
           "Aydınlatma, elektrik ve zayıf akım koordinasyonu", "Mekanik tesisat ve iklimlendirme koordinasyonu", "Özel üretim masa, dolap, resepsiyon ve duvar panelleri",
           "Kurumsal kimliğe uygun malzeme ve renk seçimi", "Hafta sonu ve mesai dışı etaplı uygulama", "Taşınma ve geçici yerleşim planı", "Teslim, eksik listesi ve as-built dokümantasyon"],
    sections=[
        ("Çalışma düzeninden başlayan yerleşim",
         "<p>Ekiplerin ne kadar süre masada, ne kadar süre toplantıda ve ne kadar süre sahada geçirdiği; ofiste kaç masa, kaç toplantı odası ve ne kadar odak alanı gerektiğini belirler. Yerleşim planını bu kullanım verisi ve büyüme beklentisi üzerinden kuruyor, mevcut tesisat noktalarını gözeterek gereksiz söküm işlerinden kaçınıyoruz.</p>"),
        ("İş sürekliliği: etaplı uygulama",
         "<p>Kullanılan bir ofiste renovasyon; kat veya bölge bazlı etaplarla, gürültülü işlerin mesai dışına alınmasıyla ve geçici yerleşim planıyla yürütülür. Sabit mobilya, panel ve ahşap işleri atölyede hazırlandığı için sahada yalnızca montaj kalır.</p>"),
        ("Akustik ve aydınlatma",
         "<p>Açık ofislerde konuşma gizliliği ve yankı süresi, toplantı odalarında ses yalıtımı; çalışma alanlarında ise kamaşmayı önleyen, gün ışığıyla dengelenmiş aydınlatma verimliliği doğrudan etkiler. Akustik panelleri ve tavan çözümlerini tasarımın parçası olarak ele alıyoruz.</p>"),
        ("Bina yönetimi ve izinler",
         "<p>Plaza ve iş merkezlerinde çalışma saatleri, yük asansörü kullanımı, yangın algılama ve söndürme sistemine müdahale gibi konular bina yönetiminin onayına tabidir. Taşıyıcı sisteme, cepheye veya kullanım amacına dokunan değişiklikler ayrıca belediye izni gerektirir; kapsamı bu çerçevede birlikte netleştiriyoruz.</p>"),
    ],
    faq=[("Ofis çalışırken renovasyon yapılabilir mi?", "Evet. Kat veya bölge bazlı etaplama, mesai dışı çalışma ve geçici yerleşim planıyla iş sürekliliği korunabilir; uygulanabilirlik kapsam ve binanın kurallarına göre keşifte değerlendirilir."),
         ("Mobilyaları da siz mi üretiyorsunuz?", "Özel ölçü masa, dolap, resepsiyon bankosu ve duvar panelleri gibi sabit ve hareketli mobilyaları projeye özel üretiyoruz; bkz. <a href=\"/ozel-olcu-mobilya/\">özel ölçü mobilya</a>."),
         ("Teklif için ne gerekir?", "Mevcut plan veya rölöve, çalışan sayısı ve büyüme beklentisi, hedef taşınma tarihi ve bina yönetimi kuralları. Keşif sonrası kalem bazlı teklif hazırlanır.")],
    related=["ticari-mekan-tasarimi", "ic-mimarlik", "ozel-olcu-mobilya", "anahtar-teslim-projeler", "proje-yonetimi", "restoran-renovasyonu"])

add(slug="ticari-mekan-tasarimi", group="Mimari & Ticari", name="Ticari Mekân Tasarımı", img="ofis", en=None,
    title="Ticari Mekân Tasarımı | Ofis, Mağaza ve Showroom — KADRAN",
    desc="Ofis, mağaza, showroom ve hizmet alanları için ticari mekân tasarımı ve uygulaması: marka kimliği, akış, malzeme ve özel üretim mobilya.",
    h1="Ticari Mekân Tasarımı", card="Ofis, mağaza ve showroom için marka odaklı tasarım ve uygulama.",
    lead="Ticari mekân, markanın fiziksel karşılığıdır. Ofis, mağaza ve showroom projelerinde marka kimliğini, kullanıcı akışını ve işletme ihtiyaçlarını aynı tasarım kararında buluşturuyoruz.",
    scope=["Marka ve ihtiyaç analizi", "Mekân kurgusu ve akış", "Ofis: çalışma, toplantı ve sosyal alanlar", "Mağaza: teşhir, kasa ve depo ilişkisi",
           "Özel üretim teşhir ve mobilya", "Aydınlatma ve akustik", "Uygulama ve teslim"],
    sections=[
        ("Ofis projeleri",
         "<p>Odaklanma, iş birliği ve toplantı alanlarının dengesi; akustik konfor, aydınlatma kalitesi ve teknik altyapı esnekliği ofis tasarımının temel ölçütleridir.</p>"),
        ("Mağaza ve showroom",
         "<p>Ürünün öne çıkması, müşteri yolculuğu ve personelin depo-kasa ilişkisi birlikte tasarlanır. Teşhir ünitelerini ürüne ve değişen koleksiyonlara uyumlu, sökülüp yeniden kurulabilir sistemler olarak üretebiliyoruz.</p>"),
    ],
    faq=[("AVM içi mağazalarda çalışıyor musunuz?", "Evet; AVM teknik şartnamelerine ve çalışma saatlerine uygun uygulama planı hazırlıyoruz."),
         ("Ofis taşınmasında süreç nasıl planlanır?", "Kira başlangıcı, mevcut ofisten çıkış tarihi ve teknik altyapı kurulumuna göre geriye doğru iş programı hazırlanır."),
         ("Zincir mağazalar için seri uygulama yapılır mı?", "Standart detay setleri ve ön üretimle çok lokasyonlu uygulamalar planlanabilir.")],
    related=["ic-mimarlik", "restoran-renovasyonu", "ozel-olcu-mobilya", "anahtar-teslim-projeler", "mimari-proje", "proje-yonetimi"])

add(slug="villa-renovasyonu", group="Mimari & Ticari", name="Villa Renovasyonu", img="villa-dusk", en=None,
    title="Villa Renovasyonu | Lüks Konut Yenileme ve Dış Mekân — KADRAN",
    desc="Lüks villa renovasyonu: mimari ve iç mimari yenileme, özel üretim mobilya, iroko decking, havuz çevresi, pergola ve anahtar teslim uygulama.",
    h1="Villa Renovasyonu", card="İç ve dış mekânı birlikte ele alan, özel üretim ağırlıklı lüks konut yenilemesi.",
    lead="Villa renovasyonunda iç mekân, dış mekân ve teknik altyapı birbirinden ayrılamaz. Mimari ve iç mimari yenilemeyi; özel mobilya, havuz çevresi, decking ve pergola işleriyle birlikte tek proje olarak yürütüyoruz.",
    scope=["Mevcut durum ve tesisat tespiti", "Mimari ve iç mimari yenileme projesi", "Mutfak, banyo ve ıslak hacimler", "Özel üretim mobilya ve dolaplar",
           "Havuz çevresi ve iroko decking", "Pergola ve dış mekân yaşam alanları", "Cephe ve doğrama yenileme", "Anahtar teslim uygulama"],
    sections=[
        ("Kıyı villalarında malzeme",
         "<p>Bodrum, Çeşme, Fethiye ve benzeri kıyı bölgelerinde tuz, nem ve UV; doğrama, metal aksam ve dış mekân ahşabının seçimini belirler. Paslanmaz bağlantılar, dış mekân sınıfı yüzey koruması ve havalandırmalı detaylar uzun vadeli bakım maliyetini düşürür.</p>"),
        ("Sezonluk kullanılan villalar",
         "<p>Yazlık villalarda işin kış aylarında tamamlanması ve sezon başında teslim edilmesi gerekir. Uzak takip için düzenli fotoğraflı ilerleme raporu paylaşıyoruz.</p>"),
    ],
    faq=[("Villa renovasyonu için yerinde olmamız gerekir mi?", "Hayır; önemli karar noktalarında onayınızı alıyor, süreci düzenli raporlarla uzaktan takip edilebilir hale getiriyoruz."),
         ("Sadece dış mekân yenilemesi yapıyor musunuz?", "Evet; havuz çevresi, decking ve pergola işleri ayrı bir proje olarak yürütülebilir."),
         ("Bireysel küçük tadilatlar da yapıyor musunuz?", "Odağımız kapsamlı ve yüksek nitelikli projelerdir; küçük ölçekli tadilat talepleri kapasiteye göre değerlendirilir.")],
    related=["iroko-decking", "havuz-kenari-decking", "ahsap-pergola", "ozel-olcu-mobilya", "ic-mimarlik", "anahtar-teslim-projeler"])

add(slug="proje-yonetimi", group="Mimari & Ticari", name="Proje Yönetimi", img="workshop", en=None,
    title="Proje Yönetimi | Renovasyonda Maliyet ve Takvim Kontrolü — KADRAN",
    desc="Otel ve ticari projelerde proje yönetimi: iş programı, maliyet kontrolü, tedarik planı, taşeron koordinasyonu, kalite ve İSG yönetimi, raporlama.",
    h1="Proje Yönetimi", card="İş programı, maliyet, tedarik, kalite ve raporlamanın tek elde yönetimi.",
    lead="Renovasyon projeleri, yeni yapılara göre daha fazla belirsizlik içerir: gizli hasarlar, işletmenin süren operasyonu ve sıkı sezon takvimi. Proje yönetiminde bu riskleri baştan görünür kılmayı ve kararları veriye dayandırmayı hedefliyoruz.",
    scope=["Kapsam ve iş kırılım yapısı", "Entegre iş programı", "Bütçe, hak ediş ve maliyet takibi", "Tedarik ve sipariş planı",
           "Taşeron seçimi ve koordinasyonu", "Kalite kontrol ve test planları", "İş sağlığı ve güvenliği organizasyonu", "Haftalık ilerleme ve risk raporu"],
    sections=[
        ("Raporlama",
         "<p>Haftalık raporlarda planlanan ve gerçekleşen ilerleme, kritik yol üzerindeki işler, açık kararlar, tedarik durumu ve bütçe sapmaları yer alır. İşverenin karar vermesi gereken konular tarihleriyle birlikte listelenir.</p>"),
        ("Risk yönetimi",
         "<p>Renovasyonda tipik riskler; keşifte görülemeyen tesisat ve taşıyıcı sorunları, uzun tedarik süreli kalemler, hava koşulları ve işletmenin değişen ihtiyaçlarıdır. Her risk için sorumlu ve önlem tanımlayan bir risk kaydı tutuyoruz.</p>"),
    ],
    faq=[("Başka firmaların uyguladığı projelerde proje yönetimi yapıyor musunuz?", "İşveren adına proje yönetimi ve kontrollük hizmeti proje bazında değerlendirilir."),
         ("Hangi raporlama araçlarını kullanıyorsunuz?", "İş programı, maliyet tablosu ve fotoğraflı ilerleme raporları paylaşılır; işverenin kullandığı sistemlere uyum sağlanabilir."),
         ("İSG sorumluluğu kimdedir?", "Sorumluluklar sözleşmede ve şantiye organizasyonunda yazılı olarak tanımlanır; mevzuatın gerektirdiği İSG organizasyonu kurulur.")],
    related=["anahtar-teslim-otel-renovasyonu", "anahtar-teslim-projeler", "malzeme-tedariki", "otel-renovasyonu", "mimari-proje", "otel-restorasyonu"])

SERVICES = {s["slug"]: s for s in S}
GROUP_ORDER = ["Hospitality", "Mobilya & Üretim", "Ahşap Uygulamaları", "Mimari & Ticari"]
