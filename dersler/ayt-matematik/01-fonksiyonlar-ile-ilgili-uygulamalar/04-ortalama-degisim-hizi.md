---
baslik: Ortalama Değişim Hızı
ders: ayt-matematik
sure: 20 dk
kaynak: MEBİ Konu Özeti 93ac92eeec
guncelleme: 2026-12-12
---
# Ortalama Değişim Hızı

<div class="giris" dir="rtl" lang="ar">

**الدرس ده عن إيه؟** عن متوسط معدل التغير (ortalama değişim hızı): الدالة بتتغير قد إيه في المتوسط لكل وحدة واحدة من x على فترة معينة.

- هتعرف إنه ميل (eğim) الخط القاطع (kesen) اللي بيعدّي بنقطتين على الرسمة، وبيتحسب إنك تقسم التغير في قيمة الدالة على طول الفترة.
- هتشوف إن الدالة الخطية (doğrusal fonksiyon) معدلها ثابت في أي فترة، وإن الدالة المتزايدة (artan) معدلها موجب والمتناقصة (azalan) معدلها سالب.
- هتربطه بالحياة: متوسط السرعة (ortalama hız) لعربية أو عجلة هو نفس الفكرة بالظبط.

**ليه مهم؟** أسئلة AYT بتديك قانون أو جدول أو رسمة وتسألك عن المعدل في فترة، أو تطلب منك مجهول لو المعدل معروف.

لو فهمت إن متوسط السرعة هو المسافة مقسومة على الزمن، يبقى إنت فاهم نص الدرس من دلوقتي.

</div>

**Bu dersin sonunda:** bir fonksiyonun bir aralıktaki ortalama değişim hızını kuralından, tablosundan ya da grafiğinden hesaplayabilecek, bunun kesen doğrunun eğimi olduğunu bilecek ve işaretini fonksiyonun artıp azalmasıyla yorumlayabileceksin.

> **AYT'de yeri:** "$f(x) = x^2 + kx$ fonksiyonunun $[1, 3]$ aralığındaki ortalama değişim hızı $10$ ise $k$ kaçtır?", "Grafiği verilen fonksiyonun $[1, 4]$ aralığındaki ortalama değişim hızı kaçtır?" ve yol–zaman, nüfus, kâr gibi durumlarda "hangi aralıkta değişim daha hızlıdır?" kalıpları gelir.

## Önce hatırla

<details><summary>Önceki dersten: $f(x) = -3x + 4$ fonksiyonu artan mı, azalan mı? $[0, 2]$ aralığındaki en büyük değeri kaçtır?</summary>
Eğim $-3 < 0$, fonksiyon azalandır. Azalan fonksiyonun en büyük değeri sol uçtadır: $f(0) = 4$. Bu derste "ne kadar hızlı azalıyor?" sorusunu soracağız: $x$ bir birim artınca $f(x)$, $3$ azalıyor.
</details>

<details><summary>İlk dersten: $(1, 2)$ ve $(4, 11)$ noktalarından geçen doğrunun eğimi kaçtır?</summary>
$m = \frac{11 - 2}{4 - 1} = \frac{9}{3} = 3$. Eğim, $y$'deki değişimin $x$'teki değişime oranıdır. Bu dersin formülü tam olarak budur.
</details>

## Ortalama hızdan ortalama değişim hızına

**Örnek.** Bir araç yola çıktıktan $1$ saat sonra başlangıç noktasından $60$ km, $3$ saat sonra $210$ km uzaktadır. Bu iki an arasındaki ortalama hızı nedir?

İki saatte $210 - 60 = 150$ km yol alınmış: ortalama hız $\frac{150}{3 - 1} = 75$ km/sa. Araç bu sürede bazen hızlanmış, bazen yavaşlamış olabilir; ortalama hız yalnızca **baştaki ve sondaki** konuma bakar.

Konumu $f(t)$ ile gösterirsek hesap şudur: $\frac{f(3) - f(1)}{3 - 1}$. Bu oran her fonksiyon için tanımlanabilir.

**Kural.** $f$ fonksiyonunun $[a, b]$ aralığındaki **ortalama değişim hızı**

$$\frac{f(b) - f(a)}{b - a}$$

