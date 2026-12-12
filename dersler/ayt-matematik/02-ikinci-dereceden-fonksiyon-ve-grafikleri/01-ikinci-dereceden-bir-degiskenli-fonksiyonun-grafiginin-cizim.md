---
baslik: İkinci Dereceden Bir Değişkenli Fonksiyonun Grafiğinin Çizimi
ders: ayt-matematik
sure: 20 dk
kaynak: MEBİ Konu Özeti 08e4900732
guncelleme: 2026-12-12
---
# İkinci Dereceden Bir Değişkenli Fonksiyonun Grafiğinin Çizimi

<div class="giris" dir="rtl" lang="ar">

**الدرس ده عن إيه؟** عن الدالة التربيعية (ikinci dereceden fonksiyon)، يعني الدالة اللي أكبر أس فيها للمتغير هو اتنين، ورسمتها اللي اسمها القطع المكافئ (parabol).

- هتعرف إمتى الدالة تبقى من الدرجة التانية: لازم معامل مربع المتغير ميبقاش صفر.
- هتتعلم ترسم القطع المكافئ من جدول قيم (değer tablosu)، وتعرف إن الرسمة بتقطع محور y عند الحد الثابت (sabit terim).
- هتفهم إن إشارة معامل المربع بتحدد الأذرع (kollar) طالعة لفوق ولا نازلة لتحت، وإن كل ما قيمته المطلقة تكبر الأذرع بتقرّب من بعض.

**ليه مهم؟** كل أسئلة القطع المكافئ في AYT، زي الرأس (tepe noktası) والجذور (kökler) وأكبر وأصغر قيمة (en büyük ve en küçük değer)، مبنية على القراية دي للرسمة.

خطوة خطوة وهتلاقي الشكل بقى مألوف ليك.

</div>

**Bu dersin sonunda:** bir fonksiyonun ikinci dereceden olup olmadığına karar verebilecek, değer tablosuyla parabolü çizebilecek, $a$'nın işaretinden kolların yönünü, $|a|$'dan kolların açıklığını ve $c$'den grafiğin y eksenini kestiği noktayı okuyabileceksin.

> **AYT'de yeri:** "Grafiği verilen $y = ax^2$ parabollerinde $a$, $b$, $c$, $d$'yi sıralayınız", "$f(x) = (m - 2)x^2 + \dots$ ikinci dereceden ve kolları aşağı ise $m$ hangi aralıktadır?", "Grafiği verilen parabolün denklemi nedir?" gibi sorular bu dersten gelir. Parabolün tepe noktası, simetri ekseni ve kökleriyle ilgili bütün sorular bu derste kurulan okumaya dayanır.

## Önce hatırla

<details><summary>Ortalama değişim hızından: $f(x) = x^2$ fonksiyonunun $[1, 3]$ ve $[3, 5]$ aralıklarındaki ortalama değişim hızları kaçtır?</summary>
$[1, 3]$'te $\frac{f(3) - f(1)}{3 - 1} = \frac{9 - 1}{2} = 4$; $[3, 5]$'te $\frac{25 - 9}{2} = 8$. Doğrusal fonksiyonda her aralıkta aynı sayı çıkardı; burada çıkmıyor. Demek ki $x^2$'nin grafiği doğru değil, eğrilen bir çizgidir. Bu derste o çizgiyi, parabolü çizeceksin.
</details>

<details><summary>Ortalama değişim hızından: $f(x) = 3x - 2$ fonksiyonunun $[-4, 10]$ aralığındaki ortalama değişim hızı kaçtır?</summary>
Doğrusal fonksiyonda ortalama değişim hızı her aralıkta eğime eşittir: $3$. Hesapla kontrol: $\frac{f(10) - f(-4)}{10 - (-4)} = \frac{28 - (-14)}{14} = 3$.
</details>

## İkinci dereceden fonksiyon nedir?

**Örnek.** Aşağıdaki kuralların hangileri ikinci dereceden fonksiyondur?

| Kural | $x$'in en büyük kuvveti | $a$, $b$, $c$ | İkinci dereceden mi? |
|---|---|---|---|
| $f(x) = 2x^2 - 3x + 1$ | 2 | $a = 2$, $b = -3$, $c = 1$ | Evet |
| $g(x) = 5 - x^2$ | 2 | $a = -1$, $b = 0$, $c = 5$ | Evet |
| $h(x) = 4x - 7$ | 1 | $x^2$ terimi yok | Hayır, doğrusal |
| $k(x) = x^3 + x^2$ | 3 | $x^3$ terimi var | Hayır |

