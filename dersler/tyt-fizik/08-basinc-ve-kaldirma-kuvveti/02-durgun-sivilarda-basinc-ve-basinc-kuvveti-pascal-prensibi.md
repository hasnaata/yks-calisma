---
baslik: Durgun Sıvılarda Basınç ve Basınç Kuvveti, Pascal Prensibi
ders: tyt-fizik
sure: 25 dk
kaynak: "MEBİ Konu Özeti 665930e772"
guncelleme: 2026-12-13
---
# Durgun Sıvılarda Basınç ve Basınç Kuvveti, Pascal Prensibi

<div class="giris" dir="rtl" lang="ar">

**الدرس ده عن إيه؟** عن الضغط اللي بيعمله السائل الساكن، اسمه ضغط السائل (sıvı basıncı)، وعن قوة الضغط (basınç kuvveti) اللي بيعملها على قاع الإناء وجوانبه.

- هتعرف ليه الضغط بيزيد كل ما تنزل لتحت في المية، وإنه مالوش دعوة بشكل الإناء ولا بكمية السائل.
- هتتعلم مبدأ باسكال (Pascal prensibi)، وإزاي المكبس المائي (su cenderesi) بيرفع عربية كاملة بقوة صغيرة.
- هتعرف تحل أسئلة الأواني المستطرقة (bileşik kaplar) حتى لو فيها أكتر من سائل.

**ليه مهم؟** أسئلة الضغط في TYT بتختبر الفهم أكتر من الحساب، وأشهر غلطة إن الطالب يفتكر إن الإناء الأكبر ضغطه أكبر.

الدرس ٢٥ دقيقة، وفكرة واحدة بس، وهي العمق، هتفتحلك معظم الأسئلة.

</div>

**Bu dersin sonunda:** durgun bir sıvının herhangi bir noktadaki basıncını ve bir yüzeye uyguladığı basınç kuvvetini hesaplayabilecek, su cenderesi ve bileşik kap sorularını basınç eşitliğiyle çözebileceksin.

> **TYT'de yeri:** Dört kalıp gelir: (1) bir kaptaki noktaların basınçlarını sıralama (kabın şekli tuzak olarak verilir), (2) sabit debili muslukla dolan kapta basınç–zaman grafiği, (3) su cenderesi ya da hidrolik sistemle ilgili I-II-III yargıları, (4) U borusunda birbirine karışmayan sıvılarla özkütle karşılaştırması.

## Önce hatırla

<details><summary>Geçen dersten: Ağırlığı 600 N olan bir kişi iki ayağı üzerinde dururken tek ayağının üzerine geçiyor. Yere uyguladığı basınç kuvveti ve basınç nasıl değişir?</summary>
Basınç kuvveti ağırlığa eşittir, <b>değişmez</b> (600 N). Temas alanı yarıya indiği için basınç ($P = \frac{F}{S}$) <b>2 katına</b> çıkar. Bugün aynı ayrımı sıvılarda yapacaksın: basınç başka, basınç kuvveti başka.
</details>

<details><summary>Geçen dersten: Aynı maddeden yapılmış, kenarları yere dik düzgün prizmaların yere yaptığı basınç neye bağlıdır?</summary>
$P = \frac{G}{S} = \frac{d \cdot V \cdot g}{S} = h \cdot d \cdot g$ olduğu için yalnızca <b>yüksekliğe</b> ve <b>özkütleye</b> bağlıdır, taban alanına bağlı değildir. Bugün sıvılarda da tam olarak aynı bağıntıyı göreceksin.
</details>

## 1. Sıvı basıncı derinlikle artar

Havuza daldığında kulaklarında bir baskı hissedersin; ne kadar derine inersen baskı o kadar artar. Bunun nedeni, üstündeki su sütununun **ağırlığıdır**. Derine indikçe üstünde kalan su artar, basınç da artar.

Bir sıvının içinde, açık yüzeyden $h$ derinlikteki bir noktada sıvının oluşturduğu basınç:

$$P = h \cdot d \cdot g$$

- $P$: sıvı basıncı, birimi **pascal (Pa)**; $1 \text{ Pa} = 1 \text{ N/m}^2$
- $h$: noktanın sıvının **açık yüzeyinden** derinliği, **metre (m)**
- $d$: sıvının özkütlesi, **kg/m³** (su için $1000$ kg/m³)
- $g$: yer çekimi ivmesi, **m/s²** (soruda genellikle $10$ alınır)

