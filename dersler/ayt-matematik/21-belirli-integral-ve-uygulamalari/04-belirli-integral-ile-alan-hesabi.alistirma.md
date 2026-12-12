---
baslik: Belirli İntegral ile Alan Hesabı · Alıştırma
ders: ayt-matematik
soru: 12
guncelleme: 2026-12-12
---
# Alıştırma: Belirli İntegral ile Alan Hesabı

Sorular özgündür ve ÖSYM soru tarzında yazılmıştır. Derse bakmadan çöz.

## Isınma

### Soru 1 · Kolay
$y = 2x + 1$ doğrusu, x ekseni, $x = 1$ ve $x = 3$ doğruları arasında kalan bölgenin alanı kaç birimkaredir?

A) $10$
B) $12$
C) $14$
D) $16$
E) $18$

**Cevap:** A
**Çözüm:** $[1, 3]$'te $2x + 1 > 0$: $\Big[x^2 + x\Big]_1^3 = 12 - 2 = 10$. Alt sınırı unutan $12$, $F(1)$'i çıkarmak yerine ekleyen $14$ bulur. Kontrol: yamuk, $\frac{3 + 7}{2}\cdot 2 = 10$.

### Soru 2 · Kolay
$y = x^2 - 9$ eğrisi, x ekseni, $x = 0$ ve $x = 3$ doğruları arasında kalan bölgenin alanı kaç birimkaredir?

A) $-18$
B) $9$
C) $12$
D) $18$
E) $27$

**Cevap:** D
**Çözüm:** $[0, 3]$'te $x^2 - 9 \le 0$, bölge eksenin altında. $\int_0^3 (x^2 - 9)\,dx = 9 - 27 = -18$; alan $18$'dir. $-18$ integralin kendisidir; $-9x$ terimini unutan $9$ bulur.

### Soru 3 · Kolay
Aşağıda $y = f(x)$ fonksiyonunun grafiği verilmiştir. Boyalı bölgelerin alanları şekil üzerinde birimkare olarak yazılmıştır.

![y = f(x) eğrisi. a ile b arasında x ekseninin altında kırmızı bölge, alanı 6. b ile c arasında x ekseninin üstünde yeşil bölge, alanı 4.](gorsel/ayt-matematik/21-04-soru3.svg "Boyalı bölgelerin alanları şeklin üzerinde yazılı.")

Buna göre $\displaystyle\int_a^c f(x)\,dx$ kaçtır?

A) $-2$
B) $2$
C) $4$
D) $6$
E) $10$

**Cevap:** A
**Çözüm:** $[a, b]$'deki bölge eksenin altında, katkısı $-6$; $[b, c]$'deki üstte, katkısı $+4$. İntegral $-6 + 4 = -2$. İşaretleri ters kuran $2$, alanları toplayan $10$ bulur; $10$ toplam alandır, integral değil.

## Orta

### Soru 4 · Orta
$y = x^2 - 4x$ eğrisi, x ekseni ve $x = 5$ doğrusu arasında kalan bölgelerin alanları toplamı kaç birimkaredir?

A) $\frac{25}{3}$
B) $\frac{32}{3}$
C) $13$
D) $\frac{41}{3}$
E) $15$

**Cevap:** C
**Çözüm:** Kökler $0$ ve $4$. $\int_0^4 (x^2 - 4x)\,dx = \frac{64}{3} - 32 = -\frac{32}{3}$, alan $\frac{32}{3}$. $\int_4^5 (x^2 - 4x)\,dx = \left(\frac{125}{3} - 50\right) - \left(\frac{64}{3} - 32\right) = \frac{7}{3}$. Toplam $\frac{39}{3} = 13$. Tek integralin mutlak değerini alan $\frac{25}{3}$, yalnızca ilk parçayı sayan $\frac{32}{3}$ bulur.

### Soru 5 · Orta
$k > 0$ olmak üzere $y = \sqrt{x}$ eğrisi, x ekseni ve $x = k$ doğrusu arasında kalan bölgenin alanı $18$ birimkaredir.

Buna göre $k$ kaçtır?

