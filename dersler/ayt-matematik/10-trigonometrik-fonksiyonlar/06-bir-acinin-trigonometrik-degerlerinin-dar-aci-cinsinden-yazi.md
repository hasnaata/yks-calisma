---
baslik: Bir Açının Trigonometrik Değerlerinin Dar Açı Cinsinden Yazılması
ders: ayt-matematik
sure: 25 dk
kaynak: MEBİ Konu Özeti 438a95cf74
guncelleme: 2026-12-12
---
# Bir Açının Trigonometrik Değerlerinin Dar Açı Cinsinden Yazılması

<div class="giris" dir="rtl" lang="ar">

**الدرس ده عن إيه؟** إزاي تحسب الجيب (sinüs) أو جيب التمام (kosinüs) لزاوية أكبر من 90° زي 150° أو 240°، عن طريق إنك ترجّعها لزاوية حادة (dar açı).

- هتعرف إن النقط على دايرة الوحدة (birim çember) متماثلة (simetrik)، فالقيمة بتفضل هي هي وبيتغير بس الإشارة.
- هتتعلم القاعدة: لو كتبت الزاوية بـ 180° أو 360° الدالة بتفضل زي ما هي، ولو كتبتها بـ 90° أو 270° الدالة بتتبدل (الجيب مع جيب التمام، والظل (tanjant) مع ظل التمام (kotanjant)).
- هتطبّق ده على الزوايا السالبة (negatif açılar)، وعلى زوايا المثلث لأن مجموعها 180°.

**ليه مهم؟** تقريبًا كل سؤال مثلثات في AYT محتاج الخطوة دي، سواء حساب قيمة أو تبسيط تعبير.

الطريقة خطوتين بس: الإشارة الأول، وبعدين الدالة. ركّز عليهم وهتمشي معاك في كل المسائل.

</div>

**Bu dersin sonunda:** $90^\circ$'den büyük ya da negatif bir açının sinüs, kosinüs, tanjant ve kotanjant değerini, işaretini bölgeden alıp dar açının değerine çevirerek bulabileceksin.

> **AYT'de yeri:** "$\sin 150^\circ + \cos 240^\circ$ kaçtır?", "$\dfrac{\sin(\pi - x)}{\cos(\frac{\pi}{2} + x)}$ ifadesinin eşiti nedir?", "$\sin 20^\circ = a$ ise $\cos 110^\circ$ nedir?" ve "ABC üçgeninde $\cos(A + B)$'nin eşiti nedir?" gibi sorular gelir. Kosinüs teoremi ve trigonometrik denklemlerde de bu dönüşümler her adımda kullanılır.

## Önce hatırla

<details><summary>Sıralama ve işaret dersinden: $\cos 250^\circ$ pozitif mi, negatif mi?</summary>
$180^\circ < 250^\circ < 270^\circ$, açı III. bölgededir. Bu bölgede noktanın apsisi negatiftir: $\cos 250^\circ < 0$. III. bölgede yalnızca tanjant ve kotanjant pozitiftir.
</details>

<details><summary>Sıralama ve işaret dersinden: $\sin 40^\circ$ mı büyük, $\cos 40^\circ$ mı?</summary>
$\cos 40^\circ = \sin 50^\circ$ ve birinci bölgede sinüs artandır: $\sin 40^\circ < \sin 50^\circ = \cos 40^\circ$. Kısa yol: $45^\circ$'nin altında $\sin x < \cos x$. Bu derste kullanacağın $\cos x = \sin(90^\circ - x)$ bağıntısı, aslında $90^\circ$ ile yazılan dönüşümlerin ilk örneğidir.
</details>

## Simetrik noktalar: değer aynı, işaret farklı

**Örnek.** $\sin 150^\circ$ ve $\cos 150^\circ$ kaçtır?

$150^\circ = 180^\circ - 30^\circ$. Birim çemberde $150^\circ$'nin noktası, $30^\circ$'nin noktasının y eksenine göre simetriğidir. Simetrikte ordinat aynı kalır, apsis işaret değiştirir:

$$\sin 150^\circ = \sin 30^\circ = \frac{1}{2}, \qquad \cos 150^\circ = -\cos 30^\circ = -\frac{\sqrt{3}}{2}$$

