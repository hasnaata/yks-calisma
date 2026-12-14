---
baslik: Elektrik Enerjisi, Elektriksel Güç ve Lamba Parlaklıkları
ders: tyt-fizik
sure: 25 dk
kaynak: "MEBİ Konu Özeti 129f0d7902"
guncelleme: 2026-12-13
---
# Elektrik Enerjisi, Elektriksel Güç ve Lamba Parlaklıkları

<div class="giris" dir="rtl" lang="ar">

**الدرس ده عن إيه؟** عن الطاقة الكهربية (elektrik enerjisi) اللي الأجهزة بتصرفها، والقدرة الكهربية (elektriksel güç) يعني الجهاز بيصرف قد إيه في الثانية.

- هتعرف تحسب الطاقة والقدرة لأي مقاومة أو لمبة، وتفهم وحدة الكيلووات ساعة (kWh) اللي مكتوبة على فاتورة الكهربا.
- هتتعلم إزاي تقارن نور اللمبات (lamba parlaklığı) في التوصيل على التوالي (seri) وعلى التوازي (paralel).
- هتعرف الفيوز (sigorta) والأرضي (topraklama) بيحمونا إزاي من الكهربا.

**ليه مهم؟** سؤال "أنهي لمبة أنور؟" من أكتر أسئلة الكهربا في TYT، وحله محتاج فهم أكتر من حسابات.

الدرس ٢٥ دقيقة، ولو مسكت قاعدة واحدة بس هتحل معظم الأسئلة.

</div>

**Bu dersin sonunda:** bir dirençte harcanan enerjiyi ve gücü hesaplayabilecek, kWh cinsinden fatura hesabı yapabilecek ve seri ya da paralel bağlı lambaların parlaklıklarını karşılaştırabileceksin.

> **TYT'de yeri:** Üç kalıp gelir: (1) özdeş ya da farklı dirençli lambalarla kurulmuş bir devrede parlaklık sıralaması, (2) bir anahtar kapatılınca ya da lamba çıkarılınca parlaklıkların nasıl değiştiği, (3) güç, kWh ve elektrik güvenliği (sigorta, topraklama) üzerine I-II-III yargıları.

## Önce hatırla

<details><summary>Geçen dersten: Emk'sı 6 V olan ideal bir pil, devreden geçen 5 C yüke kaç joule enerji verir?</summary>
Emk, her 1 C yüke verilen enerjidir: $W = \varepsilon \cdot q = 6 \cdot 5 = 30$ J. Bugün bu enerjinin <b>lambada ve dirençte</b> nereye gittiğini göreceksin: $E = q \cdot V$.
</details>

<details><summary>Geçen dersten: Bir lambaya özdeş iki ideal pil önce seri, sonra paralel bağlanıyor. Hangisinde lamba daha parlak yanar?</summary>
Seride eşdeğer emk $2\varepsilon$, paralelde $\varepsilon$ olur. Seride lambanın akımı iki katıdır, lamba daha parlak yanar. Bugün "daha parlak" sözünü <b>güç</b> ile sayıya dökeceksin.
</details>

## 1. Elektrik enerjisi: yük gerilimden geçince ne olur?

Bir su ısıtıcısını prize takıp düğmesine bastığında su birkaç dakikada kaynar. Isı nereden geldi? Prizdeki potansiyel farkı, telin içindeki yükleri hareket ettirir. Yükler ısıtıcının direncinden geçerken enerjilerini bırakır; bu enerji **ısıya** dönüşür.

Geçen dersten biliyorsun: 1 volt, 1 C yüke 1 J enerji demektir. Öyleyse $V$ gerilimli bir dirençten $q$ yükü geçerse dirençte harcanan enerji:

$$E = q \cdot V$$

**Örnek 1.** Bir ısıtıcının uçları arasındaki gerilim 220 V, üzerinden geçen akım 5 A'dir. Isıtıcı 1 dakikada kaç joule enerji harcar?

**Çözüm.**

1. 1 dakikada geçen yük: $q = I \cdot t = 5 \cdot 60 = 300$ C.
2. Harcanan enerji: $E = q \cdot V = 300 \cdot 220 = 66\,000$ J.

İki adımı birleştirirsen $q = I \cdot t$ yerine yazılır; Ohm yasasıyla ($V = I \cdot R$) iki biçim daha çıkar:

$$E = V \cdot I \cdot t = I^2 \cdot R \cdot t = \frac{V^2}{R} \cdot t$$

