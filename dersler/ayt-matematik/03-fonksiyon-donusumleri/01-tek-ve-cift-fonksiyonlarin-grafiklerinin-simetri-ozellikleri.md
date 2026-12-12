---
baslik: Tek ve Çift Fonksiyonların Grafiklerinin Simetri Özellikleri
ders: ayt-matematik
sure: 25 dk
kaynak: MEBİ Konu Özeti 66ecf7e615
guncelleme: 2026-12-12
---
# Tek ve Çift Fonksiyonların Grafiklerinin Simetri Özellikleri

<div class="giris" dir="rtl" lang="ar">

**الدرس ده عن إيه؟** عن الدالة الزوجية (çift fonksiyon) والدالة الفردية (tek fonksiyon)، وإزاي الرسمة بتتحرك وتتقلب لما نغيّر في قاعدة الدالة.

- هتعرف تحكم على الدالة زوجية ولا فردية بإنك تحط −x مكان x وتقارن.
- هتتعلم التماثل (simetri) حوالين محور x ومحور y ونقطة الأصل (orijin).
- هتعرف تزحلق الرسمة لفوق وتحت ويمين وشمال (öteleme)، وتمطّها (genişleme) أو تضغطها (daralma).

**ليه مهم؟** أسئلة AYT بتديك رسمة دالة وتسألك عن رسمة دالة تانية جاية منها، أو تقولك الدالة فردية وتطلب منك قيمة. القواعد دي بتحل السؤال في سطرين.

ركّز في قاعدة «جوه القوس عكس اللي متوقعه»، دي أكتر حتة الناس بتغلط فيها.

</div>

**Bu dersin sonunda:** bir fonksiyonun tek mi çift mi olduğuna karar verebilecek, $y = f(x)$ grafiğinden $-f(x)$, $f(-x)$, $f(x - k) + m$, $k \cdot f(x)$ ve $f(kx)$ grafiklerini çizip üzerlerindeki noktaları bulabileceksin.

> **AYT'de yeri:** "$f$ tek fonksiyon olduğuna göre $a + b$ kaçtır?", "$x \ge 0$ için kuralı verilen tek fonksiyonun $f(-2)$ değeri kaçtır?", "Grafiği verilen $f$ için $y = f(x - 2) + 1$ grafiği hangisidir?" ve "$g$'nin grafiği $f$'nin grafiğinden nasıl elde edilmiştir?" kalıpları gelir. Grafik dönüşümleri parabol, mutlak değer ve trigonometri sorularında da kullanılır.

## Önce hatırla

<details><summary>Parabol problemlerinden: $f(x) = x^2 - 6x + 5$ fonksiyonunun en küçük değeri kaçtır?</summary>
$a = 1 > 0$, parabolün kolları yukarı; en küçük değer tepe noktasının ordinatıdır. $r = -\frac{b}{2a} = -\frac{-6}{2} = 3$, $k = f(3) = 9 - 18 + 5 = -4$. En küçük değer $-4$.
</details>

<details><summary>Parabol problemlerinden: $f(x) = -x^2 + 4x + 1$ fonksiyonunun en büyük değeri kaçtır?</summary>
$a = -1 < 0$, kollar aşağı; en büyük değer tepe noktasında. $r = -\frac{4}{2 \cdot (-1)} = 2$, $f(2) = -4 + 8 + 1 = 5$. Bu derste $x^2$ grafiğini kaydırarak tepe noktasının nereye gittiğini göreceksin.
</details>

## Çift fonksiyon

**Örnek.** $f(x) = x^2 - 2$ için $f(3)$ ile $f(-3)$'ü karşılaştır.

$f(3) = 9 - 2 = 7$, $f(-3) = 9 - 2 = 7$. Eşit. Genel olarak $x$ yerine $-x$ yazalım:

$$f(-x) = (-x)^2 - 2 = x^2 - 2 = f(x)$$

