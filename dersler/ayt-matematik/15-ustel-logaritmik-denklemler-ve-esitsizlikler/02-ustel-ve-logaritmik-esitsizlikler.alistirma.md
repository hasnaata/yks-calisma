---
baslik: Üstel ve Logaritmik Eşitsizlikler · Alıştırma
ders: ayt-matematik
soru: 12
guncelleme: 2026-12-12
---
# Alıştırma: Üstel ve Logaritmik Eşitsizlikler

Sorular özgündür ve ÖSYM soru tarzında yazılmıştır. Derse bakmadan çöz.

## Isınma

### Soru 1 · Kolay
$3^{2x-1} \ge 27$ eşitsizliğini sağlayan en küçük $x$ tam sayısı kaçtır?

A) $-1$
B) $0$
C) $1$
D) $2$
E) $3$

**Cevap:** D
**Çözüm:** $27 = 3^3$, taban $3 > 1$: $2x - 1 \ge 3$, $x \ge 2$. En küçük tam sayı $2$'dir ve eşitlik izinli olduğu için dahildir. $3$, eşitsizliği kesin ($>$) sanıp $2$'yi dışarıda bırakan birinin cevabıdır.

### Soru 2 · Kolay
$\left(\frac{1}{2}\right)^{x-5} > 4$ eşitsizliğini sağlayan en büyük $x$ tam sayısı kaçtır?

A) $2$
B) $3$
C) $4$
D) $6$
E) $7$

**Cevap:** A
**Çözüm:** $4 = \left(\frac{1}{2}\right)^{-2}$. Taban $\frac{1}{2}$, yön değişir: $x - 5 < -2$, $x < 3$. En büyük tam sayı $2$'dir. $3$, aralığın ucunu dahil sanan birinin cevabıdır; uç hariç. Kontrol: $x = 2$ için $\left(\frac{1}{2}\right)^{-3} = 8 > 4$, $x = 3$ için $4 > 4$ yanlış.

### Soru 3 · Kolay
$\log_2(x + 3) < 4$ eşitsizliğini sağlayan kaç tane $x$ tam sayısı vardır?

A) $11$
B) $12$
C) $13$
D) $14$
E) $15$

**Cevap:** E
**Çözüm:** Şart: $x + 3 > 0$, $x > -3$. Taban $2$: $x + 3 < 16$, $x < 13$. Çözüm $-3 < x < 13$: tam sayılar $-2, -1, \dots, 12$, toplam $12 - (-2) + 1 = 15$ tane. $13$, negatif tam sayıları unutup $0$'dan $12$'ye kadar sayanın; $12$, yalnızca pozitif tam sayıları sayanın cevabıdır.

## Orta

### Soru 4 · Orta
$\log_{\frac{1}{3}}(x - 1) > -2$ eşitsizliğini sağlayan kaç tane $x$ tam sayısı vardır?

A) $7$
B) $8$
C) $9$
D) $10$
E) $11$

**Cevap:** B
**Çözüm:** Şart: $x > 1$. $-2 = \log_{\frac{1}{3}} 9$; taban $\frac{1}{3}$ olduğu için yön değişir: $x - 1 < 9$, $x < 10$. Çözüm $1 < x < 10$: $2, 3, \dots, 9$, yani $8$ tam sayı. $9$, $1$'i ya da $10$'u dahil eden; yönü çevirmeyen ise sonsuz çözüm ($x > 10$) bulur.

### Soru 5 · Orta
$9^x - 10 \cdot 3^x + 9 \le 0$ eşitsizliğini sağlayan $x$ tam sayılarının toplamı kaçtır?

A) $1$
B) $2$
C) $3$
D) $6$
E) $9$

**Cevap:** C
**Çözüm:** $t = 3^x > 0$ dersen $t^2 - 10t + 9 \le 0$, $(t - 1)(t - 9) \le 0$, $1 \le t \le 9$. Yani $3^0 \le 3^x \le 3^2$, $0 \le x \le 2$. Tam sayılar $0, 1, 2$, toplam $3$. $9$, üst uç $t = 9$'u $x$'e geri çevirmeyi unutanın; $6$, $3^x \le 9$ yerine $x \le 3$ yazıp $0 + 1 + 2 + 3$ toplayanın cevabıdır.

### Soru 6 · Orta
$\log_2 x + \log_2(x + 2) \le 3$ eşitsizliğinin çözüm kümesi aşağıdakilerden hangisidir?

A) $(0, 2]$
B) $[-4, 2]$
C) $(0, 4]$
D) $[2, \infty)$
E) $(-4, 2)$

**Cevap:** A
**Çözüm:** Şartlar $x > 0$ ve $x > -2$, birlikte $x > 0$. $\log_2\big(x(x + 2)\big) \le \log_2 8$, taban $2$: $x^2 + 2x - 8 \le 0$, $(x + 4)(x - 2) \le 0$, $-4 \le x \le 2$. Şartla kesişim $(0, 2]$. $[-4, 2]$, tanım şartını unutanın cevabıdır.

### Soru 7 · Orta
$a$, $b$ ve $c$ pozitif gerçek sayılar olmak üzere

$$0{,}5^{a} > 0{,}5^{b} \qquad\text{ve}\qquad \log_3 b < \log_3 c$$

olduğuna göre $a$, $b$ ve $c$ arasındaki sıralama aşağıdakilerden hangisidir?

A) $c < b < a$
B) $b < a < c$
C) $b < c < a$
D) $a < c < b$
E) $a < b < c$

