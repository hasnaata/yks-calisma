---
baslik: İki Fonksiyonun Grafiği Arasında Kalan Sınırlı Bölgenin Alanı
ders: ayt-matematik
sure: 25 dk
kaynak: MEBİ Konu Özeti 48a99296bf
guncelleme: 2026-12-12
---
# İki Fonksiyonun Grafiği Arasında Kalan Sınırlı Bölgenin Alanı

<div class="giris" dir="rtl" lang="ar">

**الدرس ده عن إيه؟** عن المساحة (alan) اللي محصورة بين رسمتين لدالتين، مش بين الرسمة ومحور x بس.

- هتعرف إن المساحة دي هي التكامل المحدد (belirli integral) لـ «اللي فوق ناقص اللي تحت».
- هتتعلم تجيب حدود التكامل من نقط التقاطع (kesişim noktaları) لما تحل f(x) = g(x).
- هتعرف تقسم المنطقة لأجزاء لما الرسمتين يقطعوا بعض، وتجمع مساحة كل جزء لوحده.

**ليه مهم؟** سؤال «احسب المساحة اللي بين القطع المكافئ (parabol) والخط المستقيم (doğru)» من أشهر أسئلة التكامل في AYT، وغلطة الإشارة فيه بتتكرر كتير.

القاعدة واحدة وسهلة، وكل حالة جاية بمثال محلول ورسمة.

</div>

**Bu dersin sonunda:** iki fonksiyonun grafikleri arasında kalan sınırlı bölgenin alanını, kesişim noktalarını bulup "üstteki eksi alttaki" fonksiyonun belirli integraliyle hesaplayabileceksin.

> **AYT'de yeri:** "$y = x^2 - 1$ parabolü ile $y = x + 1$ doğrusu arasında kalan bölgenin alanı kaç birimkaredir?" gibi doğrudan hesap soruları; alanı verilip bir parametrenin sorulduğu sorular ve grafik üzerinde alanları verilmiş bölgelerden integral değeri isteyen yorum soruları gelir.

## Önce hatırla

<details><summary>Belirli integral ile alan hesabından: $y = x^2 - 4$ eğrisi, x ekseni ve $x = 0$, $x = 3$ doğruları arasında kalan bölgenin alanı kaçtır?</summary>
Fonksiyon $[0, 2]$'de negatif, $[2, 3]$'te pozitif. Negatif parçanın integrali eksiyle alınır: $-\int_0^2 (x^2 - 4)\,dx = \frac{16}{3}$ ve $\int_2^3 (x^2 - 4)\,dx = \frac{7}{3}$. Alan $\frac{16}{3} + \frac{7}{3} = \frac{23}{3}$ birimkare.
</details>

<details><summary>Belirli integral ile alan hesabından: $\int_{-1}^{2} x\,dx$ değeri ile $y = x$ doğrusu, x ekseni ve $x = -1$, $x = 2$ doğruları arasındaki alan aynı mıdır?</summary>
Hayır. İntegral $\frac{4}{2} - \frac{1}{2} = \frac{3}{2}$; x ekseninin altındaki üçgen ($\frac{1}{2}$) eksi sayılır. Alan ise iki üçgenin toplamı: $\frac{1}{2} + 2 = \frac{5}{2}$. Alan hiçbir zaman negatif olmaz.
</details>

## Üstteki eksi alttaki

Geçen derste alanı hep bir eğri ile **x ekseni** arasında hesapladın. x ekseni de aslında bir fonksiyonun grafiğidir: $y = 0$. Şimdi x ekseninin yerine ikinci bir fonksiyon koyuyoruz.

**Örnek.** $f(x) = x^2 + 2$ ve $g(x) = x$ fonksiyonlarının grafikleri ile $x = 0$ ve $x = 3$ doğruları arasında kalan bölgenin alanını bulalım.

![Koordinat düzleminde mavi f(x) = x² + 2 parabolü ve yeşil g(x) = x doğrusu. x = 0 ile x = 3 arasında parabol ile doğru arasındaki bölge açık mavi, A ile işaretli. Doğrunun altında x eksenine kadar olan üçgen bölge sarı, A₁ ile işaretli.](gorsel/ayt-matematik/21-05-fark.svg "f'nin altındaki bütün alan A + A₁'dir. Bundan g'nin altındaki A₁'i çıkarınca yalnızca A kalır.")

