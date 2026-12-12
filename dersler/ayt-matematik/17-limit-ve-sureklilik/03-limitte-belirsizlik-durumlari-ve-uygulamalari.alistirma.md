---
baslik: Limitte Belirsizlik Durumları ve Uygulamaları · Alıştırma
ders: ayt-matematik
soru: 12
guncelleme: 2026-12-12
---
# Alıştırma: Limitte Belirsizlik Durumları ve Uygulamaları

Sorular özgündür ve ÖSYM soru tarzında yazılmıştır. Derse bakmadan çöz.

## Isınma

### Soru 1 · Kolay
$\lim\limits_{x \to 5} \dfrac{x^2 - 25}{x - 5}$ limitinin değeri kaçtır?

A) $0$
B) $5$
C) $10$
D) $20$
E) $25$

**Cevap:** C
**Çözüm:** Yerine yazınca $\frac{0}{0}$. $\frac{(x - 5)(x + 5)}{x - 5} = x + 5$, $x = 5$ için $10$. $0$, $\frac{0}{0}$'ı sıfır sanmaktır; $5$, sadeleşen ifadede yalnızca $x$'i yazmaktır.

### Soru 2 · Kolay
$\lim\limits_{x \to -1} \dfrac{x^2 + 4x + 3}{x + 1}$ limitinin değeri kaçtır?

A) $-2$
B) $0$
C) $1$
D) $2$
E) $4$

**Cevap:** D
**Çözüm:** $x^2 + 4x + 3 = (x + 1)(x + 3)$. Sadeleşince $x + 3$ kalır; $x = -1$ için $2$. $4$, $x + 3$'te $x$ yerine $1$ yazmaktır; $-2$, sonucun işaretini karıştırmaktır.

### Soru 3 · Kolay
$\lim\limits_{x \to 2} \dfrac{x^2 - x - 2}{x^2 - 4}$ limitinin değeri kaçtır?

A) $\frac{3}{4}$
B) $1$
C) $\frac{3}{2}$
D) $2$
E) $3$

**Cevap:** A
**Çözüm:** Pay $(x - 2)(x + 1)$, payda $(x - 2)(x + 2)$. Sadeleşince $\frac{x + 1}{x + 2}$; $x = 2$ için $\frac{3}{4}$. $3$, paydanın kalan çarpanını unutup yalnızca $x + 1$'i hesaplamaktır.

## Orta

### Soru 4 · Orta
$\lim\limits_{x \to 9} \dfrac{x - 9}{\sqrt{x} - 3}$ limitinin değeri kaçtır?

A) $3$
B) $6$
C) $9$
D) $12$
E) $18$

**Cevap:** B
**Çözüm:** Payda $\sqrt{x} - 3$'ün eşleniği $\sqrt{x} + 3$. $x - 9 = (\sqrt{x} - 3)(\sqrt{x} + 3)$ olduğundan kesir $\sqrt{x} + 3$'e sadeleşir; $x = 9$ için $3 + 3 = 6$. $3$, eşlenikteki $+3$'ü unutup yalnızca $\sqrt{9}$ yazmaktır.

### Soru 5 · Orta
$\lim\limits_{x \to -2} \dfrac{x^2 + 5x + 6}{x^2 - 4}$ limitinin değeri kaçtır?

A) $-2$
B) $-1$
C) $-\frac{3}{4}$
D) $-\frac{1}{2}$
E) $-\frac{1}{4}$

**Cevap:** E
**Çözüm:** Pay $(x + 2)(x + 3)$, payda $(x + 2)(x - 2)$. Sadeleşince $\frac{x + 3}{x - 2}$; $x = -2$ için $\frac{1}{-4} = -\frac{1}{4}$. $-\frac{1}{2}$, paydada kalan çarpanı $x - 2$ yerine $x$ alıp $\frac{1}{-2}$ bulmaktır.

### Soru 6 · Orta
$\lim\limits_{x \to 2} \dfrac{x^3 - 8}{x^2 - 4}$ limitinin değeri kaçtır?

A) $3$
B) $4$
C) $6$
D) $8$
E) $12$

**Cevap:** A
**Çözüm:** $x^3 - 8 = (x - 2)(x^2 + 2x + 4)$ ve $x^2 - 4 = (x - 2)(x + 2)$. Sadeleşince $\frac{x^2 + 2x + 4}{x + 2} = \frac{12}{4} = 3$. $12$, paydanın kalan çarpanı $x + 2$'yi unutmaktır; $6$, paydada kalan çarpanı $x + 2$ yerine $x$ alıp $\frac{12}{2}$ yazmaktır.

### Soru 7 · Orta
$\lim\limits_{x \to 3} \dfrac{\sqrt{x + 6} - 3}{x^2 - 9}$ limitinin değeri kaçtır?

A) $\frac{1}{72}$
B) $\frac{1}{54}$
C) $\frac{1}{48}$
D) $\frac{1}{36}$
E) $\frac{1}{6}$

