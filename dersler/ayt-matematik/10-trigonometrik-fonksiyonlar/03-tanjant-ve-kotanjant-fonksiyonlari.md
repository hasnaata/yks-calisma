---
baslik: Tanjant ve Kotanjant Fonksiyonları
ders: ayt-matematik
sure: 25 dk
kaynak: MEBİ Konu Özeti 4129c36f71
guncelleme: 2026-12-12
---
# Tanjant ve Kotanjant Fonksiyonları

<div class="giris" dir="rtl" lang="ar">

**الدرس ده عن إيه؟** عن دالة الظل (tanjant) ودالة ظل التمام (kotanjant)، وإزاي نقراهم على دايرة الوحدة (birim çember) لأي زاوية، مش بس الزوايا الحادة.

- هتعرف إن محور الظل (tanjant ekseni) هو الخط الرأسي اللي بيلمس الدايرة من اليمين، ومحور ظل التمام (kotanjant ekseni) هو الخط الأفقي اللي بيلمسها من فوق.
- هتتعلم إن الظل هو الجيب (sinüs) على جيب التمام (kosinüs)، وإن حاصل ضرب الظل في ظل التمام بيساوي واحد.
- هتعرف الزوايا اللي الدالتين مش معرّفين عندها (tanımsız)، وإن قيمهم ممكن تبقى أي عدد حقيقي.

**ليه مهم؟** في AYT بييجي سؤال إنك تحسب الظل من نسبة تانية وتحط الإشارة صح حسب الربع (bölge)، أو تلاقي القيم اللي بتخلّي الدالة مش معرّفة.

خد الدرس خطوة خطوة، كل قاعدة قبلها مثال محلول.

</div>

**Bu dersin sonunda:** her açının tanjantını ve kotanjantını birim çemberdeki eksenlerden okuyabilecek, biri verilen oranlardan diğerlerini doğru işaretle bulabilecek ve bu fonksiyonları tanımsız yapan değerleri hesaplayabileceksin.

> **AYT'de yeri:** "$\alpha$ 3. bölgede ve $\tan\alpha = \frac{3}{4}$ ise $\sin\alpha$ kaçtır?" gibi işaret soruları, "$f(x) = \tan(3x - \frac{\pi}{4})$ fonksiyonunu tanımsız yapan $x$ değerleri" gibi tanım kümesi soruları ve $\tan x \cdot \cot x = 1$ ile sadeleştirme soruları gelir. Birim çember şekli verilip $x = 1$ ya da $y = 1$ doğrusu üzerindeki bir uzunluktan oran istenen sorular da sık görülür.

## Önce hatırla

<details><summary>Geçen dersten: $\alpha$ 2. bölgede bir açı ve $\sin\alpha = \frac{3}{5}$ ise $\cos\alpha$ kaçtır?</summary>
$\cos^2\alpha = 1 - \frac{9}{25} = \frac{16}{25}$. 2. bölgede kosinüs (apsis) negatiftir: $\cos\alpha = -\frac{4}{5}$. Açının birim çemberdeki noktası $P\left(-\frac{4}{5}, \frac{3}{5}\right)$'tir.
</details>

<details><summary>Geçen dersten: $f(x) = 2 - 3\cos x$ fonksiyonunun görüntü kümesi nedir?</summary>
$-1 \le \cos x \le 1$ olduğundan $-3 \le -3\cos x \le 3$, yani $-1 \le 2 - 3\cos x \le 5$. Görüntü kümesi $[-1, 5]$'tir. Bugün göreceğin tanjantın böyle bir sınırı yoktur.
</details>

## 1. Tanjant ekseni: $x = 1$ doğrusu

Geçen derste birim çember üzerindeki noktayı $P(\cos\alpha, \sin\alpha)$ diye yazdık. Şimdi bu noktadan geçen $OP$ doğrusunu kullanacağız. Birim çembere $A(1, 0)$ noktasında teğet olan $x = 1$ doğrusuna **tanjant ekseni** denir.

**Örnek.** $\alpha = 135^\circ \left(\frac{3\pi}{4}\right)$ olsun. $OP$ doğrusu tanjant eksenini nerede keser?

