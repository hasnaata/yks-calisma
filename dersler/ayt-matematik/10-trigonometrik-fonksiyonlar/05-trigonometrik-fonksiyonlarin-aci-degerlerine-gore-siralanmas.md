---
baslik: Trigonometrik Fonksiyonların Açı Değerlerine Göre Sıralanması
ders: ayt-matematik
sure: 20 dk
kaynak: MEBİ Konu Özeti 860b2ec28f
guncelleme: 2026-12-12
---
# Trigonometrik Fonksiyonların Açı Değerlerine Göre Sıralanması

<div class="giris" dir="rtl" lang="ar">

**الدرس ده عن إيه؟** عن إشارة الدوال المثلثية (trigonometrik fonksiyonlar) في كل ربع (bölge) من دايرة الوحدة (birim çember)، وإزاي ترتّب قيمها من الصغير للكبير.

- هتعرف في كل ربع مين موجب ومين سالب: في الأول كله موجب، في التاني الجيب (sinüs) بس، في التالت الظل (tanjant) وظل التمام (kotanjant)، وفي الرابع جيب التمام (kosinüs).
- هتتعلم إن في الربع الأول لما الزاوية تكبر، الجيب والظل بيكبروا، وجيب التمام وظل التمام بيصغروا.
- هتستخدم زاوية 45° كحد فاصل، وهتفرّق بين جيب زاوية 1 راديان (radyan) وجيب زاوية 1 درجة.

**ليه مهم؟** أسئلة «رتّب a و b و c» و«الزاوية في أنهي ربع؟» بتيجي كتير في AYT، وبتتحل في ثواني لو فاهم الفكرة.

ارسم دايرة الوحدة في دماغك وإنت بتحل، وهتلاقي الموضوع سهل.

</div>

**Bu dersin sonunda:** bir açının hangi bölgede olduğuna bakarak trigonometrik değerlerinin işaretini bulabilecek ve birinci bölgedeki açıların sinüs, kosinüs, tanjant ve kotanjant değerlerini hesap yapmadan sıralayabileceksin.

> **AYT'de yeri:** "$a = \sin 50^\circ$, $b = \cos 50^\circ$, $c = \tan 50^\circ$ sıralaması hangisidir?", "$\sin x \cdot \cos x < 0$ ise $x$ hangi bölgededir?", "aşağıdaki ifadelerden hangisi negatiftir?" gibi kısa sorular gelir. Mutlak değerli trigonometrik ifadeleri sadeleştirmek de işarete dayanır.

## Önce hatırla

<details><summary>Sekant ve kosekant fonksiyonlarından: $\sec 60^\circ$ ve $\operatorname{cosec} 30^\circ$ kaçtır?</summary>
$\sec x = \frac{1}{\cos x}$ ve $\operatorname{cosec} x = \frac{1}{\sin x}$. $\cos 60^\circ = \frac{1}{2}$ olduğundan $\sec 60^\circ = 2$; $\sin 30^\circ = \frac{1}{2}$ olduğundan $\operatorname{cosec} 30^\circ = 2$.
</details>

<details><summary>Sekant ve kosekant fonksiyonlarından: Sekant fonksiyonunun görüntü kümesi nedir?</summary>
$-1 \le \cos x \le 1$ ve $\cos x \ne 0$ olduğundan $\frac{1}{\cos x}$ hiçbir zaman $-1$ ile $1$ arasında olamaz: görüntü kümesi $\mathbb{R} - (-1, 1)$. Bu derste göreceğin gibi $\sec x$'in işareti $\cos x$'in işaretiyle aynıdır.
</details>

## Birim çemberde işaret

Birim çemberde x ekseniyle pozitif yönde $\alpha$ açısı yapan $P$ noktasının koordinatları $(\cos\alpha, \sin\alpha)$'dır. Yani:

- $\cos\alpha$, $P$'nin **apsisi** (x koordinatı),
- $\sin\alpha$, $P$'nin **ordinatı** (y koordinatı),
- $\tan\alpha = \frac{\sin\alpha}{\cos\alpha}$ ve $\cot\alpha = \frac{\cos\alpha}{\sin\alpha}$.

**Örnek.** $\alpha = 200^\circ$ olsun. $180^\circ < 200^\circ < 270^\circ$ olduğu için $P$ noktası III. bölgededir; sol alttadır. Apsis de ordinat da negatiftir:

$$\cos 200^\circ < 0, \qquad \sin 200^\circ < 0, \qquad \tan 200^\circ = \frac{(-)}{(-)} > 0, \qquad \cot 200^\circ > 0$$

