# -*- coding: utf-8 -*-
"""Öncelikli hizmet alanları (il / ilçe / turizm bölgesi).
Her kayıt, sayfa içeriğinde kullanılan doğrulanabilir genel bilgileri içerir: tesis tipi, kıyı, sezon, koruma durumu.
Sayısal istatistik, proje referansı veya fiyat içermez.

type: resort | boutique | city_business | city_heritage | bosphorus | city_residential | industrial | thermal | ski | nature | cave | island
season: yaz | kis | yil (tesislerin yoğun dönemi)
flags: marina, heritage, protected, golf, villa, airport, island, bosphorus, cruise, thermal
"""

A = []
def a(slug, name, il, district, type, season, profile, aliases=(), flags=(), seo=5, sea=None, parent=None):
    A.append(dict(slug=slug, name=name, il=il, district=district, type=type, season=season, profile=profile,
                  aliases=list(aliases), flags=set(flags), seo=seo, sea=sea, parent=parent))

# ---------------------------------------------------------------- ANTALYA
a("konyaalti", "Konyaaltı", "antalya", "Konyaaltı", "city_business", "yil",
  "Konyaaltı, Antalya şehir merkezine bitişik uzun sahil şeridi boyunca şehir otelleri, apart oteller ve sahil işletmelerinin bulunduğu bir ilçedir. Tesislerin önemli bir kısmı yıl boyu açık kalır ve şehir yaşamıyla iç içe çalışır.",
  aliases=["Antalya merkez", "Muratpaşa"], flags=["airport"], seo=8, sea="Akdeniz")
a("lara", "Lara ve Kundu", "antalya", "Aksu / Muratpaşa", "resort", "yaz",
  "Lara ve Kundu, havalimanına yakın konumdaki büyük kapasiteli, çok bloklu ve çoğunlukla her şey dahil konseptle çalışan resort otelleriyle bilinir. Tematik mimari, geniş havuz alanları ve plaj tesisleri bölgenin tipik yapı stokunu oluşturur.",
  aliases=["Lara", "Kundu"], flags=["airport"], seo=10, sea="Akdeniz")
a("belek", "Belek", "antalya", "Serik", "resort", "yaz",
  "Belek, golf sahaları ve geniş peyzajlı lüks resortlarıyla tanınan, Serik ilçesine bağlı bir turizm bölgesidir. Kadriye ve Boğazkent ile birlikte büyük arazili, çok bloklu tesislerin yoğun olduğu bir kıyı şerididir.",
  aliases=["Kadriye", "Boğazkent", "Serik"], flags=["golf"], seo=10, sea="Akdeniz")
a("kemer", "Kemer", "antalya", "Kemer", "resort", "yaz",
  "Kemer, Toros Dağları ile deniz arasında uzanan dar bir kıyı şeridinde yer alır; Beldibi, Göynük, Kiriş, Çamyuva ve Tekirova boyunca çam ormanıyla iç içe tatil köyleri ve oteller bulunur. Kemer merkezde bir yat limanı da yer alır.",
  aliases=["Beldibi", "Göynük", "Kiriş", "Çamyuva", "Tekirova"], flags=["marina"], seo=9, sea="Akdeniz")
a("side", "Side ve Manavgat", "antalya", "Manavgat", "resort", "yaz",
  "Side antik kenti ve çevresindeki Kumköy, Çolaklı, Titreyengöl ve Sorgun bölgeleri, Manavgat ilçesinin yoğun resort ve tatil köyü kuşağını oluşturur. Antik kent çevresinde koruma alanları bulunur.",
  aliases=["Kumköy", "Çolaklı", "Sorgun", "Titreyengöl", "Manavgat"], flags=["heritage"], seo=9, sea="Akdeniz")
a("alanya", "Alanya", "antalya", "Alanya", "resort", "yaz",
  "Alanya; şehir oteli, butik otel ve Avsallar, Okurcalar, Konaklı, Mahmutlar boyunca uzanan resort kuşağını bir arada barındıran geniş bir turizm ilçesidir. Kale çevresinde tarihi doku ve koruma alanları yer alır.",
  aliases=["Avsallar", "Okurcalar", "Konaklı", "Mahmutlar", "Kestel"], flags=["heritage", "marina"], seo=9, sea="Akdeniz")
