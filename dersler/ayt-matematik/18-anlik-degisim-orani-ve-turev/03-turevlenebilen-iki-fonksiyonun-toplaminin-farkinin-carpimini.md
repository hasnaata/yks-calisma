---
baslik: Türevlenebilen İki Fonksiyonun Toplamının, Farkının, Çarpımının ve Bölümünün Türevi
ders: ayt-matematik
sure: 25 dk
kaynak: MEBİ Konu Özeti 1648b158cd
guncelleme: 2026-12-12
---
# Türevlenebilen İki Fonksiyonun Toplamının, Farkının, Çarpımının ve Bölümünün Türevi

<div class="giris" dir="rtl" lang="ar">

**الدرس ده عن إيه؟** عن إزاي تجيب المشتقة (türev) لما الدالة تكون مجموع أو فرق أو حاصل ضرب أو قسمة دالتين.

- هتعرف إن مشتقة المجموع هي مجموع المشتقات، ونفس الكلام للفرق.
- هتتعلم قاعدة الضرب (çarpımın türevi): مشتقة الأولى في التانية، زائد الأولى في مشتقة التانية.
- هتتعلم قاعدة القسمة (bölümün türevi) وليه الترتيب في البسط مهم أوي.

**ليه مهم؟** في AYT بيجيلك دالة مكتوبة كضرب أو قسمة، أو جدول فيه قيم f و g ومشتقاتهم، ومطلوب منك المشتقة عند نقطة. الغلطة المشهورة إنك تضرب المشتقتين في بعض، والدرس ده هيبعدك عنها.

القواعد أربعة بس، ومع الأمثلة المحلولة هتمسكها بسرعة.

</div>

**Bu dersin sonunda:** iki türevlenebilir fonksiyonun toplamının, farkının, çarpımının ve bölümünün türevini kuralıyla alabilecek, fonksiyonun yalnızca bazı değerleri (tablo ya da grafik) verildiğinde bile bir noktadaki türevi hesaplayabileceksin.

> **AYT'de yeri:** "$f(x) = (x^2 + 1)(3x - 2)$ ise $f'(1)$ kaçtır?", "$f(2) = 3$, $f'(2) = -1$, $g(2) = 4$, $g'(2) = 5$ ise $(f \cdot g)'(2)$ kaçtır?" ya da "grafiği verilen iki fonksiyonun çarpımının türevi" biçiminde her yıl soru gelir. Sonraki konularda (teğet, artan–azalan, ekstremum) türev hep bu kurallarla alınır.

## Önce hatırla

<details><summary>Türev alma kurallarından: $f(x) = 2x^5 - 3x^2 + 7$ ise $f'(1)$ kaçtır?</summary>
$f(x) = a \cdot x^n$ ise $f'(x) = a \cdot n \cdot x^{n-1}$; sabitin türevi $0$. $f'(x) = 10x^4 - 6x$, $f'(1) = 10 - 6 = 4$.
</details>

<details><summary>Türev alma kurallarından: $f(x) = x^3 - 2x^2$ ise $f''(2)$ kaçtır?</summary>
İkinci türev, türev fonksiyonunun türevidir. $f'(x) = 3x^2 - 4x$, $f''(x) = 6x - 4$, $f''(2) = 12 - 4 = 8$. $f'(2) = 4$ birinci türevin değeridir, istenen o değil.
</details>

## Toplamın ve farkın türevi

**Örnek.** $f(x) = x^3 + 5x^2 - 4x + 7$ fonksiyonunun türevini bulalım.

Fonksiyon dört terimin toplamıdır. Her terimin türevini ayrı ayrı alıp toplarız:

$$f'(x) = 3x^2 + 10x - 4 + 0 = 3x^2 + 10x - 4$$

$f'(1) = 3 + 10 - 4 = 9$.

**Kural.** $f$ ve $g$ türevlenebilir fonksiyonlarsa

$$(f + g)'(x) = f'(x) + g'(x), \qquad (f - g)'(x) = f'(x) - g'(x)$$

Yani toplamın (farkın) türevi, türevlerin toplamıdır (farkıdır). Önceki dersteki $(a \cdot x^n)' = a \cdot n \cdot x^{n-1}$ kuralıyla birlikte, bir polinomun türevini terim terim alabilmemizin nedeni budur.

## Çarpımın türevi

