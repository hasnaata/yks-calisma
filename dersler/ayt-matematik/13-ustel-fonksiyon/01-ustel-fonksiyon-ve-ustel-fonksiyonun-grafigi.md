---
baslik: Üstel Fonksiyon ve Üstel Fonksiyonun Grafiği
ders: ayt-matematik
sure: 25 dk
kaynak: MEBİ Konu Özeti 6e504dd280
guncelleme: 2026-12-12
---
# Üstel Fonksiyon ve Üstel Fonksiyonun Grafiği

<div class="giris" dir="rtl" lang="ar">

**الدرس ده عن إيه؟** عن الدالة الأسية (üstel fonksiyon)، يعني الدالة اللي المتغير فيها بيبقى في الأُس، زي 2 أُس x.

- هتعرف ليه الأساس (taban) لازم يبقى موجب ومايبقاش صفر ولا واحد.
- هتتعلم شكل الرسمة: بتعدّي دايمًا بالنقطة (0, 1)، وبتبقى متزايدة (artan) لو الأساس أكبر من 1، ومتناقصة (azalan) لو الأساس بين صفر وواحد.
- هتقارن بين أعداد أسية بإنك توحّد الأساس الأول، وتعرف الأساس من نقطة على الرسمة.

**ليه مهم؟** الدرس ده هو الأساس اللي هيتبني عليه اللوغاريتم (logaritma) في الدرس الجاي، وأسئلته في AYT بتيجي غالبًا معاه.

بص على الرسومات كويس، هتفهم منها شكل الدالة بسرعة.

</div>

**Bu dersin sonunda:** bir fonksiyonun üstel fonksiyon olup olmadığına tabanına bakarak karar verebilecek, $f(x) = a^x$ grafiğinin artan mı azalan mı olduğunu söyleyebilecek, grafikten tabanı bulabilecek ve üstel ifadeleri tabana göre sıralayabileceksin.

> **AYT'de yeri:** Üstel fonksiyon soruları genellikle logaritma sorularıyla birlikte gelir. Bu dersten doğrudan gelen kalıplar: "$f(x) = (m - 2)^x$ fonksiyonu azalan olduğuna göre $m$ hangi aralıktadır?", "grafiği verilen $f(x) = a^x$ fonksiyonu için $f(3)$ kaçtır?", "$a = 2^{0{,}4}$, $b = 4^{0{,}3}$, $c = 8^{0{,}1}$ sayılarının sıralaması nedir?" ve aynı eksende çizilmiş birkaç üstel grafikten tabanları sıralama.

## Önce hatırla

<details><summary>TYT'deki üslü sayılardan: $2^{-3}$, $\left(\frac{1}{3}\right)^{-2}$ ve $9^{\frac{1}{2}}$ kaçtır?</summary>
Negatif üs, tabanı ters çevirir: $2^{-3} = \frac{1}{2^3} = \frac{1}{8}$ ve $\left(\frac{1}{3}\right)^{-2} = 3^2 = 9$. Kesirli üs köktür: $9^{\frac{1}{2}} = \sqrt{9} = 3$. Bu üç kural, üstel fonksiyonun değerlerini hesaplarken hep kullanılır.
</details>

<details><summary>Fonksiyonlardan: Bir fonksiyonun tersinin de fonksiyon olması için ne gerekir?</summary>
Fonksiyon **bire bir** (farklı girdiler farklı çıktılara gider) ve **örten** (değer kümesinde boşta eleman kalmaz) olmalıdır. Bu derste üstel fonksiyonun bu iki özelliği taşıdığını göreceksin; tersi bir sonraki dersin konusu olan logaritma fonksiyonudur.
</details>

## Değişken üste çıkınca

$x^2$ ifadesinde değişken tabandadır; bu bir polinomdur. $2^x$ ifadesinde ise değişken **üstedir**. $x$ bir artınca $2^x$ iki katına çıkar:

| $x$ | $-2$ | $-1$ | $0$ | $1$ | $2$ | $3$ |
|---|---|---|---|---|---|---|
| $2^x$ | $\frac{1}{4}$ | $\frac{1}{2}$ | $1$ | $2$ | $4$ | $8$ |
| $\left(\frac{1}{2}\right)^x$ | $4$ | $2$ | $1$ | $\frac{1}{2}$ | $\frac{1}{4}$ | $\frac{1}{8}$ |

Her saat ikiye bölünen bakteriler, faizin faizi, radyoaktif maddenin azalması bu tür büyüme ve azalmaya örnektir. Bu derste bu davranışın fonksiyonunu tanıyacağız.

## Üstel fonksiyonun tanımı

**Örnek.** Aşağıdakilerden hangileri üstel fonksiyondur?

