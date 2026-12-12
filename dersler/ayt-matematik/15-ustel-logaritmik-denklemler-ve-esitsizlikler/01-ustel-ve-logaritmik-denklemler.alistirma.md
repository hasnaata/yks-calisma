---
baslik: Üstel ve Logaritmik Denklemler · Alıştırma
ders: ayt-matematik
soru: 12
guncelleme: 2026-12-12
---
# Alıştırma: Üstel ve Logaritmik Denklemler

Sorular özgündür ve ÖSYM soru tarzında yazılmıştır. Derse bakmadan çöz.

## Isınma

### Soru 1 · Kolay
$2^{x+3} = 32$ denklemini sağlayan $x$ değeri kaçtır?

A) $2$
B) $3$
C) $4$
D) $5$
E) $8$

**Cevap:** A
**Çözüm:** $32 = 2^5$ olduğundan $x + 3 = 5$, $x = 2$. $5$, üssü $x$'in kendisi sanmaktır; $8$, $32$'yi $4$'e bölerek bulunur.

### Soru 2 · Kolay
$\log_5 (2x + 3) = 2$ denklemini sağlayan $x$ değeri kaçtır?

A) $1$
B) $7$
C) $9$
D) $11$
E) $13$

**Cevap:** D
**Çözüm:** Tanımdan $2x + 3 = 5^2 = 25$, $x = 11$. Koşul: $2 \cdot 11 + 3 = 25 > 0$. $2x + 3 = 5$ yazıp üssü unutan $1$, $2x + 3 = 2^5$ diye tabanı karıştıran $x = 14{,}5$ bulur.

### Soru 3 · Kolay
$3^{2x} = 7$ olduğuna göre $x$ aşağıdakilerden hangisine eşittir?

A) $\log_7 9$
B) $\log_9 7$
C) $\log_3 7$
D) $2\log_3 7$
E) $\log_7 3$

**Cevap:** B
**Çözüm:** $3^{2x} = 9^x = 7$ ise $x = \log_9 7$. Aynı sonuç $2x = \log_3 7$, $x = \frac{1}{2}\log_3 7 = \log_9 7$ biçiminde de bulunur. C, $2x$'i $x$ sanmak; D, $2$'ye bölmek yerine çarpmaktır.

## Orta

### Soru 4 · Orta
$2^{x+1} + 2^x + 2^{x-1} = 56$ denklemini sağlayan $x$ değeri kaçtır?

A) $2$
B) $3$
C) $4$
D) $5$
E) $6$

**Cevap:** C
**Çözüm:** $2^x$ ortak çarpan: $2^x\left(2 + 1 + \frac{1}{2}\right) = \frac{7}{2} \cdot 2^x = 56$, $2^x = 16$, $x = 4$. Kontrol: $32 + 16 + 8 = 56$. $2^{x-1}$'i $2^x$ ile aynı sayan $3 \cdot 2^x = 56$ yazar ve tam sayı bulamaz; $2^x = 16$'yı bulup $x = 16$ sanmak da sık yapılan bir hatadır.

### Soru 5 · Orta
$\log_2 (x + 6) - \log_2 (x - 1) = 3$ denklemini sağlayan $x$ değeri kaçtır?

A) $-2$
B) $\dfrac{1}{2}$
C) $1$
D) $\dfrac{3}{2}$
E) $2$

**Cevap:** E
**Çözüm:** Bölüm kuralıyla $\log_2 \dfrac{x + 6}{x - 1} = 3$, yani $x + 6 = 8(x - 1)$, $7x = 14$, $x = 2$. Koşul: $x + 6 = 8 > 0$ ve $x - 1 = 1 > 0$. $x = 1$ seçeneği $\log_2 0$ yapar, tanımsızdır.

### Soru 6 · Orta
$\log_{x-2} (2x + 11) = 2$ denkleminin çözüm kümesi aşağıdakilerden hangisidir?

A) $\{-1\}$
B) $\{7\}$
C) $\{-1, 7\}$
D) $\{1, 7\}$
E) $\varnothing$

**Cevap:** B
**Çözüm:** $(x - 2)^2 = 2x + 11$, $x^2 - 6x - 7 = 0$, kökler $7$ ve $-1$. $x = -1$ için taban $-3$ olur, atılır. $x = 7$ için taban $5$, içerik $25$; uygun. Taban koşulunu kontrol etmeyen C'yi işaretler.