Bu, geçen dersteki düzgün prizmanın bağıntısının aynısıdır: sıvıyı, tabanı o noktada olan dik bir sıvı sütunu gibi düşünebilirsin.

**Örnek 1.** 1 m derinliğinde su dolu bir tankta K, L ve M noktaları sırasıyla 0,2 m, 0,5 m ve 0,8 m derinliktedir ($g = 10$ m/s²). Noktalardaki su basınçlarını bul.

**Çözüm.**

1. $P_K = 0{,}2 \cdot 1000 \cdot 10 = 2000$ Pa
2. $P_L = 0{,}5 \cdot 1000 \cdot 10 = 5000$ Pa
3. $P_M = 0{,}8 \cdot 1000 \cdot 10 = 8000$ Pa

Derinlik 4 katına çıkınca (K'dan M'ye) basınç da 4 katına çıkar: $P_M > P_L > P_K$.

![Solda 1 m derin su tankı; K noktası 0,2 m, L noktası 0,5 m, M noktası 0,8 m derinlikte, derinlikler yüzeyden çizilmiş oklarla gösterilmiş. Sağda basınç-derinlik grafiği: başlangıçtan geçen düz bir doğru; K 2000 Pa, L 5000 Pa, M 8000 Pa noktalarında işaretli.](gorsel/tyt-fizik/08-02-derinlik.svg "Derinlik her zaman açık yüzeyden ölçülür. Grafik başlangıçtan geçen bir doğrudur: basınç derinlikle doğru orantılıdır.")

Bu derste "sıvı basıncı" derken yalnızca **sıvının kendi ağırlığından** gelen basıncı kastediyoruz. Sıvı yüzeyine etki eden açık hava basıncını bir sonraki derste göreceksin.

> **Tuzak:** Derinliği kabın tabanından ölçmek. $h$, noktanın **sıvı yüzeyinden aşağıya** olan uzaklığıdır; tabana yakın nokta en derindeki noktadır.

## 2. Kabın şekli ve sıvı miktarı önemli değil

Aynı yükseklikte su bulunan üç kap düşün: biri düz bardak, biri geniş bir leğen, biri dar ağızlı bir şişe. Leğende çok daha fazla su var. Peki tabandaki basınç leğende mi büyüktür? **Hayır, üçünde de eşittir.** Bağıntıda kabın şekli, taban alanı ya da sıvının kütlesi yoktur; yalnızca $h$, $d$ ve $g$ vardır.

![Taban alanları eşit üç kap: düz, yukarı genişleyen ve yukarı daralan. Üçünde de aynı sıvı aynı h yüksekliğinde. Her kabın tabanında aynı uzunlukta kırmızı P oku var. Altlarında sırasıyla F = G, F < G, F > G yazıyor.](gorsel/tyt-fizik/08-02-kap-sekilleri.svg "Üç kapta da tabandaki basınç P aynıdır. Alttaki F ile G karşılaştırmasını 5. bölümde açıklayacağız.")

| Sıvı basıncı neye bağlıdır? | Neye bağlı değildir? |
|---|---|
| Noktanın açık yüzeyden derinliğine ($h$) | Kabın şekline ve taban alanına |
| Sıvının özkütlesine ($d$), yani cinsine | Kaptaki sıvının kütlesine, hacmine, ağırlığına |
| Yer çekimi ivmesine ($g$) | Noktanın kabın içinde sağda ya da solda olmasına |

Aynı sıvıda **aynı derinlikteki bütün noktaların basıncı eşittir.** Noktanın tam üstünde kabın duvarı olsa bile derinlik yine açık yüzeyden ölçülür.

> **Tuzak:** "Daha çok su olan kapta basınç daha büyüktür" demek. Basınç sıvı miktarına değil, **yüksekliğe** bağlıdır.

## 3. Kap doldurulurken basınç nasıl artar?

Bir musluk her saniye aynı miktarda su akıtıyor (sabit debi). Kabın tabanındaki basınç su yüksekliğiyle orantılı olduğu için soru aslında şudur: **su yüksekliği nasıl artar?**

