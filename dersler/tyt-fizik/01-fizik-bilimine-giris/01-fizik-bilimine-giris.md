---
baslik: Fizik Bilimine Giriş
ders: tyt-fizik
sure: 20 dk
kaynak: MEBİ Konu Özeti 6722c23d61
guncelleme: 2026-12-01
---
# Fizik Bilimine Giriş

<div class="giris" dir="rtl" lang="ar">

**الدرس ده عن إيه؟** ده أول درس في الفيزياء (fizik): يعني إيه فيزياء، وفروعها إيه، وإزاي بنقسّم الكميات اللي بنقيسها.

- هتعرف الفروع الأساسية زي الميكانيكا (mekanik) والديناميكا الحرارية (termodinamik) والبصريات (optik)، وكل فرع بيدرس إيه.
- هتفرّق بين الكميات الأساسية (temel büyüklükler) والكميات المشتقة (türetilmiş büyüklükler)، وبين الكمية القياسية (skaler) والكمية المتجهة (vektörel).
- هتجمع متجهين على نفس الخط وتطلع المحصلة (bileşke).

**ليه مهم؟** في TYT بييجي سؤال سهل من الجزء ده كل سنة تقريبًا، وتقسيم الكميات ده هتستعمله في كل دروس الفيزياء الجاية.

الدرس ٢٠ دقيقة بس، ركّز في الجداول وهتلاقيه سهل.

</div>

**Bu dersin sonunda:** bir olayın fiziğin hangi alt dalına girdiğini söyleyebilecek, verilen bir büyüklüğün temel mi türetilmiş mi, skaler mi vektörel mi olduğunu ayırabilecek ve aynı doğrultudaki iki vektörün bileşkesini bulabileceksin.

> **TYT'de yeri:** Fizik testinin başında genelde bu konudan bir soru olur. İki kalıp çok sık gelir: (1) "Aşağıdaki olaylardan hangisi ... alt dalının çalışma alanına girer?" ve (2) "I. ... II. ... III. ... büyüklüklerinden hangileri vektörel / temel büyüklüktür?" Ezber gibi görünür ama çeldiriciler hep karıştırılan çiftlerden (kütle–ağırlık, hız–sürat, ısı–sıcaklık) seçilir.

## Önce hatırla

Ortaokuldan bildiğin birim ve ölçme bilgisiyle ısın.

<details><summary>Ortaokuldan: 2,5 km kaç metredir? 750 g kaç kilogramdır?</summary>
$1 \text{ km} = 1000 \text{ m}$ olduğundan $2{,}5 \text{ km} = 2500 \text{ m}$. $1 \text{ kg} = 1000 \text{ g}$ olduğundan $750 \text{ g} = 0{,}75 \text{ kg}$. Fizikte hesaplara başlamadan önce birimleri hep aynı sisteme (SI) çevireceksin.
</details>

<details><summary>Ortaokuldan: Eşit kollu terazi neyi ölçer, dinamometre neyi ölçer?</summary>
Eşit kollu terazi <b>kütleyi</b> (kg), dinamometre <b>ağırlığı</b>, yani bir kuvveti (N) ölçer. Bu iki büyüklüğün farkı bugünün en önemli tuzaklarından biri.
</details>

## 1. Fizik nedir?

Yağmurlu bir günde otobüs şoförü durağa her zamankinden önce fren yapar. Neden? Islak yolda tekerlek ile yol arasındaki sürtünme azalır, araç daha uzun yolda durur. Mikrodalga fırının yemeği ısıtması, lambanın odayı aydınlatması, emniyet kemerinin seni koltukta tutması da aynı türden sorulardır: hepsinin cevabını fizik verir.

**Fizik**, madde ile enerji arasındaki ilişkiyi, bunların uzay ve zaman içindeki davranışını inceleyen bir doğa bilimidir.

