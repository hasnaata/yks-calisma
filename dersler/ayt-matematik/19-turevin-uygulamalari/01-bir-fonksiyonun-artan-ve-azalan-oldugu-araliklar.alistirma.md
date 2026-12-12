---
baslik: Bir Fonksiyonun Artan ve Azalan Olduğu Aralıklar · Alıştırma
ders: ayt-matematik
soru: 12
guncelleme: 2026-12-12
---
# Alıştırma: Bir Fonksiyonun Artan ve Azalan Olduğu Aralıklar

Sorular özgündür ve ÖSYM soru tarzında yazılmıştır. Derse bakmadan çöz.

## Isınma

### Soru 1 · Kolay
$f(x) = x^2 - 6x + 1$ fonksiyonunun azalan olduğu en geniş aralık aşağıdakilerden hangisidir?

A) $(-\infty, -3)$
B) $(-\infty, 3)$
C) $(-3, 3)$
D) $(3, \infty)$
E) $(6, \infty)$

**Cevap:** B
**Çözüm:** $f'(x) = 2x - 6$; $x < 3$ iken $f'(x) < 0$, yani $f$, $(-\infty, 3)$'te azalandır. $(3, \infty)$ türevin pozitif olduğu, yani $f$'nin artan olduğu aralıktır; $(-\infty, -3)$ türevin kökünü işaretiyle yanlış alan birinin cevabıdır.

### Soru 2 · Kolay
Aşağıdaki fonksiyonlardan hangisi bütün gerçek sayılarda artandır?

A) $f(x) = x^2 + 1$
B) $f(x) = -x^3 + x$
C) $f(x) = x^3 + 2x - 5$
D) $f(x) = 4 - 3x$
E) $f(x) = x^3 - 3x$

**Cevap:** C
**Çözüm:** $f'(x) = 3x^2 + 2$ her $x$ için pozitiftir, bu yüzden $f$ her yerde artandır. $x^3 - 3x$'in türevi $3x^2 - 3$, $(-1, 1)$'de negatiftir; $x^2 + 1$ negatif sayılarda azalır; $4 - 3x$'in eğimi negatiftir; $-x^3 + x$'in türevi $|x| > \frac{\sqrt{3}}{3}$ için negatiftir.

### Soru 3 · Kolay
$[-4, 6]$ aralığında tanımlı $f$ fonksiyonunun grafiği aşağıda verilmiştir. Grafiğin tepe noktası $x = -2$'de, çukur noktası $x = 3$'tedir.

![Koordinat düzleminde mavi eğri. x = −4'teki uç noktadan başlayıp x = −2'deki tepeye yükseliyor, sonra x = 3'teki çukura iniyor, ardından x = 6'daki uç noktaya kadar yükseliyor. −2 ve 3'ten x eksenine kesikli dikmeler inmiş.](gorsel/ayt-matematik/19-01-soru3.svg "Türevin negatif olduğu yerde eğri soldan sağa iner.")

Buna göre $f'(x) < 0$ eşitsizliğinin çözüm kümesi aşağıdakilerden hangisidir?

A) $(-4, -2)$
B) $(-4, 3)$
C) $(-2, 6)$
D) $(3, 6)$
E) $(-2, 3)$

**Cevap:** E
**Çözüm:** Türev, eğrinin soldan sağa indiği yerde negatiftir; eğri tepeden ($x = -2$) çukura ($x = 3$) kadar iner. $(-4, -2)$ ve $(3, 6)$ eğrinin yükseldiği, yani $f'(x) > 0$ olan aralıklardır. $(-4, 3)$ ve $(-2, 6)$ hem artan hem azalan parça içerir.

## Orta

### Soru 4 · Orta
$f(x) = x + \frac{9}{x}$ fonksiyonu aşağıdaki aralıkların hangisinde azalandır?

A) $(0, 3)$
B) $(3, 9)$
C) $(-\infty, -3)$
D) $(-3, 3)$
E) $(-9, -3)$

