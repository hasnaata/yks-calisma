---
baslik: sin x = a, cos x = a, tan x = a ve cot x = a Denklemlerinin Çözüm Kümesi
ders: ayt-matematik
sure: 25 dk
kaynak: MEBİ Konu Özeti 13383b8961
guncelleme: 2026-12-12
---
# sin x = a, cos x = a, tan x = a ve cot x = a Denklemlerinin Çözüm Kümesi

<div class="giris" dir="rtl" lang="ar">

**الدرس ده عن إيه؟** عن المعادلات المثلثية (trigonometrik denklem): المرة دي معاك القيمة، وعايز توصل للزاوية اللي بتديها.

- هتعرف إن المعادلة دي ليها حلول كتير بتتكرر، وإزاي تكتبها كلها في مجموعة الحل (çözüm kümesi).
- هتتعلم القاعدة لكل دالة: sin x = a ليها عيلتين حلول، cos x = a ليها عيلتين بإشارة موجبة وسالبة، و tan x = a و cot x = a ليهم عيلة واحدة بتتكرر كل π.
- هتعرف تطلّع الحلول اللي جوه فترة معيّنة، وتعدّها وتجمعها.

**ليه مهم؟** في AYT بيجيلك سؤال «كام حل في الفترة دي؟» أو «مجموع الحلول كام؟»، وده الأساس لكل المعادلات المثلثية اللي جاية.

ارسم دايرة الوحدة (birim çember) جنبك وانت بتذاكر، هتسهّل عليك كل حاجة.

</div>

**Bu dersin sonunda:** $\sin x = a$, $\cos x = a$, $\tan x = a$ ve $\cot x = a$ denklemlerinin bütün köklerini $k \in \mathbb{Z}$ ile yazabilecek, verilen bir aralıktaki kökleri bulup sayabilecek ve toplayabileceksin.

> **AYT'de yeri:** "$2\cos x + 1 = 0$ denkleminin $[0, 2\pi)$ aralığındaki köklerinin toplamı kaçtır?", "$\sin 2x = \frac{1}{2}$ denkleminin $[0, 2\pi)$ aralığında kaç kökü vardır?", "Çözüm kümesi aşağıdakilerden hangisidir?" kalıpları gelir. Bir sonraki dersteki daha karmaşık denklemler de sonunda bu dört temel denkleme indirgenir.

## Önce hatırla

<details><summary>Geçen dersten: $\tan\alpha = 2$ ise $\tan 2\alpha$ kaçtır?</summary>
$\tan 2\alpha = \frac{2 \cdot 2}{1 - 4} = -\frac{4}{3}$. Payda $1 - \tan^2\alpha$'dır; ters yazılırsa işaret yanlış çıkar.
</details>

<details><summary>Geçen dersten: $\tan\alpha$'nın hangi değerleri için $\tan 2\alpha$ tanımsızdır?</summary>
Formülün paydası $1 - \tan^2\alpha = 0$ olduğunda: $\tan\alpha = 1$ ya da $\tan\alpha = -1$. Bu durumda $2\alpha$, $\frac{\pi}{2}$'nin tek katıdır. Bugün bu soruyu tersinden soracağız: tanjantı $1$ olan açılar hangileridir?
</details>

## 1. Trigonometrik denklem nedir?

**Örnek.** $\sin x = \frac{1}{2}$ eşitliğini sağlayan $x$ değerlerini arayalım.

$x = \frac{\pi}{6}$ sağlar. $x = \frac{5\pi}{6}$ de sağlar (2. bölgede sinüs pozitiftir). Bunlara $2\pi$ eklersen birim çemberde aynı noktaya gelirsin: $\frac{\pi}{6} + 2\pi = \frac{13\pi}{6}$ de sağlar. Kök sayısı sonsuzdur.

**Tanım.** İçinde bilinmeyenin trigonometrik fonksiyonları bulunan ve bilinmeyenin yalnızca bazı değerleri için doğru olan eşitliğe **trigonometrik denklem** denir. Denklemi sağlayan değerlere denklemin **kökleri**, köklerin oluşturduğu kümeye **çözüm kümesi** ($Ç$) denir.

$\sin^2 x + \cos^2 x = 1$ bir denklem değildir; her $x$ için doğrudur (özdeşlik). $\sin x = \frac{1}{2}$ ise yalnızca bazı $x$ değerleri için doğrudur.

Kökler $2\pi$ (tanjant ve kotanjantta $\pi$) aralıklarla tekrar ettiği için çözüm kümesi bir tam sayı $k$ ile yazılır. Aşağıda $k \in \mathbb{Z}$ ve $\theta$, $[0, 2\pi)$ aralığında bulduğun bir köktür.

## 2. $\sin x = a$

