---
baslik: Riemann Toplamı · Alıştırma
ders: ayt-matematik
soru: 12
guncelleme: 2026-12-12
---
# Alıştırma: Riemann Toplamı

Sorular özgündür ve ÖSYM soru tarzında yazılmıştır. Derse bakmadan çöz.

## Isınma

### Soru 1 · Kolay
$[-1, 5]$ aralığı 4 eşit alt aralığa bölünerek $P = \{x_0, x_1, x_2, x_3, x_4\}$ bölüntüsü oluşturuluyor.

Buna göre $x_2$ kaçtır?

A) $0{,}5$
B) $1$
C) $1{,}5$
D) $2$
E) $3{,}5$

**Cevap:** D
**Çözüm:** $\Delta x = \frac{5 - (-1)}{4} = 1{,}5$. Noktalar $x_0 = -1$, $x_1 = 0{,}5$, $x_2 = 2$. $0{,}5$ değeri $x_1$, $1{,}5$ ise $\Delta x$'in kendisidir; $3{,}5$ değeri $x_3$'tür.

### Soru 2 · Kolay
$f(x) = 2x + 1$ fonksiyonu için $[1, 5]$ aralığı 4 eşit alt aralığa bölünüyor. Her alt aralığın **sağ uç noktası** kullanılarak hesaplanan Riemann toplamı kaçtır?

A) $24$
B) $28$
C) $32$
D) $36$
E) $40$

**Cevap:** C
**Çözüm:** $\Delta x = 1$, sağ uçlar $2, 3, 4, 5$: $f(2) + f(3) + f(4) + f(5) = 5 + 7 + 9 + 11 = 32$. Sol uçları ($1, 2, 3, 4$) alan $24$, gerçek alanı (yamuk) bulan $28$ işaretler.

### Soru 3 · Kolay
$f(x) = \dfrac{12}{x}$ fonksiyonu için $[1, 4]$ aralığı 3 eşit alt aralığa bölünüyor.

Buna göre $f$'nin bu bölüntüye göre **alt toplamı** kaçtır?

A) $13$
B) $15$
C) $18$
D) $22$
E) $25$

**Cevap:** A
**Çözüm:** $x > 0$ için $f$ azalandır; her alt aralıkta en küçük değer sağ uçtadır. $\Delta x = 1$: $f(2) + f(3) + f(4) = 6 + 4 + 3 = 13$. Sol uçları alan $12 + 6 + 4 = 22$ bulur; bu üst toplamdır.

## Orta

### Soru 4 · Orta
$f(x) = 16 - x^2$ fonksiyonu için $[-2, 4]$ aralığı 3 eşit alt aralığa bölünüyor.

Buna göre $f$'nin bu bölüntüye göre alt toplamı kaçtır?

A) $24$
B) $48$
C) $56$
D) $80$
E) $88$

**Cevap:** B
**Çözüm:** $\Delta x = 2$; alt aralıklar $[-2, 0]$, $[0, 2]$, $[2, 4]$. $f$, $x = 0$'a kadar artar, sonra azalır; en küçük değerler $f(-2) = 12$, $f(2) = 12$, $f(4) = 0$. Alt toplam $2 \cdot (12 + 12 + 0) = 48$. Hep sağ ucu alan $56$, hep sol ucu alan $80$ bulur; $88$ üst toplamdır, $\Delta x$ ile çarpmayı unutan $24$ bulur.

### Soru 5 · Orta
$f$, $[1, 9]$ aralığında artan bir fonksiyon, $f(1) = 3$ ve $f(9) = 19$'dur. $[1, 9]$ aralığı 4 eşit alt aralığa bölünüyor.

Buna göre $f$'nin bu bölüntüye göre üst toplamı ile alt toplamı arasındaki fark kaçtır?

A) $2$
B) $4$
C) $8$
D) $16$
E) $32$