oranıdır. "$x$ bir birim arttığında $f(x)$ ortalama ne kadar değişir?" sorusunun cevabıdır.

## Kesen doğrunun eğimi

**Örnek.** $f(x) = \frac{x^2}{4}$ fonksiyonunun $[2, 6]$ aralığındaki ortalama değişim hızını bulalım.

$f(2) = 1$ ve $f(6) = 9$. Ortalama değişim hızı $\frac{9 - 1}{6 - 2} = \frac{8}{4} = 2$.

![Koordinat düzleminde yeşil y = f(x) eğrisi ve onu A(2, 1) ile B(6, 9) noktalarında kesen mavi d doğrusu. A'dan sağa sarı kesikli b − a = 4 çizgisi, oradan B'ye sarı kesikli f(b) − f(a) = 8 çizgisi. d doğrusunun x ekseniyle yaptığı açı ve A noktasında yatayla yaptığı açı α olarak işaretli.](gorsel/ayt-matematik/01-04-kesen.svg "Sarı dik üçgende tan α = 8/4 = 2. Bu, d doğrusunun eğimidir ve ortalama değişim hızına eşittir.")

Grafikte $A(2, 1)$ ile $B(6, 9)$ noktalarını birleştiren $d$ doğrusu, eğriyi iki noktada kestiği için **kesen** diye adlandırılır. Sarı dik üçgende $\alpha$ açısının karşı dik kenarı $f(b) - f(a) = 8$, komşu dik kenarı $b - a = 4$:

$$\tan\alpha = \frac{f(b) - f(a)}{b - a} = 2$$

Yatay kesikli çizgi x eksenine paralel olduğundan bu $\alpha$, $d$'nin x ekseniyle pozitif yönde yaptığı açıdır. İlk dersten biliyorsun: bu açının tanjantı $d$'nin eğimidir.

**Kural.** $f$'nin $[a, b]$ aralığındaki ortalama değişim hızı, grafiği $(a, f(a))$ ve $(b, f(b))$ noktalarında kesen doğrunun **eğimine** eşittir:

$$\text{ortalama değişim hızı} = \frac{f(b) - f(a)}{b - a} = \tan\alpha$$

Eğri bu iki nokta arasında nasıl kıvrılırsa kıvrılsın, sonuç değişmez; yalnızca uç noktalar önemlidir.

### Doğrusal fonksiyonlarda

**Örnek.** $f(x) = 3x - 2$ için $[1, 5]$ aralığında: $\frac{f(5) - f(1)}{5 - 1} = \frac{13 - 1}{4} = 3$. $[-10, 0]$ aralığında: $\frac{-2 - (-32)}{10} = 3$. Hep $3$.

**Kural.** $f(x) = ax + b$ biçimindeki doğrusal fonksiyonun grafiği zaten bir doğrudur; kesen, grafiğin kendisidir. Bu yüzden **her aralıkta** ortalama değişim hızı eğime, yani $a$'ya eşittir.

## İşaret: artan, azalan