**Örnek.** $\sin x = -\frac{\sqrt{3}}{2}$ denklemini çöz.

Sinüs, birim çemberdeki noktanın ordinatıdır. $y = -\frac{\sqrt{3}}{2}$ yatay doğrusu çemberi iki noktada keser. Dar açı $\frac{\pi}{3}$'tür ve sinüs negatif olduğu için noktalar 3. ve 4. bölgededir: $\theta = \frac{4\pi}{3}$ bir köktür. Diğer kök $\pi - \theta = \pi - \frac{4\pi}{3} = -\frac{\pi}{3}$, yani çemberde $\frac{5\pi}{3}$ ile aynı nokta.

$$Ç = \left\{x \,\middle|\, x = \frac{4\pi}{3} + 2k\pi \;\lor\; x = -\frac{\pi}{3} + 2k\pi,\ k \in \mathbb{Z}\right\}$$

$[0, 2\pi)$ aralığındaki kökler: $\frac{4\pi}{3}$ ve $\frac{5\pi}{3}$.

![İki birim çember. Solda y = a yatay doğrusu çemberi iki noktada kesiyor; sağdaki nokta θ açısında, soldaki nokta π − θ açısında. Sağda x = a dikey doğrusu çemberi iki noktada kesiyor; üstteki nokta θ, alttaki nokta −θ açısında.](gorsel/ayt-matematik/12-01-sin-cos.svg "Sinüste kökler y eksenine göre simetriktir (θ ve π − θ); kosinüste x eksenine göre simetriktir (θ ve −θ).")

**Kural.** $a \in [-1, 1]$ olmak üzere $\sin x = a$ denkleminin $[0, 2\pi)$'de bir kökü $\theta$ ise

$$Ç = \{x \mid x = \theta + 2k\pi \;\lor\; x = \pi - \theta + 2k\pi,\ k \in \mathbb{Z}\}$$

- $a > 1$ ya da $a < -1$ ise yatay doğru çemberi kesmez: $Ç = \varnothing$.
- $a = 1$ ya da $a = -1$ ise iki kök aynı noktaya düşer: $\sin x = 1 \Rightarrow x = \frac{\pi}{2} + 2k\pi$; $\sin x = -1 \Rightarrow x = \frac{3\pi}{2} + 2k\pi$.
- $\sin x = 0 \Rightarrow x = k\pi$ (iki aile birleşir).

## 3. $\cos x = a$

**Örnek.** $\cos x = -\frac{1}{2}$ denklemini $[0, 2\pi)$ aralığında çöz.

Kosinüs, noktanın apsisidir. $x = -\frac{1}{2}$ dikey doğrusu çemberi 2. ve 3. bölgede keser. Dar açı $\frac{\pi}{3}$, 2. bölgedeki kök $\theta = \pi - \frac{\pi}{3} = \frac{2\pi}{3}$. Öbür kök $-\theta = -\frac{2\pi}{3}$; $2\pi$ ekleyince $\frac{4\pi}{3}$.

$$Ç = \left\{x \,\middle|\, x = \frac{2\pi}{3} + 2k\pi \;\lor\; x = -\frac{2\pi}{3} + 2k\pi,\ k \in \mathbb{Z}\right\}$$

$[0, 2\pi)$'deki kökler $\frac{2\pi}{3}$ ve $\frac{4\pi}{3}$; toplamları $2\pi$.

**Kural.** $a \in [-1, 1]$ olmak üzere $\cos x = a$ denkleminin $[0, 2\pi)$'de bir kökü $\theta$ ise

$$Ç = \{x \mid x = \theta + 2k\pi \;\lor\; x = -\theta + 2k\pi,\ k \in \mathbb{Z}\}$$

Kısaca $x = \pm\theta + 2k\pi$. $|a| > 1$ ise $Ç = \varnothing$. Özel durumlar: $\cos x = 1 \Rightarrow x = 2k\pi$; $\cos x = -1 \Rightarrow x = \pi + 2k\pi$; $\cos x = 0 \Rightarrow x = \frac{\pi}{2} + k\pi$.

Sinüs ile kosinüsü karıştırma: sinüste ikinci kök $\pi - \theta$, kosinüste $-\theta$'dır.

## 4. $\tan x = a$ ve $\cot x = a$

**Örnek.** $\tan x = -1$ denklemini çöz.

Tanjantı $-1$ olan açılar 2. ve 4. bölgededir: $\frac{3\pi}{4}$ ve $\frac{7\pi}{4}$. Bu iki açı arasındaki fark tam $\pi$'dir; çünkü orijinden geçen **tek bir doğru** çemberi birbirine zıt iki noktada keser.

$$Ç = \left\{x \,\middle|\, x = \frac{3\pi}{4} + k\pi,\ k \in \mathbb{Z}\right\}$$

