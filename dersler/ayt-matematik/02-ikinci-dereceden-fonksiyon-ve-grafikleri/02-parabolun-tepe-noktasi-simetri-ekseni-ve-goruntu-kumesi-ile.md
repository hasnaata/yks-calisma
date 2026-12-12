---
baslik: Parabolün Tepe Noktası, Simetri Ekseni ve Görüntü Kümesi ile İlgili Uygulamalar
ders: ayt-matematik
sure: 25 dk
kaynak: MEBİ Konu Özeti 919e6428c4
guncelleme: 2026-12-12
---
# Parabolün Tepe Noktası, Simetri Ekseni ve Görüntü Kümesi ile İlgili Uygulamalar

<div class="giris" dir="rtl" lang="ar">

**الدرس ده عن إيه؟** عن أهم نقطة في القطع المكافئ (parabol): الرأس (tepe noktası)، والخط اللي الرسمة متماثلة حواليه، اللي اسمه محور التماثل (simetri ekseni).

- هتتعلم تحسب إحداثيات الرأس من معاملات الدالة بقانون بسيط، من غير ما ترسم جدول.
- هتعرف إن ارتفاع الرأس هو أكبر أو أصغر قيمة للدالة (en büyük / en küçük değer)، وتكتب منه المدى (görüntü kümesi)، حتى لو المجال (tanım kümesi) فترة (aralık) محدودة.
- هتستخدم المميز (diskriminant) عشان تعرف الرسمة بتقطع محور x في نقطتين ولا بتلمسه (teğet) ولا مبتقطعوش خالص.

**ليه مهم؟** أسئلة أكبر مساحة (en büyük alan) وأكبر دخل (en büyük gelir) وأسئلة الرأس والمميز من أكتر الأسئلة اللي بتيجي على القطع المكافئ في AYT.

القوانين قليلة، والمهم تفهم الفكرة اللي وراها. يلا بينا.

</div>

**Bu dersin sonunda:** bir parabolün tepe noktasını ve simetri eksenini hesaplayabilecek, fonksiyonun en büyük ya da en küçük değerini ve görüntü kümesini (aralıkta tanımlı olsa bile) bulabilecek, diskriminanta bakarak grafiğin x eksenini kaç noktada kestiğini söyleyebileceksin.

> **AYT'de yeri:** "Tepe noktası $T(2, 5)$ ise $a + b$ kaçtır?", "$f(1) = f(7)$ ise simetri ekseni nedir?", "Fonksiyonun alabileceği en küçük değer kaçtır?", "Görüntü kümesi nedir?", "Grafik x eksenine teğet ise $m$ kaçtır?" gibi doğrudan sorular ve en büyük alan, en büyük gelir gibi günlük hayat problemleri gelir. Parabol sorularının çoğu tepe noktasından geçer.

## Önce hatırla

<details><summary>Önceki dersten: $f(x) = (m + 1)x^2 - 3x + 2$ fonksiyonunun grafiğinin kolları aşağı doğru ise $m$ hangi aralıktadır?</summary>
Kolları aşağı olan parabolde $x^2$'nin katsayısı negatiftir: $m + 1 < 0$, yani $m < -1$. Bu durumda katsayı sıfırdan farklı olduğu için fonksiyon ikinci derecedendir.
</details>

<details><summary>Önceki dersten: $g(x) = -x^2 + 4x$ fonksiyonunun $x = 0, 1, 2, 3, 4$ için değerleri neydi ve tabloda ne dikkat çekiyordu?</summary>
Değerler $0, 3, 4, 3, 0$. En büyük değer $x = 2$'de, $g(2) = 4$; değerler $x = 2$'nin iki yanında aynı sırayla tekrar ediyor. Bu derste bu noktayı ve bu simetriyi tablo kurmadan hesaplayacaksın.
</details>

## Tepe noktası ve simetri ekseni

**Örnek.** $f(x) = x^2 - 6x + 5$ için tablo:

| $x$ | $0$ | $1$ | $2$ | $3$ | $4$ | $5$ | $6$ |
|---|---|---|---|---|---|---|---|
| $f(x)$ | $5$ | $0$ | $-3$ | $-4$ | $-3$ | $0$ | $5$ |

Değerler $x = 3$'e kadar azalıyor, sonra artıyor; $x = 3$'ün iki yanındaki değerler eşit. En alçak nokta $(3, -4)$.

