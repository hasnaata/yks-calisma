---
baslik: Aritmetik Dizi ve Özellikleri · Alıştırma
ders: ayt-matematik
soru: 12
guncelleme: 2026-12-12
---
# Alıştırma: Aritmetik Dizi ve Özellikleri

Sorular özgündür ve ÖSYM soru tarzında yazılmıştır. Derse bakmadan çöz.

## Isınma

### Soru 1 · Kolay
Genel terimi aşağıda verilen dizilerden hangisi bir aritmetik dizidir?

A) $a_n = 5 - 3n$
B) $a_n = n^2 + 1$
C) $a_n = 2^n$
D) $a_n = \frac{6}{n}$
E) $a_n = n(n + 1)$

**Cevap:** A
**Çözüm:** $a_{n+1} - a_n = \big(5 - 3(n + 1)\big) - (5 - 3n) = -3$ sabittir; dizi aritmetiktir, $d = -3$. $n^2 + 1$ ve $n(n + 1)$ dizilerinde farklar $3, 5, 7, \dots$ ve $4, 6, 8, \dots$ diye değişir; $2^n$ ve $\frac{6}{n}$ de $n$'ye göre birinci dereceden değildir.

### Soru 2 · Kolay
$2, 9, 16, 23, \dots$ aritmetik dizisinin $30$. terimi kaçtır?

A) $198$
B) $203$
C) $205$
D) $210$
E) $212$

**Cevap:** C
**Çözüm:** $a_1 = 2$, $d = 7$: $a_{30} = 2 + 29 \cdot 7 = 205$. $30$ tane $d$ ekleyen $212$ bulur; ilk terimi unutup yalnızca $30 \cdot 7$ yazan $210$ bulur.

### Soru 3 · Kolay
Bir aritmetik dizide $a_3 = 10$ ve $a_7 = 22$ olduğuna göre dizinin ilk terimi kaçtır?

A) $-2$
B) $1$
C) $3$
D) $4$
E) $7$

**Cevap:** D
**Çözüm:** $d = \frac{22 - 10}{7 - 3} = 3$. $a_1 = a_3 - 2d = 10 - 6 = 4$. $a_1 = a_3 - 3d$ yazan $1$ bulur; $3$ ortak farktır, $7$ ise ikinci terimdir.

## Orta

### Soru 4 · Orta
$x - 2$, $x + 4$ ve $3x - 2$ sayıları bu sırayla bir aritmetik dizinin ardışık üç terimidir.

Buna göre bu dizinin ortak farkı kaçtır?

A) $4$
B) $6$
C) $8$
D) $10$
E) $12$

**Cevap:** B
**Çözüm:** Ortadaki terim öbür ikisinin ortalamasıdır: $2(x + 4) = (x - 2) + (3x - 2)$, yani $2x + 8 = 4x - 4$, $x = 6$. Terimler $4, 10, 16$; ortak fark $6$. $4$, $x$'i bulup ilk terimi ortak fark sanan birinin cevabıdır; $10$ ise ortadaki terimdir.

### Soru 5 · Orta
Bir aritmetik dizide $a_2 + a_6 + a_{10} = 45$ olduğuna göre $a_1 + a_{11}$ toplamı kaçtır?

A) $15$
B) $20$
C) $30$
D) $45$
E) $60$

**Cevap:** C
**Çözüm:** $2 + 10 = 6 + 6$ olduğundan $a_2 + a_{10} = 2a_6$; toplam $3a_6 = 45$, $a_6 = 15$. $1 + 11 = 6 + 6$ olduğundan $a_1 + a_{11} = 2a_6 = 30$. $15$, $a_6$'nın kendisidir; $45$, verilen toplamı olduğu gibi yazan birinin cevabıdır.

### Soru 6 · Orta
$7$ ile $52$ arasına, bütün sayılar bir aritmetik dizi oluşturacak biçimde $p$ tane terim yerleştirildiğinde dizinin ortak farkı $5$ oluyor.

Buna göre $p$ kaçtır?

A) $8$
B) $9$
C) $10$
D) $11$
E) $12$

**Cevap:** A
**Çözüm:** $\frac{52 - 7}{p + 1} = 5$ ise $p + 1 = 9$, $p = 8$. Dizi $7, 12, 17, \dots, 52$ olur ve $10$ terimlidir; iki uç çıkarılınca $8$ terim kalır. $9$, aralık sayısını yerleştirilen terim sayısı sanan birinin cevabıdır.

### Soru 7 · Orta
Genel terimi $a_n = (k - 2)\,n^2 + kn + 3$ olan dizi bir aritmetik dizidir.

Buna göre bu dizinin $10$. terimi kaçtır?

A) $13$
B) $20$
C) $21$
D) $23$
E) $25$

