---
baslik: Belirsiz İntegral ve İntegral Alma Kuralları
ders: ayt-matematik
sure: 25 dk
kaynak: MEBİ Konu Özeti 94650e50fa
guncelleme: 2026-12-12
---
# Belirsiz İntegral ve İntegral Alma Kuralları

<div class="giris" dir="rtl" lang="ar">

**الدرس ده عن إيه؟** عن التكامل (integral): العملية العكسية للمشتقة (türev). يعني بدل ما نشتق الدالة، بندوّر على الدالة اللي مشتقتها معروفة.

- هتعرف يعني إيه المشتقة العكسية (ters türev)، وليه دايمًا بنزوّد ثابت التكامل (integral sabiti) c.
- هتتعلم قاعدة الأس (kuvvet kuralı): تزوّد الأس واحد وتقسم على الأس الجديد، وكمان قاعدة المعامل الثابت (sabit çarpan kuralı) وقاعدة الجمع والطرح (toplam–fark kuralı).
- هتلاقي قيمة c لما يدّوك نقطة على المنحنى أو قيمة معروفة للدالة.

**ليه مهم؟** التكامل بييجي في AYT كل سنة، وكل دروس التكامل الجاية مبنية على القواعد دي.

القواعد قليلة وسهلة، والتمرين هو اللي هيثبّتها. يلا بينا.

</div>

**Bu dersin sonunda:** bir polinomun ve $x^n$ biçimindeki terimlerin belirsiz integralini alabilecek, türevi verilen bir fonksiyonu bir koşul yardımıyla integral sabitiyle birlikte bulabileceksin.

> **AYT'de yeri:** Her yıl integral sorusu gelir. Bu dersten doğrudan gelen kalıplar: "$\int (5x^4 - 2x + 3)\,dx$ ifadesi aşağıdakilerden hangisidir?", "$f'(x)$ ve $f(1)$ verildiğine göre $f(2)$ kaçtır?", "eğrinin her noktasındaki teğetinin eğimi verildi, eğri şu noktadan geçiyor; eğrinin denklemi nedir?" ve "$\int f(x)\,dx$ verildi, $f(2)$ kaçtır?".

## Önce hatırla

<details><summary>Maksimum ve minimum problemlerinden: $f(x) = x^2 - 4x + 7$ fonksiyonunun alabileceği en küçük değer kaçtır?</summary>
$f'(x) = 2x - 4 = 0$ ise $x = 2$. Parabolün kolları yukarı baktığı için burada en küçük değer vardır: $f(2) = 4 - 8 + 7 = 3$. Bu derste ters yönde gideceğiz: $2x - 4$ verilip $f(x)$ istenecek.
</details>

<details><summary>Maksimum ve minimum problemlerinden: Toplamları $12$ olan iki pozitif gerçek sayının çarpımı en çok kaçtır?</summary>
Sayılar $x$ ve $12 - x$ olsun: $P(x) = x(12 - x) = 12x - x^2$. $P'(x) = 12 - 2x = 0$ ise $x = 6$. En büyük çarpım $6 \cdot 6 = 36$.
</details>

## Ters türev fikri

**Örnek.** Türevi $2x$ olan bir fonksiyon bul.

$(x^2)' = 2x$ olduğunu biliyorsun. Ama $(x^2 + 3)' = 2x$, $(x^2 - 5)' = 2x$ da doğrudur: sabit sayının türevi $0$ olduğundan sona eklenen hiçbir sabit türevi değiştirmez. Yani türevi $2x$ olan **tek** bir fonksiyon değil, $x^2 + c$ biçiminde sonsuz tane fonksiyon vardır.

![İki kutulu şema. Üstte F(x) = x² + c, c: integral sabiti. Aşağı doğru türev al oku f(x) = 2x kutusuna gidiyor. Kesikli integral al oku f(x) = 2x kutusundan yukarıya, F(x) kutusuna dönüyor.](gorsel/ayt-matematik/20-01-ters-islem.svg "İntegral, türevin ters işlemidir. Türev alırken sabit kaybolur; geri dönerken onu c ile geri koyarız.")

**Kural.** $F'(x) = f(x)$ ise $F(x)$'e $f(x)$'in **ters türevi** ya da **belirsiz integrali** denir ve

$$\int f(x)\,dx = F(x) + c$$

yazılır. Ters türevi bulma işlemine **integral alma** denir.

| Parça | Adı |
|---|---|
| $\int$ | integral işareti |
| $f(x)$ | integrali alınan fonksiyon |
| $dx$ | değişkenin $x$ olduğunu gösterir |
| $c$ | **integral sabiti** (her gerçek sayı olabilir) |

