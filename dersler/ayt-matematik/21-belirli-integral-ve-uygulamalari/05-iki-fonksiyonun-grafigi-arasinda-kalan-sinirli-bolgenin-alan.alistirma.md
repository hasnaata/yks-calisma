---
baslik: İki Fonksiyonun Grafiği Arasında Kalan Sınırlı Bölgenin Alanı · Alıştırma
ders: ayt-matematik
soru: 12
guncelleme: 2026-12-12
---
# Alıştırma: İki Fonksiyonun Grafiği Arasında Kalan Sınırlı Bölgenin Alanı

Sorular özgündür ve ÖSYM soru tarzında yazılmıştır. Derse bakmadan çöz.

## Isınma

### Soru 1 · Kolay
$f(x) = x^2 + 4$ ve $g(x) = 2x$ fonksiyonlarının grafikleri ile $x = 0$ ve $x = 3$ doğruları arasında kalan bölgenin alanı kaç birimkaredir?

A) $9$
B) $12$
C) $18$
D) $21$
E) $30$

**Cevap:** B
**Çözüm:** $x^2 - 2x + 4 = (x - 1)^2 + 3 > 0$ olduğundan $f$ hep üsttedir. $\int_0^3 (x^2 - 2x + 4)\,dx = 9 - 9 + 12 = 12$. $21$ yalnızca $f$'nin altındaki alan, $9$ yalnızca $g$'nin altındaki alandır; $30$ ikisini toplamaktır.

### Soru 2 · Kolay
$y = x^2$ parabolü ile $y = x + 2$ doğrusu arasında kalan sınırlı bölgenin alanı kaç birimkaredir?

A) $3$
B) $\frac{7}{2}$
C) $4$
D) $\frac{9}{2}$
E) $\frac{15}{2}$

**Cevap:** D
**Çözüm:** $x^2 = x + 2$ ise $(x - 2)(x + 1) = 0$, sınırlar $-1$ ve $2$. $x = 0$'da doğru üstte: $\int_{-1}^{2} (x + 2 - x^2)\,dx = \frac{15}{2} - 3 = \frac{9}{2}$. $\frac{15}{2}$ doğrunun altındaki alan, $3$ parabolün altındaki alandır.

### Soru 3 · Kolay
$y = x^2 - 1$ parabolü ile $y = 3$ doğrusu arasında kalan sınırlı bölgenin alanı aşağıdaki integrallerden hangisine eşittir?

A) $\displaystyle\int_{-2}^{2} (4 - x^2)\,dx$
B) $\displaystyle\int_{-2}^{2} (x^2 - 4)\,dx$
C) $\displaystyle\int_{-1}^{1} (4 - x^2)\,dx$
D) $\displaystyle\int_{0}^{2} (4 - x^2)\,dx$
E) $\displaystyle\int_{-2}^{2} (x^2 + 2)\,dx$

**Cevap:** A
**Çözüm:** $x^2 - 1 = 3$ ise $x = \pm 2$; sınırlar $-2$ ve $2$. Doğru üstte: $3 - (x^2 - 1) = 4 - x^2$. B'de sıra ters (sonuç negatif), C'de sınırlar parabolün x eksenini kestiği noktalar, D bölgenin yalnızca sağ yarısıdır; E'de $-1$'in eksisi dağıtılmamıştır.

## Orta

### Soru 4 · Orta
$f(x) = x^3$ ve $g(x) = x^2$ fonksiyonlarının grafikleri arasında kalan sınırlı bölgenin alanı kaç birimkaredir?

A) $\frac{1}{36}$
B) $\frac{1}{24}$
C) $\frac{1}{12}$
D) $\frac{1}{6}$
E) $\frac{7}{12}$

**Cevap:** C
**Çözüm:** $x^3 = x^2$ ise $x^2(x - 1) = 0$, kesişimler $0$ ve $1$. $x = \frac{1}{2}$ için $x^2 = \frac{1}{4} > \frac{1}{8} = x^3$: $g$ üstte. $\int_0^1 (x^2 - x^3)\,dx = \frac{1}{3} - \frac{1}{4} = \frac{1}{12}$. $\frac{7}{12}$, integralleri çıkarmak yerine toplamaktır.

