---
baslik: Fonksiyonun Artan ve Azalan Olduğu Aralıklar, Bir Fonksiyonun Maksimum ve Minimum Değerleri
ders: ayt-matematik
sure: 25 dk
kaynak: MEBİ Konu Özeti 7f9fca1811
guncelleme: 2026-12-12
---
# Fonksiyonun Artan ve Azalan Olduğu Aralıklar, Bir Fonksiyonun Maksimum ve Minimum Değerleri

<div class="giris" dir="rtl" lang="ar">

**الدرس ده عن إيه؟** عن إمتى الدالة بتبقى متزايدة (artan) وإمتى متناقصة (azalan) أو ثابتة (sabit)، وعن أكبر وأصغر قيمة ليها، يعني القيمة العظمى (maksimum) والقيمة الصغرى (minimum).

- هتعرف تقرا من الرسمة: لو الرسمة طالعة وإنت ماشي من الشمال لليمين تبقى الدالة متزايدة، ولو نازلة تبقى متناقصة.
- هتستخدم ده في المتباينات (eşitsizlik): لو الدالة متزايدة، الترتيب بين قيم x هو نفس الترتيب بين قيم f(x)، ولو متناقصة الترتيب بيتقلب.
- هتتعلم تلاقي أكبر وأصغر قيمة على فترة مقفولة (kapalı aralık)، وتاخد بالك إنها ممكن تكون عند طرف الفترة مش بس عند القمة أو القاع.

**ليه مهم؟** أسئلة قراءة الرسمة في AYT بتسأل كتير «الدالة متناقصة في أنهي فترة؟» و«أكبر قيمة كام؟»، والدرس ده كمان أساس درس متوسط معدل التغير (ortalama değişim hızı) اللي بعده.

امشي على الرسمة بصباعك من الشمال لليمين، وهتلاقي الفكرة سهلة.

</div>

**Bu dersin sonunda:** bir fonksiyonun artan, azalan ve sabit olduğu aralıkları grafiğinden ve kuralından bulabilecek, bu bilgiyi eşitsizliklerde kullanabilecek ve kapalı bir aralıkta fonksiyonun en büyük (maksimum) ve en küçük (minimum) değerini hesaplayabileceksin.

> **AYT'de yeri:** "Grafiği verilen $f$ fonksiyonu hangi aralıkta azalandır?", "$f$, $[-1, 3]$ aralığında en çok kaç değer alır?", "$f$ artan olduğuna göre $f(2a - 1) < f(a + 4)$ eşitsizliğini sağlayan kaç pozitif tam sayı vardır?" kalıpları gelir. Günlük hayat sorularında sıcaklık, yükseklik ya da kâr grafiğinin en yüksek değeri ve arttığı zaman aralığı sorulur.

## Önce hatırla

<details><summary>Önceki dersten: $f(x) = (x + 1)(x - 4)$ fonksiyonu hangi aralıkta negatiftir?</summary>
Kökler $-1$ ve $4$. Aradaki $x = 0$ için $f(0) = 1 \cdot (-4) = -4 < 0$. $f$, $(-1, 4)$ aralığında negatiftir, yani grafik orada x ekseninin **altındadır**. Bu derste başka bir soru soracağız: grafik yükseliyor mu, alçalıyor mu?
</details>

<details><summary>Önceki dersten: $f(x) = x^2 - 6x + 8$ grafiği y eksenini hangi noktada keser?</summary>
$x = 0$ yaz: $f(0) = 8$, nokta $(0, 8)$. Polinomda bu değer sabit terimdir. x eksenini ise $x^2 - 6x + 8 = (x - 2)(x - 4) = 0$ köklerinde, $(2, 0)$ ve $(4, 0)$ noktalarında keser.
</details>

## Artan, azalan ve sabit fonksiyon