$$f_1(x) = 3^x, \quad f_2(x) = \left(\tfrac{2}{5}\right)^x, \quad f_3(x) = x^3, \quad f_4(x) = (-4)^x, \quad f_5(x) = 1^x, \quad f_6(x) = 2^{-x}$$

- $f_1$ ve $f_2$: taban pozitif ve $1$'den farklı; üstel fonksiyondur.
- $f_3$: değişken tabanda; üstel değil, polinom.
- $f_4$: $x = \frac{1}{2}$ için $(-4)^{\frac{1}{2}} = \sqrt{-4}$ gerçek sayı değildir. Negatif tabanla her gerçek $x$ için değer bulunamaz.
- $f_5$: her $x$ için $1^x = 1$; bu bir **sabit fonksiyondur**.
- $f_6$: $2^{-x} = \left(\frac{1}{2}\right)^x$; tabanı $\frac{1}{2}$ olan üstel fonksiyondur.

Taban $0$ da olamaz: $0^{-1} = \frac{1}{0}$ tanımsızdır.

**Kural.** $a \in \mathbb{R}^+ - \{1\}$ olmak üzere

$$f\colon \mathbb{R} \to \mathbb{R}^+, \quad f(x) = a^x$$

biçimindeki fonksiyonlara **üstel fonksiyon** denir. Yani üstel fonksiyonda taban **negatif olamaz**, **0 ya da 1 olamaz**.