a("kas", "Kaş", "antalya", "Kaş", "boutique", "yaz",
  "Kaş, sarp kıyı topoğrafyası, butik otelleri, pansiyonları ve dalış turizmiyle bilinir. Merkezde ve çevresinde tarihi doku ile koruma statüsündeki alanlar bulunur; yapılaşma görece küçük ölçeklidir.",
  flags=["heritage", "marina", "villa"], seo=7, sea="Akdeniz")
a("kalkan", "Kalkan", "antalya", "Kaş", "boutique", "yaz",
  "Kalkan, Kaş ilçesine bağlı, yamaçlara kurulu villa ve butik otel dokusuyla öne çıkan bir sahil yerleşimidir. Teraslı yapılar, havuzlu villalar ve deniz manzaralı ahşap teraslar bölgenin tipik yapı unsurlarıdır.",
  flags=["villa", "marina"], seo=7, sea="Akdeniz", parent="kas")
a("cirali", "Çıralı ve Adrasan", "antalya", "Kumluca / Kemer", "nature", "yaz",
  "Çıralı ve Adrasan, Olimpos çevresinde bungalov, pansiyon ve küçük ölçekli butik tesislerin yer aldığı doğa odaklı koylardır. Çıralı sahili deniz kaplumbağalarının yuvalama alanıdır ve bölgede yapılaşma koşulları sıkıdır.",
  aliases=["Olimpos", "Adrasan"], flags=["protected", "heritage"], seo=5, sea="Akdeniz")

# ---------------------------------------------------------------- MUĞLA
a("bodrum", "Bodrum", "mugla", "Bodrum", "boutique", "yaz",
  "Bodrum yarımadası; butik oteller, üst segment resortlar, beach club'lar ve villa yerleşimleriyle Türkiye'nin en yüksek yatırım değerine sahip kıyı bölgelerinden biridir. Gümbet, Bitez, Ortakent ve Turgutreis yarımadanın batı kıyısını oluşturur.",
  aliases=["Gümbet", "Bitez", "Ortakent", "Turgutreis"], flags=["marina", "villa", "heritage"], seo=10, sea="Ege")
a("yalikavak", "Yalıkavak", "mugla", "Bodrum", "boutique", "yaz",
  "Yalıkavak, uluslararası ölçekte bir marinanın çevresinde gelişmiş, üst segment konut, butik otel ve restoran dokusuna sahip bir Bodrum yerleşimidir. Rüzgâra açık kıyısı dış mekân tasarımını doğrudan etkiler.",
  flags=["marina", "villa"], seo=9, sea="Ege", parent="bodrum")
a("turkbuku", "Türkbükü", "mugla", "Bodrum", "boutique", "yaz",
  "Türkbükü (Göltürkbükü), iskeleli beach club'ları ve butik otelleriyle bilinen, kısa ve yoğun bir yaz sezonuna sahip bir Bodrum koyudur. Deniz üzerine kurulan ahşap iskele ve platformlar bölgenin karakteristik yapılarıdır.",
  aliases=["Göltürkbükü"], flags=["villa"], seo=8, sea="Ege", parent="bodrum")
a("gundogan", "Gündoğan", "mugla", "Bodrum", "boutique", "yaz",
  "Gündoğan, Bodrum'un kuzey kıyısında villa, butik otel ve küçük iskelelerden oluşan sakin bir koydur. Rüzgâr ve yamaç arazi koşulları yapı ve dış mekân çözümlerini belirler.",
  flags=["villa"], seo=6, sea="Ege", parent="bodrum")
a("torba", "Torba", "mugla", "Bodrum", "resort", "yaz",
  "Torba, Bodrum merkeze yakın konumda, korunaklı koyunda üst segment resort ve otellerin yer aldığı bir yerleşimdir.",
  flags=["villa"], seo=6, sea="Ege", parent="bodrum")
