---
baslik: Özkütle
ders: tyt-fizik
sure: 20 dk
kaynak: MEBİ Konu Özeti d497096e91
guncelleme: 2026-12-13
---
# Özkütle

<div class="giris" dir="rtl" lang="ar">

**الدرس ده عن إيه؟** عن الكثافة (özkütle): ليه حتة نحاس تغطس في المية وحتة خشب بنفس الحجم تعوم.

- هتعرف إن الكثافة هي الكتلة (kütle) اللي في كل وحدة حجم (hacim)، وإنها بتميّز المادة عن غيرها.
- هتقرا رسم الكتلة والحجم، وتفهم إن ميل الخط (eğim) هو الكثافة.
- هتحسب كثافة الخليط (karışım) لما نخلط سائلين، وتعرف السائل التقيل بينزل فين.

**ليه مهم؟** في TYT بييجي سؤال رسم بياني أو خليط من الدرس ده كتير، وهتحتاجه بعدين في دروس الضغط والطفو.

الدرس ٢٠ دقيقة، وأغلبه فكرة واحدة بس لو فهمتها صح هتريّحك في أسئلة كتير.

</div>

**Bu dersin sonunda:** bir cismin kütle ve hacminden özkütlesini hesaplayabilecek, kütle–hacim grafiğinden özkütleyi okuyabilecek ve iki sıvının karışımının özkütlesini bulabileceksin.

> **TYT'de yeri:** Özkütle sorusu genelde üç kalıpta gelir: (1) kütle–hacim grafiğinden özkütle karşılaştırma, (2) "eşit hacim / eşit kütle" karışım sorusu, (3) "I. kütle II. hacim III. özkütle" yargılarından hangilerinin değiştiği. Hesap hafiftir; puan kaybı genelde "özkütle miktara bağlıdır" yanılgısından gelir.

## Önce hatırla

<details><summary>Geçen dersten: Dereceli silindirde 50 mL su var. Düzensiz bir taş atılınca su seviyesi 80 mL'ye çıkıyor. Taşın hacmi kaç cm³'tür?</summary>
Taş, kendi hacmi kadar suyun yerini değiştirir: $V_{taş} = 80 - 50 = 30$ mL. $1 \text{ mL} = 1 \text{ cm}^3$ olduğundan <b>30 cm³</b>. Bugün bu hacmi kütleyle birleştirip özkütleyi bulacaksın.
</details>

<details><summary>Geçen dersten: Kütlesi 2 kg olan bir cisim Ay'a götürülürse kütlesi değişir mi? Kütle hangi aletle ölçülür?</summary>
<b>Değişmez.</b> Kütle madde miktarıdır, bulunduğu yere bağlı değildir. Eşit kollu terazi ile ölçülür. Değişen, ağırlıktır ($G = m \cdot g$).
</details>

## 1. Aynı boyut, farklı kütle

Aynı büyüklükte iki küp düşün: biri bakır, biri tahta. Suya atınca bakır batar, tahta yüzer. Teraziye koyunca bakır çok daha ağır gelir. Tersini de yapabilirsin: terazide **eşit kütleli** bir bakır parçası ile bir tahta parçası koyarsan tahta parçanın çok daha büyük olduğunu görürsün.

Demek ki her maddenin **1 cm³'üne düşen kütle** farklıdır. Bu büyüklüğe **özkütle** (yoğunluk) denir.

**Örnek 1.** Boyutları $5 \text{ cm} \times 4 \text{ cm} \times 5 \text{ cm}$ olan dolu bir alüminyum blokun kütlesi $270$ g'dır. Özkütlesi kaç g/cm³'tür? Kaç kg/m³'tür?

**Çözüm.**

1. Hacim: $V = 5 \cdot 4 \cdot 5 = 100 \text{ cm}^3$.
2. Özkütle: $d = \dfrac{m}{V} = \dfrac{270 \text{ g}}{100 \text{ cm}^3} = 2{,}7 \text{ g/cm}^3$.
3. Birim çevirme: $1 \text{ g/cm}^3 = 1000 \text{ kg/m}^3$, yani $2{,}7 \text{ g/cm}^3 = 2700 \text{ kg/m}^3$.

**Kural:**

$$d = \frac{m}{V}$$

- $d$: özkütle (SI birimi kg/m³; günlük hayatta g/cm³)
- $m$: kütle (kg ya da g)
- $V$: hacim (m³ ya da cm³)

Özkütle **skaler** ve **türetilmiş** bir büyüklüktür. Akılda tutman gereken bir değer: suyun özkütlesi yaklaşık $1 \text{ g/cm}^3$, yani $1000 \text{ kg/m}^3$'tür.