- **Düz kap:** Her saniye eşit hacim, eşit yükseklik demektir. Basınç zamanla **düzgün (doğrusal)** artar.
- **Yukarı genişleyen kap:** Su yükseldikçe kesit genişler; eşit hacim giderek **daha az** yükseklik kazandırır. Basınç giderek **yavaşlayarak** artar.
- **Yukarı daralan kap:** Kesit daralır; eşit hacim giderek **daha çok** yükseklik kazandırır. Basınç giderek **hızlanarak** artar.

![Üstte sabit debili muslukla doldurulan üç kap: düz, yukarı genişleyen, yukarı daralan. Altta her birinin taban basıncı-zaman grafiği: düz kapta doğru, genişleyen kapta eğimi azalan eğri, daralan kapta eğimi artan eğri.](gorsel/tyt-fizik/08-02-dolma-grafikleri.svg "Grafiğin eğimi o andaki kesitle ters orantılıdır: kesit genişse eğim küçük, darsa eğim büyük.")

Kap birkaç düz bölmeden oluşuyorsa grafik de doğru parçalarından oluşur; dar bölmede eğim büyük, geniş bölmede küçüktür.

> **Tuzak:** Geniş kapta "daha çok su var, basınç daha hızlı artar" demek. Tam tersi: geniş kesitte su daha yavaş yükselir, basınç da daha yavaş artar.

## 4. Pascal prensibi ve su cenderesi

Plastik bir şişeyi suyla doldurup üzerinde farklı yönlerde birkaç delik açtığını düşün. Kapağı kapatıp şişeyi sıktığında su **bütün deliklerden** fışkırır; yalnızca bastırdığın yönden değil. Sıvılar sıkıştırılamaz; üzerlerine uygulanan basıncı her yöne iletirler.

**Pascal prensibi:** Kapalı bir kaptaki sıvıya dışarıdan uygulanan basınç, sıvının her noktasına ve kabın bütün yüzeylerine **büyüklüğü değişmeden** ve yüzeylere **dik** olarak iletilir.

### Su cenderesi (hidrolik kaldırıcı)

Kesit alanları farklı iki pistonlu bir kap düşün. Küçük pistona uygulanan kuvvet bir basınç oluşturur; bu basınç büyük pistona aynen iletilir. Büyük pistonun alanı büyük olduğu için ona etki eden kuvvet de büyüktür.

![Su dolu, iki kollu kap. Solda kesit alanı S1 olan küçük piston, üzerine aşağı doğru F1 kuvveti uygulanıyor. Sağda kesit alanı S2 olan büyük piston, üzerinde bir yük ve aşağı doğru F2 oku var. Sıvının içinde farklı yönlerde mavi P okları çizili.](gorsel/tyt-fizik/08-02-su-cenderesi.svg "Pistonlar aynı seviyedeyken iki pistondaki basınç eşittir. Kuvvetler alanlarla orantılıdır.")

Pistonlar aynı seviyede ve ağırlıkları önemsizken:

$$P_1 = P_2 \quad\Rightarrow\quad \frac{F_1}{S_1} = \frac{F_2}{S_2}$$

**Örnek 2.** Bir oto servisteki hidrolik kaldırıcıda küçük pistonun kesit alanı 10 cm², büyük pistonunki 500 cm²'dir. Ağırlığı 15 000 N olan bir otomobili dengede tutmak için küçük pistona en az kaç N kuvvet uygulanmalıdır? Küçük piston 50 cm aşağı itilirse otomobil kaç cm yükselir?

**Çözüm.**

1. Alanların oranı: $\frac{S_2}{S_1} = \frac{500}{10} = 50$. Alanlar aynı birimde olduğu sürece cm² ile çalışmak yeterlidir.
2. $F_1 = F_2 \cdot \frac{S_1}{S_2} = 15\,000 \cdot \frac{1}{50} = 300$ N.
3. Küçük pistonun ittiği sıvı hacmi büyük kola geçer: $S_1 \cdot x_1 = S_2 \cdot x_2 \Rightarrow 10 \cdot 50 = 500 \cdot x_2 \Rightarrow x_2 = 1$ cm.

Kuvvetten 50 kat kazanırsın ama yoldan 50 kat kaybedersin. **Su cenderesi enerji kazandırmaz**; yalnızca küçük bir kuvvetle büyük bir yükü kaldırmayı sağlar.

