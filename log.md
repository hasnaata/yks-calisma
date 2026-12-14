# Günlük (log.md)

Yalnızca sona eklenir. `grep "^## \[" log.md | tail -5` son beş kaydı verir.

## [2026-11-16] kurulum | Repo, site ve müfredat
MEBİ ağacı tarandı: 13 ders, 231 konu, 740 alt konu (`raw/mebi/agac.txt`). 740 konu özeti PDF'i `raw/mebi/` altına indirildi (yerel, git dışı). Site, CLAUDE.md, /teach becerisi ve araçlar kuruldu.

## [2026-11-16] ingest | TYT Biyoloji 1.1, 2.1, 3.1, 3.2, 3.3
İlk beş ders ve alıştırma yazıldı: Canlıların Ortak Özellikleri; İnorganik Bileşikler; Organik Bileşikler ve Karbonhidratlar; Lipitler; Proteinler.

## [2026-11-16] ingest | TYT Biyoloji tamamlandı (50/50)
Kalan 45 ders ve alıştırma yazıldı (konu 3.4–17.1). MEBİ özetlerindeki hatalar düzeltilerek yazıldı (ör. krossing overin homolog olmayan kromozomlar arasında gösterilmesi, alglerde kitin çeper, azot fiksasyonunun ürünü).