> **Tuzak:** $1 \text{ g/cm}^3$, $1000 \text{ kg/m}^3$'e eşittir; $0{,}001$'e değil. Neden? $1 \text{ m}^3 = 1\,000\,000 \text{ cm}^3$; $1 \text{ cm}^3$'te 1 g varsa $1 \text{ m}^3$'te $1\,000\,000$ g, yani $1000$ kg vardır.

## 2. Özkütle neye bağlıdır?

Bir demir çubuğu ikiye kes. Her parçanın kütlesi de hacmi de yarıya iner; ama oran ($\frac{m}{V}$) aynı kalır. Bu yüzden **aynı maddeden yapılmış iki dolu cismin özkütlesi aynıdır**, büyüklükleri ne olursa olsun.

Bu, özkütleyi bir **ayırt edici özellik** yapar: aynı sıcaklık ve basınçta iki saf maddenin özkütlesi farklıysa bunlar farklı maddelerdir.

| Özkütle neye bağlıdır? | Özkütle neye bağlı değildir? |
|---|---|
| Maddenin cinsine (altın 19,3, alüminyum 2,7 g/cm³) | Madde miktarına (kütleye, hacme) |
| Sıcaklığa (ısınan cisim genleşir, $V$ artar, $d$ azalır) | Cismin şekline (küp de olsa küre de olsa) |
| Basınca (özellikle gazlarda: sıkıştırılan gazın $d$'si artar) | Bulunduğu yere (Ay'da da aynıdır) |
| Maddenin hâline (katı, sıvı, gaz) | Kabın büyüklüğüne |

Üç büyüklüğü karıştırmamak için:

| | Kütle | Hacim | Özkütle |
|---|---|---|---|
| Tanım | Madde miktarı | Kapladığı yer | Birim hacimdeki kütle |
| Sembol, SI birimi | $m$, kg | $V$, m³ | $d$, kg/m³ |
| Temel mi? | Temel | Türetilmiş | Türetilmiş |
| Ayırt edici mi? | Hayır (ortak özellik) | Hayır (ortak özellik) | **Evet** |
| Cisim ikiye kesilince | Yarıya iner | Yarıya iner | **Değişmez** |

> **Tuzak:** "Büyük cisim daha yoğundur" diye düşünme. 1 ton demir ile 1 çivinin özkütlesi aynıdır. Ama bir cismin **içinde boşluk** varsa $\frac{m}{V}$ ile bulduğun değer maddenin özkütlesinden küçük çıkar. Gemiler çelikten yapıldığı hâlde içlerindeki büyük hava boşlukları yüzünden ortalama özkütleleri küçüktür.

## 3. Grafikler

Aynı maddeden bir parça al, kütlesini iki katına çıkar: hacmi de iki katına çıkar. Kütle ile hacim **doğru orantılıdır**, oranları sabittir. Bu yüzden aynı madde için üç grafik şöyle görünür:

![Yan yana üç grafik. Kütle–hacim grafiği orijinden geçen eğik bir doğru. Özkütle–hacim grafiği yatay bir doğru. Özkütle–kütle grafiği yatay bir doğru.](gorsel/tyt-fizik/02-02-grafikler.svg "Kütle ve hacim birlikte artar (eğik doğru). Özkütle ise hacim ya da kütle artarken sabit kalır (yatay doğru).")

**Örnek 2.** Grafik X ve Y maddelerinin kütle–hacim grafiğidir. Özkütlelerini bul ve karşılaştır.

![Kütle–hacim grafiği. X doğrusu 20 cm³'te 60 g noktasından, Y doğrusu 40 cm³'te 40 g noktasından geçiyor. İkisi de orijinden başlıyor.](gorsel/tyt-fizik/02-02-egim.svg "Dikliğe bak: daha dik doğru, aynı hacimde daha çok kütle demektir. X daha diktir.")

**Çözüm.**

1. X doğrusundan bir nokta oku: $V = 20 \text{ cm}^3$, $m = 60$ g. $d_X = \dfrac{60}{20} = 3 \text{ g/cm}^3$.
2. Y doğrusundan bir nokta oku: $V = 40 \text{ cm}^3$, $m = 40$ g. $d_Y = \dfrac{40}{40} = 1 \text{ g/cm}^3$.
3. $d_X = 3 \cdot d_Y$. Aynı hacimde X, Y'nin üç katı kütlelidir.

**Kural:** Kütle–hacim grafiğinde doğrunun **eğimi özkütleyi** verir: $\text{eğim} = \dfrac{m}{V} = d$. Doğru ne kadar dikse özkütle o kadar büyüktür.

> **Tuzak:** Eksenlere bak. Grafik **hacim–kütle** ise (hacim dikey eksende) eğim $\frac{V}{m}$, yani $\frac{1}{d}$ olur; o zaman **daha yatık** doğru daha büyük özkütlelidir.

## 4. Karışmayan sıvılar