**Örnek.** $f(x) = 2x - 1$ için birkaç değer hesaplayalım: $f(1) = 1$, $f(3) = 5$, $f(4) = 7$. $x$ büyüdükçe $f(x)$ de büyüyor: $1 < 3$ iken $f(1) < f(3)$, $3 < 4$ iken $f(3) < f(4)$. Grafiği soldan sağa giderken hep yükselir.

$g(x) = -x + 6$ için ise $g(1) = 5$, $g(3) = 3$: $x$ büyürken $g(x)$ küçülüyor, grafik soldan sağa giderken alçalıyor.

![Üç küçük koordinat düzlemi yan yana. Birincide soldan sağa yükselen mavi eğri, üzerinde x₁ ve x₂ noktaları; altında f(x₁) < f(x₂). İkincide soldan sağa alçalan yeşil eğri; altında f(x₁) > f(x₂). Üçüncüde yatay sarı doğru parçası; altında f(x₁) = f(x₂).](gorsel/ayt-matematik/01-03-artan-azalan.svg "Her panelde x₁ < x₂. Bak: f(x₂) noktası f(x₁) noktasından yukarıda mı, aşağıda mı, aynı yükseklikte mi?")

**Kural.** $f$ fonksiyonu $[a, b]$ aralığında tanımlı olsun. Bu aralıktaki her $x_1$, $x_2$ için $x_1 < x_2$ iken

- $f(x_1) < f(x_2)$ oluyorsa $f$ bu aralıkta **artandır**,
- $f(x_1) > f(x_2)$ oluyorsa $f$ bu aralıkta **azalandır**,
- $f(x_1) = f(x_2)$ oluyorsa $f$ bu aralıkta **sabittir**.

Grafikte: soldan sağa okurken grafik **yükseliyorsa artan**, **alçalıyorsa azalan**, **yatay** gidiyorsa sabittir.

### Doğrusal fonksiyonlarda

İlk dersteki eğim burada işe yarar. $f(x) = mx + n$ için:

| Eğim | Grafik | Fonksiyon |
|---|---|---|
| $m > 0$ | Soldan sağa yükselen doğru | Her yerde artan |
| $m < 0$ | Soldan sağa alçalan doğru | Her yerde azalan |
| $m = 0$ | Yatay doğru | Sabit |

**Örnek.** $f(x) = (k - 2)x + 3$ azalan ise $k - 2 < 0$, yani $k < 2$ olmalıdır.

## Grafikten aralık okumak

**Örnek.** Grafiği aşağıda verilen $f\colon [-2, 6] \to \mathbb{R}$ fonksiyonunun artan ve azalan olduğu aralıkları bulalım.

![Koordinat düzleminde −2 ile 6 arasında çizilmiş bir eğri. (−2, 1) noktasından başlıyor, (1, 5) noktasına kadar yükseliyor, (4, −2) noktasına kadar alçalıyor, (6, 3) noktasına kadar yeniden yükseliyor. Yükselen parçalar mavi ve artan, alçalan parça kırmızı ve azalan yazılı. (1, 5) yeşil, maksimum; (4, −2) sarı, minimum olarak işaretli.](gorsel/ayt-matematik/01-03-maks-min.svg "Grafiği soldan sağa izle: yön değiştirdiği yerler x = 1 ve x = 4. Aralıkları x ekseninde oku.")

Grafiği soldan sağa izle:

- $x = -2$'den $x = 1$'e kadar yükseliyor: $f$, $(-2, 1)$ aralığında **artan**.
- $x = 1$'den $x = 4$'e kadar alçalıyor: $f$, $(1, 4)$ aralığında **azalan**.
- $x = 4$'ten $x = 6$'ya kadar yükseliyor: $f$, $(4, 6)$ aralığında **artan**.

**Kural.** Artan ve azalan aralıklar **x ekseninde** okunur ve grafiğin yön değiştirdiği noktaların apsisleri arasında yazılır. Bu aralıklar, $f(x)$ değerlerinin (y ekseninin) aralığı değildir.

