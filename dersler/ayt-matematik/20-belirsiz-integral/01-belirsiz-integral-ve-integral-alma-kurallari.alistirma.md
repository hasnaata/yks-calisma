---
baslik: Belirsiz İntegral ve İntegral Alma Kuralları · Alıştırma
ders: ayt-matematik
soru: 12
guncelleme: 2026-12-12
---
# Alıştırma: Belirsiz İntegral ve İntegral Alma Kuralları

Sorular özgündür ve ÖSYM soru tarzında yazılmıştır. Derse bakmadan çöz.

## Isınma

### Soru 1 · Kolay
$\int (3x^2 + 4x - 5)\,dx$ ifadesi aşağıdakilerden hangisidir?

A) $6x + 4 + c$
B) $x^3 + 4x^2 - 5x + c$
C) $x^3 + 2x^2 - 5x + c$
D) $3x^3 + 4x^2 - 5x + c$
E) $x^3 + 2x^2 - 5 + c$

**Cevap:** C
**Çözüm:** Terim terim: $3 \cdot \frac{x^3}{3} + 4 \cdot \frac{x^2}{2} - 5x + c = x^3 + 2x^2 - 5x + c$. A türevdir; B ve D katsayıları yeni üsse bölmemiştir; E sabit $-5$'in integralini $-5x$ yerine $-5$ yazmıştır.

### Soru 2 · Kolay
$\int \frac{1}{x^4}\,dx$ ifadesi aşağıdakilerden hangisidir?

A) $-\frac{1}{3x^3} + c$
B) $\frac{1}{3x^3} + c$
C) $-\frac{4}{x^5} + c$
D) $-\frac{1}{5x^5} + c$
E) $\frac{x^5}{5} + c$

**Cevap:** A
**Çözüm:** $\frac{1}{x^4} = x^{-4}$; üs bir artar: $\frac{x^{-3}}{-3} + c = -\frac{1}{3x^3} + c$. Kontrol: $\left(-\frac{1}{3}x^{-3}\right)' = x^{-4}$. C türevdir; D üssü artırmak yerine azaltmıştır ($-5$); B işareti kaybetmiştir; E, $\frac{1}{x^4}$'ü $x^4$ sanmıştır.

### Soru 3 · Kolay
$\int f(x)\,dx = x^4 - 2x^2 + 3x + c$ olduğuna göre $f(1)$ kaçtır?

A) $1$
B) $2$
C) $3$
D) $4$
E) $6$

**Cevap:** C
**Çözüm:** $f(x)$, sağ tarafın türevidir: $f(x) = 4x^3 - 4x + 3$, $f(1) = 4 - 4 + 3 = 3$. $2$, sağ taraftaki ifadeye $x = 1$ yazanın ($1 - 2 + 3$) cevabıdır; o ifade $f$'nin değil, integralinin değeridir.

## Orta

### Soru 4 · Orta
$\int (2x - 1)(x + 3)\,dx$ ifadesi aşağıdakilerden hangisidir?

A) $(x^2 - x)\left(\frac{x^2}{2} + 3x\right) + c$
B) $\frac{2x^3}{3} + \frac{5x^2}{2} + c$
C) $2x^3 + 5x^2 - 3x + c$
D) $\frac{2x^3}{3} + \frac{7x^2}{2} - 3x + c$
E) $\frac{2x^3}{3} + \frac{5x^2}{2} - 3x + c$

**Cevap:** E
**Çözüm:** Önce çarpımı aç: $2x^2 + 6x - x - 3 = 2x^2 + 5x - 3$. İntegral $\frac{2x^3}{3} + \frac{5x^2}{2} - 3x + c$. A, çarpanların integrallerini ayrı alıp çarpmıştır; bu yanlıştır. D açılımda $6x - x$ yerine $6x + x$ yazmıştır.

### Soru 5 · Orta
$x \neq 2$ olmak üzere $\int \frac{x^2 - 4}{x - 2}\,dx$ ifadesi aşağıdakilerden hangisidir?

A) $\frac{x^2}{2} - 2x + c$
B) $\frac{x^2}{2} + 2x + c$
C) $x^2 + 2x + c$
D) $\frac{x^2}{2} + 2 + c$
E) $\frac{x^3 - 12x}{3x^2 - 12x} + c$

**Cevap:** B
**Çözüm:** $x^2 - 4 = (x - 2)(x + 2)$ olduğundan kesir $x + 2$'ye sadeleşir. $\int (x + 2)\,dx = \frac{x^2}{2} + 2x + c$. E, pay ve paydanın integrallerini ayrı alıp bölmüştür; A çarpanı $x - 2$ sanmıştır.

### Soru 6 · Orta
$f'(x) = 6x^2 - 4x + 1$ ve $f(1) = 3$ olduğuna göre $f(2)$ kaçtır?

A) $8$
B) $10$
C) $11$
D) $12$
E) $13$

**Cevap:** D
**Çözüm:** $f(x) = 2x^3 - 2x^2 + x + c$. $f(1) = 2 - 2 + 1 + c = 1 + c = 3$, yani $c = 2$. $f(2) = 16 - 8 + 2 + 2 = 12$. $c$'yi yazmayan $10$, $f(1)$'deki $1$'i hesaba katmayıp $c = 3$ alan $13$ bulur.

### Soru 7 · Orta
$x > 0$ olmak üzere $\int x\sqrt{x}\,dx$ ifadesi aşağıdakilerden hangisidir?

