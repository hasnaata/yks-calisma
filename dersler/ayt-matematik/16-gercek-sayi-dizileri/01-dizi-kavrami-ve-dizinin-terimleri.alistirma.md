---
baslik: Dizi Kavramı ve Dizinin Terimleri · Alıştırma
ders: ayt-matematik
soru: 12
guncelleme: 2026-12-12
---
# Alıştırma: Dizi Kavramı ve Dizinin Terimleri

Sorular özgündür ve ÖSYM soru tarzında yazılmıştır. Derse bakmadan çöz.

## Isınma

### Soru 1 · Kolay
$a_n = n^2 - 3n$ dizisinin 5. terimi kaçtır?

A) 4
B) 8
C) 10
D) 15
E) 18

**Cevap:** C
**Çözüm:** $a_5 = 5^2 - 3 \cdot 5 = 25 - 15 = 10$. $4$ ve $18$ komşu terimlerdir ($a_4$ ve $a_6$); $15$ yalnızca $3n$ kısmıdır.

### Soru 2 · Kolay
$a_n = \dfrac{3n - 1}{n + 2}$ olduğuna göre $a_{n+1}$ aşağıdakilerden hangisidir?

A) $\dfrac{3n + 2}{n + 3}$
B) $\dfrac{3n}{n + 3}$
C) $\dfrac{3n - 1}{n + 3}$
D) $\dfrac{4n + 1}{n + 2}$
E) $\dfrac{3n + 2}{n + 2}$

**Cevap:** A
**Çözüm:** Her $n$ yerine $n + 1$ yazılır: $\dfrac{3(n + 1) - 1}{(n + 1) + 2} = \dfrac{3n + 2}{n + 3}$. D, $a_n + 1$'dir; B, pay $3(n + 1) - 1$ yerine $3n + 1 - 1$ yazıp parantezi dağıtmamaktır; C ve E, $n + 1$'i yalnızca bir yere yazmaktır.

### Soru 3 · Kolay
$(a_n) = (2^n - n)$ dizisinin ilk üç teriminin toplamı kaçtır?

A) 5
B) 6
C) 8
D) 11
E) 14

**Cevap:** C
**Çözüm:** $a_1 = 2 - 1 = 1$, $a_2 = 4 - 2 = 2$, $a_3 = 8 - 3 = 5$; toplam $8$. $14$, yalnızca $2^n$ terimlerini ($2 + 4 + 8$) toplamaktır; $5$ yalnızca 3. terimdir.

## Orta

### Soru 4 · Orta
Aşağıdakilerden hangisi bir dizinin genel terimidir?

A) $\dfrac{n + 1}{n - 3}$
B) $\sqrt{3 - n}$
C) $\log_2(n - 1)$
D) $\dfrac{2n}{n^2 + 4}$
E) $\dfrac{1}{n^2 - 5n + 6}$

**Cevap:** D
**Çözüm:** $n^2 + 4$ hiçbir zaman sıfır olmaz; D her pozitif tam sayıda tanımlıdır. A $n = 3$'te, E $n = 2$ ve $n = 3$'te (payda $(n - 2)(n - 3)$) tanımsızdır. B $n = 4$'ten başlayarak kök içi negatif olur; C $n = 1$'de $\log_2 0$ olur.

### Soru 5 · Orta
$a_n = \dfrac{4n + 18}{n + 2}$ dizisinin kaç terimi tam sayıdır?

A) 1
B) 2
C) 3
D) 4
E) 5

**Cevap:** B
**Çözüm:** $a_n = 4 + \dfrac{10}{n + 2}$. $n \ge 1$ olduğundan $n + 2 \ge 3$; $10$'un $3$'ten büyük ya da eşit bölenleri $5$ ve $10$: $n = 3$ ($a_3 = 6$) ve $n = 8$ ($a_8 = 5$). İki terim. $10$'un bütün pozitif bölenlerini ($1, 2, 5, 10$) sayan 4 bulur.

### Soru 6 · Orta
$a_n = n^2 - 10n + 16$ dizisinin kaç terimi negatiftir?

A) 2
B) 3
C) 4
D) 5
E) 6

**Cevap:** D
**Çözüm:** $a_n = (n - 2)(n - 8)$. Çarpım $2 < n < 8$ iken negatiftir: $n = 3, 4, 5, 6, 7$, beş terim. $a_2 = a_8 = 0$ negatif değildir; onları da sayan 7, aralığın uzunluğunu ($8 - 2$) alan 6 bulur.

### Soru 7 · Orta
$(a_n)$ dizisinde her $n$ pozitif tam sayısı için

$$a_{2n+1} = 4n^2 + 6n + 1$$

olduğuna göre $a_5$ kaçtır?

A) 19
B) 29
C) 41
D) 54
E) 131

