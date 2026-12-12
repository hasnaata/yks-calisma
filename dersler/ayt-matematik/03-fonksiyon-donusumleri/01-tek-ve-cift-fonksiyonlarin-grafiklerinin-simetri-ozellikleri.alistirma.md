---
baslik: Tek ve Çift Fonksiyonların Grafiklerinin Simetri Özellikleri · Alıştırma
ders: ayt-matematik
soru: 12
guncelleme: 2026-12-12
---
# Alıştırma: Tek ve Çift Fonksiyonların Grafiklerinin Simetri Özellikleri

Sorular özgündür ve ÖSYM soru tarzında yazılmıştır. Derse bakmadan çöz.

## Isınma

### Soru 1 · Kolay
$$f(x) = x^3 + (a - 1)x^2 - 4x + b + 2$$

fonksiyonu tek fonksiyon olduğuna göre $a - b$ farkı kaçtır?

A) $-3$
B) $-1$
C) $1$
D) $3$
E) $5$

**Cevap:** D
**Çözüm:** Tek fonksiyonda çift dereceli terim ve sabit terim olmaz: $a - 1 = 0$ ve $b + 2 = 0$, yani $a = 1$, $b = -2$. $a - b = 1 - (-2) = 3$. $-1$, $a + b$ toplamıdır; $-3$, $b - a$ farkıdır.

### Soru 2 · Kolay
Aşağıdaki fonksiyonlardan hangisi tek fonksiyondur?

A) $f(x) = x^3 - 2x$
B) $f(x) = x^3 + x^2$
C) $f(x) = x^4 - x$
D) $f(x) = x^3 + 2$
E) $f(x) = x^4 - 2x^2$

**Cevap:** A
**Çözüm:** $f(-x) = -x^3 + 2x = -(x^3 - 2x) = -f(x)$; yalnızca tek dereceli terim var. B ve C'de hem tek hem çift dereceli terim var. D'deki sabit terim $2$ çift dereceli ($x^0$) sayılır. E çift fonksiyondur.

### Soru 3 · Kolay
$y = f(x)$ fonksiyonunun grafiği $A(3, -2)$ noktasından geçmektedir.

Buna göre $y = -f(-x)$ fonksiyonunun grafiği aşağıdaki noktalardan hangisinden kesinlikle geçer?

A) $(-3, -2)$
B) $(-3, 2)$
C) $(-2, 3)$
D) $(2, -3)$
E) $(3, 2)$

**Cevap:** B
**Çözüm:** $-f(-x)$ orijine göre yansımadır: $(a, b) \to (-a, -b)$. $(3, -2) \to (-3, 2)$. Kontrol: $x = -3$ için $-f(3) = -(-2) = 2$. $(-3, -2)$ yalnızca y eksenine göre, $(3, 2)$ yalnızca x eksenine göre yansımadır.

## Orta

### Soru 4 · Orta
$f(x) = x^2 - 4x$ fonksiyonunun grafiği 2 birim sola ve 3 birim aşağı ötelenerek $g$ fonksiyonunun grafiği elde ediliyor.

Buna göre $g(x)$ aşağıdakilerden hangisidir?

A) $x^2 - 8x + 9$
B) $x^2 - 4x - 1$
C) $x^2 - 7$
D) $x^2 - 1$
E) $x^2 + 1$

**Cevap:** C
**Çözüm:** $g(x) = f(x + 2) - 3 = (x + 2)^2 - 4(x + 2) - 3 = x^2 + 4x + 4 - 4x - 8 - 3 = x^2 - 7$. Sağa öteleyen $f(x - 2) - 3 = x^2 - 8x + 9$ bulur. Yukarı öteleyen $x^2 - 1$ bulur. Kontrol: $f$'nin tepesi $(2, -4)$, $g$'ninki $(0, -7)$; 2 sola, 3 aşağı.

### Soru 5 · Orta
$[-3, 3]$ aralığında tanımlı $y = f(x)$ fonksiyonunun grafiği aşağıda verilmiştir.

