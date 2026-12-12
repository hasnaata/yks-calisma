---
baslik: Bir Fonksiyonun Ekstremum Noktaları
ders: ayt-matematik
sure: 25 dk
kaynak: MEBİ Konu Özeti 6f65410fcb
guncelleme: 2026-12-12
---
# Bir Fonksiyonun Ekstremum Noktaları

<div class="giris" dir="rtl" lang="ar">

**الدرس ده عن إيه؟** عن أعلى وأوطى نقط في رسمة الدالة: القمم والقيعان، وإزاي نلاقيها بالمشتقة (türev).

- هتفرّق بين القيمة العظمى المحلية (yerel maksimum) والصغرى المحلية (yerel minimum)، وبين العظمى والصغرى المطلقة (mutlak maksimum / mutlak minimum).
- هتعرف إن النقطة دي اسمها نقطة قصوى (ekstremum noktası) لما إشارة المشتقة تتغير عندها، وإن إن المشتقة تبقى صفر عندها ده لوحده مش كفاية.
- هتشوف حالات خاصة: نقطة كسر (kırılma noktası) مفيهاش مشتقة بس فيها قمة، ونقطة الدالة مش معرّفة فيها.

**ليه مهم؟** أسئلة «القيمة العظمى المحلية كام؟» و«أكبر وأصغر قيمة على فترة مقفولة» بتيجي في AYT كل سنة تقريبًا.

إنت عملت جدول الإشارة في الدرس اللي فات، النهارده هتقرا منه أكتر.

</div>

**Bu dersin sonunda:** türevin işaret tablosundan yerel maksimum ve minimum noktalarını bulabilecek, kapalı bir aralıkta fonksiyonun en büyük ve en küçük değerini hesaplayabilecek ve ekstremum bilgisinden fonksiyondaki bilinmeyen katsayıları bulabileceksin.

> **AYT'de yeri:** "$f$'nin yerel maksimum değeri kaçtır?", "$f$, $x = 1$'de ekstremuma sahip olduğuna göre $a$ kaçtır?", "$[0, 5]$ aralığında $f$'nin alabileceği en büyük değer kaçtır?" ve "$f'$ grafiği verilmiştir; $f$'nin kaç yerel minimum noktası vardır?" kalıplarında gelir. Maksimum–minimum problemleri de bu dersin yöntemiyle çözülür.

## Önce hatırla

<details><summary>Artan ve azalan aralıklardan: $f(x) = x^3 - 3x^2$ hangi aralıkta azalandır?</summary>
$f'(x) = 3x^2 - 6x = 3x(x - 2)$. Türev $0$ ile $2$ arasında negatiftir: $f$, $(0, 2)$'de azalan; $(-\infty, 0)$ ve $(2, \infty)$'da artandır.
</details>

<details><summary>Artan ve azalan aralıklardan: $f'(x) = (x + 1)^2(x - 2)$ ise $f$ nerede azalandır?</summary>
$(x + 1)^2 \ge 0$, işareti $(x - 2)$ belirler. $x < 2$ iken $f'(x) \le 0$ ve türev yalnızca $x = -1$'de sıfırdır; $f$, $(-\infty, 2)$'nin tamamında azalandır. Çift katlı kökte işaret değişmez.
</details>

## Yerel maksimum ve yerel minimum

**Örnek.** Önceki dersteki $f(x) = x^3 - 3x^2 - 9x + 5$ fonksiyonu $(-\infty, -1)$'de artıyor, $(-1, 3)$'te azalıyor, $(3, \infty)$'da yeniden artıyordu. $x = -1$'e çok yakın bütün $x$'lerde $f(x) \le f(-1) = 10$: grafik orada bir **tepe** yapar. $x = 3$ civarında ise $f(x) \ge f(3) = -22$: grafik orada bir **çukur** yapar. Ama $f(5) = 10$ ve $f(6) = 59$; yani $10$ fonksiyonun bütün değerlerinin en büyüğü değildir, yalnızca **yakın çevresinin** en büyüğüdür.

**Kural.** $x_0$'ı içine alan bir $(a, b)$ açık aralığında

- fonksiyonun en büyük değeri $f(x_0)$ ise $(x_0, f(x_0))$ noktasına **yerel maksimum noktası**, $f(x_0)$'a **yerel maksimum değeri** denir;
- en küçük değeri $f(x_0)$ ise $(x_0, f(x_0))$ noktasına **yerel minimum noktası**, $f(x_0)$'a **yerel minimum değeri** denir.

Yerel maksimum ve yerel minimum noktalarının ortak adı **ekstremum noktalarıdır**.

## Mutlak maksimum ve mutlak minimum