![Üç küçük grafik yan yana. Birincide artan mavi eğri ve a ile b noktalarını birleştiren yükselen kırmızı kesikli kesen; altında ODH > 0. İkincide azalan yeşil eğri ve alçalan kesen; altında ODH < 0. Üçüncüde önce alçalıp sonra yükselen sarı eğri, a ve b'de aynı yükseklikte; kesen yatay, altında ODH = 0.](gorsel/ayt-matematik/01-04-isaret.svg "ODH: ortalama değişim hızı. Kırmızı kesenin yükselip alçaldığına bak.")

- $f$, $[a, b]$ aralığında **artan** ise $b > a$ iken $f(b) > f(a)$; pay ve payda pozitif: ortalama değişim hızı **pozitiftir**.
- $f$, $[a, b]$ aralığında **azalan** ise $f(b) < f(a)$; pay negatif: ortalama değişim hızı **negatiftir**.

**Örnek.** $f(x) = \frac{12}{x}$, $[2, 6]$ aralığında azalandır: $\frac{f(6) - f(2)}{6 - 2} = \frac{2 - 6}{4} = -1$.

Bu kuralların tersi her zaman doğru değildir:

- $f(x) = x^2$ için $[-2, 2]$ aralığında $\frac{4 - 4}{4} = 0$. Fonksiyon sabit değil; önce azalıp sonra artıyor ama uçlardaki değerler eşit.
- Önceki dersteki grafikte $f(-2) = 1$, $f(6) = 3$ idi: $[-2, 6]$ aralığında ortalama değişim hızı $\frac{3 - 1}{8} = \frac{1}{4} > 0$. Oysa $f$, $(1, 4)$ aralığında azalıyordu.

> **Tuzak:** Ortalama değişim hızının pozitif olmasından "fonksiyon bu aralıkta artandır" sonucunu çıkarmak. Pozitif ortalama, yalnızca son değerin ilk değerden büyük olduğunu söyler.

## Kuraldan hesap ve parametre

**Örnek.** $f(x) = x^2 - 3x$, $[1, 4]$ aralığında: $f(1) = -2$, $f(4) = 16 - 12 = 4$. Ortalama değişim hızı $\frac{4 - (-2)}{4 - 1} = \frac{6}{3} = 2$.

**Örnek 2 (parametre).** $f(x) = x^2 + kx$ fonksiyonunun $[1, 3]$ aralığındaki ortalama değişim hızı $10$ ise $k$ kaçtır?

$f(3) = 9 + 3k$, $f(1) = 1 + k$.

$$\frac{(9 + 3k) - (1 + k)}{3 - 1} = \frac{8 + 2k}{2} = 4 + k = 10 \quad\Rightarrow\quad k = 6$$

Kontrol: $f(3) = 27$, $f(1) = 7$, $\frac{27 - 7}{2} = 10$.

**Kısa yol.** $f(x) = x^2$ için $[a, b]$ aralığında

$$\frac{b^2 - a^2}{b - a} = \frac{(b - a)(b + a)}{b - a} = a + b$$

$f(x) = x^2 + kx + c$ için buna doğrusal kısmın eğimi eklenir: $a + b + k$ ($c$ sabiti farkta sadeleşir). Kontrol: $x^2 - 3x$ için $[1, 4]$ aralığında $1 + 4 - 3 = 2$; yukarıdaki sonuç.

## Tablodan ve grafikten

**Örnek.** Bir bisikletlinin yola çıktıktan sonra aldığı yol tabloda ve grafikte verilmiştir.

| Süre (saat) | $0$ | $1$ | $2$ | $3$ |
|---|---|---|---|---|
| Yol (km) | $0$ | $12$ | $20$ | $36$ |

![Koordinat düzleminde yol–zaman grafiği. Mavi kırık çizgi (0, 0), (1, 12), (2, 20) ve (3, 36) noktalarını birleştiriyor; parçaların yanında 12 km/sa, 8 km/sa ve 16 km/sa yazıyor. (0, 0) ile (3, 36) arasında kırmızı kesikli kesen, yanında ortalama 12 km/sa yazıyor.](gorsel/ayt-matematik/01-04-yol.svg "Her parçanın eğimi o saatteki ortalama hız, kırmızı kesenin eğimi bütün yolculuğun ortalama hızıdır.")

- $[0, 1]$: $\frac{12 - 0}{1} = 12$ km/sa
- $[1, 2]$: $\frac{20 - 12}{1} = 8$ km/sa (en yavaş saat)
- $[2, 3]$: $\frac{36 - 20}{1} = 16$ km/sa (en hızlı saat)
- $[0, 3]$: $\frac{36 - 0}{3} = 12$ km/sa

Bütün yolculuğun ortalama hızı $12$ km/sa; saatlik hızların ortalaması da burada $\frac{12 + 8 + 16}{3} = 12$ çıktı, çünkü aralıklar eşit uzunlukta. Aralıklar eşit değilse bu eşitlik bozulur: her zaman **toplam değişim ÷ toplam aralık** hesapla.

**Kural.** Yol–zaman grafiğinde ortalama değişim hızı **ortalama hızdır** ve birimi "yolun birimi / zamanın birimi"dir (km/sa). Grafikte hangi aralığın kesen doğrusu daha dikse o aralıkta ortalama değişim daha hızlıdır.

## ÖSYM tuzakları

> **Payı ve paydayı ters sırayla yazmak:** $\frac{f(a) - f(b)}{b - a}$ yazan doğru sayıyı ters işaretle bulur. Payda da paydada da aynı sıra: önce $b$, sonra $a$.

> **Değerlerin ortalamasını almak:** $\frac{f(a) + f(b)}{2}$ ortalama **değer**dir, ortalama değişim hızı değildir.

> **$b - a$'ya bölmeyi unutmak:** $f(b) - f(a)$ toplam değişimdir; birim başına değişim için aralığın uzunluğuna böl.

> **Sıfırı "sabit" sanmak:** Ortalama değişim hızı $0$ ise yalnızca $f(a) = f(b)$'dir. $x^2$, $[-2, 2]$ aralığında sabit değildir.

> **Eşit olmayan aralıkların hızlarını ortalamak:** $2$ saat $60$ km/sa, $1$ saat $90$ km/sa giden aracın ortalama hızı $\frac{120 + 90}{3} = 70$ km/sa'tir, $75$ değil.

## Kendini dene

### Soru 1
$f(x) = x^3$ fonksiyonunun $[0, 2]$ aralığındaki ortalama değişim hızı kaçtır?

A) $2$
B) $4$
C) $6$
D) $8$
E) $12$