a("marmaris", "Marmaris", "mugla", "Marmaris", "resort", "yaz",
  "Marmaris; körfez boyunca uzanan otelleri, İçmeler ve Turunç'taki tatil tesisleri ve büyük yat limanlarıyla Türkiye'nin önemli yat turizmi merkezlerinden biridir.",
  aliases=["İçmeler", "Turunç", "Armutalan"], flags=["marina"], seo=8, sea="Akdeniz")
a("fethiye", "Fethiye", "mugla", "Fethiye", "resort", "yaz",
  "Fethiye, merkezdeki şehir otelleri, Çalış kıyısı, Hisarönü-Ovacık otel bölgesi ve çevredeki koylarla farklı ölçekte konaklama tesislerini barındırır. Merkezde yat limanları ve tarihi doku birlikte yer alır.",
  aliases=["Çalış", "Hisarönü", "Ovacık"], flags=["marina", "heritage"], seo=8, sea="Akdeniz")
a("oludeniz", "Ölüdeniz", "mugla", "Fethiye", "resort", "yaz",
  "Ölüdeniz, lagünü ve Babadağ yamaçlarıyla bilinen, Fethiye'ye bağlı bir tatil bölgesidir. Lagün çevresi koruma statüsündedir; tesisler ağırlıklı olarak Belcekız sahili ve yamaçlarda yer alır.",
  aliases=["Belcekız", "Kayaköy"], flags=["protected"], seo=6, sea="Akdeniz", parent="fethiye")
a("gocek", "Göcek", "mugla", "Fethiye", "boutique", "yaz",
  "Göcek, birden fazla marinası, koy restoranları ve yat turizmiyle öne çıkan, Fethiye'ye bağlı bir körfez yerleşimidir. Bölge, özel çevre koruma alanı kapsamındaki Fethiye–Göcek koyları içinde yer alır.",
  flags=["marina", "protected", "villa"], seo=8, sea="Akdeniz", parent="fethiye")
a("dalyan", "Dalyan ve Köyceğiz", "mugla", "Ortaca / Köyceğiz", "nature", "yaz",
  "Dalyan ve Köyceğiz, kaya mezarları, sazlık kanalları ve İztuzu sahiliyle bilinen; özel çevre koruma bölgesi içinde butik otel ve pansiyonların yer aldığı bir doğa turizmi bölgesidir.",
  aliases=["Köyceğiz", "Dalyan"], flags=["protected", "heritage"], seo=5, sea="Akdeniz")
a("datca", "Datça", "mugla", "Datça", "boutique", "yaz",
  "Datça yarımadası, düşük yoğunluklu yapılaşması, taş evleri ve butik konaklama tesisleriyle bilinir. Eski Datça gibi tarihi dokulu yerleşimlerde koruma kuralları uygulanır.",
  aliases=["Eski Datça", "Palamutbükü"], flags=["heritage", "villa", "marina"], seo=6, sea="Ege")
a("akyaka", "Akyaka", "mugla", "Ula", "boutique", "yaz",
  "Akyaka, Gökova Körfezi'nde, kendine özgü ahşap cumbalı ve beyaz sıvalı mimari üslubuyla bilinen bir sahil kasabasıdır; bölgede özel çevre koruma kuralları geçerlidir.",
  flags=["protected", "heritage"], seo=6, sea="Ege")

# ---------------------------------------------------------------- İSTANBUL
a("besiktas", "Beşiktaş", "istanbul", "Beşiktaş", "bosphorus", "yil",
  "Beşiktaş; Levent ve Etiler'deki iş merkezleri, Boğaz kıyısındaki lüks oteller ve yoğun restoran-kafe dokusunu bir arada barındırır. Boğaz kıyısındaki alanlarda Boğaziçi Kanunu kapsamındaki yapılaşma kuralları geçerlidir.",
  aliases=["Levent", "Etiler", "Ortaköy", "Bebek"], flags=["bosphorus"], seo=9)
a("sisli", "Şişli", "istanbul", "Şişli", "city_business", "yil",
  "Şişli; Mecidiyeköy, Nişantaşı ve Maslak aksında yoğun ofis, iş oteli, mağaza ve restoran stokuna sahip merkezi bir ilçedir.",
  aliases=["Nişantaşı", "Mecidiyeköy", "Maslak", "Harbiye"], seo=9)
