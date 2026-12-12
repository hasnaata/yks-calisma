---
baslik: Riemann Toplamı
ders: ayt-matematik
sure: 25 dk
kaynak: MEBİ Konu Özeti 91e8f500a1
guncelleme: 2026-12-12
---
# Riemann Toplamı

<div class="giris" dir="rtl" lang="ar">

**الدرس ده عن إيه؟** عن إزاي نحسب تقريبًا المساحة اللي تحت منحنى دالة، لما نقسّم الفترة لأجزاء صغيرة ونحط على كل جزء مستطيل.

- هتعرف يعني إيه تقسيم (bölüntü) للفترة، وإزاي تحسب عرض كل جزء Δx.
- هتحسب مجموع ريمان (Riemann toplamı)، وكمان المجموع الأدنى (alt toplam) والمجموع الأعلى (üst toplam).
- هتشوف إن كل ما عدد الأجزاء يكبر، المجموع بيقرّب من المساحة الحقيقية، والنهاية دي اسمها التكامل المحدود (belirli integral).

**ليه مهم؟** ده الأساس اللي بيتبني عليه التكامل المحدود وحساب المساحات، وفي AYT ممكن يجيلك سؤال تحسب فيه مجموع بمستطيلات أو تعرف النهاية دي بتساوي أنهي تكامل.

الحسابات هنا جمع وضرب بسيط، المهم تختار النقطة الصح في كل جزء.

</div>

**Bu dersin sonunda:** bir aralığı eşit parçalara bölüp sol uç, sağ uç ya da orta nokta ile Riemann toplamını hesaplayabilecek, alt ve üst toplamı ayırabilecek ve $\lim\limits_{n\to\infty}\sum$ biçimindeki bir ifadenin hangi belirli integrale eşit olduğunu okuyabileceksin.

> **AYT'de yeri:** Riemann toplamı genellikle belirli integral sorusunun girişidir. Doğrudan gelen kalıplar: "$[a, b]$ aralığı $n$ eşit parçaya bölünüyor, sağ uç noktalarla hesaplanan Riemann toplamı kaçtır?", "alt toplam ile üst toplam arasındaki fark kaçtır?", "verilen limit hangi integrale eşittir?" ve hız ya da debi tablosundan toplam yol veya su miktarını tahmin etme.

## Önce hatırla

<details><summary>Değişken değiştirme yönteminden: $\int 2x\,(x^2 + 3)^4\,dx$ integralini bul.</summary>
$u = x^2 + 3$ dersek $du = 2x\,dx$ olur. İntegral $\int u^4\,du = \frac{u^5}{5} + c$ biçimine döner. $u$ yerine $x^2 + 3$ yazılır: $\frac{(x^2 + 3)^5}{5} + c$.
</details>

<details><summary>Diferansiyel kavramından: $d(x^3 + 2x)$ ifadesi neye eşittir?</summary>
Diferansiyel, türevin $dx$ ile çarpımıdır: $d(x^3 + 2x) = (3x^2 + 2)\,dx$.
</details>

## Eğrinin altındaki alan problemi

Dikdörtgenin, üçgenin, yamuğun alanını hesaplayabiliyorsun. Peki $y = x^2$ eğrisi, x ekseni ve $x = 2$ doğrusu arasında kalan bölgenin alanı kaçtır? Kenarlardan biri eğri olduğu için hazır bir formül yok.

Fikir basit: bölgeyi ince **dikdörtgenlerle** doldur, dikdörtgenlerin alanlarını topla. Dikdörtgenler inceldikçe toplam, gerçek alana yaklaşır. Bu yöntemi Alman matematikçi **Bernhard Riemann** (1826–1866) kesin bir tanıma kavuşturdu. Hannover Krallığı'nda doğan Riemann, Göttingen Üniversitesi'nde Gauss'un öğrencisi oldu; diferansiyel geometri ve karmaşık analizdeki çalışmalarıyla tanınır.

Bu derste $f(x) \ge 0$ olan fonksiyonlarla çalışıyoruz; grafik x ekseninin altına inerse ne olacağını alan hesabı dersinde göreceksin.

