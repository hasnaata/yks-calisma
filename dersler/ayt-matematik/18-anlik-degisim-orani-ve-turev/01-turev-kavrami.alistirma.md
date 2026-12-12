---
baslik: Türev Kavramı · Alıştırma
ders: ayt-matematik
soru: 12
guncelleme: 2026-12-12
---
# Alıştırma: Türev Kavramı

Sorular özgündür ve ÖSYM soru tarzında yazılmıştır. Derse bakmadan çöz.

## Isınma

### Soru 1 · Kolay
$f(x) = x^2 - 2x$ fonksiyonunun $[1, 4]$ aralığındaki ortalama değişim oranı kaçtır?

A) $3$
B) $4$
C) $6$
D) $8$
E) $9$

**Cevap:** A
**Çözüm:** $f(1) = 1 - 2 = -1$, $f(4) = 16 - 8 = 8$. Oran $\frac{8 - (-1)}{4 - 1} = \frac{9}{3} = 3$. $9$, yalnızca $\Delta y$'dir; aralığın uzunluğuna bölmeyi unutan bulur. $8$, $f(4)$ değeridir.

### Soru 2 · Kolay
$f$ fonksiyonu için

$$\lim_{x \to 2} \frac{f(x) - f(2)}{x - 2} = 5$$

olduğu biliniyor. Buna göre aşağıdakilerden hangisi kesinlikle doğrudur?

A) $f(2) = 5$
B) $f(5) = 2$
C) $f'(5) = 2$
D) $f'(2) = 5$
E) $\lim_{x \to 2} f(x) = 5$

**Cevap:** D
**Çözüm:** Verilen limit, türevin tanımıdır: $x = 2$ noktasındaki türev $5$'tir, yani $f'(2) = 5$. Limitin $5$ olması $f(2)$ ya da $\lim_{x \to 2} f(x)$ hakkında bir değer vermez; türev var olduğu için $f$ sürekli olsa da $f(2)$ bilinmez.

### Soru 3 · Kolay
Aşağıda $y = f(x)$ fonksiyonunun grafiği ve bu grafiğe $A$ noktasında teğet olan $d$ doğrusu verilmiştir. $d$ doğrusu $B$ noktasından geçmektedir.

![Koordinat düzleminde yukarı açılan mavi bir eğri y = f(x) ve ona A(2, 3) noktasında değen yeşil d doğrusu. d doğrusu aşağı inerek B(6, 1) noktasından geçiyor.](gorsel/ayt-matematik/18-01-soru3.svg "Teğetin eğimini A ve B noktalarından bul.")

Buna göre $f'(2)$ kaçtır?

A) $-2$
B) $-\frac{1}{2}$
C) $\frac{1}{2}$
D) $2$
E) $3$

**Cevap:** B
**Çözüm:** $f'(2)$, $A(2, 3)$ noktasındaki teğetin eğimidir: $m = \frac{1 - 3}{6 - 2} = -\frac{1}{2}$. Eğimi ters yazan $-2$, işareti kaçıran $\frac{1}{2}$ bulur; $3$ ise $f(2)$'dir.

## Orta

### Soru 4 · Orta
$f(x) = x^2 + x$ fonksiyonu için

$$\lim_{x \to 3} \frac{f(x) - f(3)}{x - 3}$$

limitinin değeri kaçtır?

A) $6$
B) $7$
C) $9$
D) $12$
E) $13$

**Cevap:** B
**Çözüm:** $f(3) = 12$. $\frac{x^2 + x - 12}{x - 3} = \frac{(x + 4)(x - 3)}{x - 3} = x + 4$; limit $3 + 4 = 7$. $12$, $f(3)$'tür; $6$, yalnızca $x^2$ teriminin değişimini hesaplayıp $x$ terimini unutanın cevabıdır.

### Soru 5 · Orta
$f'(1) = 4$ olduğuna göre

$$\lim_{h \to 0} \frac{f(1 - 3h) - f(1)}{h}$$

