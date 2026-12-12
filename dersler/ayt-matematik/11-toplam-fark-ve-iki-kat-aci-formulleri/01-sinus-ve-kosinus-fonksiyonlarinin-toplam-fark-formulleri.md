---
baslik: Sinüs ve Kosinüs Fonksiyonlarının Toplam Fark Formülleri
ders: ayt-matematik
sure: 25 dk
kaynak: MEBİ Konu Özeti ecf00d4b7b
guncelleme: 2026-12-12
---
# Sinüs ve Kosinüs Fonksiyonlarının Toplam Fark Formülleri

<div class="giris" dir="rtl" lang="ar">

**الدرس ده عن إيه؟** عن قوانين المجموع والفرق (toplam fark formülleri): إزاي تحسب جيب (sinüs) وجيب تمام (kosinüs) مجموع زاويتين أو الفرق بينهم، من غير ما تجمع القيم على طول.

- هتشوف إثبات قانون kosinüs للمجموع من مثلث، وإزاي باقي القوانين بتطلع منه.
- هتحسب قيم زي cos 15° و sin 75° من الزوايا المشهورة 30° و 45° و 60°.
- هتتعلم تقرا القانون بالعكس: لما تلاقي مجموع حاصل ضرب، تجمعه في دالة واحدة.

**ليه مهم؟** القوانين دي أساس الدرس الجاي بتاع الظل (tanjant)، وأسئلة AYT بتستخدمها في حساب القيم وفي التبسيط وفي مسائل الهندسة.

احفظ القانونين بالإشارات كويس، وجرّب كل مثال بإيدك.

</div>

**Bu dersin sonunda:** $\sin(\alpha \pm \beta)$ ve $\cos(\alpha \pm \beta)$ formüllerini kullanarak tablo dışı açıların değerini bulabilecek, çarpımların toplamı biçimindeki ifadeleri tek bir sinüs ya da kosinüse dönüştürebilecek ve bu formülleri üçgen ve koordinat sorularında kullanabileceksin.

> **AYT'de yeri:** Trigonometriden gelen sorular bu formüllere çok dayanır. Kalıplar: "$\cos 75^\circ$ kaçtır?", "$\sin 50^\circ \cos 10^\circ + \cos 50^\circ \sin 10^\circ$ ifadesinin değeri?", "$\sin a = \frac{3}{5}$, $\cos b = \frac{5}{13}$ ise $\sin(a + b)$?", şekilde verilen iki açının farkının sinüsü ya da kosinüsü.

## Önce hatırla

<details><summary>Ters trigonometrik fonksiyonlardan: $\sin\left(\arccos\frac{5}{13}\right)$ kaçtır?</summary>
$y = \arccos\frac{5}{13}$ ise $\cos y = \frac{5}{13}$ ve $y$ dar açıdır. Komşu $5$, hipotenüs $13$, karşı $\sqrt{169 - 25} = 12$: $\sin y = \frac{12}{13}$. Bu derste "bir açının sinüsü verildi, kosinüsünü bul" adımını sık kullanacaksın.
</details>

<details><summary>Ters trigonometrik fonksiyonlardan: $\arccos\left(-\frac{\sqrt{2}}{2}\right)$ kaç radyandır?</summary>
$\arccos$'un değerleri $[0, \pi]$ aralığındadır: $\arccos\left(-\frac{\sqrt{2}}{2}\right) = \pi - \frac{\pi}{4} = \frac{3\pi}{4}$, yani $135^\circ$.
</details>

## Toplamın kosinüsü, kosinüslerin toplamı değildir

$\alpha = \beta = 60^\circ$ alalım. $\cos(60^\circ + 60^\circ) = \cos 120^\circ = -\frac{1}{2}$, ama $\cos 60^\circ + \cos 60^\circ = 1$. Demek ki $\cos(\alpha + \beta) \ne \cos\alpha + \cos\beta$. Doğru formülü bir üçgenden çıkaracağız.

## Kosinüs toplam formülünün ispatı