## [2026-11-16] lint | TYT Biyoloji cevap anahtarı denetimi
Üç bağımsız gözden geçirme (595 soru) ve cevapları silinmiş 11 dosyada kör çözüm (120 soru): yanlış anahtar yok. 13 ifade düzeltmesi yapıldı (otozomal/X'e bağlı ayrımı, belirsiz bir çeldirici, suyun özellikleri, fosfolipit yönelimi vb.).

## [2026-11-16] site | Görsel ve erişilebilirlik düzeltmeleri
Okuma genişliği, kaydırılabilir tablolar, telefon başlığı, sorularda yazılı durum etiketi, odak ve basma durumları, boş/hata durumları.

## [2026-11-17] görsel | TYT Biyoloji derslerine görseller (50/50)
Her derse 3–5 görsel eklendi: toplam 237 (Pele şemaları, Wikimedia Commons'tan fotoğraf, mikroskop görüntüsü ve 3B modeller). Her görsel ikinci bir gözden geçirmede telefon boyutunda kontrol edildi; 73 düzeltme, 1 çıkarma. Atıflar `gorsel/ATIF.md` içinde. Site açık temaya alındı; ders renkleri, simgeler ve günlük seri eklendi.

## [2026-11-17] güncelle | TYT Biyoloji: 50 derse Mısır Arapçası giriş kutusu (yazım + ikinci okuyucu denetimi); kural CLAUDE.md, stil assets/stil.css

## [2026-11-17] düzelt | TYT Biyoloji: Arapça giriş kutularının 50si tek tek okundu; 1 yazım hatası, 4 tekrar eden süre ifadesi düzeltildi

## [2026-11-17] ders yaz | TYT Matematik: 107 ders + alıştırma yazıldı (toplam 109); kör çözüm ve editör denetimi henüz yapılmadı, yayınlanmadı

## [2026-11-18] denetle | TYT Matematik: 107 ders kör çözüm + editör denetiminden geçti (3 cevap anahtarı düzeltmesi, tümü temiz); yönetmen denetimi: satır içi formül işleme hatası (assets/uygulama.js) ve bir seçenek sırası düzeltildi; yayınlandı

## [2026-11-18] güncelle | TYT Matematik: 109 derse Mısır Arapçası giriş kutusu (Opus yazımı; 109u tek tek okundu, iddialar dersle karşılaştırıldı, 3 küçük düzeltme)

## [2026-11-18] ders yaz | TYT Matematik tamamlandı (128/128): son 19 geometri dersi (Opus yazım + kör çözüm + editör; anahtar değişikliği yok), Arapça giriş kutuları okundu, 256 sayfa işleme denetiminden geçti

## [2026-11-30] deneme | Veli geri bildirimi: deneme sınavı sayfası (deneme.html: kapak, süre, optik form, net, konu dökümü, yazdırma) ve 20 deneme: TYT Matematik 10 x 40 soru, TYT Biyoloji 10 x 6 soru (Opus yazım + kör çözüm: 460 soruda anahtar uyuşmazlığı yok; 5 soru ve 16 şekil düzeltildi). Konu dağılımı 2018-2025 TYT dağılımlarına (ikincil kaynak) göre.

## [2026-12-01] ders yaz | TYT Türkçe tamamlandı (36/36): Opus yazım + kör çözüm; 25 derste editör düzeltmesi (tartışmalı seçenekler değiştirildi), Arapça giriş kutuları okundu (2 düzeltme), 105 şema. Site: kalın noktalama işaretlerinin işlenmesi düzeltildi (assets/uygulama.js).

## [2026-12-01] deneme | TYT Türkçe: 10 deneme x 40 soru (Opus yazım + kör çözüm: 400 soruda 1 uyuşmazlık, anahtar doğru çıktı; 3 soru netleştirildi). Dağılım: 4 sözcük, 3 cümle, 26 paragraf, 2 yazım, 2 noktalama, 3 dil bilgisi.

## [2026-12-01] site | Ana sayfa: dersleri hazır olan kartlar renkli ve "Hazır" rozetli, bekleyenler gri kesikli ve "Yakında" rozetli; hazır dersler önce sıralanır.

## [2026-12-01] ders yaz | TYT Kimya tamamlandı (30/30): Opus yazım + kör çözüm + editör (anahtar hatası yok; belirsiz yargılar ve şekiller düzeltildi), 189 görsel, Arapça giriş kutuları okundu (3 terim düzeltmesi). Site: I-II-III yargıları alt alta gösteriliyor (assets/uygulama.js).

## [2026-12-01] deneme | TYT Kimya: 10 deneme x 7 soru (Opus yazım + kör çözüm: 70 soruda anahtar uyuşmazlığı yok).

## [2026-12-01] ders yaz | TYT Fizik tamamlandı (52/52): Opus yazım + kör çözüm + editör (624 soruda kör çözüm ile son anahtar birebir uyumlu; şekil ve anlatım düzeltmeleri), 408 görsel, Arapça giriş kutuları okundu (1 terim düzeltmesi), 104 sayfa işleme denetiminden geçti.

## [2026-12-01] deneme | TYT Fizik: 10 deneme x 7 soru (Opus yazım + kör çözüm: 70 sorunun 69unda uyum; kalan soru dersteki kuralla tutarlı bulundu, 1 ifade netleştirildi).

## [2026-12-12] araç | Üretim hattı `.claude/uretim/` altında toplandı (yazar, denetçi ve uyarlama görevleri; görev bloğu, işleme denetimi ve yayın betikleri). `tools/harita.py`: Türkçe etiketli haritalar (Natural Earth). `tools/gorsel.py`: Wikimedia istekleri sıraya girer, yoğunlukta bekleyip yeniden dener; `sil` komutu. `tools/denetle.py`: ders yapısı, görsel ve atıf denetimi. `tools/kor.py --anahtar`.

## [2026-12-12] düzelt | TYT Matematik 12.3: alt metnindeki köşeli parantez yüzünden işlenmeyen görsel düzeltildi (işleme denetimi 642 dosyada tek sorun buldu). TYT Türkçe 1.1, 1.3, 3.2: üçüncü görsel eklendi.

## [2026-12-12] ders yaz | Kalan derslerin ilk 12'si: TYT Felsefe 1.1–1.3, TYT Din Kültürü 1.1–1.3, TYT Tarih 1.1–1.2, TYT Coğrafya 2.1–2.2, AYT Matematik 1.1–1.2 (Opus yazım + kör çözüm + editör: 124 soruda anahtar uyuşmazlığı yok; 6 soru, 4 Arapça giriş kutusu ve 2 şekil düzeltildi).

## [2026-12-12] araç | `tools/gorsel.py`: Wikimedia'nın 2026 API sınırına (iletişim bilgisi olmayan istemciye dakikada 10 istek) uyan ortak sıra, arama ve dosya bilgisi önbelleği; `bak` uzun şemaları kırpmadan gösteriyor. Deneme hattı eklendi: `.claude/uretim/deneme_plan.py` (dersine göre soru sayısı, süre ve deneme başına konu planı), `deneme.md`, `deneme-denetci.md` ve iş akışı betikleri. `deneme.html` kapağı sınav adını (TYT/AYT) dersten alıyor.

## [2026-12-12] ders yaz | AYT Matematik 1.3–2.4, 3.1–10.6, 21.1–21.2 (24 ders) ve AYT Tarih 2.1–3.1, 22.1–22.3, 26.2 (10 ders). Kör çözümde 34 dersin 32'sinde bütün cevaplar anahtarla aynı çıktı; denetçiler dersteki örnekle aynı sayıları kullanan ya da cevabı derste hazır bulunan soruları yeniden yazdı, eğrinin üstüne binen şekil etiketlerini düzeltti. AYT Tarih 2.2–2.3: Kral Yolu'nun Lidya ticareti ve Pers yönetimiyle ilişkisi tek cümleyle bağlandı; 2.5 alıştırma Soru 7–8 yeniden yazıldı.

## [2026-12-12] araç | `tools/gorsel.py bak`: önizleme hangi python ile çağrılırsa çağrılsın kırpılıyor (Pillow yalnızca `.venv` içinde). `tools/denetle.py`: Arapça giriş kutusunda formül (`$`) denetimi. Yönergeler: cevabı ders kitaplarının farklı tanımladığı bir ayrıntıya bağlı soru yazılmaz (örn. kapalı aralığın uç noktasında yerel ekstremum); küçükten büyüğe sıralama yalnızca tek sayı olan seçenekler içindir; yazarın son denetimine en sık düzeltilen üç hata eklendi.

## [2026-12-12] ders yaz | AYT Matematik 2.5–2.6, 10.7–20.2, 21.3–29.5 (71 ders; AYT Matematik 97/97 tamamlandı), AYT Coğrafya 1.1–13.1 (34 ders; tamamlandı), TYT Coğrafya 1.1–1.2, 3.1–5.6, 9.1–11.5, 13.3 (30 ders), AYT Edebiyat 3.1–6.3, 11.1–12.8, 15.1–17.1 (18 ders), TYT Felsefe 2.1–3.1, 4.2–5.1, 6.3–8.1, 9.2–11.1 (15 ders), TYT Din Kültürü 3.5–4.4, 6.4–6.6 (9 ders), AYT Tarih 23.1–26.1 (6 ders). Kör çözümde anahtar yanlışı çıkmadı; denetçiler cevabı derste hazır bulunan ya da dersteki örneği tekrar eden soruları yeniden yazdı, Arapça kutulardaki formülleri ve eksik terim karşılıklarını düzeltti. Yönetmen kararları: AYT Matematik 19.2'de yerel ekstremum yalnızca iç noktalar için kullanılır; 24.2'de orijin dışındaki merkez öteleme ve dönmenin bileşkesi olarak kapsamda kaldı; 10.10 tanjant–kotanjant şeklinde eksen etiketleri çizim alanının dışına alındı. AYT Coğrafya 6.4: Türkiye İİT ve G-20'ye kuruluşundan beri üye; 8.1 sıcak hava dalgası grafiği ve 10.2 DAP'ın %64'ü kaynağın söylediği kadarıyla yazıldı. TYT Coğrafya 9.6: MEBİ özetleri Uzungöl'ü bir yerde heyelan, bir yerde alüvyal set gölü saydığı için heyelan set gölü örnekleri Sera ve Tortum yapıldı.

## [2026-12-12] site | `assets/uygulama.js`: paragraf içindeki satır sonları korunuyor (şiir dizeleri, öncüller, adım adım yazılan satırlar alt alta durur; blok formüllerin çevresine boşluk eklenmez). Görsel kuralı: tarihî belge, eski harita ve eser fotoğrafları "Türkçe olmayan etiket" kuralının dışında (CLAUDE.md). Üretim yönergeleri: ajanlar geçici dosyalarını kendi `mktemp -d` klasöründe tutar (ortak klasördeki sabit adlı dosyalar birbirinin üzerine yazılıyordu); edebiyat derslerinde dizeler alt alta, satır sonu işareti olmadan yazılır.

## [2026-12-12] ders yaz | TYT Tarih 2.1–19.2 (52 ders; 54/54 tamamlandı), TYT Din Kültürü 2.1–3.4, 5.1–6.3, 7.1–10.5 (37 ders; 49/49 tamamlandı), TYT Felsefe 3.2–4.1, 5.2–6.2, 8.2–9.1, 11.2–15.6 (32 ders; 50/50 tamamlandı), AYT Edebiyat 1.1–2.2, 7.1–10.1, 12.9–14.1, 17.2–32.1 (31 ders; 49/49 tamamlandı), TYT Coğrafya 6.1–8.1, 12.1–13.2 (6 ders; 38/38 tamamlandı), AYT Tarih 3.2–3.4 (3 ders). Kör çözümde anahtar yanlışı çıkmadı (iki anahtar harfi, seçenekler olağan sıraya dizildiği için değişti); denetçiler cevabı derste hazır bulunan ya da dersteki örneği tekrar eden soruları yeniden yazdı, Arapça kutulardaki eksik terim karşılıklarını ekledi. Yönetmen kararları: TYT Tarih 3.3'te Eyyubiler MEB sınıflandırmasıyla "Mısır'da kurulan Türk devletleri" başlığında kaldı, hanedanın kökeni bir cümleyle belirtildi; 14.2'de Asâkir-i Mansûre'nin askerlik süresi kaynaklarda farklı verildiği için (15 ve 12 yıl) vurgu kaldırıldı. TYT Din Kültürü 7.4 zaman şeridinde Habeşistan hicretleri 615–616 oldu; 10.4'e Fıkhu'l-Ekber'in akait eseri olduğu notu eklendi; 2.5'te Nisâ suresinin ana teması 10.5 ile aynı yazıldı. AYT Edebiyat 14.1'de Dede Korkut'un on iki ve on üç hikâye sayıları bir cümleyle bağlandı; 16.1'de Halide Edip'in doğum yılı 21.1 ile aynı (1884) yapıldı; 22.1'de Tarık Buğra'nın grubu "MEB sınıflandırmasında" diye belirtildi. AYT Tarih 3.4'te Justinianus'un boşanma maddesindeki yorum kaynağın söylediğine indirildi.

## [2026-12-12] düzelt | TYT Coğrafya 2.2: çözümlü örnekte 90° − 16°33' sonucu 73°27' olarak düzeltildi (73°33' yazılmıştı; deneme denetçisi buldu).

## [2026-12-12] deneme | AYT Coğrafya: 10 deneme x 6 soru; TYT Coğrafya, TYT Felsefe, TYT Din Kültürü: 10'ar deneme x 5 soru (Opus yazım + kör çözüm: 210 soruda anahtar uyuşmazlığı yok). Denetçiler dersteki bir soruyu tekrar eden 17 soruyu yeniden yazdı; çapraz denetim, aynı dersin denemeleri arasında aynı kurguyu kullanan 11 soru çifti buldu ve her çiftten birini yeniden yazdı; TYT Din Kültürü 9. deneme Soru 2'nin kurgusu 3. denemeden ayrıştırıldı.

## [2026-12-12] deneme | TYT Tarih: 10 deneme x 5 soru (Opus yazım + kör çözüm: 50 soruda anahtar uyuşmazlığı yok; çapraz denetim aynı kurguyu kullanan 4 çift buldu, her çiftten biri yeniden yazıldı). `deneme_plan.py denetle`: yazılmış denemelerin ön maddesi ve soru başlıkları planla karşılaştırılıyor; yayın betiği de bu denetimi çalıştırıyor (bir denemede plandan farklı yazılmış başlığı biçim denetimi yakalamamıştı).

## [2026-12-12] ders yaz | AYT Tarih 1.1–1.2, 4.1–21.2, 25.1–26.2 arası 54 ders (AYT Tarih 73/73; bütün müfredat 740/740 tamamlandı). Bu dersler kaynağını TYT Tarih dersleriyle paylaşır: TYT dersinden uyarlanıp AYT düzeyine çıkarıldı (kronoloji ve karşılaştırma tabloları, kişi–olay eşleştirmeleri, yeni tuzaklar, 10 yeni alıştırma sorusu); görseller `gorsel/tyt-tarih/` altından çağrılır. Opus yazım + kör çözüm: 46 ders 10/10, 6 ders 9/10, 2 ders 8/10; anahtar hatası yok (uyuşmazlıkların hepsi denetçinin kendi yanlışı). Yönetmen kararları (kaynak neyse o kaldı): "Türkiye" adının Mısır ve Suriye için XI–XIII. yüzyılda kullanılması (dört MEB özetinde aynı), Peçeneklerin Bizans ordusunda paralı askerliği.

## [2026-12-12] düzelt | TYT Tarih ve AYT Tarih, AYT denetçilerinin TYT derslerinde bulduğu noktalar (iki derste birlikte düzeltildi): 17.2 tuzağı "II. Balkan Savaşı'nı Osmanlı başlatmadı" oldu (Osmanlı savaşın tarafıdır; eski cümle taraf olmadığını söylüyordu); 17.1 / 19.1 "ataşemiliter" yazımı; 18.3 / 20.3 ayaklanma tablosunda "fetva ve dinî propagandayla çıkanlar" grubu "İstanbul Hükûmeti ile İtilaf Devletlerinin kışkırttığı ayaklanmalar" oldu (Koçgiri fetva kaynaklı değildir), Konya ayaklanması Delibaş Mehmet olarak düzeltildi (Bozkır 1919'dadır, BMM'den önce), harita yeniden çizildi; 18.3'e Anadolu Ajansı ve Hâkimiyet-i Millîye'nin meclisten önce kurulduğu notu eklendi, alıştırmadaki üç soru buna göre yeniden yazıldı (cevaplar aynı); 4.2'de Karahanlı unvanları kaynaktaki gibi "Hakan yerine Arslan Han: ad değişti, Türkçe kaldı" çerçevesine çekildi, Kutadgu Bilig kişileri kaynakla eşlendi; 14.3 / 16.3 İzmir–Aydın demir yolu iki derste aynı cümle (1866'da Aydın'a ulaştı; MEB özetinde 1867).

## [2026-12-12] denetle | İçerik denetimi (`.claude/uretim/icerik-denetimi.js`; TYT Coğrafya, TYT Felsefe, TYT Din Kültürü, AYT Edebiyat, AYT Coğrafya: 200 ders, 14 blok, her blokta bir tarayıcı ve bulguları çürütmeye çalışan bir doğrulayıcı). 20 bulgu: 2 çürütüldü, 10 düzeltildi, 8 yönetmene geldi. Düzeltilenler: TYT Coğrafya 3.1 (lodos güneybatı, poyraz kuzeydoğu), 3.3 (ortalama yükselti 1.141 m), 5.1 (yükseldikçe soğuma yalnız troposfere özgü değil); TYT Din 6.3 (Rahman: rahmeti sınırsız), 8.2 ("yalnızca" çıkarıldı); AYT Coğrafya 7.1 (iki doğru cevaplı Kendini dene seçeneği), 9.2 (yanlış derse gönderme); AYT Edebiyat 19.1 (realizm II. Dönem'de), 22.2 (parodi tanımı), 27.2 (alt yazı), 31.1 (Önce hatırla sorusu önceki dersten). Yönetmen kararları: TYT Din 8.2'ye medeniyet tanımının iki çerçevesini bağlayan not; TYT Felsefe 3.1 ve 11.5'e Aristoteles'in hem idealizm temsilcisi hem realizmin öncüsü sayılmasını açıklayan cümle; AYT Coğrafya 4.1'e sektör paylarında kaynaklar arası fark notu, 13.1'de çölleşme sözleşmesinin 1994'te kabul edildiği, 10.2'de "deniz avcılığı"; AYT Edebiyat 15.1 ve 19.1'de üç yazarın doğum yılı tek yıla çekildi (kaynaklar ayrışıyor; hiçbir soru yıla dayanmıyor).

## [2026-12-12] deneme | AYT Matematik: 10 deneme x 40 soru (Opus yazım + kör çözüm: 400 soruda anahtar uyuşmazlığı yok). Çapraz denetim 45 tekrar çifti buldu, 47 soru yeniden yazıldı. Üretim hattına "son denetim" aşaması eklendi (`deneme-uretim.js`): çapraz denetçinin yeniden yazdığı her soru ayrı bir ajanca kör çözülür. İlk tur (AYT Matematik 47 soru ve daha önce yayımlanmış derslerin 20 sorusu): 66/67 kör uyum, anahtar değişikliği yok, 3 küçük düzeltme (AYT Matematik 08 S26 çözüm cümlesi, TYT Felsefe 08 S4 alıştırmadan alınmış alıntılar, TYT Tarih 07 S5 doğrulanamayan çeldirici). Yönetmen: 03 S35'e şekil eklendi, 04 S24'te fonksiyon değiştirildi (derste çözümlü örnekle aynıydı).

## [2026-12-12] düzelt | Sayı seçeneklerinin sırası: `tools/denetle.py` artık beş seçeneği de tek bir sayı olan sorularda küçükten büyüğe sırayı denetliyor (kesir, ondalık virgül, binlik ayırıcı tanınır). Kuralı bozan 29 soru sıralandı, doğru cevap harfi seçenekle birlikte taşındı (çözümler ve doğru cevaplar aynı): TYT Biyoloji 5.2, 8.2, 12.1–12.5, 13.1, 14.3 (28 soru; ders ve alıştırma), AYT Matematik 10.3 alıştırma Soru 3. İçerik denetimi kuralı: "Önce hatırla"da önceki dersten en az bir soru aranır; adı yazılmış ön bilgi tekrarı (ör. "Fonksiyonun tersinden: …") bulgu sayılmaz (`icerik-denetimi.js`).

## [2026-12-12] deneme | AYT Türk Dili ve Edebiyatı: 10 deneme x 24 soru; AYT Tarih: 10 deneme x 10 soru (Opus yazım + kör çözüm + çapraz denetim + son kör çözüm). 13 dersin 130 denemesi tamamlandı.

## [2026-12-12] denetle | Kör çözümün körlüğü: denetçinin görev iletisine yazarın raporu (cevap anahtarını içerir) konuyordu; artık yazar raporunu dosyaya kaydeder, denetçi onu kör cevaplarını yazdıktan sonra okur. Bu kuraldan önce çözülmüş her şey yeniden kör çözüldü: 920 deneme sorusunda 915 uyum, anahtar değişikliği yok, 19 düzeltme; 29 derste 344/344. Kör çözümden sonra değişen sorular parmak iziyle bulunur (`deneme_plan.py iz` / `degisen`) ve değişiklik çıkmayan tura kadar yeni bir ajanca yeniden çözülür (denemelerde `deneme-uretim.js`, derslerde `ders-son.js`). Ajanlar geçici dosyalarını kendi `mktemp -d` klasöründe tutar; `tools/cizim.py` aynı kaynaktan her çalıştırmada aynı SVG'yi üretir.

## [2026-12-12] denetle | Tek tekrar tanımı (yazar, denetçi, çapraz denetçi aynı tanımı kullanır): aynı kök, parça, öncül kümesi, seçenek kümesi, sayılar ya da şekil; yalnız sayıları değişmiş aynı öykü; aynı kurgunun tersinden sorulması. Aynı bilginin başka bir durumda sorulması tekrar değildir. Yönetmenin tekrar saydığı soru elle değil `deneme-uretim.js` iş akışının `yenile` girdisiyle yeniden yazdırılır. Eski beş dersin denemelerinde çapraz denetim (TYT Türkçe 76, TYT Matematik 38, TYT Kimya 3, TYT Biyoloji 1 çift) ve yeniden yazılan 128 sorunun son kör çözümü yapıldı. `deneme_plan.py denetle` neredeyse aynı soruyu artık aynı denemenin içinde de yakalar (bir parçaya bağlı ikili sorular dışında).

## [2026-12-12] denetle | Derslerin bütün soruları kör çözüldü: `tools/kor.py` artık dersteki "Kendini dene" sorularını da (K1–K3) cevapsız verir; `--ders` dersin metnini soruların cevapları silinmiş olarak yazdırır. 740 dersin 9.903 sorusu, soruyu yazmamış bir ajanca anahtar görülmeden çözüldü: 9.866 uyum, uyuşmazlıkların hepsi çözenin kendi yanlışı, yanlış anahtar yok. 29 soru düzeltildi (ikinci savunulabilir cevap, kaynağa göre değişen ayrıntı, belirsiz ifade, bir şekil) ve son hâliyle yeniden çözüldü (29/29). Üç ajan bir bilgiye bakmak için ders dosyasında arama yapmış, arama çıktısında çözüm satırı da görünmüştü; görev metni ve `denetci.md` düzeltildi (ders dosyası açılmaz ve içinde aranmaz, bakılacaksa `kor.py --ders`), üç ders yeniden çözüldü (27/27).

## [2026-12-12] düzelt | Yönetmen düzeltmeleri: AYT Matematik 4.1 K3 çözümü (26 ve 64 çeldiricilerinin açıklaması), 14.2 ders metni (log N ≈ 2,54 ve 3,4); TYT Tarih 6.3 alıştırma Soru 8 çözümü; TYT Türkçe 1.1 tablosunda "çaydanlığın kulpu" yerine "iğnenin gözü" (kulp zaten temel anlamdadır); AYT Tarih 5.1 K2'de "Tebük Seferi" çeldiricisi "Mute Savaşı" oldu (yeniden kör çözüldü). Tarih derslerinde halifenin seçilmesiyle ilgili cümle ve Kürt Teâli Cemiyeti özet kartı düzeltildi.

## [2026-12-12] deneme | Deneme içi tekrar taraması: aynı denemede aynı konuyu aynı ayrıntılarla anlatan parçalar bulundu ve 14 soru `yenile` ile yeniden yazıldı (TYT Türkçe 01 S18, S21; 02 S3, S9, S10; 04 S16; 05 S12, S17, S18; 07 S14; 09 S15; 10 S16; AYT Matematik 07 S15; TYT Felsefe 09 S3: tek bir atıf cümlesine dayanmayan parça sorusu). 14 soru son hâliyle kör çözüldü (14/14). Eski denemelerin son denetimi başladı ve yarıda durduruldu: TYT Fizik 01–05, 07–09 ve TYT Kimya 02, 04 tamamlandı (69/70 kör uyum, anahtar değişikliği yok); dersteki ya da alıştırmadaki bir soruyu aynı sayılarla tekrar eden 12 soru değiştirildi (Fizik 01 S3, S7; 02 S6, S7; 03 S1, S7; 05 S4, S5, S6; 07 S3; 08 S6; Kimya 02 S4). Yarıda kalan ajanların bitirdiği değişiklikler: TYT Fizik 06 S1, S4, S6, S7 ve TYT Matematik 08 S5 yeniden yazıldı (hesapları yönetmen doğruladı). Bu 17 sorunun son hâli ve eski denemelerin kalan 40'ı henüz kör çözülmedi. Bilinen eksik: bu gece yeniden yazılan parçalardan kervansaray konusu üç denemede (TYT Türkçe 01 S21, 02 S9, 05 S17), Mors alfabesi iki denemede (02 S10, 05 S12) kullanıldı; sonraki turda ayrıştırılacak.

## [2026-12-12] denetle | Ders içi tekrar taraması (eski beş dersin 296 dersi, salt okunur): 173 derste 320 aday çift (çoğu "Kendini dene" sorusu ile alıştırma sorusu arasında). Henüz yeniden yazım yapılmadı; karar bekliyor.

## [2026-12-12] kaynak | MEBİ ham kaynakları tamam: 13 dersin 740 PDF ve metin dosyası `raw/mebi/` altında (yerel, git dışı).

## [2026-12-12] düzelt | TYT Türkçe denemelerinin 400 sorusu başka bir modelce (Antigravity, Gemini 4 Neon; salt okunur) kör çözüldü: 399/400 uyum, yanlış anahtar yok. Tartışılan tek soru (04 S36, noktalama) incelendi: anahtar doğru, değişiklik yok. Bulunan ayrıntılar düzeltildi: 08 S40'ta B çeldiricisi "değildi" yerine "değil" (ek fiilin düşen "i"sini ünlü düşmesi sayan kaynaklar var); 06 S34'te sınanan yazım "Türk Kahvesi" yerine "Ankara Keçisi" (aynı denemenin 12. sorusundaki parça doğru yazımı veriyordu); 09 S34 çözümünde harf adı "ke". Yazım tutarlılığı (dersin öğrettiği yazıma uyduruldu): 03 (kuyruklu yıldız, gök cismi, ön kol, akşamüstü), 05 S17 (otuz kırk), 09 (gök taşı, ipek böceği, ateş böceği), 10 S21 (tüy de); derslerde AYT Edebiyat 24.1 (akşamüstü), TYT Fizik 4.3 ve TYT Kimya 5.2 (gök taşı). 08 S40 ve 06 S34 son hâliyle yeniden kör çözülecek.

## [2026-12-12] düzelt | TYT Matematik denemelerinin 400 sorusu başka bir modelce (Antigravity, Gemini 4 Neon; salt okunur) kör çözüldü: 400/400 uyum, yanlış anahtar yok (bu gece yeniden yazılan 08 S5 dâhil). Bulunan ayrıntılar düzeltildi: 07 S29 kökünde "ya da" yerine "veya" (çözüm kapsayıcı "veya"yı hesaplıyordu; "ya da" ayrık bağlaçtır); 07 S11'de D ve E seçenekleri yer değiştirdi (10, 10 + 2√5; cevap C aynı); çözüm cümleleri: 06 S28 (60 çeldiricisinin açıklaması), 07 S19 (son şifre 894), 08 S40 (atılan piramidin tepesi E). `tools/denetle.py` sıra denetimi artık sade köklü biçimde yazılmış tek sayıları da (p ± q√n, q√n/r) okur; başka sıra hatası çıkmadı.

## [2026-12-12] denetle | Eski beş dersin denemeleri başka bir modelce (Antigravity, Gemini 4 Neon; salt okunur) baştan sona kör çözüldü: TYT Fizik 70/70, TYT Kimya 69/70 (tek fark çözenin kendi yanlışı), TYT Biyoloji 60/60; Türkçe ve Matematik ile birlikte 50 denemenin 1.000 sorusunda 998 uyum, yanlış anahtar yok. Bu gece son denetimde değişen 17 soru (TYT Fizik 01, 02, 03, 05, 06, 07, 08; TYT Kimya 02 S4; TYT Matematik 08 S5) son hâliyle bu turda kör çözüldü, hepsi anahtarla uyuştu. Bu turdan sonra düzeltilen dört sorunun (TYT Türkçe 06 S34, 08 S40; TYT Matematik 07 S11, S29) son çözümü ayrıca yapılıyor.

## [2026-12-12] denetle | Son düzeltilen dört soru (TYT Türkçe 06 S34, 08 S40; TYT Matematik 07 S11, S29) son hâliyle kör çözüldü: 4/4 uyum. 130 denemenin bütün soruları, son hâliyle, soruyu yazmamış ve değiştirmemiş bir çözücüce anahtar görülmeden çözülmüş durumda.

## [2026-12-13] düzeltme | Ders içi tekrarlar: 79 soru yeniden yazıldı (ilk bölüm); Türkçe denemelerinde üç parça
Eski derslerde aynı dersin başka bir sorusunu tekrar eden sorular (12 Aralık taramasının aday çiftleri) yeniden yazılıyor. Bu yayında kör çözümü biten bölüm var: TYT Biyoloji'de 28 ders (konu 1–8), TYT Kimya'da 4 ders (konu 1) ve TYT Türkçe denemelerinde konusu iki denemede geçen üç soru (01 S21, 02 S10, 05 S17; yeni konular başka hiçbir deneme sorusunda geçmiyor). 79 sorunun hepsi, yazmamış bir ajanca anahtar görülmeden çözüldü: 79/79 uyum. Kör çözenin sınırda bulduğu üç benzerlik (biyoloji 7.6 K1, 8.1 K1, 8.3 K1; sorulan bilgi farklı) olduğu gibi bırakıldı.
Kalan yeniden yazımlar (Biyoloji konu 9–17, Kimya konu 2–9, Türkçe dersleri, Fizik, Matematik) `ders-ici-tekrarlar` dalında duruyor; kör çözümleri bitmediği için yayımlanmadı. Fizik'te ve Matematik'te birkaç dersin yazımı da yarım.

## [2026-12-14] düzeltme | Ders içi tekrarlar: TYT Biyoloji tamamlandı (kalan 34 soru)
`ders-ici-tekrarlar` dalında bekleyen Biyoloji yeniden yazımları (konu 9–17, 18 ders, 34 soru) yazmamış bir ajanca anahtar görülmeden çözüldü: 34/34 uyum, değişiklik yok. Böylece Biyoloji'de taramanın 99 aday çiftinden 98'i giderildi (biri tekrar sayılmadı).

## [2026-12-14] düzeltme | Ders içi tekrarlar: TYT Matematik (38 ders, 55 soru)
Matematik'te taramanın aday çiftleri için yeniden yazılan sorular yazmamış bir ajanca anahtar görülmeden çözüldü: 58/58 uyum. 38 dersin 55 sorusu yayımlandı. Çözücü, Küme Problemleri (8.3) K2'nin yeni hâlinin aynı dersin iki alıştırma sorusunu tekrar ettiğini bildirdi; o ders ile yazımı bugün biten iki ders (26.1, 26.4) yeniden yazım ve kör çözümden sonra yayımlanacak.

## [2026-12-14] düzeltme | Ders içi tekrarlar: TYT Fizik (38 ders, 66 soru)
Fizik'te yeniden yazılan sorular yazmamış bir ajanca anahtar görülmeden çözüldü: 70/70 uyum. 38 dersin 66 sorusu yayımlandı. Çözücünün notlarıyla iki ders bekletildi: Genleşme (5.6) K2'de sıcak hava balonu yargısı daha kesin yazıldı (balondaki havanın kütlesi sabit denmiyor); Su Dalgalarının Özellikleri (9.4) dersinde "kâğıt" yazımı düzeltildi. İkisi ve yazımı bugün biten altı optik dersi (10.5–10.11) kör çözümden sonra yayımlanacak. AYT Matematik Süreklilik (17.4) ders metninde aynı yazım düzeltildi.

## [2026-12-14] düzeltme | Ders içi tekrarlar: TYT Kimya (14 ders, 25 soru) ve TYT Türkçe (20 ders, 30 soru)
Kimya ve Türkçe'de yeniden yazılan kalan sorular yazmamış bir ajanca anahtar görülmeden çözüldü: 61/61 uyum. Çözücünün notlarıyla iki ders bekletildi: Atom Modelleri (Kimya 2.1) K1'de olumsuz ifade kalın yazıldı; Noktalama İşaretleri 2 (Türkçe 6.2) K1'in E seçeneği, alıştırmadaki Soru 3'ün doğru seçeneğini soru işaretiyle birlikte verdiği için değiştirildi. İkisi kör çözümden sonra yayımlanacak.

## [2026-12-14] düzeltme | Ders içi tekrarlar: altı optik dersi (TYT Fizik 10.5–10.11, 12 soru) ve TYT Matematik 26.1, 26.4 (2 soru)
Bugün yeniden yazılan 14 soru yazmamış bir ajanca anahtar görülmeden çözüldü: 14/14 uyum, not yok. Fizik'te tekrar çiftleri için yazım böylece bitti (46 dersin 44'ü yayında; 5.6 ve 9.4 son kör çözümü bekliyor).

## [2026-12-14] düzeltme | Ders içi tekrarlar: TYT Matematik Küme Problemleri (8.3)
Dünkü K2, alıştırmadaki Soru 3 ve Soru 8'i tekrar ettiği için yeniden yazıldı (yaz kampı, "en çok biri" toplamından grubun tamamı; cevap 49). Yeni K2 yazmamış bir ajanca anahtar görülmeden çözüldü: uyumlu, not yok. Ders K1, K2, K3 değişiklikleriyle yayımlandı; Matematik'te tekrar çiftleri işi böylece bitti (41 ders, 58 soru).
