---
baslik: Türev Yardımıyla Bir Fonksiyonun Grafiğinin Çizimi · Alıştırma
ders: ayt-matematik
soru: 12
guncelleme: 2026-12-12
---
# Alıştırma: Türev Yardımıyla Bir Fonksiyonun Grafiğinin Çizimi

Sorular özgündür ve ÖSYM soru tarzında yazılmıştır. Derse bakmadan çöz.

## Isınma

### Soru 1 · Kolay
$d$ doğrusu, $2x - 3y + 6 = 0$ doğrusuna paraleldir.

Buna göre $d$ doğrusunun eğimi kaçtır?

A) $-\frac{3}{2}$
B) $-\frac{2}{3}$
C) $\frac{2}{3}$
D) $\frac{3}{2}$
E) $2$

**Cevap:** C
**Çözüm:** $ax + by + c = 0$ doğrusunun eğimi $-\frac{a}{b} = -\frac{2}{-3} = \frac{2}{3}$; paralel doğruların eğimleri eşittir. $-\frac{2}{3}$, $b$'nin işaretini kaçıran; $\frac{3}{2}$, oranı ters yazan; $-\frac{3}{2}$ ise dik doğrunun eğimidir.

### Soru 2 · Kolay
$f(x) = x^2 + 3x$ eğrisinin $x = 1$ apsisli noktasındaki teğeti y eksenini hangi ordinatlı noktada keser?

A) $-4$
B) $-1$
C) $1$
D) $4$
E) $5$

**Cevap:** B
**Çözüm:** $f(1) = 4$, $f'(x) = 2x + 3$, $f'(1) = 5$. Teğet $y - 4 = 5(x - 1)$, yani $y = 5x - 1$; y eksenini $-1$'de keser. $5$ eğimdir; $4$ teğet noktasının ordinatıdır.

### Soru 3 · Kolay
$f(x) = x^3 - 3x^2$ fonksiyonunun yerel minimum değeri kaçtır?

A) $-4$
B) $-2$
C) $0$
D) $2$
E) $4$

**Cevap:** A
**Çözüm:** $f'(x) = 3x^2 - 6x = 3x(x - 2)$; kökler $0$ ve $2$. $x = 2$'de $f'$, $-$'den $+$'ya geçer: yerel minimum $f(2) = 8 - 12 = -4$. $0$, $x = 0$'daki yerel maksimum değeridir; $2$ ise minimumun apsisidir, değeri değildir.

## Orta

### Soru 4 · Orta
$f(x) = x^3 + ax^2$ fonksiyonunun grafiği x eksenini $6$ apsisli noktada kesmektedir.

Buna göre $f$ fonksiyonunun yerel minimum değeri kaçtır?

A) $-64$
B) $-48$
C) $-36$
D) $-32$
E) $0$

**Cevap:** D
**Çözüm:** $f(6) = 216 + 36a = 0$ ise $a = -6$; $f(x) = x^3 - 6x^2 = x^2(x - 6)$. $f'(x) = 3x^2 - 12x = 3x(x - 4)$; $x = 4$'te $f'$, $-$'den $+$'ya geçer: $f(4) = 64 - 96 = -32$. $0$, çift katlı kök olan orijindeki yerel maksimum değeridir.

### Soru 5 · Orta
$f(x) = x^2 - 2x$ eğrisinin bir noktasındaki teğeti, $x - 4y + 8 = 0$ doğrusuna diktir.

Buna göre bu teğetin denklemi aşağıdakilerden hangisidir?

A) $y = 4x - 9$
B) $y = -4x - 5$
C) $y = -4x + 3$
D) $y = -4x + 7$
E) $y = -4x - 1$

**Cevap:** E
**Çözüm:** Verilen doğrunun eğimi $\frac{1}{4}$; dik teğetin eğimi $m$ için $m \cdot \frac{1}{4} = -1$, $m = -4$. $f'(x) = 2x - 2 = -4$ ise $x = -1$, $f(-1) = 3$; teğet $y - 3 = -4(x + 1)$, yani $y = -4x - 1$. A seçeneği eğimin yalnızca işaretini değiştirir ($m = 4$); B, $f(-1)$'i yanlışlıkla $-1$ bulur; C, $f(-1) = 3$'ü doğrudan sabit terim yazar; D ise $x + 1$ yerine $x - 1$ alır.

