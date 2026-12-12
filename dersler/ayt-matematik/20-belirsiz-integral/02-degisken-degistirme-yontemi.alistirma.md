---
baslik: Değişken Değiştirme Yöntemi · Alıştırma
ders: ayt-matematik
soru: 12
guncelleme: 2026-12-12
---
# Alıştırma: Değişken Değiştirme Yöntemi

Sorular özgündür ve ÖSYM soru tarzında yazılmıştır. Derse bakmadan çöz.

## Isınma

### Soru 1 · Kolay
$f(x) = x^3 - 4x^2 + 1$ fonksiyonunun diferansiyeli $d\big(f(x)\big)$ aşağıdakilerden hangisidir?

A) $3x^2 - 8x$
B) $(3x^2 - 8x)\,dx$
C) $(3x^2 - 8x + 1)\,dx$
D) $\left(\frac{x^4}{4} - \frac{4x^3}{3} + x\right)dx$
E) $(3x^2 - 4x)\,dx$

**Cevap:** B
**Çözüm:** Diferansiyel, türevin yanına $dx$ yazılarak bulunur: $d\big(f(x)\big) = f'(x)\,dx = (3x^2 - 8x)\,dx$. A yalnızca türevdir, $dx$ yoktur; C sabitin türevini $1$ almış; D integral almıştır.

### Soru 2 · Kolay
$\int 2x\,(x^2 + 5)^4\,dx$ ifadesi aşağıdakilerden hangisidir?

A) $(x^2 + 5)^5 + c$
B) $8x\,(x^2 + 5)^3 + c$
C) $\frac{(x^2 + 5)^5}{10} + c$
D) $\frac{(x^2 + 5)^5}{5} + c$
E) $\frac{2x\,(x^2 + 5)^5}{5} + c$

**Cevap:** D
**Çözüm:** $u = x^2 + 5$, $du = 2x\,dx$: $\int u^4\,du = \frac{u^5}{5} + c$. Dışarıdaki $2x$ tam olarak $du$'dur; C bir de $2$'ye bölmüş, E $2x$'i dışarıda bırakmıştır.

### Soru 3 · Kolay
$\int (5x - 2)^4\,dx$ ifadesi aşağıdakilerden hangisidir?

A) $\frac{(5x - 2)^5}{25} + c$
B) $\frac{(5x - 2)^5}{5} + c$
C) $\frac{(5x - 2)^5}{20} + c$
D) $20\,(5x - 2)^3 + c$
E) $5\,(5x - 2)^5 + c$

**Cevap:** A
**Çözüm:** $u = 5x - 2$, $dx = \frac{du}{5}$: $\frac{1}{5} \cdot \frac{u^5}{5} + c = \frac{(5x - 2)^5}{25} + c$. B yalnızca yeni üsse bölmüş, içteki $5$'e bölmemiştir; D türevdir; E içteki $5$ ile çarpmıştır.

## Orta

### Soru 4 · Orta
$\int x^2\,(x^3 - 1)^5\,dx$ ifadesi aşağıdakilerden hangisidir?

A) $\frac{(x^3 - 1)^6}{6} + c$
B) $\frac{(x^3 - 1)^6}{2} + c$
C) $\frac{(x^3 - 1)^6}{18} + c$
D) $\frac{x^3\,(x^3 - 1)^6}{18} + c$
E) $\frac{x^2\,(x^3 - 1)^6}{6} + c$

**Cevap:** C
**Çözüm:** $u = x^3 - 1$, $du = 3x^2\,dx$, yani $x^2\,dx = \frac{du}{3}$. $\frac{1}{3} \cdot \frac{u^6}{6} + c = \frac{(x^3 - 1)^6}{18} + c$. A katsayı ayarını unutmuş, B $3$'e bölmek yerine $3$ ile çarpmış; D ve E integralde $x$ bırakmıştır.

### Soru 5 · Orta
$\int \frac{x + 1}{(x^2 + 2x + 3)^2}\,dx$ ifadesi aşağıdakilerden hangisidir?