Fonksiyonun **bütün tanım aralığındaki** en büyük değerine **mutlak maksimum değeri**, bu değeri aldığı noktaya **mutlak maksimum noktası** denir. En küçük değer için de **mutlak minimum** denir.

![a ile b arasındaki kapalı aralıkta tanımlı mavi bir eğri. İki tepe yeşil noktalarla yerel maksimum, iki çukur sarı noktalarla yerel minimum olarak işaretli. Sağdaki çukur aynı zamanda mutlak minimum. Eğrinin b'deki sağ uç noktası en yüksek nokta, kırmızıyla mutlak maksimum olarak işaretli.](gorsel/ayt-matematik/19-02-yerel-mutlak.svg "Yerel tepeler mutlak maksimum olmak zorunda değil; burada en büyük değer b uç noktasında.")

Şekilden üç sonuç:

- Bir fonksiyonun birden çok yerel maksimumu olabilir; mutlak maksimum değeri ise (varsa) tektir.
- Mutlak en büyük ya da en küçük değer bir **uç noktada** da alınabilir (şekilde $b$). Bazı kitaplar kapalı aralığın uç noktasını da, yanındaki değerlerin en büyüğü (en küçüğü) ise yerel maksimum (minimum) sayar; bu derste "yerel" ekstremum yalnızca aralığın iç noktaları için kullanılır.
- Bir yerel maksimum değeri, başka bir yerdeki yerel minimum değerinden küçük olabilir. "Yerel" yalnızca yakın çevreyle karşılaştırmadır.

## Ekstremum ve türev

**Örnek.** Bir tepe noktasında eğriye çizilen teğet yataydır; x eksenine paraleldir. Yatay doğrunun eğimi $0$ olduğundan türevlenebilen bir fonksiyonun ekstremum noktasında $f'(x_0) = 0$ olur.

Ama tersi her zaman doğru değildir: $f(x) = x^3$ için $f'(0) = 0$, teğet yataydır, fakat fonksiyon $0$'ın solunda da sağında da artandır; $x = 0$'da tepe ya da çukur yoktur.

![İki küçük grafik. Solda aşağı açılan bir eğrinin tepesinde x₀'da yatay sarı teğet, üstünde f′(x₀) = 0, başlık ekstremum var. Sağda soldan sağa sürekli yükselen bir eğri x₀'da yatay bir teğete değiyor, yine f′(x₀) = 0, başlık ekstremum yok.](gorsel/ayt-matematik/19-02-teget-sifir.svg "İki grafikte de teğet yatay. Farkı, eğrinin x₀'ın iki yanında yön değiştirip değiştirmediği yapar.")

Belirleyici olan türevin **işaret değiştirmesidir**:

**Kural (birinci türev testi).** $f$, $x_0$'da sürekli olsun.

- $f'$, $x_0$'ın solunda pozitif, sağında negatif ise $(x_0, f(x_0))$ **yerel maksimum** noktasıdır.
- $f'$, $x_0$'ın solunda negatif, sağında pozitif ise $(x_0, f(x_0))$ **yerel minimum** noktasıdır.
- $f'$, $x_0$'ın iki yanında aynı işaretliyse $x_0$'da ekstremum yoktur.

![Karar şeması: x₀'da f′ işareti nasıl değişiyor? Artıdan eksiye ise yerel maksimum; eksiden artıya ise yerel minimum; değişmiyorsa ekstremum yok.](gorsel/ayt-matematik/19-02-karar.svg "Önce f′'nin köklerini bul, sonra her kökün iki yanındaki işarete bak.")

**Örnek.** $f(x) = x^3 - 3x + 2$ fonksiyonunun ekstremum noktalarını bulalım.

$f'(x) = 3x^2 - 3 = 3(x - 1)(x + 1)$; kökler $-1$ ve $1$.

| $x$ | $(-\infty, -1)$ | $-1$ | $(-1, 1)$ | $1$ | $(1, \infty)$ |
|---|---|---|---|---|---|
| $f'(x)$ | $+$ | $0$ | $-$ | $0$ | $+$ |
| $f(x)$ | artan | tepe | azalan | çukur | artan |

- $x = -1$'de işaret $+$'dan $-$'ye: **yerel maksimum** noktası $(-1, f(-1)) = (-1, 4)$.
- $x = 1$'de işaret $-$'den $+$'ya: **yerel minimum** noktası $(1, f(1)) = (1, 0)$.

Kontrol: $f(-1) = -1 + 3 + 2 = 4$, $f(1) = 1 - 3 + 2 = 0$.

## Özel durumlar

Türevin sıfır olmadığı ya da hiç olmadığı yerlerde de durum incelenmelidir.

![Üç küçük grafik. Birincide x₀'da sivri bir tepe, dolu nokta; başlık kırılma, maksimum var. İkincide aynı sivri tepe ama x₀'da içi boş nokta; başlık tanımsız, yok. Üçüncüde x₀'a kadar inen bir doğru parçası dolu noktada bitiyor, x₀'ın sağında eğri daha yukarıdaki içi boş noktadan başlıyor; başlık sıçrama, minimum var.](gorsel/ayt-matematik/19-02-ozel-durum.svg "Dolu nokta fonksiyonun o noktadaki değeridir, içi boş nokta değildir.")

| Durum | Türev | Ekstremum |
|---|---|---|
| Kırılma noktası (sivri tepe) | $x_0$'da türev **yok** | Var: $(x_0, f(x_0))$ yerel maksimum |
| $x_0$'da fonksiyon tanımsız | Yok | **Yok**: $f(x_0)$ diye bir değer yok |
| Sıçrama, $f(x_0)$ çevresinden küçük | Yok | Var: $f(x_0)$ yerel minimum değeri |
| $f'(x_0) = 0$, işaret değişmiyor | $0$ | **Yok** ($x^3$ örneği) |

Örneğin $f(x) = |x - 2|$ fonksiyonunun $x = 2$'de türevi yoktur (kırılma), ama $f(2) = 0$ en küçük değerdir: $(2, 0)$ yerel minimum noktasıdır. Bu yüzden ekstremum ararken $f'(x) = 0$'ın köklerine ek olarak **türevin tanımsız olduğu ama fonksiyonun tanımlı olduğu** noktaları da kontrol et.

## Ekstremumdan katsayı bulma

**Örnek.** $f(x) = x^3 + ax^2 + bx + 1$ fonksiyonunun $x = -1$ ve $x = 3$ apsisli noktalarında ekstremumu vardır. Yerel maksimum değeri kaçtır?

Ekstremum noktalarında $f' = 0$, yani $-1$ ve $3$ türevin kökleridir. $f'$'nin baş katsayısı $3$:

$$f'(x) = 3(x + 1)(x - 3) = 3x^2 - 6x - 9$$

$f'(x) = 3x^2 + 2ax + b$ ile karşılaştır: $2a = -6$, $a = -3$; $b = -9$. Türev kökler dışında pozitif, arasında negatif: $x = -1$'de $+$'dan $-$'ye geçer, yerel maksimum oradadır.

$$f(-1) = -1 - 3 + 9 + 1 = 6$$

**Örnek 2.** $f(x) = x^3 - 6x^2 + k$ fonksiyonunun yerel minimum değeri $-20$ ise $k$ kaçtır?

$f'(x) = 3x^2 - 12x = 3x(x - 4)$. $x = 4$'te işaret $-$'den $+$'ya: yerel minimum $x = 4$'te. $f(4) = 64 - 96 + k = k - 32 = -20$, $k = 12$.

**Kural.** "$x_0$'da ekstremum var" bilgisi $f'(x_0) = 0$ denklemini, "ekstremum değeri $y_0$" bilgisi $f(x_0) = y_0$ denklemini verir. Önce türev denklemi, sonra fonksiyon denklemi.

## Kapalı aralıkta en büyük ve en küçük değer

**Örnek.** $f(x) = x^3 - 3x$ fonksiyonunun $[-2, 3]$ aralığındaki en büyük ve en küçük değerini bulalım.

$f'(x) = 3x^2 - 3 = 0$ ise $x = -1$ ya da $x = 1$; ikisi de aralığın içinde. Adaylar: iki uç nokta ve iki kritik nokta.

| $x$ | $-2$ (uç) | $-1$ | $1$ | $3$ (uç) |
|---|---|---|---|---|
| $f(x)$ | $-2$ | $2$ | $-2$ | $18$ |

![x³ − 3x eğrisinin −2 ile 3 arasındaki parçası. (−1, 2) yeşil tepe, (−2, −2) ve (1, −2) sarı noktalar, (3, 18) sağ uçta kırmızı nokta. Sol üstte mutlak maks. = 18, mutlak min. = −2 yazıyor.](gorsel/ayt-matematik/19-02-kapali.svg "Yerel tepe (−1, 2) olsa da en büyük değer sağ uçtaki 18'dir.")

Mutlak maksimum değeri $18$ ($x = 3$, uç noktada), mutlak minimum değeri $-2$ ($x = -2$ ve $x = 1$'de). Yerel maksimum değeri olan $2$, aralıktaki en büyük değer değildir.

**Kural.** Kapalı bir aralıkta sürekli fonksiyonun en büyük ve en küçük değeri vardır. Bulmak için

1. aralığın içindeki $f'(x) = 0$ köklerini ve türevin tanımsız olduğu noktaları,
2. aralığın iki uç noktasını

fonksiyonda yerine koy; çıkan değerlerin en büyüğü mutlak maksimum, en küçüğü mutlak minimumdur. Aralığın dışında kalan kökleri hesaba katma.

## ÖSYM tuzakları

> **Nokta ile değeri karıştırmak:** "Yerel maksimum noktası" $(x_0, f(x_0))$ ikilisidir, "yerel maksimum değeri" $f(x_0)$ sayısıdır. Soru değeri istiyorsa apsisi ($x_0$) yazmak en sık yapılan hatadır.

> **$f'(x_0) = 0$ ise ekstremum var sanmak:** Türevin çift katlı kökünde ($x^3$'teki $0$ gibi) işaret değişmez, ekstremum yoktur.

> **Uç noktaları unutmak:** Kapalı aralıkta en büyük ya da en küçük değer çoğu zaman uçtadır. Yalnızca $f' = 0$ köklerine bakan, $[-2, 3]$'te en büyük değeri $18$ yerine $2$ bulur.

> **Türev yoksa ekstremum yok sanmak:** $|x - 2|$ gibi kırılma noktalarında türev yoktur ama ekstremum vardır.

> **$f'$ grafiğinin tepesini $f$'nin ekstremumu sanmak:** $f'$ grafiği verildiğinde $f$'nin ekstremumları, $f'$'nin x eksenini **keserek** işaret değiştirdiği noktalardadır; $f'$ grafiğinin kendi tepe ve çukurları değil.

## Kendini dene

### Soru 1
$f(x) = x^3 - 12x + 1$ fonksiyonunun yerel maksimum değeri kaçtır?

A) $-15$
B) $-2$
C) $2$
D) $15$
E) $17$