**Cevap:** B
**Çözüm:** $a_5$ için $2n + 1 = 5$, yani $n = 2$ olmalı: $a_5 = 4 \cdot 4 + 6 \cdot 2 + 1 = 29$. Verilen ifadede doğrudan $n = 5$ yazan $a_{11} = 131$'i bulur; $2n + 1 = 5$ yerine $2n = 5$ alıp $n = \frac{5}{2}$ yazan ise $41$'i bulur.

## ÖSYM tarzı

### Soru 8 · ÖSYM tarzı
Bir bilgisayar oyununda $n$. seviyeyi tamamlayan oyuncu o seviyeden $a_n = n^2 + 2n$ puan alır.

Buna göre oyuncu hangi seviyeyi tamamladığında o seviyeden tam $120$ puan alır?

A) 6
B) 7
C) 8
D) 9
E) 10

**Cevap:** E
**Çözüm:** $n^2 + 2n = 120$ ise $n^2 + 2n - 120 = 0$, $(n - 10)(n + 12) = 0$. Seviye pozitif tam sayı olduğundan $n = 10$. Kontrol: $100 + 20 = 120$. $n = -12$ dizinin tanım kümesinde değildir.

### Soru 9 · ÖSYM tarzı
$(a_n)$ dizisinin $n$. terimi, $n$ sayısının $3$ ile bölümünden kalandır.

Buna göre $a_1 + a_2 + a_3 + \dots + a_{10}$ toplamı kaçtır?

A) 9
B) 10
C) 12
D) 15
E) 19

**Cevap:** B
**Çözüm:** Terimler $1, 2, 0, 1, 2, 0, 1, 2, 0, 1$. Her üçlünün toplamı $3$, üç tam üçlü $9$, artı $a_{10} = 1$: toplam $10$. $3$'e tam bölünenlerde kalanı $3$ alan $19$ bulur.

### Soru 10 · ÖSYM tarzı
Aşağıda $(a_n)$ dizisinin ilk altı teriminin grafiği verilmiştir.

![Koordinat düzleminde yatay eksen n, dikey eksen an. Altı nokta: (1, 3), (2, 0), (3, −1), (4, 0), (5, 3), (6, 8).](gorsel/ayt-matematik/16-01-soru10.svg "Her n için noktanın yüksekliği a_n'dir.")

Buna göre dizinin genel terimi aşağıdakilerden hangisi olabilir?

A) $a_n = n^2 - 5n + 6$
B) $a_n = n^2 - 6n + 9$
C) $a_n = n^2 - 7n + 12$
D) $a_n = 2n^2 - 12n + 16$
E) $a_n = n^2 - 6n + 8$

**Cevap:** E
**Çözüm:** Grafikten $a_1 = 3$, $a_2 = 0$, $a_3 = -1$, $a_4 = 0$, $a_5 = 3$, $a_6 = 8$. E: $1 - 6 + 8 = 3$, $4 - 12 + 8 = 0$, $9 - 18 + 8 = -1$, $0$, $3$, $8$; hepsi tutar. A ($a_1 = 2$), B ($a_1 = 4$), C ($a_1 = 6$) ve D ($a_1 = 6$) ilk noktada bozulur; D, $n = 2$ ve $n = 4$'te sıfır verdiği için çekicidir.

### Soru 11 · ÖSYM tarzı
$k$ bir tam sayı olmak üzere

$$a_n = \log(n - k)$$

ifadesi bir dizinin genel terimidir. Buna göre $k$'nin alabileceği en büyük değer kaçtır?

A) 0
B) 1
C) 2
D) 3
E) 4

**Cevap:** A
**Çözüm:** Her pozitif tam sayı $n$ için $n - k > 0$ olmalı. En zor koşul $n = 1$'dir: $1 - k > 0$, $k < 1$. En büyük tam sayı $0$. $k = 1$ alan $n = 1$'de $\log 0$ yazmış olur; logaritmanın içi sıfır olamaz.

### Soru 12 · ÖSYM tarzı
$(a_n)$ dizisi

$$a_n = \begin{cases} \dfrac{n}{2}, & n \text{ çift} \\[2mm] 3n + 1, & n \text{ tek} \end{cases}$$

biçiminde tanımlanıyor. $a_k = 10$ eşitliğini sağlayan $k$ değerlerinin toplamı kaçtır?

A) 3
B) 20
C) 21
D) 23
E) 26

**Cevap:** D
**Çözüm:** $k$ çiftse $\frac{k}{2} = 10$, $k = 20$ (çift, uygun). $k$ tekse $3k + 1 = 10$, $k = 3$ (tek, uygun). Toplam $23$. Yalnızca bir satırı çözen 3 ya da 20 bulur; bulunan $k$'nin o satırın tek–çift koşuluna uyduğunu da kontrol et.
