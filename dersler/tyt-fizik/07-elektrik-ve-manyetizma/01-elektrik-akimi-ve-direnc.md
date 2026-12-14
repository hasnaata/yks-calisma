---
baslik: Elektrik Akımı ve Direnç
ders: tyt-fizik
sure: 25 dk
kaynak: "MEBİ Konu Özeti 9eec58f6dc"
guncelleme: 2026-12-13
---
# Elektrik Akımı ve Direnç

<div class="giris" dir="rtl" lang="ar">

**الدرس ده عن إيه؟** لحد دلوقتي الشحنة كانت واقفة. النهارده هنخليها تمشي في سلك: ده التيار الكهربي (elektrik akımı).

- هتعرف مين اللي بيشيل الشحنة في المعدن، وفي المحلول (çözelti)، وفي البلازما (plazma)، وإزاي تحسب شدة التيار (akım şiddeti).
- هتفهم فرق الجهد (potansiyel farkı) بمثال تانكين مية وموتور، وتقرا رموز الدائرة الكهربية (devre).
- هتتعلم المقاومة (direnç) بتعتمد على إيه: طول السلك (boy)، ومساحة مقطعه (kesit alanı)، ونوع المادة، والحرارة.

**ليه مهم؟** ده أساس كل أسئلة الكهربا في TYT، وأسئلته فهم ونِسَب بسيطة مش حسابات طويلة.

الدرس ٢٥ دقيقة، وأغلب أمثلته من حاجات بتستعملها كل يوم.

</div>

**Bu dersin sonunda:** bir kesitten geçen yükten akım şiddetini bulabilecek, akımın ve elektronların yönünü söyleyebilecek ve bir telin boyu, kesiti ya da maddesi değişince direncinin nasıl değiştiğini hesaplayabileceksin.

> **TYT'de yeri:** Üç kalıp gelir: (1) "bir kesitten şu sürede şu kadar yük geçiyor" ile $I = \frac{q}{\Delta t}$ (iyonlu çözeltide iki yönlü hareket tuzağıyla), (2) aynı maddeden tellerin dirençlerini oranlama, teli germe ya da çapı değiştirme, (3) akım yönü, elektron hareketi ve yük taşıyıcılar üzerine I-II-III yargıları.

## Önce hatırla

<details><summary>Geçen dersten: Sağa doğru yönelmiş düzgün bir elektrik alana bir elektron bırakılıyor. Elektrona etki eden elektriksel kuvvet hangi yöndedir?</summary>
Elektrik alanın yönü, oraya konan <b>pozitif</b> deneme yüküne etki eden kuvvetin yönüdür. Negatif yüke etki eden kuvvet alana <b>zıt</b> yöndedir: elektron <b>sola</b> itilir. Bugün telin içindeki elektronların neden akıma ters yönde gittiğini bu kuralla açıklayacaksın.
</details>

<details><summary>Geçen dersten: İki noktasal yük arasındaki uzaklık 2 katına çıkarılırsa aralarındaki elektriksel kuvvet nasıl değişir?</summary>
$F = k \cdot \frac{q_1 \cdot q_2}{d^2}$ olduğu için kuvvet uzaklığın <b>karesiyle ters</b> orantılıdır: $2^2 = 4$, kuvvet <b>4'te 1'ine</b> iner. Bugün de "bir büyüklüğün karesi" tuzağını telin çapında göreceksin.
</details>

## 1. Elektrik akımı nedir?

Bakır bir tel elinde dururken içindeki milyarlarca **serbest elektron** zaten hareket hâlindedir. Ama bu hareket gelişigüzeldir: atomlara çarpıp zikzak çizerler, bir an sağa bir an sola giderler. Telin herhangi bir kesitinden sağa geçen elektron sayısı ortalamada sola geçenle eşittir. Net yük geçişi sıfır olduğu için telde **akım yoktur**.

Telin iki ucunu bir pilin kutuplarına bağladığında durum değişir. Pil, telin içinde **+ uçtan − uca doğru** bir **elektrik alan** oluşturur. Geçen dersten biliyorsun: negatif yüke alan yönüne **zıt** kuvvet etki eder. Serbest elektronlar bu kuvvetle **alana ters yönde** sürüklenir. Artık kesitten belli bir yönde net yük geçer. Bir iletkenin kesitinden geçen bu net yük akışına **elektrik akımı** denir.

