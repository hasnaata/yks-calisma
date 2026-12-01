---
baslik: Ohm Yasası ve Dirençlerin Bağlanması
ders: tyt-fizik
sure: 25 dk
kaynak: "MEBİ Konu Özeti 849ac711be"
guncelleme: 2026-12-01
---
# Ohm Yasası ve Dirençlerin Bağlanması

<div class="giris" dir="rtl" lang="ar">

**الدرس ده عن إيه؟** عن العلاقة بين فرق الجهد (potansiyel farkı) والتيار (akım) والمقاومة (direnç)، وده اسمه قانون أوم (Ohm yasası)، وبعدين إزاي نوصّل كذا مقاومة مع بعض.

- هتعرف إن المقاومة صفة في السلك نفسه، ومش بتتغير لما تغيّر البطارية.
- هتتعلم توصيل التوالي (seri) والتوازي (paralel)، وتحسب المقاومة المكافئة (eşdeğer direnç).
- هتفهم الأميتر (ampermetre) والفولتميتر (voltmetre) بيتوصّلوا إزاي، ويعني إيه دايرة قصر (kısa devre).

**ليه مهم؟** تقريبًا كل سؤال كهربا في TYT بيبدأ من هنا، وأغلبه فهم وحساب بسيط.

الدرس ٢٥ دقيقة، ركّز في الجداول وهتلاقي الموضوع أسهل من ما انت فاكر.

</div>

**Bu dersin sonunda:** $V = I \cdot R$ ile bir devre elemanının akımını, gerilimini ya da direncini bulabilecek, seri ve paralel bağlı dirençlerde eşdeğer direnci, kol akımlarını ve gerilimleri hesaplayabileceksin.

> **TYT'de yeri:** Üç kalıp gelir: (1) bir $V$–$I$ ya da $I$–$V$ grafiğinden direnç okuma ve karşılaştırma, (2) seri ve paralel bağlı dirençlerde akım, gerilim ve eşdeğer direnç (çoğu zaman ampermetre ve voltmetreyle), (3) kısa devre, reosta ve "ev prizleri neden paralel bağlıdır?" gibi günlük hayat yargıları (I-II-III).

## Önce hatırla

<details><summary>Geçen dersten: Aynı maddeden yapılmış bir telin boyu 2 katına çıkarılıyor, kesit alanı değiştirilmiyor. Telin direnci nasıl değişir?</summary>
$R = \rho \cdot \frac{L}{A}$ olduğu için direnç boyla <b>doğru</b> orantılıdır: direnç <b>2 katına</b> çıkar. Bugün aynı fikri seri bağlamada göreceksin: dirençleri uç uca eklemek, teli uzatmak gibidir.
</details>

<details><summary>Geçen dersten: Bir telin direnci, uçlarına bağlanan pilin gerilimi artırılınca değişir mi?</summary>
<b>Değişmez.</b> Direnç telin kendi özelliğidir: boyu, kesit alanı, maddesi ve sıcaklığı belirler. Pil değişince değişen şey telden geçen <b>akımdır</b>. Bugün bunun bir grafikte nasıl göründüğünü öğreneceksin.
</details>

## 1. Ohm yasası

Bir öğrenci bir direnci önce 1 pile, sonra art arda bağlanmış 2, 3 ve 4 pile bağlıyor. Her seferinde direncin uçları arasındaki potansiyel farkını ve direnç üzerinden geçen akımı ölçüyor:

| Potansiyel farkı, $V$ (V) | Akım, $I$ (A) | $\frac{V}{I}$ (Ω) |
|---|---|---|
| 2 | 0,5 | 4 |
| 4 | 1 | 4 |
| 6 | 1,5 | 4 |
| 8 | 2 | 4 |

Gerilim 2 katına çıkınca akım da 2 katına çıkıyor; gerilim 3 katına çıkınca akım da 3 katına. İkisinin oranı hep aynı sayı: **4**. Bu sabit oran, iletkenin **direncidir**. Buna **Ohm yasası** denir.

$$R = \frac{V}{I} \qquad \text{ya da} \qquad V = I \cdot R$$

- $V$: iletkenin iki ucu arasındaki potansiyel farkı (gerilim), birimi **volt (V)**
- $I$: iletkenden geçen akım şiddeti, birimi **amper (A)**
- $R$: iletkenin direnci, birimi **ohm (Ω)**; $1 \ \Omega = 1 \ \text{V/A}$

**Su benzetmesi.** İki depo arasındaki su seviyesi farkı ne kadar büyükse borudan o kadar çok su akar: gerilim büyürse akım büyür. Boru ne kadar darsa su o kadar zor akar: direnç büyürse akım küçülür.