Her $x$ için $f(-x) = f(x)$: zıt iki sayının görüntüsü aynı. Grafikte $(a, b)$ noktası varsa $(-a, b)$ noktası da vardır; grafik **y eksenine göre simetriktir**.

**Kural.** Her $x$ için $f(-x) = f(x)$ ise $f$ **çift fonksiyondur**.

- Grafiği y eksenine göre simetriktir.
- Polinom fonksiyonsa **tek dereceli terim yoktur**: yalnızca $x^4$, $x^2$ ve sabit terim gibi çift dereceli terimler bulunur (sabit terim $x^0$ sayılır). Örnek: $f(x) = 3x^4 - x^2 + 7$.

## Tek fonksiyon

**Örnek.** $g(x) = x^3 - 4x$ için

$$g(-x) = (-x)^3 - 4(-x) = -x^3 + 4x = -(x^3 - 4x) = -g(x)$$

Örneğin $g(2{,}5) = 15{,}625 - 10 = 5{,}625$ ve $g(-2{,}5) = -5{,}625$. Zıt iki sayının görüntüleri de zıt. Grafikte $(a, b)$ varsa $(-a, -b)$ da vardır; bu iki nokta orijinden geçen bir doğru üzerinde, orijine eşit uzaklıktadır. Grafik **orijine göre simetriktir**.

**Kural.** Her $x$ için $f(-x) = -f(x)$ ise $f$ **tek fonksiyondur**.

- Grafiği orijine göre simetriktir.
- Polinom fonksiyonsa **çift dereceli terim yoktur**; sabit terim de olmaz. Örnek: $f(x) = 2x^5 - x^3 + 6x$.
- $0$ tanım kümesindeyse $f(0) = -f(0)$, yani $f(0) = 0$: grafik orijinden geçer.

![İki koordinat düzlemi. Solda y = x² − 2 parabolü, üzerinde (a, b) ve (−a, b) noktaları yatay kesikli çizgiyle birleşmiş. Sağda y = (x³ − 4x)/2 eğrisi, üzerinde (a, b) ve (−a, −b) noktaları orijinden geçen kesikli çizgiyle birleşmiş.](gorsel/ayt-matematik/03-01-tek-cift.svg "Solda nokta y ekseninin karşısına aynı yükseklikte yansır. Sağda nokta orijinin karşısına geçer, yüksekliğinin işareti de değişir.")

**Ne tek ne çift.** $h(x) = x^2 + x$ için $h(-x) = x^2 - x$. Bu ne $h(x)$'e ne de $-h(x) = -x^2 - x$'e eşittir. Hem tek hem çift dereceli terim olduğu için $h$ ne tek ne çifttir. Fonksiyonların çoğu böyledir.

![Karar şeması: f(x) verildi; x yerine −x yaz, f(−x) hesapla. f(−x) = f(x) ise çift fonksiyon, y eksenine simetrik. Değilse f(−x) = −f(x) mi? Evetse tek fonksiyon, orijine simetrik; hayırsa ne tek ne çift.](gorsel/ayt-matematik/03-01-karar.svg "Karar vermek için tek bir hesap yeter: f(−x)'i bul ve f(x) ile karşılaştır.")

**Katsayı bulma örneği.** $f(x) = (a - 3)x^3 + 2x^2 + (b + 1)x + 5$ çift fonksiyon ise tek dereceli terimler sıfır olmalı: $a - 3 = 0$, $b + 1 = 0$. Yani $a = 3$, $b = -1$.

### Tek ve çift fonksiyonlarla işlem

$f$ ve $g$ sıfır fonksiyonu olmasın. $x^2$ (çift) ve $x^3$ (tek) gibi kuvvetlerle düşünürsen kuralları ezberlemene gerek kalmaz: $x^2 \cdot x^3 = x^5$ tektir.

| İşlem | Sonuç |
|---|---|
| çift $\pm$ çift | çift |
| tek $\pm$ tek | tek |
| çift $\cdot$ çift, tek $\cdot$ tek | çift |
| tek $\cdot$ çift | tek |