"Belirsiz" denmesinin sebebi $c$'dir: sonuç tek bir fonksiyon değil, birbirinden yalnızca sabit kadar farklı bir fonksiyon ailesidir.

Sonucu her zaman **türev alarak kontrol** edebilirsin: bulduğun ifadenin türevi, integrali alınan fonksiyona eşit olmalı.

## Türev ile integral birbirini götürür

**Örnek.** $\frac{d}{dx}\left[\int (x^3 - 2x)\,dx\right]$ ifadesi nedir?

İntegral $\frac{x^4}{4} - x^2 + c$ olur; bunun türevi $x^3 - 2x$. Yani önce integral, sonra türev alınca fonksiyonun kendisine geri dönülür. İntegrali hesaplamaya gerek yoktu.

**Kural.**

$$\frac{d}{dx}\left[\int f(x)\,dx\right] = f(x) \qquad\qquad \int f'(x)\,dx = f(x) + c$$

İkinci eşitlikte önce türev, sonra integral alındığı için sabit geri gelir: $c$ yazmayı unutma.

**Örnek 2.** $\int f(x)\,dx = x^3 + 2x^2 - x + c$ ise $f(2)$ kaçtır?

$f(x)$, sağ tarafın türevidir: $f(x) = 3x^2 + 4x - 1$. $f(2) = 12 + 8 - 1 = 19$.

> **Tuzak:** Burada $f(2)$ yerine sağ taraftaki ifadeye $x = 2$ yazmak ($8 + 8 - 2 = 14$). Sağ taraf $f$'nin değil, $f$'nin integralinin ifadesidir.

## Kuvvet kuralı: $\int x^n\,dx$

**Örnek.** $\int x^4\,dx$ nedir?

Türevi $x^4$ olan fonksiyonu arıyoruz. $(x^5)' = 5x^4$; fazladan gelen $5$'i yok etmek için $5$'e böl: $\left(\frac{x^5}{5}\right)' = x^4$. Öyleyse $\int x^4\,dx = \frac{x^5}{5} + c$.

**Kural.** $n \in \mathbb{Q}$ ve $n \neq -1$ olmak üzere

$$\int x^n\,dx = \frac{x^{n+1}}{n+1} + c$$

Kısaca: **üssü bir artır, yeni üsse böl.** $n = -1$ olursa payda $0$ olur; bu kural o durumda kullanılamaz.

Kök ve kesirli ifadeleri önce **üslü biçime** çevir, sonra kuralı uygula:

| Fonksiyon | Üslü biçim | İntegral |
|---|---|---|
| $1$ | $x^0$ | $x + c$ |
| $x$ | $x^1$ | $\frac{x^2}{2} + c$ |
| $\sqrt{x}$ | $x^{1/2}$ | $\frac{x^{3/2}}{3/2} + c = \frac{2}{3}x\sqrt{x} + c$ |
| $\frac{1}{x^2}$ | $x^{-2}$ | $\frac{x^{-1}}{-1} + c = -\frac{1}{x} + c$ |
| $\frac{1}{x^3}$ | $x^{-3}$ | $\frac{x^{-2}}{-2} + c = -\frac{1}{2x^2} + c$ |

Kontrol (son satır): $\left(-\frac{1}{2}x^{-2}\right)' = -\frac{1}{2} \cdot (-2)x^{-3} = x^{-3}$. Doğru.

> **Tuzak:** Negatif üste "bir artırmak" sayıyı küçültmez, büyütür: $-3 + 1 = -2$ olur, $-4$ değil. Üssü artırmak yerine azaltan, türev kuralını uygulamış olur.

## Sabit çarpan ve toplam–fark kuralı

**Örnek.** $\int (6x^2 - 4x + 5)\,dx$ nedir?

Her terimin integralini ayrı al, katsayıları dışarıda tut:

$$6 \cdot \frac{x^3}{3} - 4 \cdot \frac{x^2}{2} + 5x + c = 2x^3 - 2x^2 + 5x + c$$

Kontrol: $(2x^3 - 2x^2 + 5x)' = 6x^2 - 4x + 5$. Doğru. Her terimden ayrı $c$ gelir ama hepsinin toplamı yine bir sabittir; sona **tek** $c$ yazılır.

**Kural.** $a \in \mathbb{R}$ ve $f$, $g$ sürekli fonksiyonlar olmak üzere

$$\int a\,f(x)\,dx = a\int f(x)\,dx$$

$$\int \big[f(x) \pm g(x)\big]\,dx = \int f(x)\,dx \pm \int g(x)\,dx$$

Bu kuralların ikisi de türevle doğrulanır: iki tarafın türevi de aynı fonksiyonu verir. Örneğin $a$ sabitken $\frac{d}{dx}\left[a\int f(x)\,dx\right] = a\,f(x)$ olur.

