---
baslik: Logaritma Fonksiyonu ve Logaritma Fonksiyonunun Grafiği
ders: ayt-matematik
sure: 25 dk
kaynak: MEBİ Konu Özeti 56a37c6b63
guncelleme: 2026-12-12
---
# Logaritma Fonksiyonu ve Logaritma Fonksiyonunun Grafiği

<div class="giris" dir="rtl" lang="ar">

**الدرس ده عن إيه؟** عن اللوغاريتم (logaritma): الدالة العكسية للدالة الأسية (üstel fonksiyon)، واللي بتجاوب على سؤال «الأساس ده لازم يترفع لأُس كام علشان يدّينا الرقم ده؟».

- هتعرف تحوّل أي مساواة أسية للوغاريتم والعكس، وتلاقي معكوس الدالة (ters fonksiyon).
- هتتعلم شروط إن اللوغاريتم يبقى معرّف: الأساس (taban) موجب ومش واحد، واللي جوّه موجب، وتطلع منها مجال الدالة (tanım kümesi).
- هتقرا رسمة اللوغاريتم: إمتى بتبقى متزايدة (artan) وإمتى متناقصة (azalan)، وإزاي الأساس بيغيّر شكلها، وإيه اللي بيحصل لما نعمل لها إزاحة (öteleme).

**ليه مهم؟** أسئلة المجال والمعكوس والرسم من الأنماط اللي بتيجي في AYT، والدرس ده أساس كل دروس اللوغاريتم اللي بعده.

الفكرة كلها في علاقة واحدة، ولو مسكتها هتلاقي الباقي سهل.

</div>

**Bu dersin sonunda:** üstel bir eşitliği logaritma ile yazabilecek, $\log_{g(x)} h(x)$ fonksiyonunun tanım kümesini bulabilecek, üstel ve logaritmik fonksiyonların tersini yazabilecek ve $y = \log_a(x - b)$ grafiğini okuyup çizebileceksin.

> **AYT'de yeri:** "$f(x) = \log_{x-2}(8 - x)$ fonksiyonunun tanım kümesinde kaç tam sayı vardır?", "$f(x) = 3^{x-1} + 2$ ise $f^{-1}(x)$ nedir?", "Grafiği verilen $f(x) = \log_a(x + b)$ için $a + b$ kaçtır?" ve "Grafikleri verilen logaritma fonksiyonlarının tabanlarını sıralayınız." kalıpları gelir. Logaritmanın özellikleri ve denklemleri bu dersin üzerine kurulur.

## Önce hatırla

<details><summary>Üstel fonksiyondan: $f(x) = a^x$ ($a > 0$, $a \ne 1$) fonksiyonunun grafiği y eksenini hangi noktada keser? Neden?</summary>
$f(0) = a^0 = 1$ olduğu için her üstel fonksiyon y eksenini $(0, 1)$ noktasında keser. Taban ne olursa olsun bu nokta değişmez.
</details>

<details><summary>Üstel fonksiyondan: $f(x) = \left(\frac{1}{3}\right)^x$ artan mı, azalan mı? $f(-2)$ kaçtır?</summary>
Taban $0$ ile $1$ arasında, fonksiyon **azalandır**. $f(-2) = \left(\frac{1}{3}\right)^{-2} = 3^2 = 9$.
</details>

## Neden logaritma?

**Örnek.** $2^x = 16$ denkleminde $x = 4$, $3^x = 9$ denkleminde $x = 2$ olduğunu hemen görürsün. Peki $3^x = 10$ ise?

$3^2 = 9 < 10 < 27 = 3^3$ olduğundan $x$, $2$ ile $3$ arasında bir gerçek sayıdır; tam sayı değildir. Bu sayıyı yazabilmek için yeni bir gösterim gerekir: $x = \log_3 10$ (yaklaşık $2{,}096$). "3 tabanına göre 10'un logaritması" diye okunur.

**Kural.** $a > 0$ ve $a \ne 1$ olmak üzere

$$y = a^x \iff x = \log_a y$$

Logaritma şu sorunun cevabıdır: "$a$ sayısının **kaçıncı kuvveti** $y$'yi verir?" Burada $a$ **taban**dır.