Örneğin $f$ tek ise $f(x) \cdot f(x)$ çifttir: $f(-x) \cdot f(-x) = (-f(x)) \cdot (-f(x)) = f(x) \cdot f(x)$.

## Eksenlere ve orijine göre simetri

**Örnek.** $f$'nin grafiği $(-1, 3)$, $(2, 0)$ ve $(4, 4)$ noktalarını birleştiren kırık çizgi olsun. $(4, 4)$ noktasının yansımalarını izleyelim.

![Üç küçük koordinat düzlemi. Her birinde mavi f kırık çizgisi (−1, 3), (2, 0), (4, 4) noktalarından geçiyor. Kırmızı grafik birincide y = −f(x), x eksenine göre yansımış; ikincide y = f(−x), y eksenine göre yansımış; üçüncüde y = −f(−x), orijine göre yansımış. Mavi (4, 4) noktası sırasıyla (4, −4), (−4, 4) ve (−4, −4) noktasına gidiyor.](gorsel/ayt-matematik/03-01-simetri.svg "Mavi noktayı izle: dışarıdaki eksi y değerini, içerideki eksi x değerini ters çevirir.")

| Yeni fonksiyon | Grafik neye göre yansır? | $(a, b)$ noktası nereye gider? | Örnekte $(4, 4)$ |
|---|---|---|---|
| $y = -f(x)$ | x eksenine göre | $(a, -b)$ | $(4, -4)$ |
| $y = f(-x)$ | y eksenine göre | $(-a, b)$ | $(-4, 4)$ |
| $y = -f(-x)$ | orijine göre | $(-a, -b)$ | $(-4, -4)$ |

**Kural.** Eksi işareti **fonksiyonun dışında** ise y değerlerini, **x'in yanında** (parantezin içinde) ise x değerlerini ters çevirir.

Bu tablo tek ve çift fonksiyonu da açıklar: $f(-x) = f(x)$ demek, grafiğin y eksenine göre yansıması kendisidir. $-f(-x) = f(x)$ demek, orijine göre yansıması kendisidir; bu da $f(-x) = -f(x)$ ile aynı şeydir.

## Öteleme (kaydırma)

**Örnek.** $y = x^2$ parabolünün tepe noktası $(0, 0)$'dır. $y = (x - 3)^2 + 2$ parabolünün tepe noktası nerededir?

$(x - 3)^2 + 2$ ifadesi en küçük değerini $x = 3$ iken alır ve bu değer $2$'dir. Tepe $(3, 2)$. Yani grafik **3 birim sağa, 2 birim yukarı** kaymıştır.

![Koordinat düzleminde mavi y = x² parabolü, tepesi orijinde. Kırmızı y = (x − 3)² + 2 parabolü, tepesi T(3, 2). Orijinden sağa 3 birimlik ve oradan yukarı 2 birimlik sarı oklar.](gorsel/ayt-matematik/03-01-oteleme.svg "Parabolün biçimi değişmez, yalnızca yeri değişir. x − 3 sağa, + 2 yukarı götürür.")

$k > 0$ olmak üzere:

| Yeni fonksiyon | Grafik nasıl kayar? | $(a, b)$ noktası nereye gider? |
|---|---|---|
| $y = f(x) + k$ | $k$ birim yukarı | $(a, b + k)$ |
| $y = f(x) - k$ | $k$ birim aşağı | $(a, b - k)$ |
| $y = f(x - k)$ | $k$ birim **sağa** | $(a + k, b)$ |
| $y = f(x + k)$ | $k$ birim **sola** | $(a - k, b)$ |

**Neden $x - k$ sağa götürür?** $g(x) = f(x - 3)$ olsun. $g$'nin $f(2)$ değerini alması için $x - 3 = 2$, yani $x = 5$ olmalı: $g(5) = f(2)$. $f$'nin $2$'de yaptığını $g$, 3 birim sonra, $5$'te yapar.