limitinin değeri kaçtır?

A) $-12$
B) $-4$
C) $-\frac{4}{3}$
D) $\frac{4}{3}$
E) $12$

**Cevap:** A
**Çözüm:** $f$'nin içine eklenen miktar $-3h$'dir. Pay ve paydayı $-3$ ile genişlet: $-3 \cdot \frac{f(1 - 3h) - f(1)}{-3h} \to -3 \cdot f'(1) = -12$. İşareti kaçıran $12$, katsayıyı unutan $-4$ bulur.

### Soru 6 · Orta
$f(x) = \frac{1}{x}$ olduğuna göre

$$\lim_{h \to 0} \frac{f(3 + h) - f(3)}{h}$$

limitinin değeri kaçtır?

A) $-\frac{1}{3}$
B) $-\frac{1}{6}$
C) $-\frac{1}{9}$
D) $\frac{1}{9}$
E) $\frac{1}{3}$

**Cevap:** C
**Çözüm:** $\frac{1}{3 + h} - \frac{1}{3} = \frac{3 - (3 + h)}{3(3 + h)} = \frac{-h}{3(3 + h)}$. $h$'ye bölünce $\frac{-1}{3(3 + h)}$, $h \to 0$ iken $-\frac{1}{9}$. $\frac{1}{3}$, $f(3)$'tür; pay farkındaki eksiyi kaybeden $\frac{1}{9}$ bulur.

### Soru 7 · Orta
$f(x) = |2x - 6|$ olduğuna göre $f'(3^+) - f'(3^-)$ farkı kaçtır?

A) $-4$
B) $-2$
C) $0$
D) $2$
E) $4$

**Cevap:** E
**Çözüm:** $f(3) = 0$. $x > 3$ iken $f(x) = 2x - 6$: $f'(3^+) = \lim_{x \to 3^+} \frac{2x - 6}{x - 3} = 2$. $x < 3$ iken $f(x) = 6 - 2x$: $f'(3^-) = -2$. Fark $2 - (-2) = 4$. Sırayı ters alan $-4$ bulur; iki yönde de mutlak değeri açmadan $2$ alan $0$ bulur.

## ÖSYM tarzı

### Soru 8 · ÖSYM tarzı
Yerden dikey olarak yukarı atılan bir topun $t$ saniye sonraki yerden yüksekliği

$$h(t) = 20t - 5t^2$$

metredir. Top $1.$ saniyede ve $3.$ saniyede aynı yüksekliktedir; bu yüzden $1.$ ile $3.$ saniyeler arasındaki ortalama hızı $0$'dır.

Buna göre topun $t = 1$ anındaki anlık hızı kaç m/s'dir?

A) $0$
B) $5$
C) $10$
D) $15$
E) $20$

**Cevap:** C
**Çözüm:** $h(1) = 15$. $\frac{h(t) - 15}{t - 1} = \frac{-5(t^2 - 4t + 3)}{t - 1} = \frac{-5(t - 1)(t - 3)}{t - 1} = -5(t - 3)$; $t \to 1$ iken $10$ m/s. $0$ ortalama hızdır, anlık hız değil; $15$ ise o andaki yüksekliktir.

### Soru 9 · ÖSYM tarzı
Aşağıda $y = f(x)$ fonksiyonunun grafiği ve bu grafiğe $A(2, 4)$ noktasında teğet olan $d$ doğrusu verilmiştir. $d$ doğrusu y eksenini $1$ noktasında kesmektedir.

![Koordinat düzleminde mavi bir eğri y = f(x) ve ona A(2, 4) noktasında değen yeşil d doğrusu. d doğrusu y eksenini 1'de kesiyor.](gorsel/ayt-matematik/18-01-soru9.svg "Teğetin eğimini A noktası ile y eksenini kestiği noktadan bul.")

Buna göre

$$\lim_{h \to 0} \frac{f(2 + 2h) - 4}{h}$$

limitinin değeri kaçtır?

A) $\frac{3}{4}$
B) $\frac{3}{2}$
C) $2$
D) $3$
E) $4$

