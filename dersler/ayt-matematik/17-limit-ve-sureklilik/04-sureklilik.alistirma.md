---
baslik: Süreklilik · Alıştırma
ders: ayt-matematik
soru: 12
guncelleme: 2026-12-12
---
# Alıştırma: Süreklilik

Sorular özgündür ve ÖSYM soru tarzında yazılmıştır. Derse bakmadan çöz.

## Isınma

### Soru 1 · Kolay
Aşağıdaki fonksiyonlardan hangisi her $x$ gerçek sayısı için süreklidir?

A) $f(x) = \dfrac{x + 2}{x^2 + 1}$
B) $f(x) = \dfrac{x}{x^2 - 1}$
C) $f(x) = \dfrac{x^2}{x - 5}$
D) $f(x) = \dfrac{3}{x}$
E) $f(x) = \dfrac{x + 1}{x^2 + 2x}$

**Cevap:** A
**Çözüm:** A'da payda $x^2 + 1 \ge 1$, hiç sıfır olmaz; fonksiyon $\mathbb{R}$'de süreklidir. B'de payda $\pm 1$'de, C'de $5$'te, D'de $0$'da, E'de $0$ ve $-2$'de sıfırdır; bu noktalarda fonksiyonlar tanımsızdır.

### Soru 2 · Kolay
$f(x) = \dfrac{x + 3}{x^2 - 5x + 6}$ fonksiyonunun sürekli olduğu en geniş küme aşağıdakilerden hangisidir?

A) $\mathbb{R} - \{2\}$
B) $\mathbb{R} - \{-3, -2\}$
C) $\mathbb{R} - \{2, 3\}$
D) $\mathbb{R} - \{-3, 2, 3\}$
E) $\mathbb{R}$

**Cevap:** C
**Çözüm:** $x^2 - 5x + 6 = (x - 2)(x - 3)$; payda $2$ ve $3$'te sıfırdır. En geniş küme $\mathbb{R} - \{2, 3\}$. Payı sıfır yapan $-3$'te fonksiyon tanımlıdır ($f(-3) = 0$); D bu noktayı gereksiz yere çıkarır.

### Soru 3 · Kolay
$$f(x) = \begin{cases} x^2 + 1, & x < 2 \\ ax - 3, & x \ge 2 \end{cases}$$

fonksiyonu her $x$ gerçek sayısı için sürekli olduğuna göre $a$ kaçtır?

A) $1$
B) $2$
C) $3$
D) $4$
E) $5$

**Cevap:** D
**Çözüm:** Soldan limit $4 + 1 = 5$, sağdan limit ve $f(2)$: $2a - 3$. $2a - 3 = 5$, $a = 4$. $5$, soldan limitin kendisidir; $1$, $-3$'ü $+3$ alıp $2a + 3 = 5$ çözmektir.

## Orta

### Soru 4 · Orta
$[-3, 5]$ aralığında tanımlı $f$ fonksiyonunun grafiği aşağıda verilmiştir.

![Koordinat düzleminde parçalı bir grafik. (−3, 0) dolu noktasından (−1, 2) boş noktasına çıkan doğru parçası. (−1, −1) dolu noktasından başlayıp (2, 2)'ye çıkan doğru parçası; bu parça üzerinde (1, 1) boş nokta, (1, 3) ise ayrı bir dolu nokta. (2, 2)'den (3, 1) boş noktasına inen doğru parçası. (3, 3) dolu noktasından (5, 3) dolu noktasına yatay doğru parçası.](gorsel/ayt-matematik/17-04-soru4.svg "Her kopma, boş nokta ve köşe için kalemi kaldırman gerekip gerekmediğine bak.")

Buna göre $f$, $(-3, 5)$ aralığındaki kaç $x$ değerinde sürekli değildir?

A) $2$
B) $3$
C) $4$
D) $5$
E) $6$

**Cevap:** B
**Çözüm:** $x = -1$'de soldan limit $2$, sağdan limit $-1$: limit yok. $x = 1$'de limit $1$ ama $f(1) = 3$. $x = 3$'te soldan limit $1$, sağdan limit $3$: limit yok. $x = 2$'deki köşede kalem kalkmaz, orada süreklidir. Toplam $3$ nokta. Köşeyi de sayan $4$, $x = 1$'i atlayan $2$ bulur.

### Soru 5 · Orta
$$f(x) = \begin{cases} \dfrac{x^2 - 16}{x - 4}, & x \ne 4 \\[2mm] k, & x = 4 \end{cases}$$

fonksiyonu $x = 4$'te sürekli olduğuna göre $k$ kaçtır?

A) $0$
B) $1$
C) $4$
D) $6$
E) $8$

**Cevap:** E
**Çözüm:** $\frac{(x - 4)(x + 4)}{x - 4} = x + 4 \to 8$. Süreklilik için $f(4) = k = 8$. $0$, $\frac{0}{0}$'ı sıfır sanmaktır; $4$, sadeleşen $x + 4$'te yalnızca $x$'i yazmaktır.

### Soru 6 · Orta
$$f(x) = \begin{cases} x + 2, & x < 1 \\ 3, & x = 1 \\ 2x + 3, & x > 1 \end{cases}$$

fonksiyonu için aşağıdaki ifadelerden hangileri doğrudur?

I. $f$, $x = 1$'de soldan süreklidir.

II. $f$, $x = 1$'de sağdan süreklidir.

III. $\lim\limits_{x \to 1} f(x)$ yoktur.

A) Yalnız I
B) Yalnız II
C) I ve III
D) II ve III
E) I, II ve III

**Cevap:** C
**Çözüm:** Soldan limit $1 + 2 = 3 = f(1)$: soldan sürekli (I doğru). Sağdan limit $2 + 3 = 5 \ne 3$: sağdan sürekli değil (II yanlış). Soldan ve sağdan limitler farklı olduğundan limit yoktur (III doğru).