## Bölüntü ve $\Delta x$

**Örnek.** $[1, 7]$ aralığını 3 eşit parçaya bölelim. Aralığın uzunluğu $7 - 1 = 6$, her parçanın genişliği $\Delta x = \frac{6}{3} = 2$. Bölme noktaları:

$$x_0 = 1,\quad x_1 = 3,\quad x_2 = 5,\quad x_3 = 7$$

**Kural.** $a = x_0 < x_1 < x_2 < \dots < x_n = b$ olmak üzere $P = \{x_0, x_1, \dots, x_n\}$ kümesine $[a, b]$ aralığının bir **bölüntüsü** denir. Bölüntü $[a, b]$'yi $n$ tane alt aralığa ayırır. Alt aralıklar eşit olmak zorunda **değildir**; eşitse ortak genişlik

$$\Delta x = \frac{b - a}{n}, \qquad x_k = a + k\,\Delta x$$

olur. Sınav sorularının neredeyse hepsi eşit bölüntü kullanır.

## Riemann toplamı

Her alt aralıktan bir $c_k$ noktası seç. Bu alt aralığın üzerine, genişliği $\Delta x$, yüksekliği $f(c_k)$ olan bir dikdörtgen kur. Dikdörtgenlerin alanları toplamı:

$$\Delta x \cdot f(c_1) + \Delta x \cdot f(c_2) + \dots + \Delta x \cdot f(c_n) = \sum_{k=1}^{n} \Delta x \cdot f(c_k)$$

Bu toplama $f$ fonksiyonunun $[a, b]$ aralığına ait bir **Riemann toplamı** denir. $c_k$ alt aralığın içinde herhangi bir nokta olabilir: sol uç, sağ uç, orta nokta ya da başka bir nokta.

![Bir eğrinin altında üç dikdörtgen. Aralık a = x₀, x₁, x₂, b = x₃ noktalarıyla eşit olmayan üç parçaya bölünmüş. Her parçada kırmızı bir c noktası seçilmiş; dikdörtgenin yüksekliği eğrinin o noktadaki değeri f(c₁), f(c₂), f(c₃).](gorsel/ayt-matematik/21-01-bolunti.svg "Her dikdörtgenin üst kenarı eğriye seçilen c noktasında değer. Parçaların genişliği farklı olabilir.")

**Örnek.** $f(x) = x^2$ fonksiyonu için $[0, 2]$ aralığını 4 eşit parçaya bölelim: $\Delta x = \frac{2 - 0}{4} = 0{,}5$. Alt aralıklar $[0;\ 0{,}5]$, $[0{,}5;\ 1]$, $[1;\ 1{,}5]$, $[1{,}5;\ 2]$.

| $c_k$ seçimi | Seçilen noktalar | Toplam |
|---|---|---|
| Sol uç | $0;\ 0{,}5;\ 1;\ 1{,}5$ | $0{,}5\,(0 + 0{,}25 + 1 + 2{,}25) = 1{,}75$ |
| Sağ uç | $0{,}5;\ 1;\ 1{,}5;\ 2$ | $0{,}5\,(0{,}25 + 1 + 2{,}25 + 4) = 3{,}75$ |
| Orta nokta | $0{,}25;\ 0{,}75;\ 1{,}25;\ 1{,}75$ | $0{,}5\,(0{,}0625 + 0{,}5625 + 1{,}5625 + 3{,}0625) = 2{,}625$ |

Üçü de bir Riemann toplamıdır ve üçü de aynı alanın tahminidir. İşlemi kısaltmak için $\Delta x$'i ortak paranteze al: önce yükseklikleri topla, sonra bir kez $\Delta x$ ile çarp.

## Alt toplam ve üst toplam

Her alt aralıkta $f(c_k)$, o aralıktaki **en küçük** değer seçilirse dikdörtgenlerin hepsi eğrinin altında kalır. Bu toplama **Riemann alt toplamı** denir. $f(c_k)$, her aralıktaki **en büyük** değer seçilirse dikdörtgenler eğriyi aşar; bu toplama **Riemann üst toplamı** denir. Eğrinin altındaki gerçek alan $A$ ise