![Birim çember. Birinci bölgedeki yeşil nokta α açısında, koordinatları cos α ve sin α. Sarı nokta 180° − α'da, koordinatları eksi cos α ve sin α. Kırmızı nokta 180° + α'da, koordinatları eksi cos α ve eksi sin α. Mavi nokta 360° − α'da, koordinatları cos α ve eksi sin α. Dört nokta kesikli bir dikdörtgenin köşeleri; her biri x ekseniyle α kadar açı yapıyor.](gorsel/ayt-matematik/10-06-simetri.svg "Dört noktanın koordinatları aynı iki sayıdan oluşur; yalnızca işaretler değişir. İşareti bölge belirler.")

$\alpha$ dar açı olmak üzere $180^\circ - \alpha$, $180^\circ + \alpha$ ve $360^\circ - \alpha$ açılarının noktaları, $\alpha$'nın noktasının y eksenine, orijine ve x eksenine göre simetrikleridir. Koordinatlar hep $\cos\alpha$ ve $\sin\alpha$'dan oluşur; **fonksiyon değişmez**, yalnızca **işaret** değişebilir.

**Kural ($\pi \mp \alpha$ ve $2\pi \mp \alpha$).** Önce açının bulunduğu bölgeye göre işareti yaz, sonra **fonksiyonu değiştirmeden** $\alpha$ türünden yaz.

| | $\pi - \alpha$ (II. bölge) | $\pi + \alpha$ (III. bölge) | $2\pi - \alpha$ (IV. bölge) |
|---|---|---|---|
| $\sin$ | $\sin\alpha$ | $-\sin\alpha$ | $-\sin\alpha$ |
| $\cos$ | $-\cos\alpha$ | $-\cos\alpha$ | $\cos\alpha$ |
| $\tan$ | $-\tan\alpha$ | $\tan\alpha$ | $-\tan\alpha$ |
| $\cot$ | $-\cot\alpha$ | $\cot\alpha$ | $-\cot\alpha$ |

Tabloyu ezberlemen gerekmez: her hücre "bölgedeki işaret + aynı fonksiyon"dur. Örneğin $\tan(\pi + \alpha)$: III. bölgede tanjant pozitif, sonuç $+\tan\alpha$.

**Örnek 2.** $\cos 240^\circ = \cos(180^\circ + 60^\circ)$. III. bölgede kosinüs negatif: $\cos 240^\circ = -\cos 60^\circ = -\frac{1}{2}$.

**Örnek 3.** $\tan 315^\circ = \tan(360^\circ - 45^\circ)$. IV. bölgede tanjant negatif: $\tan 315^\circ = -\tan 45^\circ = -1$.

## Dik eksenle yazmak: fonksiyon değişir

**Örnek.** $\sin 120^\circ$'yi $120^\circ = 90^\circ + 30^\circ$ diye yazalım.

$P$ noktası $\alpha$ açısındayken onu $90^\circ$ döndürünce $Q$ noktası $90^\circ + \alpha$ açısına gelir. İki dik üçgen eştir ama kenarlar yer değiştirmiştir: $P$'nin yatay kenarı $\cos\alpha$ iken $Q$'nun dikey kenarı $\cos\alpha$ olur.

![Birim çemberin üst yarısı. Yeşil P noktası α açısında, dik üçgeninin yatay kenarı cos α, dikey kenarı sin α. P 90° döndürülerek kırmızı Q noktası elde edilmiş; Q'nun dik üçgeninde yatay kenar sin α (sol tarafta), dikey kenar cos α. P(cos α, sin α), Q(−sin α, cos α).](gorsel/ayt-matematik/10-06-dondurme.svg "90° dönünce sinüs ile kosinüsün yeri değişir; Q sol tarafta olduğu için apsisi negatiftir.")

$Q$'nun koordinatları $(-\sin\alpha, \cos\alpha)$:

$$\sin(90^\circ + \alpha) = \cos\alpha, \qquad \cos(90^\circ + \alpha) = -\sin\alpha$$

Öyleyse $\sin 120^\circ = \cos 30^\circ = \frac{\sqrt{3}}{2}$. Kontrol: $120^\circ = 180^\circ - 60^\circ$ yolundan da $\sin 120^\circ = \sin 60^\circ = \frac{\sqrt{3}}{2}$ bulunur. İki yol hep aynı sonucu verir.

**Kural ($\frac{\pi}{2} \mp \alpha$ ve $\frac{3\pi}{2} \mp \alpha$).** Önce açının bulunduğu bölgeye göre işareti yaz, sonra **fonksiyonu değiştirerek** $\alpha$ türünden yaz:

$$\sin \leftrightarrow \cos, \qquad \tan \leftrightarrow \cot, \qquad \sec \leftrightarrow \operatorname{cosec}$$

| | $\frac{\pi}{2} - \alpha$ (I) | $\frac{\pi}{2} + \alpha$ (II) | $\frac{3\pi}{2} - \alpha$ (III) | $\frac{3\pi}{2} + \alpha$ (IV) |
|---|---|---|---|---|
| $\sin$ | $\cos\alpha$ | $\cos\alpha$ | $-\cos\alpha$ | $-\cos\alpha$ |
| $\cos$ | $\sin\alpha$ | $-\sin\alpha$ | $-\sin\alpha$ | $\sin\alpha$ |
| $\tan$ | $\cot\alpha$ | $-\cot\alpha$ | $\cot\alpha$ | $-\cot\alpha$ |
| $\cot$ | $\tan\alpha$ | $-\tan\alpha$ | $\tan\alpha$ | $-\tan\alpha$ |

**Dikkat:** İşaret, **verilen** fonksiyonun **verilen** açıdaki işaretidir; dönüşümden sonra gelen fonksiyonun işareti değil. $\cos(90^\circ + \alpha)$: açı II. bölgede, orada **kosinüs** negatif; sonuç $-\sin\alpha$.

**Örnek 2.** $\tan 250^\circ = \tan(270^\circ - 20^\circ)$. III. bölgede tanjant pozitif, fonksiyon değişir: $\tan 250^\circ = \cot 20^\circ$.

![Karar şeması: 90°'den büyük açı; önce bölgeyi bul ve işareti koy. Sonra açı hangi eksenle yazıldı? 180° ya da 360° ile yazıldıysa fonksiyon aynı kalır; 90° ya da 270° ile yazıldıysa fonksiyon değişir. Son adım: dar açının değerini yaz.](gorsel/ayt-matematik/10-06-karar.svg "Her açıyı iki yoldan yazabilirsin; ikisi de aynı sonucu verir. Yatay eksen (180°, 360°) fonksiyonu korur, dikey eksen (90°, 270°) değiştirir.")

## Negatif açılar ve 360°'den büyük açılar

**Örnek.** $\cos(-60^\circ)$ ve $\sin(-30^\circ)$ kaçtır?

$-\alpha$ açısı, saat yönünde $\alpha$ kadar dönmektir; noktası $360^\circ - \alpha$ ile aynıdır (IV. bölge). Apsis aynı kalır, ordinat işaret değiştirir:

$$\sin(-\alpha) = -\sin\alpha, \quad \cos(-\alpha) = \cos\alpha, \quad \tan(-\alpha) = -\tan\alpha, \quad \cot(-\alpha) = -\cot\alpha$$

Buna göre $\cos(-60^\circ) = \cos 60^\circ = \frac{1}{2}$ ve $\sin(-30^\circ) = -\frac{1}{2}$.

$360^\circ$ eklemek ya da çıkarmak noktayı değiştirmez; bir tam tur dönülüp aynı yere gelinir. Büyük açıda önce $360^\circ$'nin katlarını at.

**Örnek 2.** $\cos 480^\circ = \cos(480^\circ - 360^\circ) = \cos 120^\circ = \cos(180^\circ - 60^\circ) = -\cos 60^\circ = -\frac{1}{2}$.

**Örnek 3.** $\sin(-210^\circ) = -\sin 210^\circ = -\sin(180^\circ + 30^\circ) = -(-\sin 30^\circ) = \frac{1}{2}$.

## Üçgende açılar

Bir $ABC$ üçgeninde $A + B + C = 180^\circ$ olduğundan $A + B = 180^\circ - C$:

$$\sin(A + B) = \sin C, \qquad \cos(A + B) = -\cos C, \qquad \tan(A + B) = -\tan C$$

Aynı nedenle bir dış açının sinüsü iç açının sinüsüne eşittir, kosinüsü ise iç açının kosinüsünün ters işaretlisidir.

**Örnek.** Bir $ABC$ üçgeninde $\cos(A + B) = \frac{1}{2}$ ise $C$ kaç derecedir?

$\cos(A + B) = -\cos C$, yani $\cos C = -\frac{1}{2}$. Üçgen açısı $0^\circ$ ile $180^\circ$ arasında; kosinüsü negatif olan açı geniştir: $C = 180^\circ - 60^\circ = 120^\circ$.

## İfade sadeleştirme

**Örnek.** $\dfrac{\sin(\pi - x) \cdot \cos(\frac{3\pi}{2} + x)}{\cos(\frac{\pi}{2} - x) \cdot \sin(\pi + x)}$ ifadesini sadeleştirelim ($x$ dar açı gibi düşün).

- $\sin(\pi - x)$: II. bölge, sinüs $+$, fonksiyon aynı: $\sin x$.
- $\cos(\frac{3\pi}{2} + x)$: IV. bölge, kosinüs $+$, fonksiyon değişir: $\sin x$.
- $\cos(\frac{\pi}{2} - x)$: I. bölge, $+$, fonksiyon değişir: $\sin x$.
- $\sin(\pi + x)$: III. bölge, sinüs $-$, fonksiyon aynı: $-\sin x$.

$$\frac{\sin x \cdot \sin x}{\sin x \cdot (-\sin x)} = -1$$

Bu dönüşümler her $x$ için doğrudur; $x$'i dar açı gibi düşünmek yalnızca işareti kolay bulmak içindir.

## ÖSYM tuzakları

> **İşareti yeni fonksiyondan almak:** $\cos(90^\circ + \alpha)$'da sonuç $\sin$ olduğu için "$\sin$ II. bölgede pozitif" deyip $+\sin\alpha$ yazmak yanlıştır. İşaret, verilen $\cos$'un II. bölgedeki işaretidir: $-\sin\alpha$.

> **180° ile yazıp fonksiyonu değiştirmek:** $\sin(180^\circ - 30^\circ) = \sin 30^\circ$'dir, $\cos 30^\circ$ değil. Fonksiyon yalnızca $90^\circ$ ve $270^\circ$ ile yazıldığında değişir.

> **Negatif açıda kosinüse eksi koymak:** $\cos(-x) = \cos x$. Eksi, sinüs, tanjant ve kotanjanttan dışarı çıkar; kosinüsten çıkmaz.

> **Üçgende $\cos(A + B) = \cos C$ sanmak:** $A + B = 180^\circ - C$ olduğundan $\cos(A + B) = -\cos C$'dir. Sinüste işaret değişmez, kosinüs ve tanjantta değişir.

> **Büyük açıyı turlardan arındırmamak:** $\sin 750^\circ$ için önce $750^\circ - 720^\circ = 30^\circ$; sonuç $\frac{1}{2}$.

## Kendini dene

### Soru 1
$\sin 135^\circ + \cos 225^\circ + \tan 300^\circ$ toplamı kaçtır?

A) $-\sqrt{3}$
B) $-1$
C) $0$
D) $1$
E) $\sqrt{3}$

