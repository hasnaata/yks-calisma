---
baslik: Logaritma Fonksiyonu ve Logaritma Fonksiyonunun Grafiği · Alıştırma
ders: ayt-matematik
soru: 12
guncelleme: 2026-12-12
---
# Alıştırma: Logaritma Fonksiyonu ve Logaritma Fonksiyonunun Grafiği

Sorular özgündür ve ÖSYM soru tarzında yazılmıştır. Derse bakmadan çöz.

## Isınma

### Soru 1 · Kolay
$\log_3 x = -2$ olduğuna göre $x$ kaçtır?

A) $-9$
B) $\frac{1}{9}$
C) $\frac{1}{6}$
D) $6$
E) $9$

**Cevap:** B
**Çözüm:** Tanıma göre $x = 3^{-2} = \frac{1}{9}$. $-9$ ve $9$, negatif üssü sayının işaretine ya da hiç hesaba katmamaktan gelir; $\frac{1}{6}$ ve $6$, üssü çarpan gibi kullanmaktır ($3 \cdot 2$).

### Soru 2 · Kolay
$$\log_2 16 + \log_7 1 - \log_{1/3} 9$$

işleminin sonucu kaçtır?

A) $2$
B) $3$
C) $4$
D) $5$
E) $6$

**Cevap:** E
**Çözüm:** $\log_2 16 = 4$, $\log_7 1 = 0$, $\left(\frac{1}{3}\right)^{-2} = 9$ olduğundan $\log_{1/3} 9 = -2$. Sonuç $4 + 0 - (-2) = 6$. $\log_{1/3} 9$'u $2$ alan $4 - 2 = 2$ bulur; buna ek olarak $\log_7 1$'i $1$ sanan $3$ bulur.

### Soru 3 · Kolay
$f\colon \mathbb{R}^+ \to \mathbb{R}$, $f(x) = \log_4 x$ olduğuna göre $f^{-1}\left(\frac{3}{2}\right)$ kaçtır?

A) $2$
B) $6$
C) $8$
D) $12$
E) $64$

**Cevap:** C
**Çözüm:** $f$'nin tersi $f^{-1}(x) = 4^x$'tir: $4^{3/2} = (\sqrt{4})^3 = 8$. $6$, $4 \cdot \frac{3}{2}$ çarpımıdır; $64$, üssü $3$ almaktır; $2$, yalnızca karekök almaktır.

## Orta

### Soru 4 · Orta
$$f(x) = \log_x(12 + x - x^2)$$

fonksiyonunun tanım kümesinde kaç tam sayı vardır?

A) 2
B) 3
C) 4
D) 5
E) 6

**Cevap:** A
**Çözüm:** İfade pozitif: $12 + x - x^2 > 0 \iff x^2 - x - 12 < 0 \iff (x - 4)(x + 3) < 0 \iff -3 < x < 4$. Taban: $x > 0$ ve $x \ne 1$. Ortak kısım $(0, 4) - \{1\}$; tam sayılar $2$ ve $3$. Taban $\ne 1$'i unutan 3, yalnızca ifadeye bakıp $-2, \dots, 3$'ü sayan 6 bulur.

### Soru 5 · Orta
$f(x) = \log_2(x - 1) + 3$ olduğuna göre $f^{-1}(x)$ aşağıdakilerden hangisidir?

A) $2^{x+3} + 1$
B) $2^{x-3} + 1$
C) $2^{x-3} - 1$
D) $2^{x+1} - 3$
E) $2^{x-1} + 3$

**Cevap:** B
**Çözüm:** $y - 3 = \log_2(x - 1)$, $x - 1 = 2^{y-3}$, $x = 2^{y-3} + 1$. Kontrol: $f(3) = \log_2 2 + 3 = 4$ ve $2^{4-3} + 1 = 3$. A, $3$'ü karşıya geçirirken işaretini değiştirmemek; E, sayıların yerini değiştirmektir.

### Soru 6 · Orta
Aşağıda $f(x) = \log_a(x + b)$ fonksiyonunun grafiği verilmiştir. Grafik $x = -2$ doğrusuna yaklaşmakta ve $(7, 2)$ noktasından geçmektedir.

![Koordinat düzleminde artan mavi bir logaritma eğrisi. Kırmızı kesikli x = −2 dikey doğrusuna yaklaşıyor; (7, 2) noktası işaretli.](gorsel/ayt-matematik/14-01-soru6.svg "Kesikli doğru, içerinin sıfır olduğu x değeridir.")

Buna göre $a + b$ toplamı kaçtır?

A) $3$
B) $4$
C) $5$
D) $6$
E) $7$

**Cevap:** C
**Çözüm:** Asimptot $x + b = 0$ doğrusudur: $-2 + b = 0$, $b = 2$. $f(7) = \log_a 9 = 2$ ise $a^2 = 9$, $a = 3$. Toplam $5$. $b = -2$ alan $\log_a 5 = 2$ yazar ve tam sayı bulamaz; yalnızca $a$'yı ya da $b$'yi yazan $3$ ya da $2$ ile kalır.

### Soru 7 · Orta
$$a = \log_2 10, \qquad b = \log_3 20, \qquad c = \log_{1/2} 3$$

sayıları için aşağıdaki sıralamalardan hangisi doğrudur?

A) $a < b < c$
B) $b < a < c$
C) $c < a < b$
D) $c < b < a$
E) $b < c < a$

**Cevap:** D
**Çözüm:** $2^3 = 8 < 10 < 16 = 2^4$ olduğundan $3 < a < 4$. $3^2 = 9 < 20 < 27 = 3^3$ olduğundan $2 < b < 3$. Taban $1$'den küçük ve $3 > 1$ olduğundan $c < 0$ (aslında $-2 < c < -1$). Sıra $c < b < a$. $c$'yi pozitif sanan seçenekler yanlıştır.