**Cevap:** B
**Çözüm:** $\frac{f(2) - f(0)}{2 - 0} = \frac{8 - 0}{2} = 4$. $8$, aralığın uzunluğuna bölmeyi unutanın; $2$, $f(2)$ yerine $2^2$ yazanın cevabıdır.

### Soru 2
Bir $f$ fonksiyonunun $[1, 5]$ aralığındaki ortalama değişim hızı $0$'dır.

Buna göre aşağıdakilerden hangisi **kesinlikle** doğrudur?

A) $f(1) = f(5)$
B) $f$, $[1, 5]$ aralığında sabittir.
C) $f(1) = 0$ ve $f(5) = 0$
D) $f(3) = f(1)$
E) $f(5) = 4$

**Cevap:** A
**Çözüm:** $\frac{f(5) - f(1)}{5 - 1} = 0$ ise pay sıfırdır: $f(5) = f(1)$. Fonksiyonun sabit olması gerekmez; $x^2$, $[-2, 2]$ aralığında önce azalıp sonra artar ama uç değerleri eşittir. Uç değerlerin $0$ olması ya da aradaki $f(3)$ değeri hakkında bir şey söylenemez.

### Soru 3
Bir araç düz bir yolda hep aynı yönde gitmiştir. İlk $3$ saatteki ortalama hızı $80$ km/sa, sonraki $2$ saatteki ortalama hızı $50$ km/sa'tir.

Buna göre aracın bu $5$ saatteki ortalama hızı kaç km/sa'tir?

A) $60$
B) $65$
C) $68$
D) $70$
E) $75$

**Cevap:** C
**Çözüm:** Ortalama hız, toplam yol ÷ toplam süredir. Yol $3 \cdot 80 + 2 \cdot 50 = 340$ km, ortalama hız $\frac{340}{5} = 68$ km/sa. $65$, iki hızın ortalamasını alanın cevabıdır; süreler eşit olmadığı için bu yanlıştır.

## Özet kartı

- Ortalama değişim hızı: $\frac{f(b) - f(a)}{b - a}$, yani $x$ bir birim artınca $f(x)$'teki ortalama değişim.
- Grafikte $(a, f(a))$ ve $(b, f(b))$'den geçen kesen doğrunun eğimidir: $\tan\alpha$.
- $f(x) = ax + b$ için her aralıkta $a$.
- Artan fonksiyonda pozitif, azalanda negatif; tersi her zaman doğru değil ($0$ ise yalnızca $f(a) = f(b)$).
- Kısa yol: $x^2 + kx + c$ için $[a, b]$ aralığında $a + b + k$.
- Yol–zaman grafiğinde ortalama değişim hızı ortalama hızdır: toplam yol ÷ toplam süre.

## Sonraki adım

Alıştırmaya geç (aşağıdaki düğme). Sonraki ünitenin ilk dersi **İkinci Dereceden Bir Değişkenli Fonksiyonun Grafiğinin Çizimi**: bu ünitede $x^2$'li fonksiyonların en küçük değerini kare tamamlayarak buldun; şimdi bu fonksiyonların grafiği olan parabolü adım adım çizeceksin.