![Yukarı açılan mavi parabol. x = 3'te kırmızı kesikli dikey simetri ekseni. En alttaki nokta T(3, −4) kırmızı. Parabol üzerinde (0, 5) ve (6, 5) noktaları. Sol kolda aşağı inen sarı ok, azalan; sağ kolda yukarı çıkan yeşil ok, artan.](gorsel/ayt-matematik/02-02-tepe.svg "Aynı yükseklikteki (0, 5) ve (6, 5) noktalarının tam ortası x = 3'tür. Tepe noktası simetri ekseninin üzerindedir.")

**Kural.** Parabolün azalanlıktan artanlığa ya da artanlıktan azalanlığa geçtiği noktaya **tepe noktası** denir ve $T(r, k)$ ile gösterilir. Parabol $x = r$ doğrusuna göre simetriktir; bu doğruya **simetri ekseni** denir.

$$r = -\frac{b}{2a}, \qquad k = f(r) = \frac{4ac - b^2}{4a}$$

**Formül nereden geliyor?** $f(0) = c$'dir. $f(x) = c$ denklemini çöz: $ax^2 + bx = 0$, $x(ax + b) = 0$, yani $x = 0$ ya da $x = -\frac{b}{a}$. Bu iki nokta aynı yükseklikte olduğu için simetri ekseni tam ortalarındadır:

$$r = \frac{0 + \left(-\frac{b}{a}\right)}{2} = -\frac{b}{2a}$$

Örnekte $r = -\frac{-6}{2 \cdot 1} = 3$, $k = f(3) = 9 - 18 + 5 = -4$. Tablodakiyle aynı.

**Örnek 2.** $f(x) = -2x^2 + 8x - 3$: $r = -\frac{8}{2 \cdot (-2)} = 2$, $k = f(2) = -8 + 16 - 3 = 5$. Tepe noktası $T(2, 5)$. Formülle kontrol: $\frac{4 \cdot (-2)(-3) - 64}{4 \cdot (-2)} = \frac{24 - 64}{-8} = 5$.

Pratikte $k$'yi bulmak için çoğu zaman $r$'yi fonksiyonda yerine yazmak, formülü ezberden kullanmaktan daha güvenlidir.

### Artanlık ve azalanlık

| | $x < r$ | $x = r$ | $x > r$ |
|---|---|---|---|
| $a > 0$ | azalan | en küçük değer $k$ | artan |
| $a < 0$ | artan | en büyük değer $k$ | azalan |

### Simetriyi kullanmak

**Örnek.** $f(x) = x^2 + bx + 7$ için $f(-1) = f(5)$ ise $b$ kaçtır?

Eşit değer alan iki noktanın ortası simetri eksenidir: $r = \frac{-1 + 5}{2} = 2$. $-\frac{b}{2} = 2$, $b = -4$.

**Kural.** $x_1 \neq x_2$ ve $f(x_1) = f(x_2)$ ise $r = \frac{x_1 + x_2}{2}$'dir. Özel olarak parabolün x eksenini kestiği iki nokta da aynı yükseklikte ($0$) olduğu için **tepe noktasının apsisi iki kökün ortasıdır**.

## En büyük, en küçük değer ve görüntü kümesi

Tepe noktası, parabolün en alçak ya da en yüksek noktasıdır. Bu yüzden fonksiyonun **en küçük ya da en büyük değeri $k$'dir**.

**Örnek.** $f\colon \mathbb{R} \to \mathbb{R}$ olmak üzere:

- $f(x) = x^2 - 6x + 5$: $a > 0$, en küçük değer $k = -4$; en büyük değeri yoktur. Görüntü kümesi $[-4, \infty)$.
- $f(x) = -2x^2 + 8x - 3$: $a < 0$, en büyük değer $k = 5$; en küçük değeri yoktur. Görüntü kümesi $(-\infty, 5]$.

**Kural.** Tanım kümesi $\mathbb{R}$ ise

| $a$ | Görüntü kümesi |
|---|---|
| $a > 0$ | $[k, \infty)$ |
| $a < 0$ | $(-\infty, k]$ |

### Tanım kümesi bir aralıksa

**Örnek.** $f\colon [0, 5] \to \mathbb{R}$, $f(x) = x^2 - 4x + 1$ fonksiyonunun görüntü kümesini bulalım.

$r = 2$ ve $2 \in [0, 5]$; tepe noktası aralığın içinde: $f(2) = 4 - 8 + 1 = -3$. Uç değerler: $f(0) = 1$, $f(5) = 25 - 20 + 1 = 6$. En küçük $-3$, en büyük $6$; görüntü kümesi $[-3, 6]$.

![Yukarı açılan parabolün yalnızca x = 0 ile x = 5 arasındaki parçası koyu mavi, kalanı soluk gri. Parçanın uçları (0, 1) ve (5, 6), en alt noktası kırmızı (2, −3). y ekseninin solunda −3 ile 6 arasını gösteren yeşil kalın çubuk.](gorsel/ayt-matematik/02-02-aralik.svg "Yalnızca koyu parçaya bak. Yeşil çubuk görüntü kümesidir: en alçak nokta tepe, en yüksek nokta uzak uçtur.")

Tepe noktası aralığın dışındaysa fonksiyon aralıkta yalnızca artan ya da yalnızca azalandır; o zaman yalnızca uç değerlere bakılır. Örneğin aynı fonksiyon $[3, 5]$'te artandır: görüntü kümesi $[f(3), f(5)] = [-2, 6]$.

![Karar şeması: önce r ve k bulunur. Tanım kümesi gerçek sayılar ise a > 0 için görüntü kümesi k'den sonsuza, a < 0 için eksi sonsuzdan k'ye. Tanım kümesi aralık ise r aralıkta mı diye bakılır: evetse k ve uç değerler, hayırsa yalnız uç değerler karşılaştırılır.](gorsel/ayt-matematik/02-02-adimlar.svg "Görüntü kümesi sorusunda önce tanım kümesine bak.")

### En büyük alan problemi

**Örnek.** Bir duvarın önüne, duvar tarafı açık kalacak biçimde dikdörtgen bir bölme yapılacak. Diğer üç kenar için $60$ m tel var. Alanın en büyük değeri kaç m²'dir?

Duvara dik iki kenara $x$ dersen duvara paralel kenar $60 - 2x$ olur.

$$A(x) = x(60 - 2x) = -2x^2 + 60x$$

$a < 0$, en büyük değer tepe noktasında: $r = -\frac{60}{2 \cdot (-2)} = 15$, $A(15) = 15 \cdot 30 = 450$ m². Kontrol: $A(14) = 14 \cdot 32 = 448$, $A(16) = 16 \cdot 28 = 448$; ikisi de daha küçük.

**Kural.** "En büyük / en küçük" isteyen problemde: değişkeni seç, istenen niceliği ikinci dereceden fonksiyon olarak yaz, tepe noktasını bul. $r$ değişkenin değeri, $k$ istenen en büyük ya da en küçük değerdir.

## Kökler, diskriminant ve x eksenini kesme

Grafiğin x eksenini kestiği noktalar $f(x) = 0$ denkleminin kökleridir. TYT'den hatırla: $ax^2 + bx + c = 0$ denkleminde $\Delta = b^2 - 4ac$ olmak üzere kökler

$$x_1 = \frac{-b + \sqrt{\Delta}}{2a}, \qquad x_2 = \frac{-b - \sqrt{\Delta}}{2a}$$

**Örnek.** $f(x) = x^2 - 2x - 8$: $\Delta = 4 + 32 = 36$, $x_{1,2} = \frac{2 \pm 6}{2}$, kökler $4$ ve $-2$. Grafik x eksenini $(-2, 0)$ ve $(4, 0)$'da keser. Tepe apsisi köklerin ortası: $r = \frac{-2 + 4}{2} = 1$.

![Üç küçük grafik yan yana. Δ < 0: parabol x ekseninin tamamen üstünde, kesmez. Δ = 0: parabol x eksenine tek noktada dokunuyor, teğet. Δ > 0: parabol x eksenini iki noktada kesiyor.](gorsel/ayt-matematik/02-02-delta.svg "Δ'nın işareti, grafiğin x ekseniyle kaç ortak noktası olduğunu söyler. Kollar aşağı olsaydı resim ters dönerdi, sonuç değişmezdi.")

**Kural.**

| $\Delta$ | Denklemin kökleri | Grafik ve x ekseni |
|---|---|---|
| $\Delta > 0$ | iki farklı gerçek kök | iki noktada keser |
| $\Delta = 0$ | eşit iki kök (çakışık) | teğettir, tepe noktası x ekseni üzerindedir |
| $\Delta < 0$ | gerçek kök yok | kesmez |

Bağlantı: $k = \frac{4ac - b^2}{4a} = -\frac{\Delta}{4a}$. $\Delta = 0$ ise $k = 0$, yani tepe noktası x ekseninin üzerindedir; teğet olmanın anlamı budur.

**Örnek 2.** $f(x) = x^2 - 4x + m$ grafiği x eksenine teğet ise $\Delta = 16 - 4m = 0$, $m = 4$. Tepe noktası $(2, 0)$. Grafik x eksenini **kesmiyorsa** $16 - 4m < 0$, $m > 4$.

$a > 0$ ve $\Delta < 0$ ise grafik tamamen x ekseninin üstündedir: her $x$ için $f(x) > 0$. $a < 0$ ve $\Delta < 0$ ise tamamen altındadır.

## ÖSYM tuzakları

> **$r$'de işareti kaçırmak:** $r = -\frac{b}{2a}$. $f(x) = x^2 + 4x$ için $r = -2$'dir, $2$ değil. $a$ negatifse paydanın işaretine de dikkat et.

> **$r$'yi en küçük değer sanmak:** "En küçük değer" sorulduğunda cevap $k = f(r)$'dir; $r$ yalnızca bu değerin alındığı $x$'tir.

> **Aralıkta uçları unutmak:** $f\colon [0, 5] \to \mathbb{R}$ ise en büyük değer çoğu zaman bir uçtadır. Tepe noktası aralık dışındaysa hiç kullanılmaz.

> **Görüntü kümesinde yönü ters yazmak:** Kollar yukarıysa görüntü kümesi $k$'den **yukarı** gider: $[k, \infty)$. Kollar aşağıysa $(-\infty, k]$.

> **Teğette $\Delta > 0$ yazmak:** Teğet, tek ortak nokta demektir: $\Delta = 0$. "Kesmez" $\Delta < 0$, "iki noktada keser" $\Delta > 0$.

## Kendini dene

### Soru 1
$f(x) = x^2 + 4x - 1$ parabolünün tepe noktası aşağıdakilerden hangisidir?

A) $(-4, -1)$
B) $(-2, -5)$
C) $(-2, -1)$
D) $(2, -5)$
E) $(2, 11)$

