---
baslik: Dizi Çeşitleri ve İndirgeme Bağıntısı · Alıştırma
ders: ayt-matematik
soru: 12
guncelleme: 2026-12-12
---
# Alıştırma: Dizi Çeşitleri ve İndirgeme Bağıntısı

Sorular özgündür ve ÖSYM soru tarzında yazılmıştır. Derse bakmadan çöz.

## Isınma

### Soru 1 · Kolay
Genel terimi aşağıda verilen dizilerden hangisi sabit dizidir?

A) $a_n = \dfrac{n + 2}{n + 1}$
B) $a_n = \dfrac{2n + 6}{n + 3}$
C) $a_n = (-1)^n$
D) $a_n = \dfrac{n^2 + n}{n}$
E) $a_n = 5 - n$

**Cevap:** B
**Çözüm:** $2n + 6 = 2(n + 3)$ olduğundan her $n$ için $a_n = 2$. A'da $a_1 = \frac{3}{2}$, $a_2 = \frac{4}{3}$; C'de terimler $-1$ ve $1$ arasında değişir; D sadeleşince $n + 1$ olur; E her adımda $1$ azalır.

### Soru 2 · Kolay
$a_1 = 4$ ve $a_{n+1} = a_n + 3$ olduğuna göre $a_4$ kaçtır?

A) 7
B) 10
C) 12
D) 13
E) 16

**Cevap:** D
**Çözüm:** $a_2 = 7$, $a_3 = 10$, $a_4 = 13$. $10$ üçüncü terimdir; $16$ bir adım fazla gitmektir; $12$, $a_4$'ü $4 \cdot 3$ sanmaktır.

### Soru 3 · Kolay
$A = \{1, 2, 3, \dots, 8\}$ olmak üzere $A \to \mathbb{R}$, $a_n = 3n - 2$ sonlu dizisinin son terimi kaçtır?

A) 19
B) 21
C) 22
D) 24
E) 25

**Cevap:** C
**Çözüm:** Dizinin 8 terimi var; son terim $a_8 = 3 \cdot 8 - 2 = 22$. $19 = a_7$; $24$, $-2$'yi unutmaktır; $25 = a_9$ dizide yoktur.

## Orta

### Soru 4 · Orta
$a_n = \dfrac{(k + 2)n - 6}{4n - 3}$ dizisi sabit dizi olduğuna göre $k$ kaçtır?

A) 2
B) 3
C) 4
D) 5
E) 6

**Cevap:** E
**Çözüm:** $\frac{k + 2}{4} = \frac{-6}{-3} = 2$ ise $k + 2 = 8$, $k = 6$. Kontrol: $\frac{8n - 6}{4n - 3} = 2$. $2$, dizinin değeridir, $k$ değil; çapraz oran kuran $\frac{k + 2}{-3} = \frac{-6}{4}$ ile $k = 2{,}5$ gibi seçeneklerde olmayan bir sayı bulur.

### Soru 5 · Orta
$a_n = (2a - 1)n + 7$ ve $b_n = 9n + b + 2$ dizileri eşit olduğuna göre $a + b$ toplamı kaçtır?

A) 10
B) 11
C) 12
D) 13
E) 14

**Cevap:** A
**Çözüm:** $n$'nin katsayıları: $2a - 1 = 9$, $a = 5$. Sabit terimler: $7 = b + 2$, $b = 5$. Toplam $10$. $b + 2 = 7$ yerine $b = 7 + 2 = 9$ yazan 14 bulur.

### Soru 6 · Orta
$a_1 = 1$ ve her $n$ pozitif tam sayısı için $a_{n+1} = 2a_n + n$ olduğuna göre $a_5$ kaçtır?

A) 26
B) 38
C) 40
D) 42
E) 45

**Cevap:** D
**Çözüm:** $a_2 = 2 \cdot 1 + 1 = 3$, $a_3 = 2 \cdot 3 + 2 = 8$, $a_4 = 2 \cdot 8 + 3 = 19$, $a_5 = 2 \cdot 19 + 4 = 42$. Son adımda $+n$'yi unutan $38$ bulur. Her adımda eklenen sayı, sağdaki $a_n$'nin indisidir: $a_5$ için $n = 4$.

### Soru 7 · Orta
$(a_n)$ dizisinde her $n$ pozitif tam sayısı için $a_{n+1} = 3a_n - 2$ ve $a_4 = 28$ olduğuna göre $a_1$ kaçtır?

A) 1
B) 2
C) 4
D) 10
E) 82

