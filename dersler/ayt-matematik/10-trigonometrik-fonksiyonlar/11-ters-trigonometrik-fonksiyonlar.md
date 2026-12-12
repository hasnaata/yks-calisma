---
baslik: Ters Trigonometrik Fonksiyonlar
ders: ayt-matematik
sure: 25 dk
kaynak: MEBİ Konu Özeti 8d592daa0c
guncelleme: 2026-12-12
---
# Ters Trigonometrik Fonksiyonlar

<div class="giris" dir="rtl" lang="ar">

**الدرس ده عن إيه؟** عن الدوال المثلثية العكسية (ters trigonometrik fonksiyonlar): إزاي نرجع من قيمة الجيب أو جيب التمام أو الظل للزاوية نفسها.

- هتعرف ليه لازم نقصّر مجال (tanım kümesi) دالة sinüs و kosinüs و tanjant عشان يبقى ليها دالة عكسية.
- هتتعلم arcsin و arccos و arctan: مجال كل واحدة ومداها (görüntü kümesi)، وتحسب قيمها للزوايا المشهورة.
- هتحسب جيب التمام لزاوية جاية من arcsin بمثلث قائم صغير، وتلاقي مجال دالة فيها arcsin.

**ليه مهم؟** أسئلة AYT في الحتة دي بتختبر حاجة واحدة أساسًا: إنك تختار الزاوية من المدى الصح، مش أي زاوية ليها نفس القيمة.

الدرس فيه رسومات بتوضح كل مدى، بصّ عليها كويس قبل ما تحل.

</div>

**Bu dersin sonunda:** $\arcsin$, $\arccos$ ve $\arctan$ fonksiyonlarının tanım ve görüntü kümelerini söyleyebilecek, bu fonksiyonların değerini doğru aralıktan seçerek bulabilecek ve $\cos(\arcsin x)$ gibi bileşke ifadeleri dik üçgen yardımıyla hesaplayabileceksin.

> **AYT'de yeri:** Trigonometri sorularının içinde bir iki soru bu konudan gelir. Kalıplar: "$\arccos\left(-\frac{1}{2}\right) + \arctan 1$ kaçtır?", "$\sin\left(\arccos\frac{5}{13}\right)$ kaçtır?", "$f(x) = 2 + \sin x$ fonksiyonunun tersi nedir?", "$\arcsin(2x - 1)$ ifadesini tanımlı yapan $x$ değerleri hangi aralıktadır?".

## Önce hatırla

<details><summary>Trigonometrik fonksiyonların grafiklerinden: $f(x) = \tan x$ fonksiyonunun periyodu nedir ve $0$ ile $2\pi$ arasında hangi $x$ değerlerinde tanımsızdır?</summary>
$\tan(x + k\pi) = \tan x$ olduğundan periyot $\pi$'dir. $\tan x = \frac{\sin x}{\cos x}$ ve $\cos x = 0$ olan yerlerde tanımsızdır: $x = \frac{\pi}{2}$ ve $x = \frac{3\pi}{2}$. Grafikte bu noktalarda düşey kesikli çizgiler (asimptotlar) bulunur.
</details>

<details><summary>Fonksiyonun tersinden: Bir $f$ fonksiyonunun tersinin de fonksiyon olması için $f$ nasıl olmalıdır? $f$ ile $f^{-1}$'in grafikleri arasında nasıl bir ilişki vardır?</summary>
$f$ **bire bir ve örten** olmalıdır. O zaman $y = f(x) \iff x = f^{-1}(y)$ yazılır. $f$ ile $f^{-1}$'in grafikleri $y = x$ doğrusuna göre simetriktir: $(a, b)$ noktası $f$'nin grafiğindeyse $(b, a)$ noktası $f^{-1}$'in grafiğindedir.
</details>

## Neden tanım kümesini daraltıyoruz?

**Örnek.** "Sinüsü $\frac{1}{2}$ olan açı hangisidir?" sorusunun tek cevabı yoktur: $\frac{\pi}{6}$, $\frac{5\pi}{6}$, $\frac{13\pi}{6}$, $-\frac{7\pi}{6}$ … hepsinin sinüsü $\frac{1}{2}$'dir. Grafikte $y = \frac{1}{2}$ doğrusu sinüs eğrisini sonsuz noktada keser.