| Üstel yazılış | Logaritmik yazılış |
|---|---|
| $2^5 = 32$ | $\log_2 32 = 5$ |
| $10^{-2} = 0{,}01$ | $\log_{10} 0{,}01 = -2$ |
| $9^{1/2} = 3$ | $\log_9 3 = \frac{1}{2}$ |
| $\left(\frac{1}{2}\right)^{-3} = 8$ | $\log_{1/2} 8 = -3$ |
| $a^0 = 1$ | $\log_a 1 = 0$ |
| $a^1 = a$ | $\log_a a = 1$ |

Son iki satır her taban için geçerlidir: logaritma grafiği her zaman $(1, 0)$ ve $(a, 1)$ noktalarından geçer.

**Örnekler.** Bilinmeyeni bulmak için logaritmayı üstel biçime çevir:

- $\log_4 x = \frac{3}{2}$ ise $x = 4^{3/2} = (\sqrt{4})^3 = 8$.
- $\log_x 27 = 3$ ise $x^3 = 27$, $x = 3$.
- $\log_2(\log_3 x) = 1$ ise önce dıştaki: $\log_3 x = 2^1 = 2$, sonra $x = 3^2 = 9$.

## Logaritma fonksiyonu: üstel fonksiyonun tersi

$f\colon \mathbb{R} \to \mathbb{R}^+$, $f(x) = a^x$ üstel fonksiyonu birebir ve örtendir; bu yüzden tersi vardır. Bu ters fonksiyona **$a$ tabanına göre logaritma fonksiyonu** denir:

$$f^{-1}\colon \mathbb{R}^+ \to \mathbb{R}, \qquad f^{-1}(x) = \log_a x$$

| | Üstel $y = a^x$ | Logaritma $y = \log_a x$ |
|---|---|---|
| Tanım kümesi | $\mathbb{R}$ | $\mathbb{R}^+$ (yalnızca pozitif sayılar) |
| Görüntü kümesi | $\mathbb{R}^+$ | $\mathbb{R}$ |
| Her zaman geçtiği nokta | $(0, 1)$ | $(1, 0)$ |
| Yaklaştığı eksen | x ekseni | y ekseni |

Tersi birebir ve örten olan logaritma fonksiyonu da **birebir ve örtendir**. Birbirinin tersi olan iki fonksiyonun grafikleri **$y = x$ doğrusuna göre simetriktir**: $(p, q)$ noktası $a^x$ grafiğinde ise $(q, p)$ noktası $\log_a x$ grafiğindedir.

![Koordinat düzleminde mavi y = 2 üzeri x eğrisi, yeşil y = log 2 tabanında x eğrisi ve kırmızı kesikli y = x doğrusu. Mavi eğride (0, 1) ve (2, 4), yeşil eğride (1, 0) ve (4, 2) noktaları işaretli; eşleşen noktalar noktalı çizgiyle birleştirilmiş.](gorsel/ayt-matematik/14-01-ters.svg "Noktalı çizgiler y = x doğrusuna diktir: her noktanın koordinatları yer değiştirir. (2, 4) noktası (4, 2) olur.")

**Örnek 1.** $f(x) = 3^{x-1} + 2$ fonksiyonunun tersini bulalım.

$$y = 3^{x-1} + 2 \;\Rightarrow\; y - 2 = 3^{x-1} \;\Rightarrow\; x - 1 = \log_3(y - 2) \;\Rightarrow\; x = \log_3(y - 2) + 1$$

$x$ ile $y$ yer değiştirir: $f^{-1}(x) = \log_3(x - 2) + 1$. Kontrol: $f(1) = 3^0 + 2 = 3$ ve $f^{-1}(3) = \log_3 1 + 1 = 1$.

**Örnek 2.** $f(x) = \log_2(x + 3) - 1$ ise

$$y + 1 = \log_2(x + 3) \;\Rightarrow\; x + 3 = 2^{y+1} \;\Rightarrow\; f^{-1}(x) = 2^{x+1} - 3$$

Kontrol: $f(5) = \log_2 8 - 1 = 2$ ve $f^{-1}(2) = 2^3 - 3 = 5$.