$$\text{alt toplam} \le A \le \text{üst toplam}$$

![İki grafik yan yana, ikisinde de y = x² eğrisi ve 0 ile 2 arası dört dikdörtgen. Solda mavi dikdörtgenler eğrinin altında kalıyor, başlık Alt toplam = 1,75. Sağda kırmızı dikdörtgenler eğrinin üstüne taşıyor, başlık Üst toplam = 3,75.](gorsel/ayt-matematik/21-01-alt-ust.svg "Artan fonksiyonda en küçük değer sol uçta, en büyük değer sağ uçta. Gerçek alan 1,75 ile 3,75 arasındadır.")

En küçük ve en büyük değerin nerede olduğunu fonksiyonun artıp azalmasına bakarak bulursun:

| Fonksiyon $[a, b]$'de | Alt toplamda $c_k$ | Üst toplamda $c_k$ |
|---|---|---|
| Artan | Sol uç | Sağ uç |
| Azalan | Sağ uç | Sol uç |
| Artıp azalan | Her alt aralığa ayrı bak | Her alt aralığa ayrı bak |

**Örnek (azalan).** $f(x) = 10 - x^2$ için $[0, 3]$ aralığı 3 eşit parçaya bölünsün, $\Delta x = 1$. $f$ bu aralıkta azalandır. Üst toplam sol uçlarla: $1 \cdot (f(0) + f(1) + f(2)) = 10 + 9 + 6 = 25$. Alt toplam sağ uçlarla: $f(1) + f(2) + f(3) = 9 + 6 + 1 = 16$.

**Örnek (artıp azalan).** $f(x) = x^2$ için $[-2, 1]$ aralığı 3 eşit parçaya bölünsün: $[-2, -1]$, $[-1, 0]$, $[0, 1]$. $f$, $x = 0$'a kadar azalır, sonra artar. En küçük değerler $f(-1) = 1$, $f(0) = 0$, $f(0) = 0$; alt toplam $1 + 0 + 0 = 1$. En büyük değerler $f(-2) = 4$, $f(-1) = 1$, $f(1) = 1$; üst toplam $4 + 1 + 1 = 6$.

### Kısa yol: üst toplam ile alt toplamın farkı

Artan bir fonksiyonda eşit bölüntü için üst toplam $f(x_1), \dots, f(x_n)$, alt toplam $f(x_0), \dots, f(x_{n-1})$ değerlerini kullanır. Ortadaki terimler sadeleşir, yalnızca uçlar kalır:

$$\text{üst} - \text{alt} = \Delta x \cdot \big(f(b) - f(a)\big)$$

Azalan fonksiyonda aynı fark $\Delta x \cdot \big(f(a) - f(b)\big)$ olur. $x^2$ örneğinde: $0{,}5 \cdot (4 - 0) = 2$; gerçekten $3{,}75 - 1{,}75 = 2$.

## Parça sayısı arttıkça

Parça sayısını artırırsan dikdörtgenler incelir; alt toplam büyür, üst toplam küçülür ve ikisi de gerçek alana yaklaşır.

![İki grafik yan yana, y = x² eğrisi 0 ile 2 arasında. Solda 4 parça: mavi alt toplam dikdörtgenlerinin üstünde kırmızı şeritler büyük, başlık n = 4: fark 2. Sağda 16 parça: kırmızı şeritler çok ince, başlık n = 16: fark 0,5.](gorsel/ayt-matematik/21-01-yakinlasma.svg "Kırmızı şeritler üst toplamın alt toplamdan fazlasıdır. Parça sayısı 4 katına çıkınca bu fark 4'te birine iner.")

| $n$ | Alt toplam | Üst toplam | Fark |
|---|---|---|---|
| $4$ | $1{,}75$ | $3{,}75$ | $2$ |
| $8$ | $2{,}1875$ | $3{,}1875$ | $1$ |
| $16$ | $2{,}421875$ | $2{,}921875$ | $0{,}5$ |
| $100$ | $2{,}6268$ | $2{,}7068$ | $0{,}08$ |

İki toplam da aynı sayıya sıkışıyor: $\frac{8}{3} \approx 2{,}667$. Bu, eğrinin altındaki gerçek alandır.