![İki doğrunun çizildiği V–I grafiği. Yatay eksen akım (0–2,5 A), dikey eksen potansiyel farkı (0–10 V). Kırmızı X doğrusu (4 Ω) dik, üzerinde tablodaki dört nokta işaretli. Mavi Y doğrusu (2 Ω) daha yatık. X üzerinde 1 A ile 2 A arasında ΔI = 1 A, ΔV = 4 V gösteren kesikli üçgen var.](gorsel/tyt-fizik/07-02-vi-grafigi.svg "V–I grafiği orijinden geçen bir doğrudur. Eğim = ΔV/ΔI = direnç: dik olan doğrunun direnci büyüktür.")

**Grafik okuma.** Dikey eksende $V$, yatay eksende $I$ varsa doğrunun eğimi doğrudan direnci verir: $\text{eğim} = \frac{\Delta V}{\Delta I} = R$. Kırmızı X doğrusunda $\frac{4 \text{ V}}{1 \text{ A}} = 4 \ \Omega$. Doğru her yerde aynı eğimde olduğu için direnç değişmiyor demektir.

| Direnç neye bağlıdır? | Neye bağlı değildir? |
|---|---|
| Telin boyuna, kesit alanına | Uçlarına uygulanan gerilime |
| Maddenin cinsine (öz direnç) | Üzerinden geçen akıma |
| Sıcaklığa | Devreye hangi yönde bağlandığına |

**Örnek 1.** Direnci 6 Ω olan bir ısıtıcı teli 12 V'luk bir üretece bağlanıyor. Telden geçen akım kaç amperdir? Gerilim 24 V yapılırsa ne olur?

**Çözüm.**

1. $I = \dfrac{V}{R} = \dfrac{12}{6} = 2 \text{ A}$.
2. Gerilim 24 V olunca direnç yine 6 Ω'dur: $I = \dfrac{24}{6} = 4 \text{ A}$. Akım 2 katına çıkar, direnç değişmez.

> **Tuzak:** "$R = \frac{V}{I}$ olduğuna göre gerilim artınca direnç artar" demek. Gerilim artınca **akım** aynı oranda artar; oran, yani direnç, sabit kalır.

> **Tuzak:** Eksenleri ters grafik ($I$ dikeyde, $V$ yatayda). Bu kez eğim $\frac{\Delta I}{\Delta V} = \frac{1}{R}$ olur: **dik olan doğrunun direnci küçüktür.**

## 2. Ampermetre ve voltmetre

Bir lambanın akımını ve gerilimini ölçmek için iki alet kullanılır. İkisinin bağlanışı birbirinin tersidir.

![Bir üreteç, ampermetre ve R direncinden oluşan devre. Ampermetre sol koldaki tel üzerinde, akımın geçtiği yola seri yerleştirilmiş. Voltmetre ise R direncinin iki ucuna, direncin üstünden geçen ayrı bir telle paralel bağlanmış.](gorsel/tyt-fizik/07-02-olcu-aletleri.svg "Ampermetre akımın yolunun üzerine (seri), voltmetre ölçeceği elemanın iki ucuna (paralel) bağlanır.")

| | Ampermetre | Voltmetre |
|---|---|---|
| Ne ölçer? | Akım ($I$) | İki nokta arasındaki potansiyel farkı ($V$) |
| Nasıl bağlanır? | Elemana **seri** | Elemana **paralel** |
| İç direnci (ideal) | Çok **küçük** (sıfır kabul edilir) | Çok **büyük** (sonsuz kabul edilir) |
| Neden? | Devrenin akımını değiştirmemek için | Üzerinden akım geçmesin diye |
| Yanlış bağlanırsa | Paralel bağlanınca bağlandığı elemanı **kısa devre** eder | Seri bağlanınca devreden **akım geçmez** |

> **Tuzak:** Voltmetre seri bağlanınca "küçük bir akım geçer" sanmak. İdeal voltmetrenin direnci sonsuz kabul edilir; seri bağlandığı koldan **akım geçmez**, lambalar yanmaz.

## 3. Kısa devre

Bir direncin iki ucunu direnci sıfır kabul edilen bir telle birleştirdiğini düşün. Akım için iki yol vardır: direncin içinden ya da dirençsiz telden. Dirençsiz yolun uçları arasındaki potansiyel farkı $V = I \cdot 0 = 0$'dır. Direncin uçları da aynı iki noktaya bağlı olduğu için onun gerilimi de sıfırdır; $I = \frac{0}{R} = 0$. Yani **akımın tamamı telden geçer**, dirençten hiç geçmez. Bu duruma **kısa devre** denir.

