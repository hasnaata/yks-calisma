---
baslik: 10 ve e tabanında Logaritma Fonksiyonu · Alıştırma
ders: ayt-matematik
soru: 12
guncelleme: 2026-12-12
---
# Alıştırma: 10 ve e tabanında Logaritma Fonksiyonu

Sorular özgündür ve ÖSYM soru tarzında yazılmıştır. Derse bakmadan çöz.

## Isınma

### Soru 1 · Kolay
$$\log 10\,000 - \log 0{,}1$$

işleminin sonucu kaçtır?

A) $-5$
B) $3$
C) $4$
D) $5$
E) $10$

**Cevap:** D
**Çözüm:** $10\,000 = 10^4$ olduğundan $\log 10\,000 = 4$; $0{,}1 = 10^{-1}$ olduğundan $\log 0{,}1 = -1$. Sonuç $4 - (-1) = 5$. $\log 0{,}1$'i $1$ alan $3$, iki değerin de işaretini ters çeviren $-5$ bulur.

### Soru 2 · Kolay
$$\ln \sqrt{e} + \log 100$$

işleminin sonucu kaçtır?

A) $\frac{3}{2}$
B) $2$
C) $\frac{5}{2}$
D) $3$
E) $4$

**Cevap:** C
**Çözüm:** $\sqrt{e} = e^{1/2}$ olduğundan $\ln\sqrt{e} = \frac{1}{2}$; $\log 100 = 2$. Toplam $\frac{5}{2}$. $\ln\sqrt{e}$'yi $1$ alan $3$, $\log 100$'ü $1$ alan $\frac{3}{2}$ bulur.

### Soru 3 · Kolay
$\log x = -2$ olduğuna göre $x$ kaçtır?

A) $0{,}01$
B) $0{,}02$
C) $0{,}2$
D) $20$
E) $100$

**Cevap:** A
**Çözüm:** Tanıma göre $x = 10^{-2} = \frac{1}{100} = 0{,}01$. $100$, eksi üssü görmemektir; $0{,}2$ ve $20$, $10$ ile $-2$'yi çarpmaya ya da bölmeye çalışmaktan gelir.

## Orta

### Soru 4 · Orta
$f(x) = \ln(x - 2) + 1$ olduğuna göre $f^{-1}(x)$ aşağıdakilerden hangisidir?

A) $e^{x-1} + 2$
B) $e^{x+1} + 2$
C) $e^{x-2} + 1$
D) $e^{x+1} - 2$
E) $e^{x-1} - 2$

**Cevap:** A
**Çözüm:** $y - 1 = \ln(x - 2)$, $x - 2 = e^{y-1}$, $x = e^{y-1} + 2$. Kontrol: $f(3) = \ln 1 + 1 = 1$ ve $e^{0} + 2 = 3$. C, sayıların yerini değiştirmek; E, $2$'yi karşıya geçirirken işaretini değiştirmemektir.

### Soru 5 · Orta
$$f(x) = \log(9 - x^2) + \ln(x + 1)$$

fonksiyonunun tanım kümesinde kaç tam sayı vardır?

A) 2
B) 3
C) 4
D) 5
E) 6

**Cevap:** B
**Çözüm:** $9 - x^2 > 0 \iff -3 < x < 3$ ve $x + 1 > 0 \iff x > -1$. İki koşul birlikte sağlanmalı: $-1 < x < 3$. Tam sayılar $0, 1, 2$, yani 3 tane. Yalnızca ilk terime bakan $-2, \dots, 2$'yi sayıp 5 bulur; $-1$'i de katan 4 bulur.

### Soru 6 · Orta
$$a = \ln 10, \qquad b = \log 0{,}5, \qquad c = \log 2000$$

sayıları için aşağıdaki sıralamalardan hangisi doğrudur?

A) $a < b < c$
B) $a < c < b$
C) $b < a < c$
D) $b < c < a$
E) $c < a < b$

**Cevap:** C
**Çözüm:** $e^2 \approx 7{,}39 < 10 < e^3 \approx 20{,}1$ olduğundan $2 < a < 3$. $0{,}1 < 0{,}5 < 1$ olduğundan $-1 < b < 0$. $1000 < 2000 < 10\,000$ olduğundan $3 < c < 4$. Sıra $b < a < c$. $\ln 10$'u $\log 10000$ kadar büyük sanan ya da $b$'yi pozitif sanan öbür sıralamalara gider.

### Soru 7 · Orta
$3 < \log x < 4$ eşitsizliğini sağlayan kaç farklı $x$ tam sayısı vardır?

A) $999$
B) $8999$
C) $9000$
D) $9001$
E) $9999$

**Cevap:** B
**Çözüm:** Onluk logaritma artan olduğundan $10^3 < x < 10^4$, yani $1000 < x < 10\,000$. Tam sayılar $1001, 1002, \dots, 9999$: $9999 - 1001 + 1 = 8999$ tane. Uçları da sayan $9001$, yalnızca birini sayan $9000$ bulur.

## ÖSYM tarzı

### Soru 8 · ÖSYM tarzı
Bir çözeltinin pH değeri, hidrojen iyonu derişimi $[\mathrm{H}^+]$ (mol/L) olmak üzere