a("beyoglu", "Beyoğlu", "istanbul", "Beyoğlu", "city_heritage", "yil",
  "Beyoğlu, Galata, Cihangir ve İstiklal çevresinde tarihi binalarda hizmet veren butik oteller, restoranlar ve ticari mekânlarla doludur; birçok yapı tescilli veya koruma alanı içindedir.",
  aliases=["Galata", "Karaköy", "Cihangir", "Taksim"], flags=["heritage"], seo=9)
a("fatih", "Fatih", "istanbul", "Fatih", "city_heritage", "yil",
  "Fatih, Sultanahmet ve Sirkeci çevresindeki tarihi yarımadada yoğun otel stokuna sahiptir. Bölge Tarihi Yarımada koruma alanı içinde yer aldığından yapılardaki müdahaleler koruma mevzuatına tabidir.",
  aliases=["Sultanahmet", "Sirkeci", "Laleli", "Aksaray"], flags=["heritage"], seo=9)
a("sariyer", "Sarıyer", "istanbul", "Sarıyer", "bosphorus", "yil",
  "Sarıyer; Boğaz kıyısındaki yalılar ve restoranlar, Tarabya ve Yeniköy'deki oteller ile Zekeriyaköy ve çevresindeki villa yerleşimlerini kapsar. Boğaz öngörünüm ve geri görünüm bölgelerinde Boğaziçi Kanunu hükümleri uygulanır.",
  aliases=["Tarabya", "Yeniköy", "İstinye", "Zekeriyaköy"], flags=["bosphorus", "villa"], seo=8)
a("kadikoy", "Kadıköy", "istanbul", "Kadıköy", "city_residential", "yil",
  "Kadıköy, Moda ve Bağdat Caddesi çevresinde yoğun restoran, kafe ve perakende dokusuna sahip, Anadolu yakasının en hareketli ticari ve sosyal merkezlerinden biridir.",
  aliases=["Moda", "Bağdat Caddesi", "Fenerbahçe"], seo=8)
a("atasehir", "Ataşehir", "istanbul", "Ataşehir", "city_business", "yil",
  "Ataşehir, finans merkezi projesi ve yüksek katlı ofis binalarıyla Anadolu yakasının ana iş merkezlerinden biridir; iş otelleri ve kurumsal ofis kullanımları yoğundur.",
  seo=7)
a("uskudar", "Üsküdar", "istanbul", "Üsküdar", "bosphorus", "yil",
  "Üsküdar, Boğaz kıyısındaki tarihi dokusu, Kuzguncuk ve Çengelköy gibi koruma alanlarındaki yapıları ve kıyı restoranlarıyla bilinir.",
  aliases=["Kuzguncuk", "Çengelköy", "Beylerbeyi"], flags=["bosphorus", "heritage"], seo=7)
a("bakirkoy", "Bakırköy", "istanbul", "Bakırköy", "city_business", "yil",
  "Bakırköy; Ataköy, Yeşilköy ve Florya boyunca sahil otelleri, alışveriş merkezleri ve ofis kullanımlarına sahiptir; Atatürk Havalimanı çevresiyle de ilişkilidir.",
  aliases=["Ataköy", "Yeşilköy", "Florya"], seo=7)
a("basaksehir", "Başakşehir", "istanbul", "Başakşehir", "city_business", "yil",
  "Başakşehir, büyük ölçekli konut projeleri, sağlık kampüsü ve organize sanayi bölgesiyle hızla gelişen bir ilçedir; İstanbul Havalimanı'na erişimi görece kolaydır.",
  aliases=["Bahçeşehir", "İkitelli"], flags=["airport"], seo=6)
a("beylikduzu", "Beylikdüzü", "istanbul", "Beylikdüzü", "city_residential", "yil",
  "Beylikdüzü, yeni konut projeleri, alışveriş merkezleri ve E-5 aksındaki ticari yapılarıyla batı İstanbul'un büyüyen ilçelerinden biridir.",
  seo=5)
