---
baslik: İkinci Dereceden Bir Bilinmeyenli Eşitsizliklerin Çözüm Kümesi · Alıştırma
ders: ayt-matematik
soru: 12
guncelleme: 2026-12-12
---
# Alıştırma: İkinci Dereceden Bir Bilinmeyenli Eşitsizliklerin Çözüm Kümesi

Sorular özgündür ve ÖSYM soru tarzında yazılmıştır. Derse bakmadan çöz.

## Isınma

### Soru 1 · Kolay
$x^2 - 16 \leq 0$ eşitsizliğinin çözüm kümesi aşağıdakilerden hangisidir?

A) $(-\infty, -4] \cup [4, \infty)$
B) $(-4, 4)$
C) $[-4, 4]$
D) $[-16, 16]$
E) $(-\infty, 4]$

**Cevap:** C
**Çözüm:** $(x + 4)(x - 4) \leq 0$; $a > 0$ olduğundan kökler arası negatiftir, eşittir olduğu için kökler de girer: $[-4, 4]$. E, $x^2 \leq 16$'dan "$x \leq 4$" yazmaktır; $x = -5$ bunu sağlar ama $25 \leq 16$ yanlıştır. B uçları atar, A ise kökler dışını alır.

### Soru 2 · Kolay
$x^2 + 4x + 7 > 0$ eşitsizliğinin çözüm kümesi aşağıdakilerden hangisidir?

A) $\mathbb{R}$
B) $\varnothing$
C) $(-\infty, -2)$
D) $(-2, \infty)$
E) $\mathbb{R} - \{-2\}$

**Cevap:** A
**Çözüm:** $\Delta = 16 - 28 = -12 < 0$, gerçek kök yok; ifade her yerde $a = 1$ ile aynı işaretli, yani hep pozitiftir. Çözüm kümesi $\mathbb{R}$'dir. E, $\Delta = 0$ durumuyla karıştırmaktır; B, kök olmamasını "çözüm yok" sanmaktır.

### Soru 3 · Kolay
$x^2 - 10x + 25 \leq 0$ eşitsizliğinin çözüm kümesi aşağıdakilerden hangisidir?

A) $\varnothing$
B) $\mathbb{R}$
C) $\mathbb{R} - \{5\}$
D) $(-\infty, 5]$
E) $\{5\}$

**Cevap:** E
**Çözüm:** İfade $(x - 5)^2$'dir ve hiçbir zaman negatif olmaz; yalnızca $x = 5$'te $0$ olur. "$\leq 0$" için tek çözüm $5$: $\{5\}$. A, eşittiri görmeyenin; C, eşitsizliği "$> 0$" gibi çözenin cevabıdır.

## Orta

### Soru 4 · Orta
$2x^2 - 5x - 3 < 0$ eşitsizliğini sağlayan tam sayıların toplamı kaçtır?

A) $-3$
B) $2$
C) $3$
D) $5$
E) $6$

**Cevap:** C
**Çözüm:** $2x^2 - 5x - 3 = (2x + 1)(x - 3)$; kökler $-\frac{1}{2}$ ve $3$. $a > 0$, kökler arası negatif: $-\frac{1}{2} < x < 3$. Tam sayılar $0, 1, 2$; toplam $3$. $6$, kök olan $3$'ü de ekleyenin; $-3$, kökleri $\frac{1}{2}$ ve $-3$ diye ters işaretle bulanın ($-2 - 1 + 0$) cevabıdır.

### Soru 5 · Orta
$x^2 + bx + c \leq 0$ eşitsizliğinin çözüm kümesi $[-2, 5]$ olduğuna göre $b + c$ kaçtır?

A) $-13$
B) $-10$
C) $-7$
D) $7$
E) $13$

**Cevap:** A
**Çözüm:** Çözüm kümesinin uçları köklerdir: $x^2 + bx + c = (x + 2)(x - 5) = x^2 - 3x - 10$. $b = -3$, $c = -10$, toplam $-13$. $-7$, $b$'yi kökler toplamı $3$ alanın; $7$, $c$'yi $+10$ alanın cevabıdır.

### Soru 6 · Orta
$-x^2 + 6x + m - 2 < 0$ eşitsizliği her $x$ gerçek sayısı için sağlandığına göre $m$'nin alabileceği en büyük tam sayı değeri kaçtır?

A) $-9$
B) $-8$
C) $-7$
D) $-6$
E) $7$

**Cevap:** B
**Çözüm:** $a = -1 < 0$ sağlanıyor; ayrıca $\Delta < 0$ olmalı: $36 + 4(m - 2) < 0$, $4m < -28$, $m < -7$. En büyük tam sayı $-8$. $-7$ sınır değeridir: $m = -7$ iken $\Delta = 0$ olur ve $x = 3$'te ifade $0$'a eşittir, "$< 0$" sağlanmaz.

### Soru 7 · Orta
$x^2 < 3x + 10$ eşitsizliğini sağlayan tam sayıların toplamı kaçtır?

A) $-9$
B) $6$
C) $9$
D) $10$
E) $12$

**Cevap:** C
**Çözüm:** Her şeyi sola topla: $x^2 - 3x - 10 < 0$, $(x + 2)(x - 5) < 0$, yani $-2 < x < 5$. Tam sayılar $-1, 0, 1, 2, 3, 4$; toplam $9$. $12$, kökler $-2$ ve $5$'i de ekleyenin; $-9$, kökleri ters işaretle bulup $(-5, 2)$ aralığını alanın; $6$, toplamak yerine tam sayıları sayanın cevabıdır.