![Birim çember ve koordinat eksenleri. 0°, 90°, 180° ve 270° noktaları işaretli. Sağ üstte yeşil I. bölge, hepsi artı; sol üstte sarı II. bölge, sin artı; sol altta kırmızı III. bölge, tan ve cot artı; sağ altta mavi IV. bölge, cos artı.](gorsel/ayt-matematik/10-05-isaretler.svg "Her bölgede yalnızca pozitif olanlar yazılı; geri kalanlar negatiftir. sec, cos ile; cosec, sin ile aynı işaretlidir.")

**Kural.** İşaret, açının bulunduğu bölgeden okunur:

| Bölge | Açı aralığı | $\sin$ | $\cos$ | $\tan$ | $\cot$ |
|---|---|---|---|---|---|
| I | $0^\circ < \alpha < 90^\circ$ | $+$ | $+$ | $+$ | $+$ |
| II | $90^\circ < \alpha < 180^\circ$ | $+$ | $-$ | $-$ | $-$ |
| III | $180^\circ < \alpha < 270^\circ$ | $-$ | $-$ | $+$ | $+$ |
| IV | $270^\circ < \alpha < 360^\circ$ | $-$ | $+$ | $-$ | $-$ |

Sıra I'den IV'e doğru "**hepsi, sin, tan, cos**" diye akılda kalır. $\tan$ ile $\cot$ birbirinin çarpmaya göre tersi olduğu için her bölgede aynı işaretlidir. Aynı nedenle $\sec$, $\cos$ ile; $\operatorname{cosec}$, $\sin$ ile aynı işareti taşır.

Eksenlerin üzerindeki açılar ($0^\circ$, $90^\circ$, $180^\circ$, $270^\circ$) hiçbir bölgeye ait değildir. Bu açılarda değerlerden biri $0$ olur: örneğin $\sin 180^\circ = 0$, $\cos 270^\circ = 0$. Payda $0$ olursa ifade tanımsızdır: $\tan 90^\circ$ ve $\cot 180^\circ$ tanımsız.

### Çarpım ve bölümün işareti

**Örnek.** $\dfrac{\sin 130^\circ \cdot \cos 250^\circ}{\tan 310^\circ}$ ifadesinin işaretini bulalım.

- $130^\circ$ II. bölgede: $\sin 130^\circ > 0$.
- $250^\circ$ III. bölgede: $\cos 250^\circ < 0$.
- $310^\circ$ IV. bölgede: $\tan 310^\circ < 0$.

$$\frac{(+) \cdot (-)}{(-)} = (+)$$

İfade pozitiftir. Değerleri bilmen gerekmez; yalnızca işaretleri çarparsın.

### İşaretten bölgeye

**Örnek.** $\cos x < 0$ ve $\cot x > 0$ ise $x$ hangi bölgededir?

$\cos x < 0$: II ya da III. bölge. $\cot x > 0$: I ya da III. bölge. İkisini birden sağlayan yalnızca **III. bölgedir**.

**Kural.** Her koşul iki bölge verir; ortak bölgeyi seç. $\sin x \cdot \cos x < 0$ gibi bir koşul "sin ile cos ters işaretli" demektir: II ya da IV. bölge.

### Radyan ölçüsünde bölge

Açı radyanla verilince bölgeyi bulmak için $\pi \approx 3{,}14$ al:

| Sınır | $\frac{\pi}{2}$ | $\pi$ | $\frac{3\pi}{2}$ | $2\pi$ |
|---|---|---|---|---|
| Yaklaşık değer | $1{,}57$ | $3{,}14$ | $4{,}71$ | $6{,}28$ |

**Örnek.** $5$ radyan, $4{,}71 < 5 < 6{,}28$ olduğundan IV. bölgededir: $\sin 5 < 0$, $\cos 5 > 0$. Burada $5$ derece değil, $5$ **radyandır**; derece işareti yoksa açı radyandır.

## Birinci bölgede sıralama

### Sinüs ve kosinüs

**Örnek.** $\alpha = 25^\circ$ ve $\theta = 58^\circ$ olsun. Birim çemberde iki noktaya bak.

