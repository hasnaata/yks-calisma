---
baslik: Türev Kavramı
ders: ayt-matematik
sure: 25 dk
kaynak: MEBİ Konu Özeti fa388ca2cd
guncelleme: 2026-12-12
---
# Türev Kavramı

<div class="giris" dir="rtl" lang="ar">

**الدرس ده عن إيه؟** عن المشتقة (türev): إزاي نقيس سرعة تغيّر الدالة في لحظة واحدة بالظبط، مش على فترة كاملة.

- هتفرّق بين معدل التغير المتوسط (ortalama değişim oranı) ومعدل التغير اللحظي (anlık değişim oranı)، زي الفرق بين السرعة المتوسطة (ortalama hız) وسرعة العربية في لحظة معيّنة (anlık hız).
- هتحسب المشتقة بتعريف النهاية (limit)، وتفهم إنها ميل المماس (teğet) للرسمة عند النقطة دي.
- هتحسب المشتقة من الشمال ومن اليمين (soldan ve sağdan türev) وتعرف إمتى المشتقة بتكون موجودة.

**ليه مهم؟** المشتقة من أكتر المواضيع اللي بييجي منها أسئلة في AYT رياضيات، والدرس ده هو الأساس لكل اللي جاي بعده.

خد وقتك مع الأمثلة المحلولة، وكل خطوة هتبني على اللي قبلها.

</div>

**Bu dersin sonunda:** bir fonksiyonun iki nokta arasındaki ortalama değişim oranını ve bir noktadaki anlık değişim oranını (türevini) limit tanımıyla hesaplayabilecek, türevi teğetin eğimi olarak yorumlayabilecek ve soldan, sağdan türevi bularak bir noktada türev olup olmadığına karar verebileceksin.

> **AYT'de yeri:** Türev, AYT Matematik'in en çok soru gelen konularından biridir. Bu dersten doğrudan gelen kalıplar: "$\lim_{h \to 0} \frac{f(2 + 3h) - f(2)}{h}$ ifadesi neye eşittir?", "grafiğe çizilen teğete göre $f'(a)$ kaçtır?", "parçalı fonksiyonun $x = a$ noktasında türevli olması için $a + b$ kaçtır?" ve hareket problemlerinde ortalama hız ile anlık hızın karşılaştırılması.

## Önce hatırla

<details><summary>Limitten: $\lim_{x \to 3} \frac{x^2 - 9}{x - 3}$ limitinin değeri kaçtır?</summary>
$x = 3$ yazınca $\frac{0}{0}$ çıkar; payı çarpanlarına ayır: $\frac{(x - 3)(x + 3)}{x - 3} = x + 3$. Limit $3 + 3 = 6$. Bu derste türevi bulurken hep bu tür $\frac{0}{0}$ limitleriyle karşılaşacaksın.
</details>

<details><summary>Süreklilikten: $f(x) = x^2 - 1$ ($x < 2$) ve $f(x) = ax + 1$ ($x \ge 2$) fonksiyonu $x = 2$ noktasında sürekli ise $a$ kaçtır?</summary>
Soldan limit $2^2 - 1 = 3$, sağdan limit ve $f(2)$ değeri $2a + 1$. Süreklilik için üçü eşit olmalı: $2a + 1 = 3$, $a = 1$. Türevin var olması için de önce fonksiyonun o noktada sürekli olması gerekecek.
</details>

## Ortalama değişim oranı

**Örnek.** Düz bir yolda hareket eden bir aracın başlangıç noktasına uzaklığı (konumu) $t$ saniye sonunda $x(t) = 2t^2$ metredir. Araç $1.$ ve $3.$ saniyeler arasında ortalama kaç m/s hızla gitmiştir?

$x(1) = 2$ m, $x(3) = 18$ m. Araç $\Delta t = 3 - 1 = 2$ saniyede $\Delta x = 18 - 2 = 16$ metre yol almış:

$$V_{\text{ort}} = \frac{\Delta x}{\Delta t} = \frac{16}{2} = 8 \text{ m/s}$$

![Konum–zaman grafiği: mavi x(t) = 2t² eğrisi. Eğri üzerinde t₀ = 1'de 2 ve t = 3'te 18 değerli iki nokta. Bu iki noktadan kırmızı bir doğru (kiriş) geçiyor. Sarı kesikli çizgilerle yatayda Δt = 2, dikeyde Δx = 16 gösterilmiş.](gorsel/ayt-matematik/18-01-ortalama.svg "Ortalama hız, iki noktadan geçen kirişin eğimidir: 16 ÷ 2 = 8.")

**Kural.** $t_0$ ile $t$ arasında

$$V_{\text{ort}} = \frac{\Delta x}{\Delta t} = \frac{x(t) - x(t_0)}{t - t_0}$$

- $\Delta t$: **bağımsız** değişkendeki (zamandaki) değişim.
- $\Delta x$: **bağımlı** değişkendeki (konumdaki) değişim.
- $\frac{\Delta x}{\Delta t}$ oranına **ortalama değişim oranı** denir.

Grafikte bu oran, eğri üzerindeki iki noktadan geçen doğrunun (kirişin) eğimidir. Konum yerine herhangi bir $f$ fonksiyonu için de aynıdır: $[a, b]$ aralığında ortalama değişim oranı $\frac{f(b) - f(a)}{b - a}$.

## Anlık değişim oranı

Ortalama hız, aracın tam $t = 1$ anında ne kadar hızlı gittiğini söylemez. Hız göstergesinin o anda gösterdiği değeri bulmak için zaman aralığını küçültelim.

![Bir otomobilin direksiyon arkasından görünen gösterge paneli. Solda 0'dan 220 km/h'e kadar işaretli hız göstergesi, sağda devir göstergesi.](gorsel/ayt-matematik/18-01-hiz-gostergesi.jpg "Hız göstergesi bir yolculuğun ortalama hızını değil, o andaki hızı, yani anlık değişim oranını gösterir. Görsel: Trogain, CC BY-SA 4.0.")

**Örnek.** Aynı araç için $t_0 = 1$ alıp $t$'yi $1$'e yaklaştıralım.

| $t$ | $2$ | $1{,}5$ | $1{,}1$ | $1{,}01$ |
|---|---|---|---|---|
| $\frac{x(t) - x(1)}{t - 1}$ | $\frac{8 - 2}{1} = 6$ | $\frac{4{,}5 - 2}{0{,}5} = 5$ | $\frac{2{,}42 - 2}{0{,}1} = 4{,}2$ | $4{,}02$ |

Oranlar $4$'e yaklaşıyor. Bunu limitle kesinleştir:

$$\lim_{t \to 1} \frac{2t^2 - 2}{t - 1} = \lim_{t \to 1} \frac{2(t - 1)(t + 1)}{t - 1} = \lim_{t \to 1} 2(t + 1) = 4$$

Aracın $t = 1$ anındaki **anlık hızı** $4$ m/s'dir.

**Kural.** $t_0$ anındaki anlık değişim oranı, $t$ $t_0$'a yaklaşırken ortalama değişim oranının limitidir:

$$x'(t_0) = \lim_{t \to t_0} \frac{x(t) - x(t_0)}{t - t_0}$$

## Türevin tanımı

Bir fonksiyonun bir noktadaki anlık değişim oranına, fonksiyonun o noktadaki **türevi** denir.

**Örnek.** $f(x) = x^2 - 3x$ fonksiyonunun $x = 2$ noktasındaki türevini bulalım. $f(2) = 4 - 6 = -2$.

$$f'(2) = \lim_{x \to 2} \frac{f(x) - f(2)}{x - 2} = \lim_{x \to 2} \frac{x^2 - 3x + 2}{x - 2} = \lim_{x \to 2} \frac{(x - 1)(x - 2)}{x - 2} = 2 - 1 = 1$$

