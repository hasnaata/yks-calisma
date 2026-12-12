---
baslik: Koordinat Sistemi
ders: tyt-cografya
sure: 20 dk
kaynak: MEBİ Konu Özeti bf5df8a9c0
guncelleme: 2026-12-12
---
# Koordinat Sistemi

<div class="giris" dir="rtl" lang="ar">

**الدرس ده عن إيه؟** عن الخطوط الوهمية اللي بنحدد بيها مكان أي نقطة على الأرض: خطوط العرض (paralel) وخطوط الطول (meridyen)، واللي بيكوّنوا مع بعض koordinat sistemi (نظام الإحداثيات).

- هتعرف الفرق بين enlem (درجة العرض) و boylam (درجة الطول)، وبين mutlak konum (الموقع المطلق) و göreceli konum (الموقع النسبي).
- هتتعلم إيه اللي بيتغيّر لما تمشي من Ekvator (خط الاستواء) ناحية القطبين، وإيه اللي بيفضل زي ما هو على نفس الخط.
- هتحسب المسافة بين مكانين على نفس خط الطول بقاعدة بسيطة: كل درجة حوالي 111 كيلومتر.

**ليه مهم؟** أسئلة "إيه اللي بيزيد وإيه اللي بيقل ناحية القطبين" بتيجي كتير في TYT، والدرس ده أساس درس الساعة اللي جاي.

خليك مركز على الفرق بين النوعين من الخطوط، والباقي هييجي لوحده.

</div>

**Bu dersin sonunda:** koordinatı verilen iki yeri enlem ve boylam bakımından karşılaştırıp hangi özelliklerinin aynı, hangilerinin farklı olduğunu söyleyebilecek ve aynı meridyendeki iki yer arasındaki uzaklığı hesaplayabileceksin.

> **TYT'de yeri:** "Ekvator'dan kutuplara gidildikçe aşağıdakilerden hangisi **azalmaz**?" kalıbı; aynı paralel ya da aynı meridyen üzerindeki iki yerde neyin aynı kaldığı; koordinatı verilen noktaları harita ya da tablo üzerinde yorumlama.

## Önce hatırla

<details><summary>Geçen dersten: Dönenceler ve kutup daireleri hangi enlemlerdedir? Bu değerleri ne belirler?</summary>
Dönenceler 23° 27', kutup daireleri 66° 33' enlemlerindedir. İkisini de eksen eğikliği belirler: kutup dairesi $90^\circ - 23^\circ27'$ ile bulunur. Bu derste bu çizgilerin birer "özel enlem" olduğunu göreceksin.
</details>

<details><summary>Geçen dersten: 21 Haziran'da öğle vakti gölgesi oluşmayan yer neresidir?</summary>
Yengeç Dönencesi (23° 27' K). Işınlar o gün oraya dik gelir.
</details>

## Coğrafi koordinat sistemi

Paralel ve meridyen çizgilerinin oluşturduğu ağa **coğrafi koordinat sistemi** denir. Dünya üzerindeki her noktanın ya da ülkenin yeri bu ağla tek bir değer çiftiyle belirlenir. Telefonundaki harita uygulaması, kargo takibi, acil yardım ekiplerinin yer bulması, belediye hizmetleri ve sosyal medyadaki konum paylaşımı bu sistemi kullanır.

Bir noktanın Dünya üzerinde bulunduğu yere **coğrafi konum** denir. Bir yerin özelliklerini ve zamanını belirlemek için önce konumunu bilmek gerekir.

![Coğrafi konum ikiye ayrılır: mutlak konum ve göreceli konum. Mutlak konum enlem ve boylamla, göreceli konum ise çevredeki kara, deniz ve komşulara göre anlatılır.](gorsel/tyt-cografya/03-01-konum.svg "Mutlak konum sayıyla verilir; göreceli konum çevreye göre anlatılır.")

| | Mutlak konum | Göreceli (özel) konum |
|---|---|---|
| Neye göre? | Ekvator ve Greenwich başlangıç meridyenine | Çevredeki kıta, deniz, boğaz, komşu ülke, yükselti gibi unsurlara |
| Nasıl ifade edilir? | Enlem ve boylam derecesiyle | Sözle: "üç tarafı denizlerle çevrili", "Orta Doğu'ya yakın" |
| Örnek | Ankara yaklaşık 40° K, 33° D | Türkiye üç kıtanın birbirine yaklaştığı yerdedir |

## Paraleller ve enlem

**Paralel**, Ekvator'a eşit uzaklıktaki noktaları birleştiren, 1° aralıklarla çizilmiş hayalî dairelerdir.

- Başlangıç paraleli **Ekvator**dur (0°). En uzun paralel dairesidir ve Dünya'yı **kuzey ve güney yarım küre**ye ayırır.
- Kuzeyde 90, güneyde 90 olmak üzere toplam **180 paralel** vardır.
- **Doğu–batı** yönünde uzanır; birbirini **kesmez**.
- Değerleri Ekvator'dan kutuplara doğru birer derece artar.
- Kutuplara doğru paralel dairelerinin **çevresi kısalır**.
- Ardışık iki paralel arası her yerde yaklaşık **111 km**'dir.

**Enlem**, bir noktanın Ekvator'a olan uzaklığının derece ($^\circ$), dakika ($'$) ve saniye ($''$) cinsinden değeridir. Bir noktanın enlemi, o noktayı Dünya'nın merkezine bağlayan doğrunun Ekvator düzlemiyle yaptığı açıdır.