A) $-\frac{1}{x^2 + 2x + 3} + c$
B) $\frac{1}{2(x^2 + 2x + 3)} + c$
C) $-\frac{2}{x^2 + 2x + 3} + c$
D) $-\frac{1}{3(x^2 + 2x + 3)^3} + c$
E) $-\frac{1}{2(x^2 + 2x + 3)} + c$

**Cevap:** E
**Çözüm:** $u = x^2 + 2x + 3$, $du = (2x + 2)\,dx$, yani $(x + 1)\,dx = \frac{du}{2}$. $\frac{1}{2}\int u^{-2}\,du = \frac{1}{2} \cdot \frac{u^{-1}}{-1} + c = -\frac{1}{2u} + c$. A $\frac{1}{2}$ katsayısını unutmuş, B işareti kaybetmiş, D üssü artırmak yerine azaltmıştır.

### Soru 6 · Orta
$\int 6x\sqrt{x^2 + 1}\,dx$ ifadesi aşağıdakilerden hangisidir?

A) $2\,(x^2 + 1)\sqrt{x^2 + 1} + c$
B) $3\,(x^2 + 1)\sqrt{x^2 + 1} + c$
C) $4\,(x^2 + 1)\sqrt{x^2 + 1} + c$
D) $\frac{9}{2}\,(x^2 + 1)\sqrt{x^2 + 1} + c$
E) $6\,(x^2 + 1)\sqrt{x^2 + 1} + c$

**Cevap:** A
**Çözüm:** $u = x^2 + 1$, $du = 2x\,dx$, yani $6x\,dx = 3\,du$. $3\int u^{1/2}\,du = 3 \cdot \frac{2}{3}u^{3/2} + c = 2\,(x^2 + 1)\sqrt{x^2 + 1} + c$. $du$'daki $2$'yi görmeyen $6 \cdot \frac{2}{3} = 4$ bulur (C); yeni üsse bölmek yerine onunla çarpan $3 \cdot \frac{3}{2}$ ile D'ye ulaşır.

### Soru 7 · Orta
$F(x) = \int 2x\,(x^2 - 1)^2\,dx$ ve $F(1) = 2$ olduğuna göre $F(2)$ kaçtır?

A) $7$
B) $9$
C) $10$
D) $11$
E) $13$

**Cevap:** D
**Çözüm:** $u = x^2 - 1$, $du = 2x\,dx$: $F(x) = \frac{(x^2 - 1)^3}{3} + c$. $F(1) = 0 + c = 2$. $F(2) = \frac{27}{3} + 2 = 11$. İntegral sabitini unutan $9$ bulur.

## ÖSYM tarzı

### Soru 8 · ÖSYM tarzı
$f(x) = x^3 - x$ olmak üzere $\int 2x\,f'(x^2)\,dx$ ifadesi aşağıdakilerden hangisidir?

A) $3x^4 - 1 + c$
B) $\frac{x^6}{3} - x^2 + c$
C) $x^6 - x^2 + c$
D) $x^6 - x + c$
E) $2x^7 - 2x^3 + c$

**Cevap:** C
**Çözüm:** $u = x^2$, $du = 2x\,dx$: $\int f'(u)\,du = f(u) + c = f(x^2) + c = x^6 - x^2 + c$. Kontrol: $f'(x^2) = 3x^4 - 1$ ve $2x(3x^4 - 1) = 6x^5 - 2x$, bu da $x^6 - x^2$'nin türevidir. A yalnızca $f'(x^2)$'yi yazmıştır; D, $f(x^2)$'de ikinci terimi $x$ bırakmıştır.

### Soru 9 · ÖSYM tarzı
$f(x) = \int (6x^2 + 2)(x^3 + x)^2\,dx$ ve $f(0) = 1$ olduğuna göre $f(1)$ kaçtır?

A) $3$
B) $\frac{11}{3}$
C) $5$
D) $\frac{16}{3}$
E) $\frac{19}{3}$

