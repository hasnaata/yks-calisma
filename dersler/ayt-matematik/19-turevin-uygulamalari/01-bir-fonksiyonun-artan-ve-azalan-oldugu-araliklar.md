---
baslik: Bir Fonksiyonun Artan ve Azalan Olduğu Aralıklar
ders: ayt-matematik
sure: 25 dk
kaynak: MEBİ Konu Özeti 8313492a4b
guncelleme: 2026-12-12
---
# Bir Fonksiyonun Artan ve Azalan Olduğu Aralıklar

<div class="giris" dir="rtl" lang="ar">

**الدرس ده عن إيه؟** عن إمتى الدالة بتطلع وإمتى بتنزل، وإزاي المشتقة (türev) تقولنا ده من غير ما نرسم.

- هتعرف يعني إيه دالة متزايدة (artan) ودالة متناقصة (azalan) ودالة ثابتة (sabit).
- هتتعلم إن إشارة المشتقة هي اللي بتحكم: لو المشتقة موجبة الدالة بتزيد، ولو سالبة بتقل.
- هتعمل جدول الإشارة (işaret tablosu) وتطلع منه الفترات، وكمان تقرا رسمة المشتقة نفسها.

**ليه مهم؟** أسئلة «في أنهي فترة الدالة متزايدة؟» و«قيمة البارامتر (parametre) كام عشان الدالة تفضل متزايدة على طول؟» بتيجي كتير في AYT، والدرس ده أساس درس القيم العظمى والصغرى (ekstremum) اللي بعده.

خد الأمثلة واحد واحد، وهتلاقي الطريقة كلها خمس خطوات بس.

</div>

**Bu dersin sonunda:** bir fonksiyonun türevinin işaretine bakarak artan ve azalan olduğu aralıkları bulabilecek, türev grafiğinden fonksiyonun davranışını okuyabilecek ve "her yerde artan" olma koşulundan parametre bulabileceksin.

> **AYT'de yeri:** Türev sorularının en sık gelen kalıplarındandır: "$f$ hangi aralıkta azalandır?", "$f$ daima artan olduğuna göre $m$'nin alabileceği değerler nedir?", "$f'$ fonksiyonunun grafiği verilmiştir; buna göre aşağıdakilerden hangisi doğrudur?". Ekstremum ve grafik çizimi soruları da bu derste kurduğun işaret tablosuyla çözülür.

## Önce hatırla

<details><summary>Bileşkenin türevinden: $f(x) = (x^2 - 3)^4$ ise $f'(2)$ kaçtır?</summary>
Zincir kuralı: $f'(x) = 4(x^2 - 3)^3 \cdot 2x$. $x = 2$ için $x^2 - 3 = 1$: $f'(2) = 4 \cdot 1 \cdot 4 = 16$. İçin türevini ($2x$) çarpmayı unutan $4$ bulur.
</details>

<details><summary>Türev kavramından: $f(x) = x^2 - 4x$ eğrisine $x = 3$ apsisli noktada çizilen teğetin eğimi kaçtır?</summary>
Teğetin eğimi o noktadaki türevdir: $f'(x) = 2x - 4$, $f'(3) = 2$. Eğim pozitif, yani teğet x ekseniyle dar açı yapar. Bu derste eğimin işaretinin fonksiyonun gidişini nasıl anlattığını göreceksin.
</details>

## Artan, azalan ve sabit fonksiyon

**Örnek.** $f(x) = x^2$ için birkaç değer:

| $x$ | $-3$ | $-2$ | $-1$ | $0$ | $1$ | $2$ | $3$ |
|---|---|---|---|---|---|---|---|
| $f(x)$ | $9$ | $4$ | $1$ | $0$ | $1$ | $4$ | $9$ |

$[0, 3]$ aralığında $x$ büyüdükçe $f(x)$ de büyüyor: $0 < 1 < 4 < 9$. $[-3, 0]$ aralığında ise $x$ büyüdükçe $f(x)$ küçülüyor: $9 > 4 > 1 > 0$. Aynı fonksiyon bir aralıkta artan, başka bir aralıkta azalan olabilir; bu yüzden artanlık **aralıkla birlikte** söylenir.

**Kural.** $f$, $[a, b]$ aralığında sürekli olsun. Bu aralıktan seçilen **her** $x_1 < x_2$ için

- $f(x_1) < f(x_2)$ ise $f$, $[a, b]$'de **artandır**;
- $f(x_1) > f(x_2)$ ise $f$, $[a, b]$'de **azalandır**;
- $f(x_1) = f(x_2)$ ise $f$, $[a, b]$'de **sabittir**.