![Birim çember ve x = 1 tanjant ekseni. Orijinden geçen mavi doğru tanjant eksenini (1, a) noktasında, çemberi θ açısındaki mavi nokta ile θ + π açısındaki yeşil noktada kesiyor.](gorsel/ayt-matematik/12-01-tan.svg "Tanjantı a olan iki nokta aynı doğru üzerindedir ve aralarında π fark vardır. Bu yüzden tek kök ailesi yeter.")

**Örnek 2.** $\cot x = \sqrt{3}$ ise $x = \frac{\pi}{6} + k\pi$. $[0, 2\pi)$'deki kökler $\frac{\pi}{6}$ ve $\frac{7\pi}{6}$.

**Kural.** $a \in \mathbb{R}$ olmak üzere $\tan x = a$ (ya da $\cot x = a$) denkleminin $[0, 2\pi)$'de bir kökü $\theta$ ise

$$Ç = \{x \mid x = \theta + k\pi,\ k \in \mathbb{Z}\}$$

Tanjant ve kotanjant her gerçek sayı değerini alır; bu denklemlerin çözüm kümesi **hiçbir zaman boş değildir**. $[0, 2\pi)$ aralığında her zaman tam iki kök vardır.

## 5. Aralıktaki kökler ve iç fonksiyon

**Örnek.** $\sin 2x = \frac{1}{2}$ denkleminin $[0, 2\pi)$ aralığındaki köklerini bul.

Bilinmeyen yerine önce $2x$'i çöz: $2x = \frac{\pi}{6} + 2k\pi$ ya da $2x = \frac{5\pi}{6} + 2k\pi$. İkiye böl:

$$x = \frac{\pi}{12} + k\pi \quad\text{ya da}\quad x = \frac{5\pi}{12} + k\pi$$

$k = 0$ ve $k = 1$ için: $\frac{\pi}{12}$, $\frac{13\pi}{12}$, $\frac{5\pi}{12}$, $\frac{17\pi}{12}$. $k = 2$ aralığı aşar. Toplam **4 kök**, toplamları $\frac{36\pi}{12} = 3\pi$.

![y = sin 2x grafiği 0 ile 2π arasında iki tam dalga çiziyor. y = 1/2 kesikli doğrusu grafiği π/12, 5π/12, 13π/12 ve 17π/12 noktalarında kesiyor.](gorsel/ayt-matematik/12-01-sin2x.svg "sin 2x bu aralıkta iki tam tur atar; her turda y = 1/2 doğrusunu iki kez keser.")

**Kural.** Denklem $\sin(\ldots) = a$ biçimindeyse kuralı parantezin **içine** uygula, sonra $x$'i yalnız bırak. $2\pi$'ye bölünen periyot küçülür, aralıktaki kök sayısı artar. Aralıktaki kökler için $k = 0, 1, 2, \ldots$ (gerekirse negatif) değerlerini sırayla dene.

Aynı fikir iki tarafta da fonksiyon olduğunda işe yarar: $\cos 3x = \cos x$ ise $3x$ ile $x$, kosinüsü aynı olan iki açıdır. Kurala göre $3x = x + 2k\pi$ ya da $3x = -x + 2k\pi$; buradan $x = k\pi$ ya da $x = \frac{k\pi}{2}$. İkinci aile birinciyi kapsar: $Ç = \left\{x \,\middle|\, x = \frac{k\pi}{2},\ k \in \mathbb{Z}\right\}$.