![R₁ ve R₂ dirençlerinin seri bağlı olduğu devre. R₂'nin iki ucu, üstünden kıvrılan dirençsiz bir telle birleştirilmiş. Kırmızı ok akımın bu telden geçtiğini gösteriyor; R₂ gri çizilmiş ve altında R₂'den akım geçmez yazıyor.](gorsel/tyt-fizik/07-02-kisa-devre.svg "R₂ kısa devre olmuştur: devre sanki yalnızca R₁'den oluşuyormuş gibi çalışır.")

Kısa devre olan direnç devreden **çıkarılmış gibi** düşünülür. Toplam direnç azalır, ana koldaki akım **artar**. Bir lambanın iki ucuna ampermetre bağlarsan da aynı şey olur: ampermetrenin direnci çok küçük olduğu için lamba kısa devre olur ve söner.

> **Tuzak:** "Kısa devrede akım sıfır olur" sanmak. Akım kısa devre olan **elemandan** geçmez; devrenin ana kolundaki akım ise **artar**.

## 4. Seri bağlama

Bayram süslemelerindeki eski tip lamba zincirlerinde lambalar tek bir tel üzerinde art arda dizilir. Biri yanınca hepsi söner, çünkü akımın gidebileceği **tek bir yol** vardır. Dirençlerin uç uca eklenmesine **seri bağlama** denir.

**Örnek 2.** 2 Ω, 4 Ω ve 6 Ω'luk dirençler seri bağlanıp 24 V'luk üretece bağlanıyor. Devrenin akımını ve her direncin gerilimini bul.

**Çözüm.**

1. Akımın tek yolu var; elektronlar üç dirence de sırayla uğrar. Toplam direnç: $R_{eş} = 2 + 4 + 6 = 12 \ \Omega$.
2. $I = \dfrac{V}{R_{eş}} = \dfrac{24}{12} = 2 \text{ A}$. Bu akım **her dirençten** geçer.
3. Gerilimler: $V_1 = 2 \cdot 2 = 4$ V, $V_2 = 2 \cdot 4 = 8$ V, $V_3 = 2 \cdot 6 = 12$ V.
4. Kontrol: $4 + 8 + 12 = 24$ V, üretecin gerilimine eşit.