- $E$: harcanan elektrik enerjisi, birimi **joule (J)**
- $V$: direncin uçları arasındaki potansiyel farkı, **volt (V)**
- $I$: dirençten geçen akım, **amper (A)**
- $R$: direnç, **ohm (Ω)**; $t$: süre, **saniye (s)**

Harcanan bu enerji kaybolmaz; araca göre ısıya, ışığa, sese ya da hareket (kinetik) enerjisine dönüşür.

| Elektrikli araç | Elektrik enerjisi neye dönüşür? |
|---|---|
| Elektrikli fırın, ütü, su ısıtıcısı | Isı |
| Çamaşır makinesi, elektrikli süpürge | Kinetik + ısı |
| Klima | Isı + kinetik (fan) |
| Televizyon | Işık + ses + ısı |
| Lamba | Işık + ısı |

> **Tuzak:** Süreyi dakika ya da saat olarak bırakmak. $E = V \cdot I \cdot t$ formülünde joule bulmak için süre **saniye** olmalıdır.

## 2. Elektriksel güç: ne kadar hızlı harcanıyor?

Mutfakta iki su ısıtıcısı var. Biri 1 litre suyu 2 dakikada, öbürü 4 dakikada kaynatıyor. İkisi de suya aynı ısıyı verdi; ama ilki bu enerjiyi **iki kat hızlı** harcadı. Birim zamanda harcanan enerjiye **elektriksel güç** denir.

$$P = \frac{E}{t} = V \cdot I = I^2 \cdot R = \frac{V^2}{R}$$

- $P$: güç, birimi **watt (W)**; $1 \text{ W} = 1 \text{ J/s}$, $1 \text{ kW} = 1000 \text{ W}$

**Örnek 2.** Direnci 6 Ω olan bir lambanın uçlarına 12 V uygulanıyor. Lambanın gücü kaç watt'tır? Gerilim 24 V'a çıkarılırsa güç ne olur (direnç sabit)?

**Çözüm.**

1. $P = \dfrac{V^2}{R} = \dfrac{12^2}{6} = \dfrac{144}{6} = 24$ W. (Kontrol: $I = \frac{12}{6} = 2$ A, $P = V \cdot I = 12 \cdot 2 = 24$ W.)
2. Gerilim 2 katına çıkınca akım da 2 katına çıkar; güç $V \cdot I$ olduğu için **4 katına** çıkar: $P = \dfrac{24^2}{6} = 96$ W.

Dört formülün hepsi aynı gücü verir; soruda hangi büyüklük **sabit** ya da **verilmiş** ise ona uyan formülü seç.

| Durum | Kullanılacak formül | Neden? |
|---|---|---|
| Akım ve gerilim verilmiş | $P = V \cdot I$ | Doğrudan çarp |
| Seri bağlı elemanlar (akım ortak) | $P = I^2 \cdot R$ | $I$ aynı, yalnız $R$ değişir |
| Paralel bağlı elemanlar (gerilim ortak) | $P = \dfrac{V^2}{R}$ | $V$ aynı, yalnız $R$ değişir |

**Güç ile enerjiyi karıştırma.** İkisi farklı büyüklüklerdir; ısı ile sıcaklık gibi.

| | Güç ($P$) | Enerji ($E$) |
|---|---|---|
| Ne anlatır? | Birim zamanda ne kadar enerji harcandığını | Toplam ne kadar enerji harcandığını |
| Birimi | W, kW | J, kWh |
| Süreye bağlı mı? | Hayır | Evet, $E = P \cdot t$ |
| Örnek | "Ütü 2 kW'tır" | "Ütü yarım saatte 1 kWh harcadı" |

> **Tuzak:** "Direnci sabit bir lambanın gerilimi 2 katına çıkarsa gücü de 2 katına çıkar" demek. $P = \frac{V^2}{R}$ olduğu için güç **4 katına** çıkar.

## 3. Kilowatt saat ve elektrik faturası

Elektrik faturasında "joule" değil **kWh** yazar. 1 kWh, gücü 1 kW olan bir aracın 1 saatte harcadığı enerjidir. Güç kW, süre saat (h) cinsinden alınınca enerji doğrudan kWh çıkar:

$$E\,(\text{kWh}) = P\,(\text{kW}) \cdot t\,(\text{h}) \qquad 1 \text{ kWh} = 1000 \text{ W} \cdot 3600 \text{ s} = 3{,}6 \cdot 10^6 \text{ J}$$

**Örnek 3.** Gücü 2 kW olan bir ütü günde 30 dakika çalışıyor. Elektriğin 1 kWh'i 3 TL ise ütünün 30 günlük maliyeti kaç TL olur?

**Çözüm.**