Grafiğin x ekseninin üstünde ya da altında olması yönü değiştirmez. Örnekte $f$, $(1, 4)$ aralığında azalırken önce pozitif, sonra negatiftir; $(4, 6)$ aralığında artarken önce negatif, sonra pozitiftir.

## Artan ve azalan fonksiyonla eşitsizlik

Tanımı tersten oku: $f$ artan ise büyük girdinin çıktısı büyüktür. Bu yüzden

- $f$ **artan** ise $f(x_1) < f(x_2) \iff x_1 < x_2$ (sıra korunur),
- $f$ **azalan** ise $f(x_1) < f(x_2) \iff x_1 > x_2$ (sıra ters döner).

**Örnek.** $f\colon \mathbb{R} \to \mathbb{R}$ artan bir fonksiyondur ve $f(2a - 1) < f(a + 4)$ veriliyor. $f$ artan olduğundan girdiler de aynı sırada: $2a - 1 < a + 4$, yani $a < 5$. Pozitif tam sayı değerleri $1, 2, 3, 4$: dört tane.

Aynı soruda $f$ **azalan** olsaydı sıra dönerdi: $2a - 1 > a + 4$, yani $a > 5$.

**Örnek 2.** $f$ ve $g$ artan ise $f + g$ de artandır: $x_1 < x_2$ iken $f(x_1) < f(x_2)$ ve $g(x_1) < g(x_2)$; iki eşitsizliği taraf tarafa topla. $f$ artan ise $-f$ azalandır, çünkü bir eşitsizliği $-1$ ile çarpınca yön döner. $f(x) + 5$ gibi sabit eklemek ise yönü değiştirmez.

> **Tuzak:** Azalan fonksiyonda eşitsizliği aynen yazmak. $f$ azalan ve $f(3) > f(t)$ ise $3 < t$ olmalıdır; büyük çıktı küçük girdiden gelir.

## Maksimum ve minimum değer

**Örnek.** Yukarıdaki grafikte $f$'nin aldığı en büyük ve en küçük değere bakalım.

- En yüksek nokta $(1, 5)$: $f$'nin **maksimum değeri** $5$'tir, bu değeri $x = 1$'de alır.
- En alçak nokta $(4, -2)$: $f$'nin **minimum değeri** $-2$'dir, bu değeri $x = 4$'te alır.
- Grafik kopuksuz olduğu için $f$, $-2$ ile $5$ arasındaki her değeri alır: görüntü kümesi $[-2, 5]$.

Uçlardaki değerler $f(-2) = 1$ ve $f(6) = 3$; ikisi de maksimumdan küçük, minimumdan büyüktür.

**Kural.** $f\colon [a, b] \to \mathbb{R}$ olsun.

- Aralıktaki her $x$ için $f(x) \geq f(n)$ olacak biçimde bir $n \in [a, b]$ varsa $(n, f(n))$ noktasına **minimum nokta**, $f(n)$ değerine $f$'nin **minimum değeri** denir.
- Aralıktaki her $x$ için $f(x) \leq f(m)$ olacak biçimde bir $m \in [a, b]$ varsa $(m, f(m))$ noktasına **maksimum nokta**, $f(m)$ değerine $f$'nin **maksimum değeri** denir.

Maksimum **değer** bir $y$ değeridir ($5$); onu veren $x$ ($1$) maksimum noktanın apsisidir. Soru hangisini istiyor, dikkat et.

Artandan azalana geçilen noktada grafik bir **tepe**, azalandan artana geçilen noktada bir **çukur** yapar. Maksimum ve minimum genellikle bu noktalarda aranır, ama tek aday onlar değildir.

### Uç noktaları unutma

**Örnek.** $f(x) = x^2$ fonksiyonu $[-1, 3]$ aralığında tanımlı olsun.