### Soru 6 · Orta
Aşağıda $f$ fonksiyonunun türevi olan $f'$ fonksiyonunun grafiği verilmiştir. Grafik x eksenini $-2$ ve $3$ noktalarında kesmekte, $1$ noktasında x eksenine teğettir.

![Koordinat düzleminde y = f′(x) grafiği. Eğri −2'den önce x ekseninin üstünde, −2'de ekseni keserek altına iniyor, 1'de x eksenine alttan değip yine aşağı dönüyor, 3'te ekseni keserek üstüne çıkıyor.](gorsel/ayt-matematik/19-03-soru6.svg "Verilen grafik f′ grafiğidir; x ekseninin üstü ve altı f'nin artan ya da azalan olduğunu gösterir.")

Buna göre,

I. $f$ fonksiyonunun $x = -2$ noktasında yerel maksimumu vardır.

II. $f$ fonksiyonunun $x = 1$ noktasında yerel minimumu vardır.

III. $f$ fonksiyonu $(1, 3)$ aralığında artandır.

ifadelerinden hangileri doğrudur?

A) Yalnız I
B) Yalnız II
C) I ve II
D) I ve III
E) II ve III

**Cevap:** A
**Çözüm:** $x = -2$'de $f'$, $+$'dan $-$'ye geçer: yerel maksimum, I doğru. $x = 1$'de $f'$ sıfırdır ama iki yanında da negatiftir; işaret değişmediği için ekstremum yoktur, II yanlış. $(1, 3)$ aralığında $f' < 0$ olduğundan $f$ azalandır, III yanlış.

### Soru 7 · Orta
$f(x) = x^3 + ax^2 - 9x + 1$ fonksiyonunun $x = -1$ noktasında bir yerel ekstremumu vardır.

Buna göre $f$ fonksiyonunun yerel minimum değeri kaçtır?

A) $-31$
B) $-28$
C) $-26$
D) $-22$
E) $6$

**Cevap:** C
**Çözüm:** $f'(x) = 3x^2 + 2ax - 9$ ve $f'(-1) = 3 - 2a - 9 = 0$ ise $a = -3$. $f'(x) = 3x^2 - 6x - 9 = 3(x - 3)(x + 1)$; $x = 3$'te $-$'den $+$'ya geçiş var: $f(3) = 27 - 27 - 27 + 1 = -26$. $6$, $x = -1$'deki yerel maksimum değeridir.

## ÖSYM tarzı

### Soru 8 · ÖSYM tarzı
Aşağıda $f$ fonksiyonunun grafiği ile bu grafiğe $A(2, 3)$ noktasında teğet olan $d$ doğrusu verilmiştir. $d$ doğrusu y eksenini $-1$ noktasında kesmektedir.

![Koordinat düzleminde yükselip sağda yatıklaşan f eğrisi ve kırmızı d doğrusu. d doğrusu y eksenini −1'de kesiyor ve f eğrisine A(2, 3) noktasında değiyor.](gorsel/ayt-matematik/19-03-soru8.svg "A noktası hem eğrinin hem teğetin üzerindedir.")

$g(x) = x \cdot f(x)$ olduğuna göre $g'(2)$ kaçtır?

A) $5$
B) $7$
C) $8$
D) $10$
E) $11$

**Cevap:** B
**Çözüm:** Teğetin eğimi $\frac{3 - (-1)}{2 - 0} = 2$, yani $f'(2) = 2$; ayrıca $f(2) = 3$. Çarpımın türevi: $g'(x) = f(x) + x \cdot f'(x)$, $g'(2) = 3 + 2 \cdot 2 = 7$. $5$, $f(2) + f'(2)$ toplamıdır; $10$, $f(2)$'yi de $2$ ile çarpan birinin cevabıdır.