![İki birim çember yan yana. Solda α = 40 derece, P 1. bölgede, OP ışını x = 1 doğrusunu A'nın üstündeki B noktasında kesiyor; AB mavi ve tan α ile gösterilmiş. Sağda α = 135 derece, P 2. bölgede; OP doğrusunun O'dan geçen kesikli uzantısı x = 1 doğrusunu A'nın altındaki B(1, −1) noktasında kesiyor.](gorsel/ayt-matematik/10-03-tanjant-ekseni.svg "B noktası A'nın üstündeyse tanjant pozitif, altındaysa negatiftir. 2. bölgede ışın x = 1 doğrusuna gitmez; O'dan geçen kesikli uzantısı keser.")

1. $P(\cos 135^\circ, \sin 135^\circ) = \left(-\frac{\sqrt{2}}{2}, \frac{\sqrt{2}}{2}\right)$.
2. $[OP$ ışını sola doğru gider, $x = 1$ doğrusuna hiç ulaşmaz. Ama $OP$ **doğrusu** $O$'dan geçip öbür yöne uzar (şekildeki kesikli çizgi).
3. $OP$ doğrusunun eğimi $\frac{\sin\alpha}{\cos\alpha} = \frac{\sqrt{2}/2}{-\sqrt{2}/2} = -1$, denklemi $y = -x$. $x = 1$ için $y = -1$: kesişim $B(1, -1)$.

Yani $\tan 135^\circ = -1$. $B$ noktası $A$'nın **altında** olduğu için tanjant negatiftir.

**Kural.** $OP$ doğrusu (gerekirse $O$'dan geçen uzantısı) tanjant eksenini $B(1, \tan\alpha)$ noktasında keser. $\tan\alpha$, $B$'nin **ordinatıdır**:

$$\tan\alpha = \frac{\sin\alpha}{\cos\alpha}, \qquad |AB| = |\tan\alpha|$$

$B$, $A$'nın üstündeyse $\tan\alpha > 0$; altındaysa $\tan\alpha < 0$. Formülün nedeni basittir: $B$, eğimi $\frac{\sin\alpha}{\cos\alpha}$ olan ve orijinden geçen doğrunun üzerindedir ve apsisi $1$'dir.

> **Not:** $|AB| = \tan\alpha$ yazımı yalnızca $\tan\alpha \ge 0$ iken (1. ve 3. bölge) doğrudur; uzunluk negatif olamaz. Doğrusu: $B$'nin ordinatı $\tan\alpha$, uzunluk $|AB| = |\tan\alpha|$.

## 2. Kotanjant ekseni: $y = 1$ doğrusu

Birim çembere $D(0, 1)$ noktasında teğet olan $y = 1$ doğrusuna **kotanjant ekseni** denir.

**Örnek.** $\alpha = 120^\circ \left(\frac{2\pi}{3}\right)$ için $OP$ doğrusunun iki eksenle kesişim noktalarını bulalım.

![Birim çember, x = 1 doğrusu kırmızı, y = 1 doğrusu sarı. α = 120 derece; P 2. bölgede. OP ışını y = 1 doğrusunu D'nin solundaki C noktasında kesiyor; DC mavi ve cot α ile gösterilmiş. OP doğrusunun kesikli uzantısı x = 1 doğrusunu B(1, −√3) noktasında kesiyor; AB kırmızı ve tan α ile gösterilmiş.](gorsel/ayt-matematik/10-03-kotanjant-ekseni.svg "C noktası D'nin solunda: kotanjant negatif. B noktası A'nın altında: tanjant negatif. İki eksen aynı doğruyla okunur.")

1. $P\left(-\frac{1}{2}, \frac{\sqrt{3}}{2}\right)$; $OP$ doğrusunun eğimi $\frac{\sqrt{3}/2}{-1/2} = -\sqrt{3}$, denklemi $y = -\sqrt{3}\,x$.
2. Kotanjant ekseni $y = 1$: $1 = -\sqrt{3}\,x \Rightarrow x = -\frac{1}{\sqrt{3}} = -\frac{\sqrt{3}}{3}$. Kesişim $C\left(-\frac{\sqrt{3}}{3}, 1\right)$.
3. Tanjant ekseni $x = 1$: $y = -\sqrt{3}$. Kesişim $B(1, -\sqrt{3})$.

Yani $\cot 120^\circ = -\frac{\sqrt{3}}{3}$ ve $\tan 120^\circ = -\sqrt{3}$. Çarpımları: $\left(-\frac{\sqrt{3}}{3}\right)(-\sqrt{3}) = 1$.

**Kural.** $OP$ doğrusu kotanjant eksenini $C(\cot\alpha, 1)$ noktasında keser. $\cot\alpha$, $C$'nin **apsisidir**: $C$, $D$'nin sağındaysa pozitif, solundaysa negatiftir; $|DC| = |\cot\alpha|$.

$$\cot\alpha = \frac{\cos\alpha}{\sin\alpha}, \qquad \tan\alpha \cdot \cot\alpha = 1$$

Çarpım kuralı, ikisinin de tanımlı olduğu her açı için geçerlidir. Bu yüzden $\cot\alpha = \frac{1}{\tan\alpha}$ diye de yazılır.

**Kural (işaret).** Tanjant ve kotanjant, sinüs ile kosinüsün bölümü olduğu için işaretleri aynıdır: ikisi aynı işaretliyse pozitif, farklı işaretliyse negatif.

| Bölge | 1. | 2. | 3. | 4. |
|---|---|---|---|---|
| $\tan\alpha$, $\cot\alpha$ | $+$ | $-$ | $+$ | $-$ |

## 3. Tanım kümesi ve görüntü kümesi

**Örnek.** $\tan 90^\circ$ ve $\cot 0^\circ$ kaçtır?

- $\alpha = 90^\circ$ iken $OP$ doğrusu $y$ eksenidir. $y$ ekseni $x = 1$ doğrusuna paraleldir, onu hiç kesmez: $B$ noktası yoktur. Formülle de: $\tan 90^\circ = \frac{1}{0}$ tanımsız.
- $\alpha = 0^\circ$ iken $OP$ doğrusu $x$ eksenidir ve $y = 1$ doğrusuna paraleldir: $\cot 0^\circ = \frac{1}{0}$ tanımsız.
- Buna karşılık $\cot 90^\circ = \frac{0}{1} = 0$ ve $\tan 0^\circ = 0$'dır.

**Kural.** Tanjant, $\cos x = 0$ olan yerlerde; kotanjant, $\sin x = 0$ olan yerlerde tanımsızdır:

$$\tan\colon \mathbb{R} - \left\{x \;\middle|\; x = \frac{\pi}{2} + k\pi,\ k \in \mathbb{Z}\right\} \to \mathbb{R}, \qquad f(x) = \tan x$$

$$\cot\colon \mathbb{R} - \left\{x \mid x = k\pi,\ k \in \mathbb{Z}\right\} \to \mathbb{R}, \qquad f(x) = \cot x$$

İkisinin de **görüntü kümesi $\mathbb{R}$**'dir: $OP$ doğrusu döndükçe $B$ noktası $x = 1$ doğrusunun her yerine ulaşır. Sinüs ve kosinüs $[-1, 1]$ aralığında kalır; tanjant ve kotanjant istediği kadar büyük ya da küçük olabilir.

| $x$ | $0$ | $\frac{\pi}{6}$ | $\frac{\pi}{4}$ | $\frac{\pi}{3}$ | $\frac{\pi}{2}$ | $\pi$ | $\frac{3\pi}{2}$ |
|---|---|---|---|---|---|---|---|
| $\tan x$ | $0$ | $\frac{\sqrt{3}}{3}$ | $1$ | $\sqrt{3}$ | tanımsız | $0$ | tanımsız |
| $\cot x$ | tanımsız | $\sqrt{3}$ | $1$ | $\frac{\sqrt{3}}{3}$ | $0$ | tanımsız | $0$ |

**Örnek 2.** $f(x) = \tan\left(x - \frac{\pi}{6}\right)$ fonksiyonunu tanımsız yapan en küçük pozitif $x$ değeri kaçtır?

Parantezin içi tanjantın tanımsız olduğu bir değere eşit olmalı:

$$x - \frac{\pi}{6} = \frac{\pi}{2} + k\pi \quad\Rightarrow\quad x = \frac{2\pi}{3} + k\pi$$

$k = 0$ için $x = \frac{2\pi}{3}$; $k = -1$ için $x = -\frac{\pi}{3}$ (negatif). En küçük pozitif değer $\frac{2\pi}{3}$'tür.

**Kural.** $\tan(ax + b)$ için $ax + b = \frac{\pi}{2} + k\pi$, $\cot(ax + b)$ için $ax + b = k\pi$ denklemini $x$'e göre çöz. Bir aralık verildiyse $k = 0, 1, 2, \dots$ ve $k = -1, -2, \dots$ değerlerini dene, aralığa düşenleri al.

## 4. Bir oran verilince ötekileri bulmak

**Örnek.** $\pi < \alpha < \frac{3\pi}{2}$ ve $\tan\alpha = \frac{3}{4}$ ise $\sin\alpha$, $\cos\alpha$ ve $\cot\alpha$ kaçtır?

1. İşareti şimdilik unut, dar açılı bir dik üçgen çiz: karşı dik kenar $3$, komşu dik kenar $4$.
2. Pisagor: hipotenüs $\sqrt{9 + 16} = 5$. Sayılar: $\frac{3}{5}$, $\frac{4}{5}$.
3. $\alpha$ 3. bölgede: sinüs ve kosinüs negatif, tanjant ve kotanjant pozitif.
4. $\sin\alpha = -\frac{3}{5}$, $\cos\alpha = -\frac{4}{5}$, $\cot\alpha = \frac{4}{3}$.

Kontrol: $\frac{\sin\alpha}{\cos\alpha} = \frac{-3/5}{-4/5} = \frac{3}{4}$. Tutuyor.

![Akış şeması: Bir oran ve bölge verildi; dar açılı dik üçgen çiz, işaretsiz sayılarla; eksik kenar Pisagor ile; işareti bölgeden koy; sin ve cos yaz; tan eşittir sin bölü cos, cot eşittir 1 bölü tan.](gorsel/ayt-matematik/10-03-adimlar.svg "Sayıları dik üçgen, işaretleri bölge verir. İşareti en sonda değil, sin ve cos yazılırken koy.")

**Örnek 2.** $\frac{3\pi}{2} < \alpha < 2\pi$ ve $\sin\alpha = -\frac{5}{13}$ ise: üçgen $5$, $12$, $13$; 4. bölgede kosinüs pozitif. $\cos\alpha = \frac{12}{13}$, $\tan\alpha = -\frac{5}{12}$, $\cot\alpha = -\frac{12}{5}$.

### Sadeleştirme: $\tan x + \cot x$

**Örnek 3.** $\tan x + \cot x = 4$ ise $\sin x \cdot \cos x$ kaçtır?

Her şeyi sinüs ve kosinüse çevir, paydaları eşitle:

$$\tan x + \cot x = \frac{\sin x}{\cos x} + \frac{\cos x}{\sin x} = \frac{\sin^2 x + \cos^2 x}{\sin x \cos x} = \frac{1}{\sin x \cos x}$$

$\frac{1}{\sin x \cos x} = 4$ ise $\sin x \cos x = \frac{1}{4}$.

**Kural.** Tanjant ve kotanjant içeren bir ifadede takılırsan iki yol var: ya $\tan x = \frac{\sin x}{\cos x}$, $\cot x = \frac{\cos x}{\sin x}$ yazıp $\sin^2 x + \cos^2 x = 1$ kullan, ya da $\tan x \cdot \cot x = 1$ çarpımını ara.

## ÖSYM tuzakları

> **Tanjantı uzunluk sanmak:** $|AB|$ bir uzunluktur, her zaman pozitiftir. $B$ noktası $A$'nın altındaysa $\tan\alpha = -|AB|$ olur. Şekilli sorularda önce açının bölgesine bak.

> **Tanımsızı sıfırla karıştırmak:** $\tan\frac{\pi}{2}$ ve $\cot 0$ tanımsızdır; $\cot\frac{\pi}{2} = 0$ ve $\tan 0 = 0$'dır. Payda sıfırsa tanımsız, pay sıfırsa sıfır.

> **Görüntü kümesini $[-1, 1]$ sanmak:** Bu sınır yalnızca sinüs ve kosinüs içindir. $\tan x = 2026$ denkleminin çözümü vardır.

> **Kaymayı unutmak:** $\tan\left(x - \frac{\pi}{6}\right)$ fonksiyonu $x = \frac{\pi}{2}$'de değil, $x - \frac{\pi}{6} = \frac{\pi}{2}$ olduğunda, yani $x = \frac{2\pi}{3}$'te tanımsızdır.

> **İşareti sona bırakıp unutmak:** Dik üçgenden çıkan $\frac{3}{5}$, $\frac{4}{5}$ işaretsizdir. 3. bölgede sinüs ve kosinüs negatif, tanjant ve kotanjant pozitiftir; 2. ve 4. bölgede tanjant ve kotanjant negatiftir.

## Kendini dene

### Soru 1
Birim çember üzerindeki $P$ noktası için $m(\widehat{AOP}) = 300^\circ$'dir. $OP$ doğrusu $x = 1$ doğrusunu hangi noktada keser?

A) $\left(1, -\sqrt{3}\right)$
B) $\left(1, -\frac{\sqrt{3}}{2}\right)$
C) $\left(1, -\frac{\sqrt{3}}{3}\right)$
D) $\left(1, \frac{\sqrt{3}}{3}\right)$
E) $\left(1, \sqrt{3}\right)$

