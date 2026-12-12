---
baslik: İki Fonksiyonun Bileşkesinin Türevi · Alıştırma
ders: ayt-matematik
soru: 12
guncelleme: 2026-12-12
---
# Alıştırma: İki Fonksiyonun Bileşkesinin Türevi

Sorular özgündür ve ÖSYM soru tarzında yazılmıştır. Derse bakmadan çöz.

## Isınma

### Soru 1 · Kolay
$f(x) = (3x - 5)^4$ olduğuna göre $f'(2)$ kaçtır?

A) $1$
B) $4$
C) $12$
D) $36$
E) $48$

**Cevap:** C
**Çözüm:** $f'(x) = 4(3x - 5)^3 \cdot 3$; $f'(2) = 4 \cdot 1^3 \cdot 3 = 12$. İçteki $3x - 5$'in türevini ($3$) unutan $4$ bulur; $1$ ise $f(2)$ değeridir.

### Soru 2 · Kolay
$f(x) = \sqrt{4x + 1}$ olduğuna göre $f'(2)$ kaçtır?

A) $\frac{1}{6}$
B) $\frac{2}{3}$
C) $\frac{4}{3}$
D) $2$
E) $3$

**Cevap:** B
**Çözüm:** $f'(x) = \frac{4}{2\sqrt{4x + 1}}$; $f'(2) = \frac{4}{2 \cdot 3} = \frac{2}{3}$. İçtekinin türevini ($4$) unutan $\frac{1}{6}$, paydadaki $2$'yi unutan $\frac{4}{3}$ bulur; $3$, $f(2)$ değeridir.

### Soru 3 · Kolay
$f(x) = x^3$ ve $g(x) = 2x + 1$ olduğuna göre $(f \circ g)'(1)$ kaçtır?

A) $6$
B) $18$
C) $27$
D) $54$
E) $81$

**Cevap:** D
**Çözüm:** $(f \circ g)(x) = (2x + 1)^3$, türevi $3(2x + 1)^2 \cdot 2$; $x = 1$'de $3 \cdot 9 \cdot 2 = 54$. İçtekinin türevini unutan $27$ bulur. $6$, sırayı karıştırıp $(g \circ f)'(1) = g'(f(1)) \cdot f'(1) = 2 \cdot 3$ hesaplayanın cevabıdır.

## Orta

### Soru 4 · Orta
$f$ ve $g$ türevlenebilir fonksiyonlar olmak üzere

$f(1) = 4$, $f'(1) = -2$, $g'(1) = 5$, $g'(4) = 3$

veriliyor. Buna göre $(g \circ f)'(1)$ kaçtır?

A) $-10$
B) $-6$
C) $-2$
D) $6$
E) $12$

**Cevap:** B
**Çözüm:** Önce $f$ uygulanır: $(g \circ f)'(1) = g'\big(f(1)\big) \cdot f'(1) = g'(4) \cdot (-2) = 3 \cdot (-2) = -6$. Dıştaki türevi $x = 1$'de alan $g'(1) \cdot f'(1) = -10$ bulur.

### Soru 5 · Orta
$f(x) = \dfrac{1}{(x^2 + 3)^2}$ olduğuna göre $f'(1)$ kaçtır?

A) $-\frac{1}{16}$
B) $-\frac{1}{32}$
C) $\frac{1}{32}$
D) $\frac{1}{16}$
E) $\frac{1}{4}$

**Cevap:** A
**Çözüm:** $f(x) = (x^2 + 3)^{-2}$, $f'(x) = -2(x^2 + 3)^{-3} \cdot 2x = \frac{-4x}{(x^2 + 3)^3}$; $f'(1) = \frac{-4}{64} = -\frac{1}{16}$. İçtekinin türevini ($2x$) unutan $-\frac{2}{64} = -\frac{1}{32}$ bulur; eksi üssü kaybeden pozitif bir sonuç bulur.

### Soru 6 · Orta
$f$ türevlenebilir bir fonksiyon olmak üzere her $x$ gerçek sayısı için

$$f(3x + 1) = x^2 + 4x$$

eşitliği sağlanıyor. Buna göre $f'(7)$ kaçtır?

A) $\frac{4}{3}$
B) $2$
C) $\frac{8}{3}$
D) $6$
E) $8$

**Cevap:** C
**Çözüm:** İki tarafın türevi: $3f'(3x + 1) = 2x + 4$. $3x + 1 = 7$ için $x = 2$: $3f'(7) = 8$, $f'(7) = \frac{8}{3}$. İçtekinin türevi olan $3$'e bölmeyi unutan $8$ bulur; $x = 7$ yazan $\frac{18}{3} = 6$ bulur.

### Soru 7 · Orta
$f$ türevlenebilir bir fonksiyon, $f'(2) = 5$ ve $f'(4) = 3$'tür. $h(x) = f(x^2)$ olduğuna göre $h'(2)$ kaçtır?

A) $3$
B) $6$
C) $10$
D) $12$
E) $20$

**Cevap:** D
**Çözüm:** $h'(x) = f'(x^2) \cdot 2x$; $h'(2) = f'(4) \cdot 4 = 12$. Dış türevi $x = 2$'de alan $f'(2) \cdot 4 = 20$, içtekinin türevini unutan $3$ bulur.