![Üç küçük grafik yan yana. Solda soldan sağa yükselen mavi eğri, x₁ ve x₂ noktalarında f(x₁) küçüktür f(x₂). Ortada soldan sağa inen yeşil eğri, f(x₁) büyüktür f(x₂). Sağda yatay sarı doğru, f(x₁) eşittir f(x₂).](gorsel/ayt-matematik/19-01-tanim.svg "Grafiği soldan sağa oku: yükseliyorsa artan, iniyorsa azalan, yatay ise sabit.")

Grafikte bu, soldan sağa giderken eğrinin yükselmesi (artan), alçalması (azalan) ya da yatay kalması (sabit) demektir.

## Teğetin eğimi ve türevin işareti

**Örnek.** $f(x) = x^3 - 3x$ eğrisinin birkaç noktasına teğet çizelim. Türev $f'(x) = 3x^2 - 3$.

| Nokta | $x = -1{,}6$ | $x = -1$ | $x = 0$ | $x = 1$ | $x = 1{,}6$ |
|---|---|---|---|---|---|
| Teğetin eğimi $f'(x)$ | $4{,}68$ | $0$ | $-3$ | $0$ | $4{,}68$ |
| Eğri orada | yükseliyor | döndü | iniyor | döndü | yükseliyor |

![x³ − 3x eğrisi. Yükselen kısımlarda çizilen yeşil kesikli teğetlerin yanında m büyüktür 0, inen kısımdaki kırmızı teğetin yanında m küçüktür 0 yazıyor. x = −1 ve x = 1'deki tepe ve çukur noktalarında sarı teğetler yatay, yanlarında m = 0.](gorsel/ayt-matematik/19-01-teget.svg "Eğri yükselirken teğet x ekseniyle dar açı yapar (eğim pozitif), inerken geniş açı yapar (eğim negatif).")

Eğrinin yükseldiği yerde teğet de yükselir: x ekseniyle pozitif yönde **dar açı** yapar, eğimi **pozitiftir**. Eğrinin indiği yerde teğet **geniş açı** yapar, eğimi **negatiftir**. Teğetin eğimi türev olduğuna göre türevin işareti fonksiyonun gidişini söyler.

**Kural.** $f$, $[a, b]$'de sürekli ve $(a, b)$'de türevlenebilir olsun. $(a, b)$'deki her $x$ için

1. $f'(x) > 0$ ise $f$, $[a, b]$'de **artandır**.
2. $f'(x) < 0$ ise $f$, $[a, b]$'de **azalandır**.
3. $f'(x) = 0$ ise $f$, $[a, b]$'de **sabittir**.

Sabit fonksiyonun grafiği yatay doğrudur; her noktadaki teğetin eğimi $m = \tan 0^\circ = 0$'dır.

> **Dikkat:** $f(x) = x^3$ bütün gerçek sayılarda artandır ($x_1 < x_2$ ise $x_1^3 < x_2^3$), ama $f'(0) = 0$'dır. Türevin **tek tek noktalarda** sıfır olması artanlığı bozmaz. Bu yüzden "her yerde artan" koşulu $f'(x) \ge 0$ olarak yazılır; yeter ki türev bir aralık boyunca sıfır kalmasın.

## İşaret tablosuyla aralık bulma

**Örnek.** $f(x) = x^3 - 3x^2 - 9x + 5$ fonksiyonunun artan ve azalan olduğu aralıkları bulalım.

1. Tanım kümesi: bütün gerçek sayılar.
2. Türev: $f'(x) = 3x^2 - 6x - 9 = 3(x^2 - 2x - 3) = 3(x + 1)(x - 3)$.
3. Kökler: $x = -1$ ve $x = 3$.
4. İşaret: $f'$ ikinci dereceden, baş katsayısı pozitif. Kökler dışında $+$, kökler arasında $-$. Kontrol için $x = 0$: $f'(0) = -9 < 0$.

![Üstte x³ − 3x² − 9x + 5 eğrisi; (−1, 10) noktasında tepe, (3, −22) noktasında çukur. Altında işaret tablosu: x satırında −1 ve 3; f′(x) satırında −1'den önce artı, −1 ile 3 arasında eksi, 3'ten sonra artı; f(x) satırında sırasıyla yukarı, aşağı, yukarı oklar.](gorsel/ayt-matematik/19-01-isaret.svg "Tablodaki her artı aralıkta eğri yükselir, eksi aralıkta iner. Okların döndüğü yerler türevin kökleridir.")

Sonuç: $f$, $(-\infty, -1)$ ve $(3, \infty)$ aralıklarında **artan**, $(-1, 3)$ aralığında **azalandır**. Kontrol: $f(-1) = 10$, $f(3) = -22$; $-1$'den $3$'e giderken değer gerçekten düşüyor.

![Akış şeması: tanım kümesini yaz; f′(x) türevini bul; f′ kökleri ve tanımsız noktalar; işaret tablosu kur; f′ büyüktür 0 olan aralıkta f artan, f′ küçüktür 0 olan aralıkta f azalan.](gorsel/ayt-matematik/19-01-adimlar.svg "Her artan ve azalan sorusu bu beş adımla çözülür.")

**Kural.** Artan ve azalan aralıkları bulmak için $f'(x) = 0$ denklemini çöz, $f'$'nin tanımsız olduğu noktaları da tabloya ekle ve her aralıkta $f'$'nin işaretine bak. Kökleri $f(x) = 0$ ile değil, $f'(x) = 0$ ile bulursun.

### Tanım kümesinde boşluk varsa

**Örnek.** $f(x) = x + \frac{4}{x}$ ($x \ne 0$).

$$f'(x) = 1 - \frac{4}{x^2} = \frac{x^2 - 4}{x^2} = \frac{(x - 2)(x + 2)}{x^2}$$

Payın kökleri $-2$ ve $2$; payda $x = 0$'da sıfır (fonksiyon orada tanımsız). Payda $x^2$ her zaman pozitif olduğundan işareti pay belirler:

| Aralık | $(-\infty, -2)$ | $(-2, 0)$ | $(0, 2)$ | $(2, \infty)$ |
|---|---|---|---|---|
| $f'(x)$ | $+$ | $-$ | $-$ | $+$ |
| $f$ | artan | azalan | azalan | artan |

$f$, $(-2, 0)$ ve $(0, 2)$ aralıklarının **her birinde ayrı ayrı** azalandır, ama $(-2, 2)$ aralığında azalan **değildir**: $f(-1) = -5$, $f(1) = 5$; $-1 < 1$ iken $f(-1) < f(1)$. Aradaki $x = 0$ tanım kümesinde yok.

## Her yerde artan (daima artan) fonksiyon

**Örnek.** $f(x) = x^3 + mx^2 + 12x - 1$ fonksiyonu bütün gerçek sayılarda artan olduğuna göre $m$ hangi aralıktadır?

Her $x$ için $f'(x) = 3x^2 + 2mx + 12 \ge 0$ olmalı. Baş katsayısı pozitif bir ikinci dereceden ifadenin hiç negatif olmaması için x eksenini kesmemesi gerekir; en fazla teğet olabilir: $\Delta \le 0$.

$$\Delta = (2m)^2 - 4 \cdot 3 \cdot 12 = 4m^2 - 144 \le 0 \quad\Rightarrow\quad m^2 \le 36 \quad\Rightarrow\quad -6 \le m \le 6$$

$m = 6$ de olur: o zaman $f'(x) = 3x^2 + 12x + 12 = 3(x + 2)^2$, yalnızca $x = -2$'de sıfır olur ve $f$ yine artandır ($x^3$ örneğindeki gibi). Bu koşulu sağlayan $13$ tam sayı vardır ($-6$'dan $6$'ya).

**Kural.** $f'(x) = ax^2 + bx + c$ ise

- $f$ her yerde artan $\iff a > 0$ ve $\Delta \le 0$,
- $f$ her yerde azalan $\iff a < 0$ ve $\Delta \le 0$.

## Türevin grafiği verilirse

**Örnek.** Bir $f$ fonksiyonunun **türevinin** grafiği aşağıdadır. $f'$ grafiği $x = -2$ ve $x = 4$'te x eksenini kesiyor, $x = 1$'de x eksenine teğet.

![Sarı renkli y = f′(x) eğrisi. x = −2'nin solunda ve x = 4'ün sağında x ekseninin üstünde, bu bölgeler yeşil ve yanlarında f artan yazıyor. −2 ile 4 arasında x ekseninin altında, x = 1'de eksene yalnızca değiyor; bu bölge kırmızı ve altında f azalan yazıyor.](gorsel/ayt-matematik/19-01-turev-grafigi.svg "Bu f′ grafiğidir, f grafiği değil. Eksenin üstü f artan, altı f azalan demektir.")

- Grafiğin x ekseninin **üstünde** kaldığı yerde $f'(x) > 0$: $f$ artan. Bunlar $(-\infty, -2)$ ve $(4, \infty)$.
- **Altında** kaldığı yerde $f'(x) < 0$: $f$ azalan. $x = 1$'de $f'$ sıfır olur ama işaret değişmez; bu yüzden $f$, $(-2, 4)$ aralığının tamamında azalandır.

**Kural.** $f'$ grafiğinde yalnızca **eksene göre konuma** (üstte mi, altta mı?) bak. $f'$ grafiğinin kendisinin yükselip alçalması $f$'nin artanlığını söylemez. Türevin çift katlı kökünde (eksene teğet olduğu yerde) işaret değişmez.

## ÖSYM tuzakları

> **Tanımsız noktanın üstünden atlamak:** $f(x) = x + \frac{4}{x}$, $(-2, 0)$ ve $(0, 2)$'de ayrı ayrı azalandır; "$(-2, 2)$'de azalan" seçeneği yanlıştır, çünkü $0$ tanım kümesinde değildir.

> **$\Delta < 0$ yazıp eşitliği atmak:** "Daima artan" koşulu $\Delta \le 0$'dır. $\Delta = 0$ iken türev tek bir noktada sıfır olur, fonksiyon yine artandır. Eşitliği atan, uç değerleri kaçırır ve tam sayı sayısını $2$ eksik bulur.

> **$f'$ grafiğini $f$ grafiği gibi okumak:** $f'$ grafiği verildiğinde "grafik yükseliyor, demek ki $f$ artan" denmez. $f$'nin artanlığını $f'$ grafiğinin **eksenin üstünde** olması söyler.

> **Çift katlı kökte işaret değiştirmek:** $(x - 1)^2$ çarpanı $x = 1$'de sıfır olur ama işaret değiştirmez. Tabloda bu kökün iki yanına aynı işaret yazılır.

> **Yanlış denklemi çözmek:** Artan ve azalan aralıklar $f'(x) = 0$'ın kökleriyle ayrılır; $f(x) = 0$'ın kökleri grafiğin x eksenini kestiği yerlerdir, gidişi söylemez.

## Kendini dene

### Soru 1
$f(x) = x^3 - 12x + 4$ fonksiyonunun azalan olduğu aralık aşağıdakilerden hangisidir?

A) $(-2, 2)$
B) $(-\infty, -2)$
C) $(0, 4)$
D) $(2, \infty)$
E) $(-4, 4)$