**Kural.** Tersini bulurken önce yalnız bırak (üstel ya da logaritmalı kısmı tek başına bırak), sonra tanımı uygula: $a^{\square} = y \iff \square = \log_a y$. Yalnızca bir değer soruluyorsa tersi yazmana gerek yok: $f^{-1}(k) = m \iff f(m) = k$.

## Tanımlı olma koşulları

**Örnek.** $f(x) = \log_{x-2}(8 - x)$ fonksiyonunun tanım kümesinde kaç tam sayı vardır?

- İfade pozitif: $8 - x > 0 \Rightarrow x < 8$
- Taban pozitif: $x - 2 > 0 \Rightarrow x > 2$
- Taban 1 değil: $x - 2 \ne 1 \Rightarrow x \ne 3$

Tanım kümesi $(2, 8) - \{3\}$. Tam sayılar $4, 5, 6, 7$: **4 tane**.

**Kural.** $f(x) = \log_{g(x)} h(x)$ fonksiyonunun tanımlı olması için üç koşul birlikte sağlanmalıdır:

$$g(x) > 0, \qquad g(x) \ne 1, \qquad h(x) > 0$$

![Akış şeması: Taban g(x), ifade h(x). Üç kol: h(x) > 0 çöz, g(x) > 0 çöz, g(x) ≠ 1 değeri at. Üç kol birleşir: üçünün kesişimi tanım kümesidir.](gorsel/ayt-matematik/14-01-tanim.svg "Üç koşulu ayrı ayrı çöz, sonra ortak kısmı al. Kırmızı kutudaki adım en sık unutulanıdır.")

**Örnek 2.** $f(x) = \log_5(x^2 - 4x)$: taban sabit ve uygun, yalnızca $x^2 - 4x > 0$ gerekir. $x(x - 4) > 0$ eşitsizliği $x < 0$ ya da $x > 4$ için sağlanır. Tanım kümesi $(-\infty, 0) \cup (4, \infty)$.

Taban neden $1$ olamaz? $1$'in her kuvveti $1$'dir; $1^x = 5$ denkleminin çözümü yoktur. Taban neden pozitif olmalı? $(-2)^{1/2}$ gibi kuvvetler gerçek sayı değildir. İfade neden pozitif olmalı? Pozitif tabanın hiçbir kuvveti $0$ ya da negatif olmaz.

## Logaritma fonksiyonunun grafiği