**Kural.** $f\colon A \to \mathbb{R}$ ve $a \in A$ için

$$f'(a) = \lim_{x \to a} \frac{f(x) - f(a)}{x - a}$$

limiti bir gerçek sayı olarak varsa bu sayıya $f$'nin $x = a$ noktasındaki türevi denir. Aynı türev üç biçimde yazılır:

| Gösterim | Okunuşu |
|---|---|
| $f'(a)$ | "f üssü a" ya da "f türev a" |
| $\left.\dfrac{df}{dx}\right\vert_{x = a}$ | "x = a için df bölü dx" |
| $Df(a)$ | "D f a" |

Limitte $x = a$ yazınca her zaman $\frac{0}{0}$ çıkar; bu yüzden çarpanlara ayırma ya da sadeleştirme gerekir.

## Aynı tanım $h$ ile

$x - a = h$ dersen $x = a + h$ olur ve $x \to a$ iken $h \to 0$ olur. Tanım şu biçimi alır:

$$f'(a) = \lim_{h \to 0} \frac{f(a + h) - f(a)}{h}$$

**Örnek.** $f(x) = \frac{1}{x}$ için $f'(2)$:

$$\frac{f(2 + h) - f(2)}{h} = \frac{\frac{1}{2 + h} - \frac{1}{2}}{h} = \frac{2 - (2 + h)}{2(2 + h)\,h} = \frac{-1}{2(2 + h)}$$

$h \to 0$ iken $f'(2) = -\frac{1}{4}$.

### Türevi limitin içinde tanımak

ÖSYM çoğu zaman fonksiyonu vermez; $f'(a)$'yı verir ve tanıma benzeyen bir limit sorar.

**Örnek.** $f'(3) = 5$ ise $\lim_{h \to 0} \frac{f(3 + 2h) - f(3)}{h}$ kaçtır?

Paydada $2h$ olsaydı tanımın aynısı olurdu. Pay ve paydayı $2$ ile genişlet: $2 \cdot \frac{f(3 + 2h) - f(3)}{2h}$. $2h \to 0$ olduğundan kesir $f'(3)$'e gider. Sonuç $2 \cdot 5 = 10$.

**Kural.** $k \ne 0$ için

$$\lim_{h \to 0} \frac{f(a + kh) - f(a)}{h} = k \cdot f'(a)$$

Önemli olan, $f$'nin içine eklenen miktar ile paydadaki miktarın **aynı** olmasıdır. Aynı değilse oranları kadar katsayı çıkar.

## Türev, teğetin eğimidir

Konum grafiğinde $t$ $1$'e yaklaştıkça kirişler dönerek tek bir doğruya yerleşir: eğriye $P(1, 2)$ noktasında **teğet** olan doğru.