a("tuzla", "Tuzla", "istanbul", "Tuzla", "industrial", "yil",
  "Tuzla; tersaneler, organize sanayi bölgeleri ve sahil yerleşimleriyle sanayi ve kıyı kullanımlarını bir arada barındırır; Sabiha Gökçen Havalimanı'na yakındır.",
  flags=["marina", "airport"], seo=5)
a("pendik", "Pendik", "istanbul", "Pendik", "city_business", "yil",
  "Pendik, Sabiha Gökçen Havalimanı'na yakınlığı, marinası ve kurvaziyer limanıyla iş otelleri ve ticari yapılar için önemli bir Anadolu yakası ilçesidir.",
  flags=["marina", "airport"], seo=6)
a("cekmekoy", "Çekmeköy", "istanbul", "Çekmeköy", "city_residential", "yil",
  "Çekmeköy, orman alanlarına yakın villa ve site yerleşimleriyle Anadolu yakasında yeşil alanı yüksek bir konut ilçesidir.",
  flags=["villa"], seo=5)
a("kagithane", "Kağıthane", "istanbul", "Kağıthane", "city_business", "yil",
  "Kağıthane, eski sanayi alanlarının ofis, rezidans ve iş otellerine dönüştüğü, Levent–Maslak iş aksına komşu bir ilçedir.",
  seo=6)

# ---------------------------------------------------------------- İZMİR
a("cesme", "Çeşme", "izmir", "Çeşme", "resort", "yaz",
  "Çeşme; Ilıca, Boyalık ve Dalyan çevresindeki oteller, termal kaynaklı tesisler ve marinasıyla İzmir'in en büyük yaz turizmi merkezidir. Kuvvetli rüzgârlar bölgenin belirgin iklim özelliğidir.",
  aliases=["Ilıca", "Boyalık", "Dalyan (Çeşme)"], flags=["marina", "thermal"], seo=9, sea="Ege")
a("alacati", "Alaçatı", "izmir", "Çeşme", "boutique", "yaz",
  "Alaçatı, taş evlerden dönüştürülmüş butik otelleri, restoranları ve rüzgâr sörfü merkeziyle bilinir. Tarihi çarşı dokusu koruma alanı içindedir ve cephe müdahaleleri izne tabidir.",
  flags=["heritage", "villa"], seo=9, sea="Ege", parent="cesme")
a("urla", "Urla", "izmir", "Urla", "boutique", "yaz",
  "Urla, bağ evleri, butik otelleri, restoranları ve villa yerleşimleriyle İzmir'e yakın, gastronomi ve şarap rotalarıyla öne çıkan bir ilçedir.",
  flags=["villa", "marina"], seo=7, sea="Ege")
a("seferihisar", "Seferihisar", "izmir", "Seferihisar", "boutique", "yaz",
  "Seferihisar, Sığacık kale içi dokusu, marinası ve sakin şehir (cittaslow) yaklaşımıyla butik konaklama ve restoran işletmelerine ev sahipliği yapar.",
  aliases=["Sığacık"], flags=["heritage", "marina"], seo=5, sea="Ege")
a("foca", "Foça", "izmir", "Foça", "boutique", "yaz",
  "Foça, tarihi taş evleri ve koruma statüsündeki kıyılarıyla bilinir; Akdeniz foklarının yaşam alanı olan kıyılar ve kentsel sit alanı yapılaşmayı sınırlar.",
  flags=["heritage", "protected"], seo=5, sea="Ege")
a("karsiyaka", "Karşıyaka", "izmir", "Karşıyaka", "city_residential", "yil",
  "Karşıyaka, yoğun çarşı, restoran ve kafe dokusuna sahip, İzmir körfezinin kuzey kıyısındaki büyük bir yerleşim ve ticaret merkezidir.",
  seo=6, sea="Ege")
a("konak", "Konak", "izmir", "Konak", "city_business", "yil",
  "Konak; Alsancak, Kemeraltı ve Pasaport çevresinde şehir otelleri, ofisler, tarihi çarşı ve restoranlarla İzmir'in merkezi iş ve turizm bölgesidir.",
  aliases=["Alsancak", "Kemeraltı"], flags=["heritage", "cruise"], seo=8, sea="Ege")