### Soru 5 · Orta
$y = 6 - x^2$ parabolü ile $y = x$ doğrusu arasında kalan sınırlı bölgenin alanı kaç birimkaredir?

A) $\frac{27}{2}$
B) $\frac{95}{6}$
C) $\frac{55}{3}$
D) $\frac{125}{6}$
E) $25$

**Cevap:** D
**Çözüm:** $6 - x^2 = x$ ise $x^2 + x - 6 = 0$, $x = -3$ ve $x = 2$. Parabol üstte: $\int_{-3}^{2} (6 - x - x^2)\,dx = \frac{55}{3} + \frac{5}{2} = \frac{125}{6}$ (kontrol: $\frac{5^3}{6}$). $\frac{55}{3}$ yalnızca parabolün integrali; $\frac{95}{6}$, $\int_{-3}^{2} x\,dx = -\frac{5}{2}$ değerini çıkarmak yerine eklemektir.

### Soru 6 · Orta
$y = x^2 - 2x$ ve $y = 4 - x^2$ parabolleri arasında kalan sınırlı bölgenin alanı kaç birimkaredir?

A) $3$
B) $\frac{9}{2}$
C) $6$
D) $\frac{15}{2}$
E) $9$

**Cevap:** E
**Çözüm:** $x^2 - 2x = 4 - x^2$ ise $2x^2 - 2x - 4 = 0$, yani $x^2 - x - 2 = 0$; $x = -1$ ve $x = 2$. $x = 0$'da $4 - x^2$ üstte: $\int_{-1}^{2} (4 + 2x - 2x^2)\,dx = 12 + 3 - 6 = 9$. Denklemi $2$'ye böldükten sonra integrali de $x^2 - x - 2$ ile alan, alanı yarıya indirip $\frac{9}{2}$ bulur.

### Soru 7 · Orta
$k > 0$ olmak üzere $y = x^2$ parabolü ile $y = kx$ doğrusu arasında kalan sınırlı bölgenin alanı $36$ birimkaredir.

Buna göre $k$ kaçtır?

A) $2$
B) $3$
C) $4$
D) $6$
E) $9$

**Cevap:** D
**Çözüm:** $x^2 = kx$ ise $x = 0$ ve $x = k$. Alan $\int_0^k (kx - x^2)\,dx = \frac{k^3}{2} - \frac{k^3}{3} = \frac{k^3}{6}$. $\frac{k^3}{6} = 36$ ise $k^3 = 216$, $k = 6$. Kontrol: $k = 3$ için alan yalnızca $\frac{27}{6} = \frac{9}{2}$, $k = 9$ için $\frac{729}{6}$ olur. Bölgeyi $y = x^2$ ile yatay bir doğru arasındaki simetrik bölge gibi $\frac{4k^3}{3}$ formülüyle hesaplayan $k = 3$ bulur.

## ÖSYM tarzı

### Soru 8 · ÖSYM tarzı
Aşağıda $f$ ve $g$ doğrusal fonksiyonlarının grafikleri ile $x = 4$ doğrusu verilmiştir. Boyalı bölgelerin alanları şekilde yazılmıştır.

![Koordinat düzleminde artan y = f(x) ve azalan y = g(x) doğruları x = 1'de kesişiyor. x = 0 ile x = 1 arasında, g üstte, sarı bölgenin alanı 1 br². x = 1 ile x = 4 arasında, f üstte, mavi bölgenin alanı 9 br². x = 4 doğrusu kesikli.](gorsel/ayt-matematik/21-05-soru8.svg "Hangi aralıkta hangi doğrunun üstte olduğuna bak.")

Buna göre $\displaystyle\int_0^4 \big(g(x) - f(x)\big)\,dx$ değeri kaçtır?

A) $-10$
B) $-8$
C) $-1$
D) $8$
E) $10$

**Cevap:** B
**Çözüm:** $[0, 1]$'de $g$ üstte olduğundan $\int_0^1 (g - f)\,dx = 1$. $[1, 4]$'te $f$ üstte olduğundan $\int_1^4 (g - f)\,dx = -9$. Toplam $1 - 9 = -8$. $10$ toplam alandır; $8$, çıkarmayı $f - g$ sırasıyla yapmaktır.