Pascal prensibiyle çalışan sistemler: araç kaldırma vinci, forklift, damperli kamyon, araçların hidrolik fren sistemi, berber ve dişçi koltuğu, şırınga.

**Dikkat:** Pascal prensibi **dışarıdan eklenen** basıncın her yere aynen iletildiğini söyler. Sıvının kendi ağırlığından gelen basınç ise hâlâ derinlikle artar. Bu yüzden pistona kuvvet uygulandıktan sonra da derindeki noktanın toplam basıncı, yüzeye yakın noktanınkinden büyüktür; ikisinin basıncı **eşit miktarda** artmıştır.

> **Tuzak:** "Büyük pistondaki basınç daha büyüktür" demek. Basınç **eşittir**; büyük olan **kuvvettir**.

## 5. Basınç kuvveti: tabana ve yan yüzeye

Basınç bir noktaya ait büyüklüktür; **basınç kuvveti** ise bütün yüzeye etki eden dik kuvvettir:

$$F = P \cdot S = h \cdot d \cdot g \cdot S$$

- $F$: basınç kuvveti, **newton (N)**; $S$: yüzeyin alanı, **m²**
- $h$: yüzeyin **orta noktasının** derinliği (taban için sıvının yüksekliği)

**Neden yan yüzeyde orta nokta?** Yan duvarda basınç, yüzeyde sıfırdan başlayıp tabanda $h \cdot d \cdot g$ değerine kadar düzgün artar. Düzgün artan bir büyüklüğün ortalaması, ortadaki değerdir: $\frac{h}{2}$ derinlikteki basınç.

**Örnek 3.** Tabanı 2 m², su yüksekliği 1,5 m olan dikdörtgenler prizması biçimli bir depoda, 2 m genişliğindeki bir yan duvara ve tabana suyun uyguladığı basınç kuvvetlerini bul ($g = 10$ m/s²).

**Çözüm.**

1. Taban: $F_{taban} = 1{,}5 \cdot 1000 \cdot 10 \cdot 2 = 30\,000$ N.
2. Yan duvarın ıslak alanı: $2 \cdot 1{,}5 = 3$ m². Orta noktanın derinliği $0{,}75$ m.
3. Yan duvar: $F_{yan} = 0{,}75 \cdot 1000 \cdot 10 \cdot 3 = 22\,500$ N.

### Tabandaki basınç kuvveti ile sıvının ağırlığı

Düz bir kapta tabana etki eden basınç kuvveti: $F = h \cdot d \cdot g \cdot S = d \cdot (S \cdot h) \cdot g = m \cdot g = G$. Yani **düz kapta $F = G$** olur. Şekil değişince durum değişir (yukarıdaki kap şekilleri görseline bak):

| Kabın biçimi | Tabandaki basınç kuvveti | Neden? |
|---|---|---|
| Düz (kesit sabit) | $F = G$ | Bütün sıvı tabanın tam üstündedir |
| Yukarı genişleyen | $F < G$ | Eğik duvarlar sıvının bir kısmını taşır |
| Yukarı daralan | $F > G$ | Eğik duvarlar sıvıyı aşağı doğru iter |

Taban alanları ve sıvı yükseklikleri eşit üç kapta tabandaki basınç da, basınç kuvveti de eşittir; yalnızca kaplardaki **sıvıların ağırlıkları** farklıdır.

**Basınç ile basınç kuvvetini karıştırma:**

| | Basınç ($P$) | Basınç kuvveti ($F$) |
|---|---|---|
| Tanımı | Birim yüzeye dik etki eden kuvvet | Bütün yüzeye dik etki eden kuvvet |
| Sıvıda bağıntı | $P = h \cdot d \cdot g$ | $F = h \cdot d \cdot g \cdot S$ |
| Birimi | Pa (N/m²) | N |
| Taban alanına bağlı mı? | Hayır | Evet |
| Örnek | Aynı yükseklikteki üç farklı kapta tabanda eşittir | Taban alanı büyük olan kapta büyüktür |

> **Tuzak:** Yan yüzeyin basınç kuvvetini hesaplarken tabanın derinliğini kullanmak. Yan yüzeyde **orta noktanın** derinliği ($\frac{h}{2}$) alınır.

## 6. Bileşik kaplar