## Limit: belirli integral

**Örnek.** $f(x) = 2x$ için $[0, 3]$ aralığını $n$ eşit parçaya böl ve sağ uç noktalarla toplamı yaz.

$\Delta x = \frac{3}{n}$, $c_k = \frac{3k}{n}$, $f(c_k) = \frac{6k}{n}$:

$$S_n = \sum_{k=1}^{n} \frac{3}{n} \cdot \frac{6k}{n} = \frac{18}{n^2} \sum_{k=1}^{n} k = \frac{18}{n^2} \cdot \frac{n(n+1)}{2} = \frac{9(n+1)}{n}$$

Burada dizilerden bildiğin $1 + 2 + \dots + n = \frac{n(n+1)}{2}$ toplam formülü kullanıldı. $n = 3$ için $S_3 = 12$, $n = 30$ için $S_{30} = 9{,}3$; $n \to \infty$ iken $\frac{n+1}{n} \to 1$, yani $S_n \to 9$.

Kontrol: bölge, tabanı $3$ ve yüksekliği $f(3) = 6$ olan bir dik üçgendir; alanı $\frac{3 \cdot 6}{2} = 9$. Limit, alanın tam değerini verdi.

**Kural.** $f$, $[a, b]$ aralığında sürekli ise parça sayısı sonsuza giderken Riemann toplamının limiti vardır ve bu limite $f$'nin $[a, b]$ aralığındaki **belirli integrali** denir:

$$\int_a^b f(x)\,dx = \lim_{n \to \infty} \sum_{k=1}^{n} \Delta x \cdot f(c_k)$$

$f(x) \ge 0$ ise bu sayı, $y = f(x)$ eğrisi ile x ekseni arasında, $x = a$ ve $x = b$ doğrularıyla sınırlı bölgenin alanıdır. $\int$ işareti uzatılmış bir S harfidir ("toplam"), $dx$ ise küçülen $\Delta x$'i hatırlatır.

### Limitten integrali okumak

Eşit bölüntü ve sağ uç noktalarla $\Delta x = \frac{b - a}{n}$ ve $c_k = a + k\,\frac{b - a}{n}$ olur. Bir limitten integrali okumak için bu iki parçayı bul:

**Örnek.** $\displaystyle \lim_{n\to\infty} \sum_{k=1}^{n} \frac{2}{n}\left(1 + \frac{2k}{n}\right)^3$ hangi integraldir?

- $\Delta x = \frac{2}{n}$, yani $b - a = 2$.
- $c_k = 1 + \frac{2k}{n} = a + k\,\Delta x$, yani $a = 1$, $b = 3$.
- Yükseklik $c_k^3$, yani $f(x) = x^3$.

Sonuç: $\displaystyle \int_1^3 x^3\,dx$. (Aynı limiti $f(x) = (1 + x)^3$ ve $[0, 2]$ ile de okuyabilirsin: $\int_0^2 (1 + x)^3\,dx$ aynı sayıdır, çünkü bölge yalnızca 1 birim kaydırılmıştır. Sorularda seçeneklerden yalnızca biri bu biçimlerden birine uyar.)

Belirli integralin değerini dikdörtgen toplamadan, ters türevle nasıl bulacağını bir sonraki derste öğreneceksin.

## ÖSYM tuzakları

> **$\Delta x$ ile çarpmayı unutmak:** Riemann toplamı yüksekliklerin değil, **alanların** toplamıdır. $\Delta x = 0{,}5$ iken yükseklikleri toplayıp bırakan, sonucu 2 katı bulur.

> **Sol uç ile sağ ucu karıştırmak:** $n$ parça için sol uçlar $x_0, \dots, x_{n-1}$; sağ uçlar $x_1, \dots, x_n$'dir. Tablodaki bütün değerleri (hem $x_0$ hem $x_n$) toplayan bir dikdörtgen fazla sayar.

> **Alt toplam her zaman sol uç sanmak:** Bu yalnızca artan fonksiyonda doğrudur. Azalan fonksiyonda alt toplam sağ uçlarla bulunur; artıp azalan fonksiyonda en küçük değer bir alt aralığın içinde (tepe noktasında) olabilir.

