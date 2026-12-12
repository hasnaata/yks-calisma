---
baslik: Parabolün Grafik Çizimi
ders: ayt-matematik
sure: 25 dk
kaynak: MEBİ Konu Özeti f1b9771572
guncelleme: 2026-12-12
---
# Parabolün Grafik Çizimi

<div class="giris" dir="rtl" lang="ar">

**الدرس ده عن إيه؟** عن رسم القطع المكافئ (parabol) خطوة بخطوة، من غير ما تعمل جدول طويل للنقط.

- هتعرف تكتب الدالة على شكل الرأس (tepe noktası biçimi) a(x − r)² + k، وتقرا منه الرأس على طول.
- هتعرف تكتبها على شكل التحليل (çarpanlara ayrılmış biçim) a(x − x₁)(x − x₂) لو ليها جذور.
- هتتعلم ترسم القطع في خمس خطوات، وتقرا إشارات a و b و c من الرسمة بس.

**ليه مهم؟** أسئلة «أنهي رسمة للدالة دي؟» و«إيه إشارات a و b و c؟» بتيجي كتير في AYT، والشكلين دول هيبقوا أداتك في الدرس الجاي كمان.

لو فهمت الخطوات الخمسة، أي قطع مكافئ هتعرف ترسمه في دقيقة.

</div>

**Bu dersin sonunda:** $f(x) = ax^2 + bx + c$ fonksiyonunu tepe noktası ve çarpanlar biçiminde yazıp grafiğini beş adımda çizebilecek, verilen bir parabol grafiğinden $a$, $b$, $c$ ve $\Delta$'nın işaretini okuyabileceksin.

> **AYT'de yeri:** "Aşağıdakilerden hangisi $f$'nin grafiği olabilir?", "Grafiği verilen parabolde $a \cdot b$ ve $c$ için hangisi doğrudur?" ve "$y = x^2$ parabolü ötelenerek elde edilen parabolün tepe noktası nedir?" kalıpları bu dersten gelir. Tepe noktası biçimi, sonraki dersteki denklem yazma sorularının da temelidir.

## Önce hatırla

<details><summary>Önceki dersten: $f(x) = x^2 - 6x + 5$ parabolünün tepe noktası nedir?</summary>
$r = -\frac{b}{2a} = -\frac{-6}{2} = 3$ ve $k = f(3) = 9 - 18 + 5 = -4$. Tepe noktası $T(3, -4)$. $a = 1 > 0$ olduğu için $-4$ fonksiyonun en küçük değeridir.
</details>

<details><summary>Önceki dersten: $f(x) = x^2 - 4x + 4$ parabolü x eksenini kaç noktada keser?</summary>
$\Delta = b^2 - 4ac = 16 - 16 = 0$. Denklemin eşit iki kökü var ($x = 2$); parabol x eksenine $(2, 0)$ noktasında **teğettir**, yani tek noktada değer.
</details>

## Tepe noktası biçimi: $a(x - r)^2 + k$

**Örnek.** $f(x) = 2x^2 - 8x + 6$ fonksiyonunu, tepe noktası hemen okunacak biçimde yazalım.

1. $a = 2$'yi paranteze al: $f(x) = 2\,(x^2 - 4x + 3)$.
2. $x^2 - 4x$ kısmını tam kareye tamamla. $x$'in katsayısının yarısının karesi $(-2)^2 = 4$: $x^2 - 4x = (x - 2)^2 - 4$.
3. Yerine yaz: $f(x) = 2\,\big((x - 2)^2 - 4 + 3\big) = 2\,\big((x - 2)^2 - 1\big)$.
4. Parantezi dağıt: $f(x) = 2(x - 2)^2 - 2$.

Kontrol: $2(x^2 - 4x + 4) - 2 = 2x^2 - 8x + 6$. Doğru.

$(x - 2)^2$ hiçbir zaman negatif olmaz ve yalnızca $x = 2$ iken $0$ olur. Bu yüzden $f$'nin en küçük değeri $x = 2$'de alınır ve $f(2) = -2$'dir: tepe noktası $T(2, -2)$.

**Kural.** $a \ne 0$ olmak üzere $f(x) = ax^2 + bx + c$ parabolünün tepe noktası $T(r, k)$ ise

$$f(x) = a\,(x - r)^2 + k, \qquad r = -\frac{b}{2a}, \qquad k = f(r) = \frac{4ac - b^2}{4a}$$

yazılır. Neden böyle olduğu kısaca şöyle: $\frac{b}{a} = -2r$ olduğundan

$$f(x) = a\Big(x^2 - 2rx + \frac{c}{a}\Big) = a\Big((x - r)^2 - r^2 + \frac{c}{a}\Big) = a(x - r)^2 + \frac{4ac - b^2}{4a}$$

