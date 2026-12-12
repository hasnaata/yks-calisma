---
baslik: Değişken Değiştirme Yöntemi
ders: ayt-matematik
sure: 25 dk
kaynak: MEBİ Konu Özeti 79b325e354
guncelleme: 2026-12-12
---
# Değişken Değiştirme Yöntemi

<div class="giris" dir="rtl" lang="ar">

**الدرس ده عن إيه؟** عن طريقة التعويض أو تغيير المتغير (değişken değiştirme): إزاي تاخد تكامل شكله صعب وتحوّله لتكامل سهل بحرف جديد u.

- هتعرف يعني إيه التفاضل (diferansiyel): d(f(x)) = f′(x)dx، وهو أساس الطريقة دي.
- هتتعلم الخطوات: تسمّي اللي جوّه u، تكتب du، تكامل بقاعدة الأس (kuvvet kuralı)، وبعدين ترجّع u للي كانت عليه.
- هتعرف تظبط المعامل لو du ناقصها رقم، وتتعامل مع الجذور والكسور.

**ليه مهم؟** أسئلة التكامل في AYT كتير منها بتتحل بالطريقة دي في سطرين بدل ما تفك أقواس طويلة.

هي في الآخر قاعدة السلسلة (zincir kuralı) بالعكس، فإنت عارف نصها أصلًا.

</div>

**Bu dersin sonunda:** bir fonksiyonun diferansiyelini yazabilecek, içteki ifadenin türevi dışarıda çarpan olarak duran integralleri yeni bir değişkenle kuvvet kuralına indirip hesaplayabileceksin.

> **AYT'de yeri:** "$\int x(x^2 + 7)^3\,dx$ ifadesi aşağıdakilerden hangisidir?", "$\int \frac{x}{\sqrt{x^2 + 9}}\,dx$ nedir?", "$F(x) = \int \ldots\,dx$ ve $F(0)$ verildiğine göre $F(2)$ kaçtır?" ve "$\int 3x^2\,f'(x^3)\,dx$ ifadesi hangisine eşittir?" kalıpları gelir. Belirli integral sorularında da aynı yöntem kullanılır.

## Önce hatırla

<details><summary>Belirsiz integralden: $\int (3x^2 - 2x + 4)\,dx$ nedir?</summary>
Terim terim, üssü bir artırıp yeni üsse bölerek: $x^3 - x^2 + 4x + c$. Kontrol: türevi $3x^2 - 2x + 4$.
</details>

<details><summary>Belirsiz integralden: $f'(x) = 4x - 3$ ve $f(1) = 2$ ise $f(2)$ kaçtır?</summary>
$f(x) = 2x^2 - 3x + c$. $f(1) = 2 - 3 + c = 2$ ise $c = 3$. $f(2) = 8 - 6 + 3 = 5$.
</details>

## Diferansiyel

**Örnek.** $u = x^3 + 2x$ olsun. $\frac{du}{dx} = 3x^2 + 2$ olduğunu biliyorsun. Bu eşitliği $dx$ ile çarparak yazarsak

$$du = (3x^2 + 2)\,dx$$

olur. Buna $u$'nun **diferansiyeli** denir.

**Kural.** Türevlenebilir bir $f$ fonksiyonu için

$$d\big(f(x)\big) = f'(x)\,dx$$

ifadesine $f(x)$'in diferansiyeli denir. Kısaca: **türevini al, yanına $dx$ yaz.**

| $u$ | $du$ |
|---|---|
| $x^2 + 1$ | $2x\,dx$ |
| $3x - 1$ | $3\,dx$ |
| $x^3 - 4x$ | $(3x^2 - 4)\,dx$ |
| $\sqrt{x}$ | $\frac{1}{2\sqrt{x}}\,dx$ |

Diferansiyelin geometrik anlamı: $x$ değeri $dx$ kadar değişince, eğrinin o noktadaki **teğeti** boyunca $y$'deki değişim $dy = f'(x)\,dx$ olur. Gerçek değişim $\Delta y$ bundan biraz farklıdır; $dx$ küçüldükçe ikisi birbirine yaklaşır.

![y = x² eğrisi ve x = 1 noktasındaki kesikli teğet. x, 1'den 2'ye ilerliyor: yatay dx = 1. Teğet boyunca yükselme yeşil çizgiyle dy = 2. Eğri üzerindeki gerçek yükselme kırmızı çizgiyle Δy = 3.](gorsel/ayt-matematik/20-02-diferansiyel.svg "dy, teğet boyunca olan değişimdir: dy = f′(1)·dx = 2·1 = 2. Eğri üzerindeki gerçek değişim Δy = 4 − 1 = 3.")

