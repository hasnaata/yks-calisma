---
baslik: Lineer ve Homojen Denklemlerin Çözüm Kümesi · Alıştırma
ders: ayt-matematik
soru: 12
guncelleme: 2026-12-12
---
# Alıştırma: Lineer ve Homojen Denklemlerin Çözüm Kümesi

Sorular özgündür ve ÖSYM soru tarzında yazılmıştır. Derse bakmadan çöz.

## Isınma

### Soru 1 · Kolay
Aşağıdaki denklemlerden hangisinin gerçek sayılardaki çözüm kümesi boş kümedir?

A) $\sin x + \cos x = 1$
B) $3\sin x - 4\cos x = 5$
C) $\sqrt{3}\sin x - \cos x = -2$
D) $\sin x + 2\cos x = -2$
E) $2\sin x + 2\cos x = 3$

**Cevap:** E
**Çözüm:** Çözüm için $c^2 \le a^2 + b^2$ gerekir. E'de $9 > 4 + 4 = 8$ olduğu için çözüm yoktur. A'da $1 \le 2$, D'de $4 \le 5$; B'de $25 = 25$ ve C'de $4 = 4$ eşitlik durumudur, bu denklemlerin de çözümü vardır.

### Soru 2 · Kolay
$\sqrt{3}\sin x = \cos x$ denkleminin çözüm kümesi aşağıdakilerden hangisidir? ($k \in \mathbb{Z}$)

A) $\left\{x \mid x = \frac{\pi}{6} + k\pi\right\}$
B) $\left\{x \mid x = \frac{\pi}{3} + k\pi\right\}$
C) $\left\{x \mid x = \frac{\pi}{6} + 2k\pi\right\}$
D) $\left\{x \mid x = \frac{5\pi}{6} + k\pi\right\}$
E) $\left\{x \mid x = \frac{\pi}{3} + 2k\pi\right\}$

**Cevap:** A
**Çözüm:** $\cos x$'e bölünce $\sqrt{3}\tan x = 1$, $\tan x = \frac{\sqrt{3}}{3}$, bir kök $\frac{\pi}{6}$. Tanjantın periyodu $\pi$ olduğundan $x = \frac{\pi}{6} + k\pi$. C, $\frac{7\pi}{6}$ gibi kökleri kaçırır; B, $\tan x = \sqrt{3}$ alınarak bulunur.

### Soru 3 · Kolay
$4\sin x - 3\cos x + 2$ ifadesinin alabileceği en büyük değer kaçtır?

A) $3$
B) $5$
C) $6$
D) $7$
E) $9$

**Cevap:** D
**Çözüm:** $4\sin x - 3\cos x$ ifadesi $-\sqrt{16 + 9} = -5$ ile $5$ arasındaki değerleri alır. En büyük değer $5 + 2 = 7$. Katsayıların mutlak değerlerini toplayan $4 + 3 + 2 = 9$ bulur; ama $\sin x = 1$ iken $\cos x = 0$ olduğu için ikisi aynı anda en büyük olamaz.

## Orta

### Soru 4 · Orta
$5\sin x - 12\cos x = 2m + 1$ denkleminin çözümü olduğuna göre $m$ kaç farklı tam sayı değeri alabilir?

A) $12$
B) $13$
C) $14$
D) $15$
E) $27$

**Cevap:** C
**Çözüm:** $(2m + 1)^2 \le 25 + 144 = 169$, yani $-13 \le 2m + 1 \le 13$, buradan $-7 \le m \le 6$. Bu aralıkta $14$ tam sayı var. $27$, $2m + 1$'in alabileceği tam sayıların sayısıdır; uçlardan birini dışarıda bırakan $13$ bulur.

### Soru 5 · Orta
$\sqrt{3}\sin x - \cos x = \sqrt{3}$ denkleminin $[0, 2\pi)$ aralığındaki kökleri $x_1 < x_2$ olduğuna göre $x_2 - x_1$ farkı kaçtır?

A) $\frac{\pi}{6}$
B) $\frac{\pi}{3}$
C) $\frac{\pi}{2}$
D) $\frac{2\pi}{3}$
E) $\pi$