**Cevap:** A
**Çözüm:** $f'(x) = 3x^2 - 12 = 3(x - 2)(x + 2)$; kökler arasında negatif, yani $f$, $(-2, 2)$'de azalandır. $(-\infty, -2)$ ve $(2, \infty)$'da türev pozitiftir, $f$ artandır. $(-4, 4)$, türevin köklerini $\pm 2$ yerine $\pm 4$ ($12 \div 3$) alan birinin cevabıdır.

### Soru 2
$f(x) = -x^3 + 3x^2 + 9x$ fonksiyonunun artan olduğu aralık aşağıdakilerden hangisidir?

A) $(-\infty, -1)$
B) $(-1, 3)$
C) $(-3, 1)$
D) $(3, \infty)$
E) $(-\infty, 3)$

**Cevap:** B
**Çözüm:** $f'(x) = -3x^2 + 6x + 9 = -3(x - 3)(x + 1)$. Baş katsayı negatif olduğu için türev kökler arasında pozitiftir: $f$, $(-1, 3)$'te artandır. Baş katsayının işaretini görmeyen $(-\infty, -1)$ ya da $(3, \infty)$ seçer; $(-3, 1)$ köklerin işaretini ters alan birinin cevabıdır.

### Soru 3
Türevi $f'(x) = (x - 1)^2(x - 5)$ olan $f$ fonksiyonunun azalan olduğu en geniş aralık aşağıdakilerden hangisidir?