**Cevap:** A
**Çözüm:** $f'(x) = 1 - \frac{9}{x^2} = \frac{(x - 3)(x + 3)}{x^2}$; $0 < x^2 < 9$ iken negatiftir, yani $f$, $(-3, 0)$ ve $(0, 3)$'te ayrı ayrı azalandır. $(-3, 3)$ tanımsız olan $x = 0$'ı içerir ve bu aralıkta $f(-1) = -10 < f(1) = 10$ olduğundan $f$ azalan değildir. Öbür üç aralıkta $f'(x) > 0$'dır.

### Soru 5 · Orta
$f(x) = x^3 + (m - 1)x^2 + 3x$ fonksiyonu bütün gerçek sayılarda artan olduğuna göre $m$'nin alabileceği kaç farklı tam sayı değeri vardır?

A) $3$
B) $5$
C) $6$
D) $7$
E) $9$

**Cevap:** D
**Çözüm:** $f'(x) = 3x^2 + 2(m - 1)x + 3 \ge 0$ olmalı: $\Delta = 4(m - 1)^2 - 36 \le 0$, $(m - 1)^2 \le 9$, $-2 \le m \le 4$. Tam sayılar $-2, -1, 0, 1, 2, 3, 4$: $7$ tane. $\Delta < 0$ yazıp uçları atan $5$ bulur.

### Soru 6 · Orta
$f(x) = (x - 2)^2(x + 1)$ fonksiyonu aşağıdaki aralıkların hangisinde azalandır?

A) $(-1, 0)$
B) $(0, 2)$
C) $(-1, 2)$
D) $(2, \infty)$
E) $(-\infty, 0)$

**Cevap:** B
**Çözüm:** Çarpımın türevi: $f'(x) = 2(x - 2)(x + 1) + (x - 2)^2 = (x - 2)(3x) = 3x(x - 2)$. Türev $0$ ile $2$ arasında negatiftir, $f$ yalnızca $(0, 2)$'de azalandır. $(-1, 2)$, $f$'nin köklerini ($-1$ ve $2$) türevin kökleri sanan birinin cevabıdır; $(-1, 0)$'da $f'(x) > 0$'dır.

### Soru 7 · Orta
$f(x) = x^3 - 3kx + 2$ fonksiyonu $(-3, 3)$ aralığında azalan olduğuna göre $k$'nin alabileceği en küçük değer kaçtır?

A) $1$
B) $3$
C) $6$
D) $8$
E) $9$

**Cevap:** E
**Çözüm:** $f'(x) = 3x^2 - 3k$; $(-3, 3)$'teki her $x$ için $x^2 \le k$ olmalı. Bu aralıkta $x^2$, $9$'a istendiği kadar yaklaşır, bu yüzden $k \ge 9$; en küçük değer $9$'dur. $k = 9$ iken $f$, $(-3, 3)$'te azalandır. $3$, $\sqrt{k}$ ile $k$'yi karıştıran birinin cevabıdır.

## ÖSYM tarzı

### Soru 8 · ÖSYM tarzı
Bir deponun su seviyesi sabah 08.00'den itibaren $8$ saat boyunca izleniyor. Depodaki su miktarı, izleme başladıktan $t$ saat sonra

$$V(t) = t^3 - 12t^2 + 36t + 10 \quad (0 \le t \le 8)$$

ton olarak ölçülüyor.

Buna göre bu $8$ saatin kaç saatinde depodaki su miktarı azalmıştır?

A) $2$
B) $3$
C) $4$
D) $6$
E) $8$

**Cevap:** C
**Çözüm:** $V'(t) = 3t^2 - 24t + 36 = 3(t - 2)(t - 6)$; $2 < t < 6$ iken negatiftir. Su $2$. ile $6$. saatler arasında, yani $4$ saat azalmıştır. Kontrol: $V(2) = 42$, $V(6) = 10$. $6$, azalmanın bittiği anı süre sanan birinin cevabıdır.

### Soru 9 · ÖSYM tarzı
$f(x) = x^3 + ax^2 + bx$ fonksiyonu yalnızca $(-1, 3)$ aralığında azalan, bu aralığın dışında artandır.

Buna göre $a \cdot b$ çarpımı kaçtır?

A) $-27$
B) $3$
C) $9$
D) $27$
E) $54$