**Örnek.** $h(x) = (x^2 + 1)(3x - 2)$ fonksiyonunun türevini iki yolla bulalım.

*1. yol (açarak):* $h(x) = 3x^3 - 2x^2 + 3x - 2$, buradan $h'(x) = 9x^2 - 4x + 3$.

*2. yol (çarpım kuralıyla):* $f(x) = x^2 + 1$, $g(x) = 3x - 2$ olsun. $f'(x) = 2x$, $g'(x) = 3$.

$$h'(x) = \underbrace{2x}_{f'} \cdot \underbrace{(3x - 2)}_{g} + \underbrace{(x^2 + 1)}_{f} \cdot \underbrace{3}_{g'} = 6x^2 - 4x + 3x^2 + 3 = 9x^2 - 4x + 3$$

İki yol aynı sonucu verdi. $h'(1) = 9 - 4 + 3 = 8$.

Dikkat: türevlerin çarpımı $f'(x) \cdot g'(x) = 2x \cdot 3 = 6x$ olurdu; bu **yanlıştır**. $x = 1$'de $6$ verir, doğru cevap $8$'dir.

**Kural.** $f$ ve $g$ türevlenebilir fonksiyonlarsa

$$(f \cdot g)'(x) = f'(x) \cdot g(x) + f(x) \cdot g'(x)$$

Akılda tutmak için: "birincinin türevi çarpı ikinci, artı birinci çarpı ikincinin türevi".

### Kural nereden geliyor?

Kenarları $f$ ve $g$ olan bir dikdörtgen düşün; alanı $f \cdot g$. Kenarlar biraz büyüyünce ($\Delta f$ ve $\Delta g$ kadar) alan üç parça kadar artar:

![Kenarları f ve g olan mavi dikdörtgen. Sağına genişliği Δf olan yeşil şerit (alanı g · Δf), üstüne yüksekliği Δg olan sarı şerit (alanı f · Δg), sağ üst köşede küçük kırmızı kare (alanı Δf · Δg, çok küçük) eklenmiş.](gorsel/ayt-matematik/18-03-carpim-alan.svg "Alan artışının büyük kısmı iki şerittir: g · Δf ve f · Δg. Köşedeki küçük kare, değişim küçüldükçe yok sayılacak kadar küçülür.")

$$\Delta(f \cdot g) = g \cdot \Delta f + f \cdot \Delta g + \Delta f \cdot \Delta g$$

Değişim çok küçüldükçe köşedeki $\Delta f \cdot \Delta g$ parçası öbür ikisinin yanında ihmal edilir. Geriye "biri sabitken öbürü değişir" diye iki şerit kalır: $f' \cdot g + f \cdot g'$. Şekil, $f' \cdot g'$'nin neden doğru olmadığını da gösterir: o, yalnızca köşedeki küçük kareye karşılık gelir.

**Üç çarpan.** Aynı fikirle: $(f \cdot g \cdot k)' = f' \cdot g \cdot k + f \cdot g' \cdot k + f \cdot g \cdot k'$. Her seferinde yalnızca bir çarpanın türevi alınır.

### Değerlerle çarpım kuralı

Sınavda fonksiyonların kuralı çoğu zaman verilmez; yalnızca o noktadaki değerler verilir.

**Örnek.** $f(2) = 3$, $f'(2) = -1$, $g(2) = 4$, $g'(2) = 5$ ise

$$(f \cdot g)'(2) = f'(2)\,g(2) + f(2)\,g'(2) = (-1) \cdot 4 + 3 \cdot 5 = 11$$

**Örnek (grafikten).** Aşağıda doğrusal $f$ ve $g$ fonksiyonlarının grafikleri verilmiştir. $h(x) = f(x) \cdot g(x)$ ise $h'(1)$ kaçtır?

![Koordinat düzleminde iki doğru. Mavi y = f(x) doğrusu (0, 1) ve (1, 3) noktalarından geçerek yükseliyor. Kırmızı y = g(x) doğrusu (0, 4), (1, 2) ve (2, 0) noktalarından geçerek iniyor. x = 1'deki değerler kesikli çizgilerle y eksenine taşınmış: f(1) = 3, g(1) = 2.](gorsel/ayt-matematik/18-03-iki-dogru.svg "Doğrunun türevi her noktada eğimine eşittir. Değeri grafikten, türevi eğimden oku.")

Grafikten: $f(1) = 3$, $g(1) = 2$. Doğrunun türevi eğimidir: $f' = \frac{3 - 1}{1 - 0} = 2$, $g' = \frac{0 - 4}{2 - 0} = -2$.

$$h'(1) = f'(1)\,g(1) + f(1)\,g'(1) = 2 \cdot 2 + 3 \cdot (-2) = -2$$

Kontrol: $f(x) = 2x + 1$, $g(x) = -2x + 4$; $h(x) = -4x^2 + 6x + 4$, $h'(x) = -8x + 6$, $h'(1) = -2$.

## Bölümün türevi

**Örnek.** $h(x) = \dfrac{2x + 1}{x - 3}$ fonksiyonunun türevini bulalım. Pay $f(x) = 2x + 1$, payda $g(x) = x - 3$; $f'(x) = 2$, $g'(x) = 1$.

$$h'(x) = \frac{f'(x)\,g(x) - f(x)\,g'(x)}{g^2(x)} = \frac{2(x - 3) - (2x + 1) \cdot 1}{(x - 3)^2} = \frac{-7}{(x - 3)^2}$$

$h'(4) = \frac{-7}{1} = -7$.

**Kural.** $f$ ve $g$ türevlenebilir ve $g(x) \ne 0$ ise

$$\left(\frac{f}{g}\right)'(x) = \frac{f'(x) \cdot g(x) - f(x) \cdot g'(x)}{g^2(x)}$$

Paydaki **eksi** yüzünden sıra önemlidir: önce **payın türevi** çarpı payda, sonra pay çarpı paydanın türevi. Sırayı ters yazan, doğru cevabın işaret değiştirmiş hâlini bulur. Paydada $g^2(x) = \big(g(x)\big)^2$ vardır; payda türevlenmez.

**Özel durum (pay sabit).** $f(x) = 1$ ise $f' = 0$ olur ve

$$\left(\frac{1}{g}\right)' = -\frac{g'}{g^2}$$

Örneğin $\left(\frac{1}{x}\right)' = -\frac{1}{x^2}$; bu, $x^{-1}$'in türevi ile ($-1 \cdot x^{-2}$) aynıdır.

**Örnek (değerlerle).** Yukarıdaki değerlerle ($f(2) = 3$, $f'(2) = -1$, $g(2) = 4$, $g'(2) = 5$):

$$\left(\frac{f}{g}\right)'(2) = \frac{(-1) \cdot 4 - 3 \cdot 5}{4^2} = \frac{-19}{16}$$

## Hangi kuralı kullanacağım?

![Karar şeması: İfade nasıl kurulmuş? Toplam ya da fark ise f′ ± g′; sabit çarpı fonksiyon ise c · f′; iki fonksiyonun çarpımı ise f′·g + f·g′; iki fonksiyonun bölümü ise (f′·g − f·g′) / g².](gorsel/ayt-matematik/18-03-kural-secimi.svg "Önce ifadenin en dıştaki işlemine bak; kuralı o işlem belirler.")

| İfade | Türevi | Kısa yol var mı? |
|---|---|---|
| $(x^2 + 1)(3x - 2)$ | Çarpım kuralı | Açıp terim terim almak da olur |
| $5 \cdot f(x)$ | $5 \cdot f'(x)$ | Sabit çarpan için çarpım kuralı gerekmez |
| $\dfrac{x^3 - 2x}{x}$ | Bölüm kuralı | Önce sadeleştir: $x^2 - 2$ ($x \ne 0$), türev $2x$ |
| $x(x - 1)(x - 2)$ | Üç çarpanlı kural | $x = 0$'da: sıfır olan çarpanın türevi kalır |

Son satırdaki kısa yol: $x = 0$'da $x$ çarpanı sıfırdır, bu çarpanı içeren terimler düşer; geriye yalnızca $x$'in türevi ($1$) çarpı öbür çarpanlar kalır: $1 \cdot (0 - 1)(0 - 2) = 2$.

> **Biliyor musun?** Fransız matematikçi Michel Rolle (1652–1719), Newton ve Leibniz'in geliştirdiği türev ve integral hesabını en çok eleştirenlerden biriydi. Yine de polinomların köklerini incelerken bulduğu ve bugün onun adıyla anılan **Rolle teoremi**, bu hesabın temel taşlarından biri oldu. $\sqrt[n]{x}$ kök işaretini ilk kullanan kişi olarak da bilinir.

## ÖSYM tuzakları

> **Türevleri çarpmak:** $(f \cdot g)' \ne f' \cdot g'$. $(x \cdot x)' = (x^2)' = 2x$ iken $f' \cdot g' = 1 \cdot 1 = 1$ olur. Seçeneklerde $f'(a) \cdot g'(a)$ değeri hep bulunur.

> **Bölümde sırayı ters yazmak:** $\left(\frac{f}{g}\right)' = \frac{f'g - fg'}{g^2}$. $fg' - f'g$ yazan, cevabın işaret değiştirmiş hâlini bulur.

> **Bölümü türevlerin bölümü sanmak:** $\left(\frac{f}{g}\right)' \ne \frac{f'}{g'}$.

> **Paydanın karesini unutmak:** Payda $g(x)$ değil $g^2(x)$'tir. $g(a) = 1$ değilse sonuç değişir.

> **Grafikte değer ile eğimi karıştırmak:** Doğrunun $x = a$'daki **değeri** grafikteki yüksekliktir; **türevi** doğrunun eğimidir. Çarpım kuralı ikisini de ister.

## Kendini dene

### Soru 1
$f$ türevlenebilir bir fonksiyon, $f(1) = 4$ ve $f'(1) = 3$'tür. $h(x) = f(x) \cdot f(x)$ olduğuna göre $h'(1)$ kaçtır?

A) $6$
B) $9$
C) $12$
D) $16$
E) $24$