a("bornova", "Bornova", "izmir", "Bornova", "city_business", "yil",
  "Bornova, üniversiteleri, ofis yapıları, alışveriş merkezleri ve iş otelleriyle İzmir'in önemli ticari ilçelerinden biridir.",
  seo=6)
a("balcova", "Balçova", "izmir", "Balçova", "thermal", "yil",
  "Balçova, termal kaynakları ve termal otelleriyle bilinen, İzmir şehir merkezine yakın bir ilçedir.",
  flags=["thermal"], seo=5)
a("guzelbahce", "Güzelbahçe", "izmir", "Güzelbahçe", "city_residential", "yil",
  "Güzelbahçe, sahil restoranları, villa ve site yerleşimleriyle İzmir'in batısında sakin bir kıyı ilçesidir.",
  flags=["villa"], seo=4, sea="Ege")
a("selcuk", "Selçuk", "izmir", "Selçuk", "boutique", "yil",
  "Selçuk, Efes Antik Kenti'ne komşu konumu, Şirince gibi tarihi köyleri ve butik otelleriyle kültür turizminin merkezlerinden biridir; çevredeki pek çok alan koruma statüsündedir.",
  aliases=["Şirince", "Efes"], flags=["heritage"], seo=6)

# ---------------------------------------------------------------- DİĞER TURİZM BÖLGELERİ
a("kusadasi", "Kuşadası", "aydin", "Kuşadası", "resort", "yaz",
  "Kuşadası, kurvaziyer limanı, marinası, Efes'e yakınlığı ve kıyı boyunca uzanan otelleriyle Ege'nin büyük turizm merkezlerinden biridir.",
  flags=["marina", "cruise"], seo=8, sea="Ege")
a("didim", "Didim", "aydin", "Didim", "resort", "yaz",
  "Didim, Altınkum sahili boyunca oteller, yazlık konutlar ve marinasıyla bilinir; Apollon Tapınağı çevresi koruma alanıdır.",
  aliases=["Altınkum"], flags=["marina", "heritage"], seo=6, sea="Ege")
a("ayvalik", "Ayvalık ve Cunda", "balikesir", "Ayvalık", "boutique", "yaz",
  "Ayvalık ve Cunda (Alibey Adası), taş evlerden dönüştürülmüş butik otelleri, eski zeytinyağı fabrikaları ve tarihi dokusuyla bilinir; kentsel sit alanlarında müdahaleler izne tabidir.",
  aliases=["Cunda", "Alibey Adası", "Sarımsaklı"], flags=["heritage", "marina"], seo=7, sea="Ege")
a("edremit", "Edremit ve Akçay", "balikesir", "Edremit", "resort", "yaz",
  "Edremit Körfezi; Akçay, Altınoluk ve Güre boyunca oteller, termal tesisler ve yazlık konutlarla Kaz Dağları eteğinde uzanır.",
  aliases=["Akçay", "Altınoluk", "Güre"], flags=["thermal"], seo=5, sea="Ege")
a("assos", "Assos", "canakkale", "Ayvacık", "boutique", "yaz",
  "Assos (Behramkale), antik kenti ve taş yapılı butik otelleriyle bilinir; arkeolojik ve doğal sit alanları yapılaşmayı ve malzeme seçimini belirler.",
  aliases=["Behramkale", "Ayvacık"], flags=["heritage", "protected"], seo=5, sea="Ege")
a("bozcaada", "Bozcaada", "canakkale", "Bozcaada", "island", "yaz",
  "Bozcaada, feribotla ulaşılan, tarihi yerleşim dokusu, bağları ve butik otelleriyle bilinen bir adadır; tarihi merkezde koruma kuralları uygulanır.",
  flags=["island", "heritage"], seo=5, sea="Ege")
a("gokceada", "Gökçeada", "canakkale", "Gökçeada", "island", "yaz",
  "Gökçeada, feribotla ulaşılan, taş köy evleri, butik konaklama tesisleri ve rüzgâr sporlarıyla bilinen Türkiye'nin en büyük adasıdır.",
  flags=["island", "heritage"], seo=4, sea="Ege")