**Cevap:** B
**Çözüm:** Geri git: $a_n = \frac{a_{n+1} + 2}{3}$. $a_3 = \frac{30}{3} = 10$, $a_2 = \frac{12}{3} = 4$, $a_1 = \frac{6}{3} = 2$. Kontrol: $2 \to 4 \to 10 \to 28$. $82 = 3 \cdot 28 - 2$ ileri gitmektir; $10$ ve $4$ ara terimlerdir.

## ÖSYM tarzı

### Soru 8 · ÖSYM tarzı
Bir market görevlisi konserve kutularını üst üste dizerek üçgen biçiminde bir yığın yapıyor: en üst sırada 1 kutu var ve her sırada bir üsttekinden 1 kutu fazla bulunuyor. Görevli, sıraları eksiksiz olacak biçimde mümkün olan en çok sırayı diziyor.

Görevlinin elinde 60 kutu olduğuna göre yığına konmayan kaç kutu kalır?

A) 5
B) 6
C) 10
D) 11
E) 15

**Cevap:** A
**Çözüm:** $n$ sıralık yığında $T_n = \frac{n(n + 1)}{2}$ kutu var. $T_{10} = 55 \le 60 < 66 = T_{11}$; 10 sıra dizilir, $60 - 55 = 5$ kutu kalır. $6 = 66 - 60$ eksik kalan kutudur; $10$ sıra sayısıdır.

### Soru 9 · ÖSYM tarzı
Ardışık iki üçgensel sayının toplamı $144$'tür.

Buna göre bu iki sayıdan büyük olanı kaçtır?

A) 66
B) 72
C) 75
D) 78
E) 91

**Cevap:** D
**Çözüm:** $T_{n-1} + T_n = n^2 = 144$ ise $n = 12$. Büyük sayı $T_{12} = \frac{12 \cdot 13}{2} = 78$, küçüğü $T_{11} = 66$; $66 + 78 = 144$. $72$, toplamın yarısıdır; üçgensel sayı değildir.

### Soru 10 · ÖSYM tarzı
Bir sayı dizisinde üçüncü terimden başlayarak her terim, kendinden önceki iki terimin toplamına eşittir.

Bu dizinin 3. terimi $7$, 6. terimi $31$ olduğuna göre 7. terimi kaçtır?

A) 38
B) 41
C) 44
D) 47
E) 50

**Cevap:** E
**Çözüm:** $a_2 = x$ de. $a_4 = 7 + x$, $a_5 = a_4 + a_3 = 14 + x$, $a_6 = a_5 + a_4 = 21 + 2x = 31$ ise $x = 5$. Buradan $a_5 = 19$ ve $a_7 = a_6 + a_5 = 31 + 19 = 50$. $38 = 31 + 7$, $a_5$ yerine $a_3$'ü eklemektir.

### Soru 11 · ÖSYM tarzı
Bir laboratuvarda bir kültürdeki bakteri sayısı her saat boyunca iki katına çıkıyor; her saatin sonunda deney için kültürden 10 bin bakteri alınıyor. $a_n$, $n$. saatin başındaki bakteri sayısını (bin olarak) göstermek üzere

$$a_1 = 20, \qquad a_{n+1} = 2a_n - 10$$

dir. Bakteri sayısı ilk kez kaçıncı saatin başında 300 bini geçer?

A) 4
B) 5
C) 6
D) 7
E) 8

**Cevap:** C
**Çözüm:** $a_2 = 30$, $a_3 = 50$, $a_4 = 90$, $a_5 = 170$, $a_6 = 330$. İlk kez 6. saatin başında 300 bini geçer. Alınan 10 bini unutup yalnızca iki katına çıkaran $20, 40, 80, 160, 320$ ile 5 bulur; $a_5 = 170$ henüz 300'ün altındadır.

### Soru 12 · ÖSYM tarzı
Aşağıda diziler hakkında üç ifade verilmiştir.

I. $a_n = (-1)^{2n+1}$ bir sabit dizidir.

II. $a_n = \dfrac{n^2 - 1}{n + 1}$ ve $b_n = n - 1$ dizileri eşittir.

III. $c_n = \dfrac{n^2 - 4}{n - 2}$ ve $d_n = n + 2$ dizileri eşittir.

ifadelerinden hangileri doğrudur?

A) Yalnız I
B) Yalnız II
C) I ve II
D) I ve III
E) I, II ve III

**Cevap:** C
**Çözüm:** I: $2n + 1$ her zaman tek olduğundan $a_n = -1$; doğru. II: $n + 1$ hiçbir pozitif tam sayıda sıfır olmaz, $\frac{(n - 1)(n + 1)}{n + 1} = n - 1$; doğru. III: $c_n$, $n = 2$'de tanımsızdır; bir dizi bile değildir, $d_n$'ye eşit olamaz. Sadeleştirip III'ü de doğru sayan E'ye düşer.