$g$'de terimlerin yeri değişmiş ve $x$'li terim yok; yine de ikinci derecedendir: $x^2$'nin katsayısı $a = -1$, $b = 0$'dır. Önemli olan $x^2$ teriminin bulunması ve daha büyük kuvvetin bulunmamasıdır.

**Kural.** $a, b, c \in \mathbb{R}$ ve $a \neq 0$ olmak üzere, gerçek sayılarda tanımlı

$$f(x) = ax^2 + bx + c$$

biçimindeki fonksiyona **ikinci dereceden bir değişkenli fonksiyon** denir. $a = 0$ olursa $x^2$ terimi kaybolur ve fonksiyon doğrusal olur. Bu yüzden katsayısında parametre olan sorularda ilk iş $a \neq 0$ şartını yazmaktır.

**Örnek 2.** $f(x) = (m - 3)x^3 + (m + 1)x^2 - 2x$ ikinci dereceden ise $x^3$'ün katsayısı sıfır olmalı: $m = 3$. O zaman $f(x) = 4x^2 - 2x$; $a = 4 \neq 0$, şart sağlanır.

## Grafiği çizmek: değer tablosu

**Örnek.** $f(x) = x^2 - 2x - 3$ fonksiyonunun grafiğini çizelim. Birkaç $x$ seçip $f(x)$'i hesaplayalım:

| $x$ | $-2$ | $-1$ | $0$ | $1$ | $2$ | $3$ | $4$ |
|---|---|---|---|---|---|---|---|
| $f(x)$ | $5$ | $0$ | $-3$ | $-4$ | $-3$ | $0$ | $5$ |

Örneğin $f(-2) = (-2)^2 - 2(-2) - 3 = 4 + 4 - 3 = 5$. Noktaları $(x, f(x))$ olarak işaretleyip düzgün bir eğriyle birleştirince şu grafik çıkar:

![Koordinat düzleminde yukarı açılan mavi parabol. Üzerinde (−2, 5), (−1, 0), (0, −3), (1, −4), (2, −3), (3, 0), (4, 5) noktaları işaretli; en alttaki (1, −4) noktası kırmızı.](gorsel/ayt-matematik/02-01-tablo-grafik.svg "Tablodaki değerler 1'in iki yanında aynı sırayla tekrar ediyor: 0 ile 2'de −3, −1 ile 3'te 0. Grafik x = 1 doğrusuna göre simetriktir.")

Tablodan üç şey okunur:

- Grafik bir **doğru değil**, U biçiminde bir eğridir.
- Değerler $x = 1$'in iki yanında **simetrik** tekrar ediyor; en alçak nokta $(1, -4)$'tür. Bu noktaya **tepe noktası** denir (sonraki derste nasıl bulunduğunu göreceksin).
- $f(0) = -3$: grafik y eksenini $(0, -3)$ noktasında keser. $-3$, kuraldaki sabit terim $c$'dir.

**Kural.** $f = \{(x, y) : y = ax^2 + bx + c,\ a \neq 0\}$ kümesinin elemanlarının analitik düzlemde oluşturduğu grafiğe **parabol** denir. Her parabolde

$$f(0) = a \cdot 0^2 + b \cdot 0 + c = c$$

olduğu için parabol **y eksenini $(0, c)$ noktasında** keser.

Bir noktanın parabolün üzerinde olması, koordinatlarının kuralı sağlaması demektir: $(p, q)$ noktası grafikteyse $f(p) = q$'dur.

**Örnek 3.** $f(x) = x^2 - 3x + m$ parabolü $(2, 1)$ noktasından geçiyorsa $f(2) = 1$: $4 - 6 + m = 1$, $m = 3$.

## Kolların yönü: $a$'nın işareti

**Örnek.** $g(x) = -x^2 + 4x$ için tablo:

| $x$ | $0$ | $1$ | $2$ | $3$ | $4$ |
|---|---|---|---|---|---|
| $g(x)$ | $0$ | $3$ | $4$ | $3$ | $0$ |

Bu kez değerler önce artıyor, $x = 2$'de en büyük olup sonra azalıyor. Grafik ters çevrilmiş bir U'dur.

