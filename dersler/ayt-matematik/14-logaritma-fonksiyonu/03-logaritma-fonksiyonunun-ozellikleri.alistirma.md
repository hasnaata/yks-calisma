---
baslik: Logaritma Fonksiyonunun Özellikleri · Alıştırma
ders: ayt-matematik
soru: 12
guncelleme: 2026-12-12
---
# Alıştırma: Logaritma Fonksiyonunun Özellikleri

Sorular özgündür ve ÖSYM soru tarzında yazılmıştır. Derse bakmadan çöz.

## Isınma

### Soru 1 · Kolay
$\log_4 2 + \log_4 8$ işleminin sonucu kaçtır?

A) $\dfrac{3}{2}$
B) $2$
C) $\dfrac{5}{2}$
D) $3$
E) $4$

**Cevap:** B
**Çözüm:** Çarpım kuralıyla $\log_4 (2 \cdot 8) = \log_4 16 = 2$, çünkü $4^2 = 16$. $\dfrac{3}{2}$ yalnızca $\log_4 8$'in değeridir; $4$, $\log_2 16$ hesaplanarak tabanı karıştırmaktır.

### Soru 2 · Kolay
$\log_2 \dfrac{1}{8} + \log_3 1 + \log_5 5$ işleminin sonucu kaçtır?

A) $-4$
B) $-3$
C) $-2$
D) $-1$
E) $0$

**Cevap:** C
**Çözüm:** $\log_2 2^{-3} = -3$, $\log_3 1 = 0$, $\log_5 5 = 1$. Toplam $-3 + 0 + 1 = -2$. $\log_3 1$'i $1$ sanan $-1$, $\log_5 5$'i $0$ sanan $-3$ bulur.

### Soru 3 · Kolay
$\log_8 4$ kaçtır?

A) $\dfrac{2}{3}$
B) $\dfrac{3}{4}$
C) $\dfrac{4}{3}$
D) $\dfrac{3}{2}$
E) $2$

**Cevap:** A
**Çözüm:** $\log_{2^3} 2^2 = \dfrac{2}{3} \log_2 2 = \dfrac{2}{3}$. Kontrol: $8^{2/3} = (\sqrt[3]{8})^2 = 4$. Üsleri ters koyan $\dfrac{3}{2}$ bulur; bu $\log_4 8$'dir.

## Orta

### Soru 4 · Orta
$\log 2 = a$ olduğuna göre $\log 25$'in $a$ türünden eşiti aşağıdakilerden hangisidir?

A) $2a$
B) $1 - a$
C) $2 - a$
D) $1 - 2a$
E) $2 - 2a$

**Cevap:** E
**Çözüm:** $\log 25 = 2\log 5$ ve $\log 5 = \log \dfrac{10}{2} = 1 - a$. Sonuç $2(1 - a) = 2 - 2a$. $1 - a$ yalnızca $\log 5$'tir; $2 - a$, $2$ çarpanını yalnızca birinci terime dağıtmaktır.

### Soru 5 · Orta
$x$ ve $y$ birden büyük gerçek sayılardır.

$$\log_3 x = 2, \qquad \log_3 y = 5$$

olduğuna göre $\log_x (x \cdot y)$ kaçtır?

A) $2$
B) $\dfrac{5}{2}$
C) $3$
D) $\dfrac{7}{2}$
E) $7$

**Cevap:** D
**Çözüm:** Taban değiştirme ile $\log_x (xy) = \dfrac{\log_3 (xy)}{\log_3 x} = \dfrac{2 + 5}{2} = \dfrac{7}{2}$. $7$, paydaya bölmeyi unutup yalnızca $\log_3 (xy)$ bulmaktır; $\dfrac{5}{2}$ ise $\log_x y$ değeridir, $\log_x x = 1$ eklenmemiştir.

### Soru 6 · Orta
$$\frac{1}{\log_2 30} + \frac{1}{\log_3 30} + \frac{1}{\log_5 30}$$

işleminin sonucu kaçtır?

A) $1$
B) $2$
C) $3$
D) $10$
E) $30$

**Cevap:** A
**Çözüm:** $\dfrac{1}{\log_a b} = \log_b a$ olduğundan toplam $\log_{30} 2 + \log_{30} 3 + \log_{30} 5 = \log_{30} 30 = 1$. Her kesri $1$ sayan $3$, logaritmanın içindeki sayıyı sonuç sanan $30$ bulur.

### Soru 7 · Orta
$$3^{\log_2 5} - 5^{\log_2 3} + 2^{\log_4 49}$$

işleminin sonucu kaçtır?

A) $0$
B) $7$
C) $14$
D) $25$
E) $49$

