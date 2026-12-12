---
baslik: Trigonometrik Fonksiyonların Grafikleri
ders: ayt-matematik
sure: 25 dk
kaynak: MEBİ Konu Özeti aad64b7384
guncelleme: 2026-12-12
---
# Trigonometrik Fonksiyonların Grafikleri

<div class="giris" dir="rtl" lang="ar">

**الدرس ده عن إيه؟** عن رسم الدوال المثلثية الأربعة: الجيب (sinüs) وجيب التمام (kosinüs) والظل (tanjant) وظل التمام (kotanjant)، وإزاي تقرا من الرسمة كل حاجة عن الدالة.

- هتعرف شكل موجة sin و cos، وإن قيمهم دايمًا بين −1 و 1، وفين بيصفّروا وفين أكبر وأصغر قيمة.
- هتشوف إن tan و cot ليهم خطوط تقارب رأسية (düşey asimptot) مبيلمسوهاش، ومداهم كل الأعداد الحقيقية.
- هتتعلم تقرا من الرسمة السعة (genlik) والدورة (periyot) وأكبر وأصغر قيمة، وتعدّ حلول المعادلة من نقط التقاطع.

**ليه مهم؟** في AYT بتيجي أسئلة «الرسمة دي لأنهي دالة؟» و«أكبر قيمة كام؟» و«المعادلة ليها كام حل؟»، وكلها بتتحل بالرسمة.

ارسم بإيدك وانت بتقرا، هتفرق معاك جدًا.

</div>

**Bu dersin sonunda:** $\sin$, $\cos$, $\tan$ ve $\cot$ grafiklerini çizip tanım kümesi, görüntü kümesi, periyot ve sıfırlarını okuyabilecek; $y = a\sin(bx) + c$ biçimindeki grafiklerden katsayıları bulabileceksin.

> **AYT'de yeri:** "Grafiği verilen $f(x) = a\sin bx$ için $a \cdot b$ kaçtır?", "Grafik aşağıdakilerden hangisine aittir?", "$f(x) = 2 + 5\cos x$'in en küçük değeri kaçtır?" ve "$[0, 2\pi]$ aralığında $\sin x = \frac{1}{2}$ denkleminin kaç çözümü vardır?" kalıpları gelir. Durum soruları (gelgit, dönme dolap) da bu grafikleri yorumlatır.

## Önce hatırla

<details><summary>Periyot dersinden: $f(x) = \cos(3x - 1) + 2$ fonksiyonunun esas periyodu kaçtır?</summary>
Kosinüste $T = \frac{2\pi}{\lvert a\rvert}$: $T = \frac{2\pi}{3}$. $-1$ ve $+2$ periyodu değiştirmez.
</details>

<details><summary>Periyot dersinden: $\tan\frac{x}{2}$ fonksiyonunun periyodu kaçtır?</summary>
Tanjantta $T = \frac{\pi}{\lvert a\rvert} = \frac{\pi}{1/2} = 2\pi$.
</details>

## Sinüs fonksiyonunun grafiği

**Örnek.** $f(x) = \sin x$ için birim çemberden bildiğin değerleri bir tabloya yaz:

| $x$ | $0$ | $\frac{\pi}{2}$ | $\pi$ | $\frac{3\pi}{2}$ | $2\pi$ |
|---|---|---|---|---|---|
| $\sin x$ | $0$ | $1$ | $0$ | $-1$ | $0$ |

Bu noktaları yumuşak bir eğriyle birleştir: $0$'dan çıkar, $\frac{\pi}{2}$'de $1$'e ulaşır, $\pi$'de eksene iner, $\frac{3\pi}{2}$'de $-1$'e düşer, $2\pi$'de eksene döner. Periyot $2\pi$ olduğu için bu dalga sağa ve sola aynen tekrar eder. Negatif tarafta da $\sin\left(-\frac{\pi}{2}\right) = -1$, $\sin(-\pi) = 0$ olur.