**Cevap:** E
**Çözüm:** Artan fonksiyonda üst toplam sağ uçları, alt toplam sol uçları kullanır; ortadaki değerler sadeleşir. Fark $= \Delta x \cdot (f(9) - f(1)) = 2 \cdot 16 = 32$. $\Delta x = 2$ ile çarpmayı unutan $16$ bulur.

### Soru 6 · Orta
$f(x) = x^2$ fonksiyonu için $[0, 4]$ aralığı 2 eşit alt aralığa bölünüyor. Her alt aralığın **orta noktası** kullanılarak hesaplanan Riemann toplamı kaçtır?

A) $8$
B) $16$
C) $20$
D) $32$
E) $40$

**Cevap:** C
**Çözüm:** $\Delta x = 2$, orta noktalar $1$ ve $3$: $2 \cdot (1 + 9) = 20$. Sol uçlar ($0$, $2$) $8$, sağ uçlar ($2$, $4$) $40$ verir; $\Delta x$ ile çarpmayan $10$ bulurdu.

### Soru 7 · Orta
$$\lim_{n\to\infty} \sum_{k=1}^{n} \frac{1}{n}\left(1 + \frac{k}{n}\right)^2$$

limiti aşağıdaki integrallerden hangisine eşittir?

A) $\displaystyle\int_0^1 x^2\,dx$
B) $\displaystyle\int_1^2 x^2\,dx$
C) $\displaystyle\int_0^2 x^2\,dx$
D) $\displaystyle\int_1^2 (1 + x)^2\,dx$
E) $\displaystyle\int_1^3 x^2\,dx$

**Cevap:** B
**Çözüm:** $\Delta x = \frac{1}{n}$, yani $b - a = 1$. $c_k = 1 + k \cdot \frac{1}{n}$, yani $a = 1$, $b = 2$; yükseklik $c_k^2$, yani $f(x) = x^2$. D, $c_k$'nin içindeki $1$'i hem fonksiyona hem sınıra katar; A, alt sınırı $0$ sanır.

## ÖSYM tarzı

### Soru 8 · ÖSYM tarzı
Hızı sürekli artan bir aracın hızı 10 saniyede bir ölçülerek aşağıdaki tabloya yazılmıştır.

| Zaman (s) | $0$ | $10$ | $20$ | $30$ | $40$ |
|---|---|---|---|---|---|
| Hız (m/s) | $4$ | $8$ | $12$ | $14$ | $15$ |

Buna göre aracın ilk 40 saniyede aldığı yol aşağıdakilerden hangisi **olabilir**?

A) $430$
B) $495$
C) $510$
D) $530$
E) $550$

**Cevap:** A
**Çözüm:** Hız artan olduğundan her aralıkta en küçük hız sol uçta, en büyük hız sağ uçtadır. Alt toplam $10 \cdot (4 + 8 + 12 + 14) = 380$, üst toplam $10 \cdot (8 + 12 + 14 + 15) = 490$ metre. Yol $380$ ile $490$ arasındadır; seçeneklerden yalnızca $430$ bu aralıktadır. Beş ölçümün hepsini toplayan $10 \cdot 53 = 530$ bulur.

### Soru 9 · ÖSYM tarzı
Aşağıda $[0, 6]$ aralığında tanımlı $y = f(x)$ fonksiyonunun grafiği verilmiştir. Grafik doğru parçalarından oluşmaktadır.

![Koordinat düzleminde doğru parçalarından oluşan grafik: (0, 1) noktasından (2, 5) noktasına çıkıyor, (4, 3) noktasına iniyor, sonra (6, 3) noktasına kadar yatay gidiyor.](gorsel/ayt-matematik/21-01-soru9.svg "Her alt aralıkta grafiğin en yüksek noktasına bak.")

$[0, 6]$ aralığı 3 eşit alt aralığa bölünüyor.

Buna göre $f$'nin bu bölüntüye göre üst toplamı kaçtır?

A) $14$
B) $18$
C) $22$
D) $24$
E) $26$