![ABC üçgeni; A köşesinden BC kenarına AH yüksekliği inmiş, uzunluğu h. Sol parça yeşil: AB = c, BH = x, A'daki açı α. Sağ parça mavi: AC = b, HC = y, A'daki açı β. H'de dik açı işareti var.](gorsel/ayt-matematik/11-01-ispat.svg "Yükseklik A açısını α ve β diye ikiye ayırıyor. İki dik üçgende α ve β'nın sinüs ve kosinüsü kenarlarla yazılır.")

Şekilde $m(\widehat{A}) = \alpha + \beta$. İki dik üçgenden:

$$\cos\alpha = \frac{h}{c}, \quad \sin\alpha = \frac{x}{c}, \qquad \cos\beta = \frac{h}{b}, \quad \sin\beta = \frac{y}{b}$$

$A$ açısına göre kosinüs teoremi: $(x + y)^2 = b^2 + c^2 - 2bc\cos(\alpha + \beta)$. Buradan

$$2bc\cos(\alpha + \beta) = b^2 + c^2 - x^2 - 2xy - y^2 = \underbrace{(b^2 - y^2)}_{h^2} + \underbrace{(c^2 - x^2)}_{h^2} - 2xy = 2h^2 - 2xy$$

(Pisagor: $b^2 - y^2 = h^2$ ve $c^2 - x^2 = h^2$.) İki tarafı $2bc$'ye böl:

$$\cos(\alpha + \beta) = \frac{h}{c} \cdot \frac{h}{b} - \frac{x}{c} \cdot \frac{y}{b} = \cos\alpha \cos\beta - \sin\alpha \sin\beta$$

## Dört formül

**Kosinüs farkı.** Toplam formülünde $\beta$ yerine $-\beta$ yaz. $\cos(-\beta) = \cos\beta$ ve $\sin(-\beta) = -\sin\beta$ olduğundan:

$$\cos(\alpha - \beta) = \cos\alpha \cos\beta + \sin\alpha \sin\beta$$

**Sinüs farkı.** Toplam formülünde $\alpha$ yerine $\frac{\pi}{2} - \alpha$ yaz:

$$\cos\left(\frac{\pi}{2} - (\alpha - \beta)\right) = \cos\left(\frac{\pi}{2} - \alpha\right)\cos\beta - \sin\left(\frac{\pi}{2} - \alpha\right)\sin\beta$$

$\cos\left(\frac{\pi}{2} - t\right) = \sin t$ ve $\sin\left(\frac{\pi}{2} - t\right) = \cos t$ olduğundan $\sin(\alpha - \beta) = \sin\alpha\cos\beta - \cos\alpha\sin\beta$ olur. Burada $\beta$ yerine $-\beta$ yazınca sinüs toplamı çıkar.

**Kural.**

| Formül | Açılımı |
|---|---|
| $\sin(\alpha + \beta)$ | $\sin\alpha\cos\beta + \cos\alpha\sin\beta$ |
| $\sin(\alpha - \beta)$ | $\sin\alpha\cos\beta - \cos\alpha\sin\beta$ |
| $\cos(\alpha + \beta)$ | $\cos\alpha\cos\beta - \sin\alpha\sin\beta$ |
| $\cos(\alpha - \beta)$ | $\cos\alpha\cos\beta + \sin\alpha\sin\beta$ |

Akılda tutmak için: **sinüste** terimler karışıktır (sin·cos, cos·sin) ve **işaret aynı kalır**; **kosinüste** terimler eştir (cos·cos, sin·sin) ve **işaret ters döner**.

![Şema: Çarpımların toplamı ya da farkı iki yola ayrılıyor. sin · cos ± cos · sin biçimi sin(α ± β) olur, işaret aynı kalır. cos · cos ∓ sin · sin biçimi cos(α ± β) olur, işaret ters döner.](gorsel/ayt-matematik/11-01-formul-secimi.svg "Önce çarpımların türüne bak: karışık çarpım sinüs, eş çarpım kosinüs verir.")

## Tablo dışı açıların değeri

**Örnek.** $\cos 15^\circ$ kaçtır? $15^\circ = 45^\circ - 30^\circ$:

$$\cos 15^\circ = \cos 45^\circ\cos 30^\circ + \sin 45^\circ\sin 30^\circ = \frac{\sqrt{2}}{2}\cdot\frac{\sqrt{3}}{2} + \frac{\sqrt{2}}{2}\cdot\frac{1}{2} = \frac{\sqrt{6} + \sqrt{2}}{4}$$

Kontrol: $\frac{2{,}449 + 1{,}414}{4} \approx 0{,}966$; $15^\circ$ küçük bir açı, kosinüsü $1$'e yakın olmalı.

**Örnek 2.** $\sin 75^\circ$: $75^\circ = 45^\circ + 30^\circ$:

$$\sin 75^\circ = \frac{\sqrt{2}}{2}\cdot\frac{\sqrt{3}}{2} + \frac{\sqrt{2}}{2}\cdot\frac{1}{2} = \frac{\sqrt{6} + \sqrt{2}}{4}$$

$\cos 15^\circ$ ile aynı çıktı; şaşırma: $15^\circ$ ile $75^\circ$ tümler açılardır, birinin kosinüsü öbürünün sinüsüdür.

**Örnek 3.** $\cos 105^\circ$: $105^\circ = 60^\circ + 45^\circ$:

$$\cos 105^\circ = \frac{1}{2}\cdot\frac{\sqrt{2}}{2} - \frac{\sqrt{3}}{2}\cdot\frac{\sqrt{2}}{2} = \frac{\sqrt{2} - \sqrt{6}}{4}$$

Sonuç negatif; $105^\circ$ II. bölgede olduğundan kosinüsü negatif olmalıdır.

**Kural.** Açıyı $30^\circ$, $45^\circ$, $60^\circ$, $90^\circ$ gibi değerlerini bildiğin iki açının toplamı ya da farkı olarak yaz, sonra uygun formülü uygula.

## Formülü tersten okumak

**Örnek.** $\cos 70^\circ\cos 10^\circ + \sin 70^\circ\sin 10^\circ$ ifadesinin değeri nedir? Eş çarpımlar (cos·cos, sin·sin) ve artı işareti: bu $\cos(70^\circ - 10^\circ)$'un açılımıdır.

$$\cos 70^\circ\cos 10^\circ + \sin 70^\circ\sin 10^\circ = \cos 60^\circ = \frac{1}{2}$$

**Örnek 2.** $\sin 3x\cos x - \cos 3x\sin x$ ifadesini sadeleştirelim. Karışık çarpımlar ve eksi: $\sin(3x - x) = \sin 2x$.

**Kural.** Çarpımların toplamı ya da farkı görünce önce **çarpım türüne** bak (karışık mı, eş mi), sonra **işarete** bak; formülü geriye doğru uygulayıp tek bir sinüs ya da kosinüs yaz. Sinüste ilk çarpımdaki sinüsün açısı birinci açıdır: $\sin a\cos b - \cos a\sin b = \sin(a - b)$, sıra önemlidir.

## Oranları verilen açılar

**Örnek.** $a$ ve $b$ dar açılar, $\sin a = \frac{3}{5}$ ve $\cos b = \frac{5}{13}$ olsun. $\sin(a + b)$ ve $\cos(a + b)$ kaçtır?

Önce eksik oranları bul (dik üçgen ya da $\sin^2 + \cos^2 = 1$): $\cos a = \frac{4}{5}$, $\sin b = \frac{12}{13}$.

$$\sin(a + b) = \frac{3}{5}\cdot\frac{5}{13} + \frac{4}{5}\cdot\frac{12}{13} = \frac{15 + 48}{65} = \frac{63}{65}$$

$$\cos(a + b) = \frac{4}{5}\cdot\frac{5}{13} - \frac{3}{5}\cdot\frac{12}{13} = \frac{20 - 36}{65} = -\frac{16}{65}$$

Kosinüs negatif çıktı: $a + b$ geniş açıdır. Kontrol: $\left(\frac{63}{65}\right)^2 + \left(\frac{16}{65}\right)^2 = \frac{3969 + 256}{4225} = 1$.

**Kural.** Açı dar değilse eksik oranın **işaretini bölgeye göre** koy. Örneğin $a$ II. bölgede ve $\sin a = \frac{3}{5}$ ise $\cos a = -\frac{4}{5}$ olur.

## Geometride kullanım: iki açının farkı

**Örnek.** Kareli zeminde $O(0, 0)$, $A(3, 1)$ ve $B(1, 3)$ noktaları veriliyor. $\cos(\widehat{AOB})$ kaçtır?

![Kareli zeminde O noktasından A(3, 1)'e yeşil, B(1, 3)'e mavi doğru parçası. Yatay ile OA arasındaki açı α (yeşil), yatay ile OB arasındaki açı β (mavi).](gorsel/ayt-matematik/11-01-kareli.svg "AOB açısı, büyük açı β'dan küçük açı α'nın çıkarılmasıyla elde edilir.")

$|OA| = |OB| = \sqrt{9 + 1} = \sqrt{10}$. Yatayla yapılan açılar: $\cos\alpha = \frac{3}{\sqrt{10}}$, $\sin\alpha = \frac{1}{\sqrt{10}}$; $\cos\beta = \frac{1}{\sqrt{10}}$, $\sin\beta = \frac{3}{\sqrt{10}}$. $\widehat{AOB} = \beta - \alpha$:

$$\cos(\beta - \alpha) = \frac{1}{\sqrt{10}}\cdot\frac{3}{\sqrt{10}} + \frac{3}{\sqrt{10}}\cdot\frac{1}{\sqrt{10}} = \frac{6}{10} = \frac{3}{5}$$

**Kural.** Şekilde istenen açı, hesaplayabildiğin iki açının toplamı ya da farkıysa her açıyı kendi dik üçgeninde yaz, sonra formülü uygula.

## Bir uygulama: $a\sin x + b\cos x$

**Örnek.** $f(x) = 3\sin x + 4\cos x$ fonksiyonunun en büyük değeri kaçtır? $\sqrt{3^2 + 4^2} = 5$ parantezine al:

$$f(x) = 5\left(\frac{3}{5}\sin x + \frac{4}{5}\cos x\right)$$

$\cos\theta = \frac{3}{5}$, $\sin\theta = \frac{4}{5}$ olan bir dar $\theta$ açısı vardır. Parantez $\sin x\cos\theta + \cos x\sin\theta = \sin(x + \theta)$ olur, yani $f(x) = 5\sin(x + \theta)$. Sinüs en çok $1$ olduğundan en büyük değer $5$, en küçük değer $-5$'tir.

**Kural.** $a\sin x + b\cos x$ ifadesi $\sqrt{a^2 + b^2}\,\sin(x + \theta)$ biçiminde yazılabilir; değerleri $-\sqrt{a^2 + b^2}$ ile $\sqrt{a^2 + b^2}$ arasındadır.

## ÖSYM tuzakları

> **Dağıtmak:** $\sin(\alpha + \beta) \ne \sin\alpha + \sin\beta$. $\sin(30^\circ + 60^\circ) = 1$, ama $\sin 30^\circ + \sin 60^\circ = \frac{1 + \sqrt{3}}{2}$.

> **Kosinüste işareti çevirmeyi unutmak:** $\cos(\alpha + \beta)$ açılımında **eksi**, $\cos(\alpha - \beta)$ açılımında **artı** vardır. Seçeneklerde işareti ters sonuç hep bulunur.

> **Sinüs farkında sırayı karıştırmak:** $\sin\alpha\cos\beta - \cos\alpha\sin\beta = \sin(\alpha - \beta)$; sırayı değiştirirsen sonucun işareti değişir.

> **Eksik oranın işaretini bölgeden almamak:** Geniş açının kosinüsü negatiftir. $\sin a = \frac{3}{5}$ ve $a$ geniş ise $\cos a = -\frac{4}{5}$.

## Kendini dene

### Soru 1
$\sin 105^\circ$ kaçtır?

A) $\frac{\sqrt{2} - \sqrt{6}}{4}$
B) $\frac{\sqrt{6} - \sqrt{2}}{4}$
C) $\frac{\sqrt{2}}{2}$
D) $\frac{\sqrt{6} + \sqrt{2}}{4}$
E) $\frac{\sqrt{3} + 1}{2}$