### Çarpım ve bölüm için kural yok: önce sadeleştir

**Örnek.** $\int (x - 2)(x + 4)\,dx$ nedir?

Çarpımı açarak polinoma çevir: $(x - 2)(x + 4) = x^2 + 2x - 8$.

$$\int (x^2 + 2x - 8)\,dx = \frac{x^3}{3} + x^2 - 8x + c$$

**Örnek 2.** $\int \frac{x^3 + 4}{x^2}\,dx$ nedir?

Payı paydaya terim terim böl: $\frac{x^3}{x^2} + \frac{4}{x^2} = x + 4x^{-2}$.

$$\int (x + 4x^{-2})\,dx = \frac{x^2}{2} + 4 \cdot \frac{x^{-1}}{-1} + c = \frac{x^2}{2} - \frac{4}{x} + c$$

> **Tuzak:** Çarpımın integralini integrallerin çarpımı sanmak. $\int (x - 2)(x + 4)\,dx \neq \int (x - 2)\,dx \cdot \int (x + 4)\,dx$. Türevde çarpım kuralı olduğu gibi integralde böyle basit bir kural yoktur; önce aç ya da sadeleştir.

## Koşul verilince integral sabitini bulmak

Bir noktanın değeri verilirse ailenin içinden **tek bir** fonksiyon seçilir.

**Örnek.** $y = f(x)$ eğrisinin her $(x, y)$ noktasındaki teğetinin eğimi $2x - 4$'tür ve eğri $(1, 2)$ noktasından geçer. $f(x)$ nedir?

Teğetin eğimi türevdir: $f'(x) = 2x - 4$. İntegral alırsan $f(x) = x^2 - 4x + c$. Eğri $(1, 2)$'den geçtiğine göre $f(1) = 2$:

$$1 - 4 + c = 2 \quad\Rightarrow\quad c = 5 \quad\Rightarrow\quad f(x) = x^2 - 4x + 5$$

![Koordinat düzleminde dört parabol, hepsi aynı biçimde ve birbirinin dikey ötelenmişi; yanlarında c = 1, c = 3, c = 5, c = 7 yazıyor. c = 5 olan parabol mavi ve kalın, üzerinde (1, 2) noktası işaretli. Her parabolün x = 3 noktasındaki teğeti sarı kesikli çizgiyle çizilmiş; dört teğet birbirine paralel.](gorsel/ayt-matematik/20-01-egri-ailesi.svg "Türevi 2x − 4 olan bütün eğriler aynı biçimdedir, yalnızca yukarı aşağı kaymıştır. Aynı x'te eğimleri eşittir. Verilen nokta, aileden tek eğriyi seçer.")

**Kural.** Koşullu soruda sıra şöyledir:

1. İntegrali al, sona $c$ ekle.
2. Verilen koşulu ($f(a) = b$ ya da eğrinin geçtiği nokta) yerine yaz, $c$'yi bul.
3. İstenen değeri bu fonksiyonla hesapla.

**Örnek 2.** $f'(x) = 3x^2 + 4x - 2$ ve $f(1) = 6$ ise $f(2)$ kaçtır?

$f(x) = x^3 + 2x^2 - 2x + c$. $f(1) = 1 + 2 - 2 + c = 1 + c = 6$, yani $c = 5$. $f(2) = 8 + 8 - 4 + 5 = 17$.

### İkinci türev verilirse: iki kez integral

**Örnek.** $f''(x) = 6x$, $f'(0) = -3$ ve $f(0) = 1$ ise $f(x)$ nedir?

![Beş kutulu dikey akış: f''(x) verildi; integral al, f'(x) = … + c₁; f'(a) koşuluyla c₁ bul; yine integral al, f(x) = … + c₂; f(b) koşuluyla c₂ bul.](gorsel/ayt-matematik/20-01-iki-kez.svg "Her integralden yeni bir sabit gelir. İkinci integrale geçmeden önce ilk sabiti bul.")

- $f'(x) = \int 6x\,dx = 3x^2 + c_1$. $f'(0) = c_1 = -3$, yani $f'(x) = 3x^2 - 3$.
- $f(x) = \int (3x^2 - 3)\,dx = x^3 - 3x + c_2$. $f(0) = c_2 = 1$.
- Sonuç: $f(x) = x^3 - 3x + 1$. Kontrol: $f'(x) = 3x^2 - 3$, $f''(x) = 6x$.

### Değişim hızından miktara

Türev bir büyüklüğün **anlık değişim hızıdır**; integral alınca hızdan büyüklüğün kendisine dönülür.