![Sinüs eğrisi −2π ile 2π arasında mavi çizilmiş; −π/2 ile π/2 arasındaki parçası kalın kırmızı. Yeşil kesikli y = 1/2 doğrusu eğriyi beş noktada kesiyor; bunlardan yalnızca biri, π/6'daki nokta, kırmızı parçanın üzerinde.](gorsel/ayt-matematik/10-11-kisitlama.svg "Mavi eğrinin tamamı bire bir değil: aynı yüksekliğe birçok x gidiyor. Kırmızı parçada her yükseklik tam bir kez görülüyor.")

$f\colon \mathbb{R} \to [-1, 1]$, $f(x) = \sin x$ fonksiyonu örtendir ama **bire bir değildir**; bu yüzden tersi bir fonksiyon olmaz. Çözüm: tanım kümesini, fonksiyonun $-1$'den $1$'e yalnızca **bir kez** arttığı bir aralıkla sınırlamak. Sinüs için bu aralık $\left[-\frac{\pi}{2}, \frac{\pi}{2}\right]$'dir. Aynı fikir kosinüs ve tanjant için de uygulanır; her birinde bire bir ve örten olan, $0$'ı içeren ya da $0$'dan başlayan standart bir aralık seçilir.

## Sinüsün tersi: $\arcsin$

**Örnek.** $\arcsin\frac{\sqrt{3}}{2}$ değerini bulalım. Soru şudur: "$\left[-\frac{\pi}{2}, \frac{\pi}{2}\right]$ aralığındaki hangi açının sinüsü $\frac{\sqrt{3}}{2}$'dir?" $\sin\frac{\pi}{3} = \frac{\sqrt{3}}{2}$ ve $\frac{\pi}{3}$ bu aralıkta: $\arcsin\frac{\sqrt{3}}{2} = \frac{\pi}{3}$. ($\frac{2\pi}{3}$'ün sinüsü de $\frac{\sqrt{3}}{2}$'dir ama aralığın dışındadır.)

**Örnek 2.** $\arcsin\left(-\frac{1}{2}\right)$: Aralıkta sinüsü $-\frac{1}{2}$ olan açı $-\frac{\pi}{6}$'dır. Cevap $\frac{7\pi}{6}$ ya da $\frac{11\pi}{6}$ değil, $-\frac{\pi}{6}$'dır.

**Kural.** $f\colon \left[-\frac{\pi}{2}, \frac{\pi}{2}\right] \to [-1, 1]$, $f(x) = \sin x$ fonksiyonu bire bir ve örtendir. Tersi

$$f^{-1}\colon [-1, 1] \to \left[-\frac{\pi}{2}, \frac{\pi}{2}\right], \qquad f^{-1}(x) = \arcsin x$$

fonksiyonudur; **sinüs fonksiyonunun ters fonksiyonu** diye okunur.

$$y = \arcsin x \iff \sin y = x \quad \text{ve} \quad -\frac{\pi}{2} \le y \le \frac{\pi}{2}$$

![Koordinat düzleminde kırmızı kesikli eğri: −π/2 ile π/2 arasında y = sin x, uçları (−π/2, −1) ve (π/2, 1). Mavi kalın eğri: y = arcsin x, uçları (−1, −π/2) ve (1, π/2). Noktalı y = x doğrusu iki eğrinin arasından geçiyor.](gorsel/ayt-matematik/10-11-arcsin.svg "arcsin x, kısıtlanmış sin x eğrisinin y = x doğrusuna göre yansımasıdır. Tanım kümesi −1 ile 1 arası, görüntü kümesi −π/2 ile π/2 arası.")

$\arcsin$ tek fonksiyondur: $\arcsin(-x) = -\arcsin x$. Pozitif sayının arksinüsü $0$ ile $\frac{\pi}{2}$ arasında, negatif sayınınki $-\frac{\pi}{2}$ ile $0$ arasındadır.

## Kosinüsün tersi: $\arccos$

**Örnek.** $\arccos\left(-\frac{1}{2}\right)$ değerini bulalım. Kosinüs için seçilen aralık $[0, \pi]$'dir; bu aralıkta kosinüsü $-\frac{1}{2}$ olan açı $\frac{2\pi}{3}$'tür. Cevap $\frac{2\pi}{3}$ (negatif bir açı değil; $\arccos$ hiçbir zaman negatif değer almaz).

**Kural.** $f\colon [0, \pi] \to [-1, 1]$, $f(x) = \cos x$ fonksiyonu bire bir ve örtendir. Tersi

$$f^{-1}\colon [-1, 1] \to [0, \pi], \qquad f^{-1}(x) = \arccos x$$

**kosinüs fonksiyonunun ters fonksiyonudur**.

$$y = \arccos x \iff \cos y = x \quad \text{ve} \quad 0 \le y \le \pi$$

Neden $[0, \pi]$? Kosinüs $0$'dan $\pi$'ye giderken $1$'den $-1$'e yalnızca bir kez azalır. $\left[-\frac{\pi}{2}, \frac{\pi}{2}\right]$ işe yaramaz: orada $\cos\left(-\frac{\pi}{3}\right) = \cos\frac{\pi}{3}$ olur.

Negatif sayının arkkosinüsü $\frac{\pi}{2}$ ile $\pi$ arasındadır ve

$$\arccos(-x) = \pi - \arccos x$$

Örneğin $\arccos\left(-\frac{\sqrt{2}}{2}\right) = \pi - \frac{\pi}{4} = \frac{3\pi}{4}$.

## Tanjantın tersi: $\arctan$ (ve $\operatorname{arccot}$)

**Örnek.** $\arctan(-\sqrt{3})$: Tanjant için seçilen aralık $\left(-\frac{\pi}{2}, \frac{\pi}{2}\right)$'dir. Bu aralıkta tanjantı $-\sqrt{3}$ olan açı $-\frac{\pi}{3}$'tür.

**Kural.** $f\colon \left(-\frac{\pi}{2}, \frac{\pi}{2}\right) \to \mathbb{R}$, $f(x) = \tan x$ fonksiyonu bire bir ve örtendir. Tersi

$$f^{-1}\colon \mathbb{R} \to \left(-\frac{\pi}{2}, \frac{\pi}{2}\right), \qquad f^{-1}(x) = \arctan x$$

**tanjant fonksiyonunun ters fonksiyonudur**: $y = \arctan x \iff \tan y = x$ ve $-\frac{\pi}{2} < y < \frac{\pi}{2}$.

Aralık bu kez **açıktır**: $\tan\left(\pm\frac{\pi}{2}\right)$ tanımsız olduğundan $\arctan x$ hiçbir zaman $\pm\frac{\pi}{2}$ olmaz; $x$ büyüdükçe $\frac{\pi}{2}$'ye yaklaşır. Tanım kümesi ise bütün gerçel sayılardır. $\arctan$ da tektir: $\arctan(-x) = -\arctan x$.

![Solda y = arccos x eğrisi: (−1, π) noktasından başlayıp (0, π/2) noktasından geçerek (1, 0) noktasına iniyor. Sağda y = arctan x eğrisi: orijinden ve (1, π/4) noktasından geçen, artan bir eğri; üstte y = π/2, altta y = −π/2 kırmızı kesikli doğrularına yaklaşıyor ama değmiyor.](gorsel/ayt-matematik/10-11-arccos-arctan.svg "arccos azalandır ve değerleri 0 ile π arasındadır. arctan her x için tanımlıdır, değerleri −π/2 ile π/2 arasında kalır; bu iki değeri hiç almaz.")

Kotanjant için de aynı yol izlenir: $\cot x$, $(0, \pi)$ aralığında bire bir ve örtendir; tersi $\operatorname{arccot}\colon \mathbb{R} \to (0, \pi)$ olur. Örneğin $\operatorname{arccot} 1 = \frac{\pi}{4}$, $\operatorname{arccot}(-1) = \frac{3\pi}{4}$.

| Fonksiyon | Tanım kümesi | Görüntü kümesi | $x < 0$ iken değer |
|---|---|---|---|
| $\arcsin x$ | $[-1, 1]$ | $\left[-\frac{\pi}{2}, \frac{\pi}{2}\right]$ | negatif açı |
| $\arccos x$ | $[-1, 1]$ | $[0, \pi]$ | geniş açı |
| $\arctan x$ | $\mathbb{R}$ | $\left(-\frac{\pi}{2}, \frac{\pi}{2}\right)$ | negatif açı |
| $\operatorname{arccot} x$ | $\mathbb{R}$ | $(0, \pi)$ | geniş açı |

> **Tuzak:** $\arcsin x$ bazen $\sin^{-1} x$ diye de yazılır. Buradaki $-1$ üs değildir: $\sin^{-1} x$, $\frac{1}{\sin x}$ demek **değildir**, ters fonksiyon demektir.

## Bileşkeler: $\sin(\arcsin x)$ ve $\arcsin(\sin x)$

**Örnek.** $\sin\left(\arcsin\frac{2}{7}\right) = \frac{2}{7}$: $\arcsin\frac{2}{7}$, sinüsü $\frac{2}{7}$ olan açıdır; o açının sinüsü de $\frac{2}{7}$'dir. Bu yön her zaman çalışır ($x$, $[-1, 1]$ içinde olduğu sürece).

**Örnek 2.** $\arcsin\left(\sin\frac{5\pi}{6}\right)$ kaçtır? İçeriden başla: $\sin\frac{5\pi}{6} = \frac{1}{2}$. Sonra $\arcsin\frac{1}{2} = \frac{\pi}{6}$. Cevap $\frac{5\pi}{6}$ **değil**, $\frac{\pi}{6}$'dır; çünkü $\frac{5\pi}{6}$, $\arcsin$'in görüntü kümesinde değildir.

**Kural.**

- $\sin(\arcsin x) = x$, $\ \cos(\arccos x) = x$ (her $x \in [-1, 1]$ için); $\ \tan(\arctan x) = x$ (her $x$ için).
- $\arcsin(\sin x) = x$ **yalnızca** $x \in \left[-\frac{\pi}{2}, \frac{\pi}{2}\right]$ ise; $\ \arccos(\cos x) = x$ **yalnızca** $x \in [0, \pi]$ ise.
- Açı aralığın dışındaysa önce içteki değeri hesapla, sonra dıştaki fonksiyonun aralığından açıyı seç. Örneğin $\arccos\left(\cos\left(-\frac{\pi}{3}\right)\right) = \arccos\frac{1}{2} = \frac{\pi}{3}$.

## Dik üçgen yöntemi: $\cos(\arcsin x)$ gibi ifadeler

**Örnek.** $\cos\left(\arcsin\frac{3}{5}\right)$ kaçtır?

$y = \arcsin\frac{3}{5}$ diyelim. O zaman $\sin y = \frac{3}{5}$ ve $\frac{3}{5} > 0$ olduğundan $y$, $0$ ile $\frac{\pi}{2}$ arasında bir dar açıdır. Karşı dik kenarı $3$, hipotenüsü $5$ olan bir dik üçgen çiz; Pisagor ile komşu dik kenar $\sqrt{25 - 9} = 4$.

![Dik üçgen: y açısının karşısındaki dik kenar 3, komşu dik kenar 4 (yeşil, kalın), hipotenüs 5. Dik açı sağ alt köşede.](gorsel/ayt-matematik/10-11-ucgen.svg "sin y = 3/5 bilgisinden üçgeni kur, eksik kenarı Pisagor ile bul, istenen oranı üçgenden oku.")

$$\cos\left(\arcsin\frac{3}{5}\right) = \cos y = \frac{4}{5}$$

**Örnek 2 (negatif değer).** $\tan\left(\arccos\left(-\frac{5}{13}\right)\right)$ kaçtır? $y = \arccos\left(-\frac{5}{13}\right)$ ise $\cos y = -\frac{5}{13}$ ve $y$, $\frac{\pi}{2}$ ile $\pi$ arasındadır (II. bölge). Üçgenden uzunluklar: komşu $5$, hipotenüs $13$, karşı $\sqrt{169 - 25} = 12$. II. bölgede sinüs pozitif, kosinüs negatif:

$$\sin y = \frac{12}{13}, \quad \cos y = -\frac{5}{13}, \quad \tan y = \frac{12/13}{-5/13} = -\frac{12}{5}$$

**Kural.** 1) Ters fonksiyonu bir açıya eşitle. 2) Açının hangi bölgede olduğunu **görüntü kümesine** göre belirle. 3) Üçgenle uzunlukları bul, işareti bölgeye göre koy.

