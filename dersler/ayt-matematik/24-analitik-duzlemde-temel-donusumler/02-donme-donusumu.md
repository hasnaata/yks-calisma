---
baslik: Dönme Dönüşümü
ders: ayt-matematik
sure: 20 dk
kaynak: MEBİ Konu Özeti 6155709c23
guncelleme: 2026-12-12
---
# Dönme Dönüşümü

<div class="giris" dir="rtl" lang="ar">

**الدرس ده عن إيه؟** عن الدوران (dönme dönüşümü): إزاي تلفّ نقطة حوالين نقطة الأصل (orijin) بزاوية معيّنة وتعرف مكانها الجديد.

- هتعرف تكتب إحداثيات أي نقطة باستخدام بعدها عن الأصل والزاوية اللي بتعملها مع محور x.
- هتتعلم قاعدة الدوران بأي زاوية، والقواعد السريعة لزوايا 90° و180° و270°.
- هتعرف إن الدوران بيحافظ على المسافات، وإزاي تلفّ نقطة حوالين مركز تاني غير الأصل.

**ليه مهم؟** أسئلة التحويلات في AYT بتسأل كتير «النقطة دي لو لفّت 90° هتروح فين؟»، والقواعد دي بتحلّها في ثواني.

خليك فاكر الدرس اللي فات عن الإزاحة (öteleme)، هنحتاجه في آخر جزء.

</div>

**Bu dersin sonunda:** bir noktanın orijin etrafında verilen bir açı kadar döndürülmesiyle oluşan görüntüsünü, $90^\circ$, $180^\circ$ ve $270^\circ$ için kısa kurallarla, diğer açılar için dönme formülüyle bulabileceksin.

> **AYT'de yeri:** Dönüşüm sorularında "$A$ noktasının orijin etrafında pozitif yönde $90^\circ$ döndürülmesiyle elde edilen nokta hangisidir?", "görüntüsü verilen noktanın kendisi nedir?", "şekil döndürülünce hangi köşe nereye gider?" kalıpları gelir. Dönme merkezi orijin dışında bir nokta olan sorularda öteleme ile birlikte kullanılır.

## Önce hatırla

<details><summary>Öteleme dönüşümünden: $A(-2, 5)$ noktası x ekseni boyunca pozitif yönde $4$ birim, sonra y ekseni boyunca negatif yönde $7$ birim ötelenirse hangi nokta elde edilir?</summary>
Sağa $4$ birim: $x$'e $4$ eklenir, $(2, 5)$. Aşağı $7$ birim: $y$'den $7$ çıkarılır, $(2, -2)$. Öteleme her noktayı aynı yönde, aynı miktar kaydırır.
</details>

<details><summary>Toplam formüllerinden: $\cos(\theta + \alpha)$ ve $\sin(\theta + \alpha)$ nasıl açılır?</summary>
$\cos(\theta + \alpha) = \cos\theta\cos\alpha - \sin\theta\sin\alpha$ ve $\sin(\theta + \alpha) = \sin\theta\cos\alpha + \cos\theta\sin\alpha$. Bu derste dönme formülünü bu iki açılımdan çıkaracağız.
</details>

## Bir noktayı uzaklık ve açıyla yazmak

**Örnek.** $P(2\sqrt{3}, 2)$ noktasının orijine uzaklığı ve $[OP]$'nin x ekseniyle pozitif yönde yaptığı açı nedir?

Uzaklık: $r = |OP| = \sqrt{(2\sqrt{3})^2 + 2^2} = \sqrt{12 + 4} = 4$.

Açı: $\cos\theta = \frac{2\sqrt{3}}{4} = \frac{\sqrt{3}}{2}$ ve $\sin\theta = \frac{2}{4} = \frac{1}{2}$, yani $\theta = 30^\circ$.

![Koordinat düzleminde O'dan P(x, y) noktasına r uzunluğunda mavi doğru parçası. x ekseniyle arasındaki açı θ kırmızı yayla işaretli. P'den x eksenine inen sarı kesikli dikme y = r·sin θ, alttaki yatay uzunluk x = r·cos θ olarak yazılmış.](gorsel/ayt-matematik/24-02-kutupsal.svg "O, P ve P'nin x eksenindeki izdüşümü bir dik üçgen kurar. Hipotenüs r, açı θ olunca dik kenarlar r·cos θ ve r·sin θ olur.")