Bir bardağa bal, su ve zeytinyağı dök, bekle. Hangi sırayla dökersen dök, sonunda bal en altta, zeytinyağı en üstte toplanır.

![Bir kapta üç katman: en altta bal, ortada su, en üstte zeytinyağı. Yanında aşağı doğru kırmızı ok: özkütle artar.](gorsel/tyt-fizik/02-02-katmanlar.svg "Aşağı indikçe özkütle artar: zeytinyağı < su < bal.")

**Kural:** Birbirine karışmayan sıvılarda özkütlesi **büyük** olan dibe çöker, **küçük** olan üstte kalır. Sıvıya bırakılan bir katı da aynı mantıkla yerleşir: özkütlesi sıvınınkinden küçükse yüzer, büyükse batar. Bu, kaldırma kuvveti dersinde ayrıntılı görülecek.

## 5. Karışan sıvılar: karışımın özkütlesi

**Örnek 3.** Özkütlesi $1 \text{ g/cm}^3$ olan sudan ve $0{,}8 \text{ g/cm}^3$ olan alkolden karışım yapılıyor (karışınca toplam hacmin değişmediğini kabul et).

(a) Her birinden $100 \text{ cm}^3$ alınırsa karışımın özkütlesi kaçtır?
(b) Her birinden $80$ g alınırsa?

**Çözüm.** Karışımın özkütlesi her zaman **toplam kütle / toplam hacim**dir.

(a) Kütleler: $100 \cdot 1 = 100$ g ve $100 \cdot 0{,}8 = 80$ g.
$d_k = \dfrac{100 + 80}{100 + 100} = \dfrac{180}{200} = 0{,}9 \text{ g/cm}^3$. Bu, iki özkütlenin tam ortalamasıdır.

(b) Hacimler: $\dfrac{80}{1} = 80 \text{ cm}^3$ ve $\dfrac{80}{0{,}8} = 100 \text{ cm}^3$.
$d_k = \dfrac{80 + 80}{80 + 100} = \dfrac{160}{180} \approx 0{,}89 \text{ g/cm}^3$. Ortalamadan küçük, alkole daha yakın.

**Neden (b)'de küçük çıktı?** Kütleler eşitse özkütlesi küçük sıvının **hacmi daha büyüktür** (aynı kütle daha çok yer kaplar). Karışımda o sıvıdan hacimce daha fazla vardır, sonuç ona yaklaşır.

**Kural:**

$$d_{karışım} = \frac{m_1 + m_2}{V_1 + V_2} = \frac{d_1 V_1 + d_2 V_2}{V_1 + V_2}$$

| Durum ($d_1 > d_2$) | Karışımın özkütlesi |
|---|---|
| Her zaman | $d_2 < d_k < d_1$ (ikisinin arasında) |
| Eşit hacim | $d_k = \dfrac{d_1 + d_2}{2}$ (tam ortada) |
| Eşit kütle | Ortadan küçük, $d_2$'ye yakın |
| Hacimce hangisi fazlaysa | Onun özkütlesine yakın |

![Sayı doğrusu: 0,8 (d2) ile 1,2 (d1) arası. Ortada 1,0: eşit hacim. 0,96'da kırmızı nokta: eşit kütle. Sol yarı V2 büyükse, sağ yarı V1 büyükse.](gorsel/tyt-fizik/02-02-karisim.svg "Karışım hep iki değerin arasındadır. Hacimce fazla olan sıvı sonucu kendi tarafına çeker; eşit kütlede bu, özkütlesi küçük olandır.")

> **Tuzak:** Ortalama formülünü $\left(\frac{d_1 + d_2}{2}\right)$ yalnızca **eşit hacimde** kullan. Eşit kütlede ya da farklı hacimlerde mutlaka toplam kütle / toplam hacim hesapla.

## 6. Günlük hayatta özkütle

- **Alaşımlar:** Metalleri karıştırarak istenen özkütlede malzeme üretilir. Uçak gövdesi ve araç jantı için özkütlesi küçük, dayanıklı alaşımlar seçilir; aynı hacimde daha hafif gövde daha az yakıt harcar. Karbon fiber gibi çok hafif ama sağlam malzemeler bu yüzden yaygınlaşıyor.
- **Ebru sanatı:** Suya kitre katılır; kitre karışımın özkütlesini artırır ve damlatılan boyalar batmadan yüzeyde kalıp desen oluşturur.
- **Tarihten:** Arşimet (Archimedes), aynı hacimdeki altın ve gümüşün farklı ağırlıkta olduğunu fark etmişti. Müslüman bilgin Abdurrahman el-Hazini de "hikmet terazisi" ile birçok maddenin özkütlesini, bugünkü değerlere çok yakın ölçmüştür.

## ÖSYM tuzakları

> **Miktara bağlamak.** "Kütle iki katına çıkarsa özkütle de iki katına çıkar" yanlıştır. Aynı maddenin kütlesi artarsa hacmi de aynı oranda artar; özkütle değişmez.

> **Eşit kütlede ortalama almak.** $1$ ve $0{,}8$ g/cm³'lük sıvılardan eşit kütle karışımı $0{,}9$ değil, yaklaşık $0{,}89$'dur. Seçeneklerde $0{,}9$ hazır bekler.

> **Eksenleri ters okumak.** Hacim–kütle grafiğinde (hacim dikeyde) dik doğru **küçük** özkütle demektir.

> **Birim çevirme.** $2{,}7 \text{ g/cm}^3 = 2700 \text{ kg/m}^3$. $2{,}7 \cdot 10^{-3}$ yazmak en sık hatadır.

> **Isıtmayı unutmak.** Isıtılan cismin kütlesi değişmez ama hacmi artar; özkütlesi **azalır**. Özkütle ancak "aynı sıcaklık ve basınçta" ayırt edicidir.

## Kendini dene

### Soru 1
Bir kenarı $2$ cm olan dolu bir küpün kütlesi $21{,}6$ g'dır. Küpün yapıldığı maddenin özkütlesi kaç g/cm³'tür?

A) 0,37
B) 2,7
C) 5,4
D) 10,8
E) 21,6