> **$\Delta x$'i yanlış bölmek:** $[-1, 5]$ aralığı 4 parçaya bölünürse $\Delta x = \frac{5 - (-1)}{4} = 1{,}5$ olur; $\frac{5}{4}$ değil.

> **Limitte $a$'yı kaçırmak:** $c_k = 1 + \frac{2k}{n}$ ise alt sınır $0$ değil $1$'dir; $\frac{2k}{n}$'nin önündeki sayı aralığın başlangıcıdır.

## Kendini dene

### Soru 1
$f(x) = x + 1$ fonksiyonu için $[0, 4]$ aralığı 4 eşit alt aralığa bölünüyor. Her alt aralığın **sol uç noktası** kullanılarak hesaplanan Riemann toplamı kaçtır?

A) $8$
B) $10$
C) $12$
D) $14$
E) $16$

**Cevap:** B
**Çözüm:** $\Delta x = 1$, sol uçlar $0, 1, 2, 3$: $1 \cdot (1 + 2 + 3 + 4) = 10$. Sağ uçlarla ($1, 2, 3, 4$) hesaplayan $14$, orta noktalarla hesaplayan $12$ bulur.

### Soru 2
$f(x) = 9 - x^2$ fonksiyonu için $[0, 3]$ aralığı 3 eşit alt aralığa bölünüyor. $f$'nin bu bölüntüye göre **üst toplamı** kaçtır?

A) $13$
B) $17$
C) $18$
D) $22$
E) $26$

**Cevap:** D
**Çözüm:** $f$, $[0, 3]$'te azalandır; her aralıkta en büyük değer sol uçtadır. $\Delta x = 1$: $f(0) + f(1) + f(2) = 9 + 8 + 5 = 22$. Sağ uçları alan $8 + 5 + 0 = 13$ bulur; bu alt toplamdır.

### Soru 3
$$\lim_{n\to\infty} \sum_{k=1}^{n} \frac{2}{n} \left(\frac{2k}{n}\right)^3$$

limiti aşağıdaki integrallerden hangisine eşittir?

A) $\displaystyle\int_0^1 x^3\,dx$
B) $\displaystyle\int_0^2 2x^3\,dx$
C) $\displaystyle\int_0^2 x^3\,dx$
D) $\displaystyle\int_0^1 8x^3\,dx$
E) $\displaystyle\int_0^4 x^3\,dx$

**Cevap:** C
**Çözüm:** $\Delta x = \frac{2}{n}$, yani $b - a = 2$; $c_k = 0 + k \cdot \frac{2}{n}$, yani $a = 0$, $b = 2$; yükseklik $c_k^3$, yani $f(x) = x^3$. B, $\Delta x$'teki $2$'yi fonksiyona da katar; A ve D ise aralığı $[0, 1]$ sanar.

## Özet kartı

- Bölüntü: $a = x_0 < x_1 < \dots < x_n = b$; eşit bölüntüde $\Delta x = \frac{b - a}{n}$, $x_k = a + k\,\Delta x$.
- Riemann toplamı: $\sum \Delta x \cdot f(c_k)$; $c_k$ alt aralıkta herhangi bir nokta.
- Alt toplam en küçük, üst toplam en büyük değerlerle; alt $\le$ alan $\le$ üst.
- Artan: alt = sol uç, üst = sağ uç. Azalan: tersi. Fark $= \Delta x \cdot |f(b) - f(a)|$.
- $n \to \infty$ iken toplamın limiti belirli integraldir: $\int_a^b f(x)\,dx$.
- Limitten okuma: $\Delta x = \frac{b-a}{n}$, $c_k = a + k\,\Delta x$, yükseklik $f(c_k)$.

## Sonraki adım

Alıştırmaya geç (aşağıdaki düğme). Sonraki ders **Belirli İntegral Kavramı**: bugün limitle bulduğun $9$ ve $\frac{8}{3}$ değerlerini, ters türev $F$ ile $F(b) - F(a)$ hesaplayarak birkaç satırda bulacaksın.
