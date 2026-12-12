---
baslik: Periyot ve Periyodik Fonksiyon · Alıştırma
ders: ayt-matematik
soru: 12
guncelleme: 2026-12-12
---
# Alıştırma: Periyot ve Periyodik Fonksiyon

Sorular özgündür ve ÖSYM soru tarzında yazılmıştır. Derse bakmadan çöz.

## Isınma

### Soru 1 · Kolay
$f(x) = \sin\frac{x}{3}$ fonksiyonunun esas periyodu kaçtır?

A) $\frac{\pi}{3}$
B) $\frac{2\pi}{3}$
C) $3\pi$
D) $6\pi$
E) $9\pi$

**Cevap:** D
**Çözüm:** $x$'in katsayısı $\frac{1}{3}$: $T = \frac{2\pi}{1/3} = 6\pi$. $\frac{2\pi}{3}$, katsayıya bölmek yerine $3$'e bölmektir; $3\pi$, sinüse tanjantın payını ($\pi$) yazmaktır.

### Soru 2 · Kolay
$f(x) = \tan(5x + 2)$ fonksiyonunun esas periyodu kaçtır?

A) $\frac{\pi}{10}$
B) $\frac{\pi}{5}$
C) $\frac{2\pi}{5}$
D) $\pi$
E) $5\pi$

**Cevap:** B
**Çözüm:** Tanjantta $T = \frac{\pi}{\lvert a\rvert} = \frac{\pi}{5}$; $+2$ periyodu değiştirmez. $\frac{2\pi}{5}$, tanjanta sinüsün payını yazmaktır; $5\pi$, katsayıyla çarpmaktır.

### Soru 3 · Kolay
Periyodu $6$ olan $f$ fonksiyonu için $f(1) = 3$ ve $f(4) = -2$'dir.

Buna göre $f(40) - f(-5)$ kaçtır?

A) $-5$
B) $-1$
C) $0$
D) $1$
E) $5$

**Cevap:** A
**Çözüm:** $40 = 4 + 6 \cdot 6$, $f(40) = f(4) = -2$. $-5 + 6 = 1$, $f(-5) = f(1) = 3$. Fark $-2 - 3 = -5$. $5$, farkı ters sırayla almaktır; $1$, iki değeri toplamaktır.

## Orta

### Soru 4 · Orta
$f(x) = \sin^2 6x$ fonksiyonunun esas periyodu kaçtır?

A) $\frac{\pi}{12}$
B) $\frac{\pi}{6}$
C) $\frac{\pi}{3}$
D) $\pi$
E) $2\pi$

**Cevap:** B
**Çözüm:** $\sin 6x$'in periyodu $\frac{2\pi}{6} = \frac{\pi}{3}$'tür. Kuvvet çift olduğu için periyot yarıya iner: $\frac{\pi}{6}$. Kontrol: $\sin(6x + \pi) = -\sin 6x$, karesi değişmez. $\frac{\pi}{3}$, kuvveti görmemektir; $\frac{\pi}{12}$, iki kez yarıya bölmektir.

### Soru 5 · Orta
$k > 1$ olmak üzere $f(x) = 2\cos\big((k - 1)x\big) + 5$ fonksiyonunun esas periyodu $\frac{\pi}{2}$'dir.

Buna göre $k$ kaçtır?

A) $3$
B) $4$
C) $5$
D) $6$
E) $9$

**Cevap:** C
**Çözüm:** $\frac{2\pi}{k - 1} = \frac{\pi}{2}$ ise $k - 1 = 4$, $k = 5$. $4$, katsayıyı $k$ sanmaktır; $3$, kosinüs için $\frac{\pi}{k - 1}$ yazmaktır.

### Soru 6 · Orta
$f(x) = \cos 4x + \sin 3x$ fonksiyonunun esas periyodu kaçtır?

A) $\frac{\pi}{2}$
B) $\frac{2\pi}{3}$
C) $\frac{7\pi}{6}$
D) $2\pi$
E) $4\pi$

**Cevap:** D
**Çözüm:** Periyotlar $\frac{2\pi}{4} = \frac{\pi}{2}$ ve $\frac{2\pi}{3}$; $\frac{\pi}{6}$ cinsinden $3$ ve $4$ kat. $\text{EKOK}(3, 4) = 12$, $T = 12 \cdot \frac{\pi}{6} = 2\pi$. $\frac{7\pi}{6}$, periyotları toplamaktır; $\frac{\pi}{2}$ ve $\frac{2\pi}{3}$ yalnızca birer terimin periyodudur.

### Soru 7 · Orta
Gerçel sayılarda tanımlı, periyodik $f$ fonksiyonunun grafiğinin bir bölümü aşağıda verilmiştir. Grafik bu biçimle sağa ve sola devam etmektedir.

![Koordinat düzleminde zikzak kırık çizgi: (−2, 1), (−1, −1), (0, 1), (1, 3), (2, 1), (3, −1), (4, 1), (5, 3), (6, 1) noktalarını sırayla birleştiriyor.](gorsel/ayt-matematik/10-09-soru7.svg "Grafiğin kendini kaç birimde bir tekrar ettiğine bak.")