a("kapadokya", "Kapadokya", "nevsehir", "Ürgüp / Nevşehir Merkez / Avanos", "cave", "yil",
  "Kapadokya; Göreme, Uçhisar, Ürgüp ve Avanos çevresinde kaya oyma ve kesme taş yapılardan dönüştürülmüş mağara otelleriyle bilinir. Göreme Milli Parkı ve Kapadokya Kayalık Alanları UNESCO Dünya Mirası Listesi'ndedir.",
  aliases=["Göreme", "Uçhisar", "Ürgüp", "Avanos", "Ortahisar"], flags=["heritage", "protected"], seo=9)
a("sapanca", "Sapanca", "sakarya", "Sapanca", "nature", "yil",
  "Sapanca, göl kıyısı ve orman yamaçlarındaki bungalov, villa ve butik otelleriyle İstanbul'a yakın, yıl boyu talep gören bir hafta sonu destinasyonudur.",
  aliases=["Kırkpınar", "Maşukiye (Kartepe)"], flags=["villa"], seo=8)
a("kartepe", "Kartepe", "kocaeli", "Kartepe", "ski", "kis",
  "Kartepe; kayak merkezi, Maşukiye'deki bungalov ve restoranları ile hem kış hem yaz kullanılan bir dağ ve doğa destinasyonudur.",
  aliases=["Maşukiye"], seo=6)
a("abant", "Abant", "bolu", "Bolu Merkez", "nature", "yil",
  "Abant, göl çevresindeki oteller ve doğal koruma statüsüyle bilinen, Bolu'ya bağlı bir doğa turizmi destinasyonudur; Gölcük ve Yedigöller de bölgenin doğa alanlarındandır.",
  flags=["protected"], seo=5)
a("uludag", "Uludağ", "bursa", "Osmangazi / Kestel", "ski", "kis",
  "Uludağ, kış sezonunda yoğun çalışan dağ otelleriyle Türkiye'nin en köklü kayak merkezlerinden biridir; otellerin önemli bir kısmı yüksek irtifada, ağır kar ve don koşullarında hizmet verir.",
  flags=["protected"], seo=6)
a("palandoken", "Palandöken", "erzurum", "Palandöken", "ski", "kis",
  "Palandöken, Erzurum'a yakın konumda, uzun ve sert kış koşullarında çalışan kayak otelleriyle bilinen bir dağ turizm merkezidir.",
  seo=5)
a("erciyes", "Erciyes", "kayseri", "Develi / Hacılar / Talas", "ski", "kis",
  "Erciyes kayak merkezi, Kayseri'ye yakın konumda gelişen otel ve dağ evleriyle kış turizmine hizmet verir.",
  seo=4)
a("uzungol", "Uzungöl", "trabzon", "Çaykara", "nature", "yaz",
  "Uzungöl, Karadeniz'in yağışlı ve nemli ikliminde, ahşap ağırlıklı otel ve bungalovlarıyla bilinen bir yayla-göl destinasyonudur.",
  seo=5)
a("ayder", "Ayder ve Rize Yaylaları", "rize", "Çamlıhemşin", "nature", "yaz",
  "Ayder ve çevresindeki Rize yaylaları, Kaçkar Dağları eteğinde ahşap yayla evleri, butik oteller ve pansiyonlarla bilinir; yapılarda geleneksel ahşap mimari ve yağışlı iklim belirleyicidir.",
  aliases=["Çamlıhemşin", "Pokut", "Fırtına Vadisi"], flags=["protected"], seo=5)

AREAS = {x["slug"]: x for x in A}

# Rüzgârı belirgin alanlar (dış mekân ve cephe detaylarını etkiler)
WINDY = {"cesme", "alacati", "bodrum", "yalikavak", "gundogan", "turkbuku", "gokceada", "bozcaada", "datca", "urla"}