![Yatay bir iletken tel; sol ucunda artı, sağ ucunda eksi işareti. Telin üstünde sağa doğru yeşil elektrik alan oku, altında sağa doğru kırmızı akım oku. Telin içindeki mavi elektronların her biri sola doğru ok çiziyor.](gorsel/tyt-fizik/07-01-tel-akim.svg "Alan ve akım aynı yönde (+ uçtan − uca), elektronlar ise tersine gider.")

| | Yön (dış devrede, telde) |
|---|---|
| Elektrik akımı (I) | Pilin **+** kutbundan **−** kutbuna |
| Elektronların hareketi | Pilin **−** kutbundan **+** kutbuna (akıma ters) |

Bu yön kuralı, elektron keşfedilmeden önce kabul edilmiş bir sözleşmedir: akım, pozitif yüklerin gideceği yönde gösterilir. Metal telde gerçekte hareket eden elektronlardır; protonlar atom çekirdeğinde bağlıdır, yerinden oynamaz.

**Pil elektron üretmez.** Teldeki elektronlar zaten telin kendi serbest elektronlarıdır. Pil yalnızca onları itecek elektrik alanı (enerjiyi) sağlar. Bir bahçe hortumu düşün: musluğu açtığın an ucundan su gelir, çünkü hortum zaten suyla doludur ve musluk yalnızca bu suyu iter.

**Lamba neden hemen yanar?** Elektronların tel içinde ilerleme (sürüklenme) hızı çok küçüktür, saniyede milimetreler mertebesindedir. Ama anahtar kapanınca elektrik alan tel boyunca neredeyse anında kurulur; teldeki **bütün** serbest elektronlar hemen hemen aynı anda hareket etmeye başlar. Lambanın içindeki elektronlar da o an harekete geçer. Lambayı yakmak için pilden çıkan elektronun lambaya kadar gelmesi gerekmez.

> **Tuzak:** "Akım, elektronların hareket yönündedir" demek. Metal telde akım, elektronların hareketine **ters** yöndedir.

## 2. Akım şiddeti

Bir otoyolda bir gişeden 1 dakikada kaç araba geçtiği trafiğin yoğunluğunu gösterir. Telde de "birim zamanda kesitten ne kadar yük geçiyor?" sorusu akımın büyüklüğünü verir.

**Örnek 1.** Bir şarj kablosunun kesitinden 3 dakikada 360 C yük geçiyor. Akım şiddeti kaç amperdir?

**Çözüm.**

1. Süreyi saniyeye çevir: $3 \text{ dk} = 180 \text{ s}$.
2. $I = \dfrac{q}{\Delta t} = \dfrac{360 \text{ C}}{180 \text{ s}} = 2 \text{ A}$.

$$I = \frac{q}{\Delta t}$$

- $I$: akım şiddeti, birimi **amper (A)**
- $q$: kesitten geçen net yük, birimi **coulomb (C)**
- $\Delta t$: geçen süre, birimi **saniye (s)**

Bir kesitten 1 saniyede 1 C yük geçiyorsa akım 1 A'dır: $1 \text{ A} = 1 \text{ C/s}$. Akım şiddeti **ampermetre** ile ölçülür. Yönü olsa da akım şiddeti **skaler** bir büyüklük olarak kabul edilir.

> **Tuzak:** Süreyi dakika ya da saat olarak bırakmak. Amper bulmak için süre **saniye** olmalıdır.

## 3. Yükü kim taşır? Katı, sıvı, gaz

Akım için serbestçe hareket edebilen yüklü tanecik (**yük taşıyıcı**) gerekir. Maddenin hâline göre bu taşıyıcılar farklıdır.

| Ortam | Yük taşıyıcı | Hareket |
|---|---|---|
| Katı metal (bakır tel) | Yalnızca **serbest elektronlar** | Akıma ters yönde |
| İyonlu çözelti (tuzlu su, asit, baz) | **Pozitif ve negatif iyonlar** | Zıt yönlere |
| Plazma (iyonlaşmış gaz) | **Pozitif iyonlar ve elektronlar** | Zıt yönlere |
| Kuru hava, normal gaz | Yok denecek kadar az | Akım iletmez (yalıtkan) |