![Üst kolda R₁ = 2 Ω, R₂ = 4 Ω, R₃ = 6 Ω seri bağlı; alt kolda 24 V'luk üreteç. Her direncin altında yeşil gerilim değeri: 4 V, 8 V, 12 V. Sol kolda yukarı doğru kırmızı ok ve I = 2 A yazısı.](gorsel/tyt-fizik/07-02-seri.svg "Seri bağlamada akım her dirençte aynıdır; gerilim dirençlerle doğru orantılı paylaşılır.")

**Kurallar (seri):**

$$I_1 = I_2 = I_3 = I \qquad V = V_1 + V_2 + V_3 \qquad R_{eş} = R_1 + R_2 + R_3$$

- **Eşdeğer direnç** ($R_{eş}$): bütün dirençlerin yerine konabilecek, devreye aynı etkiyi yapan tek direnç.
- Akım aynı olduğu için $V = I \cdot R$'den **büyük dirençli elemanın gerilimi büyüktür**.
- Seri bağlamak teli uzatmak gibidir: eşdeğer direnç, **en büyük dirençten de büyüktür**.

**Reosta.** Direnci bir sürgüyle ayarlanabilen dirence **reosta** denir. Sürgü, akımın geçtiği telin boyunu değiştirir. Devredeki tel uzarsa direnç artar ve akım azalır; kısalırsa direnç azalır ve akım artar. Laboratuvarda bir lambanın ışığını ya da küçük bir motorun hızını ayarlamak için reosta lambaya ya da motora seri bağlanır.

> **Tuzak:** "Akım ilk dirençte harcanır, sonrakilere daha az ulaşır" sanmak. Seri devrede akım **her noktada aynıdır**; azalan şey akım değil, her dirençte düşen **gerilimdir**.

## 5. Paralel bağlama

Evindeki prizler birbirine paralel bağlıdır. Buzdolabı çalışırken çamaşır makinesini fişe takarsan buzdolabı etkilenmez; her cihaz şebekenin **aynı gerilimini** alır ve biri bozulunca diğerleri çalışmaya devam eder. Dirençlerin birer uçlarının bir noktada, diğer uçlarının başka bir noktada birleştirilmesine **paralel bağlama** denir.

**Örnek 3.** 3 Ω ve 6 Ω'luk dirençler paralel bağlanıp 12 V'luk üretece bağlanıyor. Kol akımlarını, ana kol akımını ve eşdeğer direnci bul.

**Çözüm.**

1. İki direncin uçları aynı iki noktaya bağlı: ikisinin gerilimi de **12 V**.
2. Kol akımları: $I_1 = \dfrac{12}{3} = 4$ A, $I_2 = \dfrac{12}{6} = 2$ A.
3. Ana kol akımı kollara ayrılır, sonra yeniden birleşir: $I = 4 + 2 = 6$ A.
4. Eşdeğer direnç: $R_{eş} = \dfrac{V}{I} = \dfrac{12}{6} = 2 \ \Omega$.

![İki kollu paralel devre. Üst kolda R₁ = 3 Ω, alt kolda R₂ = 6 Ω; ikisinin altında yeşil 12 V yazıyor. Üst kol tel üzerinde I₁ = 4 A, orta kol üzerinde I₂ = 2 A, üretecin çıktığı ana kolda I = 6 A yazan kırmızı oklar var. En altta 12 V'luk üreteç.](gorsel/tyt-fizik/07-02-paralel.svg "Paralel kollarda gerilim aynıdır; akım dirençle ters orantılı paylaşılır ve küçük dirençten çok akım geçer.")

**Kurallar (paralel):**

$$V_1 = V_2 = V \qquad I = I_1 + I_2 \qquad \frac{1}{R_{eş}} = \frac{1}{R_1} + \frac{1}{R_2} + \dots$$

Örnek 3'te formülle kontrol: $\frac{1}{R_{eş}} = \frac{1}{3} + \frac{1}{6} = \frac{3}{6} = \frac{1}{2}$, yani $R_{eş} = 2 \ \Omega$.

Kısa yollar:

- **İki direnç için:** $R_{eş} = \dfrac{R_1 \cdot R_2}{R_1 + R_2}$ (çarpım bölü toplam). $\frac{3 \cdot 6}{3 + 6} = 2 \ \Omega$.
- **$n$ tane özdeş $R$ direnci için:** $R_{eş} = \dfrac{R}{n}$. Üç tane 12 Ω'luk direnç: $4 \ \Omega$.
- Paralel bağlamak teli kalınlaştırmak gibidir (akıma yeni yollar açılır): eşdeğer direnç **en küçük dirençten de küçüktür**.

Prize yeni bir cihaz takmak devreye yeni bir paralel kol eklemektir. Eşdeğer direnç **azalır**, ana koldan (prizin kablosundan) çekilen akım **artar**. Çok fazla cihaz takılırsa akım güvenli sınırı aşar; sigortanın atması bu yüzdendir.

> **Tuzak:** $\frac{1}{R_{eş}}$'i bulduktan sonra **ters çevirmeyi** unutmak. $\frac{1}{3} + \frac{1}{6} = \frac{1}{2}$ çıkınca cevap $\frac{1}{2} \ \Omega$ değil, $2 \ \Omega$'dur.

## 6. Seri mi, paralel mi?

| | Seri bağlama | Paralel bağlama |
|---|---|---|
| Akımın yolu | Tek yol | Her direnç için ayrı kol |
| Akım | Her dirençte **aynı** | Kollara **paylaşılır**; küçük dirençten çok akım |
| Gerilim | Dirençlere **paylaşılır**; büyük dirençte büyük gerilim | Her kolda **aynı** |
| Eşdeğer direnç | Toplam: en büyük dirençten büyük | En küçük dirençten küçük |
| Direnç eklenirse | $R_{eş}$ artar, akım azalır | $R_{eş}$ azalır, ana kol akımı artar |
| Bir eleman bozulursa | Hepsi durur | Diğerleri çalışmaya devam eder |
| Günlük örnek | Eski tip süs lambaları, reosta ile lamba | Evdeki prizler ve lambalar |

**Seri mi paralel mi nasıl anlaşılır?** İki direnç arasında başka bir kola ayrılma (düğüm noktası) yoksa ve akım birinden çıkıp doğrudan ötekine giriyorsa **seridir**. İki direncin **iki ucu da** aynı iki noktaya bağlıysa **paraleldir**.

## ÖSYM tuzakları

> **Direnci gerilime ya da akıma bağlamak.** $R = \frac{V}{I}$ bir ölçme yoludur; direnci telin boyu, kesiti, maddesi ve sıcaklığı belirler.

> **$I$–$V$ grafiğinde eğimi direnç sanmak.** Akım dikey eksendeyse eğim $\frac{1}{R}$'dir; dik doğrunun direnci küçüktür.

> **Seri devrede akımın azaldığını sanmak.** Akım her dirençte aynıdır; büyük dirençte büyük olan **gerilimdir**.

> **Paralel kollarda büyük dirençten çok akım geçer sanmak.** Gerilimler eşit olduğu için akım dirençle **ters** orantılıdır.

> **Paralel eşdeğer dirençte ters çevirmeyi unutmak.** Sonuç her zaman en küçük dirençten küçük çıkmalıdır; çıkmıyorsa hesabı kontrol et.

> **Kısa devrede ana kol akımı azalır sanmak.** Kısa devre olan elemandan akım geçmez, toplam direnç azalır ve ana kol akımı **artar**.

## Kendini dene

### Soru 1
Direnci 6 Ω olan bir el feneri ampulü 3 V'luk pile bağlanıyor.

Ampulden geçen akım kaç amperdir?

A) 0,5
B) 2
C) 3
D) 9
E) 18