![Koordinat düzleminde mavi kırık çizgi: (−3, 0) noktasından (−1, 4)'e çıkıyor, oradan (1, −2)'ye iniyor, sonra (3, 2)'ye çıkıyor. Köşe noktaları noktalı çizgilerle eksenlere bağlı.](gorsel/ayt-matematik/03-01-soru5.svg "Köşe noktalarının koordinatlarını oku.")

$g(x) = f(x - 1) + 2$ olduğuna göre $g(0) + g(2)$ toplamı kaçtır?

A) $-2$
B) $4$
C) $5$
D) $6$
E) $8$

**Cevap:** D
**Çözüm:** $g(0) = f(-1) + 2 = 4 + 2 = 6$ ve $g(2) = f(1) + 2 = -2 + 2 = 0$. Toplam $6$. Parantezi $x + 1$ alan $f(1) + 2 + f(3) + 2 = 0 + 4 = 4$ bulur; $+2$ yerine $-2$ alan $2 + (-4) = -2$ bulur.

### Soru 6 · Orta
$y = f(x)$ fonksiyonunun grafiği $(4, 6)$ noktasından geçmektedir.

Buna göre $y = 3 \cdot f(2x)$ fonksiyonunun grafiği aşağıdaki noktalardan hangisinden kesinlikle geçer?

A) $(2, 2)$
B) $(2, 18)$
C) $(4, 18)$
D) $(8, 2)$
E) $(8, 18)$

**Cevap:** B
**Çözüm:** $2x = 4$ olmalı, yani $x = 2$; $y = 3 \cdot f(4) = 18$. Nokta $(2, 18)$. Yatay çarpanı ters uygulayıp x değerini $2$ ile çarpan $(8, 18)$ bulur; yatay çarpanı hiç uygulamayan $(4, 18)$ bulur.

### Soru 7 · Orta
$f$ çift fonksiyon, $g$ tek fonksiyondur. İkisi de sıfır fonksiyonundan farklıdır ve tanım kümeleri $\mathbb{R}$'dir.

Buna göre

I. $f(x) \cdot g(x)$ tek fonksiyondur.
II. $g(x) \cdot g(x)$ çift fonksiyondur.
III. $f(x) + g(x)$ çift fonksiyondur.

ifadelerinden hangileri **her zaman** doğrudur?

A) Yalnız I
B) Yalnız II
C) I ve II
D) I ve III
E) II ve III

**Cevap:** C
**Çözüm:** I: $f(-x)g(-x) = f(x) \cdot (-g(x)) = -f(x)g(x)$, tek. II: $g(-x)g(-x) = (-g(x))(-g(x)) = g(x)g(x)$, çift. III: $f(-x) + g(-x) = f(x) - g(x)$; bu $f(x) + g(x)$'e eşit olsaydı $g(x) = 0$ olurdu. Örneğin $x^2 + x^3$ ne tek ne çifttir.

## ÖSYM tarzı

### Soru 8 · ÖSYM tarzı
Gerçek sayılarda tanımlı $f$ tek fonksiyonu, $x \ge 0$ için

$$f(x) = x^2 - 4x$$

kuralıyla veriliyor.

Buna göre $f(-1) - f(2)$ farkı kaçtır?

A) $-7$
B) $-1$
C) $1$
D) $7$
E) $9$

**Cevap:** D
**Çözüm:** $f(2) = 4 - 8 = -4$. $-1 < 0$ olduğundan kural doğrudan kullanılmaz: $f(-1) = -f(1) = -(1 - 4) = 3$. Fark $3 - (-4) = 7$. Kurala $-1$ yazan $f(-1) = 5$ alıp $9$ bulur; $f$'yi çift sanan $f(-1) = -3$ alıp $1$ bulur.

### Soru 9 · ÖSYM tarzı
Bir seradaki sıcaklık, bir gün boyunca $t$ saatte $T(t)$ °C olarak ölçülmüştür. Ertesi gün havalandırma geç açıldığından sıcaklık değişimi aynı biçimde fakat her şey 2 saat geç olacak şekilde gerçekleşmiş ve her saatteki sıcaklık, bir önceki günün 2 saat önceki sıcaklığından 3 °C fazla olmuştur. Yani ertesi günün sıcaklığı $S(t) = T(t - 2) + 3$ fonksiyonuyla verilmektedir.