Diferansiyel kavramını Isaac Newton ve Gottfried Wilhelm Leibniz birbirinden **bağımsız** olarak geliştirmiştir. Bugün kullandığımız $dx$, $dy$ ve $\int$ gösterimi Leibniz'den gelir; $\int$ işareti "toplam" anlamındaki Latince *summa* sözcüğünün uzatılmış S harfidir. Diferansiyel; hareketli cisimlerin hız ve ivmesinden devre analizine, maliyeti en aza indirmekten ilacın vücuttaki etkisini modellemeye kadar fizik, mühendislik, ekonomi ve tıpta kullanılır.

![Gottfried Wilhelm Leibniz'in yaklaşık 1695 yılında yapılmış yağlı boya portresinden yüz ayrıntısı: uzun, kıvırcık koyu peruklu, beyaz boyunbağlı bir adam.](gorsel/ayt-matematik/20-02-leibniz.jpg "Gottfried Wilhelm Leibniz (1646–1716). Derste kullandığın dx, du ve integral işareti onun gösterimidir. Resim: Christoph Bernhard Francke, yaklaşık 1695.")

## Yöntem: içteki ifadeye $u$ de

**Örnek.** $\int 2x\,(x^2 + 1)^3\,dx$ nedir?

Parantezi açmak uzun sürer. Ama dikkat et: $x^2 + 1$'in türevi $2x$, ve $2x$ zaten dışarıda çarpan olarak duruyor.

- $u = x^2 + 1$ de. Diferansiyel: $du = 2x\,dx$.
- İntegralde $x^2 + 1$ yerine $u$, $2x\,dx$ yerine $du$ yaz: $\int u^3\,du$.
- Kuvvet kuralı: $\frac{u^4}{4} + c$.
- $u$'yu geri yaz: $\frac{(x^2 + 1)^4}{4} + c$.

Kontrol (zincir kuralı): $\left[\frac{(x^2 + 1)^4}{4}\right]' = \frac{4(x^2 + 1)^3 \cdot 2x}{4} = 2x(x^2 + 1)^3$. Doğru.

![Beş kutulu dikey akış: 1. İçteki ifadeye u de. 2. Diferansiyel al, du = u′ dx. 3. İntegrali u ile yaz, x kalmasın. 4. Kuvvet kuralıyla integral al. 5. u yerine ifadeyi geri yaz.](gorsel/ayt-matematik/20-02-adimlar.svg "Üçüncü adım sınavdır: integralde hiç x kalmıyorsa doğru u'yu seçmişsin demektir.")

**Kural.** $n \neq -1$ olmak üzere $\int \big(f(x)\big)^n f'(x)\,dx$ biçimindeki integrallerde $u = f(x)$ dönüşümü yapılır, $du = f'(x)\,dx$ olur:

$$\int \big(f(x)\big)^n f'(x)\,dx = \int u^n\,du = \frac{u^{n+1}}{n+1} + c = \frac{\big(f(x)\big)^{n+1}}{n+1} + c$$

Değişken değiştirme, türevdeki **zincir kuralının tersidir**. Bu yüzden sonucu türev alarak kontrol etmek kolaydır.

### Katsayı eksikse ayarla

**Örnek.** $\int x\,(x^2 - 3)^4\,dx$ nedir?

$u = x^2 - 3$ ise $du = 2x\,dx$. Dışarıda $2x$ değil, yalnızca $x$ var. Sorun değil: $x\,dx = \frac{du}{2}$.

$$\int u^4 \cdot \frac{du}{2} = \frac{1}{2} \cdot \frac{u^5}{5} + c = \frac{(x^2 - 3)^5}{10} + c$$

**Kural.** Dışarıdaki çarpan $f'(x)$'in **sabit katı** ise sabit dışarı alınarak ayarlanır. Ama eksik olan bir **değişken** ise (örneğin $\int (x^2 + 1)^3\,dx$'te hiç $x$ yok) bu yöntem işe yaramaz; o zaman parantezi açarsın.

### İçi doğrusal ise: $(ax + b)^n$

**Örnek.** $\int (3x - 1)^5\,dx$ nedir?

$u = 3x - 1$, $du = 3\,dx$, yani $dx = \frac{du}{3}$.

$$\int u^5 \cdot \frac{du}{3} = \frac{u^6}{18} + c = \frac{(3x - 1)^6}{18} + c$$

**Kural.** $a \neq 0$, $n \neq -1$ için

$$\int (ax + b)^n\,dx = \frac{(ax + b)^{n+1}}{a\,(n+1)} + c$$

Yeni üsse bölmenin yanında **içteki katsayıya da** bölmeyi unutma.

**Açmak da doğru, ama sabit farklı çıkar.** $\int (2x + 1)^2\,dx$ için yöntemle $\frac{(2x + 1)^3}{6} + c$ bulunur. Açarsan $\int (4x^2 + 4x + 1)\,dx = \frac{4x^3}{3} + 2x^2 + x + c$. Birincisi açılınca $\frac{4x^3}{3} + 2x^2 + x + \frac{1}{6}$ olur: iki sonuç yalnızca **sabit** kadar ($\frac{1}{6}$) farklıdır. İkisi de doğrudur; fark $c$'nin içinde kaybolur.

## Kök ve kesirli biçimler

**Örnek.** $\int \frac{x}{\sqrt{x^2 + 9}}\,dx$ nedir?

$u = x^2 + 9$, $du = 2x\,dx$, yani $x\,dx = \frac{du}{2}$. Kökü üslü yaz: $\frac{1}{\sqrt{u}} = u^{-1/2}$.

$$\frac{1}{2}\int u^{-1/2}\,du = \frac{1}{2} \cdot \frac{u^{1/2}}{1/2} + c = \sqrt{x^2 + 9} + c$$

**Örnek 2.** $\int \frac{2x + 3}{(x^2 + 3x + 1)^3}\,dx$ nedir?

Paydadaki ifadenin türevi $2x + 3$, payda duruyor. $u = x^2 + 3x + 1$, $du = (2x + 3)\,dx$:

$$\int \frac{du}{u^3} = \int u^{-3}\,du = \frac{u^{-2}}{-2} + c = -\frac{1}{2(x^2 + 3x + 1)^2} + c$$

**Kural.** $n \neq 1$ olmak üzere $\int \frac{f'(x)}{\big(f(x)\big)^n}\,dx$ biçiminde $u = f(x)$ denir:

$$\int \frac{f'(x)}{\big(f(x)\big)^n}\,dx = \int u^{-n}\,du = \frac{\big(f(x)\big)^{1-n}}{1-n} + c$$

$n = 1$ olursa üs $-1$ olur ve kuvvet kuralı kullanılamaz; bu durum bu dersin konusu değildir.

## Genel biçim: $\int f'(g(x))\,g'(x)\,dx$

**Örnek.** $f(x) = x^2 + 1$ olmak üzere $\int 3x^2\,f'(x^3)\,dx$ nedir?

$u = x^3$ de, $du = 3x^2\,dx$. İntegral $\int f'(u)\,du$ olur. Türevi $f'(u)$ olan fonksiyon $f(u)$'dur:

$$\int 3x^2\,f'(x^3)\,dx = f(x^3) + c = x^6 + 1 + c$$

Sabit $1$, $c$ ile birleşebilir: sonuç $x^6 + c$ diye de yazılabilir. Kontrol: $f'(x) = 2x$, $f'(x^3) = 2x^3$, $3x^2 \cdot 2x^3 = 6x^5$ ve $(x^6)' = 6x^5$.

**Kural.**

$$\int f'\big(g(x)\big) \cdot g'(x)\,dx = f\big(g(x)\big) + c$$

Bu kalıpta $f$'nin kuralı verilmeyebilir; sonuç $f(g(x)) + c$ olarak kalır ve $f$'nin verilen değerleriyle hesaplanır.

### Koşullu soru

**Örnek.** $F(x) = \int x\,(x^2 - 4)^3\,dx$ ve $F(2) = 1$ ise $F(0)$ kaçtır?

$u = x^2 - 4$, $x\,dx = \frac{du}{2}$: $F(x) = \frac{(x^2 - 4)^4}{8} + c$. $F(2) = 0 + c = 1$. $F(0) = \frac{(-4)^4}{8} + 1 = \frac{256}{8} + 1 = 33$.

## ÖSYM tuzakları

> **$du$'daki katsayıyı unutmak:** $\int x(x^2 + 1)^3\,dx$'te $du = 2x\,dx$; sonuç $\frac{(x^2 + 1)^4}{8} + c$ olur, $\frac{(x^2 + 1)^4}{4} + c$ değil.

> **İçteki katsayıya bölmemek:** $\int (4x + 1)^3\,dx = \frac{(4x + 1)^4}{16} + c$. Yalnızca $4$'e bölen, içteki $4$'ü atlamıştır.

> **İntegralde $x$ bırakmak:** $u$'ya geçtikten sonra integralde $x$ kalıyorsa ya yanlış $u$ seçilmiştir ya da eksik olan bir değişkendir; değişken eksikse yöntem çalışmaz, ifadeyi aç.

> **$u$'yu geri yazmamak:** Sonuç $\frac{u^4}{4} + c$ değil, $x$ cinsinden $\frac{(x^2 + 1)^4}{4} + c$ olmalı.

> **Farklı görünen doğru cevaplar:** Açarak bulunan sonuç ile yöntemle bulunan sonuç bir sabit kadar farklı olabilir; ikisi de doğrudur.

## Kendini dene

### Soru 1
Aşağıdaki integrallerden hangisi $u = x^2 + 1$ dönüşümüyle, parantez açılmadan **hesaplanamaz**?

A) $\int x\,(x^2 + 1)^3\,dx$
B) $\int 4x\,(x^2 + 1)^5\,dx$
C) $\int (x^2 + 1)^3\,dx$
D) $\int \frac{x}{\sqrt{x^2 + 1}}\,dx$
E) $\int 3x\,(x^2 + 1)^2\,dx$