- Bilgi **gözlem ve deneyle** elde edilir; bir fikir deneyle doğrulanmadıkça kabul görmez.
- İnceleme alanı çok geniştir: atomun içindeki parçacıklardan uzak galaksilere kadar.
- Doğrudan göremediğimiz şeyleri (atom, ışık, gezegen hareketi) anlamak için **modeller** kullanılır: çizim, matematiksel bağıntı, bilgisayar benzetimi.

## 2. Fiziğin alt dalları

Fizik büyüdükçe tek kişinin bütün alanı bilmesi imkânsızlaştı ve alan alt dallara ayrıldı. Sınavda en çok sorulan şey, **bir uygulamanın hangi alt dala girdiğidir.**

![Fizik kutusundan sekiz alt dala ok çıkan kavram haritası: mekanik, termodinamik, elektromanyetizma, optik, nükleer fizik, katıhâl fiziği, atom fiziği, yüksek enerji ve plazma fiziği; her kutuda dalın kısaca ne incelediği yazıyor.](gorsel/tyt-fizik/01-01-alt-dallar.svg "Her alt dalın altındaki iki üç kelime, o dalın anahtar sözcükleridir. Soru kökünde bu sözcükleri ara.")

| Alt dal | Ne inceler? | Günlük hayattan örnek |
|---|---|---|
| Mekanik | kuvvet, hareket, denge | köprü ve bina yapımı, uçağın uçması, roket, yarış arabasının biçimi |
| Termodinamik | ısı, sıcaklık, enerji, hâl değişimi | bina yalıtımı, kombi ve klima, küresel ısınma, hava olayları |
| Elektromanyetizma | elektrik yükü, akım, mıknatıs, manyetik alan | elektrik devreleri, elektromıknatıs, pusula |
| Optik | ışığın yapısı, yansıma, kırılma | gözlük, ayna, mercek, gökkuşağı |
| Nükleer fizik | atom çekirdeği, çekirdek tepkimeleri, radyasyon | nükleer santral, nükleer tıp, radyoaktif tarihleme |
| Katıhâl fiziği | kristal katıların elektrik, manyetik, optik, esneklik özellikleri | güneş paneli, şarjlı pil, hafızalı metal, akıllı kumaş |
| Atom fiziği | çekirdek ve elektronlardan oluşan atom, moleküller | LASER, elektron mikroskobu, lambalar, kuantum bilgisayar |
| Yüksek enerji ve plazma fiziği | atom altı parçacıklar, maddenin plazma hâli | parçacık hızlandırıcılar (CERN), uzay sanayisi |

**Mekaniğin üç bölümü.** Bir topu düşün:

| Bölüm | Ne yapar? | Topla örnek |
|---|---|---|
| Statik | **dengedeki** cisimleri inceler | rafta duran topu tutan kuvvetler |
| Kinematik | hareketi, **nedenine bakmadan** inceler | top saniyede kaç metre gidiyor, nerede olacak? |
| Dinamik | hareketi **kuvvet ve kütleyle birlikte** inceler | topa vurunca neden hızlandı, ne kadar hızlanır? |

> **Tuzak:** Güneş paneli "ışık" kelimesi yüzünden optiğe yazılmaz; panel bir kristal yarı iletkendir, **katıhâl fiziği**ne girer. LASER ise atom fiziğinin (ve yüksek enerji fiziğinin) konusudur, optiğin değil. Kinematik ile dinamiği ayıran tek şey **kuvvetin işin içinde olup olmadığıdır.**

## 3. Fizik ve diğer bilimler

Fizik doğayı anlamaya çalıştığı için hemen her alanla bağlantılıdır:

| Alan | Bağlantı |
|---|---|
| Kimya | fizikokimya |
| Biyoloji | biyofizik, canlı yapısı |
| Matematik | fizik yasaları matematiksel modellerle yazılır |
| Felsefe | bütün bilimlerin temeli |
| Mühendislik | fizik yasalarını uygular |
| Müzik ve sanat | notalar, ses yalıtımı, ışık ve renk |
| Spor | spor biyomekaniği |
| Astronomi | kütle çekimi, teleskopla gözlem |
| Arkeoloji | radyoaktif tarihleme ile eser yaşı |
| Coğrafya | pusula, gelgit, yağmur, rüzgâr |