![Karar şeması: f(x) = a üzeri x için önce a sıfırdan büyük mü diye bakılır; değilse üstel fonksiyon değildir. Büyükse a = 1 mi diye bakılır; evetse sabit fonksiyon y = 1 olur. Değilse a 1'den büyükse fonksiyon artan, küçükse azalandır.](gorsel/ayt-matematik/13-01-taban.svg "Tabana üç soru sor: pozitif mi, 1'e eşit mi, 1'den büyük mü?")

**Örnek 2.** $f(x) = (m + 1)^x$ fonksiyonu üstel fonksiyon olsun. Taban koşulu: $m + 1 > 0$ ve $m + 1 \ne 1$, yani $m > -1$ ve $m \ne 0$.

## Grafiğin özellikleri

**Örnek.** $f(x) = 2^x$ ve $g(x) = \left(\frac{1}{2}\right)^x$ grafiklerini yukarıdaki tablodan çizelim.

![İki koordinat düzlemi. Solda mavi y = 2 üzeri x eğrisi soldan sağa yükseliyor; üzerinde (−1, 1/2), (0, 1) ve (1, 2) noktaları işaretli. Sağda yeşil y = (1/2) üzeri x eğrisi soldan sağa iniyor; üzerinde (−1, 2), (0, 1) ve (1, 1/2) noktaları işaretli. İki eğri de x eksenine yaklaşıyor ama değmiyor.](gorsel/ayt-matematik/13-01-iki-durum.svg "İki grafik de (0, 1) noktasından geçer. a > 1 iken eğri sağa doğru yükselir, 0 < a < 1 iken sağa doğru alçalır.")

Grafiklere bakınca şunlar görülür:

1. **$(0, 1)$ noktası:** $a^0 = 1$ olduğundan her üstel fonksiyonun grafiği y eksenini $(0, 1)$ noktasında keser.
2. **$(1, a)$ ve $\left(-1, \frac{1}{a}\right)$ noktaları:** $f(1) = a$, $f(-1) = \frac{1}{a}$. Grafikte tabanı bulmanın en hızlı yolu budur.
3. **Hep x ekseninin üstünde:** $a^x > 0$'dır; görüntü kümesi $\mathbb{R}^+$'dır. Eğri x eksenine yaklaşır ama onu hiç kesmez.
4. **Artan ya da azalan:**

| Taban | Fonksiyon | Anlamı |
|---|---|---|
| $a > 1$ | **artan** | $x_1 < x_2 \Rightarrow a^{x_1} < a^{x_2}$ |
| $0 < a < 1$ | **azalan** | $x_1 < x_2 \Rightarrow a^{x_1} > a^{x_2}$ |

5. **Bire bir ve örten:** Artan ya da azalan olduğu için iki farklı $x$ aynı değeri vermez; $\mathbb{R}^+$'daki her sayı da bir $x$ için elde edilir. Bu yüzden $f\colon \mathbb{R} \to \mathbb{R}^+$, $f(x) = a^x$ fonksiyonunun tersi vardır. Bu ters fonksiyon **logaritma fonksiyonudur**.

**Örnek 2 (grafikten taban).** $f(x) = a^x$ fonksiyonunun grafiği $(-2, 16)$ noktasından geçiyor. $a^{-2} = 16$ ise $\frac{1}{a^2} = 16$, $a^2 = \frac{1}{16}$. Taban pozitif olmalı: $a = \frac{1}{4}$. Kontrol: $\left(\frac{1}{4}\right)^{-2} = 4^2 = 16$. Grafik azalandır ve $f\left(\frac{1}{2}\right) = \left(\frac{1}{4}\right)^{\frac{1}{2}} = \frac{1}{2}$.

**Örnek 3 (artan/azalan koşulu).** Tanım bölümündeki $f(x) = (m + 1)^x$ fonksiyonu artan olsun: $m + 1 > 1$, yani $m > 0$. Azalan olsaydı $0 < m + 1 < 1$, yani $-1 < m < 0$ olurdu.

### Üs kuralları fonksiyon diliyle

Üslü sayı kuralları $f(x) = a^x$ için şu eşitlikleri verir:

$$f(x_1 + x_2) = f(x_1) \cdot f(x_2), \qquad f(-x) = \frac{1}{f(x)}, \qquad f(x + 1) = a \cdot f(x)$$

Örneğin $f(x) = 3^x$ ise $f(5) = f(2) \cdot f(3) = 9 \cdot 27 = 243$.

## Taban değişince grafik nasıl değişir?

![İki koordinat düzlemi. Solda y = 2 üzeri x, y = 3 üzeri x ve y = 5 üzeri x eğrileri (0, 1) noktasında kesişiyor; sağ tarafta en dik olan 5 üzeri x, en yatık olan 2 üzeri x. Sağda y = (1/2) üzeri x, y = (1/3) üzeri x ve y = (1/5) üzeri x eğrileri (0, 1) noktasında kesişiyor; sol tarafta en dik olan (1/5) üzeri x, en yatık olan (1/2) üzeri x.](gorsel/ayt-matematik/13-01-aile.svg "Hepsi (0, 1) noktasından geçer. Taban 1'den uzaklaştıkça eğri y eksenine yaklaşır.")

**Örnek.** $x = 1$ iken $2^1 = 2$, $3^1 = 3$, $5^1 = 5$; $x = -1$ iken $2^{-1} = \frac{1}{2}$, $3^{-1} = \frac{1}{3}$, $5^{-1} = \frac{1}{5}$.

Yani $x > 0$ tarafında taban büyüdükçe eğri **yukarıda**, $x < 0$ tarafında **aşağıda** kalır. Taban büyüdükçe eğri y eksenine sokulur.

**Kural.**

- $a > 1$ iken $a$ arttıkça grafik **y eksenine yaklaşır** ($5^x$, $3^x$'ten daha diktir).
- $0 < a < 1$ iken $a$ arttıkça grafik **y ekseninden uzaklaşır** ($\left(\frac{1}{2}\right)^x$, $\left(\frac{1}{5}\right)^x$'ten daha yatıktır).

Kısacası taban $1$'den ne kadar uzaksa grafik o kadar diktir.

**Simetri.** $\left(\frac{1}{a}\right)^x = a^{-x}$ olduğundan $y = \left(\frac{1}{a}\right)^x$ grafiği, $y = a^x$ grafiğinin **y eksenine göre simetriğidir**: $a^x$ grafiğinde $(t, a^t)$ noktası varsa öbür grafikte $(-t, a^t)$ noktası vardır. Şekildeki $2^x$ ile $\left(\frac{1}{2}\right)^x$ eğrileri böyle bir çifttir.

## Üstel ifadeleri sıralamak

**Örnek.** $a = 2^{0{,}4}$, $b = \left(\frac{1}{2}\right)^{1}$, $c = 4^{0{,}3}$ sayılarını sıralayalım.

Hepsini aynı tabana, $2$'ye çevir: $b = 2^{-1}$, $c = (2^2)^{0{,}3} = 2^{0{,}6}$. Taban $2 > 1$, fonksiyon artan; büyük üs büyük sayı verir. Üsler $-1 < 0{,}4 < 0{,}6$ olduğundan

$$b < a < c$$

**Örnek 2.** $\left(\frac{1}{3}\right)^{0{,}2}$ ile $\left(\frac{1}{3}\right)^{0{,}5}$: taban $1$'den küçük, fonksiyon azalan; küçük üs **büyük** sayı verir. $\left(\frac{1}{3}\right)^{0{,}2} > \left(\frac{1}{3}\right)^{0{,}5}$.

**Kural.** Üstel sayıları karşılaştırmak için önce **tabanları eşitle**. Taban $1$'den büyükse üslerin sırası korunur, $0$ ile $1$ arasındaysa ters döner.

## Kaydırılmış üstel grafik

**Örnek.** $g(x) = 2^x - 4$ fonksiyonunun grafiği, $y = 2^x$ grafiğinin $4$ birim aşağı kaydırılmışıdır.

- y eksenini kestiği yer: $g(0) = 1 - 4 = -3$.
- x eksenini kestiği yer: $2^x = 4$, $x = 2$.
- $2^x > 0$ olduğundan $g(x) > -4$ olur; grafik $y = -4$ doğrusuna yaklaşır ama ona değmez. Görüntü kümesi $(-4, \infty)$ aralığıdır.

## ÖSYM tuzakları

> **Taban koşulunda $1$'i unutmak:** $f(x) = (m - 2)^x$ üstel fonksiyonsa $m - 2 > 0$ **ve** $m - 2 \ne 1$ olmalıdır. Yalnızca $m > 2$ yazan, $m = 3$ değerini yanlışlıkla kabul eder.

> **Negatif üssü azalan sanmak:** $2^{-x}$ ifadesinin tabanı aslında $\frac{1}{2}$'dir, fonksiyon azalandır. Tersine $\left(\frac{1}{3}\right)^{-x} = 3^x$ artandır. Önce ifadeyi $a^x$ biçimine getir.

> **Sıralamada tabanı eşitlemeden üslere bakmak:** $4^{0{,}3}$ ile $2^{0{,}4}$ karşılaştırılırken $0{,}3 < 0{,}4$ diye sonuç çıkarılamaz; $4^{0{,}3} = 2^{0{,}6}$'dır.

> **Azalan tabanda sırayı korumak:** $0 < a < 1$ iken üssü büyük olan sayı **küçüktür**.

> **Grafiği x eksenini kesiyor sanmak:** $a^x$ hiçbir zaman $0$ ya da negatif olmaz. $a^x = 0$ ya da $a^x = -2$ denkleminin çözümü yoktur.

## Kendini dene

### Soru 1
$f(x) = (2m - 5)^x$ fonksiyonu azalan bir üstel fonksiyon olduğuna göre $m$ hangi aralıktadır?

A) $2 < m < \frac{5}{2}$
B) $\frac{5}{2} < m < 3$
C) $m > \frac{5}{2}$
D) $m > 3$
E) $3 < m < \frac{7}{2}$