**Cevap:** A
**Çözüm:** $\sin 135^\circ = \sin 45^\circ = \frac{\sqrt{2}}{2}$; $\cos 225^\circ = -\cos 45^\circ = -\frac{\sqrt{2}}{2}$ (III. bölge); $\tan 300^\circ = -\tan 60^\circ = -\sqrt{3}$ (IV. bölge). Toplam $-\sqrt{3}$. E, IV. bölgede tanjantın işaretini pozitif almaktır.

### Soru 2
$\sin\left(x - \frac{\pi}{2}\right)$ ifadesinin eşiti aşağıdakilerden hangisidir?

A) $-\sin x$
B) $-\cos x$
C) $\cos x$
D) $-\tan x$
E) $\sin x$

**Cevap:** B
**Çözüm:** Sinüste eksi dışarı çıkar: $\sin\left(x - \frac{\pi}{2}\right) = -\sin\left(\frac{\pi}{2} - x\right)$. $\frac{\pi}{2} - x$ I. bölgededir, sinüs pozitiftir; $\frac{\pi}{2}$ ile yazıldığı için fonksiyon değişir: $\sin\left(\frac{\pi}{2} - x\right) = \cos x$. Sonuç $-\cos x$. C, negatif açıdan gelen eksiyi unutmaktır; A, fonksiyonu değiştirmeyi unutmaktır.