![Koordinat düzleminde −2π ile 2π arasında iki dalga. Mavi y = sin x orijinden geçiyor, π/2'de 1'e çıkıyor, 3π/2'de −1'e iniyor. Yeşil y = cos x x = 0'da 1'den başlıyor, π'de −1'e iniyor, 2π'de yine 1. İki eğri de −1 ile 1 arasında kalıyor.](gorsel/ayt-matematik/10-10-sin-cos.svg "Yeşil eğri, mavi eğrinin π/2 birim sola kaydırılmış hâlidir. İkisi de −1 ile 1 arasında dalgalanır.")

**Kural.** $f\colon \mathbb{R} \to [-1, 1]$, $f(x) = \sin x$ fonksiyonunun grafiği $\{(x, \sin x) : x \in \mathbb{R}\}$ noktalarından oluşur. $k \in \mathbb{Z}$ için:

- Tanım kümesi $\mathbb{R}$, görüntü kümesi $[-1, 1]$; periyot $2\pi$.
- Sıfırları (x eksenini kestiği yerler): $x = k\pi$.
- En büyük değer $1$: $x = \frac{\pi}{2} + 2k\pi$. En küçük değer $-1$: $x = \frac{3\pi}{2} + 2k\pi$.
- $\sin(-x) = -\sin x$: grafik **orijine göre simetriktir** (tek fonksiyon).
- Grafik, tepe ve çukur noktalarından geçen dikey doğrulara göre simetriktir; örneğin $\sin(3\pi - x) = \sin x$ olduğu için çukur noktasından geçen $x = \frac{3\pi}{2}$ doğrusuna göre.
- $\left[-\frac{\pi}{2}, \frac{\pi}{2}\right]$ aralığında artan, $\left[\frac{\pi}{2}, \frac{3\pi}{2}\right]$ aralığında azalandır.

## Kosinüs fonksiyonunun grafiği

**Örnek.** $f(x) = \cos x$ için tablo:

| $x$ | $0$ | $\frac{\pi}{2}$ | $\pi$ | $\frac{3\pi}{2}$ | $2\pi$ |
|---|---|---|---|---|---|
| $\cos x$ | $1$ | $0$ | $-1$ | $0$ | $1$ |

Kosinüs eğrisi tepeden ($1$) başlar, $\pi$'de en alta ($-1$) iner, $2\pi$'de tepeye döner. Yukarıdaki şekilde yeşil çizilen eğri budur. Sinüs dalgasının aynısıdır, yalnızca $\frac{\pi}{2}$ birim sola kaymıştır: $\cos x = \sin\left(x + \frac{\pi}{2}\right)$.

**Kural.** $f\colon \mathbb{R} \to [-1, 1]$, $f(x) = \cos x$ için, $k \in \mathbb{Z}$:

- Tanım kümesi $\mathbb{R}$, görüntü kümesi $[-1, 1]$; periyot $2\pi$.
- Sıfırları: $x = \frac{\pi}{2} + k\pi$.
- En büyük değer $1$: $x = 2k\pi$. En küçük değer $-1$: $x = \pi + 2k\pi$.
- $\cos(-x) = \cos x$: grafik **y eksenine göre simetriktir** (çift fonksiyon).
- $[0, \pi]$ aralığında azalan, $[\pi, 2\pi]$ aralığında artandır.

## Tanjant ve kotanjant grafikleri

**Örnek.** $\tan x = \frac{\sin x}{\cos x}$. $x$, $\frac{\pi}{2}$'ye soldan yaklaşırken $\cos x$ küçük bir pozitif sayıya, $\sin x$ ise $1$'e yaklaşır; oran çok büyür. $x = \frac{\pi}{2}$'de $\cos x = 0$ olduğundan tanjant **tanımsızdır**. Bilinen değerler:

| $x$ | $-\frac{\pi}{3}$ | $-\frac{\pi}{4}$ | $0$ | $\frac{\pi}{4}$ | $\frac{\pi}{3}$ |
|---|---|---|---|---|---|
| $\tan x$ | $-\sqrt{3}$ | $-1$ | $0$ | $1$ | $\sqrt{3}$ |

Grafik $\left(-\frac{\pi}{2}, \frac{\pi}{2}\right)$ aralığında aşağıdan yukarı sürekli yükselen bir koldur; bu kol her $\pi$ birimde tekrar eder. Kolları ayıran dikey çizgilere **düşey asimptot** denir: grafik bu çizgilere yaklaşır ama onları hiç kesmez.

![İki koordinat düzlemi. Solda mavi y = tan x: her kol aşağıdan yukarı yükseliyor, kollar −π, 0 ve π noktalarında x eksenini kesiyor; −3π/2, −π/2, π/2, 3π/2 noktalarında kırmızı kesikli dikey asimptotlar var. Sağda yeşil y = cot x: her kol yukarıdan aşağı iniyor, x eksenini −π/2 ve π/2'de kesiyor; asimptotlar −π, 0 ve π'de.](gorsel/ayt-matematik/10-10-tan-cot.svg "Tanjant her kolda artar, kotanjant her kolda azalır. Kırmızı kesikli çizgiler, fonksiyonun tanımsız olduğu yerlerdir.")

**Kural (tanjant).** $k \in \mathbb{Z}$ için $f\colon \mathbb{R} - \left\{\frac{\pi}{2} + k\pi\right\} \to \mathbb{R}$, $f(x) = \tan x$:

- Görüntü kümesi $\mathbb{R}$ (her gerçel değeri alır); periyot $\pi$.
- Düşey asimptotlar: $x = \frac{\pi}{2} + k\pi$ (kosinüsün sıfırları).
- Sıfırları: $x = k\pi$ (sinüsün sıfırları).
- Her kolda artandır; orijine göre simetriktir.

**Kural (kotanjant).** $k \in \mathbb{Z}$ için $f\colon \mathbb{R} - \{k\pi\} \to \mathbb{R}$, $f(x) = \cot x = \frac{\cos x}{\sin x}$:

- Görüntü kümesi $\mathbb{R}$; periyot $\pi$.
- Düşey asimptotlar: $x = k\pi$ (sinüsün sıfırları).
- Sıfırları: $x = \frac{\pi}{2} + k\pi$ (kosinüsün sıfırları).
- Her kolda azalandır; orijine göre simetriktir.

| | $\sin x$ | $\cos x$ | $\tan x$ | $\cot x$ |
|---|---|---|---|---|
| Tanım kümesi | $\mathbb{R}$ | $\mathbb{R}$ | $\mathbb{R} - \left\{\frac{\pi}{2} + k\pi\right\}$ | $\mathbb{R} - \{k\pi\}$ |
| Görüntü kümesi | $[-1, 1]$ | $[-1, 1]$ | $\mathbb{R}$ | $\mathbb{R}$ |
| Periyot | $2\pi$ | $2\pi$ | $\pi$ | $\pi$ |
| Sıfırlar | $k\pi$ | $\frac{\pi}{2} + k\pi$ | $k\pi$ | $\frac{\pi}{2} + k\pi$ |
| Simetri | orijin | y ekseni | orijin | orijin |

## $y = a\sin(bx) + c$ grafiğini okumak

**Örnek.** $f(x) = 3\sin 2x + 1$ grafiğini düşün.

- $\sin 2x$, $-1$ ile $1$ arasındadır. $3$ ile çarpınca $-3$ ile $3$ arasına, $1$ ekleyince $-2$ ile $4$ arasına çıkar. En büyük değer $4$, en küçük değer $-2$; görüntü kümesi $[-2, 4]$.
- Periyot $\frac{2\pi}{2} = \pi$: bir tam dalga $0$ ile $\pi$ arasında biter.
- Dalga $y = 1$ doğrusu etrafında, bu doğrudan $3$ birim yukarı ve aşağı salınır.

![0 ile 2π arasında y = 3 sin 2x + 1 eğrisi, iki tam dalga. π/4'te en büyük değer 4 yeşil noktayla, 3π/4'te en küçük değer −2 kırmızı noktayla işaretli. y = 1 doğrusu sarı kesikli çizgi. Üstte 0'dan π'ye periyot π oku.](gorsel/ayt-matematik/10-10-donusum.svg "Orta çizgi y = 1, tepeden orta çizgiye uzaklık 3 (genlik). Bir dalganın genişliği periyottur.")

**Kural.** $a, b \neq 0$ olmak üzere $f(x) = a\sin(bx) + c$ ya da $f(x) = a\cos(bx) + c$ için:

| Ne? | Değer | Grafikte nereden okunur? |
|---|---|---|
| Genlik | $\lvert a\rvert$ | Tepe ile orta çizgi arasındaki uzaklık |
| Orta çizgi | $y = c$ | En büyük ve en küçük değerin ortası |
| En büyük / en küçük değer | $c + \lvert a\rvert$ / $c - \lvert a\rvert$ | Tepe ve çukurun yüksekliği |
| Periyot | $\frac{2\pi}{\lvert b\rvert}$ | Bir tam dalganın genişliği |

Grafikten katsayı bulurken: $\lvert a\rvert = \frac{\text{en büyük} - \text{en küçük}}{2}$, $c = \frac{\text{en büyük} + \text{en küçük}}{2}$; periyodu grafikten okuyup $\lvert b\rvert = \frac{2\pi}{T}$.

**Örnek 2.** $f(x) = 5 - 2\cos x$ fonksiyonunun en büyük değeri: $\cos x = -1$ iken $5 - 2(-1) = 7$, yani $x = \pi$'de. En küçük değeri: $\cos x = 1$ iken $3$. Önündeki katsayı negatifse en büyük değer, kosinüsün en **küçük** olduğu yerde oluşur.

(Grafiği kaydırma ve genişletme kurallarının genel hâli için Fonksiyon Dönüşümleri dersine bakabilirsin.)

## Grafikle çözüm sayısı

**Örnek.** $[0, 2\pi]$ aralığında $\sin x = \frac{1}{2}$ denkleminin kaç çözümü vardır?

$y = \sin x$ grafiği ile $y = \frac{1}{2}$ yatay doğrusunu aynı düzlemde çiz. Kesişim noktaları denklemin çözümleridir.

![0 ile 2π arasında y = sin x eğrisi ve y = 1/2 kırmızı yatay doğrusu. Doğru eğriyi π/6 ve 5π/6 noktalarında kesiyor, bu iki nokta işaretli.](gorsel/ayt-matematik/10-10-kesisim.svg "Yatay doğrunun eğriyi kaç yerde kestiğini say: her kesişim bir çözümdür.")

Doğru, eğrinin ilk tümseğini iki yerde keser: $x = \frac{\pi}{6}$ ve $x = \frac{5\pi}{6}$. Eğrinin $\pi$ ile $2\pi$ arasındaki kısmı negatiftir, orada kesişim yoktur. Çözüm sayısı $2$.

**Kural.** $f(x) = m$ biçimindeki denklemin bir aralıktaki çözüm sayısı, $y = f(x)$ grafiği ile $y = m$ yatay doğrusunun o aralıktaki kesişim sayısıdır. Sinüs ve kosinüste $\lvert m\rvert > 1$ ise çözüm yoktur. Aralık uzadıkça her periyotta aynı sayıda kesişim eklenir.

## ÖSYM tuzakları

> **Görüntü kümesini katsayısız yazmak:** $2\cos x - 1$'in görüntü kümesi $[-1, 1]$ değil, $[-3, 1]$'dir. Önce çarp, sonra ekle.

> **Negatif katsayıda en büyüğü şaşırmak:** $6 - 4\sin x$ en büyük değerini $\sin x = -1$ iken alır: $10$. $\sin x = 1$ en küçüğü verir: $2$.

> **Tanjant ile kotanjantın asimptotlarını karıştırmak:** Tanjant $\frac{\pi}{2} + k\pi$'de, kotanjant $k\pi$'de tanımsızdır. $\cot x$'in $x = 0$'da değeri yoktur.

> **Grafikten genliği yanlış okumak:** En büyük $6$, en küçük $2$ ise genlik $6 - 2 = 4$ değil, $\frac{6 - 2}{2} = 2$'dir.

> **Aralık uçlarını unutmak:** $[0, 2\pi]$'de $\sin x = 0$ denkleminin çözümleri $0$, $\pi$ ve $2\pi$'dir; uçlar dahilse sayılır.

## Kendini dene

### Soru 1
$f(x) = 4 - 3\sin x$ fonksiyonunun en büyük ve en küçük değerlerinin toplamı kaçtır?

A) $2$
B) $4$
C) $6$
D) $7$
E) $8$