**Cevap:** B
**Çözüm:** $r = -\frac{4}{2} = -2$, $k = f(-2) = 4 - 8 - 1 = -5$. Tepe $(-2, -5)$. $r$'nin işaretini kaçıran $(2, f(2)) = (2, 11)$ bulur; $(-4, -1)$ ise $-\frac{b}{a}$'yı kullanmanın sonucudur ($f(-4) = f(0) = -1$).

### Soru 2
$f\colon \mathbb{R} \to \mathbb{R}$, $f(x) = -x^2 + 6x + a$ fonksiyonunun alabileceği en büyük değer $12$'dir.

Buna göre $a$ kaçtır?

A) $-15$
B) $-3$
C) $3$
D) $12$
E) $39$

**Cevap:** C
**Çözüm:** $r = -\frac{6}{2 \cdot (-1)} = 3$, $f(3) = -9 + 18 + a = 9 + a = 12$, $a = 3$. $-(3)^2$'yi $+9$ alan $27 + a = 12$'den $-15$ bulur; $r$'yi $-3$ alan $-27 + a = 12$'den $39$ bulur.

### Soru 3
$f(x) = x^2 - (m + 2)x + 4$ fonksiyonunun grafiği x eksenine teğettir.

$m$ pozitif bir sayı olduğuna göre $m$ kaçtır?