Tuzlu suyu iki elektrot arasına koyduğunda pozitif iyonlar bir yöne, negatif iyonlar ters yöne gider. İkisinin hareketi de **aynı yönde akım** demektir: sağa giden pozitif yük ile sola giden negatif yük, kesitin sağ tarafını aynı biçimde pozitifleştirir. Bu yüzden iki yükün **büyüklükleri toplanır**.

![İyonlu çözelti dolu dikdörtgen bir kap; ortada kesikli bir kesit çizgisi. Kırmızı pozitif iyonlar sağa, mavi negatif iyonlar sola ok çiziyor. Altta sağa doğru büyük bir akım oku.](gorsel/tyt-fizik/07-01-elektrolit.svg "Pozitif ve negatif iyonlar zıt yönlere gider ama ikisi de aynı yönde akıma katkı verir.")

$$q_{net} = |q_+| + |q_-|$$

**Örnek 2.** Bir tuz çözeltisinde bir kesitten 4 saniyede sağa doğru 5 C pozitif yük, sola doğru 3 C negatif yük geçiyor. Akımın şiddeti ve yönü nedir?

**Çözüm.**

1. Zıt yönlerde hareket eden zıt yükler aynı yönde akım oluşturur: $q_{net} = 5 + 3 = 8 \text{ C}$.
2. $I = \dfrac{8}{4} = 2 \text{ A}$.
3. Akımın yönü pozitif yüklerin gittiği yöndür: **sağa**.

Yükleri çıkarırsan ($5 - 3 = 2$ C, $0{,}5$ A) yanlış sonuca varırsın.

**Gaz ve plazma.** Pozitif yüklü bir elektroskop kuru havada saatlerce bekletilse de yaprakları kapanmaz; havada yükü taşıyacak serbest tanecik yok denecek kadar azdır. Elektroskobun yanına yanan bir mum koyarsan yapraklar kısa sürede kapanır. Alevin yüksek sıcaklığı havadaki gaz taneciklerini iyonlaştırır, hava iletken hâle gelir ve elektroskobun yükü boşalır. Yüksek sıcaklıkta iyonlaşmış, iletken gaza **plazma** denir. Şimşek ve floresan lambanın içi de plazma örneğidir.

> **Tuzak:** İyonlu çözeltide zıt yönlü yükleri **çıkarmak**. Zıt işaretli yükler zıt yönlerde gidiyorsa büyüklükleri **toplanır**.

## 4. Potansiyel farkı

İki su tankı alttan bir boruyla bağlı olsun. X tankındaki su seviyesi Y'dekinden yüksekse, vana açılınca su X'ten Y'ye akar. Seviyeler eşitlenince akış durur. Akışın sürmesi için bir motorun (pompanın) suyu Y'den alıp tekrar X'e çıkarması gerekir.

![Solda su seviyesi yüksek X tankı, sağda seviyesi düşük Y tankı; altta vanalı bir boruyla bağlılar, su X'ten Y'ye akıyor. Seviye farkı kırmızı çift okla gösterilmiş. Y'nin altından çıkan boru M yazılı bir pompadan geçip X'e dönüyor.](gorsel/tyt-fizik/07-01-su-tanki.svg "Seviye farkı potansiyel farkına, su akışı akıma, motor pile benzer.")

Elektrik devresinde de akım, iki nokta arasında bir **potansiyel farkı** olduğu sürece akar. Pil, devredeki motorun görevini yapar: yüklere enerji verip uçları arasındaki potansiyel farkını korur.

| Su düzeneği | Elektrik devresi |
|---|---|
| Su seviyesi | Elektriksel potansiyel |
| Seviye farkı | Potansiyel farkı ($\Delta V$) |
| Su akışı | Elektrik akımı ($I$) |
| Motor (pompa) | Pil (üreteç) |
| Boru | İletken tel |

**Potansiyel farkı** ($\Delta V$), bir birim yükü iki nokta arasında taşımak için gereken enerjidir. Birimi **volt (V)**'tur: $1 \text{ V} = 1 \text{ J/C}$. Gerilim de denir ve **voltmetre** ile ölçülür.