**Cevap:** E
**Çözüm:** Çarpım kuralı iki çarpan aynı olsa da geçerlidir: $h'(1) = f'(1)f(1) + f(1)f'(1) = 3 \cdot 4 + 4 \cdot 3 = 24$. Türevleri çarpan $9$, iki terimden yalnızca birini yazan $12$ bulur; $16$, $h(1)$ değeridir.

### Soru 2
$f(x) = \dfrac{6}{x^2 + 2}$ olduğuna göre $f'(1)$ kaçtır?

A) $-4$
B) $-\frac{4}{3}$
C) $-\frac{2}{3}$
D) $\frac{4}{3}$
E) $3$

**Cevap:** B
**Çözüm:** Pay sabit: $f'(x) = -\frac{6 \cdot 2x}{(x^2 + 2)^2}$; $f'(1) = -\frac{12}{9} = -\frac{4}{3}$. Paydanın karesini unutan $-4$, eksiyi kaybeden $\frac{4}{3}$, paydanın türevini $2x$ yerine $x$ alan $-\frac{2}{3}$ bulur.

### Soru 3
$f$ ve $g$ türevlenebilir fonksiyonlar olmak üzere $f(1) = 2$, $f'(1) = 3$, $g(1) = -1$, $g'(1) = 4$ veriliyor. $h(x) = f(x) \cdot g(x) - 5x$ olduğuna göre $h'(1)$ kaçtır?