A) $(-\infty, 1)$
B) $(1, 5)$
C) $(-\infty, 5)$
D) $(1, \infty)$
E) $(5, \infty)$

**Cevap:** C
**Çözüm:** $(x - 1)^2 \ge 0$ olduğundan türevin işaretini $(x - 5)$ belirler: $x < 5$ iken $f'(x) \le 0$ ve türev yalnızca $x = 1$'de sıfırdır. Bu yüzden $f$, $(-\infty, 5)$'in tamamında azalandır. $x = 1$'de işaret değişti sanan $(-\infty, 1)$ ya da $(1, 5)$ seçer.

## Özet kartı

- $x_1 < x_2$ iken $f(x_1) < f(x_2)$: artan; $f(x_1) > f(x_2)$: azalan; eşit: sabit.
- $f' > 0$ ise artan (teğet dar açı), $f' < 0$ ise azalan (teğet geniş açı), $f' = 0$ ise sabit.
- Yöntem: $f'$'yi bul, kökleri ve tanımsız noktaları tabloya yaz, her aralıkta işarete bak.
- Tanımsız noktanın iki yanındaki aralıklar ayrı ayrı yazılır, birleştirilmez.
- Daima artan: $f' = ax^2 + bx + c$ için $a > 0$ ve $\Delta \le 0$ (azalan için $a < 0$).
- $f'$ grafiğinde eksenin üstü $f$ artan, altı $f$ azalan; çift katlı kökte işaret değişmez.

## Sonraki adım

Alıştırmaya geç (aşağıdaki düğme). Sonraki ders **Bir Fonksiyonun Ekstremum Noktaları**: işaret tablosunda okların döndüğü yerleri ($-1$'deki tepe, $3$'teki çukur) adlandıracak ve fonksiyonun en büyük ve en küçük değerlerini bulacaksın.