## ÖSYM tarzı

### Soru 8 · ÖSYM tarzı
Bir oyuncak roketin fırlatıldıktan $t$ saniye sonraki yerden yüksekliği

$$h(t) = -5t^2 + 40t$$

metredir. Roketin üzerindeki kamera, roket yerden en az $75$ metre yüksekteyken çekim yapmaktadır.

Buna göre kamera kaç saniye çekim yapar?

A) $1$
B) $2$
C) $3$
D) $5$
E) $8$

**Cevap:** B
**Çözüm:** $-5t^2 + 40t \geq 75$; $-5$'e bölünce yön değişir: $t^2 - 8t + 15 \leq 0$, $(t - 3)(t - 5) \leq 0$, yani $3 \leq t \leq 5$. Süre $5 - 3 = 2$ saniye. $3$ ve $5$ aralığın uçlarıdır; $8$ ise roketin yere düştüğü andır.

### Soru 9 · ÖSYM tarzı
İkinci dereceden $f$ fonksiyonunun grafiği aşağıda verilmiştir. Grafik x eksenini $-1$ ve $5$ noktalarında, y eksenini $5$ noktasında kesmektedir.

![Koordinat düzleminde aşağı açılan bir parabol. x eksenini −1 ve 5'te, y eksenini 5'te kesiyor; bu üç nokta işaretli.](gorsel/ayt-matematik/05-01-soru9.svg "Kökleri ve y eksenini kestiği noktayı kullanarak f'nin kuralını yaz.")

Buna göre $f(x) > 5$ eşitsizliğini sağlayan kaç tam sayı vardır?

A) $2$
B) $3$
C) $4$
D) $5$
E) $6$

**Cevap:** B
**Çözüm:** $f(x) = a(x + 1)(x - 5)$ ve $f(0) = -5a = 5$, $a = -1$: $f(x) = -x^2 + 4x + 5$. $f(x) > 5$ ise $-x^2 + 4x > 0$, yani $x(x - 4) < 0$, $0 < x < 4$. Tam sayılar $1, 2, 3$: $3$ tane. $5$, $0$ ile $4$'ü de sayanın ya da $f(x) > 0$ eşitsizliğini çözüp $(-1, 5)$ aralığındaki tam sayıları sayanın cevabıdır.

### Soru 10 · ÖSYM tarzı
Bir atölyede günde $x$ adet ürün üretildiğinde günlük kâr

$$K(x) = -x^2 + 70x - 600$$

TL olarak hesaplanmaktadır. Atölye sahibi günlük kârın en az $400$ TL olmasını istemektedir.

Buna göre günlük üretim miktarı kaç farklı değer alabilir?

A) $20$
B) $29$
C) $30$
D) $31$
E) $49$

**Cevap:** D
**Çözüm:** $-x^2 + 70x - 600 \geq 400$ ise $x^2 - 70x + 1000 \leq 0$, $(x - 20)(x - 50) \leq 0$, yani $20 \leq x \leq 50$. Bu aralıkta $50 - 20 + 1 = 31$ tam sayı vardır. $30$, uçlardan birini unutanın; $29$, iki ucu da atanın; $49$ ise yalnızca kâr ($K > 0$) koşulunu çözenin cevabıdır.

### Soru 11 · ÖSYM tarzı
$m$ bir tam sayı olmak üzere $x^2 - 6x + m < 0$ eşitsizliğini sağlayan tam sayılar **yalnızca** $2$, $3$ ve $4$'tür.

Buna göre $m$'nin alabileceği değerlerin toplamı kaçtır?

A) $11$
B) $13$
C) $15$
D) $18$
E) $21$

**Cevap:** D
**Çözüm:** Kökler $3 \pm d$ biçimindedir ve $d^2 = 9 - m$. Aralık $2, 3, 4$'ü içerip $1$ ve $5$'i içermemeli: $1 < d \leq 2$, yani $1 < 9 - m \leq 4$, $5 \leq m < 8$. $m \in \{5, 6, 7\}$, toplam $18$. $m = 5$'te kökler $1$ ve $5$ olur, açık aralık $(1, 5)$ yine yalnızca $2, 3, 4$'ü içerir; bunu atan $13$ bulur. $m = 8$'de çözüm $(2, 4)$ olur ve yalnızca $3$ kalır; $5$'i atıp $8$'i ekleyen $21$ bulur.

### Soru 12 · ÖSYM tarzı
Bir bahçıvan $40$ metre uzunluğundaki telin tamamıyla dikdörtgen biçiminde bir alanın çevresini çevirecektir. Dikdörtgenin alanının en az $96$ metrekare olması isteniyor.

Dikdörtgenin bir kenar uzunluğu metre cinsinden bir tam sayı olduğuna göre bu kenar kaç farklı değer alabilir?

A) $1$
B) $2$
C) $3$
D) $4$
E) $5$

**Cevap:** E
**Çözüm:** Bir kenar $x$ ise öbürü $20 - x$. $x(20 - x) \geq 96$ ise $x^2 - 20x + 96 \leq 0$, $(x - 8)(x - 12) \leq 0$, yani $8 \leq x \leq 12$. Değerler $8, 9, 10, 11, 12$: $5$ tane. $4$, $12 - 8$ işlemiyle sayanın; $3$, uçları atanın cevabıdır.
