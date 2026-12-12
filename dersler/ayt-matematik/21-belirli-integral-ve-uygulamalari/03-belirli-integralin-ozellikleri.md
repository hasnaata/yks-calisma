---
baslik: Belirli İntegralin Özellikleri
ders: ayt-matematik
sure: 25 dk
kaynak: MEBİ Konu Özeti 1ea00a6e23
guncelleme: 2026-12-12
---
# Belirli İntegralin Özellikleri

<div class="giris" dir="rtl" lang="ar">

**الدرس ده عن إيه؟** عن خواص التكامل المحدود (belirli integral): قواعد صغيرة بتخلّيك تحسب أسرع، أو تلاقي تكامل مجهول من تكاملات معروفة.

- هتعرف إن لو الحد الأدنى (alt sınır) والحد الأعلى (üst sınır) متساويين النتيجة صفر، ولو بدّلتهم الإشارة بتتعكس.
- هتتعلم تقسم الفترة عند نقطة c، وتطلّع الثابت برّه التكامل، وتفصل تكامل المجموع والفرق.
- هتحسب تكامل الدالة المجزأة (parçalı fonksiyon) ودالة القيمة المطلقة (mutlak değer) بإنك تقسم عند النقطة اللي القاعدة بتتغير عندها.

**ليه مهم؟** أسئلة AYT كتير بتديك قيم تكاملات وتطلب تكامل تاني منها، أو تديك دالة مجزأة، والخواص دي هي الحل.

كل الخواص دي طالعة من القاعدة اللي إنت عارفها: قيمة الدالة الأصلية عند الحد الأعلى ناقص قيمتها عند الحد الأدنى، فهتلاقيها منطقية وسهلة.

</div>

**Bu dersin sonunda:** belirli integralin beş özelliğini kullanarak verilen integrallerden yenisini bulabilecek, parçalı ve mutlak değerli fonksiyonların belirli integralini kuralın değiştiği noktadan bölerek hesaplayabileceksin.

> **AYT'de yeri:** Sık gelen kalıplar: "$\int_1^5 f(x)\,dx = 7$ ve $\int_3^5 f(x)\,dx = 2$ ise $\int_1^3 f(x)\,dx$ kaçtır?", "$\int_0^2 \big(3f(x) - 2\big)\,dx$ kaçtır?", "parçalı tanımlı $f$ için $\int_0^4 f(x)\,dx$ kaçtır?", "$\int_0^3 |x - 1|\,dx$ kaçtır?".

## Önce hatırla

<details><summary>Belirli integral kavramından: $\int_0^2 (3x^2 + 1)\,dx$ kaçtır?</summary>
Ters türev $x^3 + x$: $F(2) - F(0) = (8 + 2) - 0 = 10$.
</details>

<details><summary>Belirli integral kavramından: $g(x) = \int_2^x (t^2 + 3)\,dt$ ise $g(2)$ ve $g'(1)$ kaçtır?</summary>
Alt ve üst sınır aynı olunca integral sıfırdır: $g(2) = 0$. Üst sınır $x$ olduğundan $g'(x) = x^2 + 3$, yani $g'(1) = 4$.
</details>

## Bütün özelliklerin kaynağı

Bu dersteki her özellik tek bir kuraldan çıkar: $F' = f$ ise

$$\int_a^b f(x)\,dx = F(b) - F(a)$$

Aşağıda $f$ ve $g$, ilgili aralıkta integrallenebilir fonksiyonlardır. Her özellikte önce bir örnek, sonra kural var.

## I. Sınırlar eşitse integral sıfırdır

**Örnek.** $\int_3^3 (x^2 + 5x)\,dx$ için hiç hesap gerekmez: $F(3) - F(3) = 0$.

**Kural.**

$$\int_a^a f(x)\,dx = 0$$

Genişliği sıfır olan bir aralıkta alan da sıfırdır.

## II. Sınırlar yer değiştirirse işaret değişir

**Örnek.** $2x$'in ters türevi $x^2$:

