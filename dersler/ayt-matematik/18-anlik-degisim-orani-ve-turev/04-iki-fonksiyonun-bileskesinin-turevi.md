---
baslik: İki Fonksiyonun Bileşkesinin Türevi
ders: ayt-matematik
sure: 25 dk
kaynak: MEBİ Konu Özeti 957e8bbbb8
guncelleme: 2026-12-12
---
# İki Fonksiyonun Bileşkesinin Türevi

<div class="giris" dir="rtl" lang="ar">

**الدرس ده عن إيه؟** عن مشتقة دالة جوّه دالة، يعني الدالة المركّبة (bileşke fonksiyon)، زي قوس مرفوع لأُس، من غير ما تفك القوس.

- هتتعلم قاعدة السلسلة (zincir kuralı): مشتقة الدالة اللي برّه عند اللي جوّه، مضروبة في مشتقة اللي جوّه.
- هتعرف تجيب مشتقة أي قوس مرفوع لأُس، ومشتقة الجذر التربيعي بسرعة.
- هتحسب المشتقة من جدول قيم أو من رسمة فيها مماس (teğet).

**ليه مهم؟** أغلب الدوال اللي هتشتقها في AYT من هنا ورايح فيها قوس جوّه قوس، والغلطة المشهورة إنك تنسى تضرب في مشتقة اللي جوّه.

خد بالك من الخطوة دي بس، والباقي سهل.

</div>

**Bu dersin sonunda:** $f(g(x))$ biçimindeki bir fonksiyonun türevini zincir kuralıyla alabilecek; $(x^2 + 1)^5$ ya da $\sqrt{x^2 + 9}$ gibi ifadeleri açmadan türevleyebilecek, kuralı tablo ve grafikten verilen değerlerle kullanabileceksin.

> **AYT'de yeri:** "$f(x) = (3x - 1)^4$ ise $f'(1)$ kaçtır?", "$g(1) = 3$, $g'(1) = 2$, $f'(3) = -4$ ise $(f \circ g)'(1)$ kaçtır?", "$f(2x - 1) = x^3 + x$ ise $f'(3)$ kaçtır?" kalıplarında doğrudan gelir. Teğet, artan–azalan ve maksimum–minimum sorularında da türev çoğu zaman zincir kuralıyla alınır.

## Önce hatırla

<details><summary>Önceki dersten: $f(x) = x^2(x - 3)$ ise $f'(2)$ kaçtır?</summary>
Çarpım kuralı: $f'(x) = 2x(x - 3) + x^2 \cdot 1$. $f'(2) = 4 \cdot (-1) + 4 = 0$. Türevleri çarpan ($2x \cdot 1 = 4$) yanlış sonuca ulaşır.
</details>

<details><summary>Önceki dersten: $f(1) = 2$, $f'(1) = 3$, $g(1) = 4$, $g'(1) = 1$ ise $\left(\frac{f}{g}\right)'(1)$ kaçtır?</summary>
$\frac{f'g - fg'}{g^2} = \frac{3 \cdot 4 - 2 \cdot 1}{16} = \frac{10}{16} = \frac{5}{8}$. Sıra önemli: önce payın türevi çarpı payda.
</details>

## Fonksiyon içinde fonksiyon

$h(x) = (x^2 + 1)^5$ fonksiyonunun türevini almak istiyoruz. Parantezi açmak mümkün ama uzun: beş özdeş çarpanı çarpıp altı terimli bir polinom bulmak gerekir. Bunun yerine fonksiyonun **nasıl kurulduğuna** bakalım:

- Önce $x$'ten $u = x^2 + 1$ hesaplanıyor (içteki fonksiyon $g$),
- sonra $u$'nun beşinci kuvveti alınıyor (dıştaki fonksiyon $f(u) = u^5$).

Yani $h(x) = f(g(x)) = (f \circ g)(x)$ bir **bileşke fonksiyondur**. Bileşkede önce sağdaki ($g$), sonra soldaki ($f$) uygulanır.

## Zincir kuralı

**Örnek.** $y = (x^2 + 1)^5$ için $u = x^2 + 1$ diyelim. Böylece $y = u^5$ olur.

$$\frac{dy}{du} = 5u^4, \qquad \frac{du}{dx} = 2x$$