## 4. Temel ve türetilmiş büyüklükler

**Örnek 1.** Bir koşucu 100 m'yi 20 s'de koşuyor. Ortalama sürati nasıl bulunur?

**Çözüm.** Sürati ölçen ayrı bir "temel cetvel" yoktur. Uzunluğu (100 m) ve zamanı (20 s) ölçer, böleriz:

$$\text{sürat} = \frac{100 \text{ m}}{20 \text{ s}} = 5 \text{ m/s}$$

Sürat, iki **temel** büyüklükten (uzunluk ve zaman) **türetildi**. Birimi de onların birimlerinden kuruldu: m/s.

**Kural:** Başka bir büyüklükle tanımlanamayan büyüklüklere **temel büyüklük**, temel büyüklükler kullanılarak tanımlananlara **türetilmiş büyüklük** denir. SI'da yedi temel büyüklük vardır:

| Temel büyüklük | Sembol | SI birimi | Ölçen alet |
|---|---|---|---|
| Uzunluk | $\ell$ | metre (m) | cetvel, metre |
| Kütle | $m$ | kilogram (kg) | eşit kollu terazi |
| Zaman | $t$ | saniye (s) | kronometre (saat) |
| Sıcaklık | $T$ | kelvin (K) | termometre |
| Elektrik akımı (akım şiddeti) | $i$ | amper (A) | ampermetre |
| Işık şiddeti | $I$ | kandela (cd) | fotometre |
| Madde miktarı | $n$ | mol (mol) | doğrudan ölçen alet yok |

Bazı türetilmiş büyüklükler: alan (m²), hacim (m³), hız (m/s), kuvvet (newton, N), enerji (joule, J), özkütle (kg/m³), basınç (pascal, Pa), direnç (ohm, Ω).

Yedi temel büyüklüğü tablodan bir kez kendin yazarak ezberle; sınavda "hangisi temel büyüklük **değildir**?" kalıbı çok gelir.

> **Tuzak:** "Gram" ve "santigrat derece" günlük birimlerdir; SI birimleri **kilogram** ve **kelvin**dir. Gerilim (volt) ve kuvvet (newton) temel değildir. Akım şiddeti **temeldir**, gerilim **türetilmiştir**.

## 5. Skaler ve vektörel büyüklükler

**Örnek 2.** Arkadaşın telefonda iki şey söylüyor: "Çantam 3 kg." ve "Okuldan çıkıp 300 m yürü." Hangisi tek başına yeterli?

**Çözüm.** "3 kg" demek kütleyi tam anlatır; yönü sorulmaz. "300 m yürü" ise eksiktir: hangi yöne? Kuzeye 300 m ile güneye 300 m seni farklı yerlere götürür.

**Kural:**
- **Skaler (yönsüz) büyüklük:** sayı ve birimle tam tanımlanır. Örnek: kütle, zaman, sıcaklık, enerji, basınç, özkütle, hacim, sürat, alınan yol.
- **Vektörel (yönlü) büyüklük:** sayı ve birime ek olarak **doğrultu, yön ve uygulama noktası** gerekir. Örnek: kuvvet $\vec{F}$, hız $\vec{v}$, ivme $\vec{a}$, yer değiştirme $\Delta\vec{x}$, ağırlık $\vec{G}$.

![Karar şeması: fiziksel büyüklük başka büyüklüklerle tanımlanmıyorsa temel büyüklüktür ve hepsi skalerdir; tanımlanıyorsa türetilmiştir. Türetilmiş büyüklüğün yönü yoksa skaler (enerji, basınç, hacim), yönü varsa vektörel (kuvvet, hız, ivme).](gorsel/tyt-fizik/01-01-buyukluk-karar.svg "İki soruyu sırayla sor. Yönü olan bir büyüklük hiçbir zaman temel büyüklük olamaz.")

