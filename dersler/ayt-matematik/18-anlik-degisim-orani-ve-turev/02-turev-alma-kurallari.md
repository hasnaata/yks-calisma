---
baslik: Türev Alma Kuralları
ders: ayt-matematik
sure: 25 dk
kaynak: MEBİ Konu Özeti 51cecf719a
guncelleme: 2026-12-12
---
# Türev Alma Kuralları

<div class="giris" dir="rtl" lang="ar">

**الدرس ده عن إيه؟** عن قواعد سريعة نجيب بيها المشتقة (türev) من غير ما نحسب نهاية (limit) كل مرة.

- هتعرف إن مشتقة الدالة الثابتة (sabit fonksiyon) صفر، وتتعلم قاعدة الأس (kuvvet kuralı) اللي بتشتغل حتى لو الأس كسر أو سالب.
- هتتعلم المشتقة التانية (ikinci türev) وإزاي بتوصل من الموقع (konum) للسرعة (hız) وبعدين للعجلة (ivme).
- هتعرف إمتى المشتقة مش موجودة: لو الدالة مش متصلة (sürekli değil)، أو عند نقطة الانكسار (kırılma noktası) اللي فيها الرسمة بتعمل سن مدبّب (sivri köşe).

**ليه مهم؟** قاعدة الأس دي هتستخدمها في كل سؤال مشتقة تقريبًا في AYT، وأسئلة «الدالة مش قابلة للاشتقاق عند كام نقطة؟» بتيجي على الرسومات كتير.

القواعد قليلة وسهلة، ركّز في الأمثلة وانت هتمسكها بسرعة.

</div>

**Bu dersin sonunda:** sabit fonksiyonun ve $a \cdot x^n$ biçimindeki fonksiyonların birinci ve ikinci türevini tek adımda alabilecek, bir fonksiyonun bir noktada türevli olup olmadığına süreklilik ve soldan, sağdan türevlere bakarak karar verebileceksin.

> **AYT'de yeri:** Türev sorularının neredeyse hepsi bu dersteki $x^n$ kuralını kullanır. Doğrudan gelen kalıplar: "$f(x) = \sqrt[3]{x^2}$ ise $f'(8)$ kaçtır?", "$f''(1)$ kaçtır?", "grafiği verilen fonksiyonun türevli olmadığı kaç nokta vardır?" ve konum–hız–ivme problemleri.

## Önce hatırla

<details><summary>Türev kavramından: $f(x) = x^2$ için limit tanımıyla $f'(3)$ kaçtır?</summary>
$f'(3) = \lim_{x \to 3} \frac{x^2 - 9}{x - 3} = \lim_{x \to 3} (x + 3) = 6$. Bu derste aynı sonucu tek adımda bulacaksın: $f'(x) = 2x$, $f'(3) = 6$.
</details>

<details><summary>Türev kavramından: $f(x) = |x - 2|$ fonksiyonunun $x = 2$ noktasında türevi var mıdır?</summary>
Yoktur. Fonksiyon süreklidir ama soldan türev $-1$, sağdan türev $1$; ikisi farklı. Bu derste bu tür noktalara verilen adı ve grafikte nasıl göründüklerini öğreneceksin.
</details>

## Türev bir fonksiyondur

Önceki derste türevi tek bir noktada hesapladık. Aynı hesabı her $x$ için yapınca yeni bir fonksiyon elde edilir: **türev fonksiyonu** $f'(x)$.

**Örnek.** $f(x) = x^2$ için herhangi bir $a$ noktasında:

$$f'(a) = \lim_{x \to a} \frac{x^2 - a^2}{x - a} = \lim_{x \to a} (x + a) = 2a$$

Yani her noktada türev, o noktanın iki katıdır: $f'(x) = 2x$. $f'(3) = 6$, $f'(-1) = -2$, $f'(0) = 0$.

Aynı hesabı $f(x) = x^3$ için yaparsan $x^3 - a^3 = (x - a)(x^2 + ax + a^2)$ olduğundan $f'(a) = 3a^2$, yani $f'(x) = 3x^2$ bulursun. Bir kalıp görünüyor: üs başa geliyor, üs bir azalıyor.

## Sabit fonksiyonun türevi

**Örnek.** $f(x) = 5$ ise her $x$ için $\frac{f(x) - f(a)}{x - a} = \frac{5 - 5}{x - a} = 0$; limit de $0$'dır.

**Kural.** $c \in \mathbb{R}$ olmak üzere