![Yan yana iki grafik. Solda mavi, artan y = log a tabanında x eğrisi; (1, 0) ve (a, 1) noktaları işaretli, a 1'in sağında; başlık a > 1: artan. Sağda yeşil, azalan eğri; (a, 1) noktası 0 ile 1 arasında, (1, 0) işaretli; başlık 0 < a < 1: azalan.](gorsel/ayt-matematik/14-01-grafik.svg "İki grafik de (1, 0) noktasından geçer ve y eksenine yaklaşır ama onu kesmez. y = 1 değerini veren x, tabanın kendisidir.")

| | $a > 1$ | $0 < a < 1$ |
|---|---|---|
| Fonksiyon | **artan** | **azalan** |
| $0 < x < 1$ iken | $\log_a x < 0$ | $\log_a x > 0$ |
| $x > 1$ iken | $\log_a x > 0$ | $\log_a x < 0$ |
| $x$, $0$'a yaklaşırken | $y \to -\infty$ | $y \to +\infty$ |
| Ortak | $(1, 0)$ ve $(a, 1)$ noktaları; y ekseni asimptottur | |

Artan fonksiyonda büyük girdi büyük çıktı verir: $\log_2 5 < \log_2 7$. Azalanda sıra ters döner: $\log_{1/2} 5 > \log_{1/2} 7$.

**Örnek.** $f(x) = \log_a x$ grafiği $(9, -2)$ noktasından geçiyor. $a$ kaçtır? $\log_a 9 = -2$ ise $a^{-2} = 9$, $a^2 = \frac{1}{9}$, $a = \frac{1}{3}$ (taban pozitif). Grafik azalandır; $x = 9 > 1$ iken $y < 0$ olması bununla uyumludur.

### Tabanın etkisi

![Yan yana iki grafik. Solda a > 1 için log 2, log 3 ve log 9 tabanlı eğriler; kırmızı kesikli y = 1 doğrusu eğrileri sırasıyla x = 2, 3 ve 9'da kesiyor; x > 1 için en üstte log 2, en altta log 9. Sağda 0 < a < 1 için log 1/2, log 1/3, log 1/9 eğrileri; x > 1 için x eksenine en yakın log 1/9, en uzak log 1/2.](gorsel/ayt-matematik/14-01-taban.svg "Solda y = 1 doğrusunun eğriyi kestiği yerin x değeri o eğrinin tabanıdır. Sağda taban 1'e yaklaştıkça kol x ekseninden uzaklaşır.")

- $a > 1$ iken taban **arttıkça** grafiğin kolu **x eksenine yaklaşır**: $\log_3 9 = 2$ ama $\log_9 9 = 1$.
- $0 < a < 1$ iken taban **arttıkça** grafiğin kolu **x ekseninden uzaklaşır**: $\log_{1/9} 9 = -1$ ama $\log_{1/3} 9 = -2$.

**Kural (tabanları sıralamak).** Grafiklere $y = 1$ doğrusunu çiz. Bu doğru $y = \log_a x$ grafiğini $x = a$ noktasında keser; kesim noktalarının x değerlerini soldan sağa okumak, tabanları küçükten büyüğe sıralamaktır. Azalan grafiklerin tabanı $1$'den küçük, artanlarınki $1$'den büyüktür.

## Ötelenmiş grafik: $y = \log_a(x - b)$

**Örnek.** $y = \log_2(x - 2)$ grafiğini çizelim. İçerisi pozitif olmalı: $x > 2$. $x = 3$ için $y = \log_2 1 = 0$, $x = 4$ için $y = \log_2 2 = 1$.

![Koordinat düzleminde gri y = log 2 tabanında x eğrisi (1, 0) ve (2, 1) noktalarından geçiyor. Mavi y = log 2 tabanında (x − 2) eğrisi (3, 0) ve (4, 1) noktalarından geçiyor. Kırmızı kesikli x = 2 doğrusu mavi eğrinin yaklaştığı dikey doğru. Sarı ok (2, 1) noktasından (4, 1) noktasına uzanıyor.](gorsel/ayt-matematik/14-01-oteleme.svg "Bütün grafik 2 birim sağa kayar. Mavi eğri x = 2 doğrusuna yaklaşır ama onu kesmez.")

**Kural.** $y = \log_a(x - b)$ grafiği, $y = \log_a x$ grafiğinin $b$ birim sağa ötelenmişidir ($b < 0$ ise sola).

- Tanım kümesi $x > b$; grafik $x = b$ doğrusuna yaklaşır (dikey asimptot).
- x eksenini $x - b = 1$, yani $(b + 1, 0)$ noktasında keser.
- $a > 1$ ise artan, $0 < a < 1$ ise azalandır.

Sona $+c$ eklenirse grafik ayrıca $c$ birim yukarı kayar (fonksiyon dönüşümlerinden bildiğin gibi).

**Örnek 2.** $f(x) = \log_2(x + 1) - 3$:

- Asimptot: $x + 1 = 0 \Rightarrow x = -1$.
- y eksenini kestiği nokta: $f(0) = \log_2 1 - 3 = -3$, yani $(0, -3)$.
- x eksenini kestiği nokta: $\log_2(x + 1) = 3 \Rightarrow x + 1 = 8 \Rightarrow x = 7$, yani $(7, 0)$.

## ÖSYM tuzakları

> **Taban $\ne 1$ koşulunu unutmak:** $\log_{x-2}(8 - x)$ için $x > 2$ ve $x < 8$ yazıp durmak; $x = 3$'te taban $1$ olur ve fonksiyon tanımsızdır. Tam sayı sayarken bir fazla bulursun.

> **Tanımı ters çevirmek:** $\log_a y = x$ ise $y = a^x$'tir; $x = a^y$ ya da $a = y^x$ değil. Taban hep tabanda kalır.

> **Negatif taban seçmek:** $a^2 = \frac{1}{9}$ ise $a = \pm\frac{1}{3}$ değil, yalnızca $a = \frac{1}{3}$; taban pozitiftir.

> **Ters fonksiyonda kaydırmayı yanlış yöne taşımak:** $3^{x-1} + 2$'nin tersinde $+2$ logaritmanın içine ($x - 2$), $-1$ dışarıya ($+1$) geçer; işaretler değişir.

> **Taban büyüdükçe grafik "daha hızlı artar" sanmak:** $x > 1$ iken $\log_9 x < \log_3 x$. Büyük tabanın kuvveti daha az olmalıdır.

## Kendini dene

### Soru 1
$\log_{1/2} x = -4$ olduğuna göre $x$ kaçtır?

A) $\frac{1}{16}$
B) $\frac{1}{8}$
C) $8$
D) $16$
E) $32$