**Örnek 2.** $f$'nin grafiği $A(4, 1)$ noktasından geçiyor. $y = f(x + 3) - 2$ hangi noktadan geçer? $x + 3 = 4$ için $x = 1$; $y = f(4) - 2 = -1$. Nokta $(1, -1)$: 3 birim sola, 2 birim aşağı.

**Örnek 3 (kural yazma).** $f(x) = x^2 + 2x$ grafiği 1 birim sağa ve 3 birim yukarı kaydırılırsa $g(x) = f(x - 1) + 3 = (x - 1)^2 + 2(x - 1) + 3 = x^2 + 2$ olur. Kontrol: $f$'nin tepesi $(-1, -1)$, $g$'nin tepesi $(0, 2)$. Bir sağa, üç yukarı.

## Genişleme ve daralma

**Örnek.** $f(x) = 4 - x^2$ olsun. $2f(x) = 8 - 2x^2$ grafiğinde her noktanın yüksekliği **iki katına** çıkar: tepe $(0, 4)$'ten $(0, 8)$'e gider. Kökler ($-2$ ve $2$) yerinde kalır, çünkü $2 \cdot 0 = 0$.

$f(2x) = 4 - 4x^2$ grafiğinde ise kökler $-1$ ve $1$ olur: $f$'nin $2$'de yaptığını $f(2x)$, $x = 1$'de yapar. Grafik y eksenine doğru **yarı genişliğe** iner; $f(0) = 4$ yerinde kalır.

![İki koordinat düzlemi. Solda mavi f(x) = 4 − x², kırmızı 2·f(x) daha yüksek ve dik, yeşil ½·f(x) daha basık; üçü de x eksenini −2 ve 2'de kesiyor. Sağda mavi f(x), kırmızı f(2x) daha dar (kökler −1 ve 1), yeşil f(x/2) daha geniş (kökler −4 ve 4); üçü de y eksenini aynı noktada kesiyor.](gorsel/ayt-matematik/03-01-genisleme.svg "Solda x ekseni üzerindeki noktalar kıpırdamaz, sağda y ekseni üzerindeki nokta kıpırdamaz.")

| Yeni fonksiyon | Koşul | Grafik ne olur? | $(a, b)$ nereye gider? |
|---|---|---|---|
| $y = k \cdot f(x)$ | $k > 1$ | Dikey olarak uzar (x ekseninden uzaklaşır) | $(a, kb)$ |
| $y = k \cdot f(x)$ | $0 < k < 1$ | Dikey olarak büzülür (x eksenine yaklaşır) | $(a, kb)$ |
| $y = f(kx)$ | $k > 1$ | Yatay olarak daralır (y eksenine yaklaşır) | $\left(\frac{a}{k}, b\right)$ |
| $y = f(kx)$ | $0 < k < 1$ | Yatay olarak genişler (y ekseninden uzaklaşır) | $\left(\frac{a}{k}, b\right)$ |

**Kural.** Çarpan **dışarıda** ise y değerleri $k$ ile çarpılır. Çarpan **x'in yanında** ise x değerleri $k$'ya **bölünür**: içeride her şey beklediğinin tersidir (öteleme de böyleydi).

**Örnek 2.** $f$'nin grafiği $(6, 2)$ noktasından geçiyor. $y = 5f(3x)$ için $3x = 6$, $x = 2$; $y = 5 \cdot f(6) = 10$. Nokta $(2, 10)$.

## ÖSYM tuzakları

> **Öteleme yönünü ters almak:** $f(x - 3)$ grafiği 3 birim **sağa** kayar, sola değil. Parantez içindeki işaret, yönün tersidir. Dışarıdaki $+3$ ise beklendiği gibi yukarı götürür.

> **Yatay çarpanı ters uygulamak:** $f(2x)$'te x değerleri $2$ ile çarpılmaz, $2$'ye bölünür; grafik daralır. $(6, 2) \to (3, 2)$.

> **Tek fonksiyonda sabit terimi unutmak:** $f(x) = x^3 + 2x + c$ tek ise $c = 0$ olmalıdır; sabit terim çift dereceli ($x^0$) sayılır.

> **Yarısı verilen tek fonksiyonda işareti kaçırmak:** $x \ge 0$ için $f(x) = x^2 - 3x$ ve $f$ tek ise $f(-2)$, kurala $-2$ yazılarak bulunmaz ($10$ çıkar): $f(-2) = -f(2) = -(4 - 6) = 2$.

> **Dönüşüm sırası:** $y = f(x - 1) + 2$ hem sağa hem yukarı kaydırır; ikisini ayrı ayrı uygula. Noktalı sorularda "içeriyi orijinal x'e eşitle, dışarıyı sona uygula" yöntemi hatasızdır.

## Kendini dene

### Soru 1
$$f(x) = (a + 1)x^3 + 2x^2 + (b - 4)x + 5$$

fonksiyonu çift fonksiyon olduğuna göre $f(a + b)$ kaçtır?

A) $5$
B) $7$
C) $11$
D) $23$
E) $37$