$$\int_1^3 2x\,dx = 9 - 1 = 8, \qquad \int_3^1 2x\,dx = 1 - 9 = -8$$

**Kural.**

$$\int_b^a f(x)\,dx = -\int_a^b f(x)\,dx$$

Sebebi: $F(a) - F(b) = -\big(F(b) - F(a)\big)$.

## III. Aralığı bir noktadan bölmek

**Örnek.** $\int_0^3 2x\,dx = 9$ idi. Aralığı $c = 1$ noktasından bölelim:

$$\int_0^1 2x\,dx = 1 - 0 = 1, \qquad \int_1^3 2x\,dx = 9 - 1 = 8$$

Toplam $1 + 8 = 9$: parçaların integrali, bütünün integralini verir.

![Koordinat düzleminde y = 2x doğrusu. 0 ile 1 arasında doğrunun altındaki küçük üçgen mavi boyalı, içinde 1 yazıyor. 1 ile 3 arasındaki yamuk yeşil boyalı, içinde 8 yazıyor. x = 1'de kesikli sarı çizgi, yanında c = 1.](gorsel/ayt-matematik/21-03-bolme.svg "Mavi ve yeşil parçaların toplamı 9, yani bütün üçgenin alanı.")

**Kural.** $a < c < b$ olmak üzere

$$\int_a^b f(x)\,dx = \int_a^c f(x)\,dx + \int_c^b f(x)\,dx$$

Sebebi: $\big(F(c) - F(a)\big) + \big(F(b) - F(c)\big) = F(b) - F(a)$; $F(c)$ sadeleşir.

**Kullanım.** $\int_1^5 f(x)\,dx = 7$ ve $\int_3^5 f(x)\,dx = 2$ ise

$$\int_1^3 f(x)\,dx = \int_1^5 f(x)\,dx - \int_3^5 f(x)\,dx = 7 - 2 = 5$$

> **Not:** Aynı sadeleşme $c$ aralığın dışında olsa da çalışır; II. özellikle birlikte kullanınca sınırları istediğin gibi zincirleyebilirsin: $\int_a^c + \int_c^b = \int_a^b$. Soruda verilen bir integral ters sınırlıysa önce işaretini çevir.

## IV ve V. Sabit çarpan, toplam ve fark

**Örnek.** $\int_0^2 f(x)\,dx = 5$ ve $\int_0^2 g(x)\,dx = 3$ olsun.

$$\int_0^2 \big(2f(x) - 3g(x)\big)\,dx = 2\cdot 5 - 3\cdot 3 = 1$$

Sabit bir terim de olabilir: $\int_0^2 \big(f(x) + 4\big)\,dx = 5 + \int_0^2 4\,dx = 5 + 4\cdot 2 = 13$.

**Kural.** $k \in \mathbb{R}$ olmak üzere

$$\int_a^b k\cdot f(x)\,dx = k\cdot\int_a^b f(x)\,dx$$

$$\int_a^b \big(f(x) \pm g(x)\big)\,dx = \int_a^b f(x)\,dx \pm \int_a^b g(x)\,dx$$

Sabit fonksiyonun integrali taban çarpı yüksekliktir: $\int_a^b k\,dx = k\,(b - a)$.

> **Dikkat:** Çarpım için böyle bir kural **yoktur**. $f(x) = g(x) = x$ ve $[0, 1]$ aralığında $\int_0^1 x\cdot x\,dx = \frac{1}{3}$, ama $\int_0^1 x\,dx \cdot \int_0^1 x\,dx = \frac{1}{2}\cdot\frac{1}{2} = \frac{1}{4}$.

**Özelliklerin birlikte kullanımı.** $\int_1^2 (x^2 + 1)\,dx + \int_2^1 (x^2 - 1)\,dx$ toplamında ikinci integralin sınırlarını çevir, sonra iki integrali birleştir:

$$\int_1^2 (x^2 + 1)\,dx - \int_1^2 (x^2 - 1)\,dx = \int_1^2 2\,dx = 2\cdot(2 - 1) = 2$$

Kareli terimler hiç hesaplanmadan sadeleşti.

## Parçalı fonksiyonun integrali

**Örnek.**

$$f(x) = \begin{cases} x^2, & x < 2 \\ 6 - x, & x \ge 2 \end{cases}$$

ise $\int_0^4 f(x)\,dx$ kaçtır?

$[0, 4]$ aralığında kural $x = 2$'de değişir. Aralığı oradan böl ve her parçada o parçanın kuralını kullan:

$$\int_0^2 x^2\,dx = \frac{8}{3}, \qquad \int_2^4 (6 - x)\,dx = \Big[6x - \frac{x^2}{2}\Big]_2^4 = 16 - 10 = 6$$

$$\int_0^4 f(x)\,dx = \frac{8}{3} + 6 = \frac{26}{3}$$

![Koordinat düzleminde 0 ile 2 arasında y = x² eğrisi, 2 ile 4 arasında y = 6 − x doğrusu. Eğrinin altı mavi boyalı, içinde 8/3; doğrunun altı yeşil boyalı, içinde 6. x = 2'de kesikli sarı çizgi.](gorsel/ayt-matematik/21-03-parcali.svg "Kesikli çizgi, kuralın değiştiği nokta. Her renk kendi kuralıyla hesaplanır.")

**Kural.** $f(x) = g(x)$ ($x < c$ için), $f(x) = h(x)$ ($x \ge c$ için) ve $a \le c \le b$ ise

$$\int_a^b f(x)\,dx = \int_a^c g(x)\,dx + \int_c^b h(x)\,dx$$

Aralık kuralın değiştiği noktayı içermiyorsa bölmeye gerek yoktur: o aralıktaki tek kuralı kullanırsın.

## Mutlak değerli fonksiyonun integrali

Mutlak değer de parçalı bir fonksiyondur. Önce içini sıfır yapan noktayı bul, sonra iki kurala ayır.

**Örnek.** $\int_0^3 |x - 1|\,dx$.

$x - 1 = 0$ noktası $x = 1$. $x < 1$ iken $|x - 1| = 1 - x$, $x \ge 1$ iken $|x - 1| = x - 1$.

$$\int_0^1 (1 - x)\,dx = \Big[x - \frac{x^2}{2}\Big]_0^1 = \frac{1}{2}, \qquad \int_1^3 (x - 1)\,dx = \Big[\frac{x^2}{2} - x\Big]_1^3 = \frac{3}{2} - \left(-\frac{1}{2}\right) = 2$$

$$\int_0^3 |x - 1|\,dx = \frac{1}{2} + 2 = \frac{5}{2}$$

![Koordinat düzleminde V biçimli y = |x − 1| grafiği, tepe noktası 1'de. 0 ile 1 arasında mavi üçgen, içinde 1/2. 1 ile 3 arasında yeşil üçgen, içinde 2.](gorsel/ayt-matematik/21-03-mutlak.svg "İki üçgenin alanını formülle de bulabilirsin: 1 · 1 ÷ 2 ve 2 · 2 ÷ 2.")

Mutlak değeri atlayıp $\int_0^3 (x - 1)\,dx = \frac{3}{2}$ hesaplayan yanılır: sol parçanın katkısı eksi işaretle girer.

![Akış şeması: integral verildi; sınırlar eşitse sonuç 0. Değilse kural aralıkta değişiyor mu? Evetse kırılma noktası c'den iki integrale böl, her parçada F(b) − F(a) hesaplayıp topla. Hayırsa doğrudan F(b) − F(a).](gorsel/ayt-matematik/21-03-adimlar.svg "Parçalı ya da mutlak değerli fonksiyonda önce kırılma noktasını ara.")

## ÖSYM tuzakları

> **Ters sınırı görmemek:** Soruda $\int_6^1 g(x)\,dx = 2$ verilmişse $\int_1^6 g(x)\,dx = -2$'dir. Sınırların sırasına bakmadan toplayan yanlış seçeneğe gider.

> **Sabit terimi $1$ saymak:** $\int_0^3 \big(f(x) + 1\big)\,dx$'te sabit terimin katkısı $1$ değil, $1\cdot(3 - 0) = 3$'tür.

> **Çarpımı ayırmak:** $\int (f\cdot g)\,dx \ne \int f\,dx \cdot \int g\,dx$. Toplam ve fark ayrılır, çarpım ve bölüm ayrılmaz.

> **Parçalı fonksiyonda tek kural:** Aralık kırılma noktasını içeriyorsa tek kuralla integral almak yanlış sonuç verir. Kırılma noktası sınırlardan biriyse bölmeye gerek yoktur.

> **Mutlak değeri düz almak:** $|x - 1|$'in integralinde mutlak değeri yok sayan, eksi bölgedeki parçayı çıkarır ve küçük sonuç bulur.

## Kendini dene

### Soru 1
$$\int_2^5 f(x)\,dx = 4 \quad\text{ve}\quad \int_5^2 g(x)\,dx = 3$$

olduğuna göre $\displaystyle\int_2^5 \big(f(x) + g(x)\big)\,dx$ kaçtır?

A) $-1$
B) $1$
C) $3$
D) $7$
E) $12$