İki türevi çarparız:

$$\frac{dy}{dx} = \frac{dy}{du} \cdot \frac{du}{dx} = 5u^4 \cdot 2x = 5(x^2 + 1)^4 \cdot 2x = 10x(x^2 + 1)^4$$

$x = 1$'de: $10 \cdot 1 \cdot 2^4 = 160$.

![Akış şeması: x'ten u = g(x)'e giden okta du/dx = g′(x), u'dan y = f(u) = f(g(x))'e giden okta dy/du = f′(u) yazıyor. x'ten doğrudan y'ye giden kesikli okta dy/dx = f′(g(x)) · g′(x) yazıyor.](gorsel/ayt-matematik/18-04-zincir.svg "x'ten y'ye giden yolda her halkanın türevi çarpılır: zincirin halkaları gibi.")

**Kural.** $f$ ve $g$ türevlenebilir fonksiyonlar olmak üzere

$$(f \circ g)'(x) = f'\big(g(x)\big) \cdot g'(x)$$

$u = g(x)$ ve $y = f(u)$ yazılırsa aynı kural

$$\frac{dy}{dx} = \frac{dy}{du} \cdot \frac{du}{dx}$$

biçimini alır. Buna **zincir kuralı** denir. Sözle: "dıştakinin türevi (içteki aynen kalarak) çarpı içtekinin türevi".

**Neden çarpılır?** Türev bir değişim oranıdır. $x$ bir birim değişince $u$ yaklaşık $3$ birim, $u$ bir birim değişince $y$ yaklaşık $2$ birim değişiyorsa, $x$'in bir birimlik değişimi $y$'yi yaklaşık $3 \cdot 2 = 6$ birim değiştirir. Ardışık değişim oranları çarpılır.

### Değerlerle zincir kuralı

**Örnek.** $g(1) = 3$, $g'(1) = 2$, $f'(1) = 5$, $f'(3) = -4$ veriliyor. $(f \circ g)'(1)$ kaçtır?

$$(f \circ g)'(1) = f'\big(g(1)\big) \cdot g'(1) = f'(3) \cdot 2 = -4 \cdot 2 = -8$$

Burada $f'(1) = 5$ bilgisi **kullanılmaz**: dıştaki fonksiyonun türevi $x = 1$'de değil, $g(1) = 3$'te alınır. Soru yazarı bu yüzden $f'(1)$'i de verir; $f'(1) \cdot g'(1) = 10$ yanlış cevabı seçeneklerde bekler.

Sıra da önemlidir: $(g \circ f)'(1) = g'\big(f(1)\big) \cdot f'(1)$ başka bir sayıdır ve bunun için $f(1)$ değeri gerekir.

## Kuvvet ve kök için kısa yollar

**Örnek.** $y = (3x - 1)^4$ için içteki $3x - 1$, türevi $3$:

$$y' = 4(3x - 1)^3 \cdot 3 = 12(3x - 1)^3, \qquad y'(1) = 12 \cdot 2^3 = 96$$

**Kural (sonuç).** $a \in \mathbb{R}$, $n \in \mathbb{Q}$ ve $f$ türevlenebilir olmak üzere

$$y = a \cdot [f(x)]^n \quad\Rightarrow\quad y' = a \cdot n \cdot [f(x)]^{n-1} \cdot f'(x)$$

Bu, türev alma kuralları dersindeki $(a x^n)' = a n x^{n-1}$ kuralının aynısıdır; yalnızca sonuna içteki ifadenin türevi eklenir. $n$ negatif ya da kesirli olabilir (o durumda $f(x) \ne 0$ olmalı).

**Örnek (negatif üs).** $y = \dfrac{1}{(x^2 + 1)^2} = (x^2 + 1)^{-2}$:

$$y' = -2(x^2 + 1)^{-3} \cdot 2x = \frac{-4x}{(x^2 + 1)^3}, \qquad y'(1) = \frac{-4}{8} = -\frac{1}{2}$$

Bölüm kuralıyla da aynı sonuç çıkar, ama zincir kuralı daha kısadır.

**Kök için pratik bilgi.** $\sqrt{f(x)} = [f(x)]^{1/2}$ olduğundan