## ÖSYM tarzı

### Soru 8 · ÖSYM tarzı
Aşağıda $f(x) = \log_a x$, $g(x) = \log_b x$ ve $h(x) = \log_c x$ fonksiyonlarının grafikleri verilmiştir.

![Koordinat düzleminde üç eğri, hepsi (1, 0) noktasından geçiyor. Yeşil g ve mavi f artan; x > 1 iken g, f'nin üstünde. Sarı h azalan.](gorsel/ayt-matematik/14-01-soru8.svg "Önce hangi grafiklerin artan, hangisinin azalan olduğuna bak.")

Buna göre $a$, $b$ ve $c$ arasındaki sıralama aşağıdakilerden hangisidir?

A) $a < b < c$
B) $a < c < b$
C) $b < a < c$
D) $c < a < b$
E) $c < b < a$

**Cevap:** E
**Çözüm:** $h$ azalan olduğundan $0 < c < 1$; $f$ ve $g$ artan olduğundan $a, b > 1$. Bu yüzden $c$ en küçüktür. $x > 1$ iken $f$ grafiği x eksenine daha yakın, yani $f$'nin tabanı daha büyüktür: $b < a$. Sıra $c < b < a$. "Üstteki eğrinin tabanı büyüktür" diye düşünen D'yi seçer; $y = 1$ doğrusu önce $g$'yi, sonra $f$'yi keser.

### Soru 9 · ÖSYM tarzı
Bir laboratuvarda bir bakteri kolonisinin $t$ saat sonraki bakteri sayısı

$$N(t) = 125 \cdot 2^t$$

kuralıyla hesaplanmaktadır. Koloninin bakteri sayısının $3000$ olduğu an $t = t_0$ saattir.

Buna göre $t_0$ aşağıdaki aralıkların hangisindedir?

A) $(1, 2)$
B) $(2, 3)$
C) $(3, 4)$
D) $(4, 5)$
E) $(5, 6)$

**Cevap:** D
**Çözüm:** $125 \cdot 2^{t_0} = 3000$ ise $2^{t_0} = 24$, yani $t_0 = \log_2 24$. $2^4 = 16 < 24 < 32 = 2^5$ olduğundan $4 < t_0 < 5$. $3000$'i $125$'e bölmeden $\log_2 3000$'e bakan çok daha büyük bir değer bulur; $24$'ü $2^3 = 8$ ile $16$ arasına koyan C'yi seçer.

### Soru 10 · ÖSYM tarzı
$f(x) = 2^x$ ve $g(x) = \log_2 x$ fonksiyonları veriliyor. $f$ grafiği üzerinde apsisi $3$ olan nokta $A$, $A$ noktasının $y = x$ doğrusuna göre simetriği $B$ noktasıdır.

$B$ noktası $g$ grafiğinin üzerinde olduğuna göre $|AB|$ kaç birimdir?

A) $5\sqrt{2}$
B) $8$
C) $10$
D) $11$
E) $13$

**Cevap:** A
**Çözüm:** $A(3, f(3)) = A(3, 8)$. $y = x$'e göre simetrikte koordinatlar yer değiştirir: $B(8, 3)$ ve gerçekten $g(8) = 3$. $|AB| = \sqrt{(8 - 3)^2 + (3 - 8)^2} = \sqrt{50} = 5\sqrt{2}$. $10$, iki farkı toplamaktır; $11$, koordinatları toplamaktır.

### Soru 11 · ÖSYM tarzı
İki eleme turnuvası düzenleniyor:

- Birinci turnuvada her maçı iki oyuncu oynar ve kazanan bir sonraki tura geçer. $n$ oyunculu turnuvada şampiyon $\log_2 n$ turda belli olur.
- İkinci turnuvada her grupta üç oyuncu yarışır ve yalnızca birinci olan bir sonraki tura geçer. $n$ oyunculu turnuvada şampiyon $\log_3 n$ turda belli olur.

İki turnuvanın tur sayısı eşittir ve ikinci turnuvadaki oyuncu sayısı birincidekinden $65$ fazladır.

Buna göre birinci turnuva kaç oyunculudur?

A) $8$
B) $16$
C) $32$
D) $64$
E) $81$

**Cevap:** B
**Çözüm:** Tur sayısı $k$ olsun. Tanıma göre oyuncu sayıları $2^k$ ve $3^k$'dir; $3^k - 2^k = 65$ olmalı. $k = 3$ için $27 - 8 = 19$, $k = 4$ için $81 - 16 = 65$, $k = 5$ için $243 - 32 = 211$. Demek ki $k = 4$ ve birinci turnuva $16$ oyunculudur. $81$, ikinci turnuvanın oyuncu sayısıdır.

### Soru 12 · ÖSYM tarzı
$f(x) = \log_2 x$ ve $g(x) = \log_{1/2} x$ fonksiyonlarının grafikleri $A$ noktasında kesişmektedir. $x = 8$ doğrusu $f$ grafiğini $B$ noktasında, $g$ grafiğini $C$ noktasında kesmektedir.

Buna göre $ABC$ üçgeninin alanı kaç birimkaredir?

A) $12$
B) $18$
C) $21$
D) $24$
E) $42$

**Cevap:** C
**Çözüm:** İki grafik de $(1, 0)$'dan geçer: $A(1, 0)$. $B(8, \log_2 8) = (8, 3)$, $C(8, \log_{1/2} 8) = (8, -3)$. Taban $|BC| = 6$, $A$'nın $x = 8$ doğrusuna uzaklığı $8 - 1 = 7$. Alan $\frac{6 \cdot 7}{2} = 21$. Yüksekliği $8$ alan $24$, ikiye bölmeyi unutan $42$ bulur.