1. Günlük enerji: $E = 2 \text{ kW} \cdot 0{,}5 \text{ h} = 1$ kWh.
2. 30 günde $30$ kWh; maliyet $30 \cdot 3 = 90$ TL.

![Yatay çubuk grafik: günlük tüketilen enerji kWh cinsinden. Klima 1,2 kW çarpı 5 saat eşittir 6 kWh; buzdolabı 0,2 kW çarpı 24 saat eşittir 4,8 kWh; ütü 2 kW çarpı 0,5 saat eşittir 1 kWh; saç kurutma makinesi 1,8 kW çarpı 0,25 saat eşittir 0,45 kWh; televizyon 0,1 kW çarpı 4 saat eşittir 0,4 kWh. Ütü ve saç kurutma makinesi çubukları sarı, diğerleri mavi.](gorsel/tyt-fizik/07-04-tuketim.svg "Sarı çubuklar gücü en büyük iki araç. Gücü küçük buzdolabı, gün boyu çalıştığı için ütüden çok daha fazla enerji harcar.")

Faturayı belirleyen yalnızca güç değil, **güç ile sürenin çarpımıdır**. Gücü 0,2 kW olan buzdolabı, gücü 2 kW olan ütüden daha çok enerji harcar; çünkü 24 saat çalışır.

> **Tuzak:** kWh'i bir güç birimi sanmak. kW güç birimidir, **kWh enerji birimidir**.

## 4. Lamba parlaklığı neye bağlıdır?

Bir lamba ne kadar parlak yanar? Lambanın her saniye ışığa ve ısıya dönüştürdüğü enerji kadar, yani **gücü** kadar. **Parlaklık, lambanın gücüyle doğru orantılıdır.**

| Lambanın parlaklığı neye bağlıdır? | Neye bağlı değildir? |
|---|---|
| Lambanın gücüne ($P = V \cdot I$) | Lambanın devredeki yerine (üretece yakın ya da uzak olmasına) |
| Üzerinden geçen akıma ve uçlarındaki gerilime | Akımın lambaya hangi yönden girdiğine |
| Direncine (bağlanma biçimiyle birlikte) | Lambanın tek başına "büyük" görünmesine |

### Özdeş lambalar

Lambalar özdeşse dirençleri eşittir. Öyleyse güçlerini karşılaştırmak için yalnızca **akımlarına** ($P = I^2 R$) ya da **gerilimlerine** ($P = \frac{V^2}{R}$) bakmak yeter.

**Örnek 4.** Özdeş K, L, M lambaları ve iç direnci önemsiz bir üreteçle aşağıdaki devre kuruluyor. Lambaların parlaklıklarını sırala. M'nin gücü K'nınkinin kaç katıdır?

![Altta V gerilimli üreteç. Üst kolda K ve L lambaları seri bağlı, altlarında mavi V/2 yazıyor. Orta kolda tek başına M lambası var, altında mavi V yazıyor. Kollar sol ve sağdaki düğüm noktalarında birleşiyor.](gorsel/tyt-fizik/07-04-ornek.svg "İki kol da üretecin uçlarına bağlı. Üst kolda gerilim iki lambaya bölünüyor, M ise gerilimin tamamını alıyor.")

**Çözüm.**

1. İki kol da üretecin iki ucuna bağlı, yani üreteçle paraleldir: her kolun gerilimi $V$'dir.
2. M kolunda tek lamba var: $V_M = V$.
3. Üst kolda özdeş K ve L seri bağlı; gerilimi eşit paylaşırlar: $V_K = V_L = \frac{V}{2}$.
4. Dirençler eşit olduğu için güç gerilimin karesiyle orantılıdır: $\dfrac{P_M}{P_K} = \dfrac{V^2}{(V/2)^2} = 4$.
5. Sıralama: $M > K = L$.

### Farklı dirençli lambalar

Dirençler farklıysa "büyük direnç parlaktır" ya da "küçük direnç parlaktır" diye tek bir kural **yoktur**. Önce bağlanma biçimine bak:

![Solda seri devre: X lambası R, Y lambası 2R; Y lambasının etrafında sarı ışık çizgileri var, başlık Seri: akım aynı, altta Büyük direnç parlak. Sağda paralel devre: X lambası R üst kolda ve ışıldıyor, Y lambası 2R alt kolda; başlık Paralel: gerilim aynı, altta Küçük direnç parlak.](gorsel/tyt-fizik/07-04-seri-paralel.svg "Aynı iki lamba: seride 2R olan, paralelde R olan daha parlak yanar.")