A) $\frac{2}{5}x^2\sqrt{x} + c$
B) $\frac{3}{2}\sqrt{x} + c$
C) $\frac{2}{3}x\sqrt{x} + c$
D) $\frac{1}{3}x^3\sqrt{x} + c$
E) $\frac{5}{2}x^2\sqrt{x} + c$

**Cevap:** A
**Çözüm:** $x\sqrt{x} = x^{3/2}$. $\int x^{3/2}\,dx = \frac{x^{5/2}}{5/2} + c = \frac{2}{5}x^2\sqrt{x} + c$. B türevdir; E yeni üsse bölmek yerine onunla çarpmıştır; D, $\int x\,dx$ ile $\int \sqrt{x}\,dx$'i çarpmıştır.

## ÖSYM tarzı

### Soru 8 · ÖSYM tarzı
$y = f(x)$ eğrisinin her $(x, y)$ noktasındaki teğetinin eğimi $3x^2 - 2$'dir. Eğri $(1, 4)$ noktasından geçmektedir.

Buna göre bu eğri y eksenini hangi noktada keser?

A) $(0, 0)$
B) $(0, 1)$
C) $(0, 3)$
D) $(0, 4)$
E) $(0, 5)$

**Cevap:** E
**Çözüm:** Teğetin eğimi türevdir: $f'(x) = 3x^2 - 2$, $f(x) = x^3 - 2x + c$. $f(1) = -1 + c = 4$ ise $c = 5$. y ekseninde $x = 0$: $f(0) = 5$. $(0, 4)$, verilen noktanın ordinatını doğrudan alan; $(0, 0)$, $c$'yi unutan öğrencinin cevabıdır.

### Soru 9 · ÖSYM tarzı
$f''(x) = 12x - 6$, $f'(1) = 4$ ve $f(0) = 2$ olduğuna göre $f(1)$ kaçtır?

A) $1$
B) $2$
C) $3$
D) $5$
E) $7$

**Cevap:** D
**Çözüm:** $f'(x) = 6x^2 - 6x + c_1$; $f'(1) = c_1 = 4$. $f(x) = 2x^3 - 3x^2 + 4x + c_2$; $f(0) = c_2 = 2$. $f(1) = 2 - 3 + 4 + 2 = 5$. İlk sabiti ($c_1$) unutan $1$ bulur; ikinci sabiti unutan $3$ bulur.

### Soru 10 · ÖSYM tarzı
Düz bir yolda duran bir araç harekete geçiyor. Aracın $t$. saniyedeki hızı $v(t) = 6t + 4$ m/s'dir. Aracın aldığı yol $s(t)$ metre olmak üzere $s'(t) = v(t)$ ve $s(0) = 0$'dır.

Buna göre araç ilk $5$ saniyede kaç metre yol alır?

A) $34$
B) $95$
C) $110$
D) $125$
E) $170$

**Cevap:** B
**Çözüm:** $s(t) = 3t^2 + 4t + c$ ve $s(0) = 0$ ise $c = 0$. $s(5) = 75 + 20 = 95$ m. $34$, $5$. saniyedeki hızdır ($v(5)$); E, hızı süreyle çarpmıştır ($34 \cdot 5$), oysa hız sabit değildir.

### Soru 11 · ÖSYM tarzı
Bir atölyede $x$ adet ürün üretmenin toplam maliyeti $M(x)$ TL'dir. Maliyetin üretim miktarına göre değişim hızı

$$M'(x) = 2x + 10$$

ile veriliyor. Hiç üretim yapılmasa bile ödenen sabit gider $M(0) = 500$ TL'dir.

Buna göre $20$ adet ürün üretmenin toplam maliyeti kaç TL'dir?

A) $600$
B) $700$
C) $1000$
D) $1100$
E) $1200$

**Cevap:** D
**Çözüm:** $M(x) = x^2 + 10x + c$ ve $M(0) = c = 500$. $M(20) = 400 + 200 + 500 = 1100$ TL. Sabit gideri eklemeyen $600$ bulur; $1000$, $2x$'in integralini $2x^2$ yazıp sabit gideri unutanın ($800 + 200$) cevabıdır.

### Soru 12 · ÖSYM tarzı
Aşağıda $f$ fonksiyonunun türevi olan $y = f'(x)$ doğrusunun grafiği verilmiştir.

![Koordinat düzleminde yükselen bir doğru. y eksenini −2'de, x eksenini 1'de kesiyor. Doğrunun yanında y = f′(x) yazıyor.](gorsel/ayt-matematik/20-01-soru12.svg "Doğru (0, −2) ve (1, 0) noktalarından geçiyor.")

$f(0) = 3$ olduğuna göre $f$ fonksiyonunun alabileceği en küçük değer kaçtır?

A) $1$
B) $2$
C) $3$
D) $4$
E) $5$

**Cevap:** B
**Çözüm:** Doğrunun eğimi $\frac{0 - (-2)}{1 - 0} = 2$, yani $f'(x) = 2x - 2$. $f(x) = x^2 - 2x + c$ ve $f(0) = c = 3$. $f'(x) = 0$ için $x = 1$; $f$ burada en küçük değerini alır: $f(1) = 1 - 2 + 3 = 2$. $1$, en küçük değerin alındığı $x$; $3$ ise $f(0)$'dır.