![Birim çemberin birinci çeyreği. x ekseniyle 25° yapan yeşil OC yarıçapı ve 58° yapan kırmızı OD yarıçapı. C ve D noktalarından x eksenine dikmeler: kırmızı dikme (sin θ) yeşil dikmeden (sin α) uzun. Eksenin altındaki oklarda yeşil cos α, kırmızı cos θ'dan uzun.](gorsel/ayt-matematik/10-05-sin-cos.svg "Açı büyüdükçe nokta yükselir (sin artar) ve y eksenine yaklaşır (cos azalır).")

Açı büyüdükçe nokta çember üzerinde yukarı çıkar: ordinatı, yani sinüsü artar. Aynı anda y eksenine yaklaşır: apsisi, yani kosinüsü azalır.

**Kural.** $0^\circ < \alpha < \theta < 90^\circ$ ise

$$\sin\alpha < \sin\theta \qquad \text{ve} \qquad \cos\alpha > \cos\theta$$

Birinci bölgede sinüs **artan**, kosinüs **azalandır**; ikisinin değeri de $0$ ile $1$ arasındadır.

### Tanjant ve kotanjant

![Birim çemberin birinci çeyreği, kesikli x = 1 ve y = 1 doğruları. 35° yapan yeşil ışın x = 1 doğrusunu alçakta, y = 1 doğrusunu uzakta kesiyor. 60° yapan kırmızı ışın x = 1 doğrusunu yüksekte, y = 1 doğrusunu yakında kesiyor. x = 1 üzerinde tan α kısa, tan θ uzun; y = 1 üzerinde cot θ kısa, cot α uzun.](gorsel/ayt-matematik/10-05-tan-cot.svg "Tanjant x = 1 doğrusunda, kotanjant y = 1 doğrusunda okunur. Açı büyüyünce tan uzar, cot kısalır.")

Açının kolu $x = 1$ doğrusunu $(1, \tan\alpha)$ noktasında, $y = 1$ doğrusunu $(\cot\alpha, 1)$ noktasında keser. Açı büyüdükçe kol dikleşir: $x = 1$ doğrusunu daha yukarıda keser (tan büyür), $y = 1$ doğrusunu daha yakında keser (cot küçülür).

**Kural.** $0^\circ < \alpha < \theta < 90^\circ$ ise

$$\tan\alpha < \tan\theta \qquad \text{ve} \qquad \cot\alpha > \cot\theta$$

Tanjant ve kotanjant $1$'den büyük de olabilir; sınır yoktur.

### Farklı fonksiyonları karşılaştırmak

Sinüs ile kosinüsü doğrudan karşılaştıramazsın; önce **aynı fonksiyona** çevir. Dik üçgenden bildiğin tümler açı bağıntıları bunu sağlar:

$$\cos x = \sin(90^\circ - x), \qquad \cot x = \tan(90^\circ - x)$$

**Örnek.** $a = \sin 20^\circ$, $b = \sin 50^\circ$, $c = \cos 50^\circ$ sıralayalım.

$c = \cos 50^\circ = \sin 40^\circ$. Artık hepsi sinüs: $\sin 20^\circ < \sin 40^\circ < \sin 50^\circ$, yani $a < c < b$.

**$45^\circ$ eşiği.** $\sin 45^\circ = \cos 45^\circ$ ve $\tan 45^\circ = \cot 45^\circ = 1$ olduğu için $45^\circ$ bir sınırdır:

| Açı | sin ile cos | tan ile cot |
|---|---|---|
| $0^\circ < x < 45^\circ$ | $\sin x < \cos x$ | $\tan x < 1 < \cot x$ |
| $x = 45^\circ$ | $\sin x = \cos x$ | $\tan x = \cot x = 1$ |
| $45^\circ < x < 90^\circ$ | $\sin x > \cos x$ | $\cot x < 1 < \tan x$ |

Bir de şunu bil: $0^\circ < x < 90^\circ$ iken $0 < \cos x < 1$ olduğundan $\tan x = \frac{\sin x}{\cos x} > \sin x$; aynı nedenle $\cot x > \cos x$.

**Örnek (radyan).** $a = \sin 1$, $b = \cos 1$, $c = \tan 1$ sıralaması nedir?

$1$ radyan $= \frac{180^\circ}{\pi} \approx 57^\circ$. Bu açı birinci bölgede ve $45^\circ$'den büyük. Öyleyse:

- $45^\circ$'den büyük olduğu için $\cos 1 < \sin 1$.
- $45^\circ$'den büyük olduğu için $\tan 1 > 1$; sinüs ise hiçbir zaman $1$'i geçmez: $\sin 1 < 1 < \tan 1$.

Sonuç: $b < a < c$. Kontrol için yaklaşık değerler: $\cos 1 \approx 0{,}54$, $\sin 1 \approx 0{,}84$, $\tan 1 \approx 1{,}56$.

**Kural.** Sıralama sorusunda adımlar:

1. Açıları bölgelere yerleştir; **negatif** değerler en küçüktür.
2. Pozitifleri birinci bölgeye taşı ve **aynı fonksiyona** çevir ($\cos x = \sin(90^\circ - x)$).
3. Sinüs ve tanjantta büyük açı büyük değer, kosinüs ve kotanjantta büyük açı küçük değer verir.
4. Gerekirse $45^\circ$ eşiğini ve "$1$'den büyük mü?" sorusunu kullan.

## ÖSYM tuzakları

> **Kosinüste sırayı ters kurmak:** $\cos 20^\circ > \cos 70^\circ$'dir. Birinci bölgede açı büyüdükçe kosinüs ve kotanjant **küçülür**.

> **Farklı fonksiyonları açıya bakarak sıralamak:** $\sin 30^\circ$ ile $\cos 50^\circ$'yi "$30 < 50$" diye sıralayamazsın. Önce $\cos 50^\circ = \sin 40^\circ$ yaz: $\sin 30^\circ < \sin 40^\circ$.

> **Radyanı derece sanmak:** $\sin 1$ ile $\sin 1^\circ$ aynı değildir. $\sin 1^\circ \approx 0{,}017$ iken $\sin 1 \approx 0{,}84$'tür.

> **Eksen açısını bölgeye koymak:** $180^\circ$ II. ya da III. bölgede değildir. $\sin 180^\circ = 0$; işareti ne artı ne eksidir.

> **İşareti tek koşuldan okumak:** $\tan x < 0$ yalnız başına II ya da IV. bölge demektir. Bölgeyi kesinleştirmek için ikinci koşul gerekir.

## Kendini dene

### Soru 1
$\tan x < 0$ ve $\cos x > 0$ olduğuna göre $x$ açısı hangi bölgededir?

A) I. bölge
B) II. bölge
C) III. bölge
D) IV. bölge
E) II veya IV. bölge