$$\mathrm{pH} = -\log\,[\mathrm{H}^+]$$

formülüyle hesaplanır. Bir laboratuvarda A çözeltisinin pH değeri $3$, B çözeltisinin pH değeri $5$ olarak ölçülmüştür.

Buna göre A çözeltisinin hidrojen iyonu derişimi, B çözeltisininkinin kaç katıdır?

A) $\frac{5}{3}$
B) $2$
C) $10$
D) $100$
E) $1000$

**Cevap:** D
**Çözüm:** $-\log[\mathrm{H}^+] = 3$ ise $[\mathrm{H}^+]_A = 10^{-3}$; $-\log[\mathrm{H}^+] = 5$ ise $[\mathrm{H}^+]_B = 10^{-5}$. Oran $\frac{10^{-3}}{10^{-5}} = 10^2 = 100$. pH farkını ($2$) oran sanan B'yi, pH değerlerini oranlayan A'yı seçer.

### Soru 9 · ÖSYM tarzı
Bir sesin desibel (dB) cinsinden düzeyi, sesin şiddeti $I$ ve duyulabilen en zayıf sesin şiddeti $I_0$ olmak üzere

$$L = 10 \cdot \log\frac{I}{I_0}$$

formülüyle hesaplanır. Bir kütüphanede ölçülen ses düzeyi $30$ dB, bir konserde ölçülen ses düzeyi $110$ dB'dir.

Buna göre konserdeki sesin şiddeti, kütüphanedekinin kaç katıdır?

A) $8$
B) $80$
C) $10^{8}$
D) $10^{11}$
E) $10^{14}$

**Cevap:** C
**Çözüm:** $10 \log\frac{I}{I_0} = 30$ ise $\log\frac{I}{I_0} = 3$, $I_k = 10^3 I_0$. Aynı yolla $I_c = 10^{11} I_0$. Oran $\frac{10^{11}}{10^3} = 10^8$. Desibel farkını ($80$) oran sanan B'yi, kütüphanedeki şiddeti hesaba katmayan D'yi seçer.

### Soru 10 · ÖSYM tarzı
Bir laboratuvarda bir bakteri kültüründeki bakteri sayısı, başlangıçtaki sayı $N_0$ ve $t$ saat cinsinden süre olmak üzere

$$N(t) = N_0 \cdot e^{0{,}4t}$$

kuralına göre artmaktadır.

Bakteri sayısının başlangıçtakinin 3 katına çıkması kaç saat sürer? ($\ln 3 \approx 1{,}1$ alınız.)

A) $0{,}36$
B) $0{,}44$
C) $1{,}1$
D) $1{,}5$
E) $2{,}75$

**Cevap:** E
**Çözüm:** $N_0 \cdot e^{0{,}4t} = 3N_0$ ise $e^{0{,}4t} = 3$, tanıma göre $0{,}4t = \ln 3 \approx 1{,}1$ ve $t \approx \frac{1{,}1}{0{,}4} = 2{,}75$ saat. $0{,}44$, bölmek yerine çarpmak; $1{,}1$, $0{,}4$'e bölmeyi unutmaktır.

### Soru 11 · ÖSYM tarzı
$f(x) = \log x$ ve $g(x) = \ln x$ fonksiyonları veriliyor.

I. $x > 1$ ise $g(x) > f(x)$'tir.
II. $0 < x < 1$ ise $g(x) > f(x)$'tir.
III. $f(x) = g(x)$ eşitliğini sağlayan tek $x$ değeri $1$'dir.

ifadelerinden hangileri doğrudur?

A) Yalnız I
B) Yalnız III
C) I ve II
D) I ve III
E) II ve III

**Cevap:** D
**Çözüm:** İki taban da $1$'den büyük ve $e < 10$; taban büyüdükçe kol x eksenine yaklaşır. $x > 1$ iken iki değer de pozitif, $\ln x$ daha büyük: I doğru. $0 < x < 1$ iken iki değer de negatif ve $\ln x$ x ekseninden daha uzak, yani daha küçük: II yanlış. İki grafik yalnızca $(1, 0)$'da kesişir: III doğru.

### Soru 12 · ÖSYM tarzı
Bir uygulama mağazası, oyunların popülerlik puanını indirilme sayısı $N$ olmak üzere

$$P = \log N$$

formülüyle hesaplamaktadır. A oyununun puanı $4{,}5$, B oyununun puanı $6$'dır.

Buna göre B oyununun indirilme sayısı, A oyununkinin kaç katıdır?

A) $1{,}5$
B) $3$
C) $15$
D) $20$
E) $10\sqrt{10}$

**Cevap:** E
**Çözüm:** $N_A = 10^{4{,}5}$ ve $N_B = 10^6$. Oran $\frac{10^6}{10^{4{,}5}} = 10^{1{,}5} = 10 \cdot 10^{0{,}5} = 10\sqrt{10}$, yaklaşık $31{,}6$. Puan farkını ($1{,}5$) oran sanan A'yı, $10 \cdot 1{,}5$ yapan C'yi seçer.