![İki küçük koordinat düzlemi. Solda yukarı açılan mavi parabol, yanında a > 0, kollar yukarı yazıyor. Sağda aşağı açılan yeşil parabol, yanında a < 0, kollar aşağı yazıyor.](gorsel/ayt-matematik/02-01-kollar.svg "Soldaki y = x² − 2x − 3, sağdaki y = −x² + 4x. Kolların yönünü yalnızca x²'nin katsayısı belirler.")

**Kural.**

| $a$ | Kollar | Grafiğin özel noktası |
|---|---|---|
| $a > 0$ | yukarı doğru (U) | en alçak nokta: fonksiyonun en küçük değeri |
| $a < 0$ | aşağı doğru (ters U) | en yüksek nokta: fonksiyonun en büyük değeri |

Neden? $|x|$ büyüdükçe $ax^2$ terimi $bx + c$'den çok daha hızlı büyür ve işaretini $a$ belirler. $a > 0$ ise iki uçta da $f(x)$ çok büyük pozitif, $a < 0$ ise çok büyük negatif olur.

## Kolların açıklığı: $|a|$

**Örnek.** $y = 3x^2$, $y = x^2$ ve $y = \frac{1}{3}x^2$ parabollerinde $x = 1$ için $y$ değerleri $3$, $1$ ve $\frac{1}{3}$'tür. Aynı $x$'te $3x^2$ en yükseğe çıkar, yani kolları y eksenine en yakın (en dar) olan $y = 3x^2$'dir.

![Aynı eksenlerde orijinden geçen beş parabol. Yukarı açılanlar: en dar kırmızı y = 3x², ortada mavi y = x², en geniş yeşil y = ⅓x². Aşağı açılanlar: dar gri y = −3x², geniş kahverengi y = −x².](gorsel/ayt-matematik/02-01-aciklik.svg "Katsayının mutlak değeri büyüdükçe kollar y eksenine yaklaşır. y = −3x² ile y = 3x² aynı açıklıktadır, yalnızca yönleri terstir.")

**Kural.** $f(x) = ax^2$ parabolünün kolları **$|a|$ arttıkça birbirine yaklaşır** (daralır), $|a|$ azaldıkça açılır. Grafikten katsayı sıralarken iki adım izle:

1. **İşaret:** Kolları yukarı olanların katsayısı pozitif, aşağı olanlarınki negatiftir. Her pozitif, her negatiften büyüktür.
2. **Açıklık:** Yukarı açılanlarda daha dar olanın katsayısı **daha büyüktür**. Aşağı açılanlarda daha dar olanın katsayısı **daha küçüktür** (çünkü $-3 < -1$).

**Örnek 2.** Yukarıdaki şekildeki beş katsayının sıralaması: $-3 < -1 < \frac{1}{3} < 1 < 3$. Dikkat: aşağı açılanlardan dar olan ($-3$) en küçüktür.

## Grafikten katsayı bulmak

**Örnek.** $f(x) = ax^2 + bx + c$ parabolü $(0, -2)$, $(1, 0)$ ve $(2, 4)$ noktalarından geçiyor. $f(x)$'i bulalım.

- $(0, -2)$: $f(0) = c = -2$.
- $(1, 0)$: $a + b - 2 = 0$, yani $a + b = 2$.
- $(2, 4)$: $4a + 2b - 2 = 4$, yani $2a + b = 3$.

İkinci denklemden birinciyi çıkar: $a = 1$, $b = 1$. Sonuç $f(x) = x^2 + x - 2$. Kontrol: $f(2) = 4 + 2 - 2 = 4$. Doğru.

**Kural.** Grafikten bilinmeyen katsayı bulmanın sırası:

1. y eksenini kestiği noktadan $c$'yi oku.
2. Diğer her nokta için $f(p) = q$ denklemini yaz.
3. Denklem sistemini çöz; sonucu bir noktada kontrol et.

Grafik yalnızca şekil olarak verilmişse işaretleri de okunabilir: kollar yukarıysa $a > 0$, y eksenini pozitif tarafta kesiyorsa $c > 0$, orijinden geçiyorsa $c = 0$.

## ÖSYM tuzakları