**Cevap:** B
**Çözüm:** $2$'ye böl: $\frac{\sqrt{3}}{2}\sin x - \frac{1}{2}\cos x = \frac{\sqrt{3}}{2}$, yani $\sin\left(x - \frac{\pi}{6}\right) = \frac{\sqrt{3}}{2}$. $x - \frac{\pi}{6} = \frac{\pi}{3}$ ya da $\frac{2\pi}{3}$: $x_1 = \frac{\pi}{2}$, $x_2 = \frac{5\pi}{6}$. Fark $\frac{5\pi}{6} - \frac{3\pi}{6} = \frac{\pi}{3}$.

### Soru 6 · Orta
$3\sin^2 x - 4\sqrt{3}\sin x\cos x + 3\cos^2 x = 0$ denkleminin $(0, \pi)$ aralığındaki köklerinin toplamı kaçtır?

A) $\frac{\pi}{3}$
B) $\frac{\pi}{2}$
C) $\frac{2\pi}{3}$
D) $\pi$
E) $3\pi$

**Cevap:** B
**Çözüm:** $\cos^2 x$'e bölünce $3\tan^2 x - 4\sqrt{3}\tan x + 3 = 0$. Kökler $\tan x = \frac{4\sqrt{3} \pm 2\sqrt{3}}{6}$, yani $\sqrt{3}$ ya da $\frac{\sqrt{3}}{3}$. $(0, \pi)$ aralığında $x = \frac{\pi}{3}$ ve $x = \frac{\pi}{6}$; toplam $\frac{\pi}{2}$. $3\pi$, $[0, 2\pi)$ aralığındaki dört kökün toplamıdır.

### Soru 7 · Orta
$\sin x\cos x - \sqrt{3}\cos^2 x = 0$ denkleminin $[0, 2\pi)$ aralığında kaç kökü vardır?

A) $1$
B) $2$
C) $3$
D) $4$
E) $6$

**Cevap:** D
**Çözüm:** Çarpanlarına ayır: $\cos x(\sin x - \sqrt{3}\cos x) = 0$. $\cos x = 0$ için $\frac{\pi}{2}$ ve $\frac{3\pi}{2}$; $\tan x = \sqrt{3}$ için $\frac{\pi}{3}$ ve $\frac{4\pi}{3}$. Toplam $4$ kök. $\cos^2 x$'e bölen, $\cos x = 0$ köklerini kaybeder ve $2$ bulur.

## ÖSYM tarzı

### Soru 8 · ÖSYM tarzı
Bir ses sisteminde iki ses dalgası üst üste bindiriliyor. $t$ saniyedeki toplam dalganın değeri

$$h(t) = 8\sin t + 6\cos t$$

ile veriliyor. Sistemdeki bir uyarı ışığı, $h(t)$ değeri $k$ sayısına eşit olduğu anda yanıyor.

Sistem uzun süre çalıştırıldığında uyarı ışığının **hiç yanmaması** için $k$ pozitif tam sayısı en az kaç olmalıdır?

A) $10$
B) $11$
C) $14$
D) $15$
E) $101$

**Cevap:** B
**Çözüm:** $h(t)$ ifadesi $-\sqrt{64 + 36} = -10$ ile $10$ arasındaki her değeri alır. Işığın hiç yanmaması için pozitif $k$ sayısı $10$'dan büyük olmalı; en küçük tam sayı $11$. $k = 10$ olursa $h(t) = 10$ anı vardır ve ışık yanar. $15$, katsayıları toplayarak; $101$, karekökü almayı unutarak bulunur.


### Soru 9 · ÖSYM tarzı
$\sin x + \cos x = k$ denkleminin $[0, 2\pi)$ aralığında **yalnız bir** kökü olduğuna göre $k$ aşağıdakilerden hangisi olabilir?

A) $-2$
B) $-1$
C) $0$
D) $1$
E) $\sqrt{2}$