**Cevap:** D
**Çözüm:** $f(2) = 4$ olduğundan limit $\lim_{h \to 0} \frac{f(2 + 2h) - f(2)}{h} = 2f'(2)$'dir. Teğetin eğimi $f'(2) = \frac{4 - 1}{2 - 0} = \frac{3}{2}$, sonuç $2 \cdot \frac{3}{2} = 3$. Katsayıyı unutan $\frac{3}{2}$, $f(2)$'yi cevap sanan $4$ bulur.

### Soru 10 · ÖSYM tarzı
Bir öğrenci, $f'(2)$ değerini tahmin etmek için $x$'i $2$'ye yaklaştırıp bazı $f(x)$ değerlerini hesaplamıştır.

| $x$ | $2$ | $2{,}1$ | $2{,}01$ | $2{,}001$ |
|---|---|---|---|---|
| $f(x)$ | $10$ | $10{,}71$ | $10{,}0701$ | $10{,}007001$ |

Öğrenci her sütun için $\frac{f(x) - f(2)}{x - 2}$ oranını hesaplıyor.

Buna göre bu oranların yaklaştığı tam sayı kaçtır?

A) $5$
B) $6$
C) $7$
D) $8$
E) $10$

**Cevap:** C
**Çözüm:** Oranlar $\frac{0{,}71}{0{,}1} = 7{,}1$, $\frac{0{,}0701}{0{,}01} = 7{,}01$, $\frac{0{,}007001}{0{,}001} = 7{,}001$; $7$'ye yaklaşıyor, yani $f'(2) = 7$ tahmin edilir. $10$, $f(2)$ değeridir; farkları $x - 2$'ye bölmeyi unutan oranların $0$'a gittiğini sanır.

### Soru 11 · ÖSYM tarzı
$a$ ve $b$ birer gerçek sayı olmak üzere

$$f(x) = \begin{cases} x^2, & x < 2 \\ ax + b, & x \ge 2 \end{cases}$$

fonksiyonu $x = 2$ noktasında türevlidir.

Buna göre $a - b$ farkı kaçtır?

A) $-8$
B) $0$
C) $4$
D) $8$
E) $16$

**Cevap:** D
**Çözüm:** Türev için önce süreklilik: $2^2 = 2a + b$, yani $2a + b = 4$. Soldan türev $\lim_{x \to 2^-} \frac{x^2 - 4}{x - 2} = 4$, sağdan türev $\lim_{x \to 2^+} \frac{ax + b - (2a + b)}{x - 2} = a$. $a = 4$, $b = -4$, $a - b = 8$. $0$, $a + b$'dir; $-8$ farkı ters alanın cevabıdır.

### Soru 12 · ÖSYM tarzı
$$f(x) = \begin{cases} 2x - 1, & x < 2 \\ 2x + 1, & x \ge 2 \end{cases}$$

fonksiyonu için

I. $f'(2^+) = 2$

II. $f'(2^-) = 2$

III. $f$ fonksiyonunun $x = 2$ noktasında türevi yoktur.

ifadelerinden hangileri doğrudur?

A) Yalnız I
B) Yalnız III
C) I ve II
D) II ve III
E) I ve III

**Cevap:** E
**Çözüm:** $f(2) = 5$. Sağdan: $\frac{(2x + 1) - 5}{x - 2} = \frac{2(x - 2)}{x - 2} = 2$, I doğru. Soldan: $\frac{(2x - 1) - 5}{x - 2} = \frac{2x - 6}{x - 2}$; $x \to 2^-$ iken pay $-2$'ye, payda $0$'a gider, oran sonsuza büyür; soldan türev bir gerçek sayı değildir, II yanlış. Fonksiyon $x = 2$'de sürekli de değildir (soldan limit $3$, $f(2) = 5$); türev yoktur, III doğru. İki parçanın eğimi $2$ diye II'yi doğru sanan C'yi seçer.