**Kural.** $P(x, y)$ noktası için $|OP| = r$ ve $[OP]$'nin x ekseniyle pozitif yönde yaptığı açı $\theta$ ise

$$x = r\cos\theta, \qquad y = r\sin\theta$$

olur. Örnekte $4\cos 30^\circ = 2\sqrt{3}$ ve $4\sin 30^\circ = 2$; noktayı geri bulduk.

## Dönme formülü

**Örnek.** $P(2\sqrt{3}, 2)$ noktası orijin etrafında pozitif yönde (saat yönünün tersine) $60^\circ$ döndürülüyor. Görüntüsü $P'$ nedir?

Dönmede noktanın orijine uzaklığı değişmez, yalnızca açısı büyür. $P$ için $r = 4$, $\theta = 30^\circ$ bulmuştuk. $P'$ için $r = 4$, açı $30^\circ + 60^\circ = 90^\circ$:

$$P' = (4\cos 90^\circ,\ 4\sin 90^\circ) = (0, 4)$$

![Koordinat düzleminde O'dan P(2√3, 2) noktasına mavi doğru parçası, x ekseniyle 30° açı yapıyor. P, kesikli yay boyunca saat yönünün tersine dönüp y ekseni üzerindeki P'(0, 4) noktasına geliyor. İki doğru parçası arasındaki açı 60° olarak yeşil yayla işaretli.](gorsel/ayt-matematik/24-02-donme.svg "P, O merkezli 4 yarıçaplı çember üzerinde kayar. OP ile OP' arasındaki açı dönme açısıdır: 60°.")

Açı her zaman bu kadar güzel çıkmaz. Bu yüzden görüntüyü doğrudan $x$ ve $y$ ile yazan bir formül çıkaralım. $P'(x', y')$ için açı $\theta + \alpha$ olduğundan toplam formülleriyle:

$$x' = r\cos(\theta + \alpha) = \underbrace{r\cos\theta}_{x}\cos\alpha - \underbrace{r\sin\theta}_{y}\sin\alpha = x\cos\alpha - y\sin\alpha$$

$$y' = r\sin(\theta + \alpha) = \underbrace{r\sin\theta}_{y}\cos\alpha + \underbrace{r\cos\theta}_{x}\sin\alpha = x\sin\alpha + y\cos\alpha$$

Kontrol: $x' = 2\sqrt{3}\cdot\frac{1}{2} - 2\cdot\frac{\sqrt{3}}{2} = 0$ ve $y' = 2\sqrt{3}\cdot\frac{\sqrt{3}}{2} + 2\cdot\frac{1}{2} = 3 + 1 = 4$. Aynı sonuç.

**Kural.** $P(x, y)$ noktasının orijin etrafında pozitif yönde $\alpha$ kadar döndürülmesiyle oluşan nokta

$$R_\alpha(x, y) = (x\cos\alpha - y\sin\alpha,\ \ x\sin\alpha + y\cos\alpha)$$

olur. $\alpha$'ya **dönme açısı**, bu dönüşüme **$\alpha$ kadar dönme dönüşümü** denir ve $R_\alpha$ ile gösterilir. Negatif yönde (saat yönünde) $\alpha$ kadar dönme, $R_{-\alpha}$ demektir.

## $90^\circ$, $180^\circ$, $270^\circ$, $360^\circ$ için kısa kurallar

**Örnek.** $A(3, 1)$ noktasını orijin etrafında pozitif yönde $90^\circ$ döndür.

Formülde $\cos 90^\circ = 0$, $\sin 90^\circ = 1$: $R_{90^\circ}(3, 1) = (3\cdot 0 - 1\cdot 1,\ 3\cdot 1 + 1\cdot 0) = (-1, 3)$.

Aynı yolla $180^\circ$ ($\cos = -1$, $\sin = 0$) ve $270^\circ$ ($\cos = 0$, $\sin = -1$) için:

![Koordinat düzleminde A(3, 1) noktası ve orijin etrafında döndürülmüş üç görüntüsü: 90° ile (−1, 3), 180° ile (−3, −1), 270° ile (1, −3). Her nokta orijine kesikli çizgiyle bağlı; A ile 90° görüntüsü arasında dik açı işaretli.](gorsel/ayt-matematik/24-02-ozel-acilar.svg "Her 90° dönüşte nokta bir sonraki bölgeye geçer; dört nokta da orijinden aynı uzaklıktadır.")

| Dönme | Kural | $A(3, 1)$ için |
|---|---|---|
| $R_{90^\circ}$ | $(x, y) \to (-y, x)$ | $(-1, 3)$ |
| $R_{180^\circ}$ | $(x, y) \to (-x, -y)$ | $(-3, -1)$ |
| $R_{270^\circ}$ | $(x, y) \to (y, -x)$ | $(1, -3)$ |
| $R_{360^\circ}$ | $(x, y) \to (x, y)$ | $(3, 1)$ |

**Kural.**

- $90^\circ$ ve $270^\circ$'de koordinatların **yeri değişir**, biri işaret değiştirir. $90^\circ$'de yeni $x$ eksi işaretlidir ($-y$), $270^\circ$'de yeni $y$ eksi işaretlidir ($-x$).
- $180^\circ$'de yer değişmez, iki işaret de değişir.
- Negatif yönde $90^\circ$, pozitif yönde $270^\circ$ ile aynıdır: $R_{-90^\circ} = R_{270^\circ}$. Genel olarak açıya $360^\circ$'nin katlarını eklemek görüntüyü değiştirmez.

## Dönmenin özellikleri

- Dönme, noktanın merkeze uzaklığını korur: $|OP'| = |OP|$.
- Bir şekil döndürülünce her köşesi aynı açıyla döner; kenar uzunlukları, açılar ve alan değişmez. Şeklin görüntüsünü bulmak için köşelerin görüntülerini bulman yeter.
- Dönme, düzlemde yalnızca **bir** noktayı yerinde bırakır (açı $360^\circ$'nin katı değilse). Bu noktaya **dönme merkezi** denir. Buraya kadar merkez hep orijindi.

## Orijin dışındaki bir nokta etrafında dönme

**Örnek.** $A(4, 3)$ noktası $B(1, 2)$ noktası etrafında pozitif yönde $90^\circ$ döndürülüyor. Görüntü $A'$ nedir?

Kurallarımız merkez orijinken geçerli. O halde merkezi geçici olarak orijine taşırız:

1. Her şeyi $B$ kadar geri ötele: $A - B = (4 - 1,\ 3 - 2) = (3, 1)$.
2. Orijin etrafında $90^\circ$ döndür: $(3, 1) \to (-1, 3)$.
3. Geri ötele, $B$'yi ekle: $(-1 + 1,\ 3 + 2) = (0, 5)$.

$A'(0, 5)$. Kontrol: $|BA| = \sqrt{3^2 + 1^2} = \sqrt{10}$ ve $|BA'| = \sqrt{(-1)^2 + 3^2} = \sqrt{10}$; uzaklık korunmuş.

![Akış şeması: merkez B, nokta A; birinci adım A eksi B öteleme; ikinci adım orijinde α kadar döndürme; üçüncü adım B'yi ekleyerek geri öteleme; sonuç görüntü A'.](gorsel/ayt-matematik/24-02-baska-merkez.svg "Ötele, döndür, geri ötele. Üçüncü adımı unutan, yanlış noktada kalır.")

**Kural.** Merkez $B(a, b)$ ise önce noktadan $(a, b)$ çıkar, orijin etrafında döndür, sonra $(a, b)$ ekle.

## ÖSYM tuzakları

> **$90^\circ$ ile $270^\circ$'yi karıştırmak:** $R_{90^\circ}(x, y) = (-y, x)$, $R_{270^\circ}(x, y) = (y, -x)$. Emin değilsen formülde $\cos$ ve $\sin$ değerlerini yerine koy ya da noktayı kabaca çiz: $90^\circ$ pozitif dönüşte birinci bölgedeki nokta ikinci bölgeye geçer.

> **Yönü gözden kaçırmak:** "Pozitif yön" saat yönünün tersidir. "Negatif yönde $90^\circ$" ya da "saat yönünde $90^\circ$" denirse $R_{270^\circ}$ kuralını kullan.

> **Görüntüden noktaya geri dönerken aynı kuralı uygulamak:** $R_{90^\circ}(A) = A'$ veriliyse $A$'yı bulmak için $A'$'yı $90^\circ$ değil, ters yönde $90^\circ$ (yani $270^\circ$) döndürürsün.

> **Merkez orijin değilken geri ötelemeyi unutmak:** Merkez $B$ ise döndürdükten sonra $B$'yi geri eklemezsen bulduğun nokta $A' - B$ olur.

## Kendini dene

### Soru 1
$P(-3, 5)$ noktasının orijin etrafında pozitif yönde $270^\circ$ döndürülmesiyle elde edilen nokta aşağıdakilerden hangisidir?

A) $(-5, -3)$
B) $(-3, -5)$
C) $(3, -5)$
D) $(5, -3)$
E) $(5, 3)$