olur ($r^2 = \frac{b^2}{4a^2}$ yerine yazıldı).

- $a > 0$ ise $a(x - r)^2 \ge 0$: en küçük değer $k$, görüntü kümesi $[k, \infty)$.
- $a < 0$ ise $a(x - r)^2 \le 0$: en büyük değer $k$, görüntü kümesi $(-\infty, k]$.

> **Tuzak:** $f(x) = 3(x + 2)^2 - 5$ ifadesinde $r = -2$'dir, $2$ değil. $(x + 2) = (x - (-2))$ diye oku.

## Çarpanlara ayrılmış biçim: $a(x - x_1)(x - x_2)$

**Örnek.** Aynı fonksiyon $f(x) = 2x^2 - 8x + 6$ için $f(x) = 0$ denkleminin kökleri: $2(x^2 - 4x + 3) = 2(x - 1)(x - 3) = 0$, yani $x_1 = 1$, $x_2 = 3$.

$$f(x) = 2\,(x - 1)(x - 3)$$

Bu biçimden parabolün x eksenini $(1, 0)$ ve $(3, 0)$ noktalarında kestiği hemen görünür. Tepe noktası iki kökün tam ortasındadır: $r = \frac{1 + 3}{2} = 2$, bulduğumuz değerle aynı.

**Kural.** $ax^2 + bx + c = 0$ denkleminin gerçek kökleri $x_1$ ve $x_2$ ise

$$f(x) = a\,(x - x_1)(x - x_2)$$

yazılır. Gerekçe: kökler toplamı $x_1 + x_2 = -\frac{b}{a}$ ve kökler çarpımı $x_1 x_2 = \frac{c}{a}$ olduğundan

$$f(x) = a\Big(x^2 + \frac{b}{a}x + \frac{c}{a}\Big) = a\big(x^2 - (x_1 + x_2)x + x_1 x_2\big) = a(x - x_1)(x - x_2)$$

olur. Bu biçim yalnızca $\Delta \ge 0$ iken (gerçek kök varken) yazılabilir. Simetri ekseni köklerin orta noktasından geçer: $r = \frac{x_1 + x_2}{2}$.

> **Tuzak:** Kökleri $1$ ve $3$ olan parabolü $(x - 1)(x - 3)$ diye yazıp **baştaki $a$'yı unutmak**. Kökleri aynı olan sonsuz sayıda parabol vardır; $a$ kolların yönünü ve açıklığını belirler.

## Grafiği beş adımda çizmek