![Akış şeması: Denklemi sin x = a biçimine getir. a, −1 ile 1 arasında mı? Hayırsa çözüm kümesi boş. Evetse 0 ile 2π arasında bir kök θ bul, kök ailelerini k tam sayı ile yaz, x'i yalnız bırak, istenen aralık için k değerlerini dene.](gorsel/ayt-matematik/12-01-adimlar.svg "Kosinüste de aynı adımlar izlenir. Tanjant ve kotanjantta a her gerçek sayı olabilir, sınır sorusu yoktur; tek aile yazılır.")

## ÖSYM tuzakları

> **Tek kök yazmak:** $\sin x = \frac{1}{2}$ için yalnızca $x = \frac{\pi}{6} + 2k\pi$ yazan, $\frac{5\pi}{6}$ ailesini kaybeder. Sinüs ve kosinüste (özel değerler dışında) iki aile vardır.

> **Sinüs ile kosinüsün ikinci kökünü karıştırmak:** Sinüste $\pi - \theta$, kosinüste $-\theta$. $\cos x = \frac{1}{2}$ için $\frac{2\pi}{3}$ kök değildir; kökler $\frac{\pi}{3}$ ve $\frac{5\pi}{3}$'tür.

> **Tanjantta $2k\pi$ yazmak:** $\tan x = a$ köklerinin arası $\pi$'dir. $x = \theta + 2k\pi$ yazan köklerin yarısını kaybeder.

> **$2k\pi$'yi ikiye bölmeyi unutmak:** $2x = \frac{\pi}{6} + 2k\pi$ ise $x = \frac{\pi}{12} + k\pi$ olur; $+2k\pi$ kalmaz. Bunu unutan $[0, 2\pi)$'de 4 yerine 2 kök bulur.

> **Tanımsız noktayı kök saymak:** $\tan 5x = \tan x$ gibi denklemlerde bulunan değerde tanjant tanımlı mı, kontrol et. Buradan $x = \frac{k\pi}{4}$ çıkar, ama $x = \frac{\pi}{2}$ için $\tan x$ tanımsızdır; kök olamaz.

> **$|a| > 1$ iken kök aramak:** $\sin x = \frac{3}{2}$ ya da $\cos x = -2$ denklemlerinin çözüm kümesi boştur.

## Kendini dene

### Soru 1
$\cos x = \frac{\sqrt{3}}{2}$ denkleminin çözüm kümesi aşağıdakilerden hangisidir? ($k \in \mathbb{Z}$)

A) $x = \frac{\pi}{6} + 2k\pi$ ya da $x = \frac{5\pi}{6} + 2k\pi$
B) $x = \frac{\pi}{6} + k\pi$
C) $x = \frac{\pi}{6} + 2k\pi$ ya da $x = -\frac{\pi}{6} + 2k\pi$
D) $x = \frac{\pi}{3} + 2k\pi$ ya da $x = -\frac{\pi}{3} + 2k\pi$
E) $x = \frac{\pi}{6} + 2k\pi$

**Cevap:** C
**Çözüm:** $\cos\frac{\pi}{6} = \frac{\sqrt{3}}{2}$, yani $\theta = \frac{\pi}{6}$; kosinüste ikinci aile $-\theta$'dır. A, sinüsün kuralını ($\pi - \theta$) uygulamaktır; D, $\frac{\pi}{3}$'ün sinüsünü kosinüs sanmaktır; E ikinci aileyi kaybeder.

### Soru 2
$\tan\left(x - \frac{\pi}{6}\right) = \sqrt{3}$ denkleminin $[0, 2\pi)$ aralığındaki köklerinin toplamı kaçtır?

A) $\frac{\pi}{2}$
B) $\pi$
C) $\frac{3\pi}{2}$
D) $2\pi$
E) $3\pi$

**Cevap:** D
**Çözüm:** $x - \frac{\pi}{6} = \frac{\pi}{3} + k\pi$, yani $x = \frac{\pi}{2} + k\pi$. Aralıktaki kökler $\frac{\pi}{2}$ ve $\frac{3\pi}{2}$; toplam $2\pi$. Yalnızca $k = 0$'ı alan $\frac{\pi}{2}$, tanjantın periyodunu $2\pi$ sanan da aynı sonucu bulur.

### Soru 3
Aşağıdaki denklemlerden hangisinin çözüm kümesi **boş kümedir**?

A) $2\cos x - 1 = 0$
B) $\tan x + 5 = 0$
C) $\cot x = 7$
D) $2\sin x + 1 = 0$
E) $3\sin x + 4 = 0$

**Cevap:** E
**Çözüm:** E'de $\sin x = -\frac{4}{3}$ olur; sinüs $-1$'den küçük olamaz, çözüm kümesi boştur. A'da $\cos x = \frac{1}{2}$, D'de $\sin x = -\frac{1}{2}$, ikisi de $[-1, 1]$ içinde. B ve C'deki tanjant ve kotanjant her gerçek değeri alır.

## Özet kartı

- $\sin x = a$, $|a| \le 1$: $x = \theta + 2k\pi$ ya da $x = \pi - \theta + 2k\pi$.
- $\cos x = a$, $|a| \le 1$: $x = \pm\theta + 2k\pi$.
- $\tan x = a$ ve $\cot x = a$, her $a$: $x = \theta + k\pi$.
- $|a| > 1$ ise sinüs ve kosinüs denkleminin çözüm kümesi boştur.
- İç fonksiyonda kuralı parantezin içine uygula, sonra $x$'i yalnız bırak; $2k\pi$'yi de böl.
- Aralık sorusunda $k$ değerlerini sırayla dene; tanımsız noktaları ele.

## Sonraki adım

Alıştırmaya geç (aşağıdaki düğme). Sonraki ders **Lineer ve Homojen Denklemlerin Çözüm Kümesi**: $\sin x + \cos x = 1$ ya da $\sin^2 x - 3\sin x\cos x + 2\cos^2 x = 0$ gibi denklemleri, bugünkü dört temel denkleme indirgeyerek çözeceksin.
