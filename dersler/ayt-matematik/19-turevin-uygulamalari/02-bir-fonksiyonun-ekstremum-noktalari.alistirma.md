---
baslik: Bir Fonksiyonun Ekstremum Noktaları · Alıştırma
ders: ayt-matematik
soru: 12
guncelleme: 2026-12-12
---
# Alıştırma: Bir Fonksiyonun Ekstremum Noktaları

Sorular özgündür ve ÖSYM soru tarzında yazılmıştır. Derse bakmadan çöz.

## Isınma

### Soru 1 · Kolay
$f(x) = x^3 - 3x^2 + 4$ fonksiyonunun yerel maksimum noktası aşağıdakilerden hangisidir?

A) $(-2, -16)$
B) $(0, 0)$
C) $(2, 0)$
D) $(2, 4)$
E) $(0, 4)$

**Cevap:** E
**Çözüm:** $f'(x) = 3x^2 - 6x = 3x(x - 2)$; $x = 0$'da işaret $+$'dan $-$'ye geçer, yerel maksimum oradadır. $f(0) = 4$, nokta $(0, 4)$. $(2, 0)$ yerel minimum noktasıdır; $(2, 4)$ minimumun apsisini maksimumun değeriyle birleştirir.

### Soru 2 · Kolay
$f(x) = 2x^3 - 6x + 1$ fonksiyonunun yerel maksimum ve yerel minimum değerlerinin toplamı kaçtır?

A) $-3$
B) $0$
C) $2$
D) $5$
E) $8$

**Cevap:** C
**Çözüm:** $f'(x) = 6x^2 - 6 = 6(x - 1)(x + 1)$. Yerel maksimum $f(-1) = -2 + 6 + 1 = 5$, yerel minimum $f(1) = 2 - 6 + 1 = -3$; toplam $2$. $0$, değerler yerine apsisleri ($-1 + 1$) toplayanın cevabıdır; $8$ iki değerin farkıdır.

### Soru 3 · Kolay
$f\colon \mathbb{R} \to \mathbb{R}$ fonksiyonunun grafiği aşağıda verilmiştir. Çizilen bölümün dışında grafiğin başka tepe ya da çukuru yoktur.

![Kareli koordinat düzleminde mavi eğri. Soldan yükselip x = −3'te 2 yüksekliğinde bir tepe yapıyor, x = −1'de −2 derinliğinde bir çukura iniyor, x = 2'de 5 yüksekliğinde ikinci tepeye çıkıyor ve sağa doğru iniyor. Tepe ve çukurlardan eksenlere kesikli çizgiler var.](gorsel/ayt-matematik/19-02-soru3.svg "Tepeler yerel maksimum, çukurlar yerel minimum noktalarıdır.")

Buna göre $f$'nin yerel maksimum değerlerinin toplamı kaçtır?

A) $-1$
B) $3$
C) $5$
D) $7$
E) $12$

**Cevap:** D
**Çözüm:** İki tepe var: $(-3, 2)$ ve $(2, 5)$. Yerel maksimum değerleri $2$ ve $5$, toplam $7$. $-1$ tepelerin apsislerinin toplamıdır; $5$ yalnızca mutlak maksimum değeridir; $3$, bir tepe ile çukurun değerlerini ($5 + (-2)$) toplayanın cevabıdır.

## Orta

### Soru 4 · Orta
$f(x) = x^3 + ax^2 + bx + 2$ fonksiyonunun $x = 1$ ve $x = 3$ apsisli noktalarında ekstremum noktaları vardır.

Buna göre $a + b$ toplamı kaçtır?

A) $-3$
B) $1$
C) $3$
D) $6$
E) $15$

**Cevap:** C
**Çözüm:** $f'(x) = 3x^2 + 2ax + b$, kökleri $1$ ve $3$: $f'(x) = 3(x - 1)(x - 3) = 3x^2 - 12x + 9$. Buradan $2a = -12$, $a = -6$ ve $b = 9$; $a + b = 3$. Baş katsayı $3$'ü unutup $x^2 - 4x + 3$ yazan $a = -2$, $b = 3$ ve $1$ bulur.

