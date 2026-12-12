---
baslik: Sinüs ve Kosinüs Fonksiyonları
ders: ayt-matematik
sure: 25 dk
kaynak: MEBİ Konu Özeti 48f8e6254a
guncelleme: 2026-12-12
---
# Sinüs ve Kosinüs Fonksiyonları

<div class="giris" dir="rtl" lang="ar">

**الدرس ده عن إيه؟** عن الجيب (sinüs) وجيب التمام (kosinüs) لأي زاوية، مش بس الزوايا الحادة (dar açılar) اللي في المثلث القائم. بنعرّفهم من النقطة اللي ضلع النهاية (bitiş kenarı) بتاع الزاوية بيقطع فيها الدايرة الواحدية (birim çember).

- هتعرف إن الإحداثي الأفقي للنقطة دي هو cos والإحداثي الرأسي هو sin.
- هتحفظ قيم الزوايا الخاصة (özel açılar) زي 30° و45° و60° والزوايا اللي على المحاور، وتعرف إشارة sin وcos في كل ربع (bölge).
- هتستخدم القاعدة الأساسية إن مربع sin زائد مربع cos يساوي ١، وتلاقي أكبر وأصغر قيمة لتعبير فيه sin أو cos.

**ليه مهم؟** تقريبًا كل أسئلة المثلثات (trigonometri) في AYT بتبدأ من التعريف ده، وأسئلة «أكبر قيمة» و«مدى القيم» بتيجي كتير.

خد وقتك مع جدول القيم الخاصة، هتحتاجه في كل الدروس الجاية.

</div>

**Bu dersin sonunda:** bir açının sinüs ve kosinüs değerini birim çemberdeki noktasından okuyabilecek, özel açıların değerlerini bölgesine göre doğru işaretle yazabilecek, $\sin^2 x + \cos^2 x = 1$ özdeşliğiyle eksik değeri bulabilecek ve $a + b\sin x$ biçimindeki ifadelerin alabileceği değerleri hesaplayabileceksin.

> **AYT'de yeri:** Trigonometriden her yıl birkaç soru gelir ve hepsi bu dersin tanımlarını kullanır. Doğrudan gelen kalıplar: "$\sin\alpha = \frac{5}{13}$ ve $\alpha$ II. bölgede ise $\cos\alpha$ kaçtır?", "$f(x) = 3 - 2\cos x$ fonksiyonunun en büyük değeri kaçtır?", "$\sin x = \frac{2m - 1}{3}$ eşitliğini sağlayan kaç tam sayı $m$ vardır?" ve özel açıların değerleriyle işlem.

## Önce hatırla

<details><summary>Birim çemberden: $P(a;\ 0{,}6)$ noktası birim çember üzerinde ve II. bölgededir. $a$ kaçtır?</summary>
$a^2 + 0{,}36 = 1$, $a^2 = 0{,}64$, $a = \mp 0{,}8$. II. bölgede apsis negatiftir: $a = -0{,}8$.
</details>

<details><summary>Birim çemberden: Ölçüsü $-270^\circ$ olan açının bitiş kenarı birim çemberi hangi noktada keser?</summary>
Esas ölçü $-270^\circ + 360^\circ = 90^\circ$. Nokta $(0, 1)$. Negatif yönde üç çeyrek tur, pozitif yönde bir çeyrek turla aynı yerde biter.
</details>

## Sinüs ve kosinüsün birim çemberde tanımı

**Örnek.** Bir $\alpha$ dar açısının bitiş kenarı birim çemberi $P(a, b)$ noktasında kessin. $P$'den x eksenine inen dikmenin ayağı $A$ olsun.