**Cevap:** E
**Çözüm:** $\Delta x = 2$. En büyük değerler: $[0, 2]$'de $f(2) = 5$, $[2, 4]$'te $f(2) = 5$, $[4, 6]$'da $3$. Üst toplam $2 \cdot (5 + 5 + 3) = 26$. Hep sağ ucu alan $2 \cdot (5 + 3 + 3) = 22$, hep sol ucu alan $18$ bulur; $14$ alt toplamdır.

### Soru 10 · ÖSYM tarzı
$f$, $[a, b]$ aralığında sürekli, pozitif ve artan bir fonksiyondur. $[a, b]$ aralığı $n$ eşit alt aralığa bölünüyor ve $f$'nin grafiği ile x ekseni arasında, $x = a$ ve $x = b$ doğrularıyla sınırlı bölgenin alanı $A$ ile gösteriliyor.

Buna göre

I. Bu bölüntüye göre alt toplam $A$'dan büyük olamaz.

II. Sol uç noktalarla hesaplanan Riemann toplamı, üst toplama eşittir.

III. $n$ iki katına çıkarılırsa üst toplam ile alt toplam arasındaki fark yarıya iner.

ifadelerinden hangileri doğrudur?

A) Yalnız I
B) Yalnız II
C) I ve II
D) I ve III
E) II ve III

**Cevap:** D
**Çözüm:** I doğru: alt toplamın dikdörtgenleri eğrinin altında kalır. II yanlış: artan fonksiyonda en küçük değerler sol uçtadır, sol uç toplamı alt toplamdır. III doğru: fark $\frac{b - a}{n} \cdot (f(b) - f(a))$ olduğundan $n$ iki katına çıkınca fark yarıya iner.

### Soru 11 · ÖSYM tarzı
$f(x) = 4x + 1$ fonksiyonu için $[0, 2]$ aralığı $n$ eşit alt aralığa bölünüyor ve sağ uç noktalarla hesaplanan Riemann toplamı $S_n$ ile gösteriliyor. $S_n$ ile, $f$'nin grafiği altında $[0, 2]$ aralığında kalan bölgenin alanı arasındaki farkın $0{,}1$'den küçük olması isteniyor.

Buna göre $n$ en az kaç olmalıdır?

A) $40$
B) $79$
C) $80$
D) $81$
E) $160$

**Cevap:** D
**Çözüm:** $\Delta x = \frac{2}{n}$, $c_k = \frac{2k}{n}$: $S_n = \frac{2}{n}\sum_{k=1}^{n}\left(\frac{8k}{n} + 1\right) = \frac{16}{n^2}\cdot\frac{n(n+1)}{2} + 2 = 10 + \frac{8}{n}$. Alan bir yamuktur: $\frac{1 + 9}{2} \cdot 2 = 10$. Fark $\frac{8}{n} < 0{,}1$ ise $n > 80$, en küçük $n = 81$. $n = 80$'de fark tam $0{,}1$ olur, küçük değildir.

### Soru 12 · ÖSYM tarzı
Bir depodan dışarı akan suyun debisi (dakikada akan su miktarı) zamanla sürekli azalmaktadır. Debi 2 dakikada bir ölçülmüştür.

| Zaman (dk) | $0$ | $2$ | $4$ | $6$ | $8$ |
|---|---|---|---|---|---|
| Debi (L/dk) | $30$ | $26$ | $20$ | $12$ | $2$ |

Her 2 dakikalık aralıktaki akış, o aralıktaki en büyük debiyle hesaplanarak ilk 8 dakikada akan su için bir üst tahmin yapılıyor.

Buna göre bu üst tahmin kaç litredir?

A) $148$
B) $160$
C) $176$
D) $180$
E) $200$

**Cevap:** C
**Çözüm:** Debi azaldığı için her aralıkta en büyük değer sol uçtadır: $2 \cdot (30 + 26 + 20 + 12) = 176$ litre. Beş ölçümün hepsini kullanan $2 \cdot 90 = 180$ bulur; $148$ ise alt ve üst tahminin ortalamasıdır, üst tahmin değildir.