> **Dikkat:** Temel büyüklüklerin **hepsi skalerdir**. Türetilmiş büyüklüklerin ise bir kısmı skaler (enerji, basınç), bir kısmı vektöreldir (kuvvet, hız). Yani "vektörel" duyduğun anda o büyüklük türetilmiştir.

### Karıştırılan çiftler

Sınavın sevdiği tablo budur. Her satırdaki iki büyüklük günlük dilde aynı sanılır ama fizikte farklıdır.

| Büyüklük | Temel / türetilmiş | Skaler / vektörel | SI birimi | Ölçen alet |
|---|---|---|---|---|
| Kütle | temel | skaler | kg | eşit kollu terazi |
| Ağırlık | türetilmiş (bir kuvvet) | vektörel | N | dinamometre |
| Sıcaklık | temel | skaler | K | termometre |
| Isı | türetilmiş (bir enerji) | skaler | J | kalorimetre kabıyla hesaplanır |
| Sürat | türetilmiş | skaler | m/s | (yol ÷ zaman) |
| Hız | türetilmiş | vektörel | m/s | (yer değiştirme ÷ zaman) |
| Basınç | türetilmiş | skaler | Pa (N/m²) | barometre, manometre |
| Basınç kuvveti | türetilmiş | vektörel | N | — |

> **Tuzak:** "Termometre ısıyı ölçer" yanlıştır; termometre **sıcaklığı** ölçer. "Terazi ağırlığı ölçer" de yanlıştır; eşit kollu terazi **kütleyi** ölçer. Hız ile süratin birimi aynıdır (m/s), ama biri yönlü biri yönsüzdür: aynı birim, aynı tür demek değildir.

## 6. Vektörlerin gösterimi ve eşitliği

Vektör, **ok** (yönlendirilmiş doğru parçası) ile gösterilir: okun boyu büyüklüğü, ucu yönü gösterir. Büyüklüğü $|\vec{a}|$ ya da kısaca $a$ diye yazılır.

![Kareli zeminde beş ok: a ve b sağa doğru 2 birim, e sola doğru 2 birim, c yukarı doğru 2 birim, d sola doğru 4 birim.](gorsel/tyt-fizik/01-01-vektorler.svg "Kareleri say: a ve b farklı yerde ama aynı boy ve yönde. e, a'nın tersi. c'nin boyu a ile aynı, yönü farklı. d, a'nın iki katı uzunlukta ve ters yönde.")

Şekle göre:

| İlişki | Neden? |
|---|---|
| $\vec{a} = \vec{b}$ | büyüklük aynı (2 br), yön aynı (sağa); yerlerinin farklı olması önemli değil |
| $\vec{a} = -\vec{e}$ | büyüklük aynı, yön ters; $\vec{a}$ ve $\vec{e}$ **zıt vektörlerdir** |
| $\vec{a} \neq \vec{c}$ ama $\lvert\vec{a}\rvert = \lvert\vec{c}\rvert$ | boyları eşit, yönleri farklı |
| $\vec{d} = -2\vec{a}$ | boyu 2 katı (4 br), yönü ters |

**İki vektörün eşit olması neye bağlıdır?**

| Bağlıdır | Bağlı değildir |
|---|---|
| büyüklüklerinin (boylarının) aynı olması | vektörlerin nerede çizildiği (başlangıç noktası) |
| doğrultu ve yönlerinin aynı olması | vektörlere verilen ad |

> **Tuzak:** Boyları eşit iki vektör, eşit vektör demek değildir. "$\lvert\vec{a}\rvert = \lvert\vec{c}\rvert$" doğru, "$\vec{a} = \vec{c}$" yanlış olabilir. Eksi işareti ($-\vec{a}$) büyüklüğü küçültmez, yalnızca **yönü çevirir**.

## 7. Bileşke vektör (aynı doğrultuda)

