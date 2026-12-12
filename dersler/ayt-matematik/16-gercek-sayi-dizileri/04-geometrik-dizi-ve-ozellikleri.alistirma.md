---
baslik: Geometrik Dizi ve Özellikleri · Alıştırma
ders: ayt-matematik
soru: 12
guncelleme: 2026-12-12
---
# Alıştırma: Geometrik Dizi ve Özellikleri

Sorular özgündür ve ÖSYM soru tarzında yazılmıştır. Derse bakmadan çöz.

## Isınma

### Soru 1 · Kolay
İlk dört terimi verilen aşağıdaki dizilerden hangisi bir geometrik dizi olabilir?

A) $2, 4, 6, 8, \dots$
B) $3, -6, 12, -24, \dots$
C) $1, 4, 9, 16, \dots$
D) $5, 10, 20, 35, \dots$
E) $1, 3, 6, 10, \dots$

**Cevap:** B
**Çözüm:** $\frac{-6}{3} = \frac{12}{-6} = \frac{-24}{12} = -2$; oran sabittir, $r = -2$. A'da fark sabittir (aritmetik dizi), oran değil. D'de ilk iki oran $2$ ama $\frac{35}{20} \neq 2$; C ve E'de de oranlar değişir.

### Soru 2 · Kolay
İlk terimi $2$ ve ortak çarpanı $3$ olan geometrik dizinin $5$. terimi kaçtır?

A) $30$
B) $54$
C) $81$
D) $162$
E) $486$

**Cevap:** D
**Çözüm:** $a_5 = 2 \cdot 3^4 = 2 \cdot 81 = 162$. Üssü $5$ alan $2 \cdot 3^5 = 486$ bulur; ilk terimi unutan $81$, bir terim eksik sayan $54$ bulur.

### Soru 3 · Kolay
Pozitif terimli bir geometrik dizinin ardışık üç terimi bu sırayla $4$, $x$ ve $25$'tir.

Buna göre $x$ kaçtır?

A) $10$
B) $12$
C) $\frac{29}{2}$
D) $21$
E) $100$

**Cevap:** A
**Çözüm:** Ortadaki terimin karesi öbür ikisinin çarpımıdır: $x^2 = 4 \cdot 25 = 100$; terimler pozitif olduğundan $x = 10$. Kontrol: $4, 10, 25$ dizisinde $r = \frac{5}{2}$. $\frac{29}{2}$ aritmetik ortalamadır; $100$ ise karekök almayı unutan birinin cevabıdır.

## Orta

### Soru 4 · Orta
Bir geometrik dizide $a_2 = 6$ ve $a_5 = 162$ olduğuna göre $a_7$ kaçtır?

A) $486$
B) $729$
C) $1458$
D) $2916$
E) $4374$

**Cevap:** C
**Çözüm:** $a_5 = a_2 \cdot r^3$ ise $r^3 = 27$, $r = 3$. $a_7 = a_5 \cdot r^2 = 162 \cdot 9 = 1458$. $486$, $a_6$'dır; $4374$, bir adım fazla ilerleyip $a_8$'i bulan birinin cevabıdır.

### Soru 5 · Orta
Pozitif terimli bir geometrik dizide $a_2 \cdot a_{10} = 144$ ve $a_4 = 3$ olduğuna göre $a_8$ kaçtır?

A) $12$
B) $24$
C) $36$
D) $42$
E) $48$

**Cevap:** E
**Çözüm:** $2 + 10 = 4 + 8$ olduğundan $a_4 \cdot a_8 = a_2 \cdot a_{10} = 144$; $a_8 = \frac{144}{3} = 48$. $12$, $\sqrt{144}$ ile $a_6$'yı bulup duran birinin cevabıdır.

### Soru 6 · Orta
$3$ ile $96$ arasına, bütün sayılar bir geometrik dizi oluşturacak biçimde $4$ terim yerleştiriliyor.

Yerleştirilen terimlerin küçükten büyüğe **üçüncüsü** kaçtır?

A) $12$
B) $24$
C) $32$
D) $48$
E) $96$

**Cevap:** B
**Çözüm:** $6$ terimli dizide $5$ adım vardır: $3 \cdot r^5 = 96$, $r^5 = 32$, $r = 2$. Dizi $3, 6, 12, 24, 48, 96$; yerleştirilen terimler $6, 12, 24, 48$ ve üçüncüsü $24$. $12$, $3$'ü de sayıp dizinin üçüncü terimini alan birinin cevabıdır; $32$ ise $r^5$'tir.

### Soru 7 · Orta
$x - 2$, $x$ ve $x + 6$ sayıları bu sırayla bir geometrik dizinin ardışık üç terimidir.

Buna göre bu dizide $x + 6$'dan sonra gelen terim kaçtır?

A) $12$
B) $18$
C) $21$
D) $27$
E) $81$

**Cevap:** D
**Çözüm:** $x^2 = (x - 2)(x + 6) = x^2 + 4x - 12$ ise $x = 3$. Terimler $1, 3, 9$, $r = 3$; sonraki terim $27$. $12$, farkları sabit sanıp $9 + 3$ yazan birinin cevabıdır; $81$ ise $9 \cdot 9$ yazan birinin cevabıdır.