**Cevap:** A
**Çözüm:** $P(\cos 300^\circ, \sin 300^\circ) = \left(\frac{1}{2}, -\frac{\sqrt{3}}{2}\right)$; kesişim noktasının ordinatı $\tan 300^\circ = \frac{-\sqrt{3}/2}{1/2} = -\sqrt{3}$. B, $P$'nin ordinatıdır (sinüs); C, kotanjanttır; E işareti 4. bölgeye bakmadan koymaktır.

### Soru 2
$\frac{\pi}{2} < \alpha < \pi$ ve $\cot\alpha = -\frac{12}{5}$ olduğuna göre $\sin\alpha$ kaçtır?

A) $-\frac{12}{13}$
B) $-\frac{5}{13}$
C) $\frac{5}{13}$
D) $\frac{5}{12}$
E) $\frac{12}{13}$

**Cevap:** C
**Çözüm:** Dik üçgende komşu $12$, karşı $5$, hipotenüs $13$. $\alpha$ 2. bölgede, sinüs pozitif: $\sin\alpha = \frac{5}{13}$. E, kosinüsün işaretsiz değeridir; B işaret hatasıdır; D, $|\tan\alpha|$'dır.

### Soru 3
$k$ bir tam sayı olmak üzere $f(x) = \cot\left(2x - \frac{\pi}{3}\right)$ fonksiyonunu tanımsız yapan $x$ değerleri aşağıdakilerden hangisiyle verilir?