**Örnek 3.** Bir kanepeyi sen 3 birimlik, kardeşin 5 birimlik kuvvetle itiyor. (a) İkiniz de aynı yöne iterseniz, (b) karşılıklı iterseniz kanepeye etki eden net etki ne olur?

**Çözüm.**

1. Aynı yönde: etkiler toplanır, $R = 3 + 5 = 8$ br, sizin ittiğiniz yönde.
2. Zıt yönde: etkiler birbirini kısmen götürür, $R = 5 - 3 = 2$ br, **büyük olanın** (kardeşinin) yönünde.

![Kareli zeminde iki durum. Üstte aynı yönde 3 br ve 5 br'lik oklar uç uca ekleniyor, 8 br'lik kırmızı bileşke oku çıkıyor. Altta 3 br sağa ok ve onun ucundan başlayan 5 br sola ok; bileşke 2 br sola.](gorsel/tyt-fizik/01-01-bileske.svg "Uç uca ekle: ikinci okun başını birincinin ucuna koy. Bileşke, ilk okun başından son okun ucuna çizilen oktur. Zıt yönde bileşke büyük olanın yönündedir.")

**Kural:** Birden çok vektörün yaptığı etkiyi tek başına yapan vektöre **bileşke vektör** ($\vec{R}$) denir. Aynı doğrultudaki iki vektör için:

$$\text{aynı yönde: } R = a + b \qquad\qquad \text{zıt yönde: } R = \lvert a - b \rvert$$

Burada $a$ ve $b$ vektörlerin büyüklükleridir. Zıt yönde bileşkenin yönü büyük vektörün yönüdür. Eşit büyüklükte iki zıt vektörün bileşkesi sıfırdır.

Üç ya da daha çok vektör aynı doğrultudaysa bir yönü "+" seç, ötekini "−" say ve topla. Örneğin sağa 4, sağa 1, sola 7 birim: $4 + 1 - 7 = -2$, yani bileşke **2 br sola**.

> **Tuzak:** Zıt yönlü vektörlerde büyüklükleri toplamak ($3 + 5 = 8$) en sık hatadır. Bir başka hata da bileşkenin yönünü küçük vektörün yönü sanmaktır.

## 8. Bilim araştırma merkezleri

| Merkez | Nerede? | Ne yapar? |
|---|---|---|
| TÜBİTAK | Türkiye | doğa bilimleri araştırmalarını destekler, dergi, yarışma ve bilim şenlikleriyle bilim okuryazarlığını artırır |
| TENMAK | Türkiye | enerji, maden, nükleer teknoloji, radyasyon, parçacık hızlandırıcı çalışmaları |
| ASELSAN | Türkiye | savunma elektroniği: radar, elektro-optik, insansız sistemler, haberleşme |
| CERN | İsviçre-Fransa sınırı | parçacık hızlandırıcılar ve dedektörler; Higgs bozonu burada keşfedildi |
| NASA | ABD | uzay keşfi, Güneş sistemi araştırmaları, havacılık |
| ESA | Avrupa | Avrupa uzay programı, uydu teknolojileri |

CERN'deki çalışmaların yan ürünleri tıpta (PET, MR görüntüleme) ve bilgisayar çipi üretiminde kullanılır: temel bilim günlük hayata dönüşür.

## ÖSYM tuzakları

> **Işık var diye optik demek.** Güneş paneli katıhâl fiziğinin, LASER atom fiziğinin konusudur. Optik, ışığın yansıma, kırılma gibi davranışlarını inceler.

> **Kinematik ile dinamiği karıştırmak.** Hareketin nedeni (kuvvet) işin içindeyse dinamik, yalnızca hareketin kendisi anlatılıyorsa kinematiktir. Dengedeki cisim statiğin konusudur.

> **"Temel büyüklük vektörel olabilir" sanmak.** Yedi temel büyüklüğün hepsi skalerdir. Akım şiddetinin yönü konuşulsa da MEB sınıflandırmasında akım skaler kabul edilir.