### Soru 7 · Orta
$2^x \cdot 5^{x+1} = 500$ denklemini sağlayan $x$ değeri kaçtır?

A) $2$
B) $3$
C) $4$
D) $5$
E) $10$

**Cevap:** A
**Çözüm:** $5^{x+1} = 5 \cdot 5^x$ olduğundan $5 \cdot (2 \cdot 5)^x = 5 \cdot 10^x = 500$, $10^x = 100$, $x = 2$. Fazladan gelen $5$ çarpanını unutan $10^x = 500$ yazar; bu denklemin tam sayı kökü yoktur.

## ÖSYM tarzı

### Soru 8 · ÖSYM tarzı
$4^x - 10 \cdot 2^x + 16 = 0$ denkleminin köklerinin toplamı kaçtır?

A) $1$
B) $2$
C) $3$
D) $4$
E) $10$

**Cevap:** D
**Çözüm:** $2^x = t$ için $t^2 - 10t + 16 = 0$, $t = 2$ ya da $t = 8$. $2^x = 2$ ise $x = 1$, $2^x = 8$ ise $x = 3$; toplam $4$. $10$, $t$ değerlerinin toplamıdır; soru $x$ değerlerini istiyor.

### Soru 9 · ÖSYM tarzı
$$(\log_3 x)^2 - \log_3 x^3 + 2 = 0$$

denkleminin köklerinin çarpımı kaçtır?

A) $3$
B) $6$
C) $9$
D) $12$
E) $27$

**Cevap:** E
**Çözüm:** Üs kuralıyla $\log_3 x^3 = 3\log_3 x$. $\log_3 x = t$ için $t^2 - 3t + 2 = 0$, $t = 1$ ya da $t = 2$; kökler $x = 3$ ve $x = 9$. Çarpım $27$. $12$ köklerin toplamıdır; $\log_3 x^3$'ü $(\log_3 x)^3$ sanan denklemi kuramaz.

### Soru 10 · ÖSYM tarzı
Bir ilacın kandaki miktarı, alındıktan $t$ saat sonra

$$M(t) = 80 \cdot \left(\frac{1}{2}\right)^{t/6} \ \text{mg}$$

formülüyle hesaplanıyor.

Buna göre ilacın kandaki miktarı kaç saat sonra $5$ mg'a iner?

A) $4$
B) $16$
C) $24$
D) $30$
E) $48$

**Cevap:** C
**Çözüm:** $80 \cdot \left(\frac{1}{2}\right)^{t/6} = 5$ ise $\left(\frac{1}{2}\right)^{t/6} = \frac{1}{16} = \left(\frac{1}{2}\right)^4$. Üsler eşit: $\frac{t}{6} = 4$, $t = 24$. $4$, üssü $t$ sanmak; $16$ ise $80 \div 5$ oranıdır.

### Soru 11 · ÖSYM tarzı
$e^{2x} - 5e^x + 6 = 0$ denkleminin köklerinin toplamı aşağıdakilerden hangisidir?

A) $\ln 5$
B) $\ln 6$
C) $5$
D) $6$
E) $\ln 2 \cdot \ln 3$

**Cevap:** B
**Çözüm:** $e^x = t$ için $t^2 - 5t + 6 = 0$, $t = 2$ ya da $t = 3$. Kökler $x = \ln 2$ ve $x = \ln 3$, toplam $\ln 2 + \ln 3 = \ln 6$. $5$, $t$ değerlerinin toplamı; $\ln 5$, bu toplamın logaritmasıdır. Logaritmaların toplamı, çarpımın logaritmasıdır.

### Soru 12 · ÖSYM tarzı
$$\log_2 x + \log_4 x + \log_{16} x = 7$$

denklemini sağlayan $x$ değeri kaçtır?

A) $2$
B) $4$
C) $8$
D) $12$
E) $16$

**Cevap:** E
**Çözüm:** Hepsini $2$ tabanına çevir: $\log_4 x = \frac{1}{2}\log_2 x$, $\log_{16} x = \frac{1}{4}\log_2 x$. Toplam $\frac{7}{4}\log_2 x = 7$, $\log_2 x = 4$, $x = 16$. $4$, $\log_2 x$'in değeridir, $x$'in değil.