**Örnek.** Bir fidanın boyu $t$. haftada $h(t)$ cm'dir ve boyunun uzama hızı $h'(t) = \frac{3}{4}t^2 + 1$ cm/hafta ile veriliyor. Fidan dikildiğinde boyu $h(0) = 10$ cm ise $h(4)$ kaçtır?

$h(t) = \frac{t^3}{4} + t + c$; $h(0) = c = 10$. $h(4) = 16 + 4 + 10 = 30$ cm.

## ÖSYM tuzakları

> **$c$'yi unutmak:** Belirsiz integralin sonucu her zaman $+\,c$ ile yazılır. Seçeneklerde $c$'si olmayan ifade varsa genellikle çeldiricidir; koşullu sorularda $c$'yi atlayan yanlış sayıyı bulur.

> **Türev ile integrali karıştırmak:** $\int x^3\,dx = \frac{x^4}{4} + c$; $3x^2$ türevdir. Üs integralde **artar**, türevde **azalır**.

> **Katsayıyı yeni üsse bölmeyi unutmak:** $\int 6x^2\,dx = 2x^3 + c$, $6x^3 + c$ değil.

> **Çarpımı ayrı ayrı integrallemek:** $\int f(x) \cdot g(x)\,dx$ için önce çarpımı aç ya da kesri terimlere ayır.

> **$f$ ile integralini karıştırmak:** $\int f(x)\,dx = F(x) + c$ verildiyse $f(a)$ için $F'(a)$ hesaplanır, $F(a)$ değil.

## Kendini dene

### Soru 1
$\int (4x^3 - 6x + 2)\,dx$ ifadesi aşağıdakilerden hangisidir?

A) $12x^2 - 6 + c$
B) $x^4 - 3x^2 + 2x + c$
C) $x^4 - 6x^2 + 2x + c$
D) $4x^4 - 6x^2 + 2x + c$
E) $x^4 - 3x^2 + c$

**Cevap:** B
**Çözüm:** Terim terim: $4 \cdot \frac{x^4}{4} - 6 \cdot \frac{x^2}{2} + 2x + c = x^4 - 3x^2 + 2x + c$. A türevdir; C ve D katsayıyı yeni üsse bölmeyi unutur; E sabit terim $2$'nin integralini ($2x$) atlar.

### Soru 2
$F$ ve $G$, aynı $f$ fonksiyonunun iki ters türevidir. $F(0) = 2$, $G(0) = 5$ ve $F(3) = 10$ olduğuna göre $G(3)$ kaçtır?

A) $7$
B) $10$
C) $13$
D) $15$
E) $17$

**Cevap:** C
**Çözüm:** Aynı fonksiyonun iki ters türevi yalnızca bir sabit kadar farklıdır: $G(x) = F(x) + k$. $x = 0$ için $5 = 2 + k$, yani $k = 3$; $G(3) = 10 + 3 = 13$. Farkı ters yönde alan $7$, iki ters türevi eşit sanan $10$, $G(0)$'ı doğrudan ekleyen $15$ bulur.

### Soru 3
$\frac{d}{dx}\left[\int (x^2 + 3x)\,dx\right]$ ifadesinin $x = 2$ için değeri kaçtır?

A) $5$
B) $7$
C) $8$
D) $10$
E) $14$

**Cevap:** D
**Çözüm:** Önce integral sonra türev alınınca fonksiyonun kendisi kalır: $x^2 + 3x$. $x = 2$ için $4 + 6 = 10$. $7$, integrali alınan fonksiyonun türevini ($2x + 3$) hesaplayanın cevabıdır.

## Özet kartı

- $F'(x) = f(x)$ ise $\int f(x)\,dx = F(x) + c$; $c$ integral sabitidir.
- Kuvvet kuralı ($n \neq -1$): $\int x^n\,dx = \frac{x^{n+1}}{n+1} + c$. Kök ve kesri önce üslü yaz.
- $\int a\,f(x)\,dx = a\int f(x)\,dx$; toplam ve farkta terim terim integral al.
- Çarpım ve bölümde kural yok: önce aç, sadeleştir.
- $\frac{d}{dx}\int f(x)\,dx = f(x)$ ve $\int f'(x)\,dx = f(x) + c$.
- Koşul verilirse: integral al, koşulu yaz, $c$'yi bul; $f''$ verilirse bunu iki kez yap.

## Sonraki adım

Alıştırmaya geç (aşağıdaki düğme). Sonraki ders **Değişken Değiştirme Yöntemi**: $\int 2x(x^2 + 1)^3\,dx$ gibi, açması uzun süren integralleri yeni bir değişkenle bu dersteki kuvvet kuralına indirmeyi öğreneceksin.