Buna göre $f(17) + f(-5)$ toplamı kaçtır?

A) $-2$
B) $0$
C) $1$
D) $2$
E) $6$

**Cevap:** D
**Çözüm:** Grafik her $4$ birimde tekrar ediyor ($f(1) = f(5) = 3$), $T = 4$. $f(17) = f(1) = 3$; $f(-5) = f(-5 + 8) = f(3) = -1$. Toplam $3 + (-1) = 2$. Periyodu $2$ sanan $f(-5) = f(1) = 3$ alır ve $6$ bulur.

## ÖSYM tarzı

### Soru 8 · ÖSYM tarzı
Bir dönme dolapta bir kabinin yerden yüksekliği, harekete başladıktan $t$ dakika sonra

$$h(t) = 20 - 18\cos\frac{\pi t}{15}$$

metredir. Kabin $t = 0$ anında en alçak noktadadır.

Buna göre kabin, harekete başladıktan sonraki ilk $60$ dakikada en yüksek noktadan kaç kez geçer?

A) $1$
B) $2$
C) $3$
D) $4$
E) $6$

**Cevap:** B
**Çözüm:** Periyot $\frac{2\pi}{\pi/15} = 30$ dakika: her $30$ dakikada bir tur. $h$, $\cos\frac{\pi t}{15} = -1$ iken en büyüktür ($38$ m): $\frac{\pi t}{15} = \pi$, $3\pi$, yani $t = 15$ ve $t = 45$. Sonraki $t = 75$, $60$'ı geçer; 2 kez. Periyodu $15$ sanan $4$ bulur.

### Soru 9 · ÖSYM tarzı
Gerçel sayılarda tanımlı bir $f$ fonksiyonu her $x$ için

$$f(x + 3) = -f(x)$$

eşitliğini sağlamaktadır. $f(2) = 5$ olduğuna göre $f(17) - f(2)$ kaçtır?

A) $-10$
B) $-5$
C) $0$
D) $5$
E) $10$

**Cevap:** A
**Çözüm:** $x$'e $3$ eklemek işareti değiştirir; $6$ eklemek iki kez değiştirir, değeri korur: $f(x + 6) = f(x)$. $17 = 2 + 5 \cdot 3$: beş kez işaret değişir, $f(17) = -5$. $f(17) - f(2) = -5 - 5 = -10$. Periyodu $3$ sanan $0$, yalnızca $f(17)$'yi yazan $-5$ bulur.

### Soru 10 · ÖSYM tarzı
Bir ses deneyinde iki sinyal, $t$ saniye olmak üzere

$$s_1(t) = \sin\frac{\pi t}{4}, \qquad s_2(t) = \cos\frac{\pi t}{6}$$

fonksiyonlarıyla veriliyor. Hoparlörden iki sinyalin toplamı $s(t) = s_1(t) + s_2(t)$ duyuluyor.

Buna göre $s(t)$ sinyali kendini en az kaç saniyede bir tekrar eder?

A) $12$
B) $20$
C) $24$
D) $48$
E) $96$

**Cevap:** C
**Çözüm:** $s_1$'in periyodu $\frac{2\pi}{\pi/4} = 8$, $s_2$'ninki $\frac{2\pi}{\pi/6} = 12$ saniye. Toplamın periyodu $\text{EKOK}(8, 12) = 24$ saniye. $20$, periyotları toplamaktır; $96$, çarpmaktır; $12$ yalnızca $s_2$'nin periyodudur.

### Soru 11 · ÖSYM tarzı
Aşağıdaki fonksiyonlardan hangilerinin esas periyodu $\pi$'dir?

I. $f(x) = \sin^2 x$

II. $g(x) = \lvert\cos x\rvert$

III. $h(x) = 2 + \tan(x + 1)$

A) Yalnız I
B) Yalnız III
C) I ve II
D) II ve III
E) I, II ve III

**Cevap:** E
**Çözüm:** I: çift kuvvet, $\frac{2\pi}{2} = \pi$. II: mutlak değer eksi işareti yok eder, periyot $\pi$. III: tanjantın periyodu $\pi$; $+1$ ve $+2$ değiştirmez. Üçü de $\pi$. I ve II'ye $2\pi$ diyen kuvveti ve mutlak değeri görmemiş olur.

### Soru 12 · ÖSYM tarzı
Periyodu $3$ olan $f$ fonksiyonu, $0 \le x < 3$ için $f(x) = 2x - 1$ biçiminde tanımlıdır.

$f(a) = 3$ eşitliğini sağlayan ve $20$'den küçük olan en büyük $a$ sayısı kaçtır?

A) $11$
B) $14$
C) $15$
D) $16$
E) $17$

**Cevap:** E
**Çözüm:** $[0, 3)$ aralığında $2x - 1 = 3$ ise $x = 2$. Değer her $3$ birimde tekrar eder: $a = 2, 5, 8, 11, 14, 17, 20, \ldots$; $20$'den küçük en büyüğü $17$'dir. $16$, denklemi $x = 1$ diye çözüp $1 + 15$ almaktır; $15$, periyodun katını cevap sanmaktır.