$$f(x) = c \ \Rightarrow \ f'(x) = 0$$

Grafikte sabit fonksiyon yatay bir doğrudur; eğimi her yerde $0$'dır. $\pi$, $\sqrt{2}$, $2^5$ gibi ifadeler de sabittir: $f(x) = \pi^2$ ise $f'(x) = 0$.

## Kuvvet kuralı

**Örnek.** $f(x) = 5x^4$ ise üssü başa al, katsayıyla çarp, üssü bir azalt:

$$f'(x) = 5 \cdot 4 \cdot x^{4 - 1} = 20x^3, \qquad f'(1) = 20$$

**Kural.** $a \in \mathbb{R}$ ve $n$ bir rasyonel sayı olmak üzere

$$f(x) = a \cdot x^n \ \Rightarrow \ f'(x) = a \cdot n \cdot x^{n - 1}$$

Kural yalnızca doğal sayı üslerde değil, **kesirli ve negatif** üslerde de geçerlidir. Bunun için kök ve kesirleri önce üslü yaz:

| Fonksiyon | Üslü yazılışı | Türevi |
|---|---|---|
| $x$ | $x^1$ | $1 \cdot x^0 = 1$ |
| $\sqrt{x}$ | $x^{\frac{1}{2}}$ | $\frac{1}{2}x^{-\frac{1}{2}} = \frac{1}{2\sqrt{x}}$ |
| $\sqrt[3]{x^2}$ | $x^{\frac{2}{3}}$ | $\frac{2}{3}x^{-\frac{1}{3}} = \frac{2}{3\sqrt[3]{x}}$ |
| $\frac{1}{x}$ | $x^{-1}$ | $-x^{-2} = -\frac{1}{x^2}$ |
| $\frac{3}{x^2}$ | $3x^{-2}$ | $-6x^{-3} = -\frac{6}{x^3}$ |

**Örnek 2.** $f(x) = 6\sqrt[3]{x}$ ise $f'(8)$:

$f(x) = 6x^{\frac{1}{3}}$, $f'(x) = 6 \cdot \frac{1}{3} \cdot x^{-\frac{2}{3}} = \frac{2}{\sqrt[3]{x^2}}$. $\sqrt[3]{8^2} = \sqrt[3]{64} = 4$, yani $f'(8) = \frac{2}{4} = \frac{1}{2}$.

**Örnek 3.** $f(x) = x\sqrt{x}$ ise önce tek bir kuvvet olarak yaz: $x \cdot x^{\frac{1}{2}} = x^{\frac{3}{2}}$. $f'(x) = \frac{3}{2}x^{\frac{1}{2}} = \frac{3}{2}\sqrt{x}$; $f'(4) = \frac{3}{2} \cdot 2 = 3$.

**Polinomlar için not.** $f(x) = x^3 - 4x + 7$ gibi birden çok terimli bir fonksiyonun türevi, her terimin türevi ayrı alınıp toplanarak bulunur: $f'(x) = 3x^2 - 4$. Sabit terim ($7$) türevde kaybolur. Bunun neden doğru olduğunu bir sonraki derste göreceksin.

## İkinci türev

**Örnek.** $f(x) = x^4$ ise $f'(x) = 4x^3$. Türev fonksiyonunun da türevini alabiliriz: $(4x^3)' = 12x^2$. Bu, $f$'nin **ikinci türevidir**: $f''(x) = 12x^2$, $f''(1) = 12$.

**Kural.** $f'(x)$ fonksiyonunun türevine $f$'nin **ikinci mertebeden türevi** denir ve şöyle gösterilir:

$$f''(x) = \frac{d}{dx}\left(\frac{df}{dx}\right) = \frac{d^2 f}{dx^2}$$