![Beş adımlı akış: f(x) = ax² + bx + c ile başla; 1. a'nın işareti, kollar yukarı ya da aşağı; 2. tepe noktası T(r, k); 3. y ekseni, (0, c); 4. x ekseni, f(x) = 0 kökleri; 5. simetrik noktayı işaretle ve birleştir.](gorsel/ayt-matematik/02-03-adimlar.svg "Her parabolü bu sırayla çiz. Kök yoksa 4. adımı atla, simetrik noktayla devam et.")

**Örnek.** $f(x) = -x^2 + 2x + 3$ fonksiyonunun grafiğini çizelim.

1. **Yön:** $a = -1 < 0$, kollar aşağı. Tepe noktası en yüksek noktadır.
2. **Tepe noktası:** $r = -\frac{2}{2 \cdot (-1)} = 1$, $k = f(1) = -1 + 2 + 3 = 4$. Tepe biçimi: $f(x) = -(x - 1)^2 + 4$. Simetri ekseni $x = 1$.
3. **y ekseni:** $f(0) = 3$, nokta $(0, 3)$.
4. **x ekseni:** $-x^2 + 2x + 3 = 0 \Rightarrow x^2 - 2x - 3 = 0 \Rightarrow (x + 1)(x - 3) = 0$. Kökler $-1$ ve $3$; çarpan biçimi $f(x) = -(x + 1)(x - 3)$.
5. **Simetrik nokta:** $(0, 3)$, $x = 1$ doğrusuna $1$ birim uzakta; öbür tarafta aynı uzaklıktaki nokta $(2, 3)$. Noktaları düzgün bir eğriyle birleştir.

![Koordinat düzleminde kolları aşağı doğru mavi parabol. Tepe noktası T(1, 4) kırmızı, kesikli sarı simetri ekseni x = 1. x eksenini (−1, 0) ve (3, 0)'da, y eksenini (0, 3)'te kesiyor; (2, 3) noktası içi boş daireyle (0, 3)'ün simetriği olarak gösterilmiş.](gorsel/ayt-matematik/02-03-cizim.svg "(0, 3) ile (2, 3) simetri eksenine eşit uzaklıkta. Kökler de x = 1'in iki yanında 2'şer birim uzakta.")

Görüntü kümesi $(-\infty, 4]$'tür. $x < 1$ için fonksiyon artan, $x > 1$ için azalandır.

**Kök yoksa.** $f(x) = x^2 - 4x + 5$ için $\Delta = 16 - 20 < 0$; parabol x eksenini kesmez. Tepe biçimi $f(x) = (x - 2)^2 + 1$, tepe $T(2, 1)$, kollar yukarı. Grafik tamamen x ekseninin üstündedir. y ekseninde $(0, 5)$ ve onun $x = 2$'ye göre simetriği $(4, 5)$ ile çizim tamamlanır.

## Öteleme: $y = x^2$'den $y = a(x - r)^2 + k$'ye

**Örnek.** $y = x^2$ ile $y = (x - 2)^2 - 3$ grafiklerini karşılaştıralım. İkincisinde $x$ yerine $x - 2$ yazılmış ve sonuçtan $3$ çıkarılmış. $y = x^2$'nin tepesi $(0, 0)$ iken yenisinin tepesi $(2, -3)$'tür; parabolün şekli değişmez, yalnızca yeri değişir.

![İki parabol. Gri y = x² parabolünün tepesi orijinde. Mavi y = (x − 2)² − 3 parabolünün tepesi T(2, −3) kırmızı noktada. Orijinden T'ye sarı bir ok: 2 sağa, 3 aşağı.](gorsel/ayt-matematik/02-03-oteleme.svg "İki parabol aynı şekilde; mavi olan grinin 2 birim sağa, 3 birim aşağı kaydırılmış hâli.")

**Kural.** $y = a(x - r)^2 + k$ grafiği, $y = ax^2$ grafiğinin tepesi $(0, 0)$'dan $(r, k)$'ye taşınmış hâlidir: $r > 0$ ise sağa, $r < 0$ ise sola $|r|$ birim; $k > 0$ ise yukarı, $k < 0$ ise aşağı $|k|$ birim.

$|a|$ büyüdükçe parabolün kolları daralır (y eksenine yaklaşır), $|a|$ küçüldükçe açılır.

## Grafikten $a$, $b$, $c$ ve $\Delta$'nın işaretini okumak

**Örnek.** Aşağıdaki grafik $f(x) = ax^2 + bx + c$ parabolüne aittir. Üzerinde hiç sayı yok; yine de katsayıların işaretlerini bulabiliriz.

![Kolları yukarı doğru parabol. Tepe noktası T(r, k), y ekseninin solunda ve x ekseninin altında; kesikli çizgi r < 0 gösteriyor. Parabol y eksenini orijinin altında, (0, c) noktasında kesiyor (c < 0). x eksenini iki noktada kesiyor (Δ > 0).](gorsel/ayt-matematik/02-03-isaret.svg "Sırayla oku: kollar a'yı, y ekseni c'yi, tepenin yeri b'yi, x ekseniyle kesişme Δ'yı verir.")

- Kollar yukarı: $a > 0$.
- y eksenini orijinin altında kesiyor: $f(0) = c < 0$.
- Tepe y ekseninin solunda: $r = -\frac{b}{2a} < 0$. $a > 0$ olduğundan $b > 0$.
- x eksenini iki noktada kesiyor: $\Delta = b^2 - 4ac > 0$.

**Kural.**

| Grafikte bak | Bilgi |
|---|---|
| Kolların yönü | yukarı $a > 0$, aşağı $a < 0$ |
| y eksenini kestiği yer $(0, c)$ | orijinin üstü $c > 0$, altı $c < 0$, orijin $c = 0$ |
| Tepenin y eksenine göre yeri | sağda $(r > 0)$: $a$ ile $b$ **zıt** işaretli; solda $(r < 0)$: $a$ ile $b$ **aynı** işaretli; y ekseni üstünde: $b = 0$ |
| x ekseniyle ortak nokta | iki nokta $\Delta > 0$, teğet $\Delta = 0$, kesmiyor $\Delta < 0$ |

$b$'nin işaretini doğrudan okuyamazsın; önce $a$'yı, sonra tepenin yerini bulup $r = -\frac{b}{2a}$ eşitliğinden çıkarırsın.

## ÖSYM tuzakları

> **$r$'nin işaretini ters okumak:** $a(x + 3)^2 - 1$ parabolünün tepesi $(-3, -1)$'dir. Parantezin içindeki işaretin tersi $r$'yi verir; $k$ ise olduğu gibi okunur.

> **Kareye tamamlarken $a$'yı unutmak:** $2x^2 - 8x + 6$ için $(x - 2)^2 - 2$ yazmak yanlıştır. Önce $a$ paranteze alınır, tamamlanan $-4$ de $a$ ile çarpılır: $2(x - 2)^2 - 2$.

> **Negatif $a$'da işaret hatası:** $-x^2 + 2x + 3 = -(x^2 - 2x) + 3$ olur. Parantezin içindeki $2x$'in işareti değişir; $-(x^2 + 2x)$ yazan tepeyi $x = -1$'de bulur.

> **$b$'yi tepenin yerinden doğrudan okumak:** "Tepe sağda, öyleyse $b > 0$" yanlıştır. Tepe sağdaysa $a$ ile $b$ zıt işaretlidir; kollar yukarıysa $b < 0$ olur.

> **Ötelemede yönü karıştırmak:** $y = (x - 2)^2$ grafiği $y = x^2$'nin $2$ birim **sağa** kaydırılmışıdır, sola değil.

## Kendini dene

### Soru 1
$f(x) = 3x^2 + 12x + 7$ fonksiyonunun tepe noktası biçimi aşağıdakilerden hangisidir?

A) $3(x - 2)^2 - 5$
B) $3(x + 2)^2 - 5$
C) $3(x + 2)^2 + 7$
D) $3(x + 2)^2 + 3$
E) $(x + 2)^2 + 3$

