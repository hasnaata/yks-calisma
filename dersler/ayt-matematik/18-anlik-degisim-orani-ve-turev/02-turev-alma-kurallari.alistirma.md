---
baslik: Türev Alma Kuralları · Alıştırma
ders: ayt-matematik
soru: 12
guncelleme: 2026-12-12
---
# Alıştırma: Türev Alma Kuralları

Sorular özgündür ve ÖSYM soru tarzında yazılmıştır. Derse bakmadan çöz.

## Isınma

### Soru 1 · Kolay
$f(x) = x^6$ olduğuna göre $f'(-1)$ kaçtır?

A) $-6$
B) $-1$
C) $1$
D) $5$
E) $6$

**Cevap:** A
**Çözüm:** $f'(x) = 6x^5$, $f'(-1) = 6 \cdot (-1)^5 = -6$. Tek üsteki eksiyi kaçıran $6$ bulur; $1$, $f(-1)$ değeridir.

### Soru 2 · Kolay
$f(x) = 9\sqrt[3]{x}$ olduğuna göre $f'(27)$ kaçtır?

A) $\frac{1}{9}$
B) $\frac{1}{3}$
C) $1$
D) $9$
E) $27$

**Cevap:** B
**Çözüm:** $f(x) = 9x^{\frac{1}{3}}$, $f'(x) = 3x^{-\frac{2}{3}} = \frac{3}{\sqrt[3]{x^2}}$. $\sqrt[3]{27^2} = 9$, $f'(27) = \frac{3}{9} = \frac{1}{3}$. $1$, $x^{-\frac{2}{3}}$ yerine $x^{-\frac{1}{3}}$ yazanın; $9$, üssü bir azaltmayıp $3x^{\frac{1}{3}}$ yazanın sonucudur. $27$, $f(27)$ değeridir.

### Soru 3 · Kolay
Aşağıdaki fonksiyonlardan hangisinin türevi her $x$ için $0$'dır?

A) $f(x) = 2x$
B) $f(x) = x^2$
C) $f(x) = \sqrt{x}$
D) $f(x) = \pi x$
E) $f(x) = \sqrt[3]{7}$

**Cevap:** E
**Çözüm:** $\sqrt[3]{7}$ bir sayıdır ($x$ içermez), yani $f$ sabit fonksiyondur; sabit fonksiyonun türevi $0$'dır. $\pi x$'in türevi $\pi$'dir, çünkü $x$'e bağlıdır. Diğerlerinin türevleri sırasıyla $2$, $2x$ ve $\frac{1}{2\sqrt{x}}$'tir.

## Orta

### Soru 4 · Orta
$(-4, 5)$ aralığında tanımlı $y = f(x)$ fonksiyonunun grafiği aşağıda verilmiştir.

![Koordinat düzleminde bir grafik. −4 ile −1 arasında yukarı doğru yuvarlak bir tepe yapan eğri; uçları içi boş. x = −1'de dolu nokta (−1, −1)'den başlayan doğru (1, 2)'ye çıkıyor, orada sivri köşe yapıp inerek (5, −2)'ye gidiyor. Bu doğru x = 3'te içi boş bir noktadan geçiyor; f(3) = 2 değeri yukarıda ayrı bir dolu nokta.](gorsel/ayt-matematik/18-02-soru4.svg "Grafiğin kopuk, delikli ya da sivri olduğu yerlere tek tek bak.")

Buna göre $f$ fonksiyonu kaç noktada türevli **değildir**?

A) $1$
B) $2$
C) $3$
D) $4$
E) $5$

**Cevap:** C
**Çözüm:** $x = -1$'de sıçrama, $x = 3$'te limit ($0$) ile $f(3) = 2$ farklı; bu iki noktada süreklilik yok. $x = 1$'de fonksiyon sürekli ama sivri köşe var (kırılma noktası). Toplam $3$ nokta. $x \approx -2{,}5$'teki yuvarlak tepe türevlidir; onu da sayan $4$ bulur.

### Soru 5 · Orta
$f(x) = x^2\sqrt{x}$ olduğuna göre $f'(4)$ kaçtır?

A) $5$
B) $20$
C) $25$
D) $32$
E) $40$

**Cevap:** B
**Çözüm:** $f(x) = x^2 \cdot x^{\frac{1}{2}} = x^{\frac{5}{2}}$, $f'(x) = \frac{5}{2}x^{\frac{3}{2}}$. $4^{\frac{3}{2}} = 8$, $f'(4) = \frac{5}{2} \cdot 8 = 20$. $32$, $f(4)$'tür; $40$, $\frac{5}{2}$ yerine $5$ alanın sonucudur.

### Soru 6 · Orta
$f(x) = \frac{4}{x^2}$ olduğuna göre $f'(-1)$ kaçtır?

A) $-8$
B) $-4$
C) $2$
D) $4$
E) $8$

**Cevap:** E
**Çözüm:** $f(x) = 4x^{-2}$, $f'(x) = -8x^{-3} = -\frac{8}{x^3}$. $(-1)^3 = -1$, $f'(-1) = -\frac{8}{-1} = 8$. Paydadaki eksiyi kaçıran $-8$ bulur; $4$, $f(-1)$ değeridir.

### Soru 7 · Orta
Bir cismin $t$ saniye sonundaki konumu $x(t) = 2t^3$ metredir.

Buna göre cismin $t = 1$ anındaki ivmesi kaç m/s²'dir?