**Örnek 3.** Bir iletken telin K ucunun potansiyeli 12 V, L ucunun potansiyeli 4 V'tur. Uçlar arasındaki potansiyel farkı nedir? Akım ve elektronlar hangi yönde gider?

**Çözüm.**

1. $\Delta V = 12 - 4 = 8 \text{ V}$.
2. Akım yüksek potansiyelden düşüğe gider: **K'dan L'ye**.
3. Elektronlar akıma ters gider: **L'den K'ya** (düşük potansiyelden yükseğe).

Pilin **+** kutbunun potansiyeli **−** kutbundan yüksektir. Uçları arasında 3 V olan bir pilin − kutbu 0 V ise + kutbu 3 V'tur; − kutbu 6 V ise + kutbu 9 V'tur. Önemli olan potansiyellerin kendisi değil, **farkıdır**.

> **Tuzak:** "Elektronlar da yüksek potansiyelden düşüğe akar" demek. Bu kural **akım** içindir; elektronlar tersine, düşük potansiyelden yükseğe gider.

## 5. Devre elemanlarının sembolleri

Devreler resimle değil sembollerle çizilir. Soruların şekillerini okuyabilmek için bu sembolleri tanıman gerekir.

![İki sütunda sekiz devre sembolü ve adları: düz çizgi iletken tel; uzun ince ve kısa kalın iki çizgi pil, uzun çizginin yanında artı; iki nokta arası düz çizgi kapalı anahtar; yukarı kalkık çizgi açık anahtar; zikzak çizgi direnç; içinde çarpı olan daire lamba; içinde A olan daire ampermetre; içinde V olan daire voltmetre.](gorsel/tyt-fizik/07-01-semboller.svg "Pilde uzun ince çizgi + kutup, kısa kalın çizgi − kutuptur. Açık anahtarda akım geçmez.")

Birden fazla pilin art arda bağlanmasına **batarya** denir. Ucuna kayan bir ok eklenmiş direnç sembolü **reosta**yı (ayarlanabilir direnç) gösterir. Ampermetre akımı, voltmetre iki nokta arasındaki potansiyel farkını ölçer.

## 6. Direnç

Kalabalık bir koridorda yürümek boş bir koridorda yürümekten zordur; her adımda birine çarparsın. Telin içinde ilerleyen elektronlar da metal atomlarına çarpar. Her çarpışmada enerjilerinin bir kısmını atomlara verirler; bu enerji **ısıya** dönüşür ve tel ısınır. Bir maddenin elektrik akımına karşı gösterdiği bu zorluğa **direnç** denir. Simgesi $R$, birimi **ohm ($\Omega$)**'dur. Aynı pil bağlıyken direnç büyükse devreden geçen akım küçük olur.

**Örnek 4.** Kesit alanı $1 \text{ mm}^2$ olan 100 m uzunluğundaki bakır kablonun direnci kaç ohmdur? (Bakırın öz direnci $1{,}7 \cdot 10^{-8} \ \Omega \cdot \text{m}$)

**Çözüm.**

1. Kesiti metrekareye çevir: $1 \text{ mm}^2 = 10^{-6} \text{ m}^2$.
2. $R = \rho \cdot \dfrac{L}{A} = 1{,}7 \cdot 10^{-8} \cdot \dfrac{100}{10^{-6}} = 1{,}7 \ \Omega$.

$$R = \rho \cdot \frac{L}{A}$$

- $R$: direnç ($\Omega$)
- $\rho$ (ro): maddenin **öz direnci** ($\Omega \cdot \text{m}$), maddenin cinsine ve sıcaklığa bağlı bir özellik
- $L$: telin boyu (m)
- $A$: telin kesit alanı ($\text{m}^2$)

![Üstte aynı kalınlıkta iki mavi tel; boyu L olanın direnci R, boyu 2L olanın 2R. Altta aynı boyda iki yeşil tel; ince olanın kesiti A ve direnci R, iki kat kalın olanın kesiti 2A ve direnci R/2.](gorsel/tyt-fizik/07-01-direnc-boyut.svg "Boy 2 katına çıkınca direnç 2 katına çıkar; kesit 2 katına çıkınca direnç yarıya iner.")