**Cevap:** D
**Çözüm:** Türev kökler arasında negatif olan, kökleri $-1$ ve $3$ olan ikinci dereceden bir ifadedir ve baş katsayısı $3$'tür: $f'(x) = 3(x + 1)(x - 3) = 3x^2 - 6x - 9$. Öte yandan $f'(x) = 3x^2 + 2ax + b$, yani $2a = -6$, $a = -3$ ve $b = -9$; $a \cdot b = 27$. Baş katsayı $3$'ü unutup $f' = x^2 - 2x - 3$ yazan $a = -1$, $b = -3$ ve $3$ bulur.

### Soru 10 · ÖSYM tarzı
$f(x) = x^3 - 6x^2 + 9x + 2$ eğrisinin bazı noktalarına teğetler çiziliyor.

Teğetin x ekseniyle pozitif yönde **geniş açı** yaptığı noktaların apsislerinin oluşturduğu küme aşağıdakilerden hangisidir?

A) $(1, 3)$
B) $(-\infty, 1)$
C) $(0, 3)$
D) $(3, \infty)$
E) $(-3, -1)$

**Cevap:** A
**Çözüm:** Geniş açı, teğetin eğiminin, yani $f'(x)$'in negatif olması demektir. $f'(x) = 3x^2 - 12x + 9 = 3(x - 1)(x - 3)$, kökler arasında negatiftir: $(1, 3)$. $(-\infty, 1)$ ve $(3, \infty)$'da teğet dar açı yapar; $(-3, -1)$ köklerin işaretini ters alan birinin cevabıdır.

### Soru 11 · ÖSYM tarzı
$f\colon \mathbb{R} \to \mathbb{R}$ türevlenebilir bir fonksiyondur ve her $x$ için $f'(x) > 0$'dır.

$g(x) = f(4 - x^2)$ olduğuna göre $g$ fonksiyonunun artan olduğu en geniş aralık aşağıdakilerden hangisidir?

A) $(-\infty, -2)$
B) $(-\infty, 0)$
C) $(-2, 2)$
D) $(0, 2)$
E) $(0, \infty)$

**Cevap:** B
**Çözüm:** Zincir kuralı: $g'(x) = f'(4 - x^2) \cdot (-2x)$. Birinci çarpan her zaman pozitif olduğundan $g'$'nin işaretini $-2x$ belirler: $x < 0$ iken $g'(x) > 0$. $g$, $(-\infty, 0)$'da artandır. $(-\infty, -2)$ bu aralığın bir parçasıdır, en geniş değildir; $(0, \infty)$ ise $g$'nin azalan olduğu aralıktır; iç türevin ($-2x$) işaretini ters alan bunu seçer.

### Soru 12 · ÖSYM tarzı
$f\colon (-4, 4) \to \mathbb{R}$ fonksiyonunun **türevinin** grafiği aşağıda verilmiştir. $f'$ grafiği x eksenini yalnızca $x = -1$ ve $x = 3$'te kesmektedir.

![Koordinat düzleminde sarı y = f′(x) eğrisi. x = −4'teki içi boş uçtan başlayıp x ekseninin altına iniyor, x = −1'de ekseni keserek üste çıkıyor, bir tepe yapıp x = 3'te yeniden ekseni keserek alta iniyor ve x = 4'teki içi boş uçta bitiyor.](gorsel/ayt-matematik/19-01-soru12.svg "Bu türevin grafiğidir. Eksenin üstü ve altı neyi söyler?")

Buna göre aşağıdakilerden hangisi kesinlikle doğrudur?

A) $f(-3) < f(-2)$
B) $f(-1) > f(0)$
C) $f(1) > f(2)$
D) $f(-2) < f(-1)$
E) $f(0) < f(2)$

**Cevap:** E
**Çözüm:** $f'$, $(-1, 3)$'te eksenin üstündedir; $f$ bu aralıkta artandır ve $0 < 2$ olduğundan $f(0) < f(2)$. $(-4, -1)$'de $f' < 0$, $f$ azalandır: $f(-3) > f(-2)$ ve $f(-2) > f(-1)$ olur, A ile D yanlıştır. B ve C artan aralıkta sırayı ters kurar; $f'$ grafiğinin tepesine bakıp $f$'yi yorumlayan bu seçeneklere düşer.