### Soru 9 · ÖSYM tarzı
Aşağıda üçüncü dereceden bir polinom fonksiyon olan $f$'nin grafiği verilmiştir. Grafik x eksenini $-1$ noktasında kesmekte, $2$ noktasında x eksenine teğettir ve y eksenini kestiği $(0, 4)$ noktası bir yerel maksimum noktasıdır.

![Koordinat düzleminde f grafiği. Eğri soldan aşağıdan gelip x eksenini −1'de kesiyor, (0, 4) noktasında tepe yapıyor, iniyor ve (2, 0) noktasında x eksenine değip yukarı çıkıyor.](gorsel/ayt-matematik/19-03-soru9.svg "f'nin işaretini eksene göre konumdan, f′'nin işaretini artan ya da azalan olmasından oku.")

Buna göre $-4 \le x \le 4$ olmak üzere $f(x) \cdot f'(x) < 0$ eşitsizliğini sağlayan kaç tane $x$ tam sayısı vardır?

A) $1$
B) $2$
C) $3$
D) $4$
E) $5$

**Cevap:** D
**Çözüm:** $f < 0$ yalnızca $x < -1$'de; orada $f$ artan, $f' > 0$: çarpım negatif, tam sayılar $-4, -3, -2$. $(0, 2)$ aralığında $f > 0$ ve $f$ azalan ($f' < 0$): çarpım negatif, tam sayı $1$. $(-1, 0)$ ve $x > 2$'de iki çarpan da pozitiftir; $x = -1, 0, 2$'de çarpım $0$'dır. Toplam $4$ tam sayı.

### Soru 10 · ÖSYM tarzı
$f(x) = x^2$ parabolüne, parabolün dışındaki $P(1, -3)$ noktasından iki teğet çiziliyor.

Buna göre bu iki teğetin eğimleri toplamı kaçtır?

A) $-4$
B) $-2$
C) $0$
D) $2$
E) $4$

**Cevap:** E
**Çözüm:** Değme noktası $(t, t^2)$ ise eğim $2t$ ve teğet $y = 2tx - t^2$. $P$'den geçmesi için $-3 = 2t - t^2$, yani $t^2 - 2t - 3 = 0$, $t = 3$ ya da $t = -1$. Eğimler $6$ ve $-2$, toplamları $4$. $2$, değme noktalarının apsisleri toplamıdır ($3 + (-1)$); eğim $2t$ olduğu için iki katı alınmalıdır.

### Soru 11 · ÖSYM tarzı
$f(x) = x^3 - 3x + 2$ eğrisine çizilen iki teğet, $y = 9x$ doğrusuna paraleldir.

Bu iki teğetin y eksenini kestiği noktalar arasındaki uzaklık kaç birimdir?

A) $4$
B) $16$
C) $32$
D) $36$
E) $40$

**Cevap:** C
**Çözüm:** $f'(x) = 3x^2 - 3 = 9$ ise $x = \pm 2$. $f(2) = 4$: teğet $y = 9x - 14$. $f(-2) = 0$: teğet $y = 9x + 18$. y ekseninde $-14$ ile $18$ arasındaki uzaklık $32$. $4$, $-14$'ün işaretini kaçırıp $18 - 14$ hesaplayanın cevabıdır; teğet noktasının ordinatını unutup doğruları $y = 9x \pm 18$ sanan $36$ bulur.

### Soru 12 · ÖSYM tarzı
$x^3 - 3x^2 + k = 0$ denkleminin birbirinden farklı üç reel kökü vardır.

Buna göre $k$ nin alabileceği kaç farklı tam sayı değeri vardır?

A) $3$
B) $4$
C) $5$
D) $6$
E) $7$

**Cevap:** A
**Çözüm:** $g(x) = x^3 - 3x^2 + k$ için $g'(x) = 3x(x - 2)$; yerel maks $g(0) = k$, yerel min $g(2) = 8 - 12 + k = k - 4$. Grafiğin x eksenini üç kez kesmesi için $k > 0$ ve $k - 4 < 0$: $0 < k < 4$, tam sayılar $1, 2, 3$. $5$, $k = 0$ ve $k = 4$'ü de sayan birinin cevabıdır; o değerlerde bir kök çift katlı olur ve farklı kök sayısı $2$'ye düşer.