**Cevap:** E
**Çözüm:** Taban $0{,}5 < 1$ olduğundan üslerde yön değişir: $a < b$. Taban $3 > 1$ olduğundan yön aynı kalır: $b < c$. Birlikte $a < b < c$. İlk eşitsizlikte yönü çevirmeyen $b < a$ yazar ve B ya da C'ye gider.

## ÖSYM tarzı

### Soru 8 · ÖSYM tarzı
$f(x) = \sqrt{\log_{\frac{1}{2}}(x - 3)}$ fonksiyonunun en geniş tanım kümesi aşağıdakilerden hangisidir?

A) $(3, \infty)$
B) $[4, \infty)$
C) $(3, 4)$
D) $(3, 4]$
E) $[3, 4]$

**Cevap:** D
**Çözüm:** İki şart var: logaritmanın içi pozitif ($x > 3$) ve kökün içi negatif değil ($\log_{\frac{1}{2}}(x - 3) \ge 0 = \log_{\frac{1}{2}} 1$). Taban $\frac{1}{2}$, yön değişir: $x - 3 \le 1$, $x \le 4$. Kesişim $(3, 4]$. Yönü çevirmeyen $[4, \infty)$, eşitliği unutan $(3, 4)$ bulur.

### Soru 9 · ÖSYM tarzı
Bir hastaya $160$ mg ilaç veriliyor. Kandaki ilaç miktarı her $4$ saatte bir yarıya iniyor; $t$ saat sonra kandaki miktar

$$M(t) = 160 \cdot \left(\frac{1}{2}\right)^{\frac{t}{4}}$$

mg oluyor. Hastaya yeni doz, kandaki ilaç miktarı $10$ mg ya da daha az olduğunda verilebiliyor.

Buna göre ilk dozdan sonra yeni doz için en az kaç saat beklenmelidir?

A) $12$
B) $16$
C) $20$
D) $32$
E) $64$

**Cevap:** B
**Çözüm:** $160 \cdot \left(\frac{1}{2}\right)^{\frac{t}{4}} \le 10$ ise $\left(\frac{1}{2}\right)^{\frac{t}{4}} \le \frac{1}{16} = \left(\frac{1}{2}\right)^4$. Taban $\frac{1}{2}$, yön değişir: $\frac{t}{4} \ge 4$, $t \ge 16$. $160 \to 80 \to 40 \to 20 \to 10$: dört yarılanma, $16$ saat. $12$ saatte miktar $20$ mg'dır; $64$, $\frac{1}{16}$'yı $\left(\frac{1}{2}\right)^4$ yerine üs olarak $16$ alıp $\frac{t}{4} \ge 16$ yazanın cevabıdır.

### Soru 10 · ÖSYM tarzı
$x$ bir tam sayı olmak üzere

$$\frac{1}{9} < 3^{x-2} \le 27 \qquad\text{ve}\qquad \log_{0{,}5}(x - 1) < -1$$

eşitsizliklerinin ikisini de sağlayan $x$ değerlerinin toplamı kaçtır?

A) $5$
B) $7$
C) $9$
D) $12$
E) $15$

**Cevap:** C
**Çözüm:** İlki: $3^{-2} < 3^{x-2} \le 3^3$, taban $3$: $-2 < x - 2 \le 3$, $0 < x \le 5$. İkincisi: şart $x > 1$; $-1 = \log_{0{,}5} 2$, taban $0{,}5$, yön değişir: $x - 1 > 2$, $x > 3$. Ortak tam sayılar $4$ ve $5$, toplam $9$. İkinci eşitsizlikte yönü çevirmeyen $1 < x < 3$ ile $x = 2$'yi bulur; $15$, yalnızca ilk eşitsizliğin $1, 2, 3, 4, 5$ çözümlerini toplayanın cevabıdır.

### Soru 11 · ÖSYM tarzı
Bir bilgi yarışmasında yarışmacı $1024$ puanla başlıyor. Her yanlış cevapta puanı yarıya iniyor. Puanı $5$'in altına düşen yarışmacı elenir.

Hiç doğru cevap vermeyen bir yarışmacı en az kaç yanlış cevaptan sonra elenir?

A) $5$
B) $6$
C) $7$
D) $8$
E) $9$

**Cevap:** D
**Çözüm:** $n$ yanlıştan sonra puan $\frac{1024}{2^n}$. $\frac{1024}{2^n} < 5$ ise $2^n > 204{,}8$. $2^7 = 128$ yetmez, $2^8 = 256$ yeter: $n = 8$. Kontrol: $7$ yanlışta puan $8$, $8$ yanlışta $4$. $7$, puanın $5$'e yaklaşmasını yeterli sanan birinin cevabıdır.

### Soru 12 · ÖSYM tarzı
$a$ bir tam sayı olmak üzere $\log_2(x - a) < 3$ eşitsizliğini sağlayan $x$ tam sayılarının toplamı $63$'tür.

Buna göre $a$ kaçtır?

A) $1$
B) $2$
C) $3$
D) $4$
E) $5$

**Cevap:** E
**Çözüm:** Şart $x > a$; taban $2$: $x - a < 8$. Çözüm $a < x < a + 8$; tam sayılar $a + 1, \dots, a + 7$, yani $7$ tane, toplamları $7a + 28$. $7a + 28 = 63$ ise $a = 5$. Kontrol: $6 + 7 + \dots + 12 = 63$. Uçları dahil edip $a, \dots, a + 8$ olmak üzere $9$ tam sayı sayan $9a + 36 = 63$ yazar ve yanlışlıkla $a = 3$ bulur.