**Cevap:** D
**Çözüm:** Aritmetik dizinin genel terimi $n$'ye göre birinci dereceden olmalıdır; $n^2$'nin katsayısı $0$ olmalı: $k = 2$. $a_n = 2n + 3$, $a_{10} = 23$. $21$, $a_{10}$ yerine $a_9$'u bulan birinin cevabıdır; $20$, sabit terimi unutan birinin cevabıdır.

## ÖSYM tarzı

### Soru 8 · ÖSYM tarzı
Bir öğrenci kumbarasına birinci hafta $15$ TL atıyor ve sonraki her hafta bir önceki haftadan $5$ TL fazla atıyor.

Öğrencinin bir haftada attığı para ilk kez kaçıncı haftada $100$ TL'yi **geçer**?

A) $17$
B) $18$
C) $19$
D) $20$
E) $21$

**Cevap:** C
**Çözüm:** $n$. haftada atılan para $15 + (n - 1) \cdot 5 = 5n + 10$ TL. $18$. hafta tam $100$ TL atılır, bu $100$'ü geçmez; $19$. hafta $105$ TL ile ilk kez geçer. $18$, eşitliği yeterli sayan; $17$, $(n - 1)$ yerine $n$ alan birinin cevabıdır.

### Soru 9 · ÖSYM tarzı
İki su deposu için şu bilgiler veriliyor:

- A deposunda 1. günün sonunda $5$ ton su vardır ve her gün depoya $4$ ton su eklenir.
- B deposunda 1. günün sonunda $71$ ton su vardır ve her gün depodan $2$ ton su çekilir.

Bir günün sonunda iki depodaki su miktarı eşit oluyor. Bu anda depoların her birinde kaç ton su vardır?

A) $41$
B) $43$
C) $45$
D) $47$
E) $49$

**Cevap:** E
**Çözüm:** $n$. günün sonunda A'da $5 + 4(n - 1) = 4n + 1$, B'de $71 - 2(n - 1) = 73 - 2n$ ton su var. $4n + 1 = 73 - 2n$ ise $n = 12$ ve miktar $4 \cdot 12 + 1 = 49$ ton. Kontrol: $73 - 24 = 49$. $45$, A deposunun $11$. gündeki miktarıdır.

### Soru 10 · ÖSYM tarzı
Eş uzunluktaki çubuklarla yan yana kareler oluşturuluyor. İlk üç şekil aşağıda verilmiştir.

![Üç şekil yan yana. 1. şekilde 4 çubukla yapılmış bir kare, 2. şekilde yan yana iki kare, 3. şekilde yan yana üç kare var. Bitişik karelerin ortak kenarı tek çubuktur.](gorsel/ayt-matematik/16-03-soru10.svg "Her yeni kare için kaç çubuk ekleniyor?")

Bu düzenle devam edildiğinde $100$ çubuğun tamamı kullanılarak oluşturulan şekilde kaç kare vardır?

A) $25$
B) $33$
C) $34$
D) $49$
E) $50$

**Cevap:** B
**Çözüm:** Çubuk sayıları $4, 7, 10, \dots$; her yeni kare için $3$ çubuk eklenir, çünkü bir kenarı öncekiyle ortaktır. $n$. şekilde $4 + (n - 1) \cdot 3 = 3n + 1$ çubuk vardır: $3n + 1 = 100$, $n = 33$. $25$, her kareye ayrı $4$ çubuk sayan birinin cevabıdır.

### Soru 11 · ÖSYM tarzı
$20$ günlük bir okuma planında her gün okunan sayfa sayısı, bir önceki günden aynı miktarda fazladır. Planın $5$. gününde $26$, $12$. gününde $47$ sayfa okunuyor.

Buna göre planın son gününde kaç sayfa okunur?

A) $62$
B) $65$
C) $68$
D) $71$
E) $74$

**Cevap:** D
**Çözüm:** $d = \frac{47 - 26}{12 - 5} = 3$. $a_{20} = a_{12} + 8 \cdot 3 = 47 + 24 = 71$. $74$, $9$ tane $d$ ekleyip $21$. günü bulan birinin cevabıdır; $68$ ise $19$. gündür.

### Soru 12 · ÖSYM tarzı
Bir aritmetik dizide $a_4 + a_{12} = 26$ ve $a_3 = 3$ olduğuna göre $a_{15}$ kaçtır?

A) $21$
B) $23$
C) $25$
D) $26$
E) $27$

**Cevap:** E
**Çözüm:** $4 + 12 = 8 + 8$ olduğundan $2a_8 = 26$, $a_8 = 13$. $d = \frac{13 - 3}{8 - 3} = 2$ ve $a_{15} = a_8 + 7 \cdot 2 = 27$. $26$, $a_4 + a_{12}$ toplamını tek bir terim gibi yazan birinin cevabıdır; $25$ ise $a_{14}$'tür.