**Cevap:** B
**Çözüm:** $a^{\log_b c} = c^{\log_b a}$ kuralıyla $3^{\log_2 5} = 5^{\log_2 3}$, ilk iki terim birbirini götürür. $\log_4 49 = \log_{2^2} 7^2 = \log_2 7$, yani $2^{\log_4 49} = 2^{\log_2 7} = 7$. Son terimi $49$ alan, tabandaki üssü hesaba katmamıştır.

## ÖSYM tarzı

### Soru 8 · ÖSYM tarzı
Bir öğrenci, büyük sayıların basamak sayısını hesap makinesi kullanmadan bulmak için logaritma kullanıyor. Elinde yalnızca $\log 2 \approx 0{,}301$ ve $\log 3 \approx 0{,}477$ değerleri var.

Buna göre $6^{10}$ sayısı kaç basamaklıdır?

A) $6$
B) $7$
C) $8$
D) $9$
E) $10$

**Cevap:** C
**Çözüm:** $\log 6^{10} = 10(\log 2 + \log 3) \approx 10 \cdot 0{,}778 = 7{,}78$. Tam kısmı $7$ olduğundan $10^7 < 6^{10} < 10^8$, sayı $8$ basamaklıdır. Tam kısmı doğrudan basamak sayısı sanan $7$ bulur.

### Soru 9 · ÖSYM tarzı
Bir sesin desibel (dB) cinsinden düzeyi

$$L = 10 \cdot \log \frac{I}{I_0}$$

formülüyle hesaplanır. Burada $I$ sesin şiddeti, $I_0$ sabit bir başlangıç şiddetidir.

Bir hoparlörün ses şiddeti $4$ katına çıkarılırsa ses düzeyi yaklaşık kaç dB artar? ($\log 2 \approx 0{,}30$ alınız.)

A) $3$
B) $4$
C) $5$
D) $6$
E) $40$

**Cevap:** D
**Çözüm:** Yeni düzey $10\log \dfrac{4I}{I_0} = 10\log 4 + 10\log\dfrac{I}{I_0}$. Artış $10\log 4 = 10 \cdot 2\log 2 \approx 6$ dB. $3$, şiddet iki katına çıkınca olan artıştır; $40$, $\log 4$'ü $4$ sanmaktır.

### Soru 10 · ÖSYM tarzı
$a$ ve $b$, birden büyük gerçek sayılar olmak üzere $\log_a b = 3$ veriliyor.

Buna göre $\log_{a^2 b} (a \cdot b^2)$ kaçtır?

A) $\dfrac{5}{7}$
B) $1$
C) $\dfrac{6}{5}$
D) $\dfrac{4}{3}$
E) $\dfrac{7}{5}$

**Cevap:** E
**Çözüm:** $a$ tabanına geç: pay $\log_a (ab^2) = 1 + 2 \cdot 3 = 7$, payda $\log_a (a^2 b) = 2 + 3 = 5$. Sonuç $\dfrac{7}{5}$. Kesri ters kuran $\dfrac{5}{7}$ bulur. Kontrol: $a = 2$, $b = 8$ için $\log_{32} 128 = \dfrac{7}{5}$.

### Soru 11 · ÖSYM tarzı
$$\log_2 3 \cdot \log_3 4 \cdot \log_4 5 \cdot \ldots \cdot \log_{63} 64$$

çarpımının sonucu kaçtır?

A) $3$
B) $4$
C) $5$
D) $6$
E) $8$

**Cevap:** D
**Çözüm:** Her logaritmanın içi bir sonrakinin tabanıdır; zincir kuralıyla yalnızca ilk taban ve son içerik kalır: $\log_2 64 = 6$. $8$, $\sqrt{64}$ değeridir; $5$, sonucu $\log_2 32$ yazıp son halkayı kaçırmaktır.

### Soru 12 · ÖSYM tarzı
$\log_3 2 = a$ olduğuna göre $\log_{12} 18$'in $a$ türünden eşiti aşağıdakilerden hangisidir?

A) $\dfrac{a + 2}{2a + 1}$
B) $\dfrac{2a + 1}{a + 2}$
C) $\dfrac{a + 2}{a + 1}$
D) $\dfrac{2a + 1}{a + 1}$
E) $\dfrac{2a + 2}{a + 2}$

**Cevap:** A
**Çözüm:** $3$ tabanına geç: $\log_3 18 = \log_3 (2 \cdot 3^2) = a + 2$ ve $\log_3 12 = \log_3 (2^2 \cdot 3) = 2a + 1$. Sonuç $\dfrac{a + 2}{2a + 1}$. B, kesri ters kurmaktır; C, $\log_3 12$'yi $\log_3 (2 \cdot 3)$ gibi hesaplamaktır.
