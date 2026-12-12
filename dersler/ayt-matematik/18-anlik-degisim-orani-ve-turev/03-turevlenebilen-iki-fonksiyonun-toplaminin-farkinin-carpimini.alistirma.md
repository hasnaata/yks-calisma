---
baslik: Türevlenebilen İki Fonksiyonun Toplamının, Farkının, Çarpımının ve Bölümünün Türevi · Alıştırma
ders: ayt-matematik
soru: 12
guncelleme: 2026-12-12
---
# Alıştırma: Türevlenebilen İki Fonksiyonun Toplamının, Farkının, Çarpımının ve Bölümünün Türevi

Sorular özgündür ve ÖSYM soru tarzında yazılmıştır. Derse bakmadan çöz.

## Isınma

### Soru 1 · Kolay
$f(x) = 4x^3 - 2x^2 + 7x - 1$ olduğuna göre $f'(-1)$ kaçtır?

A) $9$
B) $15$
C) $19$
D) $23$
E) $25$

**Cevap:** D
**Çözüm:** Toplamın türevi terimlerin türevlerinin toplamıdır: $f'(x) = 12x^2 - 4x + 7$. $f'(-1) = 12 + 4 + 7 = 23$. $-4x$ terimini $-1$ için $-4$ alan $15$ bulur.

### Soru 2 · Kolay
$f(x) = \dfrac{x + 3}{x - 2}$ olduğuna göre $f'(4)$ kaçtır?

A) $-\frac{5}{4}$
B) $\frac{1}{2}$
C) $1$
D) $\frac{5}{4}$
E) $\frac{7}{2}$

**Cevap:** A
**Çözüm:** $f'(x) = \frac{1 \cdot (x - 2) - (x + 3) \cdot 1}{(x - 2)^2} = \frac{-5}{(x - 2)^2}$, $f'(4) = -\frac{5}{4}$. Paydaki sırayı ters yazan $\frac{5}{4}$, türevlerin bölümünü alan $1$ bulur; $\frac{7}{2}$ ise $f(4)$ değeridir.

### Soru 3 · Kolay
$f(x) = (2x - 1)(x^2 + 3)$ olduğuna göre $f'(1)$ kaçtır?

A) $4$
B) $10$
C) $12$
D) $14$
E) $16$

**Cevap:** B
**Çözüm:** $f'(x) = 2(x^2 + 3) + (2x - 1) \cdot 2x$; $f'(1) = 2 \cdot 4 + 1 \cdot 2 = 10$. Türevleri çarpan ($2 \cdot 2x$) $4$ bulur. Açarak kontrol: $f(x) = 2x^3 - x^2 + 6x - 3$, $f'(1) = 6 - 2 + 6 = 10$.

## Orta

### Soru 4 · Orta
$f$ ve $g$ türevlenebilir fonksiyonlar olmak üzere

$f(2) = 6$, $f'(2) = 1$, $g(2) = 3$, $g'(2) = -2$

olduğuna göre $\left(\dfrac{f}{g}\right)'(2)$ kaçtır?

A) $-\frac{5}{3}$
B) $-1$
C) $\frac{5}{3}$
D) $5$
E) $15$

**Cevap:** C
**Çözüm:** $\frac{f'(2)g(2) - f(2)g'(2)}{g^2(2)} = \frac{1 \cdot 3 - 6 \cdot (-2)}{9} = \frac{15}{9} = \frac{5}{3}$. Sırayı ters yazan $-\frac{5}{3}$ bulur. Paydayı kare almayan $5$, paydayı hiç yazmayan $15$ bulur.

### Soru 5 · Orta
$f(x) = (x^2 + 1)\sqrt{x}$ olduğuna göre $f'(4)$ kaçtır?

A) $2$
B) $\frac{17}{4}$
C) $16$
D) $\frac{65}{4}$
E) $\frac{81}{4}$

**Cevap:** E
**Çözüm:** $\sqrt{x} = x^{1/2}$, türevi $\frac{1}{2\sqrt{x}}$. $f'(x) = 2x\sqrt{x} + (x^2 + 1) \cdot \frac{1}{2\sqrt{x}}$; $f'(4) = 8 \cdot 2 + 17 \cdot \frac{1}{4} = 16 + \frac{17}{4} = \frac{81}{4}$. Yalnızca ilk terimi yazan $16$, $(x^2 + 1)$ çarpanını unutan $16 + \frac{1}{4} = \frac{65}{4}$, türevleri çarpan $8 \cdot \frac{1}{4} = 2$ bulur.

### Soru 6 · Orta
$g$ türevlenebilir bir fonksiyon ve $f(x) = x^3 \cdot g(x)$ olmak üzere $g(1) = 2$ ve $f'(1) = 10$ veriliyor.

Buna göre $g'(1)$ kaçtır?

A) $4$
B) $6$
C) $8$
D) $10$
E) $12$

**Cevap:** A
**Çözüm:** $f'(x) = 3x^2 g(x) + x^3 g'(x)$; $f'(1) = 3 \cdot 2 + g'(1) = 10$, buradan $g'(1) = 4$. $f'(1)$'i doğrudan $g'(1)$ sanan $10$, ilk terimde $3x^2$ çarpanını unutup yalnızca $g(1)$'i çıkaran $10 - 2 = 8$ bulur.

### Soru 7 · Orta
$h(x) = (x - 1)(x - 2)(x - 3)$ olduğuna göre $h'(2)$ kaçtır?

A) $-3$
B) $-2$
C) $-1$
D) $0$
E) $2$