## Tanım kümesi, görüntü kümesi ve ters fonksiyon soruları

**Örnek (tanım kümesi).** $f(x) = \arcsin(2x - 1)$ hangi $x$ değerleri için tanımlıdır? $\arcsin$'in içi $-1$ ile $1$ arasında olmalı:

$$-1 \le 2x - 1 \le 1 \ \Rightarrow\ 0 \le 2x \le 2 \ \Rightarrow\ 0 \le x \le 1$$

**Örnek (görüntü kümesi).** $g(x) = 3\arccos x - \pi$ fonksiyonunun görüntü kümesi: $0 \le \arccos x \le \pi$ ise $0 \le 3\arccos x \le 3\pi$, buradan $-\pi \le g(x) \le 2\pi$. Görüntü kümesi $[-\pi, 2\pi]$.

**Örnek (ters fonksiyon).** $f\colon \left[-\frac{\pi}{2}, \frac{\pi}{2}\right] \to [-1, 3]$, $f(x) = 1 + 2\sin x$ fonksiyonunun tersini bulalım. $y = 1 + 2\sin x$ yaz ve $x$'i yalnız bırak:

$$\sin x = \frac{y - 1}{2} \ \Rightarrow\ x = \arcsin\frac{y - 1}{2} \ \Rightarrow\ f^{-1}(x) = \arcsin\frac{x - 1}{2}$$