Şekle bak: $f$'nin grafiği ile x ekseni arasındaki bölge, mavi $A$ ile sarı $A_1$'in birleşimidir. $g$'nin altında ise yalnızca $A_1$ var:

$$\int_0^3 f(x)\,dx = A + A_1, \qquad \int_0^3 g(x)\,dx = A_1$$

Çıkarırsak $A_1$ gider:

$$A = \int_0^3 f(x)\,dx - \int_0^3 g(x)\,dx = \int_0^3 \big(f(x) - g(x)\big)\,dx$$

Hesap: $\int_0^3 (x^2 + 2)\,dx = 9 + 6 = 15$ ve $\int_0^3 x\,dx = \frac{9}{2}$. Buradan $A = 15 - \frac{9}{2} = \frac{21}{2}$ birimkare.

Aynı sonucu tek integralle de bulursun: $\int_0^3 (x^2 - x + 2)\,dx = 9 - \frac{9}{2} + 6 = \frac{21}{2}$.

**Kural.** $[a, b]$ aralığında $f(x) \ge g(x)$ ise $f$ ve $g$'nin grafikleri ile $x = a$, $x = b$ doğruları arasında kalan sınırlı bölgenin alanı:

$$A = \int_a^b \big(f(x) - g(x)\big)\,dx$$

Yani integralin içine **üstteki fonksiyon eksi alttaki fonksiyon** yazılır. $g(x) = 0$ alınırsa geçen dersteki formüle dönersin.

## Sınırlar kesişim noktalarıdır

Çoğu soruda $x = a$, $x = b$ doğruları verilmez: bölge, iki grafiğin kendisi tarafından kapatılır. O zaman sınırlar, grafiklerin **kesiştiği noktaların apsisleridir**.

**Örnek.** $f(x) = -x^2 + 4x$ parabolü ile $g(x) = x$ doğrusu arasında kalan sınırlı bölgenin alanını bulalım.

**1. Kesişim:** $-x^2 + 4x = x \Rightarrow x^2 - 3x = 0 \Rightarrow x(x - 3) = 0$. Kesişim apsisleri $x = 0$ ve $x = 3$.

**2. Üstteki hangisi?** Aralıktan bir değer dene: $x = 1$ için $f(1) = 3$, $g(1) = 1$. Parabol üstte.

**3. İntegral:**

$$A = \int_0^3 \big((-x^2 + 4x) - x\big)\,dx = \int_0^3 (-x^2 + 3x)\,dx = \left[-\frac{x^3}{3} + \frac{3x^2}{2}\right]_0^3 = -9 + \frac{27}{2} = \frac{9}{2}$$

![Koordinat düzleminde aşağı açılan mavi f(x) = −x² + 4x parabolü ve yeşil g(x) = x doğrusu. İkisi O noktasında ve (3, 3) noktasında kesişiyor. Aradaki bölge açık mavi, A ile işaretli.](gorsel/ayt-matematik/21-05-parabol-dogru.svg "Bölgeyi iki grafik kapatıyor: sınırlar kesişim noktalarının apsisleri, 0 ve 3.")

> **Kısa yol (kontrol için):** Başkatsayısı $a$ olan bir parabol ile bir doğru $x_1$ ve $x_2$ apsisli noktalarda kesişiyorsa aralarındaki alan $\frac{|a|\,(x_2 - x_1)^3}{6}$ olur. Örnekte $a = -1$, $x_2 - x_1 = 3$: $\frac{27}{6} = \frac{9}{2}$. Bu yalnızca **parabol ile doğru** (ya da başkatsayıları farklı iki parabol, $a$ yerine katsayıların farkı) için geçerlidir; emin değilsen integrali yaz.

## Bölge x ekseninin altına inse de formül aynı

**Örnek.** $f(x) = x - 1$ doğrusu ile $g(x) = x^2 - 3x - 1$ parabolü arasında kalan sınırlı bölgenin alanını bulalım.

Kesişim: $x - 1 = x^2 - 3x - 1 \Rightarrow x^2 - 4x = 0$, $x = 0$ ve $x = 4$. $x = 1$ için $f(1) = 0$, $g(1) = -3$: doğru üstte.

$$A = \int_0^4 \big((x - 1) - (x^2 - 3x - 1)\big)\,dx = \int_0^4 (-x^2 + 4x)\,dx = -\frac{64}{3} + 32 = \frac{32}{3}$$