- **Seri bağlı lambalarda** akım ortaktır. $P = I^2 R$ olduğu için **direnci büyük olan** daha parlak yanar.
- **Paralel bağlı lambalarda** gerilim ortaktır. $P = \frac{V^2}{R}$ olduğu için **direnci küçük olan** daha parlak yanar.

**Örnek 5.** Evdeki prizde (220 V) gücü 100 W ve 40 W olan iki lamba var. Hangisinin direnci büyüktür?

**Çözüm.** Etiketteki güç, lambanın 220 V'ta çalışırkenki gücüdür. $R = \dfrac{V^2}{P}$: aynı gerilimde **gücü küçük olanın direnci büyüktür**. $R_{40} = \frac{220^2}{40} = 1210$ Ω, $R_{100} = \frac{220^2}{100} = 484$ Ω. İkisi seri bağlanırsa akım ortak olur ve bu kez **40 W'lık lamba** daha parlak yanar.

![Karar şeması: Hangi lamba daha parlak? Lambalar özdeş mi? Evet ise akımı ya da gerilimi büyük olan. Hayır ise nasıl bağlı? Seri ise akım aynı, büyük direnç parlak. Paralel ise gerilim aynı, küçük direnç parlak.](gorsel/tyt-fizik/07-04-karar.svg "Parlaklık sorusunda ilk iş: lambalar özdeş mi, değilse seri mi paralel mi?")

### Devre değişince parlaklık

Bir anahtar kapatılınca ya da lamba sökülünce şu sırayı izle:

1. Yeni eşdeğer direnci bul; ana kol akımı artıyor mu, azalıyor mu?
2. Ana koldaki lambanın akımı ana kol akımıyla aynı yönde değişir.
3. Kalan gerilim paralel kollara düşer; kol gerilimi değişirse o koldaki lambalar da değişir.
4. **Üretecin uçlarına doğrudan bağlı** bir kolun gerilimi her zaman $V$'dir; o koldaki lambalar değişmez (üreteç idealse).

> **Tuzak:** "Bir lambaya paralel yeni bir lamba eklenince eski lambanın parlaklığı değişmez" demek. Bu yalnızca lambalar doğrudan üretecin uçlarına bağlıysa doğrudur. Önlerinde seri bir lamba varsa eşdeğer direnç azalır, seri lambanın gerilimi artar, paralel kolların gerilimi **azalır**.

## 5. Elektriğin tehlikeleri ve korunma

Elektrik enerjisi işe yarar ama kontrolsüz akım iki büyük tehlike doğurur:

- **Elektrik çarpması:** Akım taşıyan bir iletkene dokunulunca akım vücut üzerinden toprağa geçer. Zararın büyüklüğü vücuttan geçen **akıma** ve temas edilen **gerilime** bağlıdır.
- **Yangın:** Akım geçen kablo ısınır ($E = I^2 R t$). Aynı prize çok sayıda yüksek güçlü cihaz takmak hattan geçen akımı artırır, kablo aşırı ısınır. **Kısa devrede** direnç çok küçülür, akım çok büyür; kıvılcım (ark) yangın çıkarabilir.

| Önlem | Ne işe yarar? |
|---|---|
| **Sigorta** | Akım belli bir değeri aşınca (aşırı yüklenme, kısa devre) devreyi **keser**; cihazları ve tesisatı korur. |
| **Topraklama hattı** | Cihazın metal gövdesine kaçan akımı insan yerine **toprağa** iletir; çarpılma riskini azaltır. |

> **Tuzak:** Sigorta ile topraklamayı karıştırmak. Sigorta **akımı keser**; topraklama akımı **toprağa yönlendirir**.

## ÖSYM tuzakları

> **Gerilim 2 katına çıkınca güç 2 katına çıkar sanmak.** Direnç sabitse $P = \frac{V^2}{R}$: güç **4 katına** çıkar. Akım 2 katına çıkınca da güç 4 katına çıkar ($P = I^2 R$).

> **"Büyük direnç her zaman parlaktır" demek.** Yalnızca seri bağlı lambalarda doğrudur. Paralel bağlı lambalarda küçük direnç parlaktır.

> **Etiket gücünü her durumda geçerli sanmak.** "100 W" yazısı lambanın kendi geriliminde (örneğin 220 V) çalışırkenki gücüdür. Seri bağlanınca 40 W'lık lamba 100 W'lıktan daha parlak yanabilir.

> **kW ile kWh'i karıştırmak.** kW güç, kWh enerjidir. Fatura enerjiye (güç × süre) göre ödenir.