Kontrol: $f\left(\frac{\pi}{6}\right) = 1 + 2 \cdot \frac{1}{2} = 2$ ve $f^{-1}(2) = \arcsin\frac{1}{2} = \frac{\pi}{6}$. Doğru.

**Bir ilişki.** $x \in [-1, 1]$ için $y = \arcsin x$ olsun. $\sin y = x$ ve $\cos\left(\frac{\pi}{2} - y\right) = \sin y = x$; $\frac{\pi}{2} - y$ de $[0, \pi]$ aralığında olduğundan $\arccos x = \frac{\pi}{2} - y$. Yani

$$\arcsin x + \arccos x = \frac{\pi}{2}$$

Örneğin $\arcsin\frac{1}{2} + \arccos\frac{1}{2} = \frac{\pi}{6} + \frac{\pi}{3} = \frac{\pi}{2}$. Aynı yolla $\arctan x + \operatorname{arccot} x = \frac{\pi}{2}$ olur.

## ÖSYM tuzakları

> **Aralık dışından açı seçmek:** $\arcsin\left(-\frac{\sqrt{2}}{2}\right) = -\frac{\pi}{4}$'tür, $\frac{5\pi}{4}$ ya da $\frac{7\pi}{4}$ değil. Seçeneklerde sinüsü aynı olan başka açılar mutlaka bulunur.