> **$a \neq 0$ şartını unutmak:** "$f(x) = (m - 2)x^2 + 4x$ ikinci dereceden fonksiyondur" diyorsa $m \neq 2$ yazılmalıdır. Kolları aşağı denirse $m - 2 < 0$, yani $m < 2$ olur.

> **Negatif sayının karesinde işaret:** $f(x) = -x^2$ için $f(-3) = -(-3)^2 = -9$'dur, $+9$ değil. Önce kare, sonra önündeki eksi.

> **Aşağı açılanlarda sıralamayı ters kurmak:** $y = -3x^2$, $y = -x^2$'den daha dardır ama katsayısı daha **küçüktür**. "Dar olan büyük" kuralı yalnızca yukarı açılanlarda geçerlidir; genel kural $|a|$ ile kurulur.

> **$c$'yi x ekseninde aramak:** $c$, grafiğin **y eksenini** kestiği yerdir. x eksenini kestiği noktalar $f(x) = 0$ denkleminin kökleridir.

## Kendini dene

### Soru 1
$f(x) = (m + 1)x^{m - 1} + 3x - 4$ ikinci dereceden bir değişkenli fonksiyon olduğuna göre $f(-1)$ kaçtır?

A) $-11$
B) $-4$
C) $-3$
D) $3$
E) $4$

**Cevap:** C
**Çözüm:** İkinci dereceden olması için $x$'in en büyük kuvveti $2$ olmalı: $m - 1 = 2$, $m = 3$. Katsayı $m + 1 = 4 \neq 0$; $f(x) = 4x^2 + 3x - 4$ ve $f(-1) = 4 - 3 - 4 = -3$. $(-1)^2$'yi $-1$ alan $-11$, $f(0)$'ı hesaplayan $-4$, $3x$ teriminin işaretini kaçıran $3$ bulur; $4$, $x^2$'nin katsayısıdır.

### Soru 2
$f(x) = ax^2 + bx + c$ fonksiyonunun grafiğinin kolları aşağı doğrudur ve grafik y eksenini pozitif tarafta kesmektedir.

Buna göre $a$ ve $c$'nin işaretleri için aşağıdakilerden hangisi doğrudur?

A) $a > 0$, $c > 0$
B) $a > 0$, $c < 0$
C) $a < 0$, $c < 0$
D) $a < 0$, $c > 0$
E) $a < 0$, $c = 0$

**Cevap:** D
**Çözüm:** Kollar aşağıysa $a < 0$. Grafik y eksenini $(0, c)$'de keser; kesim pozitif taraftaysa $c > 0$. $c = 0$ grafiğin orijinden geçtiği durumdur; $a > 0$ kolları yukarı olan parabollere aittir.

### Soru 3
$f(x) = x^2 + bx + c$ parabolü $(0, 4)$ ve $(2, 0)$ noktalarından geçmektedir.

Buna göre $f(3)$ kaçtır?

A) $0$
B) $1$
C) $4$
D) $7$
E) $25$

**Cevap:** B
**Çözüm:** $f(0) = c = 4$. $f(2) = 4 + 2b + 4 = 0$, yani $b = -4$. $f(x) = x^2 - 4x + 4$ ve $f(3) = 9 - 12 + 4 = 1$. $0$, $f(2)$'dir; $4$, $c$'dir; $b$'yi $+4$ alan $f(3) = 9 + 12 + 4 = 25$ bulur.

## Özet kartı

- $f(x) = ax^2 + bx + c$, $a \neq 0$: ikinci dereceden fonksiyon; grafiği parabol.
- Parabol y eksenini $(0, c)$'de keser; $(p, q)$ grafikteyse $f(p) = q$.
- $a > 0$: kollar yukarı, en alçak nokta var. $a < 0$: kollar aşağı, en yüksek nokta var.
- $|a|$ büyüdükçe kollar daralır (y eksenine yaklaşır).
- Sıralama: önce işaret, sonra $|a|$; aşağı açılanlardan dar olanın katsayısı daha küçüktür.
- Katsayı bulma: $c$'yi y ekseninden oku, diğer noktalarla denklem kur.

## Sonraki adım

Alıştırmaya geç (aşağıdaki düğme). Sonraki ders **Parabolün Tepe Noktası, Simetri Ekseni ve Görüntü Kümesi**: tablodaki simetriyi ve en alçak noktayı hesapla bulacaksın; $r = -\frac{b}{2a}$ formülü bu derste gördüğün simetriden çıkar.