### Soru 3
Bir $ABC$ üçgeninde $C \ne 90^\circ$ olmak üzere

$$\frac{\sin(A + B)}{\sin C} + \frac{\cos(A + B)}{\cos C}$$

ifadesinin değeri kaçtır?

A) $-2$
B) $-1$
C) $0$
D) $1$
E) $2$

**Cevap:** C
**Çözüm:** $A + B = 180^\circ - C$ olduğundan $\sin(A + B) = \sin C$ ve $\cos(A + B) = -\cos C$. İfade $1 + (-1) = 0$. E, kosinüste de işaretin değişmediğini sanmaktır.

## Özet kartı

- Önce işaret: açının bölgesine göre, **verilen** fonksiyonun işareti.
- $180^\circ \mp \alpha$, $360^\circ \mp \alpha$: fonksiyon aynı kalır.
- $90^\circ \mp \alpha$, $270^\circ \mp \alpha$: fonksiyon değişir ($\sin \leftrightarrow \cos$, $\tan \leftrightarrow \cot$, $\sec \leftrightarrow \operatorname{cosec}$).
- $\cos(-x) = \cos x$; $\sin$, $\tan$, $\cot$ için $f(-x) = -f(x)$.
- $360^\circ$'nin katlarını atmak değeri değiştirmez.
- Üçgende: $\sin(A + B) = \sin C$, $\cos(A + B) = -\cos C$, $\tan(A + B) = -\tan C$.

## Sonraki adım

Alıştırmaya geç (aşağıdaki düğme). Sonraki ders **Kosinüs Teoremi**: geniş açılı üçgende $\cos 120^\circ = -\frac{1}{2}$ gibi değerleri bu dersteki yolla bulup kenar hesabında kullanacaksın.