![Koordinat düzleminde mavi f(x) = x − 1 doğrusu ve kırmızı g(x) = x² − 3x − 1 parabolü. (0, −1) ve (4, 3) noktalarında kesişiyorlar. Aradaki bölge açık mavi, büyük kısmı x ekseninin altında, bir kısmı üstünde.](gorsel/ayt-matematik/21-05-eksen-alti.svg "Bölgenin bir kısmı x ekseninin altında, ama doğru baştan sona parabolün üstünde. Bu yüzden bölmeye gerek yok.")

Bölgenin büyük kısmı x ekseninin altında olduğu hâlde integrali bölmedik. Neden? İki grafiği birlikte $k$ birim yukarı kaydırsan $f(x) - g(x)$ farkı değişmez: $(f + k) - (g + k) = f - g$. Bölgenin şekli ve alanı da değişmez. Yani önemli olan x ekseni değil, **hangi grafiğin üstte olduğudur**.

## Grafikler aralıkta kesişiyorsa böl

Verilen aralıkta grafikler kesişirse üstteki fonksiyon yer değiştirir. O zaman aralık kesişim noktalarından bölünür ve her parçada "üstteki eksi alttaki" ayrı yazılır.

**Örnek.** $f(x) = x^3$ ve $g(x) = x$ fonksiyonlarının grafikleri arasında kalan sınırlı bölgelerin toplam alanını bulalım.

Kesişim: $x^3 = x \Rightarrow x(x - 1)(x + 1) = 0$, yani $x = -1$, $0$, $1$.

![Koordinat düzleminde mavi f(x) = x³ eğrisi ve yeşil g(x) = x doğrusu. −1, 0 ve 1 apsisli noktalarda kesişiyorlar. Soldaki bölge A₁ mavi, sağdaki bölge A₂ yeşil boyalı.](gorsel/ayt-matematik/21-05-kesisen.svg "Solda x³ üstte, sağda x üstte. Üstteki değiştiği için iki ayrı integral yazılır.")

- $[-1, 0]$'da: $x = -\frac{1}{2}$ için $f = -\frac{1}{8}$, $g = -\frac{1}{2}$. $f$ üstte: $A_1 = \int_{-1}^{0} (x^3 - x)\,dx = 0 - \left(\frac{1}{4} - \frac{1}{2}\right) = \frac{1}{4}$
- $[0, 1]$'de: $x = \frac{1}{2}$ için $f = \frac{1}{8}$, $g = \frac{1}{2}$. $g$ üstte: $A_2 = \int_0^1 (x - x^3)\,dx = \frac{1}{2} - \frac{1}{4} = \frac{1}{4}$

Toplam alan $A_1 + A_2 = \frac{1}{2}$ birimkare.

Bölmeden $\int_{-1}^{1} (x^3 - x)\,dx$ yazsaydın sonuç $\frac{1}{4} - \frac{1}{4} = 0$ çıkardı: parçalar birbirini götürür. Alan $0$ olamaz.

**Kural.** $a < b < c$ olmak üzere $[a, b]$'de $f$ üstte, $[b, c]$'de $g$ üstte ise:

$$A = A_1 + A_2 = \int_a^b \big(f(x) - g(x)\big)\,dx + \int_b^c \big(g(x) - f(x)\big)\,dx$$

Kısaca $A = \int_a^c |f(x) - g(x)|\,dx$; mutlak değeri açmak için aralığı kesişim noktalarından bölersin.

**Not.** Grafikler alanı istenen bölgede kesişiyorsa $\int_a^c \big(f(x) - g(x)\big)\,dx$ ifadesi alan değil, **alanların farkıdır**: $A_1 - A_2$.

![Akış şeması: İki grafik arasındaki alan; f(x) = g(x) çöz, kesişim noktaları; sınırlar arasını parçalara böl; her parçada üstteki hangisi; üstteki eksi alttaki integrali al; parçaları topla.](gorsel/ayt-matematik/21-05-adimlar.svg "Her soruda bu sırayı izle. Kesişim yoksa tek parça vardır.")

## ÖSYM tuzakları

> **Çıkarmanın sırasını ters yazmak:** Alttaki eksi üstteki yazarsan sonuç negatif çıkar. Alan negatif olamaz; işaret eksi çıktıysa sırayı ters kurmuşsundur.

> **Kesişen grafiklerde bölmemek:** $x^3$ ile $x$ arasındaki alanı $\int_{-1}^{1} (x^3 - x)\,dx$ ile bulan $0$ bulur. Seçeneklerde $0$ ya da parçaların farkı mutlaka vardır.