**Cevap:** D
**Çözüm:** $105^\circ = 60^\circ + 45^\circ$: $\sin 105^\circ = \frac{\sqrt{3}}{2}\cdot\frac{\sqrt{2}}{2} + \frac{1}{2}\cdot\frac{\sqrt{2}}{2} = \frac{\sqrt{6} + \sqrt{2}}{4}$. İşaret aynı kalır; eksi koyan B'yi bulur. $105^\circ$ II. bölgede olduğundan sinüsü pozitiftir, A negatiftir. E, $1$'den büyük olduğu için hiçbir açının sinüsü olamaz.

### Soru 2
$\cos 100^\circ\cos 20^\circ - \sin 100^\circ\sin 20^\circ$ ifadesinin değeri kaçtır?

A) $-\frac{\sqrt{3}}{2}$
B) $-\frac{1}{2}$
C) $0$
D) $\frac{1}{2}$
E) $\frac{\sqrt{3}}{2}$

**Cevap:** B
**Çözüm:** Eş çarpımlar ve eksi işareti: $\cos(100^\circ + 20^\circ) = \cos 120^\circ = -\frac{1}{2}$. $120^\circ$ II. bölgededir, kosinüsü negatiftir; $\frac{1}{2}$ bu işareti unutmaktır. Eksiyi farka çeviren $\cos 80^\circ$ yazar ve tablo değeri olmayan bir açıya varır.