**Cevap:** E
**Çözüm:** $\sin x = -1$ iken en büyük değer $4 + 3 = 7$, $\sin x = 1$ iken en küçük değer $4 - 3 = 1$. Toplam $8$. $7$ yalnızca en büyük değerdir; $6$, toplam yerine farkı ($7 - 1$) almaktır.

### Soru 2
$y = \sin x$ grafiği aşağıdaki dikey doğrulardan hangisine göre simetriktir?

A) $x = 0$
B) $x = \frac{\pi}{4}$
C) $x = \frac{\pi}{2}$
D) $x = \frac{3\pi}{4}$
E) $x = \pi$

**Cevap:** C
**Çözüm:** $\sin(\pi - x) = \sin x$ olduğundan $x = \frac{\pi}{2}$'ye eşit uzaklıktaki noktalarda değerler aynıdır; bu doğru tepe noktasından geçer. $x = 0$ simetri ekseni kosinüs içindir; sinüs orijine göre simetriktir. $x = \pi$ bir sıfır noktasıdır, orada grafik eksen etrafında ters döner.

### Soru 3
$(0, 2\pi)$ aralığında $\tan x = 2$ denkleminin kaç çözümü vardır?

A) $0$
B) $1$
C) $2$
D) $3$
E) $4$

**Cevap:** C
**Çözüm:** Aralıkta tanjantın kolları $\left(0, \frac{\pi}{2}\right)$ parçası, $\left(\frac{\pi}{2}, \frac{3\pi}{2}\right)$ tam kolu ve $\left(\frac{3\pi}{2}, 2\pi\right)$ parçasıdır. Pozitif $2$ değeri ilk parçada ve tam kolda birer kez alınır; son parçada tanjant negatiftir. Çözüm sayısı $2$. Tanjantın periyodu $\pi$ olduğundan her tam kolda bir çözüm vardır; kolları sayamayan $1$ ya da $3$ bulur.