**Cevap:** E
**Çözüm:** $f'(x) = 3x^2 - 12 = 3(x - 2)(x + 2)$; $x = -2$'de işaret $+$'dan $-$'ye geçer. Yerel maksimum değeri $f(-2) = -8 + 24 + 1 = 17$. $-2$ yerel maksimum noktasının apsisidir, değeri değil; $-15$ ise yerel minimum değeridir ($f(2)$).

### Soru 2
Türevi $f'(x) = (x - 2)^2(x + 3)(x - 5)$ olan $f$ fonksiyonunun kaç tane ekstremum noktası vardır?

A) $1$
B) $2$
C) $3$
D) $4$
E) $5$

**Cevap:** B
**Çözüm:** Türevin kökleri $-3$, $2$ ve $5$. $(x - 2)^2$ çift katlı olduğu için $x = 2$'de işaret değişmez; orada ekstremum yoktur. $-3$'te işaret $+$'dan $-$'ye (yerel maksimum), $5$'te $-$'den $+$'ya (yerel minimum) geçer: $2$ ekstremum noktası. Her kökü sayan $3$ bulur.

### Soru 3
$f(x) = x^2 - 4x + 3$ fonksiyonunun $[0, 5]$ aralığındaki en büyük değeri kaçtır?

A) $-1$
B) $3$
C) $5$
D) $8$
E) $15$