A) $2$
B) $4$
C) $6$
D) $12$
E) $18$

**Cevap:** D
**Çözüm:** Hız $v(t) = x'(t) = 6t^2$, ivme $a(t) = x''(t) = 12t$; $a(1) = 12$ m/s². $6$, hızdır ($v(1)$); $2$, konumdur ($x(1)$).

## ÖSYM tarzı

### Soru 8 · ÖSYM tarzı
$[0, 5]$ aralığında tanımlı $f$ fonksiyonunun grafiği, aşağıdaki iki doğru parçasından oluşmaktadır.

![Koordinat düzleminde iki doğru parçası. Birincisi (0, −1)'den (2, 3)'e yükseliyor, ikincisi (2, 3)'ten (5, 0)'a iniyor. (2, 3) noktasında sivri köşe var.](gorsel/ayt-matematik/18-02-soru8.svg "Her doğru parçasının eğimi, o parça üzerindeki her noktada türevdir.")

Buna göre $f'(1) + f'(4)$ toplamı kaçtır?

A) $1$
B) $2$
C) $3$
D) $4$
E) $5$

**Cevap:** A
**Çözüm:** Birinci parçanın eğimi $\frac{3 - (-1)}{2 - 0} = 2$, ikincinin eğimi $\frac{0 - 3}{5 - 2} = -1$. $f'(1) = 2$, $f'(4) = -1$, toplam $1$. İkinci eğimin işaretini kaçıran $3$ bulur. $x = 2$'de kırılma noktası olduğu için $f'(2)$ yoktur; ama soru $1$ ve $4$'ü soruyor.

### Soru 9 · ÖSYM tarzı
$n$ bir doğal sayı olmak üzere $f(x) = x^n$ fonksiyonu için

$$f'(2) = 3 \cdot f(2)$$

eşitliği sağlanmaktadır.

Buna göre $n$ kaçtır?

A) $3$
B) $4$
C) $5$
D) $6$
E) $8$

**Cevap:** D
**Çözüm:** $f'(x) = nx^{n - 1}$, $f'(2) = n \cdot 2^{n - 1}$. $n \cdot 2^{n - 1} = 3 \cdot 2^n$ eşitliğinin iki yanını $2^{n - 1}$'e böl: $n = 3 \cdot 2 = 6$. Kontrol: $f'(2) = 6 \cdot 32 = 192$, $3 \cdot f(2) = 3 \cdot 64 = 192$. $3$, $2^{n - 1}$ ile $2^n$'i aynı sanan birinin cevabıdır.

### Soru 10 · ÖSYM tarzı
$a$ sıfırdan farklı bir gerçek sayı ve $n$ bir doğal sayı olmak üzere $f(x) = a \cdot x^n$ fonksiyonu için

$$f'(1) = 12 \quad \text{ve} \quad f''(1) = 36$$

olduğu biliniyor.

Buna göre $a + n$ toplamı kaçtır?

A) $5$
B) $6$
C) $7$
D) $8$
E) $9$

**Cevap:** C
**Çözüm:** $f'(x) = anx^{n - 1}$ ve $f''(x) = an(n - 1)x^{n - 2}$. $x = 1$'de $an = 12$ ve $an(n - 1) = 36$; bölünce $n - 1 = 3$, $n = 4$, $a = 3$. Toplam $7$. Kontrol: $f(x) = 3x^4$ için $f'(1) = 12$, $f''(1) = 36$. $8$, $n = 4$ bulup $a$'yı da $4$ sanan birinin cevabıdır.

### Soru 11 · ÖSYM tarzı
Bir fidanın dikildikten $t$ gün sonraki boyu, ilk boyuna göre

$$h(t) = 4\sqrt{t}$$

santimetre uzamıştır. Fidanın uzama hızı, $h$ fonksiyonunun türevidir (cm/gün).

Buna göre fidanın uzama hızı kaçıncı günün sonunda $\frac{1}{2}$ cm/gün olur?

A) $4$
B) $8$
C) $9$
D) $16$
E) $25$

**Cevap:** D
**Çözüm:** $h(t) = 4t^{\frac{1}{2}}$, $h'(t) = 2t^{-\frac{1}{2}} = \frac{2}{\sqrt{t}}$. $\frac{2}{\sqrt{t}} = \frac{1}{2}$ ise $\sqrt{t} = 4$, $t = 16$. $4$, $\sqrt{t}$ değerinde durup karesini almayı unutanın cevabıdır.

### Soru 12 · ÖSYM tarzı
Bir $f$ fonksiyonu ve tanım kümesindeki bir $a$ sayısı için

I. $f$, $x = a$ noktasında türevli ise bu noktada süreklidir.

II. $f$, $x = a$ noktasında sürekli ise bu noktada türevlidir.

III. $x = a$ bir kırılma noktası ise $f'(a^-) \ne f'(a^+)$ olur.

ifadelerinden hangileri her zaman doğrudur?

A) Yalnız I
B) I ve III
C) II ve III
D) I ve II
E) I, II ve III

**Cevap:** B
**Çözüm:** Sürekli olmayan noktada türev olmadığından türevli nokta süreklidir: I doğru. II yanlış: $|x - 2|$ fonksiyonu $x = 2$'de süreklidir ama türevli değildir. Kırılma noktası, sürekli olup soldan ve sağdan türevlerin farklı olduğu noktadır: III doğru.