**Neden?** Tel uzadıkça elektron yol boyunca daha çok atoma çarpar: direnç **boyla doğru orantılıdır**. Tel kalınlaştıkça elektronların geçebileceği yol genişler, aynı anda daha çok elektron geçer: direnç **kesitle ters orantılıdır**. Sıcaklık artınca metal atomları daha çok titreşir, çarpışma artar: metallerde direnç **sıcaklıkla artar**.

| Telin direnci neye bağlıdır? | Neye bağlı değildir? |
|---|---|
| Boyuna ($L$ artarsa $R$ artar) | Uçlarına bağlanan pilin gerilimine |
| Kesit alanına ($A$ artarsa $R$ azalır) | Telden geçen akıma |
| Maddenin cinsine (öz direnç $\rho$) | Telin düz ya da kıvrılmış olmasına |
| Sıcaklığa (metalde sıcaklık artarsa $R$ artar) | Pilin hangi uca bağlandığına |

**Öz direnç ve iletkenlik.** Öz direnci küçük olan madde **iyi iletkendir**. 20 °C'de bazı değerler:

| Madde | Öz direnç ($\Omega \cdot \text{m}$) |
|---|---|
| Gümüş | $1{,}59 \cdot 10^{-8}$ |
| Bakır | $1{,}7 \cdot 10^{-8}$ |
| Alüminyum | $2{,}82 \cdot 10^{-8}$ |

Gümüş en iyi iletkendir ama pahalıdır; kablolarda bu yüzden bakır kullanılır. Cam, plastik, seramik gibi maddelerin öz direnci çok büyüktür; bunlar yalıtkandır.

**Teli germe (hacim sabit).** Bir teli çekip uzattığında maddesi aynı kalır, **hacmi** ($L \cdot A$) değişmez. Boy kaç katına çıkarsa kesit o kadar küçülür.

**Örnek 5.** Direnci $R$ olan bir tel çekilerek boyu 3 katına çıkarılıyor. Yeni direnci nedir?

**Çözüm.**

1. Hacim sabit: boy 3 katı olunca kesit $\frac{1}{3}$ katına iner.
2. $R' = \rho \cdot \dfrac{3L}{A/3} = 9 \cdot \rho \cdot \dfrac{L}{A} = 9R$.

Tersine, tel ortadan ikiye **katlanıp** tek tel gibi kullanılırsa boy yarıya iner, kesit 2 katına çıkar: direnç $\frac{1}{4}$'üne düşer.

> **Tuzak:** Teli gererken yalnızca boyu değiştirip "$3R$" demek. Boy artınca kesit de azalır; direnç boyun **karesiyle** değişir.

> **Tuzak:** Soruda **çap** (ya da yarıçap) verilince onu kesit gibi kullanmak. Kesit alanı çapın karesiyle orantılıdır: çap 2 katına çıkarsa kesit **4 katına** çıkar, direnç 4'te 1'ine iner.

## ÖSYM tuzakları

> **Akım = elektron yönü sanmak.** Metal telde akım + kutuptan − kutba, elektronlar − kutuptan + kutba gider.

> **Pil elektron üretir sanmak.** Akımı oluşturan elektronlar telin kendi serbest elektronlarıdır; pil yalnızca onları iten enerjiyi sağlar.

> **Çözeltide yükleri çıkarmak.** Zıt yönlerde giden zıt yüklerin büyüklükleri toplanır: $q_{net} = |q_+| + |q_-|$.

> **Lamba hemen yandığı için elektronlar çok hızlı sanmak.** Sürüklenme hızı çok küçüktür; hızlı olan, elektrik alanın tel boyunca kurulmasıdır.

> **Direnci gerilime ya da akıma bağlamak.** Direnç telin kendi özelliğidir: boy, kesit, madde cinsi ve sıcaklık. Pil değişince akım değişir, direnç değişmez.

> **Çap ile kesiti karıştırmak; germede kesiti unutmak.** Kesit çapın karesiyle orantılıdır; gerilen telde boy $n$ katına çıkarsa direnç $n^2$ katına çıkar.

## Kendini dene

### Soru 1
Elektrik devrelerindeki elemanlar ve görevleriyle ilgili aşağıdaki ifadelerden hangisi **yanlıştır**?