**Cevap:** C
**Çözüm:** Üç çarpanlı kuralda $x = 2$ için $(x - 2)$ çarpanını içeren terimler sıfır olur; geriye $(2 - 1) \cdot 1 \cdot (2 - 3) = -1$ kalır. Açarak kontrol: $h(x) = x^3 - 6x^2 + 11x - 6$, $h'(2) = 12 - 24 + 11 = -1$. $0$, $h(2)$ değeridir; türevi sıfır olan çarpan yüzünden $h'(2)$'yi de $0$ sanmak yanlıştır.

## ÖSYM tarzı

### Soru 8 · ÖSYM tarzı
Aşağıda doğrusal $f$ ve $g$ fonksiyonlarının grafikleri verilmiştir.

![Koordinat düzleminde iki doğru. Mavi y = f(x) doğrusu (0, −2) ve (4, 2) noktalarından geçerek yükseliyor, x eksenini 2'de kesiyor. Kırmızı y = g(x) doğrusu (0, 6) ve (3, 0) noktalarından geçerek iniyor.](gorsel/ayt-matematik/18-03-soru8.svg "Değeri grafikten, türevi doğrunun eğiminden oku.")

$h(x) = f(x) \cdot g(x)$ olduğuna göre $h'(2)$ kaçtır?

A) $-4$
B) $-2$
C) $0$
D) $2$
E) $4$

**Cevap:** D
**Çözüm:** $f$'nin eğimi $\frac{2 - (-2)}{4 - 0} = 1$, $g$'nin eğimi $\frac{0 - 6}{3 - 0} = -2$. $x = 2$'de $f(2) = 0$, $g(2) = -4 + 6 = 2$. $h'(2) = f'(2)g(2) + f(2)g'(2) = 1 \cdot 2 + 0 = 2$. Türevleri çarpan $-2$, $h(2) = 0$ olduğu için türevi de $0$ sanan $0$ bulur.

### Soru 9 · ÖSYM tarzı
Bir ürünün fiyatı ve aylık satış adedi zamanla değişmektedir. Aylık gelir, fiyat ile satış adedinin çarpımıdır. Belli bir anda:

- fiyat $50$ TL'dir ve ayda $2$ TL artmaktadır,
- aylık satış $300$ adettir ve ayda $10$ adet azalmaktadır.

Buna göre bu anda aylık gelirin değişim hızı ayda kaç TL'dir?

A) $-500$
B) $-20$
C) $100$
D) $600$
E) $1100$

**Cevap:** C
**Çözüm:** Gelir $G = p \cdot q$ ise $G' = p' \cdot q + p \cdot q' = 2 \cdot 300 + 50 \cdot (-10) = 600 - 500 = 100$. Yalnızca fiyat artışının etkisini alan $600$, yalnızca satış düşüşünü alan $-500$, türevleri çarpan $2 \cdot (-10) = -20$ bulur.

### Soru 10 · ÖSYM tarzı
Sıfır değeri almayan türevlenebilir bir $f$ fonksiyonu için **göreli değişim oranı**

$$G_f(x) = \frac{f'(x)}{f(x)}$$

biçiminde tanımlanıyor. $f$ ve $g$ sıfır değeri almayan türevlenebilir fonksiyonlar olmak üzere $G_f(1) = 3$ ve $G_g(1) = -1$'dir.

Buna göre $G_{f/g}(1)$ kaçtır?

A) $-3$
B) $-1$
C) $2$
D) $3$
E) $4$

**Cevap:** E
**Çözüm:** $\frac{(f/g)'}{f/g} = \frac{f'g - fg'}{g^2} \cdot \frac{g}{f} = \frac{f'}{f} - \frac{g'}{g}$. Yani $G_{f/g} = G_f - G_g = 3 - (-1) = 4$. Çıkarmak yerine toplayan $2$ bulur ($2$, çarpımın göreli değişim oranıdır); $-3$, iki oranı çarpan birinin sonucudur.

### Soru 11 · ÖSYM tarzı
Bir dikdörtgenin kenar uzunlukları zamanla değişmektedir. $t$. saniyede kısa kenar $t + 2$ cm, uzun kenar $10 - t$ cm'dir ($0 < t < 4$).

Buna göre $t = 1$ anında dikdörtgenin alanı saniyede kaç cm² artmaktadır?

A) $-1$
B) $6$
C) $9$
D) $12$
E) $27$

**Cevap:** B
**Çözüm:** $A(t) = (t + 2)(10 - t)$, $A'(t) = 1 \cdot (10 - t) + (t + 2) \cdot (-1) = 8 - 2t$; $A'(1) = 6$. $27$, $t = 1$ anındaki alandır. Türevleri çarpan $1 \cdot (-1) = -1$, yalnızca ilk terimi alan $9$, ikinci terimin işaretini kaybeden $12$ bulur.

### Soru 12 · ÖSYM tarzı
Bir atölyede $x$ ürün üretmenin toplam maliyeti $C(x)$ TL'dir. Ürün başına ortalama maliyet

$$O(x) = \frac{C(x)}{x}$$

ile hesaplanır. $C(100) = 5000$ ve $C'(100) = 40$ olduğuna göre $O'(100)$ kaçtır?

A) $-1$
B) $-0{,}1$
C) $0$
D) $0{,}1$
E) $0{,}4$

**Cevap:** B
**Çözüm:** $O'(x) = \frac{C'(x) \cdot x - C(x) \cdot 1}{x^2}$; $O'(100) = \frac{40 \cdot 100 - 5000}{10\,000} = \frac{-1000}{10\,000} = -0{,}1$. Ortalama maliyet bu noktada azalmaktadır. Paydaki sırayı ters yazan $0{,}1$ bulur. Yalnızca $\frac{C'(100)}{100} = 0{,}4$ hesabını yapan, bölüm kuralındaki ikinci terimi unutmuştur.