### Soru 9 · ÖSYM tarzı
Bir parkın planı metre birimiyle bir koordinat düzlemine çizilmiştir. Plandaki havuz, $y = 10 - x^2$ ve $y = x^2 + 2$ eğrileri arasında kalan bölgedir. Havuzun tabanı metrekaresi $30$ TL olan bir boyayla boyanacaktır.

Buna göre boya için kaç TL ödenir?

A) $480$
B) $560$
C) $640$
D) $720$
E) $960$

**Cevap:** C
**Çözüm:** $10 - x^2 = x^2 + 2$ ise $x^2 = 4$, $x = \pm 2$. Alan $\int_{-2}^{2} (8 - 2x^2)\,dx = 32 - \frac{32}{3} = \frac{64}{3}$ m². Ücret $\frac{64}{3} \cdot 30 = 640$ TL. $960$, $x^2$ teriminin integralini unutup alanı $32$ almaktır.

### Soru 10 · ÖSYM tarzı
$a > 0$ olmak üzere $y = x^2$ parabolü ile $y = a^2$ doğrusu arasında kalan sınırlı bölgenin alanı $36$ birimkaredir.

Buna göre $a$ kaçtır?

A) $3$
B) $4$
C) $6$
D) $9$
E) $27$

**Cevap:** A
**Çözüm:** Kesişimler $x = \pm a$. Alan $\int_{-a}^{a} (a^2 - x^2)\,dx = 2a^3 - \frac{2a^3}{3} = \frac{4a^3}{3}$. $\frac{4a^3}{3} = 36$ ise $a^3 = 27$, $a = 3$. Yalnızca sağ yarıyı alan $\frac{2a^3}{3} = 36$ yazar ve tam sayı bulamaz; $27$, $a^3$'ü $a$ sanmaktır.

### Soru 11 · ÖSYM tarzı
Bir tasarımcı, bir logonun yaprak biçimli parçasını aşağıdaki gibi $y = \sqrt{x}$ ve $y = x^2$ eğrileri arasında kalan bölge olarak çizmiştir. Çizimde $1$ birim, gerçekte $3$ cm'dir.

![Koordinat düzleminde mavi y = √x ve yeşil y = x² eğrileri. Orijinde ve (1, 1) noktasında kesişiyorlar. Aradaki yaprak biçimli bölge sarı boyalı.](gorsel/ayt-matematik/21-05-soru11.svg "İki eğri 0 ve 1 apsisli noktalarda kesişiyor.")

Buna göre bu parçanın gerçek alanı kaç cm²'dir?

A) $1$
B) $3$
C) $6$
D) $9$
E) $12$

**Cevap:** B
**Çözüm:** Kesişimler $x = 0$ ve $x = 1$; $[0, 1]$'de $\sqrt{x}$ üstte. Alan $\int_0^1 (\sqrt{x} - x^2)\,dx = \frac{2}{3} - \frac{1}{3} = \frac{1}{3}$ birimkare. Bir birimkare gerçekte $3 \cdot 3 = 9$ cm² olduğundan alan $\frac{1}{3} \cdot 9 = 3$ cm². Alanı uzunluk gibi yalnızca $3$ ile çarpan $1$ bulur.

### Soru 12 · ÖSYM tarzı
$f$, gerçek sayılarda tanımlı ve integrallenebilen bir fonksiyondur. $g(x) = f(x) + x^2$ olarak tanımlanıyor.

Buna göre $f$ ve $g$'nin grafikleri ile $x = 0$ ve $x = 3$ doğruları arasında kalan bölgenin alanı kaç birimkaredir?

A) $1$
B) $3$
C) $4$
D) $6$
E) $9$

**Cevap:** E
**Çözüm:** $g(x) - f(x) = x^2 \ge 0$, yani $g$ her yerde üstte ve fark $f$'ye bağlı değildir. Alan $\int_0^3 x^2\,dx = \frac{27}{3} = 9$. $f$'nin bilinmemesi sonucu etkilemez; iki grafik arasındaki alan yalnızca farka bağlıdır. $3$, $x^2$'nin integralini $\frac{x^2}{3}$ gibi yanlış alan birinin cevabıdır.