![x(t) = 2t² eğrisi ve üzerindeki P(1, 2) noktası. P'den geçen üç kırmızı kiriş: t = 3'e giden eğimi 8, t = 2'ye giden eğimi 6, t = 1,5'e giden eğimi 5. P'de eğriye değen yeşil teğet doğrusunun eğimi 4.](gorsel/ayt-matematik/18-01-teget.svg "İkinci nokta P'ye yaklaştıkça kirişlerin eğimi 8, 6, 5 diye azalır ve teğetin eğimi olan 4'e yaklaşır.")

**Kural.** $f'(a)$, $f$'nin grafiğine $\big(a, f(a)\big)$ noktasında çizilen teğetin eğimidir.

**Örnek.** $f(x) = x^2$ grafiğine $x = 1$ apsisli noktada çizilen teğetin denklemi:

$f(1) = 1$ ve $f'(1) = \lim_{x \to 1} \frac{x^2 - 1}{x - 1} = \lim_{x \to 1} (x + 1) = 2$. Noktası $(1, 1)$, eğimi $2$ olan doğru: $y - 1 = 2(x - 1)$, yani $y = 2x - 1$.

Teğet eğimi pozitifse fonksiyon o noktada artıyor, negatifse azalıyor demektir.

## Soldan ve sağdan türev

Parçalı fonksiyonlarda kural, $a$'nın solunda ve sağında farklıdır. Bu yüzden limiti iki yönden ayrı alırız.

**Kural.** $f\colon A \to \mathbb{R}$ ve $a \in A$ için

$$f'(a^-) = \lim_{x \to a^-} \frac{f(x) - f(a)}{x - a} \ \text{(soldan türev)}, \qquad f'(a^+) = \lim_{x \to a^+} \frac{f(x) - f(a)}{x - a} \ \text{(sağdan türev)}$$

$f$, $x = a$ noktasında **sürekli** ve $f'(a^-) = f'(a^+)$ ise bu ortak değer $f'(a)$'dır. Biri bile sağlanmazsa $x = a$ noktasında türev yoktur.

**Örnek 1.** $f(x) = \begin{cases} x^2, & x < 1 \\ 2x - 1, & x \ge 1 \end{cases}$ için $f'(1)$ var mı?

- Süreklilik: soldan limit $1$, sağdan limit $1$, $f(1) = 1$. Sürekli.
- Soldan türev: $\lim_{x \to 1^-} \frac{x^2 - 1}{x - 1} = \lim_{x \to 1^-} (x + 1) = 2$.
- Sağdan türev: $\lim_{x \to 1^+} \frac{(2x - 1) - 1}{x - 1} = \lim_{x \to 1^+} \frac{2(x - 1)}{x - 1} = 2$.

İkisi eşit: $f'(1) = 2$.

**Örnek 2.** $f(x) = |x - 2|$ için $x = 2$ noktası. $f(2) = 0$ ve fonksiyon süreklidir.

- $x < 2$ iken $f(x) = 2 - x$: $f'(2^-) = \lim_{x \to 2^-} \frac{2 - x}{x - 2} = -1$.
- $x > 2$ iken $f(x) = x - 2$: $f'(2^+) = \lim_{x \to 2^+} \frac{x - 2}{x - 2} = 1$.

$-1 \ne 1$ olduğundan $f$'nin $x = 2$ noktasında türevi **yoktur**. Grafikte bu nokta sivri bir köşedir; böyle noktaları bir sonraki derste inceleyeceksin.

## Türevin keşfi

Türev, bağımsız değişkendeki küçük bir değişimin fonksiyonun değerinde ne kadar değişim yarattığını ölçer. Fizikte hız ve ivme, geometride teğet, ekonomide maliyetin değişimi hep bu fikre dayanır.

Türevin bugünkü kavramını 17. yüzyılda İngiliz matematikçi **Isaac Newton** ve Alman matematikçi **Gottfried Wilhelm Leibniz** birbirinden bağımsız olarak geliştirdi. Newton türevi hareket yasalarını anlatmak için, Leibniz ise eğrileri ve grafikleri incelemek için kullandı. Bugün kullandığımız $\frac{dy}{dx}$ gösterimi Leibniz'den gelir.

## ÖSYM tuzakları

> **Ortalama ile anlık hızı karıştırmak:** $[t_0, t]$ aralığındaki $\frac{\Delta x}{\Delta t}$ ortalama hızdır. "$t_0$ anındaki hız" sorulduğunda limit (türev) gerekir; iki değer genellikle farklıdır.

> **Katsayıyı unutmak:** $\lim_{h \to 0} \frac{f(a + 3h) - f(a)}{h} = 3f'(a)$'dır, $f'(a)$ değil. $\lim_{h \to 0} \frac{f(a - h) - f(a)}{h} = -f'(a)$ olur.

> **$f'(a)$ ile $f(a)$'yı karıştırmak:** $f(a)$ noktanın yüksekliği, $f'(a)$ o noktadaki teğetin eğimidir. Grafik sorularında seçeneklerde ikisi de bulunur.

> **Parçaların eğimine bakıp sürekliliği unutmak:** $f(x) = x + 1$ ($x < 1$), $f(x) = x + 3$ ($x \ge 1$) fonksiyonunun iki parçasının da eğimi $1$'dir; ama fonksiyon $x = 1$'de sürekli olmadığı için orada türevi yoktur.

> **Tanımda $f(a)$ yerine $a$ yazmak:** Pay $f(x) - f(a)$'dır. $f(x) - a$ yazan, yanlış limit hesaplar.

## Kendini dene

### Soru 1
Bir bisikletlinin konumu $t$ saniye sonunda $x(t) = t^2 + 3t$ metredir. Bisikletlinin $2.$ ve $5.$ saniyeler arasındaki ortalama hızı kaç m/s'dir?

A) $7$
B) $8$
C) $10$
D) $13$
E) $30$