**Cevap:** D
**Çözüm:** $\tan x < 0$ ise $x$ II ya da IV. bölgededir. $\cos x > 0$ ise I ya da IV. bölgededir. Ortak bölge yalnızca IV'tür. E, ikinci koşulu kullanmadan yalnızca tanjantın işaretine bakmaktır.

### Soru 2
$a = \cos 20^\circ$, $b = \sin 50^\circ$, $c = \cos 80^\circ$ olduğuna göre aşağıdaki sıralamalardan hangisi doğrudur?

A) $a < b < c$
B) $c < b < a$
C) $b < c < a$
D) $c < a < b$
E) $a < c < b$

**Cevap:** B
**Çözüm:** Hepsini sinüse çevir: $a = \cos 20^\circ = \sin 70^\circ$, $c = \cos 80^\circ = \sin 10^\circ$. $\sin 10^\circ < \sin 50^\circ < \sin 70^\circ$, yani $c < b < a$. A, kosinüsleri açıya göre artan sanıp $20 < 50 < 80$ diye sıralamaktır.

### Soru 3
Aşağıdakilerden hangisi pozitiftir?

A) $\sin 200^\circ$
B) $\cos 130^\circ$
C) $\tan 290^\circ$
D) $\cot 100^\circ$
E) $\sec 320^\circ$

**Cevap:** E
**Çözüm:** $320^\circ$ IV. bölgededir; burada $\cos$ pozitif olduğundan $\sec 320^\circ = \frac{1}{\cos 320^\circ}$ de pozitiftir. $200^\circ$ III. bölgede sinüs, $130^\circ$ II. bölgede kosinüs, $290^\circ$ IV. bölgede tanjant, $100^\circ$ II. bölgede kotanjant negatiftir.

## Özet kartı

- $P(\cos\alpha, \sin\alpha)$: kosinüs apsis, sinüs ordinat.
- Pozitif olanlar: I'de hepsi, II'de sin, III'te tan ve cot, IV'te cos. sec cos ile, cosec sin ile aynı işaretli.
- $0^\circ < \alpha < \theta < 90^\circ$ ise $\sin\alpha < \sin\theta$, $\tan\alpha < \tan\theta$; $\cos\alpha > \cos\theta$, $\cot\alpha > \cot\theta$.
- Farklı fonksiyonları sıralamadan önce $\cos x = \sin(90^\circ - x)$ ile aynı fonksiyona çevir.
- $45^\circ$ eşiği: altında $\sin < \cos$ ve $\tan < 1$, üstünde $\sin > \cos$ ve $\tan > 1$.
- Derece işareti yoksa açı radyandır: $1$ radyan $\approx 57^\circ$.

## Sonraki adım

Alıştırmaya geç (aşağıdaki düğme). Sonraki ders **Bir Açının Trigonometrik Değerlerinin Dar Açı Cinsinden Yazılması**: $\sin 150^\circ$ ya da $\cos 240^\circ$ gibi değerleri bulurken önce işareti bu dersteki tablodan alacak, sonra açıyı dar açıya çevireceksin.