A) $-8$
B) $-5$
C) $-3$
D) $0$
E) $7$

**Cevap:** D
**Çözüm:** $h'(1) = f'(1)g(1) + f(1)g'(1) - 5 = 3 \cdot (-1) + 2 \cdot 4 - 5 = 0$. Çarpımda ikinci terimi unutan $-8$, türevleri çarpan ($3 \cdot 4 - 5$) $7$ bulur.

## Özet kartı

- $(f \pm g)' = f' \pm g'$; $(c \cdot f)' = c \cdot f'$.
- $(f \cdot g)' = f' \cdot g + f \cdot g'$; türevlerin çarpımı **değildir**.
- $\left(\frac{f}{g}\right)' = \frac{f' \cdot g - f \cdot g'}{g^2}$, $g \ne 0$; sıra önemli, payda kare.
- $\left(\frac{1}{g}\right)' = -\frac{g'}{g^2}$.
- Bir noktadaki türev için yalnızca o noktadaki $f, f', g, g'$ değerleri yeter.
- Grafikte doğrunun değeri yükseklikten, türevi eğimden okunur.

## Sonraki adım

Alıştırmaya geç (aşağıdaki düğme). Sonraki ders **İki Fonksiyonun Bileşkesinin Türevi**: $(x^2 + 1)^5$ gibi bir ifadeyi açmadan türevlemek için zincir kuralını öğreneceksin.