Aynı yolla üçüncü türev $f'''(x)$ da yazılır.

**Hareketteki anlamı.** Konum fonksiyonu $x(t)$ ise

| Büyüklük | Nasıl bulunur? |
|---|---|
| Hız $v(t)$ | konumun türevi: $x'(t)$ |
| İvme $a(t)$ | hızın türevi, konumun ikinci türevi: $x''(t)$ |

**Örnek 2.** Bir cismin konumu $x(t) = t^3$ metre ise hızı $v(t) = 3t^2$, ivmesi $a(t) = 6t$. $t = 2$ s anında hız $12$ m/s, ivme $12$ m/s²'dir.

## Bir noktada türevlenebilirlik

**Kural.** $f\colon A \to \mathbb{R}$, $a \in A$ ve $f$, $x = a$ noktasında sürekli olsun. Soldan ve sağdan türevler eşitse, yani

$$f'(a^-) = f'(a^+) = k$$

ise $f$, $x = a$ noktasında **türevlenebilir** (türevli) ve $f'(a) = k$ olur. $f$, $(a, b)$ aralığının her noktasında türevlenebiliyorsa $(a, b)$ aralığında türevlenebilirdir.

Parçalı fonksiyonda parçaların türevini kuralla alıp sınır noktasındaki değerlerini karşılaştırmak, soldan ve sağdan türevi bulmanın kısa yoludur (önce sürekliliği kontrol ettiysen).

### Sürekli değilse türev yoktur

$f$, $x = a$ noktasında sürekli değilse orada türevi **yoktur**. Aşağıdaki üç fonksiyonun hiçbiri $x = a$ noktasında türevli değildir.

![Üç küçük grafik yan yana. Solda sıçrama: eğri x = a'da açık bir noktada bitiyor, sağ parça daha yukarıda dolu bir noktadan başlıyor. Ortada delik: eğri x = a'da içi boş bir noktadan geçiyor, f(a) değeri yukarıda ayrı bir dolu nokta. Sağda sol parça x = a'da dolu bir noktada bitiyor, sağ parça dikey bir çizgiye yaklaşarak sonsuza çıkıyor.](gorsel/ayt-matematik/18-02-sureksiz.svg "Üçünde de fonksiyon x = a noktasında sürekli değil; bu yüzden orada türev aranmaz bile.")

Bu kuralın tersten okunuşu da önemlidir: **bir noktada türevli olan fonksiyon o noktada süreklidir.** Ama sürekli olan her fonksiyon türevli değildir; bunu aşağıda göreceğiz.

**Örnek.** $f(x) = x^2$ ($x < 1$), $f(x) = 2x$ ($x \ge 1$). Sağdan parça $2x$, soldan parça $x^2$; $x = 1$'de soldan limit $1$, $f(1) = 2$. Fonksiyon $x = 1$'de sürekli değil, türev yok. Parçaların türevleri ($2x$ ve $2$) $x = 1$'de eşit ($2$) çıksa bile sonuç değişmez.

### Sürekli olsa da türev olmayabilir: kırılma noktası

**Örnek.** $f(x) = \begin{cases} x^3 + 2, & x < 1 \\ 3\sqrt{x}, & x \ge 1 \end{cases}$

- Süreklilik: soldan limit $1 + 2 = 3$, $f(1) = 3\sqrt{1} = 3$. Sürekli.
- Soldan türev: $x < 1$ iken $f'(x) = 3x^2$, yani $f'(1^-) = 3$.
- Sağdan türev: $x > 1$ iken $f(x) = 3x^{\frac{1}{2}}$, $f'(x) = \frac{3}{2\sqrt{x}}$, yani $f'(1^+) = \frac{3}{2}$.

$3 \ne \frac{3}{2}$: $f$, $x = 1$ noktasında sürekli olduğu hâlde türevli **değildir**.

![Koordinat düzleminde mavi y = f(x) eğrisi (1, 3) noktasında köşe yapıyor. Sol parçanın bu noktadaki teğeti kırmızı kesikli d doğrusu, eğimi 3. Sağ parçanın teğeti yeşil kesikli k doğrusu, eğimi 1,5. İki teğet aynı noktadan geçiyor ama farklı doğrular.](gorsel/ayt-matematik/18-02-kirilma.svg "Soldan gelirken eğri d doğrusuna, sağdan gelirken k doğrusuna yaslanıyor. Tek bir teğet yok, bu yüzden türev de yok.")

Grafikte $a$'ya soldan yaklaşırken eğriye çizilen teğet $d$, sağdan yaklaşırken çizilen teğet $k$ doğrusudur. Eğimleri $m_d$ ve $m_k$ ise $f'(a^-) = m_d$, $f'(a^+) = m_k$ olur. $m_d \ne m_k$ olduğunda fonksiyon sürekli olduğu hâlde o noktada türevi yoktur. Böyle noktalara fonksiyonun **kırılma noktası** denir. Grafikte sivri bir köşe olarak görünür; $|x - 2|$ grafiğinin $x = 2$'deki köşesi de bir kırılma noktasıdır.

![Karar şeması: x = a noktası. f, a'da sürekli mi? Hayırsa türev yok. Evetse soldan türev sağdan türeve eşit mi? Evetse türev var ve f′(a) ortak değerdir. Hayırsa türev yok, kırılma noktası.](gorsel/ayt-matematik/18-02-karar.svg "Önce süreklilik, sonra iki yönden türev. Sıra önemli.")

**Grafikten okuma.** Türevli olmayan noktaları ararken grafikte şunlara bak: kopukluk (sıçrama), delik ya da ayrı duran nokta, sonsuza giden kol ve sivri köşe. Yumuşak bir tepe ya da çukur noktası türevlidir; orada teğet yataydır ve türev $0$'dır.

## ÖSYM tuzakları

> **Kökü üslü yazmadan türev almak:** $\sqrt[3]{x^2}$'nin türevi $\frac{2}{3}x^{-\frac{1}{3}}$'tür. Önce $x^{\frac{2}{3}}$ yaz, sonra kuralı uygula.

> **Negatif üste bir azaltmayı yanlış yapmak:** $x^{-2}$'nin türevinde üs $-2 - 1 = -3$ olur, $-1$ değil: $(x^{-2})' = -2x^{-3}$.

> **Sabiti değişken sanmak:** $\pi^2$, $e^3$, $\sqrt{5}$ birer sayıdır; türevleri $0$'dır. $(\pi x)' = \pi$ ise $x$'e bağlı bir terimin türevidir.

> **Sürekliliği kontrol etmeden parçaların türevini eşitlemek:** Parçaların türevleri sınırda eşit çıksa da fonksiyon sürekli değilse türev yoktur.

> **Yumuşak tepeyi türevsiz sanmak:** Grafikteki yuvarlak tepe ya da çukur noktalarında türev vardır ve $0$'dır. Türevsiz olan, sivri köşe ve kopukluk noktalarıdır.

## Kendini dene

### Soru 1
$f(x) = 4x^3$ olduğuna göre $f'(2)$ kaçtır?

A) $24$
B) $32$
C) $48$
D) $96$
E) $192$

**Cevap:** C
**Çözüm:** $f'(x) = 4 \cdot 3 \cdot x^2 = 12x^2$, $f'(2) = 12 \cdot 4 = 48$. $32$, $f(2)$ değeridir; $96$, üssü bir azaltmayı unutup $12x^3$ yazanın sonucudur.

### Soru 2
$f(x) = \sqrt{x}$ olduğuna göre $f'(4)$ kaçtır?

A) $\frac{1}{8}$
B) $\frac{1}{4}$
C) $\frac{1}{2}$
D) $2$
E) $4$

**Cevap:** B
**Çözüm:** $f(x) = x^{\frac{1}{2}}$, $f'(x) = \frac{1}{2}x^{-\frac{1}{2}} = \frac{1}{2\sqrt{x}}$. $f'(4) = \frac{1}{2 \cdot 2} = \frac{1}{4}$. $2$, $f(4)$'tür; $\frac{1}{8}$, kökü almayı unutup $\frac{1}{2 \cdot 4}$ yazanın sonucudur.

### Soru 3
$f(x) = x^5$ olduğuna göre $f''(1)$ kaçtır?

A) $5$
B) $10$
C) $20$
D) $60$
E) $120$

**Cevap:** C
**Çözüm:** $f'(x) = 5x^4$, $f''(x) = 20x^3$, $f''(1) = 20$. $5$, birinci türevin değeri $f'(1)$'dir; $60$, üçüncü türev $f'''(x) = 60x^2$'nin değeridir.

## Özet kartı

- $f(x) = c$ ise $f'(x) = 0$.
- $f(x) = a \cdot x^n$ ise $f'(x) = a \cdot n \cdot x^{n - 1}$ ($n$ rasyonel); kök ve kesirleri önce üslü yaz.
- İkinci türev: $f''(x) = \frac{d^2 f}{dx^2}$; konumun birinci türevi hız, ikinci türevi ivmedir.
- $f$, $a$'da sürekli ve $f'(a^-) = f'(a^+) = k$ ise $f'(a) = k$.
- Sürekli olmayan noktada türev yoktur; türevli olan nokta süreklidir.
- Kırılma noktası: sürekli ama soldan ve sağdan türevler farklı; grafikte sivri köşe.

## Sonraki adım

Alıştırmaya geç (aşağıdaki düğme). Sonraki ders **Türevlenebilen İki Fonksiyonun Toplamının, Farkının, Çarpımının ve Bölümünün Türevi**: polinomlarda terim terim türev almanın neden doğru olduğunu ve çarpım, bölüm biçimindeki fonksiyonların türevini öğreneceksin.