### Soru 5 · Orta
$f(x) = x^3 - 3x^2 - 9x + k$ fonksiyonunun yerel maksimum değeri $12$'dir.

Buna göre $f$'nin yerel minimum değeri kaçtır?

A) $-20$
B) $-15$
C) $-13$
D) $-5$
E) $7$

**Cevap:** A
**Çözüm:** $f'(x) = 3x^2 - 6x - 9 = 3(x + 1)(x - 3)$; yerel maksimum $x = -1$'de: $f(-1) = 5 + k = 12$, $k = 7$. Yerel minimum $f(3) = 27 - 27 - 27 + 7 = -20$. $-15$, $k$ yerine $12$ yazanın cevabıdır; $7$ ise $k$'nin kendisidir.

### Soru 6 · Orta
$f(x) = x^3 - 6x^2 + 9x$ fonksiyonunun $[0, 5]$ aralığındaki en büyük değeri ile en küçük değerinin toplamı kaçtır?

A) $4$
B) $8$
C) $16$
D) $20$
E) $24$

**Cevap:** D
**Çözüm:** $f'(x) = 3(x - 1)(x - 3)$. Adaylar: $f(0) = 0$, $f(1) = 4$, $f(3) = 0$, $f(5) = 125 - 150 + 45 = 20$. En büyük $20$, en küçük $0$; toplam $20$. Uç noktaları unutan en büyük değeri $4$ alır ve $4$ bulur; $24$, en küçük değer yerine yerel maksimumu ($4$) ekleyenin cevabıdır.

### Soru 7 · Orta
Türevi $f'(x) = x(x - 2)^2(x + 4)$ olan $f$ fonksiyonunun yerel maksimum noktasının apsisi kaçtır?

A) $-4$
B) $-2$
C) $0$
D) $2$
E) $4$

**Cevap:** A
**Çözüm:** İşaret: $x < -4$ iken $+$, $(-4, 0)$'da $-$, $(0, 2)$ ve $(2, \infty)$'da $+$. $-4$'te $+$'dan $-$'ye geçiş: yerel maksimum. $0$'da $-$'den $+$'ya: yerel minimum. $2$ çift katlı kök olduğu için ekstremum değildir; onu maksimum sanan $2$'yi seçer.

## ÖSYM tarzı

### Soru 8 · ÖSYM tarzı
Bir $f$ fonksiyonunun **türevinin** grafiği aşağıda verilmiştir. $f'$ grafiği x eksenini $-3$, $2$ ve $5$ apsisli noktalarda kesmekte, orijinde ise x eksenine teğettir.

![Sarı y = f′(x) eğrisi. Solda x ekseninin üstünden gelip x = −3'te ekseni keserek alta iniyor, orijinde x eksenine yalnızca değip yine alta dönüyor, x = 2'de ekseni keserek üste çıkıyor, büyük bir tepe yapıp x = 5'te yeniden ekseni keserek alta iniyor.](gorsel/ayt-matematik/19-02-soru8.svg "Bu f′ grafiğidir. f'nin ekstremumları f′'nin işaret değiştirdiği yerlerdedir.")

Buna göre $f$ fonksiyonunun yerel maksimum ve yerel minimum noktalarının sayısı sırasıyla kaçtır?

A) $1$ ve $1$
B) $2$ ve $1$
C) $1$ ve $2$
D) $2$ ve $2$
E) $3$ ve $1$

**Cevap:** B
**Çözüm:** $-3$'te ve $5$'te $f'$ artıdan eksiye geçer: iki yerel maksimum. $2$'de eksiden artıya geçer: bir yerel minimum. Orijinde $f'$ eksene yalnızca değer, iki yanında da negatiftir; orada ekstremum yoktur. Orijini minimum sayan ya da $f'$ grafiğinin kendi tepe ve çukurlarını sayan $2$ ve $2$ bulur; maksimum ile minimumun geçiş yönünü ters alan $1$ ve $2$ seçer.