**Cevap:** A
**Çözüm:** $I = \frac{V}{R} = \frac{3}{6} = 0{,}5$ A. $2$, direnci gerilime bölmektir ($\frac{6}{3}$). $18$, $V$ ile $R$'yi çarpmaktır. $3$ ve $9$ ise fark ve toplamdır; Ohm yasasında böyle bir işlem yoktur.

### Soru 2
Dirençleri $R_1$ ve $R_2$ olan iki direnç paralel bağlanıp bir üretece bağlanıyor. $R_1 > R_2$'dir.

I. İki direncin uçları arasındaki potansiyel farkı eşittir.
II. $R_1$ direncinden geçen akım, $R_2$'den geçen akımdan büyüktür.
III. Eşdeğer direnç $R_2$'den küçüktür.

yargılarından hangileri doğrudur?

A) Yalnız I
B) Yalnız II
C) I ve II
D) I ve III
E) II ve III

**Cevap:** D
**Çözüm:** Paralel dirençlerin uçları aynı iki noktaya bağlıdır; gerilimleri eşittir (I doğru). Gerilim eşitken $I = \frac{V}{R}$ olduğu için büyük dirençten **küçük** akım geçer (II yanlış). Paralel bağlamada eşdeğer direnç en küçük dirençten de küçüktür (III doğru). II'yi içeren seçenekler akımı dirençle doğru orantılı sanmaktan gelir.

### Soru 3
Her birinin direnci 12 Ω olan üç özdeş direnç birbirine paralel bağlanıyor.

Eşdeğer direnç kaç Ω'dur?

A) 0,25
B) 4
C) 6
D) 12
E) 36

**Cevap:** B
**Çözüm:** $n$ özdeş direnç paralel bağlanınca $R_{eş} = \frac{R}{n} = \frac{12}{3} = 4$ Ω. Formülle: $\frac{1}{R_{eş}} = \frac{3}{12} = \frac{1}{4}$, ters çevrilince $4$ Ω. $0{,}25$ ters çevirmeyi unutmaktır. $36$ seri bağlamanın sonucudur. $12$ paralel bağlamanın direnci değiştirmediğini sanmak, $6$ ise iki direnç varmış gibi hesaplamaktır.

## Özet kartı

- **Ohm yasası:** $V = I \cdot R$. Direnç sabitse akım gerilimle doğru orantılıdır; direnç gerilime ve akıma bağlı değildir.
- $V$–$I$ grafiğinin eğimi $R$'dir; $I$–$V$ grafiğinin eğimi $\frac{1}{R}$'dir.
- **Ampermetre** seri bağlanır, iç direnci çok küçüktür; **voltmetre** paralel bağlanır, iç direnci çok büyüktür.
- **Kısa devre:** iki ucu dirençsiz telle birleşen elemandan akım geçmez; ana kol akımı artar.
- **Seri:** akım aynı, gerilimler toplanır, $R_{eş} = R_1 + R_2 + \dots$
- **Paralel:** gerilim aynı, akımlar toplanır, $\frac{1}{R_{eş}} = \frac{1}{R_1} + \frac{1}{R_2} + \dots$; iki direnç için çarpım bölü toplam, $n$ özdeş için $\frac{R}{n}$.

## Sonraki adım

Alıştırmaya geç (aşağıdaki düğme). 12 soruda Ohm yasasını, grafik okumayı, seri ve paralel devrelerde akım ve gerilimi, kısa devreyi, reostayı ve ölçü aletlerini çalışacaksın. Bir sonraki derste devreye enerji veren **üreteçleri** ve pillerin seri ve paralel bağlanmasını göreceksin.