**Cevap:** B
**Çözüm:** Azalan üstel fonksiyonda taban $0$ ile $1$ arasındadır: $0 < 2m - 5 < 1$, yani $5 < 2m < 6$, $\frac{5}{2} < m < 3$. C yalnızca üstel olma koşulunun bir kısmıdır ($2m - 5 > 0$); D artan olma koşuludur.

### Soru 2
$f(x) = a^x$ üstel fonksiyonu için her $x$ gerçek sayısında $f(x + 1) - f(x) = 2 \cdot f(x)$ olduğuna göre $a$ kaçtır?

A) $\frac{1}{2}$
B) $2$
C) $3$
D) $4$
E) $9$

**Cevap:** C
**Çözüm:** $f(x + 1) = a \cdot a^x$ olduğundan $a \cdot a^x - a^x = 2a^x$, yani $a^x(a - 1) = 2a^x$. $a^x \ne 0$ olduğu için iki taraf $a^x$'e bölünür: $a - 1 = 2$, $a = 3$. $a - 1$ yerine yalnızca $a$ yazan $2$ bulur.

### Soru 3
$y = 5^x$ fonksiyonunun grafiğinin y eksenine göre simetriği aşağıdaki fonksiyonlardan hangisinin grafiğidir?

A) $y = \left(\frac{1}{5}\right)^x$
B) $y = -5^x$
C) $y = 5^x - 1$
D) $y = x^5$
E) $y = (-5)^x$

**Cevap:** A
**Çözüm:** y eksenine göre simetride $x$ yerine $-x$ gelir: $y = 5^{-x} = \left(\frac{1}{5}\right)^x$. $y = -5^x$, x eksenine göre simetriktir; $(-5)^x$ ise negatif tabanlı olduğu için fonksiyon bile belirtmez.

## Özet kartı

- Üstel fonksiyon: $f\colon \mathbb{R} \to \mathbb{R}^+$, $f(x) = a^x$; taban $a > 0$ ve $a \ne 1$.
- Her üstel grafik $(0, 1)$ noktasından geçer; $f(1) = a$, $f(-1) = \frac{1}{a}$.
- Grafik hep x ekseninin üstündedir, x eksenini kesmez; görüntü kümesi $\mathbb{R}^+$.
- $a > 1$ ise artan, $0 < a < 1$ ise azalan; bire bir ve örten, tersi logaritma fonksiyonu.
- Taban $1$'den uzaklaştıkça grafik y eksenine yaklaşır; $a^x$ ile $\left(\frac{1}{a}\right)^x$ y eksenine göre simetriktir.
- Sıralamada tabanları eşitle: $a > 1$ ise üslerin sırası korunur, $0 < a < 1$ ise ters döner.

## Sonraki adım

Alıştırmaya geç (aşağıdaki düğme). Sonraki ders **Logaritma Fonksiyonu ve Logaritma Fonksiyonunun Grafiği**: üstel fonksiyonun tersini kuracak, $a^x = b$ denkleminde $x$'i bulmayı öğreneceksin.