## ÖSYM tarzı

### Soru 8 · ÖSYM tarzı
$125$ cm yükseklikten bırakılan bir top, yere her çarpışından sonra bir önceki yüksekliğinin $\frac{3}{5}$'i kadar yükseliyor.

Buna göre top, yere üçüncü kez çarptıktan sonra kaç cm yükselir?

A) $27$
B) $36$
C) $45$
D) $54$
E) $75$

**Cevap:** A
**Çözüm:** Çarpışmalardan sonraki yükseklikler $125 \cdot \frac{3}{5} = 75$, $75 \cdot \frac{3}{5} = 45$, $45 \cdot \frac{3}{5} = 27$; ortak çarpanı $\frac{3}{5}$ olan geometrik dizi. Üçüncü çarpışmadan sonra $27$ cm. $45$, bırakılma yüksekliğini birinci terim sayıp bir adım eksik ilerleyen birinin cevabıdır.

### Soru 9 · ÖSYM tarzı
Kalınlığı $0{,}1$ mm olan bir kâğıt her katlamada ikiye katlanıyor; böylece her katlamada kalınlık iki katına çıkıyor.

Kâğıdın kalınlığının $25{,}6$ mm olması için kaç kez katlanması gerekir?

A) $4$
B) $5$
C) $6$
D) $7$
E) $8$

**Cevap:** E
**Çözüm:** $n$ katlamadan sonra kalınlık $0{,}1 \cdot 2^n$ mm'dir: $2^n = 256 = 2^8$, $n = 8$. $7$ katlamada kalınlık yalnızca $0{,}1 \cdot 128 = 12{,}8$ mm'dir; $256 = 2^8$ yerine $2^7$ yazan $7$ bulur.

### Soru 10 · ÖSYM tarzı
Bir öğrenci iki biriktirme planını karşılaştırıyor:

- Birinci planda 1. hafta $100$ TL, sonraki her hafta bir önceki haftadan $100$ TL fazla biriktiriyor.
- İkinci planda 1. hafta $1$ TL, sonraki her hafta bir önceki haftanın iki katı kadar biriktiriyor.

İkinci planda bir haftada biriktirilen para, aynı hafta birinci planda biriktirilen parayı ilk kez kaçıncı haftada geçer?

A) $10$
B) $11$
C) $12$
D) $13$
E) $14$

**Cevap:** C
**Çözüm:** $n$. hafta birinci planda $100n$ TL (aritmetik), ikinci planda $2^{\,n-1}$ TL (geometrik) biriktirilir. $11$. hafta $1100 > 1024$; $12$. hafta $2048 > 1200$ olur ve ikinci plan ilk kez geçer. $10$, ikinci planda üssü $n$ alıp $2^{10} = 1024 > 1000$ yazan birinin cevabıdır; $11$ ise $1024 < 1100$ olduğunu gözden kaçıranın cevabıdır.

### Soru 11 · ÖSYM tarzı
Ortak çarpanı bilinmeyen bir geometrik dizide $a_2 = 3$ ve $a_6 = 48$'dir.

Buna göre $a_4$ kaçtır?

A) $6$
B) $12$
C) $18$
D) $24$
E) $\frac{51}{2}$

**Cevap:** B
**Çözüm:** $4$, $2$ ile $6$'nın tam ortasıdır: $a_4^2 = a_2 \cdot a_6 = 144$. Ayrıca $a_4 = a_2 \cdot r^2 = 3r^2$ pozitiftir; $r = 2$ de $r = -2$ de olsa $a_4 = 12$. $\frac{51}{2}$, aritmetik ortalamayı alan birinin cevabıdır; $24$ ise $a_5$'i $r = 2$ ile bulup duran birinin cevabıdır.

### Soru 12 · ÖSYM tarzı
Alanı $64$ cm² olan bir eşkenar üçgenle başlanıyor. Her adımda, her dolu üçgen kenarlarının orta noktaları birleştirilerek $4$ eş üçgene bölünüyor ve ortadaki üçgen boşaltılıyor. İlk üç adım aşağıda gösterilmiştir.

![Üç eşkenar üçgen yan yana. 1. adımda tamamı mavi dolu bir üçgen. 2. adımda ortası beyaz, köşelerde 3 mavi üçgen. 3. adımda bu üç üçgenin her birinin de ortası boşaltılmış, 9 küçük mavi üçgen.](gorsel/ayt-matematik/16-04-soru12.svg "Her adımda dolu alanın ne kadarı kalıyor?")

Buna göre $4$. adımda dolu üçgenlerin alanları toplamı kaç cm²'dir?

A) $12$
B) $16$
C) $27$
D) $36$
E) $48$

**Cevap:** C
**Çözüm:** Her adımda her dolu üçgenin $4$ parçasından $3$'ü dolu kalır; dolu alan $\frac{3}{4}$ ile çarpılır. Alanlar $64, 48, 36, 27$: $4$. adımda $64 \cdot \left(\frac{3}{4}\right)^3 = 27$ cm². $36$, $3$. adımın alanıdır; $16$, boşaltılan üçgeni dolu kalan sanıp $64 \cdot \frac{1}{4}$ yazan birinin cevabıdır.