**Cevap:** C
**Çözüm:** $x(2) = 4 + 6 = 10$, $x(5) = 25 + 15 = 40$. $V_{\text{ort}} = \frac{40 - 10}{5 - 2} = \frac{30}{3} = 10$ m/s. $30$, $\Delta x$'tir; zamana bölmeyi unutan bulur.

### Soru 2
$f'(2) = 3$ olduğuna göre

$$\lim_{h \to 0} \frac{f(2 + 4h) - f(2)}{h}$$

limitinin değeri kaçtır?

A) $\frac{3}{4}$
B) $3$
C) $7$
D) $12$
E) $16$

**Cevap:** D
**Çözüm:** Pay ve paydayı $4$ ile genişlet: $4 \cdot \frac{f(2 + 4h) - f(2)}{4h} \to 4 \cdot f'(2) = 12$. Katsayıyı unutan $3$, ters çeviren $\frac{3}{4}$ bulur.

### Soru 3
$f(x) = x^2 - 4x$ fonksiyonunun grafiğine $x = 3$ apsisli noktada çizilen teğetin eğimi kaçtır?

A) $-3$
B) $-1$
C) $1$
D) $2$
E) $3$

**Cevap:** D
**Çözüm:** $f(3) = 9 - 12 = -3$. $f'(3) = \lim_{x \to 3} \frac{x^2 - 4x + 3}{x - 3} = \lim_{x \to 3} \frac{(x - 1)(x - 3)}{x - 3} = 2$. $-3$, noktanın ordinatı $f(3)$'tür; eğim değildir.

## Özet kartı

- Ortalama değişim oranı: $\frac{f(b) - f(a)}{b - a}$, iki noktadan geçen kirişin eğimi.
- Türev (anlık değişim oranı): $f'(a) = \lim_{x \to a} \frac{f(x) - f(a)}{x - a} = \lim_{h \to 0} \frac{f(a + h) - f(a)}{h}$.
- Gösterimler: $f'(a)$, $\left.\frac{df}{dx}\right\vert_{x = a}$, $Df(a)$.
- $f'(a)$, grafiğe $\big(a, f(a)\big)$ noktasında çizilen teğetin eğimidir; konum fonksiyonunda anlık hızdır.
- $\lim_{h \to 0} \frac{f(a + kh) - f(a)}{h} = k \cdot f'(a)$.
- $f'(a)$ vardır $\iff$ $f$, $a$'da sürekli ve $f'(a^-) = f'(a^+)$.

## Sonraki adım

Alıştırmaya geç (aşağıdaki düğme). Sonraki ders **Türev Alma Kuralları**: her seferinde limit hesaplamak yerine $x^n$ gibi fonksiyonların türevini tek adımda bulmayı ve sürekli olduğu hâlde türevi olmayan "kırılma noktalarını" grafikte tanımayı öğreneceksin.