İlk gün en yüksek sıcaklık saat 14.00'te 18 °C olarak ölçüldüğüne göre ertesi gün en yüksek sıcaklık hangi saatte kaç °C'dir?

A) 12.00'de 21 °C
B) 14.00'te 21 °C
C) 16.00'da 15 °C
D) 16.00'da 18 °C
E) 16.00'da 21 °C

**Cevap:** E
**Çözüm:** $T$'nin grafiğindeki en yüksek nokta $(14, 18)$. $T(t - 2) + 3$ grafiği 2 birim sağa ve 3 birim yukarı kayar: $(16, 21)$. Kontrol: $S(16) = T(14) + 3 = 21$. $t - 2$'yi sola kaydırma sanan 12.00 bulur; yalnızca yataydaki kaymayı uygulayan 18 °C bulur.

### Soru 10 · ÖSYM tarzı
Aşağıda $f$ ve $g$ fonksiyonlarının grafikleri verilmiştir. $g$'nin grafiği, $f$'nin grafiği ötelenerek elde edilmiştir.

![Koordinat düzleminde mavi f kırık çizgisi (−3, −1), (−1, 2), (2, −1) noktalarından geçiyor. Kırmızı g kırık çizgisi aynı biçimde, (0, −2), (2, 1), (5, −2) noktalarından geçiyor.](gorsel/ayt-matematik/03-01-soru10.svg "Tepe noktalarını karşılaştır.")

Buna göre $g(x)$ aşağıdakilerden hangisine eşittir?

A) $f(x + 3) - 1$
B) $f(x + 3) + 1$
C) $f(x - 1) + 3$
D) $f(x - 3) + 1$
E) $f(x - 3) - 1$

**Cevap:** E
**Çözüm:** $f$'nin tepesi $(-1, 2)$, $g$'ninki $(2, 1)$: 3 birim sağa, 1 birim aşağı. Sağa öteleme $f(x - 3)$, aşağı öteleme $-1$ ile yazılır. Kontrol: $g(0) = f(-3) - 1 = -2$. A, yönü parantez içinde ters alır.

### Soru 11 · ÖSYM tarzı
$f(x) = ax^3 + bx^2 + cx + d$ polinom fonksiyonu tek fonksiyondur.

$f(1) = 2$ ve $f(2) = 10$ olduğuna göre $f(-3)$ kaçtır?

A) $-30$
B) $-24$
C) $24$
D) $30$
E) $36$

**Cevap:** A
**Çözüm:** Tek fonksiyonda $b = d = 0$, $f(x) = ax^3 + cx$. $a + c = 2$ ve $8a + 2c = 10$; ikinciden birincinin 2 katını çıkarırsan $6a = 6$, $a = 1$, $c = 1$. $f(3) = 27 + 3 = 30$, tek olduğu için $f(-3) = -30$. $30$, işareti değiştirmeyi unutmaktır.

### Soru 12 · ÖSYM tarzı
$y = f(x)$ fonksiyonunun grafiği $A(2, 3)$ noktasından geçmektedir.

$g(x) = 2 \cdot f(x + 1) - 4$ olduğuna göre $g$ fonksiyonunun grafiği aşağıdaki noktalardan hangisinden kesinlikle geçer?

A) $(1, -2)$
B) $(1, 2)$
C) $(2, 2)$
D) $(3, -2)$
E) $(3, 2)$

**Cevap:** B
**Çözüm:** Parantezin içi $2$ olmalı: $x + 1 = 2$, $x = 1$. $g(1) = 2 \cdot f(2) - 4 = 6 - 4 = 2$. Nokta $(1, 2)$. Sola yerine sağa kaydıran $(3, 2)$ bulur; önce $4$ çıkarıp sonra $2$ ile çarpan $2 \cdot (3 - 4) = -2$ bulur.