A) $3$
B) $4$
C) $6$
D) $9$
E) $27$

**Cevap:** D
**Çözüm:** $\int_0^k \sqrt{x}\,dx = \frac{2}{3}k^{3/2} = 18$, yani $k^{3/2} = 27$ ve $k = 27^{2/3} = 9$. $k^{3/2} = 27$'de durup $27$'yi cevap sanan ya da $27$'nin küp kökünü alıp $3$ bulan yanılır.

### Soru 6 · Orta
$y = \sin x$ eğrisi, x ekseni, $x = 0$ ve $x = \frac{3\pi}{2}$ doğruları arasında kalan bölgelerin alanları toplamı kaç birimkaredir?

A) $-1$
B) $0$
C) $1$
D) $2$
E) $3$

**Cevap:** E
**Çözüm:** $\sin x$, $x = \pi$'de işaret değiştirir. $\int_0^{\pi} \sin x\,dx = 2$ ve $\int_{\pi}^{3\pi/2} \sin x\,dx = \Big[-\cos x\Big]_{\pi}^{3\pi/2} = 0 - 1 = -1$. Alan $2 + 1 = 3$. Tek integral alan $2 - 1 = 1$, yalnızca ilk kemeri sayan $2$ bulur.

### Soru 7 · Orta
$y = x^3$ eğrisi, x ekseni, $x = -1$ ve $x = 2$ doğruları arasında kalan bölgelerin alanları toplamı kaç birimkaredir?

A) $\frac{15}{4}$
B) $4$
C) $\frac{17}{4}$
D) $\frac{9}{2}$
E) $5$

**Cevap:** C
**Çözüm:** $[-1, 0]$'da $x^3 \le 0$: $\int_{-1}^{0} x^3\,dx = -\frac{1}{4}$, alan $\frac{1}{4}$. $[0, 2]$'de $\int_0^2 x^3\,dx = 4$. Toplam $\frac{17}{4}$. Bölmeden integral alan $4 - \frac{1}{4} = \frac{15}{4}$, sol parçayı unutan $4$ bulur.

## ÖSYM tarzı

### Soru 8 · ÖSYM tarzı
Aşağıda $y = f(x)$ fonksiyonunun grafiği verilmiştir. Grafik, x eksenini orijinde ve $x = 2$ noktasında kesmektedir.

![y = f(x) eğrisi. 0 ile 2 arasında x ekseninin üstünde yeşil S₁ bölgesi, 2 ile c arasında x ekseninin altında kırmızı S₂ bölgesi. c noktasında dikey çizgi.](gorsel/ayt-matematik/21-04-soru8.svg "S₁ eksenin üstünde, S₂ altında.")

$$\int_0^c f(x)\,dx = -3$$

olduğu ve boyalı $S_1$ ile $S_2$ bölgelerinin alanları toplamının $11$ birimkare olduğu biliniyor.

Buna göre $S_1$ bölgesinin alanı kaç birimkaredir?

A) $3$
B) $4$
C) $7$
D) $8$
E) $11$

**Cevap:** B
**Çözüm:** $S_1$ üstte, $S_2$ altta olduğundan $\int_0^c f(x)\,dx = S_1 - S_2 = -3$; ayrıca $S_1 + S_2 = 11$. Taraf tarafa toplarsan $2S_1 = 8$, $S_1 = 4$. $7$, $S_2$'nin alanıdır; integral ile alanı karıştıran $3$ bulur.

### Soru 9 · ÖSYM tarzı
Bir doğru boyunca hareket eden robotun $t$. saniyedeki hızı

$$v(t) = t^2 - 4 \quad (\text{m/s}), \quad 0 \le t \le 3$$

kuralıyla veriliyor. Hızın negatif olduğu zamanlarda robot geri gitmektedir.

Buna göre robotun ilk 3 saniyede aldığı toplam yol kaç metredir?

A) $\frac{7}{3}$
B) $3$
C) $\frac{16}{3}$
D) $7$
E) $\frac{23}{3}$