**Cevap:** E
**Çözüm:** $u = x^3 + x$, $du = (3x^2 + 1)\,dx$; dışarıdaki çarpan $2\,du$'dur. $2\int u^2\,du = \frac{2u^3}{3} + c$. $f(0) = c = 1$. $f(1) = \frac{2 \cdot 8}{3} + 1 = \frac{19}{3}$. $2$ katsayısını görmeyen $\frac{8}{3} + 1 = \frac{11}{3}$, sabiti unutan $\frac{16}{3}$ bulur.

### Soru 10 · ÖSYM tarzı
İki öğrenci $\int (2x + 3)^2\,dx$ integralini farklı yollarla hesaplıyor:

- Birinci öğrenci parantezi açıp terim terim integral alıyor.
- İkinci öğrenci $u = 2x + 3$ dönüşümünü kullanıyor.

İkisi de doğru işlem yapıyor ve sonuçlarında integral sabitini aynı $c$ harfiyle yazıyor.

Buna göre ikinci öğrencinin bulduğu ifadeden birincinin bulduğu ifade çıkarılırsa sonuç kaç olur?

A) $0$
B) $\frac{9}{2}$
C) $9$
D) $\frac{27}{2}$
E) $27$

**Cevap:** B
**Çözüm:** Birinci: $\int (4x^2 + 12x + 9)\,dx = \frac{4x^3}{3} + 6x^2 + 9x + c$. İkinci: $\frac{(2x + 3)^3}{6} + c = \frac{8x^3 + 36x^2 + 54x + 27}{6} + c = \frac{4x^3}{3} + 6x^2 + 9x + \frac{9}{2} + c$. Fark $\frac{9}{2}$'dir. İki sonuç da doğrudur ama aynı ifade değildir; bu yüzden fark $0$ değil, bir sabittir. İkinci öğrencinin sonucunu yalnızca $3$'e bölen $9$, yalnızca içteki $2$'ye bölen $\frac{27}{2}$ bulur.

### Soru 11 · ÖSYM tarzı
$y = f(x)$ eğrisinin her $(x, y)$ noktasındaki teğetinin eğimi $4x\,(x^2 - 1)^3$ ile veriliyor. Eğri $(0, 1)$ noktasından geçmektedir.

Buna göre $f(1)$ kaçtır?

A) $\frac{1}{2}$
B) $\frac{3}{4}$
C) $1$
D) $\frac{3}{2}$
E) $2$

**Cevap:** A
**Çözüm:** $f'(x) = 4x(x^2 - 1)^3$. $u = x^2 - 1$, $4x\,dx = 2\,du$: $f(x) = 2 \cdot \frac{u^4}{4} + c = \frac{(x^2 - 1)^4}{2} + c$. $f(0) = \frac{1}{2} + c = 1$, $c = \frac{1}{2}$. $f(1) = 0 + \frac{1}{2} = \frac{1}{2}$. $4x$'i doğrudan $du$ sanan $\frac{(x^2 - 1)^4}{4} + c$ yazar ve $\frac{3}{4}$ bulur.

### Soru 12 · ÖSYM tarzı
$f$ türevlenebilir bir fonksiyon, $f(1) = 4$ ve $f(4) = 10$'dur.

$$g(x) = \int 3\,f'(3x - 2)\,dx \quad \text{ve} \quad g(1) = 5$$

olduğuna göre $g(2)$ kaçtır?

A) $6$
B) $9$
C) $10$
D) $11$
E) $23$

**Cevap:** D
**Çözüm:** $u = 3x - 2$, $du = 3\,dx$: $g(x) = \int f'(u)\,du = f(3x - 2) + c$. $g(1) = f(1) + c = 4 + c = 5$, $c = 1$. $g(2) = f(4) + 1 = 11$. Sabiti unutan $10$ bulur; $3$'ü $du$'ya katmayıp $g(x) = 3f(3x - 2) + c$ yazan $c = -7$ ve $g(2) = 23$ bulur.