$$y = \sqrt{f(x)} \quad\Rightarrow\quad y' = \frac{f'(x)}{2\sqrt{f(x)}}$$

**Örnek.** $y = \sqrt{x^2 + 9}$ ise $y' = \dfrac{2x}{2\sqrt{x^2 + 9}} = \dfrac{x}{\sqrt{x^2 + 9}}$. $x = 4$'te: $\frac{4}{\sqrt{25}} = \frac{4}{5}$.

| Fonksiyon | Dış | İç | Türev |
|---|---|---|---|
| $(x^2 + 1)^5$ | $u^5$ | $x^2 + 1$ | $5(x^2 + 1)^4 \cdot 2x$ |
| $(3x - 1)^4$ | $u^4$ | $3x - 1$ | $4(3x - 1)^3 \cdot 3$ |
| $(x^2 + 1)^{-2}$ | $u^{-2}$ | $x^2 + 1$ | $-2(x^2 + 1)^{-3} \cdot 2x$ |
| $\sqrt{x^2 + 9}$ | $\sqrt{u}$ | $x^2 + 9$ | $\dfrac{2x}{2\sqrt{x^2 + 9}}$ |

**Başka kurallarla birlikte.** $y = x(2x + 1)^3$ bir çarpımdır; ikinci çarpanın türevi zincir kuralıyla alınır:

$$y' = 1 \cdot (2x + 1)^3 + x \cdot 3(2x + 1)^2 \cdot 2$$

$x = 0$'da $y' = 1 + 0 = 1$.

## Grafikten zincir kuralı

Bir fonksiyonun bir noktadaki türevi, grafiğine o noktada çizilen **teğetin eğimidir**. Fonksiyonun kuralı bilinmese de grafik ve teğet yeter.

**Örnek.** Aşağıda $y = f(x)$ fonksiyonunun grafiği ve grafiğe $x = 3$ apsisli noktada çizilen teğet verilmiştir. $h(x) = f(x^2 - 1)$ ise $h'(2)$ kaçtır?

![Koordinat düzleminde yukarı doğru açılan, en alçak noktası (1, 1) olan mavi y = f(x) eğrisi. Eğriye (3, 3) noktasında kırmızı bir teğet doğru çizilmiş; teğet y eksenini (0, −3) noktasında kesiyor.](gorsel/ayt-matematik/18-04-teget.svg "Teğetin eğimini iki noktasından bul: (0, −3) ve (3, 3). Bu eğim f′(3)'tür.")

1. Teğet $(0, -3)$ ve $(3, 3)$ noktalarından geçiyor: eğim $\frac{3 - (-3)}{3 - 0} = 2$, yani $f'(3) = 2$.
2. $h'(x) = f'(x^2 - 1) \cdot 2x$.
3. $x = 2$'de içteki ifade $2^2 - 1 = 3$: $h'(2) = f'(3) \cdot 4 = 2 \cdot 4 = 8$.

İçteki ifadenin değeri ($3$), grafikte teğetin çizildiği noktayı gösterir. Soru bu yüzden teğeti $x = 3$'te çizmiştir.

### Bileşke içeren eşitlikten türev

**Örnek.** $f(2x - 1) = x^3 + x$ ise $f'(3)$ kaçtır?

Eşitliğin iki tarafının da $x$'e göre türevini al. Sol taraf bir bileşkedir:

$$f'(2x - 1) \cdot 2 = 3x^2 + 1$$

$f'(3)$ için içteki ifade $3$ olmalı: $2x - 1 = 3$, $x = 2$. Yerine koy: $2f'(3) = 13$, $f'(3) = \frac{13}{2}$.

> **Tuzak:** $x = 3$ yazmak. Türevi istenen nokta **içteki ifadenin** değeridir; önce $2x - 1 = 3$ denklemini çöz.

## ÖSYM tuzakları

> **İçtekinin türevini unutmak:** $\big((x^2 + 1)^5\big)' = 5(x^2 + 1)^4$ yazıp bırakmak en sık hatadır. Sonuna $\cdot\, 2x$ gelir.

> **Dış türevi yanlış noktada almak:** $(f \circ g)'(a) = f'\big(g(a)\big) \cdot g'(a)$; $f'(a) \cdot g'(a)$ değil. Soruda verilen $f'(a)$ çoğu zaman çeldiricidir.