![Solda yandan kesit: 40 derece kuzeydeki P noktası Dünya'nın merkezinde Ekvator düzlemiyle 40 derecelik açı yapar. Sağda Kuzey Kutbu'ndan bakış: 30 derece doğu meridyeni Greenwich ile kutupta 30 derecelik açı yapar.](gorsel/tyt-cografya/03-01-enlem-boylam.svg "Enlem Ekvator'dan, boylam Greenwich'ten ölçülen açıdır. Sağdaki çizimde doğuya gitmek saat yönünün tersine dönmektir.")

### Özel enlemler ve enlem kuşakları

Ekvator (0°), dönenceler (23° 27'), kutup daireleri (66° 33') ve kutup noktaları (90°) **özel enlemler**dir.

![Dünya haritası üzerinde Kuzey Kutup Dairesi, Yengeç Dönencesi, Ekvator, Oğlak Dönencesi ve Güney Kutup Dairesi kesikli çizgilerle; Greenwich başlangıç meridyeni dikey mavi çizgiyle gösterilmiş.](gorsel/tyt-cografya/03-01-ozel-enlemler.svg "Ekvator kuzey ile güneyi, Greenwich doğu ile batıyı ayırır. Türkiye hangi iki çizginin arasında kalıyor?")

| Enlem kuşağı | Aralık | Hatırlatma |
|---|---|---|
| Alçak enlemler | 0° – 23° 27' | Işınlar yılda en az bir kez dik gelir |
| Orta enlemler | 23° 27' – 66° 33' | Türkiye buradadır; dört mevsim belirgin |
| Yüksek enlemler | 66° 33' – 90° | Kutup daireleri içi; ışınlar çok eğik gelir |

### Ekvator'dan kutuplara gidildikçe

Bu liste TYT'nin en çok sorduğu listedir. Hepsinin kökü iki şeydir: ışınların düşme açısının azalması ve Dünya'nın şekli.

| Azalır | Artar |
|---|---|
| Güneş ışınlarının düşme açısı | Öğle vakti gölge boyu |
| Ortalama sıcaklık | Yer çekimi |
| Deniz suyunun sıcaklığı ve tuzluluğu | Gurup ve tan süresi |
| Çizgisel hız | Işınların atmosferde kat ettiği yol ve uğradığı kayıp |
| Tarım ve yerleşmenin üst sınırı | Gece ile gündüz süreleri arasındaki fark |
| Kalıcı (toktağan) kar sınırının yükseltisi | |
| Güneş'in ufuk düzleminden yüksekliği | |
| Paralel dairelerinin çevresi | |