**Cevap:** D
**Çözüm:** Tanıma göre $x = \left(\frac{1}{2}\right)^{-4} = 2^4 = 16$. Eksi üssü görmeyen $\left(\frac{1}{2}\right)^4 = \frac{1}{16}$ bulur. $\frac{1}{8}$ ve $8$, üssü $3$ almaktan gelir.

### Soru 2
$f(x) = \log_{5-x}(x + 3)$ fonksiyonunun tanım kümesinde kaç tam sayı vardır?

A) 5
B) 6
C) 7
D) 8
E) 9

**Cevap:** B
**Çözüm:** $x + 3 > 0 \Rightarrow x > -3$; $5 - x > 0 \Rightarrow x < 5$; $5 - x \ne 1 \Rightarrow x \ne 4$. Tanım kümesi $(-3, 5) - \{4\}$; tam sayılar $-2, -1, 0, 1, 2, 3$, yani 6 tane. Taban $\ne 1$ koşulunu unutan $4$'ü de sayıp 7 bulur; uçları da katan 8 ya da 9 bulur.

### Soru 3
$f(x) = 5^{x+2} - 1$ olduğuna göre $f^{-1}(x)$ aşağıdakilerden hangisidir?

A) $\log_5(x - 1) + 2$
B) $\log_5(x + 1) + 2$
C) $\log_5(x + 1) - 2$
D) $\log_5(x - 2) + 1$
E) $\log_5(x + 2) - 1$

**Cevap:** C
**Çözüm:** $y + 1 = 5^{x+2}$, $x + 2 = \log_5(y + 1)$, $x = \log_5(y + 1) - 2$. Kontrol: $f(-2) = 1 - 1 = 0$ ve $\log_5 1 - 2 = -2$. B, $-2$'yi karşıya geçirirken işaret değiştirmeyi unutmaktır; E, sayıların yerini değiştirmektir.

## Özet kartı

- $y = a^x \iff x = \log_a y$ ($a > 0$, $a \ne 1$); $\log_a 1 = 0$, $\log_a a = 1$.
- $\log_a x$, $a^x$'in tersidir: tanım kümesi $\mathbb{R}^+$, görüntü kümesi $\mathbb{R}$; grafikler $y = x$'e göre simetrik.
- $\log_{g(x)} h(x)$ tanımlı: $g(x) > 0$, $g(x) \ne 1$, $h(x) > 0$.
- $a > 1$ artan, $0 < a < 1$ azalan; grafik $(1, 0)$ ve $(a, 1)$'den geçer, y eksenine yaklaşır.
- Tabanları sıralamak için $y = 1$ doğrusunu çiz: kesim noktasının x değeri tabandır.
- $y = \log_a(x - b)$: asimptot $x = b$, x eksenini $(b + 1, 0)$'da keser.

## Sonraki adım

Alıştırmaya geç (aşağıdaki düğme). Sonraki ders **10 ve e tabanında Logaritma Fonksiyonu**: en çok kullanılan iki taban olan $10$ (onluk logaritma, $\log x$) ve $e$ sayısı (doğal logaritma, $\ln x$) ile tanışacaksın. Bugünkü tanım ve grafik kuralları orada da aynen geçerli.