![Birim çember ve birinci bölgede P(cos α, sin α) noktası. O'dan P'ye uzunluğu 1 olan kırmızı doğru parçası, x ekseni ile arasında mavi α açısı. P'den x eksenine inen yeşil dikme sin α, O'dan dikme ayağı A'ya kadar olan sarı parça cos α olarak işaretli. Eksenlerde 1 ve −1 noktaları.](gorsel/ayt-matematik/10-02-tanim.svg "Sarı parçanın uzunluğu cos α, yeşil parçanınki sin α. Hipotenüs yarıçaptır, yani 1.")

$POA$ dik üçgeninde hipotenüs $|OP| = 1$. Dik üçgendeki oranlardan:

$$\sin\alpha = \frac{\text{karşı}}{\text{hipotenüs}} = \frac{|PA|}{|OP|} = \frac{b}{1} = b, \qquad \cos\alpha = \frac{\text{komşu}}{\text{hipotenüs}} = \frac{|OA|}{|OP|} = \frac{a}{1} = a$$

Payda $1$ olduğu için oran, kenarın kendisine eşit çıkar. Yani $P(a, b) = P(\cos\alpha, \sin\alpha)$.

**Tanım (bütün açılar için).** Herhangi bir $\alpha$ açısının bitiş kenarı birim çemberi $P$ noktasında kessin. O zaman

$$P = (\cos\alpha,\ \sin\alpha)$$

yani **kosinüs, noktanın apsisi; sinüs, noktanın ordinatıdır.** Bu tanım $90^\circ$'den büyük, negatif ya da radyanla verilen açılarda da çalışır; artık bir dik üçgene gerek yoktur.

**Örnek 2.** Bir $\alpha$ açısının bitiş kenarı birim çemberi $P\left(-\frac{3}{5}, \frac{4}{5}\right)$ noktasında kesiyor. Doğrudan okunur: $\cos\alpha = -\frac{3}{5}$, $\sin\alpha = \frac{4}{5}$. Nokta II. bölgede; kosinüs negatif, sinüs pozitif.

> **Dikkat:** Sıralı ikilide önce $\cos$, sonra $\sin$ gelir: $(\cos\alpha, \sin\alpha)$. Alfabe sırasına bakıp ters yazma.

## Eksen üstündeki açılar

Birim çemberin eksenleri kestiği dört noktayı önceki derste buldun. Bu noktaların apsisi kosinüs, ordinatı sinüstür:

| $\alpha$ | $0^\circ$ | $90^\circ = \frac{\pi}{2}$ | $180^\circ = \pi$ | $270^\circ = \frac{3\pi}{2}$ | $360^\circ = 2\pi$ |
|---|---|---|---|---|---|
| Nokta | $(1, 0)$ | $(0, 1)$ | $(-1, 0)$ | $(0, -1)$ | $(1, 0)$ |
| $\cos\alpha$ | $1$ | $0$ | $-1$ | $0$ | $1$ |
| $\sin\alpha$ | $0$ | $1$ | $0$ | $-1$ | $0$ |

**Örnek.** $4\cos 180^\circ - \sin 270^\circ + 2\sin 0^\circ$ kaçtır?

$$4 \cdot (-1) - (-1) + 2 \cdot 0 = -4 + 1 = -3$$

## Özel açılar: $30^\circ$, $45^\circ$, $60^\circ$

TYT'den bildiğin dik üçgen değerleri, birim çemberde I. bölgedeki noktaları verir: $\cos 30^\circ = \frac{\sqrt{3}}{2}$, $\sin 30^\circ = \frac{1}{2}$ gibi.

![Birim çemberin birinci bölgesi. 30° açısının noktası (√3/2, 1/2), 45° açısının noktası (√2/2, √2/2), 60° açısının noktası (1/2, √3/2) olarak etiketli. Her noktadan x eksenine noktalı dikme iniyor.](gorsel/ayt-matematik/10-02-ozel-acilar.svg "Açı büyüdükçe nokta yukarı ve sola kayar: sinüs artar, kosinüs azalır. 30° ile 60°'nin koordinatları yer değiştirmiştir.")

Öbür bölgelerdeki özel açılar bu üç noktanın **simetrikleridir**. Önceki dersten biliyorsun: bir noktanın eksenlere ve orijine göre simetriği de birim çember üzerindedir ve koordinatlarının yalnızca işareti değişir.

**Örnek.** $150^\circ$, $210^\circ$ ve $330^\circ$'nin sinüs ve kosinüsünü bulalım.

- $150^\circ$ noktası, $30^\circ$ noktasının **y eksenine** göre simetriğidir ($180^\circ - 30^\circ$): $\left(-\frac{\sqrt{3}}{2}, \frac{1}{2}\right)$.
- $210^\circ$ noktası, $30^\circ$ noktasının **orijine** göre simetriğidir ($180^\circ + 30^\circ$): $\left(-\frac{\sqrt{3}}{2}, -\frac{1}{2}\right)$.
- $330^\circ$ noktası, $30^\circ$ noktasının **x eksenine** göre simetriğidir ($360^\circ - 30^\circ$): $\left(\frac{\sqrt{3}}{2}, -\frac{1}{2}\right)$.

![Birim çemberde 30°, 150°, 210° ve 330° açılarının noktaları kesikli bir dikdörtgenin köşeleri olarak işaretli. Koordinatlar: 30° için (√3/2, 1/2), 150° için (−√3/2, 1/2), 210° için (−√3/2, −1/2), 330° için (√3/2, −1/2).](gorsel/ayt-matematik/10-02-aile30.svg "Dört noktanın koordinatları aynı sayılardan oluşur; yalnızca işaretler bölgeye göre değişir.")

Aynı yöntem $45^\circ$ ve $60^\circ$ ailesinde de çalışır. Her ailede koordinatların **mutlak değeri** I. bölgedeki açıyla aynıdır; işaret bölgeden gelir:

| Aile | Açılar | $\lvert\cos\alpha\rvert$ | $\lvert\sin\alpha\rvert$ |
|---|---|---|---|
| $30^\circ$ ailesi | $30^\circ,\ 150^\circ,\ 210^\circ,\ 330^\circ$ | $\frac{\sqrt{3}}{2}$ | $\frac{1}{2}$ |
| $45^\circ$ ailesi | $45^\circ,\ 135^\circ,\ 225^\circ,\ 315^\circ$ | $\frac{\sqrt{2}}{2}$ | $\frac{\sqrt{2}}{2}$ |
| $60^\circ$ ailesi | $60^\circ,\ 120^\circ,\ 240^\circ,\ 300^\circ$ | $\frac{1}{2}$ | $\frac{\sqrt{3}}{2}$ |

Örneğin $\cos 240^\circ$: $60^\circ$ ailesi, mutlak değer $\frac{1}{2}$; $240^\circ$ III. bölgede, kosinüs negatif: $\cos 240^\circ = -\frac{1}{2}$.

Radyanla: $\frac{\pi}{6} = 30^\circ$, $\frac{\pi}{4} = 45^\circ$, $\frac{\pi}{3} = 60^\circ$. Örneğin $\sin\frac{5\pi}{4} = \sin 225^\circ = -\frac{\sqrt{2}}{2}$.

(Herhangi bir açıyı dar açıya indirgeme kuralları ileride ayrı bir derste genelleşecek; burada yalnızca özel açıları simetriyle okuyoruz.)

## Bölgelere göre işaretler

Kosinüs apsis, sinüs ordinat olduğu için işaretler doğrudan koordinatların işaretidir:

| Bölge | Açı aralığı | $\cos\alpha$ | $\sin\alpha$ |
|---|---|---|---|
| I | $0^\circ < \alpha < 90^\circ$ | $+$ | $+$ |
| II | $90^\circ < \alpha < 180^\circ$ | $-$ | $+$ |
| III | $180^\circ < \alpha < 270^\circ$ | $-$ | $-$ |
| IV | $270^\circ < \alpha < 360^\circ$ | $+$ | $-$ |

Kısaca: **sinüs** üst yarıda (I, II) pozitif, **kosinüs** sağ yarıda (I, IV) pozitiftir.

## Esas ölçü aynıysa değerler aynıdır

$\alpha$ ile $\alpha + k \cdot 360^\circ$ ($k \in \mathbb{Z}$) açılarının bitiş kenarları çakışır, birim çemberde aynı noktayı verir. Bu yüzden

$$\sin(\alpha + k \cdot 360^\circ) = \sin\alpha, \qquad \cos(\alpha + k \cdot 360^\circ) = \cos\alpha$$

Radyanla: $\sin(\alpha + 2k\pi) = \sin\alpha$, $\cos(\alpha + 2k\pi) = \cos\alpha$.

**Örnek.**

- $\cos 750^\circ$: $750^\circ = 2 \cdot 360^\circ + 30^\circ$, yani $\cos 750^\circ = \cos 30^\circ = \frac{\sqrt{3}}{2}$.
- $\sin(-300^\circ)$: esas ölçü $-300^\circ + 360^\circ = 60^\circ$, yani $\sin(-300^\circ) = \sin 60^\circ = \frac{\sqrt{3}}{2}$.
- $\sin\frac{13\pi}{6}$: $\frac{13\pi}{6} = 2\pi + \frac{\pi}{6}$, yani $\sin\frac{13\pi}{6} = \sin\frac{\pi}{6} = \frac{1}{2}$.

**Kural.** Büyük ya da negatif açının sinüs veya kosinüsünü sorarlarsa önce esas ölçüyü bul, sonra o açının değerini yaz.

## Temel özdeşlik: $\cos^2\alpha + \sin^2\alpha = 1$

$P(\cos\alpha, \sin\alpha)$ birim çember üzerinde olduğu için $x^2 + y^2 = 1$ denklemini sağlar:

$$\cos^2\alpha + \sin^2\alpha = 1$$

Bu eşitlik **her** $\alpha$ için doğrudur. ($\sin^2\alpha$, $(\sin\alpha)^2$ demektir.)

**Örnek.** $\sin\alpha = \frac{5}{13}$ ve $90^\circ < \alpha < 180^\circ$ ise $\cos\alpha$ kaçtır?

$$\cos^2\alpha = 1 - \frac{25}{169} = \frac{144}{169} \quad\Rightarrow\quad \cos\alpha = \mp\frac{12}{13}$$

$\alpha$ II. bölgede, kosinüs negatif: $\cos\alpha = -\frac{12}{13}$.

**Örnek 2.** $\sin x \ne 0$ olmak üzere $\dfrac{1 - \cos^2 x}{\sin x}$ ifadesini sadeleştir.

$1 - \cos^2 x = \sin^2 x$ olduğundan $\dfrac{\sin^2 x}{\sin x} = \sin x$.

**Kural.** Biri verilirse öteki: $\cos^2\alpha = 1 - \sin^2\alpha$ ya da $\sin^2\alpha = 1 - \cos^2\alpha$; kökün işaretini bölgeden seç. Bir ifadede $\sin^2$ ve $\cos^2$ **aynı açıyla** yan yana geliyorsa toplamlarını $1$ yap.

## Sinüs ve kosinüsün alabileceği değerler

Birim çember üzerindeki noktanın koordinatları $-1$ ile $1$ arasındadır. Bu yüzden her $\alpha \in \mathbb{R}$ için

$$-1 \le \cos\alpha \le 1, \qquad -1 \le \sin\alpha \le 1$$

$\sin\colon \mathbb{R} \to [-1, 1]$ ve $\cos\colon \mathbb{R} \to [-1, 1]$ birer fonksiyondur. Her gerçek sayı bir açı ölçüsü (radyan) olarak düşünülebilir ve her açının bir tek noktası, dolayısıyla tek bir sinüs ve kosinüs değeri vardır.

**Örnek.** $f(x) = 3 - 2\cos x$ fonksiyonunun en büyük ve en küçük değeri kaçtır?

Eşitsizliği adım adım kur:

$$-1 \le \cos x \le 1 \;\xrightarrow{\cdot(-2)}\; -2 \le -2\cos x \le 2 \;\xrightarrow{+3}\; 1 \le 3 - 2\cos x \le 5$$

$-2$ ile çarparken eşitsizlik yön değiştirir. En büyük değer $5$ ($\cos x = -1$ iken), en küçük değer $1$ ($\cos x = 1$ iken).

**Örnek 2.** $\sin x = \dfrac{2m - 1}{3}$ eşitliğini sağlayan bir $x$ gerçek sayısı varsa $m$'nin alabileceği tam sayı değerleri kaç tanedir?

$$-1 \le \frac{2m - 1}{3} \le 1 \;\Rightarrow\; -3 \le 2m - 1 \le 3 \;\Rightarrow\; -2 \le 2m \le 4 \;\Rightarrow\; -1 \le m \le 2$$

Tam sayılar $-1, 0, 1, 2$: **4** tane.

**Örnek 3.** $\sin^2 x$ ise $0$ ile $1$ arasında değer alır: karesi alınan sayı negatif olamaz. $g(x) = 4 - \sin^2 x$ için $3 \le g(x) \le 4$.

## ÖSYM tuzakları

> **Sırayı ters yazmak:** Birim çemberdeki nokta $(\cos\alpha, \sin\alpha)$'dır. Apsis kosinüs, ordinat sinüstür.

> **Bölgede işareti unutmak:** $\cos^2\alpha = \frac{144}{169}$ iki değer verir. $\alpha$ II. bölgedeyse $\cos\alpha$ negatiftir; seçeneklerde hep pozitif olanı da bulunur.

> **Negatif katsayıda yönü çevirmemek:** $-1 \le \cos x \le 1$ eşitsizliğini $-2$ ile çarparken yön değişir: $-2 \le -2\cos x \le 2$.

> **$\sin^2 x$'i $-1$'e indirmek:** $\sin^2 x$ en az $0$'dır. $5 - 2\sin^2 x$ için aralık $[3, 5]$'tir; $[3, 7]$ yazan, $\sin^2 x = -1$ olabilir sanmıştır.

> **Açıyı sayı gibi değerlendirmek:** "$\sin\alpha = \frac{\pi}{3}$ olabilir mi?" $\frac{\pi}{3} \approx 1{,}05 > 1$ olduğu için olamaz. $\frac{\pi}{3}$ bir açıdır, sinüs değeri değil.

> **Farklı açılarda özdeşliği kullanmak:** $\sin^2 20^\circ + \cos^2 20^\circ = 1$ doğrudur ama $\sin^2 20^\circ + \cos^2 70^\circ$ için bu derste öğrendiğin özdeşlik geçerli değildir.

## Kendini dene

### Soru 1
$\cos 1140^\circ$ ifadesinin değeri kaçtır?

A) $-\frac{\sqrt{3}}{2}$
B) $-\frac{1}{2}$
C) $\frac{1}{2}$
D) $\frac{\sqrt{3}}{2}$
E) $1$