**Cevap:** D
**Çözüm:** Pay ve paydayı $\sqrt{x + 6} + 3$ ile çarp: pay $x + 6 - 9 = x - 3$ olur. Payda $(x - 3)(x + 3)(\sqrt{x + 6} + 3)$. Sadeleşince $\frac{1}{(x + 3)(\sqrt{x + 6} + 3)} = \frac{1}{6 \cdot 6} = \frac{1}{36}$. $\frac{1}{6}$, $x + 3$ çarpanını unutmaktır; $\frac{1}{54}$, eşlenik çarpanında kökü unutup $\sqrt{x + 6} + 3$ yerine $x + 6 = 9$ yazmaktır.

## ÖSYM tarzı

### Soru 8 · ÖSYM tarzı
Düz bir yolda hareket eden bir aracın başlangıç noktasına uzaklığı, $t$ saniye sonunda $s(t) = 3t^2 + 2t$ metredir. Aracın $2$. saniye ile $t$. saniye arasındaki ortalama hızı

$$\frac{s(t) - s(2)}{t - 2} \ \text{m/sn}$$

ile hesaplanır. $t$, $2$'ye yaklaştıkça bu ortalama hız hangi değere yaklaşır?

A) $12$
B) $14$
C) $16$
D) $18$
E) $20$

**Cevap:** B
**Çözüm:** $s(2) = 12 + 4 = 16$. $\frac{3t^2 + 2t - 16}{t - 2}$ limitinde $t = 2$ için $\frac{0}{0}$. $3t^2 + 2t - 16 = (t - 2)(3t + 8)$, sadeleşince $3t + 8 \to 14$. $16$, $s(2)$'nin kendisidir; ortalama hız değil konumdur.

### Soru 9 · ÖSYM tarzı
$a$ ve $b$ gerçek sayılar olmak üzere

$$\lim_{x \to 2} \frac{x^2 + ax + b}{x - 2} = 7$$

olduğuna göre $a - b$ farkı kaçtır?

A) $3$
B) $7$
C) $10$
D) $12$
E) $13$

**Cevap:** E
**Çözüm:** Limit bir gerçek sayı ve payda $2$'de sıfır olduğundan pay $(x - 2)(x + c)$ biçimindedir. Limit $2 + c = 7$, yani $c = 5$: $x^2 + 3x - 10$. $a = 3$, $b = -10$, $a - b = 13$. $7$ limitin kendisi, $3$ yalnızca $a$'dır; $10$, yalnızca $-b$'yi yazıp $a$'yı unutmaktır.

### Soru 10 · ÖSYM tarzı
$b$ ve $c$ gerçek sayılar olmak üzere $f(x) = \dfrac{x^2 + bx + c}{x - 3}$ fonksiyonunun grafiği aşağıda verilmiştir.

![Koordinat düzleminde yükselen bir doğru. x eksenini −2'de, y eksenini 2'de kesiyor. (3, 5) noktasında içi boş bir daire var; buradan eksenlere kesikli çizgiler iniyor.](gorsel/ayt-matematik/17-03-soru10.svg "Boş nokta, f'nin tanımsız olduğu x = 3'tür.")

Buna göre $b + c$ toplamı kaçtır?

A) $-11$
B) $-9$
C) $-7$
D) $-5$
E) $1$

**Cevap:** C
**Çözüm:** Grafik, $x = 3$ dışında $y = x + 2$ doğrusudur. $x \ne 3$ için $\frac{x^2 + bx + c}{x - 3} = x + 2$, yani $x^2 + bx + c = (x - 3)(x + 2) = x^2 - x - 6$. $b = -1$, $c = -6$, toplam $-7$. Çarpanları $(x + 3)(x - 2)$ diye ters işaretle yazan $x^2 + x - 6$ ve $-5$ bulur.

### Soru 11 · ÖSYM tarzı
$a$ bir gerçek sayı olmak üzere

$$f(x) = \begin{cases} \dfrac{x^2 - 4}{x - 2}, & x < 2 \\[2mm] ax + 1, & x \ge 2 \end{cases}$$

fonksiyonu veriliyor. $\lim\limits_{x \to 2} f(x)$ limiti var olduğuna göre $a$ kaçtır?

A) $\frac{3}{2}$
B) $2$
C) $\frac{5}{2}$
D) $3$
E) $4$

**Cevap:** A
**Çözüm:** Soldan limit: $\frac{(x - 2)(x + 2)}{x - 2} = x + 2 \to 4$. Sağdan limit: $2a + 1$. Limit var olduğundan $2a + 1 = 4$, $a = \frac{3}{2}$. $4$, soldan limitin kendisidir; $2$, $+1$'i unutup $2a = 4$ çözmektir.

### Soru 12 · ÖSYM tarzı
$P(x)$, başkatsayısı $1$ olan ikinci dereceden bir polinomdur.

$$\lim_{x \to 1} \frac{P(x)}{x - 1} = 5$$

olduğuna göre $P(3)$ kaçtır?

A) $6$
B) $8$
C) $10$
D) $12$
E) $14$

**Cevap:** E
**Çözüm:** Limit bir gerçek sayı ve payda $1$'de sıfır olduğundan $P(1) = 0$; $P(x) = (x - 1)(x + c)$. Limit $1 + c = 5$, $c = 4$. $P(3) = 2 \cdot 7 = 14$. $10$, $P(x) = 5(x - 1)$ alıp polinomun ikinci dereceden olduğunu unutmaktır; $12$, limiti $2 + c = 5$ diye kurup $c = 3$ bulmaktır.
