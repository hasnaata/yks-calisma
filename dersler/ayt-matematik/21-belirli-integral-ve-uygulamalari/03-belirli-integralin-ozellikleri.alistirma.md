---
baslik: Belirli İntegralin Özellikleri · Alıştırma
ders: ayt-matematik
soru: 12
guncelleme: 2026-12-12
---
# Alıştırma: Belirli İntegralin Özellikleri

Sorular özgündür ve ÖSYM soru tarzında yazılmıştır. Derse bakmadan çöz.

## Isınma

### Soru 1 · Kolay
$$\int_1^3 f(x)\,dx = 7$$

olduğuna göre $\displaystyle\int_3^1 2f(x)\,dx$ kaçtır?

A) $-14$
B) $-9$
C) $-7$
D) $7$
E) $14$

**Cevap:** A
**Çözüm:** Sabit dışarı çıkar, sınırların yer değiştirmesi işareti çevirir: $2\cdot(-7) = -14$. Yalnızca işareti çeviren $-7$, yalnızca $2$ ile çarpan $14$ bulur.

### Soru 2 · Kolay
$$\int_1^4 f(x)\,dx = 9 \quad\text{ve}\quad \int_6^4 f(x)\,dx = 3$$

olduğuna göre $\displaystyle\int_1^6 f(x)\,dx$ kaçtır?

A) $3$
B) $4$
C) $6$
D) $9$
E) $12$

**Cevap:** C
**Çözüm:** $\int_4^6 f(x)\,dx = -3$ olduğundan $\int_1^6 f(x)\,dx = \int_1^4 f(x)\,dx + \int_4^6 f(x)\,dx = 9 - 3 = 6$. İkinci integralin sınırlarının ters olduğunu görmeyen $9 + 3 = 12$ bulur.

### Soru 3 · Kolay
$$\int_0^3 f(x)\,dx = 5 \quad\text{ve}\quad \int_0^3 g(x)\,dx = 2$$

olduğuna göre $\displaystyle\int_0^3 \big(3f(x) - 2g(x) + 1\big)\,dx$ kaçtır?

A) $9$
B) $11$
C) $12$
D) $14$
E) $16$

**Cevap:** D
**Çözüm:** $3\cdot 5 - 2\cdot 2 + \int_0^3 1\,dx = 15 - 4 + 3 = 14$. Sabit terimi hiç hesaba katmayan $11$, sabit terimin katkısını $1$ sayan $12$ bulur.

## Orta

### Soru 4 · Orta
$$\int_{-2}^{3} f(x)\,dx = 10, \quad \int_1^3 f(x)\,dx = 4, \quad \int_{-2}^{0} f(x)\,dx = 3$$

olduğuna göre $\displaystyle\int_0^1 f(x)\,dx$ kaçtır?

A) $1$
B) $3$
C) $6$
D) $7$
E) $17$

**Cevap:** B
**Çözüm:** $[-2, 3]$ aralığı $0$ ve $1$ noktalarından üç parçaya bölünür: $3 + \int_0^1 f(x)\,dx + 4 = 10$, buradan $\int_0^1 f(x)\,dx = 3$. Yalnızca $4$'ü çıkaran $6$, yalnızca $3$'ü çıkaran $7$ bulur.

### Soru 5 · Orta
$$f(x) = \begin{cases} 2x + 2, & x < 1 \\ x^2 + 3, & x \ge 1 \end{cases}$$

olduğuna göre $\displaystyle\int_{-1}^{3} f(x)\,dx$ kaçtır?

A) $16$
B) $\frac{56}{3}$
C) $20$
D) $\frac{64}{3}$
E) $24$

**Cevap:** B
**Çözüm:** Kural $x = 1$'de değişir. $\int_{-1}^{1} (2x + 2)\,dx = \Big[x^2 + 2x\Big]_{-1}^{1} = 3 - (-1) = 4$ ve $\int_1^3 (x^2 + 3)\,dx = \Big[\frac{x^3}{3} + 3x\Big]_1^3 = 18 - \frac{10}{3} = \frac{44}{3}$. Toplam $4 + \frac{44}{3} = \frac{56}{3}$. Bütün aralıkta $2x + 2$ kullanan $16$, $x^2 + 3$ kullanan $\frac{64}{3}$ bulur.

### Soru 6 · Orta
$$\int_0^4 |x - 3|\,dx$$

integralinin değeri kaçtır?

A) $3$
B) $4$
C) $\frac{9}{2}$
D) $5$
E) $6$

**Cevap:** D
**Çözüm:** Kırılma noktası $x = 3$. $\int_0^3 (3 - x)\,dx = 9 - \frac{9}{2} = \frac{9}{2}$ ve $\int_3^4 (x - 3)\,dx = \frac{1}{2}$; toplam $5$. Mutlak değeri yok sayıp $\int_0^4 (x - 3)\,dx = -4$ hesaplayan ve sonucu pozitif yazan $4$, yalnızca ilk parçayı alan $\frac{9}{2}$ bulur.

### Soru 7 · Orta
$$\int_1^3 \big(f(x) + 2x\big)\,dx = 10$$