**Cevap:** D
**Çözüm:** $f'(x) = 2x - 4 = 0$ ise $x = 2$, $f(2) = -1$ (çukur). Uçlar: $f(0) = 3$, $f(5) = 25 - 20 + 3 = 8$. En büyük değer $8$'dir. $-1$ en küçük değerdir; yalnızca sol uca bakan $3$ bulur.

## Özet kartı

- Yerel maksimum (minimum): $x_0$'ın yakın çevresindeki en büyük (en küçük) değer; ortak adı ekstremum.
- Mutlak maksimum (minimum): bütün tanım aralığındaki en büyük (en küçük) değer; uç noktada da olabilir.
- $f'$, $x_0$'da $+$'dan $-$'ye geçerse yerel maksimum, $-$'den $+$'ya geçerse yerel minimum; işaret değişmezse ekstremum yok.
- Türevlenebilir fonksiyonda ekstremumda $f'(x_0) = 0$ (yatay teğet); ama $f'(x_0) = 0$ tek başına yetmez.
- Kırılma noktasında türev yoktur ama ekstremum olabilir; fonksiyonun tanımsız olduğu yerde ekstremum yoktur.
- Kapalı aralıkta en büyük ve en küçük değer: kritik noktaları ve iki ucu yerine koy, karşılaştır.

## Sonraki adım

Alıştırmaya geç (aşağıdaki düğme). Sonraki ders **Türev Yardımıyla Bir Fonksiyonun Grafiğinin Çizimi**: eksenleri kestiği noktalar, artan ve azalan aralıklar ve bu derste bulduğun tepe ve çukurları birleştirip grafiğin tamamını çizeceksin.