> **$\arccos$'a negatif değer vermek:** $\arccos\left(-\frac{1}{2}\right) = \frac{2\pi}{3}$'tür, $-\frac{\pi}{3}$ değil. $\arccos$'un değerleri $0$ ile $\pi$ arasındadır.

> **$\arcsin(\sin x) = x$ sanmak:** Bu eşitlik yalnızca $x \in \left[-\frac{\pi}{2}, \frac{\pi}{2}\right]$ iken doğrudur. $\arcsin\left(\sin\frac{2\pi}{3}\right) = \frac{\pi}{3}$ olur.

> **Bileşkede işareti unutmak:** $\sin\left(\arccos\left(-\frac{8}{17}\right)\right) = \frac{15}{17}$ (pozitif), çünkü açı II. bölgededir. Uzunlukları üçgenden, işareti bölgeden al.

> **$\sin^{-1} x$'i $\frac{1}{\sin x}$ okumak:** $\sin^{-1} x = \arcsin x$'tir.

## Kendini dene

### Soru 1
$\arccos\left(-\frac{\sqrt{3}}{2}\right)$ kaç radyandır?

A) $\frac{\pi}{6}$
B) $\frac{2\pi}{3}$
C) $\frac{5\pi}{6}$
D) $\frac{7\pi}{6}$
E) $\frac{11\pi}{6}$