olduğuna göre $\displaystyle\int_3^1 f(x)\,dx$ kaçtır?

A) $-2$
B) $2$
C) $6$
D) $8$
E) $10$

**Cevap:** A
**Çözüm:** $\int_1^3 2x\,dx = 9 - 1 = 8$, bu yüzden $\int_1^3 f(x)\,dx = 10 - 8 = 2$. Sorulan integralin sınırları ters olduğundan cevap $-2$'dir. Sınırları gözden kaçıran $2$, $\int_1^3 2x\,dx$'i $2 \cdot 2 = 4$ sanıp sınırları da gözden kaçıran $6$ bulur.

## ÖSYM tarzı

### Soru 8 · ÖSYM tarzı
$a$ bir gerçek sayı olmak üzere

$$\int_0^2 f(x)\,dx = 3 \quad\text{ve}\quad \int_0^2 \big(2f(x) + ax\big)\,dx = 14$$

olduğuna göre $a$ kaçtır?

A) $2$
B) $3$
C) $4$
D) $\frac{11}{2}$
E) $8$

**Cevap:** C
**Çözüm:** $2\cdot 3 + a\int_0^2 x\,dx = 6 + a\cdot 2 = 14$, buradan $a = 4$. $2$ katsayısını unutup $3 + 2a = 14$ yazan $\frac{11}{2}$, $\int_0^2 x\,dx$'i $4$ alan $2$ bulur.

### Soru 9 · ÖSYM tarzı
$k$ bir gerçek sayı olmak üzere

$$f(x) = \begin{cases} k, & x < 2 \\ x, & x \ge 2 \end{cases}$$

fonksiyonu için $\displaystyle\int_0^4 f(x)\,dx = 14$'tür.

Buna göre $k$ kaçtır?

A) $1$
B) $2$
C) $3$
D) $4$
E) $6$

**Cevap:** D
**Çözüm:** $\int_0^2 k\,dx = 2k$ ve $\int_2^4 x\,dx = \frac{16}{2} - \frac{4}{2} = 6$. $2k + 6 = 14$ ise $k = 4$. Sabit parçayı bütün aralığa yayıp $4k + 6 = 14$ yazan $2$; ikinci parçada $F(2)$'yi çıkarmayan $2k + 8 = 14$ ile $3$ bulur.

### Soru 10 · ÖSYM tarzı
Bir havuzu dolduran pompa, çalışmaya başladıktan sonraki ilk 4 dakikada debisini artırmakta, sonra sabit debiyle çalışmaktadır. Pompanın $t$. dakikadaki debisi

$$v(t) = \begin{cases} 3t, & 0 \le t < 4 \\ 12, & t \ge 4 \end{cases} \quad (\text{L/dk})$$

kuralıyla veriliyor.

Buna göre ilk 10 dakikada havuza kaç litre su dolar?

A) $72$
B) $84$
C) $96$
D) $120$
E) $150$

**Cevap:** C
**Çözüm:** Dolan su debinin integralidir; kural $t = 4$'te değişir: $\int_0^4 3t\,dt = 24$ ve $\int_4^{10} 12\,dt = 12 \cdot 6 = 72$. Toplam $96$ litre. Baştan sona $12$ L/dk sayan $120$, baştan sona $3t$ kullanan $150$, ilk parçayı unutan $72$ bulur.

### Soru 11 · ÖSYM tarzı
Gerçek sayılar kümesinde $\oplus$ işlemi

$$a \oplus b = \int_a^b (2x + 1)\,dx$$

biçiminde tanımlanıyor.

Buna göre $(1 \oplus 3) - (4 \oplus 3)$ işleminin sonucu kaçtır?

A) $2$
B) $8$
C) $10$
D) $12$
E) $18$

**Cevap:** E
**Çözüm:** $-(4 \oplus 3) = 3 \oplus 4$ olduğundan ifade $\int_1^3 + \int_3^4 = \int_1^4 (2x + 1)\,dx = \Big[x^2 + x\Big]_1^4 = 20 - 2 = 18$ olur. Ayrı ayrı: $1 \oplus 3 = 10$, $4 \oplus 3 = 12 - 20 = -8$. $4 \oplus 3$'ü $8$ sanan $10 - 8 = 2$ bulur.

### Soru 12 · ÖSYM tarzı
$[0, 4]$ aralığında tanımlı $f$ fonksiyonu, her $x$ için $x$ ile $4 - x$ sayılarından **büyük olanı** veriyor.

Buna göre $\displaystyle\int_0^4 f(x)\,dx$ kaçtır?

A) $4$
B) $6$
C) $8$
D) $10$
E) $12$

**Cevap:** E
**Çözüm:** $x < 2$ iken $4 - x > x$, $x \ge 2$ iken $x \ge 4 - x$. Yani $f(x) = 4 - x$ ($x < 2$), $f(x) = x$ ($x \ge 2$). $\int_0^2 (4 - x)\,dx = 8 - 2 = 6$ ve $\int_2^4 x\,dx = 8 - 2 = 6$; toplam $12$. Küçük olanı alan $4$, tek kuralla ($x$ ya da $4 - x$) bütün aralıkta integral alan $8$ bulur.