A) $1$
B) $2$
C) $4$
D) $6$
E) $8$

**Cevap:** B
**Çözüm:** Teğet ise $\Delta = (m + 2)^2 - 16 = 0$, $m + 2 = 4$ ya da $m + 2 = -4$. $m = 2$ ya da $m = -6$; pozitif olan $m = 2$. Kontrol: $f(x) = x^2 - 4x + 4 = (x - 2)^2$, tepe $(2, 0)$. $m + 2 = 4$ yerine $m = 4$ yazan $C$'yi seçer.

## Özet kartı

- Tepe noktası $T(r, k)$: $r = -\frac{b}{2a}$, $k = f(r) = \frac{4ac - b^2}{4a}$; simetri ekseni $x = r$.
- $f(x_1) = f(x_2)$ ise $r = \frac{x_1 + x_2}{2}$; tepe apsisi köklerin ortasıdır.
- $a > 0$: en küçük değer $k$, görüntü kümesi $[k, \infty)$. $a < 0$: en büyük değer $k$, görüntü kümesi $(-\infty, k]$.
- Aralıkta tanımlıysa: $r$ aralıktaysa $k$ ve uç değerler, değilse yalnız uç değerler.
- $\Delta > 0$ iki noktada keser, $\Delta = 0$ teğet ($k = 0$), $\Delta < 0$ kesmez.
- En büyük alan ya da gelir: niceliği ikinci dereceden fonksiyon olarak yaz, tepe noktasını bul.

## Sonraki adım

Alıştırmaya geç (aşağıdaki düğme). Sonraki ders **Parabolün Grafik Çizimi**: $f(x) = a(x - r)^2 + k$ ve $f(x) = a(x - x_1)(x - x_2)$ yazılışlarıyla, tepe noktası ya da kökleri verilen parabolün denklemini doğrudan yazmayı öğreneceksin.