**Cevap:** C
**Çözüm:** $du = 2x\,dx$ olduğundan dışarıda $x$'in sabit katı bulunmalıdır. A, B, D ve E'de $x$ var; eksik olan yalnızca sabittir ve ayarlanır. C'de dışarıda hiç $x$ yoktur: eksik olan bir değişkendir, bu yüzden parantez açılır.

### Soru 2
$\int x^3\,(x^4 + 4)^5\,dx$ integralinde $u = x^4 + 4$ dönüşümü yapılırsa integral aşağıdakilerden hangisine dönüşür?

A) $\int u^5\,du$
B) $4\int u^5\,du$
C) $\int x^3\,u^5\,du$
D) $\frac{1}{4}\int u^6\,du$
E) $\frac{1}{4}\int u^5\,du$

**Cevap:** E
**Çözüm:** $du = 4x^3\,dx$, yani $x^3\,dx = \frac{du}{4}$. İntegral $\int u^5 \cdot \frac{du}{4} = \frac{1}{4}\int u^5\,du$ olur. A katsayıyı unutmuş, B ters yönde ayarlamış, C integralde $x$ bırakmış, D üssü dönüşümde değiştirmiştir.

### Soru 3
$F(x) = \int \frac{x}{\sqrt{x^2 + 16}}\,dx$ ve $F(0) = 1$ olduğuna göre $F(3)$ kaçtır?

