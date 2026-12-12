---
baslik: Limit Özellikleri ve Uygulamaları · Alıştırma
ders: ayt-matematik
soru: 12
guncelleme: 2026-12-12
---
# Alıştırma: Limit Özellikleri ve Uygulamaları

Sorular özgündür ve ÖSYM soru tarzında yazılmıştır. Derse bakmadan çöz.

## Isınma

### Soru 1 · Kolay
$$\lim_{x \to -1} (2x^3 - x^2 + 5x + 4)$$

limitinin değeri kaçtır?

A) $-6$
B) $-4$
C) $-2$
D) $0$
E) $2$

**Cevap:** B
**Çözüm:** Polinomda limit, yerine koyarak bulunur: $2(-1)^3 - (-1)^2 + 5(-1) + 4 = -2 - 1 - 5 + 4 = -4$. $(-1)^2$'yi $-1$ alıp önündeki eksiyle $+1$ yapan $-2$ bulur.

### Soru 2 · Kolay
$$\lim_{x \to \pi} \left(2\cos x + \sin\frac{x}{2}\right)$$

limitinin değeri kaçtır?

A) $-1$
B) $0$
C) $1$
D) $2$
E) $3$

**Cevap:** A
**Çözüm:** $\cos\pi = -1$ ve $x \to \pi$ iken $\frac{x}{2} \to \frac{\pi}{2}$, $\sin\frac{\pi}{2} = 1$. Sonuç $2 \cdot (-1) + 1 = -1$. $\cos\pi$'yi $1$ alan $3$ bulur.

### Soru 3 · Kolay
$$\lim_{x \to 4} \left[\log_2 (x + 4) + 3^{x - 3}\right]$$

limitinin değeri kaçtır?

A) $2$
B) $3$
C) $4$
D) $5$
E) $6$

**Cevap:** E
**Çözüm:** $x + 4 \to 8 > 0$, $\log_2 8 = 3$. Üs $x - 3 \to 1$, $3^1 = 3$. Toplam $3 + 3 = 6$. Yalnızca bir terimi hesaplayan $3$ bulur.

## Orta

### Soru 4 · Orta
$\lim\limits_{x \to 2} f(x) = 4$ ve $\lim\limits_{x \to 2} g(x) = -1$ olduğuna göre

$$\lim_{x \to 2} \frac{[f(x)]^2 - 3g(x)}{f(x) + 2g(x)}$$

limitinin değeri kaçtır?

A) $\frac{13}{2}$
B) $\frac{15}{2}$
C) $\frac{19}{2}$
D) $13$
E) $19$

**Cevap:** C
**Çözüm:** Paydanın limiti $4 + 2(-1) = 2 \neq 0$, bölüm özelliği kullanılabilir. Pay $16 - 3(-1) = 19$, sonuç $\frac{19}{2}$. $-3 \cdot (-1)$'i $-3$ alan $\frac{13}{2}$, paydayı unutan $19$ bulur.

### Soru 5 · Orta
$$f(x) = \begin{cases} x^2 - 2x, & x < 3 \\ 7, & x = 3 \\ 2x + 1, & x > 3 \end{cases}$$

fonksiyonu için

$$\lim_{x \to 1} f(x) + \lim_{x \to 4} f(x) + \lim_{x \to 3^-} f(x)$$

toplamı kaçtır?

A) $7$
B) $9$
C) $10$
D) $11$
E) $15$

**Cevap:** D
**Çözüm:** $1 < 3$: ilk parça, $1 - 2 = -1$. $4 > 3$: son parça, $9$. $x \to 3^-$: ilk parça, $9 - 6 = 3$. Toplam $-1 + 9 + 3 = 11$. $x = 4$'te ilk parçayı kullanan $10$, soldan limit yerine $f(3) = 7$ yazan $15$ bulur.

### Soru 6 · Orta
$$f(x) = \begin{cases} 3x + a, & x < 1 \\ 2ax - 5, & x \ge 1 \end{cases}$$

fonksiyonunun $x = 1$ noktasında limiti olduğuna göre $a$ kaçtır?

A) $8$
B) $9$
C) $10$
D) $11$
E) $13$

**Cevap:** A
**Çözüm:** Soldan limit $3 + a$, sağdan limit $2a - 5$. Limit var olduğundan $3 + a = 2a - 5$, $a = 8$. Kontrol: iki taraf da $11$'e eşit. $11$, $a$ değil limitin değeridir.

### Soru 7 · Orta
$$f(x) = \frac{x^2 + 4x + 3}{|x + 1|}$$

olduğuna göre $\lim\limits_{x \to (-1)^+} f(x) - \lim\limits_{x \to (-1)^-} f(x)$ farkı kaçtır?

A) $-4$
B) $-2$
C) $0$
D) $2$
E) $4$