### Soru 9 · ÖSYM tarzı
$a$ pozitif bir gerçek sayı olmak üzere $f(x) = x^3 - 3ax^2 + 4$ fonksiyonunun yerel maksimum değeri ile yerel minimum değeri arasındaki fark $32$'dir.

Buna göre $a$ kaçtır?

A) $1$
B) $2$
C) $3$
D) $4$
E) $8$

**Cevap:** B
**Çözüm:** $f'(x) = 3x^2 - 6ax = 3x(x - 2a)$. $a > 0$ olduğundan yerel maksimum $x = 0$'da ($f(0) = 4$), yerel minimum $x = 2a$'da: $f(2a) = 8a^3 - 12a^3 + 4 = 4 - 4a^3$. Fark $4a^3 = 32$, $a^3 = 8$, $a = 2$. $8$, $a^3$'ü $a$ sanan birinin cevabıdır.

### Soru 10 · ÖSYM tarzı
Bir deneyde bir kaptaki karışımın sıcaklığı $9$ dakika boyunca ölçülüyor. Ölçüm başladıktan $t$ dakika sonra sıcaklık

$$T(t) = t^3 - 12t^2 + 36t - 10 \quad (0 \le t \le 9)$$

santigrat derecedir. Ölçüm süresince karışımın ulaştığı en yüksek sıcaklık $a$ °C, en düşük sıcaklık $b$ °C'dir.

Buna göre $a - b$ farkı kaçtır?

A) $32$
B) $49$
C) $61$
D) $81$
E) $93$

**Cevap:** D
**Çözüm:** $T'(t) = 3t^2 - 24t + 36 = 3(t - 2)(t - 6)$. Adaylar: $T(0) = -10$, $T(2) = 22$, $T(6) = -10$, $T(9) = 71$. En yüksek $a = 71$ (son anda), en düşük $b = -10$; $a - b = 81$. Uç noktaya bakmayıp yerel maksimumu ($22$) en yüksek sanan $32$ bulur; $61$, $b$'nin işaretini ters alanın cevabıdır.

### Soru 11 · ÖSYM tarzı
$f(x) = x^3 - ax^2 + 12x$ fonksiyonunun hiçbir ekstremum noktası yoktur.

Buna göre $a$'nın alabileceği kaç farklı tam sayı değeri vardır?

A) $5$
B) $6$
C) $11$
D) $12$
E) $13$

**Cevap:** E
**Çözüm:** Ekstremum olmaması için $f'(x) = 3x^2 - 2ax + 12$ hiçbir yerde işaret değiştirmemeli: $\Delta = 4a^2 - 144 \le 0$, $-6 \le a \le 6$. $\Delta = 0$ iken türevin çift katlı kökü olur, işaret yine değişmez. Tam sayılar $-6$'dan $6$'ya $13$ tanedir; $\Delta < 0$ yazıp uçları atan $11$ bulur.

### Soru 12 · ÖSYM tarzı
$f(x) = |x^2 - 4|$ fonksiyonu veriliyor.

Buna göre $f$'nin kaç tane yerel ekstremum noktası vardır?

A) $1$
B) $2$
C) $3$
D) $4$
E) $5$

**Cevap:** C
**Çözüm:** $x^2 - 4$'ün negatif kısmı ($-2 < x < 2$) mutlak değerle yukarı katlanır. $x = 0$'da $f(0) = 4$ yerel maksimumdur ($f'(0) = 0$). $x = -2$ ve $x = 2$'de grafik kırılır, türev yoktur, ama $f = 0$ en küçük değerdir: iki yerel minimum. Toplam $3$. Yalnızca $f' = 0$ köküne bakan $1$, yalnızca kırılma noktalarını sayan $2$ bulur.