![Koordinat düzleminde y = x² parabolünün −1 ile 3 arasındaki parçası koyu mavi, dışı soluk kesikli. (−1, 1) siyah nokta, (0, 0) sarı nokta minimum, (3, 9) yeşil nokta maksimum (uç nokta) olarak işaretli.](gorsel/ayt-matematik/01-03-uc-nokta.svg "Çukur noktası minimumu verir ama maksimum sağ uçtadır: tepe noktası olmasa da en büyük değer f(3) = 9.")

- $(-1, 0)$ aralığında azalan: $f(-1) = 1$'den $f(0) = 0$'a iner.
- $(0, 3)$ aralığında artan: $f(0) = 0$'dan $f(3) = 9$'a çıkar.
- Minimum değer $f(0) = 0$ (çukur). Maksimum değer $f(3) = 9$; bu değer bir tepede değil, aralığın **sağ ucundadır**.
- Görüntü kümesi $[0, 9]$.

Aynı fonksiyon $(-\infty, \infty)$ üzerinde düşünülseydi minimumu yine $0$ olurdu, ama maksimumu olmazdı: $x$ büyüdükçe $x^2$ sınırsız büyür.

**Kural.** Kapalı bir $[a, b]$ aralığında en büyük ve en küçük değeri bulmak için yön değiştirdiği noktalardaki değerleri **ve** $f(a)$, $f(b)$ uç değerlerini karşılaştır.

![Akış şeması: f ve kapalı aralık a, b ile başla. Bir yandan yön değiştirdiği noktaları bul, öbür yandan uç noktalarda f(a) ve f(b) değerlerini hesapla. Bütün değerleri karşılaştır. En büyüğü maksimum, en küçüğü minimumdur.](gorsel/ayt-matematik/01-03-adimlar.svg "Tepe ve çukurlar ile iki uç değeri tek listede topla, sonra karşılaştır.")

### Doğrusal fonksiyon kapalı aralıkta

**Örnek.** $f(x) = -2x + 7$, $[-1, 4]$ aralığında. Eğim negatif, $f$ her yerde azalan; yön değiştirmez. En büyük değer sol uçta: $f(-1) = 2 + 7 = 9$. En küçük değer sağ uçta: $f(4) = -8 + 7 = -1$.

**Kural.** Doğrusal fonksiyonun kapalı aralıktaki maksimum ve minimum değerleri **uç noktalardadır**: artansa minimum solda, maksimum sağda; azalansa tersi.

### Kare ifadeyle en küçük değer

**Örnek.** $f(x) = x^2 - 6x + 11$ fonksiyonunun en küçük değeri kaçtır?

$x^2 - 6x$ ifadesini bir tam kareye tamamla: $x^2 - 6x + 9 = (x - 3)^2$. O hâlde

$$f(x) = (x - 3)^2 + 2$$

Bir kare hiçbir zaman negatif olmaz: $(x - 3)^2 \geq 0$. En küçük hâli $0$'dır ve bu $x = 3$'te olur. Bu yüzden $f(x) \geq 2$: minimum değer $2$, minimum nokta $(3, 2)$.

Aynı fonksiyon $[0, 4]$ aralığında tanımlı olsaydı: çukur $f(3) = 2$, uçlar $f(0) = 11$ ve $f(4) = 3$. Maksimum $11$ (sol uç), minimum $2$.

**Kural.** $f(x) = (x - r)^2 + k$ biçimindeki fonksiyonun en küçük değeri $k$'dir ve $x = r$'de alınır. $f$, $(-\infty, r)$ aralığında azalan, $(r, \infty)$ aralığında artandır. Bu biçim, sonraki ünitedeki parabollerin temelidir.

## ÖSYM tuzakları

> **Aralığı y ekseninden okumak:** "Azalan olduğu aralık" $x$ değerleriyle yazılır. Grafik $3$'ten $-2$'ye iniyor diye $(-2, 3)$ yazmak, görüntülerin aralığını yazmaktır.