> **Birim aynı, tür aynı sanmak.** Hız ve sürat ikisi de m/s'dir; biri vektörel, biri skaler. Basınç kuvveti (N) vektörel, basınç (Pa) skalerdir.

> **Isı–sıcaklık, kütle–ağırlık.** Sıcaklık temel (K, termometre), ısı türetilmiş (J). Kütle temel (kg, eşit kollu terazi), ağırlık türetilmiş ve vektörel (N, dinamometre).

> **Zıt vektörleri toplamak.** Aynı doğrultuda zıt yönlü iki vektörün bileşkesi farktır; yönü büyük olanın yönüdür.

## Kendini dene

### Soru 1
Aşağıdaki büyüklüklerden hangisi hem **türetilmiş** hem de **skaler** bir büyüklüktür?

A) Kütle
B) Enerji
C) Hız
D) Kuvvet
E) Zaman

**Cevap:** B
**Çözüm:** Enerji, kütle, uzunluk ve zamandan türetilir (birimi joule) ve yönü yoktur. Kütle ve zaman skalerdir ama temel büyüklüktür. Hız ve kuvvet türetilmiştir ama vektöreldir.

### Soru 2
Aynı doğrultuda bulunan, büyüklükleri 6 birim ve 2 birim olan zıt yönlü iki vektörün bileşkesinin büyüklüğü kaç birimdir?

A) 2
B) 3
C) 4
D) 8
E) 12

**Cevap:** C
**Çözüm:** Zıt yönde bileşke farka eşittir: $R = 6 - 2 = 4$ birim, 6 birimlik vektörün yönünde. $8$ büyüklükleri toplamaktır (aynı yön için doğru olurdu). $3$ büyüklükleri bölmek, $12$ çarpmaktır.

### Soru 3
Mekaniğin bölümleriyle ilgili,

I. Kinematik, cisimlerin hareketini harekete neden olan etkiyi dikkate almadan inceler.
II. Statik, hareket eden cisimleri kuvvetle birlikte inceler.
III. Dinamik, hareketi kuvvet ve kütleyi dikkate alarak inceler.

yargılarından hangileri doğrudur?

A) Yalnız I
B) Yalnız II
C) I ve II
D) I ve III
E) II ve III

**Cevap:** D
**Çözüm:** I doğru: kinematik yalnızca hareketi tarif eder. III doğru: dinamik hareketin nedenini (kuvvet) ve kütleyi işe katar. II yanlış: statik **dengedeki** cisimleri inceler; hareketi kuvvetle birlikte inceleyen dinamiktir.

## Özet kartı

- Fizik madde, enerji, uzay ve zaman arasındaki ilişkiyi gözlem ve deneyle inceler.
- Sekiz alt dal: mekanik, termodinamik, elektromanyetizma, optik, nükleer, katıhâl, atom, yüksek enerji ve plazma. Mekanik = statik (denge) + kinematik (nedensiz hareket) + dinamik (kuvvetle hareket).
- Yedi temel büyüklük: uzunluk (m), kütle (kg), zaman (s), sıcaklık (K), akım (A), ışık şiddeti (cd), madde miktarı (mol). Hepsi skaler.
- Vektörel büyüklükler (kuvvet, hız, ivme, yer değiştirme, ağırlık) hep türetilmiştir.
- Eşit vektör: aynı büyüklük + aynı yön; yeri önemsiz. $-\vec{a}$ yalnızca yönü çevirir.
- Aynı doğrultuda bileşke: aynı yönde $a + b$, zıt yönde $\lvert a - b \rvert$ (büyüğün yönünde).

## Sonraki adım

Alıştırmaya geç (aşağıdaki düğme). Sonraki konu: **Madde ve Özellikleri**, ilk ders **Kütle ve Hacim**. Orada bugün tabloya yazdığın kütle ve hacim büyüklüklerini ölçmeyi ve birimlerini çevirmeyi göreceksin.