**Cevap:** B
**Çözüm:** Sınırlar ters olduğundan $\int_2^5 g(x)\,dx = -3$. Toplam: $4 + (-3) = 1$. İşareti çevirmeyen $4 + 3 = 7$ bulur; $12$ ise toplamak yerine çarpmaktır.

### Soru 2
$$f(x) = \begin{cases} x^2, & x < 1 \\ 2x + 1, & x \ge 1 \end{cases}$$

olduğuna göre $\displaystyle\int_1^3 f(x)\,dx$ kaçtır?

A) $8$
B) $\frac{26}{3}$
C) $9$
D) $10$
E) $12$

**Cevap:** D
**Çözüm:** $[1, 3]$ aralığının her noktasında $x \ge 1$'dir, bölmeye gerek yok: $\Big[x^2 + x\Big]_1^3 = 12 - 2 = 10$. Yanlış kuralı ($x^2$) kullanan $\frac{26}{3}$, alt sınırı unutan $12$ bulur.

### Soru 3
$$\int_1^2 (x^2 + 3x)\,dx + \int_2^1 (x^2 + x)\,dx$$

ifadesinin değeri kaçtır?

A) $2$
B) $3$
C) $4$
D) $6$
E) $9$

**Cevap:** B
**Çözüm:** İkinci integralin sınırlarını çevirince ifade $\int_1^2 \big((x^2 + 3x) - (x^2 + x)\big)\,dx = \int_1^2 2x\,dx = 4 - 1 = 3$ olur. Sınırı çevirdikten sonra çıkarmak yerine $x$'li terimleri toplayan $\int_1^2 4x\,dx = 6$ bulur; $\int_1^2 2x\,dx$'i $2 \cdot (2 - 1) = 2$ sanan da yanılır.

## Özet kartı

- $\int_a^a f(x)\,dx = 0$; $\int_b^a f(x)\,dx = -\int_a^b f(x)\,dx$.
- $\int_a^b f = \int_a^c f + \int_c^b f$: aralık bir noktadan bölünebilir, parçalar toplanır.
- Sabit çarpan dışarı çıkar; toplam ve fark ayrı integrallere ayrılır. Çarpım ayrılmaz.
- $\int_a^b k\,dx = k\,(b - a)$.
- Parçalı fonksiyon: kuralın değiştiği noktadan böl, her parçada kendi kuralını kullan.
- Mutlak değer: içini sıfır yapan noktadan böl, işaretine göre aç.

## Sonraki adım

Alıştırmaya geç (aşağıdaki düğme). Sonraki ders **Belirli İntegral ile Alan Hesabı**: grafik x ekseninin altına indiğinde integral neden negatif çıkar ve gerçek alanı bulmak için integral nasıl bölünür? Bugünkü bölme özelliği orada da işine yarayacak.