**Cevap:** C
**Çözüm:** $1140^\circ = 3 \cdot 360^\circ + 60^\circ$; esas ölçü $60^\circ$ ve $\cos 60^\circ = \frac{1}{2}$. D, $\cos 60^\circ$ yerine $\sin 60^\circ$'yi yazar; E, $1140^\circ$'yi $360^\circ$'nin katı sanır.

### Soru 2
$(3\sin x - \cos x)^2 + (\sin x + 3\cos x)^2$ ifadesinin değeri kaçtır?

A) $4$
B) $8$
C) $9$
D) $10$
E) $16$

**Cevap:** D
**Çözüm:** Açınca $9\sin^2 x - 6\sin x\cos x + \cos^2 x + \sin^2 x + 6\sin x\cos x + 9\cos^2 x = 10\sin^2 x + 10\cos^2 x = 10$. Karma terimler birbirini götürür. Kareleri açmadan $3^2 - 1^2$ gibi işlemler yapan $8$ bulur.

### Soru 3
$f(x) = 5 + 3\sin x$ fonksiyonunun alabileceği tam sayı değerleri kaç tanedir?

A) $6$
B) $7$
C) $8$
D) $9$
E) $10$

**Cevap:** B
**Çözüm:** $-1 \le \sin x \le 1$ ise $-3 \le 3\sin x \le 3$ ve $2 \le f(x) \le 8$. Tam sayılar $2, 3, \dots, 8$: $8 - 2 + 1 = 7$ tane. Uçları saymayan ya da $8 - 2 = 6$ yapan A'yı seçer.