## Özet kartı

- $\sin$ ve $\cos$: tanım kümesi $\mathbb{R}$, görüntü kümesi $[-1, 1]$, periyot $2\pi$; $\cos x = \sin\left(x + \frac{\pi}{2}\right)$.
- $\sin$ sıfırları $k\pi$, orijine simetrik; $\cos$ sıfırları $\frac{\pi}{2} + k\pi$, y eksenine simetrik.
- $\tan$: asimptot $\frac{\pi}{2} + k\pi$, her kolda artan; $\cot$: asimptot $k\pi$, her kolda azalan; ikisinin de görüntü kümesi $\mathbb{R}$, periyodu $\pi$.
- $a\sin(bx) + c$: genlik $\lvert a\rvert$, orta çizgi $y = c$, görüntü $[c - \lvert a\rvert, c + \lvert a\rvert]$, periyot $\frac{2\pi}{\lvert b\rvert}$.
- Grafikten: $\lvert a\rvert = \frac{\text{maks} - \text{min}}{2}$, $c = \frac{\text{maks} + \text{min}}{2}$.
- $f(x) = m$ denkleminin çözüm sayısı = $y = f(x)$ ile $y = m$'nin kesişim sayısı.

## Sonraki adım

Alıştırmaya geç (aşağıdaki düğme). Sonraki ders **Ters Trigonometrik Fonksiyonlar**: sinüsün $\left[-\frac{\pi}{2}, \frac{\pi}{2}\right]$'de artan olduğunu gördün; bu aralıkta fonksiyonu tersine çevirip $\arcsin$ gibi ters fonksiyonları tanımlayacaksın.