**Cevap:** E
**Çözüm:** $\sin x + \cos x = \sqrt{2}\sin\left(x + \frac{\pi}{4}\right)$. Bu ifade en büyük değeri $\sqrt{2}$'yi aralıkta yalnızca $x = \frac{\pi}{4}$'te alır. $k = 1$ için kökler $0$ ve $\frac{\pi}{2}$; $k = -1$ için $\pi$ ve $\frac{3\pi}{2}$; $k = 0$ için $\frac{3\pi}{4}$ ve $\frac{7\pi}{4}$. $k = -2$ için $4 > 2$ olduğundan kök yoktur.

### Soru 10 · ÖSYM tarzı
Her $a$ gerçek sayısı için $T_a(x) = a\sin x + \cos x$ biçiminde bir fonksiyon tanımlanıyor.

$T_a\left(\frac{\pi}{3}\right) = 2$ olduğuna göre $T_a(x)$ fonksiyonunun alabileceği en küçük değer kaçtır?

A) $-2$
B) $-\sqrt{3}$
C) $-1$
D) $0$
E) $1$

**Cevap:** A
**Çözüm:** $a\cdot\frac{\sqrt{3}}{2} + \frac{1}{2} = 2$ ise $a\sqrt{3} = 3$, $a = \sqrt{3}$. $\sqrt{3}\sin x + \cos x$ ifadesi $-\sqrt{3 + 1} = -2$ ile $2$ arasında kalır; en küçük değer $-2$. $-\sqrt{3}$, $a$'nın negatifini cevap sanmaktır.

### Soru 11 · ÖSYM tarzı
$a$ ve $b$ gerçek sayılar olmak üzere $f(x) = a\sin x + b\cos x$ fonksiyonunun $[0, 2\pi]$ aralığındaki grafiği aşağıda verilmiştir.

![Koordinat düzleminde 0 ile 2π arasında bir dalga. Grafik y eksenini −1'de kesiyor; x = π/2 noktasında değeri √3; bu iki nokta kırmızıyla işaretli ve √3 değeri kesikli çizgilerle eksenlere bağlanmış.](gorsel/ayt-matematik/12-02-soru11.svg "f(0) ve f(π/2) değerlerinden a ile b'yi bul.")

Buna göre $f(x) = 1$ denkleminin $[0, 2\pi)$ aralığındaki kökleri aşağıdakilerden hangisidir?

A) $0$ ve $\frac{2\pi}{3}$
B) $\frac{\pi}{6}$ ve $\frac{5\pi}{6}$
C) $\frac{\pi}{3}$ ve $\pi$
D) $\frac{\pi}{2}$ ve $\frac{7\pi}{6}$
E) $\frac{2\pi}{3}$ ve $\frac{4\pi}{3}$

**Cevap:** C
**Çözüm:** $f(0) = b = -1$ ve $f\left(\frac{\pi}{2}\right) = a = \sqrt{3}$. $\sqrt{3}\sin x - \cos x = 1$ denklemini $2$'ye bölünce $\sin\left(x - \frac{\pi}{6}\right) = \frac{1}{2}$; $x - \frac{\pi}{6} = \frac{\pi}{6}$ ya da $\frac{5\pi}{6}$, yani $x = \frac{\pi}{3}$ ya da $\pi$. Kontrol: $f(\pi) = 0 - (-1) = 1$. A, $b = 1$ alınınca; B, $\frac{\pi}{6}$ kaydırması unutulunca bulunur.

### Soru 12 · ÖSYM tarzı
$a$ ve $b$ sıfırdan farklı gerçek sayılardır. $a\sin x + b\cos x = 0$ denkleminin $[0, 2\pi)$ aralığındaki kökleri $x_1 < x_2$ olduğuna göre $x_2 - x_1$ kaçtır?

A) $\frac{\pi}{4}$
B) $\frac{\pi}{2}$
C) $\pi$
D) $\frac{3\pi}{2}$
E) $2\pi$

**Cevap:** C
**Çözüm:** Denklem $\tan x = -\frac{b}{a}$ denklemine dönüşür. Tanjantın periyodu $\pi$ olduğundan kökler $\theta$ ve $\theta + \pi$ biçimindedir ve aralıkta tam iki kök vardır; fark her zaman $\pi$'dir. $2\pi$, sinüsün periyodunu kullanmaktır.
