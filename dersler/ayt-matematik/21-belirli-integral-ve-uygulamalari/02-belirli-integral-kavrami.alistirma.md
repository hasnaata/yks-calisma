---
baslik: Belirli İntegral Kavramı · Alıştırma
ders: ayt-matematik
soru: 12
guncelleme: 2026-12-12
---
# Alıştırma: Belirli İntegral Kavramı

Sorular özgündür ve ÖSYM soru tarzında yazılmıştır. Derse bakmadan çöz.

## Isınma

### Soru 1 · Kolay
$$\int_1^3 (2x + 3)\,dx$$

integralinin değeri kaçtır?

A) $14$
B) $16$
C) $18$
D) $20$
E) $22$

**Cevap:** A
**Çözüm:** Ters türev $x^2 + 3x$: $F(3) - F(1) = 18 - 4 = 14$. Alt sınırı unutan yalnızca $F(3) = 18$ yazar; çıkarma yerine toplayan $18 + 4 = 22$ bulur.

### Soru 2 · Kolay
$$\int_0^2 (x^3 - x)\,dx$$

integralinin değeri kaçtır?

A) $1$
B) $2$
C) $4$
D) $6$
E) $8$

**Cevap:** B
**Çözüm:** Ters türev $\frac{x^4}{4} - \frac{x^2}{2}$: $x = 2$ için $4 - 2 = 2$, $x = 0$ için $0$. Sonuç $2$. Eksi işaretini kaybeden $4 + 2 = 6$, ikinci terimi unutan $4$ bulur.

### Soru 3 · Kolay
$$\int_0^{\pi} \sin x\,dx$$

integralinin değeri kaçtır?

A) $-2$
B) $-1$
C) $0$
D) $1$
E) $2$

**Cevap:** E
**Çözüm:** $\sin x$'in ters türevi $-\cos x$: $(-\cos\pi) - (-\cos 0) = 1 + 1 = 2$. Ters türevi $\cos x$ alan $\cos\pi - \cos 0 = -2$ bulur; $\cos 0$'ı $0$ sanan $1$ bulur.

## Orta

### Soru 4 · Orta
$k > 1$ olmak üzere

$$\int_1^k (2x - 3)\,dx = 12$$

olduğuna göre $k$ kaçtır?

A) $3$
B) $4$
C) $5$
D) $6$
E) $7$

**Cevap:** C
**Çözüm:** $\Big[x^2 - 3x\Big]_1^k = (k^2 - 3k) - (1 - 3) = k^2 - 3k + 2$. $k^2 - 3k + 2 = 12$ ise $k^2 - 3k - 10 = 0$, $(k - 5)(k + 2) = 0$; $k > 1$ olduğundan $k = 5$. Kontrol: $25 - 15 + 2 = 12$. Alt sınırdaki $F(1) = -2$'yi atlayan $k^2 - 3k = 12$ denklemine ulaşır ve tam sayı kök bulamaz.

### Soru 5 · Orta
$$\int_1^e \left(\frac{2}{x} + 1\right)dx$$

integralinin değeri kaçtır?

A) $e - 1$
B) $e$
C) $e + 1$
D) $e + 2$
E) $2e$

**Cevap:** C
**Çözüm:** Ters türev $2\ln x + x$: $(2\ln e + e) - (2\ln 1 + 1) = (2 + e) - 1 = e + 1$. Alt sınırdaki $F(1) = 1$ değerini çıkarmayı unutan $e + 2$, $\frac{2}{x}$ teriminin ters türevini $\ln x$ alan $e$ bulur.

### Soru 6 · Orta
$$\int_0^1 9x^2\,(x^3 + 1)^2\,dx$$

integralinin değeri kaçtır?

A) $1$
B) $3$
C) $5$
D) $7$
E) $9$

**Cevap:** D
**Çözüm:** $u = x^3 + 1$, $du = 3x^2\,dx$, yani $9x^2\,dx = 3\,du$. Sınırlar: $x = 0 \Rightarrow u = 1$, $x = 1 \Rightarrow u = 2$. $\int_1^2 3u^2\,du = \Big[u^3\Big]_1^2 = 8 - 1 = 7$. Sınırları değiştirmeden $\int_0^1 3u^2\,du$ hesaplayan $1$ bulur.

### Soru 7 · Orta
$f$ doğrusal bir fonksiyon, $f(1) = 3$ ve $f(5) = 7$'dir.

Buna göre $\displaystyle\int_1^5 f(x)\,dx$ kaçtır?

A) $10$
B) $16$
C) $20$
D) $24$
E) $40$