**Cevap:** D
**Çözüm:** Çift fonksiyonda tek dereceli terim olmaz: $a = -1$, $b = 4$. $a + b = 3$ ve $f(x) = 2x^2 + 5$, $f(3) = 18 + 5 = 23$. $5$, sabit terimi ($f(0)$) cevap sanmaktır; $7$, $f(a)$; $37$, $f(b)$ değeridir; $11$, $x^2$ yerine $x$ almaktır.

### Soru 2
$f(x) = x^2 + 2x - 3$ fonksiyonunun grafiği 3 birim sağa ve 2 birim aşağı ötelenerek $g$ fonksiyonunun grafiği elde ediliyor.

Buna göre $g(1)$ kaçtır?

A) $-5$
B) $-2$
C) $-1$
D) $19$
E) $23$

**Cevap:** A
**Çözüm:** Sağa öteleme parantezin içine $-3$ ekler: $g(x) = f(x - 3) - 2$. $g(1) = f(-2) - 2 = (4 - 4 - 3) - 2 = -5$. Yönü ters alan $f(4) - 2 = 19$ bulur; aşağı yerine yukarı kaydıran $-1$, yatay ötelemeyi unutan $-2$ bulur.

### Soru 3
$f(x) = x^2 - 2x$ ve $g(x) = f(-x)$ olduğuna göre $g(3)$ kaçtır?

A) $-15$
B) $-3$
C) $3$
D) $9$
E) $15$

**Cevap:** E
**Çözüm:** $g(3) = f(-3) = 9 + 6 = 15$. $g$, $f$'nin y eksenine göre yansımasıdır. $3$, $f(3)$ değeridir; $-3$, $-f(3)$ yani x eksenine göre yansımadır.

## Özet kartı

- Çift: $f(-x) = f(x)$, y eksenine simetrik, polinomda yalnızca çift dereceli terimler.
- Tek: $f(-x) = -f(x)$, orijine simetrik, polinomda yalnızca tek dereceli terimler, $f(0) = 0$.
- $-f(x)$: x eksenine göre; $f(-x)$: y eksenine göre; $-f(-x)$: orijine göre yansıma.
- $f(x) \pm k$: yukarı / aşağı; $f(x - k)$: sağa, $f(x + k)$: sola ($k > 0$).
- $k \cdot f(x)$: y değerleri $k$ katı, kökler sabit; $f(kx)$: x değerleri $k$'ya bölünür, $f(0)$ sabit.
- Dışarıdaki değişiklik beklendiği gibi, parantez içindeki değişiklik tersine çalışır.

## Sonraki adım

Alıştırmaya geç (aşağıdaki düğme). Sonraki ders **İkinci Dereceden İki Bilinmeyenli Denklem Sistemleri**: iki denklemin ortak çözümlerini bulacak ve bunları iki grafiğin kesişim noktaları olarak yorumlayacaksın. Grafik okumayı orada da kullanacaksın.