> **Kesişim noktalarını eksik bulmak:** $x^3 = x$ denkleminde her iki tarafı $x$'e bölen $x = 0$ kökünü kaybeder. Denklemi sıfıra eşitleyip çarpanlara ayır.

> **Bölge x ekseninin altına indi diye eksi koymak:** İki eğri arasındaki alanda x ekseni önemli değildir. $f - g$ farkı pozitif olduğu sürece integral doğrudan alandır.

> **Eksenle kapanan bölgeyi karıştırmak:** Soru "parabol, doğru ve x ekseni arasında" diyorsa üçüncü sınır $y = 0$'dır; bölgeyi şekilde gör, gerekirse parçalara ayır.

## Kendini dene

### Soru 1
$y = 4 - x^2$ parabolü ile $y = 3$ doğrusu arasında kalan sınırlı bölgenin alanı kaç birimkaredir?

A) $\frac{2}{3}$
B) $1$
C) $\frac{4}{3}$
D) $2$
E) $\frac{8}{3}$

**Cevap:** C
**Çözüm:** $4 - x^2 = 3$ ise $x = -1$ ve $x = 1$. Parabol üstte: $\int_{-1}^{1} (1 - x^2)\,dx = 2 - \frac{2}{3} = \frac{4}{3}$. Yalnızca $[0, 1]$'i alan $\frac{2}{3}$, $x^2$'nin integralini unutan $2$ bulur.

### Soru 2
$y = x^2$ ve $y = x$ fonksiyonlarının grafikleri ile $x = 0$ ve $x = 2$ doğruları arasında kalan bölgelerin toplam alanı kaç birimkaredir?

A) $\frac{1}{3}$
B) $\frac{2}{3}$
C) $\frac{5}{6}$
D) $1$
E) $\frac{7}{6}$

**Cevap:** D
**Çözüm:** Grafikler $x = 1$'de kesişir. $[0, 1]$'de doğru üstte: $\int_0^1 (x - x^2)\,dx = \frac{1}{6}$. $[1, 2]$'de parabol üstte: $\int_1^2 (x^2 - x)\,dx = \frac{5}{6}$. Toplam $1$. Bölmeden $\int_0^2 (x^2 - x)\,dx$ alan $\frac{2}{3}$ bulur; $\frac{5}{6}$ yalnızca ikinci parçadır.

### Soru 3
$[0, 3]$ aralığında $f$ ve $g$ fonksiyonlarının grafikleri x ekseninin üstündedir ve $f(x) \ge g(x)$'tir. $f$ ile $g$'nin grafikleri ve $x = 0$, $x = 3$ doğruları arasındaki bölgenin alanı $9$ birimkare, $g$'nin grafiği ile x ekseni ve aynı doğrular arasındaki bölgenin alanı $5$ birimkaredir.

Buna göre $\int_0^3 f(x)\,dx$ kaçtır?

A) $4$
B) $5$
C) $9$
D) $14$
E) $45$

**Cevap:** D
**Çözüm:** $f$'nin altındaki bölge, iki grafik arasındaki bölge ile $g$'nin altındaki bölgenin birleşimidir: $\int_0^3 f(x)\,dx = 9 + 5 = 14$. $4$, alanları birbirinden çıkarmaktır; $9$ yalnızca aradaki bölgedir.

## Özet kartı

- $[a, b]$'de $f(x) \ge g(x)$ ise aradaki alan $\int_a^b \big(f(x) - g(x)\big)\,dx$: üstteki eksi alttaki.
- Sınırlar verilmemişse $f(x) = g(x)$ denkleminin kökleri sınırlardır.
- Üstteki fonksiyonu aralıktan bir değer deneyerek bul.
- x ekseninin altına inmek işareti değiştirmez; önemli olan hangi grafiğin üstte olduğudur.
- Grafikler aralıkta kesişiyorsa kesişim noktalarından böl, her parçayı pozitif hesapla, topla.
- Parabol ile doğru arası: $\frac{|a|\,(x_2 - x_1)^3}{6}$ ile kontrol edebilirsin.

## Sonraki adım

Alıştırmaya geç (aşağıdaki düğme). Bu dersle belirli integral ünitesi bitiyor. Sonraki ders **Analitik Düzlem**: bu derste sürekli kullandığın koordinat düzleminin kendisine, noktaların yerine ve bölgelerine yakından bakacaksın.