**Cevap:** C
**Çözüm:** $\arccos$'un değeri $[0, \pi]$ aralığındadır. $\arccos\left(-\frac{\sqrt{3}}{2}\right) = \pi - \arccos\frac{\sqrt{3}}{2} = \pi - \frac{\pi}{6} = \frac{5\pi}{6}$. $\frac{7\pi}{6}$'nın kosinüsü de $-\frac{\sqrt{3}}{2}$'dir ama aralığın dışındadır; $\frac{2\pi}{3}$'ün kosinüsü $-\frac{1}{2}$'dir.

### Soru 2
$\arccos\left(\cos\frac{4\pi}{3}\right)$ ifadesinin değeri kaçtır?

A) $-\frac{2\pi}{3}$
B) $\frac{2\pi}{3}$
C) $\frac{4\pi}{3}$
D) $\frac{5\pi}{3}$
E) $\frac{8\pi}{3}$

**Cevap:** B
**Çözüm:** İçeriden başla: $\cos\frac{4\pi}{3} = -\frac{1}{2}$. $[0, \pi]$ aralığında kosinüsü $-\frac{1}{2}$ olan açı $\frac{2\pi}{3}$'tür. $\frac{4\pi}{3}$ cevabı $\arccos(\cos x) = x$ eşitliğini aralık dışında kullanmaktır; $-\frac{2\pi}{3}$ ise $\arccos$'un görüntü kümesinde değildir.

### Soru 3
$f(x) = \pi - 2\arctan x$ fonksiyonunun görüntü kümesi aşağıdakilerden hangisidir?

A) $(-\pi, \pi)$
B) $(0, \pi)$
C) $\left(\frac{\pi}{2}, \frac{3\pi}{2}\right)$
D) $(0, 2\pi)$
E) $[0, 2\pi]$

**Cevap:** D
**Çözüm:** $-\frac{\pi}{2} < \arctan x < \frac{\pi}{2}$. $-2$ ile çarpınca yön değişir: $-\pi < -2\arctan x < \pi$. $\pi$ ekleyince $0 < f(x) < 2\pi$. Uçlar dahil değildir, çünkü $\arctan x$ hiçbir zaman $\pm\frac{\pi}{2}$ olmaz; E bu yüzden yanlıştır.

## Özet kartı

- Tersi olsun diye tanım kümesi daraltılır: $\sin$ için $\left[-\frac{\pi}{2}, \frac{\pi}{2}\right]$, $\cos$ için $[0, \pi]$, $\tan$ için $\left(-\frac{\pi}{2}, \frac{\pi}{2}\right)$.
- $\arcsin, \arccos\colon [-1, 1]$'de tanımlı; $\arctan\colon \mathbb{R}$'de tanımlı, değerleri $\pm\frac{\pi}{2}$'ye ulaşmaz.
- $y = \arcsin x \iff \sin y = x$; değeri her zaman görüntü kümesinden seç.
- $\arcsin(-x) = -\arcsin x$, $\arctan(-x) = -\arctan x$, $\arccos(-x) = \pi - \arccos x$.
- $\arcsin(\sin x) = x$ yalnızca aralık içinde; dışarıda önce içeriyi hesapla.
- Bileşke: açıya ad ver, bölgesini bul, dik üçgen çiz, işareti bölgeye göre koy. $\arcsin x + \arccos x = \frac{\pi}{2}$.

## Sonraki adım

Alıştırmaya geç (aşağıdaki düğme). Sonraki ders **Sinüs ve Kosinüs Fonksiyonlarının Toplam Fark Formülleri**: $\cos 15^\circ$ gibi tablo dışı değerleri, bildiğin açıların toplamı ya da farkı olarak hesaplayacaksın. $\sin\left(\arcsin\frac{3}{5} + \arccos\frac{5}{13}\right)$ gibi sorular bu iki dersi birleştirir.