**Cevap:** E
**Çözüm:** Pay $(x + 1)(x + 3)$. $x > -1$ iken $|x + 1| = x + 1$ ve $f(x) = x + 3$, sağdan limit $2$. $x < -1$ iken $|x + 1| = -(x + 1)$ ve $f(x) = -(x + 3)$, soldan limit $-2$. Fark $2 - (-2) = 4$. Mutlak değeri iki tarafta da $x + 1$ alan $0$, farkı ters alan $-4$ bulur.

## ÖSYM tarzı

### Soru 8 · ÖSYM tarzı
Bir belediye aylık su faturasını şöyle hesaplıyor: tüketim $x$ m³ olmak üzere $x \le 10$ ise fatura $12x$ TL, $x > 10$ ise $15x - 20$ TL'dir. Fatura tutarı $f(x)$ ile gösteriliyor.

Buna göre $\lim\limits_{x \to 10^+} f(x) - \lim\limits_{x \to 10^-} f(x)$ farkı kaç TL'dir?

A) $0$
B) $10$
C) $20$
D) $30$
E) $40$

**Cevap:** B
**Çözüm:** Soldan ($x \le 10$ kuralı): $12 \cdot 10 = 120$. Sağdan ($x > 10$ kuralı): $15 \cdot 10 - 20 = 130$. Fark $10$ TL; tüketim $10$ m³'ü az da olsa aşınca fatura birden $10$ TL artar. $-20$'yi unutan $30$ bulur.

### Soru 9 · ÖSYM tarzı
$$f(x) = \begin{cases} x + 4, & x < -1 \\ x^2, & -1 \le x \le 2 \\ 6 - x, & x > 2 \end{cases}$$

fonksiyonu veriliyor. Buna göre

I. $\lim\limits_{x \to -1} f(x)$ yoktur.

II. $\lim\limits_{x \to 2} f(x) = 4$

III. $\lim\limits_{x \to 3} f(x) = 9$

ifadelerinden hangileri doğrudur?

A) Yalnız I
B) Yalnız II
C) I ve II
D) I ve III
E) II ve III

**Cevap:** C
**Çözüm:** $x = -1$'de soldan $-1 + 4 = 3$, sağdan $(-1)^2 = 1$: limit yok, I doğru. $x = 2$'de soldan $2^2 = 4$, sağdan $6 - 2 = 4$: limit $4$, II doğru. $3 > 2$ olduğu için $3$ son parçadadır: limit $6 - 3 = 3$; $9$, yanlış parçayı ($x^2$) kullanmaktır. III yanlış.

### Soru 10 · ÖSYM tarzı
$$f(x) = \begin{cases} x^2 + bx, & x < 2 \\ 5, & x = 2 \\ 3x + b, & x > 2 \end{cases}$$

fonksiyonunun $x = 2$ noktasında limiti vardır. Buna göre $\lim\limits_{x \to 2} f(x) - f(2)$ farkı kaçtır?

A) $-3$
B) $0$
C) $1$
D) $3$
E) $8$

**Cevap:** D
**Çözüm:** Soldan $4 + 2b$, sağdan $6 + b$. Eşitlikten $b = 2$, limit $4 + 4 = 8$. $f(2) = 5$ ayrı satırdır; fark $8 - 5 = 3$. Limiti $f(2)$'ye eşit sanan $0$, yalnızca limiti yazan $8$ bulur.

### Soru 11 · ÖSYM tarzı
$\lim\limits_{x \to 0} f(x) = 2$ olduğuna göre

$$\lim_{x \to 0} \left[3^{f(x)} + \log_2 \big(f(x) + 6\big)\right]$$

limitinin değeri kaçtır?

A) $10$
B) $12$
C) $13$
D) $14$
E) $15$

**Cevap:** B
**Çözüm:** Üstel ve logaritmik ifadede limit içeri girer: $3^2 = 9$ ve $\log_2(2 + 6) = \log_2 8 = 3$. Toplam $9 + 3 = 12$. $\log_2 8$ yerine $8 \div 2 = 4$ yazan $13$ bulur.

### Soru 12 · ÖSYM tarzı
Bir kargo firması paket ücretini paketin kütlesine ($m$ kg) göre şöyle belirliyor:

- $0 < m \le 2$ ise $40$ TL,
- $2 < m \le 5$ ise $40 + 8(m - 2)$ TL,
- $m > 5$ ise $70 + 5(m - 5)$ TL.

Ücret $f(m)$ ile gösterildiğine göre $\lim\limits_{m \to 2} f(m) + \lim\limits_{m \to 5^-} f(m)$ toplamı kaç TL'dir?

A) $104$
B) $110$
C) $112$
D) $120$
E) $134$

**Cevap:** A
**Çözüm:** $m = 2$'de soldan $40$, sağdan $40 + 8 \cdot 0 = 40$: limit $40$. $m \to 5^-$ için ikinci kural: $40 + 8 \cdot 3 = 64$. Toplam $104$. $m = 5$'te sağdaki kuralı ($70$) kullanan $110$ bulur.