Çaydanlıkta çay, gövde ile ağızda **aynı seviyede** durur. İnşaatçıların kullandığı hortumlu su terazisinde de hortumun iki ucundaki su aynı yüksekliğe çıkar. Tabandan birbirine bağlı kaplara **bileşik kaplar** denir.

Bileşik kaplarda temel kural: **Aynı sıvının içinde, birbirine bağlı ve aynı seviyedeki noktaların basınçları eşittir.**

- Kollarda tek cins sıvı varsa sıvı yüzeyleri, kolların şekli ve genişliği ne olursa olsun **aynı seviyede** olur.
- Birbirine karışmayan farklı sıvılar varsa, alttaki ortak sıvının içinde aynı seviyede iki nokta seçilir ve üstlerindeki sıvı sütunlarının basınçları eşitlenir.

**Örnek 4.** Bir U borusunda su var. Sol kola 10 cm yüksekliğinde yağ ($d = 800$ kg/m³) ekleniyor. Sağ koldaki su yüzeyi, yağ–su ayrılma yüzeyinden kaç cm yukarıdadır?

![U borusu. Sol kolda üstte 10 cm yağ, altında su. Sağ kolda yalnızca su; yüzeyi, yağ-su ayrılma seviyesinden 8 cm yukarıda. Ayrılma seviyesinde kesikli yatay çizgi; bu çizgi üzerinde sol kolda K, sağ kolda L noktaları.](gorsel/tyt-fizik/08-02-bilesik-kap.svg "K ve L aynı suyun içinde ve aynı seviyede: basınçları eşittir. Yağ hafif olduğu için daha uzun bir sütun gerekir.")

**Çözüm.**

1. K ve L aynı sıvıda (su) ve aynı seviyede: $P_K = P_L$.
2. K'nin üstünde 10 cm yağ, L'nin üstünde $x$ cm su var: $0{,}10 \cdot 800 \cdot g = x \cdot 1000 \cdot g$.
3. $x = 0{,}08$ m $= 8$ cm. $g$ iki tarafta da sadeleşir.

Sonuç genel bir kural verir: **aynı basıncı oluşturmak için özkütlesi küçük sıvının sütunu daha uzun olur.** Birbirine karışmayan sıvılarda hafif olan her zaman üstte durur.

> **Tuzak:** Farklı sıvılardaki noktaları eşitlemek. Basınç eşitliği yalnızca **aynı sıvı** içindeki aynı seviyedeki noktalar için yazılır.

## ÖSYM tuzakları

> **Derinliği tabandan ya da noktanın hemen üstündeki sıvıdan ölçmek.** Derinlik, sıvının **açık yüzeyinden** ölçülür. Basamaklı bir kapta noktanın üstünde duvar olsa bile aynı seviyedeki noktaların basıncı eşittir.

> **"Kap genişse ya da sıvı çoksa basınç büyüktür" demek.** Sıvı basıncı kabın şekline ve sıvı miktarına bağlı değildir; yalnızca $h$, $d$ ve $g$'ye bağlıdır.

> **Su cenderesinde basınç ile kuvveti karıştırmak.** İki pistondaki **basınçlar eşit**, kuvvetler alanlarla orantılıdır. Büyük piston daha az yer değiştirir; enerji kazancı yoktur.

> **Tabandaki basınç kuvvetini her zaman sıvının ağırlığına eşit sanmak.** Bu yalnızca düz kapta doğrudur. Yukarı genişleyen kapta $F < G$, yukarı daralan kapta $F > G$.

> **Doldurma grafiğinde eğimi ters yorumlamak.** Kesit genişse su yavaş yükselir, basınç grafiğinin eğimi **küçüktür**.

## Kendini dene

### Soru 1
Bir şişede 40 cm yüksekliğinde zeytinyağı vardır. Zeytinyağının özkütlesi 900 kg/m³, $g = 10$ m/s²'dir.

Zeytinyağının şişenin tabanında oluşturduğu basınç kaç Pa'dır?

A) 360
B) 900
C) 3600
D) 4000
E) 36000

**Cevap:** C
**Çözüm:** Derinlik metreye çevrilir: $h = 0{,}4$ m. $P = h \cdot d \cdot g = 0{,}4 \cdot 900 \cdot 10 = 3600$ Pa. $360$, $g$'yi unutmaktır. $4000$, yağ yerine suyun özkütlesini (1000 kg/m³) kullanmaktır. $36000$, derinliği cm olarak bırakıp $g$'yi unutmaktır ($40 \cdot 900$). $900$ yalnızca özkütle değeridir.