A) $1$
B) $2$
C) $3$
D) $4$
E) $5$

**Cevap:** B
**Çözüm:** $u = x^2 + 16$, $x\,dx = \frac{du}{2}$: $F(x) = \sqrt{x^2 + 16} + c$. $F(0) = 4 + c = 1$, $c = -3$. $F(3) = 5 - 3 = 2$. $c$'yi unutan $5$ bulur.

## Özet kartı

- Diferansiyel: $d\big(f(x)\big) = f'(x)\,dx$.
- İçteki ifadenin türevi dışarıda çarpan olarak duruyorsa $u =$ içteki ifade de.
- $\int \big(f(x)\big)^n f'(x)\,dx = \frac{\big(f(x)\big)^{n+1}}{n+1} + c$ ($n \neq -1$).
- $\int (ax + b)^n\,dx = \frac{(ax + b)^{n+1}}{a(n+1)} + c$: içteki katsayıya da böl.
- $\int f'\big(g(x)\big)\,g'(x)\,dx = f\big(g(x)\big) + c$; yöntem zincir kuralının tersidir.
- Sabit katsayı eksikse ayarla; eksik olan değişkense ifadeyi aç.

## Sonraki adım

Alıştırmaya geç (aşağıdaki düğme). Sonraki ders **Riemann Toplamı**: bir eğrinin altındaki alanı ince dikdörtgenlerle yaklaşık hesaplayacak ve integral işaretinin neden "uzatılmış S" (toplam) olduğunu göreceksin.