**Cevap:** B
**Çözüm:** Hacim $V = 2^3 = 8 \text{ cm}^3$. $d = \dfrac{21{,}6}{8} = 2{,}7 \text{ g/cm}^3$. $5{,}4$, hacmi $2^2 = 4$ alan; $10{,}8$, kütleyi kenara bölen; $0{,}37$ ise $\frac{V}{m}$ hesaplayan öğrencinin bulduğu değerdir.

### Soru 2
Dolu bir bakır silindir ortadan ikiye kesiliyor. Parçalardan biri için, ilk silindire göre

I. kütlesi azalır,
II. özkütlesi azalır,
III. hacmi azalır

yargılarından hangileri doğrudur?

A) Yalnız I
B) Yalnız II
C) I ve II
D) I ve III
E) I, II ve III

**Cevap:** D
**Çözüm:** Parçanın kütlesi de hacmi de yarıya iner (I ve III doğru). Oranları değişmediği için özkütle aynı kalır; II yanlıştır. Özkütle madde miktarına bağlı değildir.

### Soru 3
Özkütleleri $1{,}2 \text{ g/cm}^3$ ve $2{,}4 \text{ g/cm}^3$ olan, birbiriyle homojen karışan iki sıvıdan **eşit kütlede** alınarak bir karışım hazırlanıyor. Karışımın özkütlesi kaç g/cm³'tür? (Karışınca toplam hacim değişmiyor.)

A) 0,8
B) 1,2
C) 1,6
D) 1,8
E) 2,0

**Cevap:** C
**Çözüm:** Her iki sıvıdan $24$ g aldığımızı düşünelim. Hacimler $V_1 = \dfrac{24}{1{,}2} = 20 \text{ cm}^3$ ve $V_2 = \dfrac{24}{2{,}4} = 10 \text{ cm}^3$ olur. Karışımın özkütlesi $d_k = \dfrac{24 + 24}{20 + 10} = \dfrac{48}{30} = 1{,}6 \text{ g/cm}^3$'tür. $1{,}8$ eşit hacim ortalamasını almak, $0{,}8$ toplam kütleyi $24$ g alıp ikiye katlamayı unutmak, $2{,}0$ ise sonucun büyük özkütleye yakın olacağını sanmaktır.

## Özet kartı

- Özkütle: $d = \dfrac{m}{V}$; skaler, türetilmiş; SI'da kg/m³. $1 \text{ g/cm}^3 = 1000 \text{ kg/m}^3$; su $\approx 1 \text{ g/cm}^3$.
- Aynı sıcaklık ve basınçta ayırt edici özelliktir; madde miktarına, şekle, yere bağlı değildir.
- Isınan cismin hacmi artar, özkütlesi azalır. İçi boşluklu cismin ortalama özkütlesi maddeninkinden küçüktür.
- Kütle–hacim grafiğinde eğim = özkütle; dik doğru = büyük özkütle.
- Karışmayan sıvılarda yoğun olan altta. Karışımda $d_k = \dfrac{m_1 + m_2}{V_1 + V_2}$; sonuç iki değerin arasında.
- Eşit hacim → tam ortalama; eşit kütle → küçük özkütleye yakın.

## Sonraki adım

Alıştırmaya geç (aşağıdaki düğme). Sonraki ders: **Dayanıklılık**. Orada bir cismin kesit alanı ile hacmi arasındaki oranın, cisim büyüdükçe neden küçüldüğünü göreceksin; bugünkü "oran" düşüncesi orada da işine yarayacak.