## ÖSYM tarzı

### Soru 8 · ÖSYM tarzı
Aşağıda $y = f(x)$ fonksiyonunun grafiği ve bu grafiğe $x = 1$ apsisli noktada çizilen $d$ teğet doğrusu verilmiştir.

![Koordinat düzleminde yukarı doğru açılan mavi y = f(x) eğrisi. Eğriye (1, 2) noktasında kırmızı d teğeti çizilmiş; d doğrusu y eksenini 4'te, x eksenini 2'de kesiyor.](gorsel/ayt-matematik/18-04-soru8.svg "f(1) değerini grafikten, f′(1) değerini d doğrusunun eğiminden oku.")

$h(x) = \big(f(x)\big)^2$ olduğuna göre $h'(1)$ kaçtır?

A) $-8$
B) $-4$
C) $-2$
D) $4$
E) $8$

**Cevap:** A
**Çözüm:** Grafikten $f(1) = 2$. Teğet $(0, 4)$ ve $(2, 0)$ noktalarından geçer, eğimi $-2$: $f'(1) = -2$. $h'(x) = 2f(x) \cdot f'(x)$, $h'(1) = 2 \cdot 2 \cdot (-2) = -8$. İçtekinin türevini unutan $2f(1) = 4$, $f(1)$ ile çarpmayı unutan $-4$ bulur.

### Soru 9 · ÖSYM tarzı
Kare biçimindeki ince bir metal levha ısıtıldığında genleşmektedir. Levhanın bir kenarı $10$ cm olduğu anda kenar uzunluğu dakikada $0{,}2$ cm artmaktadır.

Buna göre bu anda levhanın alanı dakikada kaç cm² artmaktadır?

A) $0{,}04$
B) $0{,}2$
C) $0{,}4$
D) $2$
E) $4$

**Cevap:** E
**Çözüm:** Alan $A = a^2$ ve kenar $a$ zamana bağlı: $\frac{dA}{dt} = \frac{dA}{da} \cdot \frac{da}{dt} = 2a \cdot 0{,}2 = 2 \cdot 10 \cdot 0{,}2 = 4$. Kenarın değişim hızının karesini alan $0{,}04$, $2a$ yerine $a$ yazan $2$, yalnızca $2 \cdot 0{,}2$ hesaplayan $0{,}4$ bulur.

### Soru 10 · ÖSYM tarzı
Bir $f$ fonksiyonu yalnızca pozitif sayılarda tanımlıdır ve türevi her $x > 0$ için

$$f'(x) = \frac{1}{x}$$

kuralıyla veriliyor. $h(x) = f(x^2 + 1)$ olduğuna göre $h'(3)$ kaçtır?

A) $\frac{1}{10}$
B) $\frac{1}{3}$
C) $\frac{3}{5}$
D) $2$
E) $6$

**Cevap:** C
**Çözüm:** $h'(x) = f'(x^2 + 1) \cdot 2x = \frac{2x}{x^2 + 1}$; $h'(3) = \frac{6}{10} = \frac{3}{5}$. İçtekinin türevini unutan $\frac{1}{10}$; dış türevi $3$'te alan $\frac{1}{3}$ ya da $\frac{1}{3} \cdot 6 = 2$ bulur.

### Soru 11 · ÖSYM tarzı
$g$ pozitif değerli, türevlenebilir bir fonksiyondur ve $f(x) = \sqrt{g(x)}$ biçiminde tanımlanıyor. $g(3) = 16$ ve $g'(3) = 8$ olduğuna göre $f'(3)$ kaçtır?

A) $\frac{1}{2}$
B) $1$
C) $2$
D) $4$
E) $8$

**Cevap:** B
**Çözüm:** $f'(x) = \frac{g'(x)}{2\sqrt{g(x)}}$; $f'(3) = \frac{8}{2 \cdot 4} = 1$. Paydadaki $2$'yi unutan $2$ bulur; $4$, $f(3) = \sqrt{16}$ değeridir; $\frac{1}{2}$, kökü almadan $\frac{g'}{g}$ hesaplayanın sonucudur.

### Soru 12 · ÖSYM tarzı
Küre biçimindeki bir balon şişirilmektedir. Yarıçapı $r$ olan kürenin hacmi $V = \frac{4}{3}\pi r^3$'tür. Balonun yarıçapı $3$ cm olduğu anda yarıçap saniyede $2$ cm artmaktadır.

Buna göre bu anda balonun hacmi saniyede kaç cm³ artmaktadır?

A) $9\pi$
B) $12\pi$
C) $24\pi$
D) $36\pi$
E) $72\pi$

**Cevap:** E
**Çözüm:** $\frac{dV}{dt} = \frac{dV}{dr} \cdot \frac{dr}{dt} = 4\pi r^2 \cdot 2 = 4\pi \cdot 9 \cdot 2 = 72\pi$. Yarıçapın değişim hızıyla çarpmayı unutan $36\pi$ bulur. Üssü öne indirmeden $\frac{4}{3}\pi \cdot 9 \cdot 2$ yazan $24\pi$ bulur.