Ayrıca bitki örtüsü kuşaklar oluşturur (Ekvator'da yağmur ormanları, kutba doğru tundra). Ekvator yönünden esen rüzgârlar sıcaklığı artırır, kutuplar yönünden esenler düşürür. Türkiye'de güneybatıdan esen lodos ılık, kuzeydoğudan esen poyraz soğuktur.

> **Dikkat:** Aynı enlemdeki yerler Ekvator'a ve kutuplara eşit uzaklıktadır. Bu yüzden ışınları **aynı açıyla** alır; **gece–gündüz süreleri, çizgisel hızları, yer çekimleri, gurup ve tan süreleri aynıdır**. Yerel saatleri, yükseltileri ve iklimleri ise farklı olabilir.

## Meridyenler ve boylam

**Meridyen**, kutup noktalarında birleşen ve Ekvator'u dik kesen hayalî **yarım daire** yaylarıdır.

- Başlangıç meridyeni Londra'daki **Greenwich**ten geçer (0°). Dünya'yı **doğu ve batı yarım küre**ye ayırır.
- Doğuda 180, batıda 180 olmak üzere toplam **360 meridyen** vardır.
- **Kuzey–güney** yönünde uzanır; kutup noktalarında birleşir.
- Değerleri Greenwich'ten doğuya ve batıya birer derece artar.
- Hepsinin uzunluğu **aynıdır** (hepsi bir kutuptan öbürüne gider).
- **Aynı meridyendeki bütün noktaların yerel saati aynıdır.**
- Ardışık iki meridyen arasındaki yerel saat farkı her yerde **4 dakikadır**.
- Ardışık iki meridyen arasındaki uzaklık yalnızca **Ekvator'da 111 km**'dir; kutuplara doğru daralır, kutupta sıfır olur.
- Aynı meridyendeki bütün noktalarda Güneş'in aynı anda doğup batması **yalnızca ekinokslarda** (21 Mart, 23 Eylül) olur. Diğer günlerde gündüz süreleri farklı olduğu için doğuş anları ayrılır.

![Ardışık iki meridyen arasındaki uzaklık: Ekvator'da 111, 30 derecede 96, 45 derecede 78, 60 derecede 56, 75 derecede 29 kilometre, kutupta sıfır.](gorsel/tyt-cografya/03-01-meridyen-araligi.svg "Paraleller arası 111 km'de sabit kalır; meridyenler arası ise kutba doğru daralır, 60° enleminde Ekvator'dakinin yaklaşık yarısıdır.")

![Greenwich'teki Kraliyet Gözlemevi'nin taş döşeli avlusu; avluyu enine kesen metal şerit başlangıç meridyenini gösteriyor, ziyaretçiler şeridin üstünde fotoğraf çektiriyor.](gorsel/tyt-cografya/03-01-greenwich.jpg "Avluyu enine kesen metal şerit başlangıç meridyenidir. Şeridin bir yanı doğu, öbür yanı batı yarım küredir. Görsel: Ollios, CC BY-SA 3.0.")

**Boylam**, bir noktanın başlangıç meridyenine olan uzaklığının derece, dakika ve saniye cinsinden değeridir. Boylam **yerel saati** ve mutlak konumu belirler; iklim üzerinde enlem gibi doğrudan etkisi yoktur.

**Antimeridyen:** Bir meridyeni 180°'ye tamamlayan, Dünya'nın öbür yüzündeki meridyendir. İkisinin dereceleri toplamı 180'dir ve aralarında **12 saat** yerel saat farkı vardır.

**Çözümlü örnek:** 40° D meridyeninin antimeridyeni nedir?
Toplam 180 olmalı: $180 - 40 = 140$. Öbür yüzde olduğu için yarım küre değişir: **140° B**. Aralarındaki açı $40 + 140 = 180^\circ$, saat farkı $180 \cdot 4 = 720$ dakika = 12 saattir.

## Paralel mi, meridyen mi?

| | Paralel | Meridyen |
|---|---|---|
| Biçim | Tam daire | Yarım daire yayı |
| Sayı | 180 | 360 |
| Yön | Doğu–batı | Kuzey–güney |
| Başlangıç | Ekvator | Greenwich |
| Uzunluk | Kutba doğru kısalır | Hepsi eşit |
| İki çizgi arası | Her yerde ≈ 111 km | Ekvator'da 111 km, kutba doğru daralır |
| Belirlediği değer | Enlem: iklim, ışın açısı, gün süresi | Boylam: yerel saat |

### Aynı meridyendeki iki yer arası uzaklık

Aynı meridyendeki iki noktanın enlem farkını 111 ile çarp. Noktalar aynı yarım küredeyse enlemleri **çıkar**, farklı yarım küredeyse **topla**.

**Çözümlü örnek:** 30° D meridyenindeki K noktası 40° K, L noktası 10° G enlemindedir. Aralarındaki uzaklık yaklaşık kaç km'dir?

- Farklı yarım küreler: $40 + 10 = 50$ paralel aralığı.
- Uzaklık: $50 \cdot 111 = 5550$ km.

## ÖSYM tuzakları

> "Aynı enlemdeki yerlerin yerel saati aynıdır" **yanlıştır**. Yerel saati aynı olanlar **aynı meridyendeki** yerlerdir. Aynı enlemde aynı olan; ışın açısı, gün süresi, çizgisel hız ve yer çekimidir.

> 111 km kuralı **paraleller arası** için her yerde geçerlidir; **meridyenler arası** için yalnızca Ekvator'da geçerlidir.

> Ekvator'dan kutba gidildikçe **yer çekimi, gölge boyu, gurup–tan süresi** artar; çoğu öğrenci bunları da "azalır" sütununa yazar.

> Aynı meridyende Güneş'in aynı anda doğması her gün olmaz, **yalnızca ekinokslarda** olur. Yerel saatin aynı olması ise her gün geçerlidir.

> Enlem iklimi etkiler, boylam etkilemez. Boylamın asıl sonucu **saat farkıdır**.

## Kendini dene

### Soru 1
Ekvator'dan kutuplara doğru gidildikçe aşağıdakilerden hangisi **azalır**?

A) Yer çekimi
B) Gurup ve tan süresi
C) Işınların atmosferde kat ettiği yol
D) Çizgisel hız
E) Gece ile gündüz süreleri arasındaki fark