**Cevap:** E
**Çözüm:** $R_{270^\circ}(x, y) = (y, -x)$: $(5, -(-3)) = (5, 3)$. $(-5, -3)$, $90^\circ$ kuralıyla; $(3, -5)$, $180^\circ$ kuralıyla bulunur. $(5, -3)$ ise işareti yanlış koordinata vermektir.

### Soru 2
$P(1, \sqrt{3})$ noktası orijin etrafında pozitif yönde $150^\circ$ döndürülüyor. Elde edilen nokta aşağıdakilerden hangisidir?

A) $(-\sqrt{3}, -1)$
B) $(-\sqrt{3}, 1)$
C) $(-1, -\sqrt{3})$
D) $(-1, \sqrt{3})$
E) $(1, -\sqrt{3})$

**Cevap:** A
**Çözüm:** $r = \sqrt{1 + 3} = 2$ ve $\cos\theta = \frac{1}{2}$, $\sin\theta = \frac{\sqrt{3}}{2}$, yani $\theta = 60^\circ$. Yeni açı $60^\circ + 150^\circ = 210^\circ$: $(2\cos 210^\circ,\ 2\sin 210^\circ) = (-\sqrt{3}, -1)$. $(-\sqrt{3}, 1)$, açıyı $150^\circ$ alıp $\theta$'yı eklemeyi unutmaktır.

### Soru 3
$A(a, b)$ noktasının orijin etrafında pozitif yönde $90^\circ$ döndürülmesiyle $A'(-4, 7)$ noktası elde ediliyor. Buna göre $a + b$ toplamı kaçtır?

A) $-11$
B) $-3$
C) $3$
D) $11$
E) $13$

**Cevap:** D
**Çözüm:** $R_{90^\circ}(a, b) = (-b, a) = (-4, 7)$ ise $b = 4$, $a = 7$; $a + b = 11$. Kontrol: $R_{90^\circ}(7, 4) = (-4, 7)$. $A'$'yı bir kez daha $90^\circ$ döndüren $(-7, -4)$ bulur ve $-11$ der.

## Özet kartı

- $|OP| = r$, açı $\theta$ ise $x = r\cos\theta$, $y = r\sin\theta$.
- $R_\alpha(x, y) = (x\cos\alpha - y\sin\alpha,\ x\sin\alpha + y\cos\alpha)$; pozitif yön saat yönünün tersidir.
- $R_{90^\circ}$: $(-y, x)$; $R_{180^\circ}$: $(-x, -y)$; $R_{270^\circ}$: $(y, -x)$; $R_{360^\circ}$: $(x, y)$.
- Negatif yönde $\alpha$ $=$ pozitif yönde $360^\circ - \alpha$.
- Dönme uzaklığı, açıyı ve alanı korur; yerinde kalan tek nokta dönme merkezidir.
- Merkez $B$ ise: $B$'yi çıkar, döndür, $B$'yi ekle.

## Sonraki adım

Alıştırmaya geç (aşağıdaki düğme). Sonraki ders **Simetri Dönüşümü**: $R_{180^\circ}(x, y) = (-x, -y)$ kuralını orada "orijine göre simetri" olarak yeniden göreceksin; eksenlere ve $y = x$ doğrusuna göre simetri de benzer kısa kurallarla gelir.