### Soru 7 · Orta
$a$ bir tam sayı olmak üzere

$$f(x) = \frac{x - 1}{x^2 + ax + 9}$$

fonksiyonu her $x$ gerçek sayısı için süreklidir. Buna göre $a$'nın alabileceği kaç farklı değer vardır?

A) $11$
B) $12$
C) $13$
D) $17$
E) $18$

**Cevap:** A
**Çözüm:** Fonksiyonun her yerde sürekli olması için payda hiç sıfır olmamalı: $\Delta = a^2 - 36 < 0$, yani $-6 < a < 6$. Tam sayılar $-5, -4, \ldots, 5$: $11$ tane. $a = \pm 6$'yı da katan $13$ bulur; bu değerlerde payda $(x \pm 3)^2$ olur ve bir kökü vardır.

## ÖSYM tarzı

### Soru 8 · ÖSYM tarzı
$a$ ve $b$ gerçek sayılar olmak üzere

$$f(x) = \begin{cases} x + a, & x < 1 \\ bx^2, & 1 \le x < 2 \\ 2x + 4, & x \ge 2 \end{cases}$$

fonksiyonu her $x$ gerçek sayısı için süreklidir. Buna göre $a + b$ toplamı kaçtır?

A) $2$
B) $3$
C) $4$
D) $5$
E) $6$

**Cevap:** B
**Çözüm:** $x = 2$'de: soldan $4b$, sağdan ve $f(2)$: $8$; $b = 2$. $x = 1$'de: soldan $1 + a$, sağdan ve $f(1)$: $b = 2$; $a = 1$. Toplam $3$. $2$, yalnızca $b$'yi bulup $a$'yı eklemeyi unutmaktır.

### Soru 9 · ÖSYM tarzı
Bir belediye, aylık su faturasını $x$ m³ tüketim için aşağıdaki gibi hesaplıyor:

$$f(x) = \begin{cases} 8x, & 0 \le x \le 10 \\ 12x + c, & x > 10 \end{cases} \quad (\text{TL})$$

Belediye, tüketim $10$ m³'ü az bir miktar aştığında faturanın birden sıçramaması için $f$ fonksiyonunu $x = 10$'da sürekli yapacak $c$ değerini seçmiştir.

Buna göre $15$ m³ su kullanan bir ailenin faturası kaç TL olur?

A) $120$
B) $128$
C) $135$
D) $140$
E) $180$

**Cevap:** D
**Çözüm:** $x = 10$'da $f(10) = 80$, sağdan limit $120 + c$. Süreklilik için $120 + c = 80$, $c = -40$. $f(15) = 180 - 40 = 140$ TL. $180$, $c$'yi hesaba katmamaktır; $120$, bütün tüketimi $8$ TL'den hesaplamaktır.

### Soru 10 · ÖSYM tarzı
$a$ ve $b$ gerçek sayılar olmak üzere

$$f(x) = \begin{cases} \dfrac{x^2 + ax + b}{x - 2}, & x \ne 2 \\[2mm] 5, & x = 2 \end{cases}$$

fonksiyonu her $x$ gerçek sayısı için süreklidir. Buna göre $a - b$ farkı kaçtır?

A) $-5$
B) $1$
C) $5$
D) $6$
E) $7$

**Cevap:** E
**Çözüm:** $x = 2$'de limit $5$ (bir gerçek sayı) ve payda sıfır; pay $(x - 2)(x + c)$ biçiminde olmalı. Limit $2 + c = 5$, $c = 3$: $x^2 + x - 6$. $a = 1$, $b = -6$, $a - b = 7$. $-5$, $a + b$'dir; $1$ yalnızca $a$'dır.

### Soru 11 · ÖSYM tarzı
$m$ bir gerçek sayı olmak üzere

$$f(x) = \frac{x + 1}{x^2 - 2x + m}$$

fonksiyonunun sürekli olduğu en geniş küme $\mathbb{R} - \{k\}$ biçimindedir.

Buna göre $m + k$ toplamı kaçtır?

A) $1$
B) $2$
C) $3$
D) $4$
E) $5$

**Cevap:** B
**Çözüm:** Kümeden tek bir nokta çıktığına göre paydanın tek (çift katlı) kökü vardır: $\Delta = 4 - 4m = 0$, $m = 1$. Payda $(x - 1)^2$, kök $k = 1$. $m + k = 2$. Yalnızca $m$'yi yazan $1$ bulur.

### Soru 12 · ÖSYM tarzı
$$f(x) = \begin{cases} 1, & x < 1 \\ 3, & x \ge 1 \end{cases} \qquad g(x) = x - 1$$

fonksiyonları veriliyor. $h(x) = f(x) \cdot g(x)$ olmak üzere aşağıdaki ifadelerden hangileri doğrudur?

I. $f$, $x = 1$'de sürekli değildir.

II. $g$, $x = 1$'de süreklidir.

III. $h$, $x = 1$'de süreklidir.

A) Yalnız I
B) Yalnız II
C) I ve II
D) II ve III
E) I, II ve III

**Cevap:** E
**Çözüm:** $f$'nin soldan limiti $1$, sağdan limiti $3$: limit yok, I doğru. $g$ polinomdur, II doğru. $h(x) = x - 1$ ($x < 1$), $h(x) = 3x - 3$ ($x \ge 1$); soldan limit $0$, sağdan limit $0$, $h(1) = 0$: III doğru. "Süreksiz bir fonksiyonla çarpım süreksizdir" diye düşünen C'yi seçer; $g(1) = 0$ olduğu için sıçrama sıfırla çarpılıp kaybolur.