**Cevap:** D
**Çözüm:** Kutba yaklaştıkça noktanın 24 saatte dolaştığı paralel dairesi kısalır, bu yüzden çizgisel hız azalır. Yer çekimi, gurup–tan süresi, ışınların atmosferdeki yolu ve gece–gündüz farkı ise kutba doğru artar.

### Soru 2
Aynı meridyen üzerindeki K noktası 40° K, L noktası 20° G enlemindedir.

K ile L arasındaki uzaklık yaklaşık kaç km'dir?

A) 2220
B) 4440
C) 6660
D) 7770
E) 8880

**Cevap:** C
**Çözüm:** Noktalar farklı yarım kürede olduğu için enlemler toplanır: $40 + 20 = 60$ paralel aralığı, $60 \cdot 111 = 6660$ km. 2220 km enlemleri çıkarmaktan (40 − 20) gelir.

### Soru 3
"Rize, Karadeniz kıyısında, kıyıya paralel uzanan dağların önündeki dar bir şeritte kurulmuştur." Bu cümle Rize'nin hangi özelliğini anlatır?

A) Mutlak konum
B) Göreceli konum
C) Enlem derecesi
D) Boylam derecesi
E) Antimeridyen

**Cevap:** B
**Çözüm:** Cümlede sayı yok; Rize'nin yeri çevresindeki denize ve dağlara göre anlatılıyor. Bu göreceli (özel) konumdur. Mutlak konum ise enlem ve boylam değerleriyle verilir; enlem ve boylam derecesi de birer sayıdır.

## Özet kartı

- Coğrafi konum ikidir: mutlak (enlem–boylam) ve göreceli (çevreye göre).
- Paralel: 180 tane, doğu–batı uzanır, başlangıcı Ekvator, arası her yerde ≈ 111 km.
- Meridyen: 360 tane, kuzey–güney uzanır, başlangıcı Greenwich, arası 4 dakika; Ekvator'da 111 km, kutba doğru daralır.
- Özel enlemler: 0°, 23° 27', 66° 33', 90°. Alçak, orta, yüksek enlem kuşakları bunlarla ayrılır.
- Kutba doğru: açı, sıcaklık, çizgisel hız azalır; gölge, yer çekimi, gurup–tan süresi artar.
- Aynı enlem: aynı açı ve gün süresi. Aynı meridyen: aynı yerel saat. Antimeridyenle fark 12 saat.

## Sonraki adım

Alıştırmaya geç (aşağıdaki düğme). Sonra "Azalır / Artar" tablosunu ezberden bir kâğıda yaz. Sonraki derste boylamın sonucu olan **yerel saat ve ulusal saat** hesaplarına geçeceğiz; "1° = 4 dakika" kuralı orada her soruda karşına çıkacak.