> **$f \circ g$ ile $g \circ f$'yi karıştırmak:** Önce içteki fonksiyon uygulanır; $(g \circ f)'(a) = g'\big(f(a)\big) \cdot f'(a)$ başka bir sonuçtur.

> **Kökte 2'yi unutmak:** $\big(\sqrt{f}\big)' = \frac{f'}{2\sqrt{f}}$. Paydadaki $2$'yi ya da paydaki $f'$'yi atlayan, doğru cevabın iki katını ya da başka bir sayıyı bulur.

> **Eşitlikte $x$'i yanlış seçmek:** $f(2x - 1) = \ldots$ verildiğinde $f'(3)$ için $x = 2$ alınır, $x = 3$ değil.

## Kendini dene

### Soru 1
$y = u^3$ ve $u = x^2 - 2x$ olduğuna göre $x = 3$ için $\dfrac{dy}{dx}$ kaçtır?

A) $12$
B) $27$
C) $36$
D) $54$
E) $108$

**Cevap:** E
**Çözüm:** $x = 3$'te $u = 3$. $\frac{dy}{du} = 3u^2 = 27$, $\frac{du}{dx} = 2x - 2 = 4$; $\frac{dy}{dx} = 27 \cdot 4 = 108$. $\frac{du}{dx}$ ile çarpmayı unutan $27$, $u^2$ yerine $u$ yazan $36$ bulur.

### Soru 2
$f(x) = x \cdot (2x - 1)^3$ olduğuna göre $f'(1)$ kaçtır?

A) $1$
B) $4$
C) $6$
D) $7$
E) $9$

**Cevap:** D
**Çözüm:** Çarpım kuralı, ikinci çarpanın türevi zincir kuralıyla: $f'(x) = 1 \cdot (2x - 1)^3 + x \cdot 3(2x - 1)^2 \cdot 2$; $f'(1) = 1 + 6 = 7$. İçtekinin türevini ($2$) unutan $1 + 3 = 4$, çarpım kuralında yalnızca bir terimi yazan $1$ ya da $6$ bulur.

### Soru 3
$f$ ve $g$ türevlenebilir fonksiyonlar olmak üzere

$g(2) = 5$, $g'(2) = -3$, $f'(2) = 7$, $f'(5) = 4$

veriliyor. Buna göre $(f \circ g)'(2)$ kaçtır?

A) $-21$
B) $-12$
C) $-3$
D) $12$
E) $20$

**Cevap:** B
**Çözüm:** $(f \circ g)'(2) = f'\big(g(2)\big) \cdot g'(2) = f'(5) \cdot (-3) = -12$. Dış türevi $x = 2$'de alan $f'(2) \cdot g'(2) = -21$, $g'(2)$ yerine $g(2)$ ile çarpan $20$ bulur.

## Özet kartı

- $(f \circ g)'(x) = f'\big(g(x)\big) \cdot g'(x)$: dıştakinin türevi (içteki aynen) çarpı içtekinin türevi.
- Zincir kuralı: $u = g(x)$, $y = f(u)$ ise $\frac{dy}{dx} = \frac{dy}{du} \cdot \frac{du}{dx}$.
- $y = a[f(x)]^n \Rightarrow y' = a \cdot n \cdot [f(x)]^{n-1} \cdot f'(x)$, $n \in \mathbb{Q}$.
- $\big(\sqrt{f(x)}\big)' = \frac{f'(x)}{2\sqrt{f(x)}}$.
- Değerlerle: $(f \circ g)'(a)$ için $g(a)$, $g'(a)$ ve $f'\big(g(a)\big)$ gerekir; $f'(a)$ gerekmez.
- Grafikte $f'(k)$, $x = k$'deki teğetin eğimidir.

## Sonraki adım

Alıştırmaya geç (aşağıdaki düğme). Sonraki ders **Bir Fonksiyonun Artan ve Azalan Olduğu Aralıklar**: türevin işaretine bakarak grafiğin nerede yükselip nerede alçaldığını bulacaksın. Türevleri bu iki derste öğrendiğin kurallarla alacaksın.