**Cevap:** B
**Çözüm:** $f(x) = 3(x^2 + 4x) + 7 = 3\big((x + 2)^2 - 4\big) + 7 = 3(x + 2)^2 - 12 + 7 = 3(x + 2)^2 - 5$. Kontrol: $r = -\frac{12}{6} = -2$, $f(-2) = 12 - 24 + 7 = -5$. D, tamamlanan $-4$'ü $3$ ile çarpmayı unutmaktır; A, $r$'nin işaretini ters almaktır.

### Soru 2
$f(x) = -2(x - 1)(x + 3)$ fonksiyonu için aşağıdakilerden hangisi **yanlıştır**?

A) Grafiğin kolları aşağı doğrudur.
B) Grafik x eksenini $-3$ ve $1$ noktalarında keser.
C) Grafiğin simetri ekseni $x = -1$ doğrusudur.
D) Grafik y eksenini $(0, -6)$ noktasında keser.
E) Fonksiyonun en büyük değeri $8$'dir.

**Cevap:** D
**Çözüm:** $f(0) = -2 \cdot (-1) \cdot 3 = 6$; grafik y eksenini $(0, 6)$'da keser, D yanlıştır. $a = -2 < 0$ (A doğru), kökler $1$ ve $-3$ (B doğru), $r = \frac{1 + (-3)}{2} = -1$ (C doğru), $f(-1) = -2 \cdot (-2) \cdot 2 = 8$ (E doğru).

### Soru 3
$f(x) = ax^2 + bx + c$ parabolünün kolları yukarı doğrudur. Parabol y eksenini orijinin üstünde keser ve tepe noktası y ekseninin sağında, x ekseninin altındadır.

Buna göre aşağıdakilerden hangisi doğrudur?

A) $a > 0$, $b > 0$, $c > 0$
B) $a > 0$, $b < 0$, $c < 0$
C) $a > 0$, $b < 0$, $c > 0$
D) $a < 0$, $b < 0$, $c > 0$
E) $a > 0$, $b > 0$, $c < 0$

**Cevap:** C
**Çözüm:** Kollar yukarı: $a > 0$. y eksenini orijinin üstünde keser: $c = f(0) > 0$. Tepe sağda: $r = -\frac{b}{2a} > 0$, $a > 0$ olduğundan $b < 0$. A, "tepe sağda, öyleyse $b$ pozitif" hatasıdır; B, tepenin x ekseninin altında olmasını $c$ ile karıştırmaktır.

## Özet kartı

- Tepe biçimi: $f(x) = a(x - r)^2 + k$, $r = -\frac{b}{2a}$, $k = \frac{4ac - b^2}{4a}$; kareye tamamlarken önce $a$'yı paranteze al.
- Çarpan biçimi: $f(x) = a(x - x_1)(x - x_2)$, yalnızca $\Delta \ge 0$ iken; $r = \frac{x_1 + x_2}{2}$.
- Çizim sırası: yön ($a$), tepe, $(0, c)$, kökler, simetrik nokta.
- $y = a(x - r)^2 + k$, $y = ax^2$'nin tepesi $(r, k)$'ye ötelenmiş hâlidir.
- İşaret okuma: kollar $\to a$, y ekseni $\to c$, tepenin yeri $\to b$ ($r > 0$ ise $a$, $b$ zıt işaretli), kesişim sayısı $\to \Delta$.
- $a > 0$ ise görüntü kümesi $[k, \infty)$, $a < 0$ ise $(-\infty, k]$.

## Sonraki adım

Alıştırmaya geç (aşağıdaki düğme). Sonraki ders **Bazı Elemanları Verilen Parabol Denklemini Yazma**: bugün denklemden grafiğe gittin; orada tepe noktası, kökler ya da birkaç nokta verilen bir grafikten denkleme geri döneceksin. Bugünkü iki biçim orada da asıl aracın olacak.