> **Paralel kol eklemenin etkisini unutmak.** Ana kolda seri bir lamba varsa paralel lamba eklemek seri lambayı parlatır, paralel koldakileri söndürmeye yaklaştırır.

## Kendini dene

### Soru 1
12 V'luk bir gerilime bağlanan bir lambadan 0,5 A akım geçiyor.

Lamba 10 dakikada kaç joule elektrik enerjisi harcar?

A) 60
B) 360
C) 3600
D) 7200
E) 216000

**Cevap:** C
**Çözüm:** Güç $P = V \cdot I = 12 \cdot 0{,}5 = 6$ W. Süre saniyeye çevrilir: $10 \text{ dk} = 600$ s. $E = P \cdot t = 6 \cdot 600 = 3600$ J. $60$ süreyi dakika olarak bırakmaktır ($6 \cdot 10$). $360$ yalnızca 1 dakikalık enerjidir. $7200$ akımı unutup gerilimi süreyle çarpmaktır ($12 \cdot 600$). $216000$ süreyi bir kez daha 60 ile çarpmaktır.

### Soru 2
İç direnci önemsiz bir üretecin uçlarına doğrudan paralel bağlı özdeş X ve Y lambaları yanmaktadır. Bir süre sonra X lambasının teli koparak sönüyor.

X lambası söndükten sonra,

I. Y lambasının parlaklığı değişmez.
II. Üreteçten çekilen ana kol akımı yarıya iner.
III. Y lambasının uçları arasındaki gerilim iki katına çıkar.

yargılarından hangileri doğrudur?

A) Yalnız I
B) Yalnız II
C) I ve II
D) II ve III
E) I, II ve III

**Cevap:** C
**Çözüm:** Y lambası üretecin uçlarına doğrudan bağlı olduğu için uçlarındaki gerilim her iki durumda da üretecin gerilimine ($V$) eşittir; bu nedenle Y'nin parlaklığı değişmez (I doğru) ve gerilimi iki katına çıkmaz (III yanlış). Başlangıçta iki özdeş koldan toplam $\frac{2V}{R}$ akım çekilirken, X söndüğünde yalnızca Y kolundan $\frac{V}{R}$ akım çekilir; ana kol akımı yarıya iner (II doğru). III'ü seçenler, X sönünce tüm gerilimin Y'ye aktarıldığını sanır.

### Soru 3
Gücü 1,5 kW olan bir klima, 30 gün boyunca her gün 4 saat çalıştırılıyor.

Klimanın bu sürede harcadığı elektrik enerjisi kaç kWh'tir?

A) 6
B) 45
C) 120
D) 180
E) 180000

**Cevap:** D
**Çözüm:** $E = P \cdot t = 1{,}5 \text{ kW} \cdot (4 \cdot 30) \text{ h} = 1{,}5 \cdot 120 = 180$ kWh. $6$ yalnızca bir günlük enerjidir. $45$ günlük süreyi unutmaktır ($1{,}5 \cdot 30$), $120$ gücü unutmaktır (yalnızca toplam saat). $180000$ gücü watt olarak alıp sonucu Wh cinsinden bırakmaktır.

## Özet kartı

- **Elektrik enerjisi:** $E = q \cdot V = V \cdot I \cdot t = I^2 R t = \frac{V^2}{R} t$ (J); ısıya, ışığa, sese, harekete dönüşür.
- **Güç:** $P = \frac{E}{t} = V \cdot I = I^2 R = \frac{V^2}{R}$ (W). Direnç sabitken gerilim ya da akım 2 katına çıkarsa güç 4 katına çıkar.
- **kWh:** $E = P\,(\text{kW}) \cdot t\,(\text{h})$; $1 \text{ kWh} = 3{,}6 \cdot 10^6$ J. Fatura enerjiye göre ödenir.
- **Parlaklık = güç.** Özdeş lambalarda akımı ya da gerilimi büyük olan parlaktır.
- **Seride** büyük direnç, **paralelde** küçük direnç parlaktır. Aynı gerilimde gücü küçük lambanın direnci büyüktür.
- **Sigorta** aşırı akımda devreyi keser; **topraklama** kaçak akımı toprağa iletir.

## Sonraki adım

Alıştırmaya geç (aşağıdaki düğme). 12 soruda güç ve enerji hesabını, kWh ile maliyeti, özdeş lambalarda parlaklık sıralamasını, anahtar kapatılınca parlaklık değişimini ve etiketli lambaların seri-paralel davranışını çalışacaksın. Bir sonraki derste elektrikten **mıknatıslara** geçeceksin: mıknatısların kutuplarını ve çevrelerinde oluşan manyetik alanı göreceksin.