A) $x = \frac{\pi}{6} + k\pi$
B) $x = \frac{\pi}{6} + \frac{k\pi}{2}$
C) $x = \frac{\pi}{3} + \frac{k\pi}{2}$
D) $x = \frac{5\pi}{12} + \frac{k\pi}{2}$
E) $x = \frac{5\pi}{12} + k\pi$

**Cevap:** B
**Çözüm:** Kotanjant, içi $k\pi$ olduğunda tanımsızdır: $2x - \frac{\pi}{3} = k\pi \Rightarrow 2x = \frac{\pi}{3} + k\pi \Rightarrow x = \frac{\pi}{6} + \frac{k\pi}{2}$. A, $k\pi$'yi $2$'ye bölmeyi unutmaktır; C, yalnızca $k\pi$'yi bölüp $\frac{\pi}{3}$'ü bölmemektir; D, kotanjantı tanjant gibi alıp $\frac{\pi}{2} + k\pi$ ile çözmektir.

## Özet kartı

- Tanjant ekseni $x = 1$: $OP$ doğrusu onu $B(1, \tan\alpha)$'da keser. Kotanjant ekseni $y = 1$: $C(\cot\alpha, 1)$.
- $\tan\alpha = \frac{\sin\alpha}{\cos\alpha}$, $\cot\alpha = \frac{\cos\alpha}{\sin\alpha}$, $\tan\alpha \cdot \cot\alpha = 1$.
- İşaret: 1. ve 3. bölgede $+$, 2. ve 4. bölgede $-$; $|AB| = |\tan\alpha|$.
- $\tan$, $x = \frac{\pi}{2} + k\pi$'de; $\cot$, $x = k\pi$'de tanımsızdır. Görüntü kümeleri $\mathbb{R}$.
- Oran verilince: dik üçgenden sayılar, bölgeden işaretler.
- $\tan x + \cot x = \frac{1}{\sin x \cos x}$.

## Sonraki adım

Alıştırmaya geç (aşağıdaki düğme). Sonraki ders **Sekant ve Kosekant Fonksiyonları**: kosinüs ve sinüsün çarpmaya göre terslerini, bu kez birim çembere teğet bir doğruyla göreceksin.