**Cevap:** E
**Çözüm:** $t = 2$'de hız sıfır olur. $\int_0^2 (t^2 - 4)\,dt = \frac{8}{3} - 8 = -\frac{16}{3}$, yani $\frac{16}{3}$ m geri; $\int_2^3 (t^2 - 4)\,dt = (9 - 12) - \left(\frac{8}{3} - 8\right) = \frac{7}{3}$ m ileri. Toplam yol $\frac{16}{3} + \frac{7}{3} = \frac{23}{3}$ m. Yer değiştirmenin büyüklüğünü ($3$) yol sanan ya da tek parçayı sayan yanılır.

### Soru 10 · ÖSYM tarzı
$0 < a < 2$ olmak üzere $y = x - a$ doğrusu, x ekseni, $x = 0$ ve $x = 4$ doğruları arasında kalan bölgelerin alanları toplamı $5$ birimkaredir.

Buna göre $a$ kaçtır?

A) $\frac{3}{4}$
B) $1$
C) $\frac{3}{2}$
D) $2$
E) $3$

**Cevap:** B
**Çözüm:** Doğru, x eksenini $x = a$'da keser. Alttaki üçgenin alanı $\frac{a^2}{2}$, üstteki üçgeninki $\frac{(4 - a)^2}{2}$. $a^2 + (4 - a)^2 = 10$ ise $a^2 - 4a + 3 = 0$, yani $a = 1$ ya da $a = 3$; koşuldan $a = 1$. Alan yerine integrali $5$'e eşitleyen $8 - 4a = 5$ ile $\frac{3}{4}$ bulur; $3$ koşulu sağlamaz.

### Soru 11 · ÖSYM tarzı
$y = e^x - 1$ eğrisi, x ekseni, $x = -1$ ve $x = 1$ doğruları arasında kalan bölgelerin alanları toplamı kaç birimkaredir?

A) $e - 2 - \frac{1}{e}$
B) $e - 2$
C) $e - 2 + \frac{1}{e}$
D) $e - \frac{1}{e}$
E) $e + \frac{1}{e}$

**Cevap:** C
**Çözüm:** $e^x - 1 = 0$ ise $x = 0$; $[-1, 0]$'da eğri eksenin altında. $\int_{-1}^{0} (e^x - 1)\,dx = (1 - 0) - \left(\frac{1}{e} + 1\right) = -\frac{1}{e}$, alan $\frac{1}{e}$. $\int_0^1 (e^x - 1)\,dx = (e - 1) - 1 = e - 2$. Toplam $e - 2 + \frac{1}{e}$. Bölmeden integral alan $e - 2 - \frac{1}{e}$, yalnızca sağ parçayı sayan $e - 2$ bulur.

### Soru 12 · ÖSYM tarzı
Aşağıda tepe noktası $T(1, -4)$ olan ve x eksenini $-1$ ile $3$ noktalarında kesen $y = f(x)$ parabolü verilmiştir.

![Kolları yukarı bakan parabol. x eksenini −1 ve 3'te kesiyor, y eksenini −3'te kesiyor, tepe noktası T(1, −4). Parabol, x ekseni ve y ekseni arasında, 0 ile 3 arasındaki bölge sarı boyalı.](gorsel/ayt-matematik/21-04-soru12.svg "Önce parabolün denklemini kökler ve tepe noktasından yaz.")

Buna göre boyalı bölgenin alanı kaç birimkaredir?

A) $\frac{5}{3}$
B) $7$
C) $8$
D) $9$
E) $\frac{32}{3}$

**Cevap:** D
**Çözüm:** Kökler $-1$ ve $3$: $f(x) = k(x + 1)(x - 3)$; $f(1) = -4k = -4$ ise $k = 1$, $f(x) = x^2 - 2x - 3$. Boyalı bölge $[0, 3]$'te eksenin altında: $\int_0^3 (x^2 - 2x - 3)\,dx = 9 - 9 - 9 = -9$, alan $9$. Kökten köke $[-1, 3]$ alan $\frac{32}{3}$, $[-1, 0]$ parçasını alan $\frac{5}{3}$ bulur.