### Soru 3
$\alpha$ ve $\beta$ dar açılar, $\sin\alpha = \frac{24}{25}$ ve $\cos\beta = \frac{3}{5}$ olduğuna göre $\sin(\alpha - \beta)$ kaçtır?

A) $-\frac{44}{125}$
B) $\frac{44}{125}$
C) $\frac{72}{125}$
D) $\frac{4}{5}$
E) $\frac{117}{125}$

**Cevap:** B
**Çözüm:** $\cos\alpha = \frac{7}{25}$, $\sin\beta = \frac{4}{5}$. $\sin(\alpha - \beta) = \frac{24}{25}\cdot\frac{3}{5} - \frac{7}{25}\cdot\frac{4}{5} = \frac{72 - 28}{125} = \frac{44}{125}$. Artı koyan $\frac{100}{125} = \frac{4}{5}$'i, çarpımların sırasını ters çeviren $-\frac{44}{125}$'i bulur; $\frac{117}{125}$ ise $\cos(\alpha - \beta)$'dır.

## Özet kartı

- $\sin(\alpha \pm \beta) = \sin\alpha\cos\beta \pm \cos\alpha\sin\beta$ (işaret aynı).
- $\cos(\alpha \pm \beta) = \cos\alpha\cos\beta \mp \sin\alpha\sin\beta$ (işaret ters).
- Tablo dışı açı: $15^\circ$, $75^\circ$, $105^\circ$ gibi açıları bilinen iki açıya ayır.
- Tersten oku: karışık çarpım sinüs, eş çarpım kosinüs verir.
- Eksik oranı dik üçgenden bul, işaretini bölgeden al.
- $a\sin x + b\cos x = \sqrt{a^2 + b^2}\,\sin(x + \theta)$; en büyük değer $\sqrt{a^2 + b^2}$.

## Sonraki adım

Alıştırmaya geç (aşağıdaki düğme). Sonraki ders **Tanjant ve Kotanjant Fonksiyonlarının Toplam Fark Formülleri**: $\tan(\alpha + \beta)$ formülünü, bugünkü sinüs ve kosinüs formüllerini birbirine bölerek elde edeceksin.