**Cevap:** C
**Çözüm:** $[1, 5]$'te grafik x ekseninin üstündedir ve altındaki bölge paralel kenarları $3$ ile $7$, yüksekliği $4$ olan bir yamuktur: $\frac{3 + 7}{2} \cdot 4 = 20$. Kontrol: $f(x) = x + 2$, $\Big[\frac{x^2}{2} + 2x\Big]_1^5 = 22{,}5 - 2{,}5 = 20$. $2$'ye bölmeyi unutan $40$ bulur.

## ÖSYM tarzı

### Soru 8 · ÖSYM tarzı
$F$ fonksiyonu, $f$ fonksiyonunun bir ters türevidir, yani $F'(x) = f(x)$'tir. Bazı $x$ değerleri için $F(x)$ ve $f(x)$ değerleri aşağıdaki tabloda verilmiştir.

| $x$ | $0$ | $2$ | $5$ |
|---|---|---|---|
| $F(x)$ | $4$ | $7$ | $-1$ |
| $f(x)$ | $1$ | $3$ | $6$ |

Buna göre $\displaystyle\int_2^5 f(x)\,dx$ kaçtır?

A) $-8$
B) $-3$
C) $3$
D) $6$
E) $8$

**Cevap:** A
**Çözüm:** $\int_2^5 f(x)\,dx = F(5) - F(2) = -1 - 7 = -8$. $f$'nin değerlerini çıkaran $6 - 3 = 3$, sırayı ters çeviren $F(2) - F(5) = 8$ bulur.

### Soru 9 · ÖSYM tarzı
$$g(x) = \int_1^x (t^3 - 2t)\,dt$$

olduğuna göre $g'(2)$ kaçtır?

A) $\frac{3}{4}$
B) $4$
C) $6$
D) $10$
E) $12$

**Cevap:** B
**Çözüm:** Üst sınır $x$ ve alt sınır sabit olduğundan $g'(x) = x^3 - 2x$; $g'(2) = 8 - 4 = 4$. $\frac{3}{4}$, $g(2)$'nin değeridir; $10$ ise integralin içindeki fonksiyonun türevini alıp $2$ yazmaktır ($3x^2 - 2$).

### Soru 10 · ÖSYM tarzı
Bir depoya su dolduran pompanın, çalışmaya başladıktan $t$ dakika sonraki debisi

$$v(t) = 3t^2 + 2 \quad (\text{L/dk})$$

kuralıyla veriliyor.

Buna göre 1. dakika ile 3. dakika arasında depoya kaç litre su dolmuştur?

A) $24$
B) $26$
C) $28$
D) $30$
E) $33$

**Cevap:** D
**Çözüm:** Debinin integrali dolan su miktarıdır: $\int_1^3 (3t^2 + 2)\,dt = \Big[t^3 + 2t\Big]_1^3 = 33 - 3 = 30$ litre. Alt sınırı unutan $33$, $2t$ terimini unutan $27 - 1 = 26$ bulur.

### Soru 11 · ÖSYM tarzı
$a$ ve $b$ gerçek sayılar olmak üzere $f(x) = ax + b$ fonksiyonu için

$$\int_0^2 f(x)\,dx = 8 \quad\text{ve}\quad \int_1^3 f(x)\,dx = 14$$

olduğuna göre $f(4)$ kaçtır?

A) $7$
B) $9$
C) $11$
D) $13$
E) $15$

**Cevap:** D
**Çözüm:** $\int_0^2 (ax + b)\,dx = 2a + 2b = 8$, yani $a + b = 4$. $\int_1^3 (ax + b)\,dx = \frac{a(9 - 1)}{2} + 2b = 4a + 2b = 14$, yani $2a + b = 7$. Buradan $a = 3$, $b = 1$; $f(4) = 13$. $a$ ile $b$'yi karıştıran $f(x) = x + 3$ alır ve $7$ bulur.

### Soru 12 · ÖSYM tarzı
$a > 0$ olmak üzere $[0, a]$ aralığında $y = x$ doğrusunun altında kalan bölgenin alanı, aynı aralıkta $y = x^2$ eğrisinin altında kalan bölgenin alanına eşittir.

Buna göre $a$ kaçtır?

A) $\frac{1}{2}$
B) $\frac{2}{3}$
C) $1$
D) $\frac{4}{3}$
E) $\frac{3}{2}$

**Cevap:** E
**Çözüm:** $\int_0^a x\,dx = \frac{a^2}{2}$ ve $\int_0^a x^2\,dx = \frac{a^3}{3}$. Eşitlikten $\frac{a^2}{2} = \frac{a^3}{3}$, $a > 0$ ile $a = \frac{3}{2}$. Kontrol: ikisi de $\frac{9}{8}$. Oranı ters kuran $\frac{2}{3}$; iki grafiğin kesiştiği $x = 1$'i alan $1$ bulur.