> **Pozitifi artanla karıştırmak:** Grafik x ekseninin üstündeyken azalıyor olabilir. Pozitif/negatif yüksekliği, artan/azalan yönü anlatır.

> **Uç noktayı unutmak:** Kapalı aralıkta maksimum ya da minimum bir uçta olabilir. Yalnızca tepe ve çukura bakan, $[-1, 3]$'te $x^2$'nin en büyük değerini bulamaz.

> **Değer ile noktayı karıştırmak:** "Maksimum değer" $f(m)$'dir; $m$ değil. Seçeneklerde ikisi de bulunur.

> **Azalan fonksiyonda sırayı korumak:** $f$ azalan ise $f(u) < f(v)$ eşitsizliğinden $u > v$ çıkar.

## Kendini dene

### Soru 1
$f(x) = (m - 3)x + 5$ fonksiyonu azalan olduğuna göre $m$'nin alabileceği en büyük tam sayı değeri kaçtır?

A) $1$
B) $2$
C) $3$
D) $4$
E) $5$

**Cevap:** B
**Çözüm:** Doğrusal fonksiyon eğimi negatifken azalandır: $m - 3 < 0$, $m < 3$. En büyük tam sayı $2$. $m = 3$ için $f(x) = 5$ sabit fonksiyon olur, azalan değildir; $4$ ve $5$ fonksiyonu artan yapar.

### Soru 2
$f(x) = (x + 2)^2 - 6$ fonksiyonunun en küçük değeri ve bu değeri aldığı $x$ aşağıdakilerden hangisidir?

A) $x = -6$ için $-2$
B) $x = 2$ için $-6$
C) $x = -2$ için $-6$
D) $x = -2$ için $6$
E) $x = 0$ için $-2$

**Cevap:** C
**Çözüm:** $(x + 2)^2 \geq 0$ ve en küçük hâli $0$, bu da $x + 2 = 0$, yani $x = -2$'de olur. O zaman $f(-2) = 0 - 6 = -6$. $x = 2$ yazan parantezin içindeki işareti ters okur; A, değer ile noktanın yerini karıştırır.

### Soru 3
$f(x) = x^2 - 2x$ fonksiyonu $[-2, 2]$ aralığında tanımlıdır.

Buna göre $f$'nin bu aralıktaki maksimum değeri kaçtır?

A) $-1$
B) $0$
C) $3$
D) $4$
E) $8$

**Cevap:** E
**Çözüm:** $f(x) = (x - 1)^2 - 1$; çukur $x = 1$'de, $f(1) = -1$ (minimum). Uçlar: $f(-2) = 4 + 4 = 8$, $f(2) = 4 - 4 = 0$. En büyük değer sol uçta, $8$. $-1$ minimum değerdir; $0$ yalnızca sağ uca bakanın cevabıdır.

## Özet kartı

- $x_1 < x_2$ iken $f(x_1) < f(x_2)$: artan; $f(x_1) > f(x_2)$: azalan; $f(x_1) = f(x_2)$: sabit.
- Grafik soldan sağa yükseliyorsa artan, alçalıyorsa azalan; aralıklar x ekseninde okunur.
- $mx + n$: $m > 0$ artan, $m < 0$ azalan, $m = 0$ sabit.
- Artan $f$'de $f(u) < f(v) \iff u < v$; azalan $f$'de sıra ters döner.
- Kapalı aralıkta maksimum ve minimum: tepe, çukur **ve** iki uç değeri karşılaştır.
- $(x - r)^2 + k$ biçiminde en küçük değer $k$, $x = r$'de.

## Sonraki adım

Alıştırmaya geç (aşağıdaki düğme). Sonraki ders **Ortalama Değişim Hızı**: bugün fonksiyonun arttığını ya da azaldığını söyledin; şimdi bir aralıkta **ne kadar hızlı** arttığını ya da azaldığını tek bir sayıyla ölçeceksin.