## Özet kartı

- Birim çemberde açının noktası $(\cos\alpha, \sin\alpha)$: kosinüs apsis, sinüs ordinat.
- $0^\circ, 90^\circ, 180^\circ, 270^\circ$: $\cos$ sırasıyla $1, 0, -1, 0$; $\sin$ sırasıyla $0, 1, 0, -1$.
- Özel açılarda mutlak değer I. bölgedeki ($30^\circ, 45^\circ, 60^\circ$) açıdan, işaret bölgeden gelir.
- Sinüs I ve II'de, kosinüs I ve IV'te pozitif.
- $\sin(\alpha + k \cdot 360^\circ) = \sin\alpha$; kosinüs de aynı. $\cos^2\alpha + \sin^2\alpha = 1$.
- $-1 \le \sin\alpha, \cos\alpha \le 1$; $0 \le \sin^2\alpha \le 1$; negatif katsayıyla çarparken eşitsizlik yön değiştirir.

## Sonraki adım

Alıştırmaya geç (aşağıdaki düğme). Sonraki ders **Tanjant ve Kotanjant Fonksiyonları**: bu iki fonksiyon, sinüs ve kosinüsün oranıyla tanımlanır ($\tan\alpha = \frac{\sin\alpha}{\cos\alpha}$). Bugün öğrendiğin özel açı değerleri ve bölge işaretleri orada da aynen kullanılacak.