### Soru 2
Su ile tamamen dolu, üstünde sızdırmaz hareketli bir piston bulunan kapalı bir kapta K noktası pistona yakın, L noktası ise kabın tabanına yakın (daha derinde) seçilmiştir. Pistonun üzerine aşağı yönde sabit bir $F$ kuvveti uygulanıyor.

Buna göre,

I. K ve L noktalarındaki toplam basınçlar, kuvvet uygulanınca eşit miktarda artar.
II. Kuvvet uygulandıktan sonra K ve L noktalarındaki toplam basınçlar birbirine eşit olur.
III. Kuvvet uygulandıktan sonra L noktasındaki toplam basınç, K noktasındakinden büyüktür.

yargılarından hangileri doğrudur?

A) Yalnız I
B) Yalnız II
C) I ve II
D) I ve III
E) I, II ve III

**Cevap:** D
**Çözüm:** Pascal prensibine göre pistona uygulanan dış basınç sıvının her noktasına büyüklüğü değişmeden iletilir; bu yüzden K ve L'deki basınç artışları eşittir (I doğru). Ancak sıvının kendi ağırlığından kaynaklanan basınç derinlikle artmaya devam eder; L daha derinde olduğundan $P_L > P_K$ ilişkisi korunur (III doğru, II yanlış). C ve E'yi seçenler, Pascal prensibinin kaptaki tüm noktaların toplam basınçlarını eşitlediğini sanır.

### Soru 3
Tabandan yukarı doğru genişleyen boş bir kaba, birim zamanda eşit miktarda su akıtan bir musluktan su doldurulmaya başlanıyor.

Kap dolarken,

I. Kaptaki su yüksekliği zamanla düzgün olarak artar.
II. Tabandaki su basıncı zamanla giderek daha yavaş artar.
III. Tabana etki eden basınç kuvveti, kaptaki suyun ağırlığından küçüktür.

yargılarından hangileri doğrudur?

A) Yalnız I
B) Yalnız II
C) I ve III
D) II ve III
E) I, II ve III

**Cevap:** D
**Çözüm:** Kap yukarı doğru genişlediği için su yükseldikçe kesit büyür; eşit sürede eklenen eşit hacim giderek daha az yükseklik kazandırır. Su yüksekliği düzgün artmaz (I yanlış). Taban basıncı yükseklikle orantılı olduğu için o da giderek yavaşlayarak artar (II doğru). Yukarı genişleyen kapta eğik duvarlar suyun bir kısmını taşır: $F < G$ (III doğru). I'i seçen, kabın şeklini hesaba katmadan düz kap gibi düşünür.

## Özet kartı

- **Sıvı basıncı:** $P = h \cdot d \cdot g$ (Pa); $h$ açık yüzeyden derinlik. Kabın şekline ve sıvı miktarına bağlı değildir.
- Aynı sıvıda **aynı derinlikteki** noktaların basınçları eşittir.
- **Sabit debiyle dolum:** düz kapta basınç doğrusal, genişleyen kapta yavaşlayarak, daralan kapta hızlanarak artar.
- **Pascal prensibi:** sıvıya dışarıdan uygulanan basınç her yere aynen iletilir. Su cenderesi: $\frac{F_1}{S_1} = \frac{F_2}{S_2}$; kuvvet kazanılır, yol kaybedilir.
- **Basınç kuvveti:** $F = h \cdot d \cdot g \cdot S$; yan yüzeyde $h$ orta noktanın derinliği. Düz kapta $F = G$, genişleyende $F < G$, daralanda $F > G$.
- **Bileşik kaplar:** aynı sıvıda aynı seviyedeki noktaların basınçları eşittir; hafif sıvının sütunu daha uzundur.

## Sonraki adım

Alıştırmaya geç (aşağıdaki düğme). 12 soruda derinlik ve basınç hesabını, kap şekli tuzaklarını, doldurma grafiğini, su cenderesini, yan yüzeydeki basınç kuvvetini ve U borusunda özkütle karşılaştırmasını çalışacaksın. Bir sonraki derste sıvılardan **gazlara** geçeceksin: açık hava basıncını ve basınç ölçen aletleri göreceksin.