A) Ampermetre, devreden geçen akım şiddetini ölçer.
B) Reosta, iki nokta arasındaki potansiyel farkını ölçer.
C) Pil sembolünde uzun ince çizgi pozitif kutbu gösterir.
D) Açık anahtar, devreden elektrik akımı geçişini keser.
E) Batarya, birden fazla pilin art arda bağlanmasıyla oluşur.

**Cevap:** B
**Çözüm:** Reosta, direnci değiştirilebilen ayarlanabilir dirençtir; iki nokta arasındaki potansiyel farkını ölçen araç **voltmetre**dir. Ampermetre akımı ölçer (A), pil sembolünde uzun çizgi artı kutuptur (C), açık anahtarda devre tamamlanmadığı için akım geçmez (D) ve birden çok pilin art arda bağlanması bataryayı oluşturur (E).

### Soru 2
Aynı maddeden yapılmış X ve Y tellerinde X'in boyu Y'ninkinin 2 katı, kesit alanı ise Y'ninkinin 4 katıdır. Y telinin direnci 8 Ω'dur.

X telinin direnci kaç Ω'dur?

A) 1
B) 2
C) 4
D) 16
E) 64

**Cevap:** C
**Çözüm:** Madde aynı olduğu için $\rho$ aynıdır. $R_X = \rho \cdot \frac{2L}{4A} = \frac{1}{2} \cdot \rho \cdot \frac{L}{A} = \frac{1}{2} \cdot 8 = 4$ Ω. $16$ yalnızca boyu hesaba katmaktır. $2$ yalnızca kesiti hesaba katmaktır. $64$ iki oranı da çarpmak, $1$ ikisine de bölmektir.

### Soru 3
Bir pile bağlı metal telden oluşan bir devre için,

I. Teldeki akım, elektronların hareket yönündedir.
II. Dış devrede akım, pilin + kutbundan − kutbuna doğrudur.
III. Telde akım, yüksek potansiyelli noktadan düşük potansiyelli noktaya doğrudur.

yargılarından hangileri doğrudur?

A) Yalnız I
B) Yalnız II
C) I ve II
D) II ve III
E) I, II ve III

**Cevap:** D
**Çözüm:** Metal telde elektronlar akıma ters yönde gider; I yanlıştır. Dış devrede akım + kutuptan − kutba gider (II doğru); + kutbun potansiyeli yüksek olduğu için telde akım yüksek potansiyelden düşüğe gider (III doğru; pilin içinde ise akım − kutuptan + kutba gider). I'i içeren seçenekler elektron yönü ile akım yönünü karıştırır.

## Özet kartı

- **Akım:** iletkenin kesitinden geçen net yük akışı. $I = \frac{q}{\Delta t}$, birimi amper ($1 \text{ A} = 1 \text{ C/s}$), ampermetreyle ölçülür.
- Metal telde akım **+ kutuptan − kutba**, elektronlar **tersine** gider. Pil elektron üretmez; telin serbest elektronlarını iter.
- Yük taşıyıcılar: katıda **elektronlar**; çözeltide ve plazmada **+ ve − iyonlar** (büyüklükler toplanır). Kuru gaz yalıtkandır.
- **Potansiyel farkı** ($\Delta V$, volt): birim yükü taşımak için gereken enerji. Akım yüksek potansiyelden düşüğe akar.
- **Direnç:** $R = \rho \cdot \frac{L}{A}$. Boyla doğru, kesitle ters orantılı; madde cinsine ve sıcaklığa bağlı; gerilime ve akıma bağlı değil.
- Germede boy $n$ katı ise direnç $n^2$ katı; çap 2 katı ise kesit 4 katı, direnç $\frac{1}{4}$'ü.

## Sonraki adım

Alıştırmaya geç (aşağıdaki düğme). 12 soruda akım şiddeti hesabını, çözeltide iki yönlü yük akışını, potansiyel farkı ve akım yönünü, tellerin dirençlerini oranlamayı çalışacaksın. Bir sonraki derste akım, potansiyel farkı ve direnci tek bağıntıda birleştiren **Ohm yasasını** ve dirençlerin **seri ve paralel** bağlanmasını göreceksin.