# İl düzeyi profil (il hub sayfaları ve il düzeyi lokasyon-hizmet sayfaları için)
IL_PROFILE = {
    "antalya": ("Antalya, Türkiye'nin en büyük konaklama kapasitesine sahip ili olarak şehir otellerinden büyük resortlara, butik otellerden tatil köylerine kadar çok geniş bir tesis yelpazesine ev sahipliği yapar. Sahil şeridi doğuda Alanya'dan batıda Kaş'a kadar uzanır.", "resort", "yaz", ["otel-renovasyonu", "otel-mobilyalari", "iroko-decking", "ahsap-pergola"]),
    "mugla": ("Muğla; Bodrum, Marmaris, Fethiye, Göcek ve Datça gibi Ege ile Akdeniz'in birleştiği kıyı destinasyonlarıyla butik otel, villa ve yat turizminin merkezidir.", "boutique", "yaz", ["otel-renovasyonu", "villa-renovasyonu", "iroko-decking", "marina-decking"]),
    "istanbul": ("İstanbul; iş otelleri, tarihi yarımadadaki butik oteller, Boğaz kıyısındaki üst segment tesisler, ofis ve perakende stokuyla Türkiye'nin en büyük ticari yapı pazarıdır. Tesisler yıl boyu açık çalışır.", "city_business", "yil", ["otel-ic-mimari", "otel-renovasyonu", "ofis-renovasyonu", "restoran-renovasyonu"]),
    "izmir": ("İzmir; şehir merkezindeki iş otelleri ve ticari yapılar ile Çeşme, Alaçatı, Urla ve Foça gibi kıyı destinasyonlarını bir arada barındırır.", "city_business", "yil", ["otel-renovasyonu", "otel-ic-mimari", "restoran-renovasyonu"]),
    "ankara": ("Ankara; kamu kurumları, kongre ve iş otelleri, ofis binaları ve ticari merkezleriyle yıl boyu çalışan kurumsal bir şehirdir.", "city_business", "yil", ["otel-ic-mimari", "ofis-renovasyonu", "restoran-renovasyonu"]),
    "aydin": ("Aydın; Kuşadası ve Didim gibi kıyı destinasyonları ile Efes'e yakın kültür turizmi rotalarında yer alır.", "resort", "yaz", []),
    "balikesir": ("Balıkesir; Ayvalık, Cunda, Edremit ve Akçay ile Kuzey Ege'nin butik otel, termal ve yazlık konut bölgelerini kapsar.", "boutique", "yaz", []),
    "canakkale": ("Çanakkale; Assos, Bozcaada ve Gökçeada gibi tarihi ve ada destinasyonlarıyla butik konaklama öne çıkan bir ildir.", "boutique", "yaz", []),
    "nevsehir": ("Nevşehir, Kapadokya bölgesinin merkezidir; kaya oyma ve taş yapılardan dönüştürülmüş oteller bölgenin konaklama stokunun karakteristik parçasıdır.", "cave", "yil", []),
    "sakarya": ("Sakarya, Sapanca Gölü çevresindeki bungalov, villa ve butik otelleriyle İstanbul'a yakın doğa turizminin önemli bir parçasıdır.", "nature", "yil", []),
    "kocaeli": ("Kocaeli, sanayi yapısının yanında Kartepe ve Maşukiye ile dağ ve doğa turizmine de ev sahipliği yapar.", "ski", "kis", []),
    "bolu": ("Bolu, Abant, Gölcük ve Yedigöller gibi doğa alanları ile kış ve doğa turizminin önemli bir ilidir.", "nature", "yil", []),
    "bursa": ("Bursa, Uludağ kayak merkezi, termal tesisleri ve ticari yapı stokuyla öne çıkar.", "ski", "kis", []),
    "erzurum": ("Erzurum, Palandöken kayak merkeziyle Doğu Anadolu'nun kış turizmi merkezidir.", "ski", "kis", []),
    "kayseri": ("Kayseri, Erciyes kayak merkezi ve gelişen ticari yapı stokuyla İç Anadolu'nun önemli şehirlerindendir.", "ski", "kis", []),
    "trabzon": ("Trabzon, Uzungöl ve yaylalarıyla Karadeniz doğa turizminin merkezlerindendir.", "nature", "yaz", []),
    "rize": ("Rize, Ayder ve Kaçkar yaylalarındaki ahşap yayla evleri ve butik tesisleriyle doğa turizmine hizmet verir.", "nature", "yaz", []),
}
