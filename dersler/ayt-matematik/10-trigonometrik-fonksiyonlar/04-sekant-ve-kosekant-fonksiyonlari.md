---
baslik: Sekant ve Kosekant Fonksiyonları
ders: ayt-matematik
sure: 20 dk
kaynak: MEBİ Konu Özeti 8458925885
guncelleme: 2026-12-12
---
# Sekant ve Kosekant Fonksiyonları

<div class="giris" dir="rtl" lang="ar">

**الدرس ده عن إيه؟** عن دالة القاطع (sekant) ودالة قاطع التمام (kosekant): الأولى مقلوب جيب التمام (kosinüs)، والتانية مقلوب الجيب (sinüs).

- هتشوف على دايرة الوحدة (birim çember) إزاي المماس (teğet) عند نقطة بيقطع المحاور، ومنه تطلع القاطع وقاطع التمام بالتشابه (benzerlik).
- هتعرف الزوايا اللي الدالتين مش معرّفين عندها (tanımsız)، وإن قيمهم عمرها ما بتكون بين سالب واحد وواحد.
- هتتعلم علاقتين جداد بيربطوهم بالظل (tanjant) وظل التمام (kotanjant).

**ليه مهم؟** في AYT بييجي سؤال تحسب فيه القاطع من نسبة تانية وتحط الإشارة صح، أو سؤال عن القيم اللي الدالة ممكن تاخدها.

الدرس قصير، ولو فاهم الجيب وجيب التمام هتلاقيه سهل.

</div>

**Bu dersin sonunda:** sekant ve kosekantı birim çemberde teğet doğrusuyla gösterebilecek, verilen bir orandan doğru işaretle hesaplayabilecek, tanım ve görüntü kümelerini kullanarak "hangi değeri alamaz?" sorularını çözebileceksin.

> **AYT'de yeri:** $\sec x = \frac{1}{\cos x}$ ve $\operatorname{cosec} x = \frac{1}{\sin x}$ tanımları, çoğunlukla başka bir sorunun içinde kullanılır: bir orandan sekant ya da kosekant bulma, $1 + \tan^2 x = \sec^2 x$ ile sadeleştirme ve "$\sec x = a - 2$ denkleminin çözümü olmadığına göre $a$..." gibi görüntü kümesi soruları gelir.

## Önce hatırla

<details><summary>Geçen dersten: $\frac{\pi}{2} < \alpha < \pi$ ve $\tan\alpha = -\frac{3}{4}$ ise $\cos\alpha$ kaçtır?</summary>
Dik üçgen $3$, $4$, $5$. 2. bölgede kosinüs negatif: $\cos\alpha = -\frac{4}{5}$. Bu derste bunun tersini, $-\frac{5}{4}$'ü, $\sec\alpha$ diye adlandıracağız.
</details>

<details><summary>Geçen dersten: $\tan\frac{\pi}{2}$ ve $\cot\frac{\pi}{2}$ değerlerinden hangisi tanımsızdır?</summary>
$\tan\frac{\pi}{2} = \frac{1}{0}$ tanımsızdır; $\cot\frac{\pi}{2} = \frac{0}{1} = 0$'dır. Payda sıfırsa tanımsız, pay sıfırsa sıfır. Aynı kural bugünkü iki fonksiyon için de geçerli.
</details>

## 1. Sekant: kosinüsün tersi

Birim çember üzerindeki $P$ noktası ile $x$ ekseni arasındaki açı $\alpha$ olsun. $d$ doğrusu çembere $P$ noktasında **teğet** olsun: teğet, yarıçapa dik olduğundan $OP \perp d$.

**Örnek.** $\alpha = 60^\circ$ iken $d$ teğeti $x$ eksenini $A$ noktasında kesiyor. $|OA|$ kaçtır?

![Birim çember. P noktası 60 derecede; OP yeşil ve uzunluğu 1. P'de çembere teğet kırmızı d doğrusu x eksenini A noktasında kesiyor; P'de dik açı işareti. P'den x eksenine inen kesikli dikmenin ayağı R; OR mavi ve cos α ile gösterilmiş. Altta O'dan A'ya sarı ok sec α.](gorsel/ayt-matematik/10-04-sekant.svg "OPA üçgeninde P açısı, OPR üçgeninde R açısı diktir. İki üçgen O açısını paylaşır, bu yüzden benzerdir.")

1. $P$'den $x$ eksenine dikme indir, ayağı $R$ olsun. $|OR| = \cos\alpha = \frac{1}{2}$, $|OP| = 1$.
2. $OPR$ üçgeni ($R$'de dik) ile $OAP$ üçgeni ($P$'de dik) benzerdir: ikisinde de $O$ açısı $\alpha$.
3. Benzerlikten $\frac{|OP|}{|OA|} = \frac{|OR|}{|OP|}$, yani $\frac{1}{|OA|} = \frac{1/2}{1}$ ve $|OA| = 2$.

**Kural.** $P$'deki teğetin $x$ eksenini kestiği noktanın apsisine $\alpha$'nın **sekantı** denir:

$$\frac{1}{\sec\alpha} = \frac{\cos\alpha}{1} \quad\Rightarrow\quad \sec\alpha = \frac{1}{\cos\alpha}$$

Örnekte $\sec 60^\circ = \frac{1}{1/2} = 2$. Sekantın işareti kosinüsün işaretiyle aynıdır: 2. ve 3. bölgede teğet $x$ eksenini $O$'nun solunda keser, $\sec\alpha < 0$ olur.

## 2. Kosekant: sinüsün tersi

**Örnek.** $\alpha = 30^\circ$ iken $P$'deki $d$ teğeti $y$ eksenini $B$ noktasında kesiyor. $|OB|$ kaçtır?

![Birim çember. P noktası 30 derecede; OP yeşil ve uzunluğu 1. P'deki kırmızı d teğeti y eksenini B noktasında kesiyor; P'de dik açı işareti. P'den y eksenine inen kesikli dikmenin ayağı N; ON mavi ve sin α ile gösterilmiş. Solda O'dan B'ye sarı ok cosec α.](gorsel/ayt-matematik/10-04-kosekant.svg "Bu kez dikme y eksenine iner. OPN ve OBP üçgenleri benzerdir; ON = sin α, OB = cosec α.")

1. $P$'den $y$ eksenine dikme indir, ayağı $N$ olsun. $|ON| = \sin\alpha = \frac{1}{2}$.
2. $OPN$ üçgeni ($N$'de dik) ile $OBP$ üçgeni ($P$'de dik) $O$'daki açıyı paylaşır, benzerdir.
3. $\frac{|OP|}{|OB|} = \frac{|ON|}{|OP|}$, yani $\frac{1}{|OB|} = \frac{1}{2}$ ve $|OB| = 2$.

**Kural.** $P$'deki teğetin $y$ eksenini kestiği noktanın ordinatına $\alpha$'nın **kosekantı** denir:

$$\frac{1}{\operatorname{cosec}\alpha} = \frac{\sin\alpha}{1} \quad\Rightarrow\quad \operatorname{cosec}\alpha = \frac{1}{\sin\alpha}$$

Kosekantın işareti sinüsün işaretiyle aynıdır. Kosekant bazı kitaplarda $\csc\alpha$ diye de yazılır.

Altı trigonometrik fonksiyon üç çift oluşturur; her çiftte iki fonksiyonun çarpımı $1$'dir (ikisi de tanımlıyken):

![Üç sütun: sin x ile cosec x, cos x ile sec x, tan x ile cot x; her çiftin arasında çarpımları 1 yazıyor.](gorsel/ayt-matematik/10-04-ciftler.svg "Eşleşmeye dikkat: sekant kosinüsün, kosekant sinüsün tersidir. Adlar çapraz görünür.")

## 3. Tanım kümesi ve görüntü kümesi

**Örnek.** $\sec\frac{\pi}{2}$ ve $\operatorname{cosec}\pi$ kaçtır?

- $\alpha = \frac{\pi}{2}$ iken $P(0, 1)$; buradaki teğet $y = 1$ doğrusudur ve $x$ eksenine paraleldir, onu kesmez. Formülle: $\sec\frac{\pi}{2} = \frac{1}{0}$ tanımsız.
- $\alpha = \pi$ iken $P(-1, 0)$; teğet $x = -1$ doğrusudur, $y$ eksenine paraleldir. $\operatorname{cosec}\pi = \frac{1}{0}$ tanımsız.

**Kural.**

$$\sec\colon \mathbb{R} - \left\{x \;\middle|\; x = \frac{\pi}{2} + k\pi,\ k \in \mathbb{Z}\right\} \to \mathbb{R} - (-1, 1)$$

$$\operatorname{cosec}\colon \mathbb{R} - \left\{x \mid x = k\pi,\ k \in \mathbb{Z}\right\} \to \mathbb{R} - (-1, 1)$$

Neden $\mathbb{R} - (-1, 1)$? Kosinüs $-1$ ile $1$ arasındadır. $0 < \cos x \le 1$ ise tersi $\sec x \ge 1$; $-1 \le \cos x < 0$ ise $\sec x \le -1$. Yani $|\sec x| \ge 1$ ve $|\operatorname{cosec} x| \ge 1$; ikisi de $-1$ ile $1$ arasındaki (uçlar hariç) hiçbir değeri alamaz. Geometride de görülür: teğetin $x$ eksenini kestiği nokta hiçbir zaman çemberin içinde olmaz.

| $x$ | $0$ | $\frac{\pi}{6}$ | $\frac{\pi}{4}$ | $\frac{\pi}{3}$ | $\frac{\pi}{2}$ | $\pi$ | $\frac{3\pi}{2}$ |
|---|---|---|---|---|---|---|---|
| $\sec x$ | $1$ | $\frac{2\sqrt{3}}{3}$ | $\sqrt{2}$ | $2$ | tanımsız | $-1$ | tanımsız |
| $\operatorname{cosec} x$ | tanımsız | $2$ | $\sqrt{2}$ | $\frac{2\sqrt{3}}{3}$ | $1$ | tanımsız | $-1$ |

**Örnek 2.** $\sec x = a - 2$ denkleminin gerçek sayılarda çözümü olmadığına göre $a$ hangi aralıktadır?

Çözüm olmaması için $a - 2$, sekantın alamadığı değerlerden olmalı: $-1 < a - 2 < 1$, yani $1 < a < 3$. $a = 1$ ya da $a = 3$ iken çözüm vardır ($\sec x = \mp 1$).

**Örnek 3.** $f(x) = 2 + \operatorname{cosec} x$ fonksiyonunun görüntü kümesi nedir?

$\operatorname{cosec} x \le -1$ ya da $\operatorname{cosec} x \ge 1$. Her iki tarafa $2$ ekle: $f(x) \le 1$ ya da $f(x) \ge 3$. Görüntü kümesi $\mathbb{R} - (1, 3)$.

## 4. İki yeni özdeşlik

**Örnek.** $\frac{3\pi}{2} < \alpha < 2\pi$ ve $\sec\alpha = 3$ ise $\tan\alpha$ kaçtır?

$\cos\alpha = \frac{1}{3}$. $\sin^2\alpha + \cos^2\alpha = 1$ eşitliğinin her terimini $\cos^2\alpha$'ya böl:

$$\frac{\sin^2\alpha}{\cos^2\alpha} + 1 = \frac{1}{\cos^2\alpha} \quad\Rightarrow\quad \tan^2\alpha + 1 = \sec^2\alpha$$

$\tan^2\alpha = 9 - 1 = 8$, $|\tan\alpha| = 2\sqrt{2}$. 4. bölgede tanjant negatif: $\tan\alpha = -2\sqrt{2}$.

**Kural.**

$$1 + \tan^2 x = \sec^2 x \qquad\qquad 1 + \cot^2 x = \operatorname{cosec}^2 x$$

İkincisi, aynı eşitliğin $\sin^2 x$'e bölünmesiyle bulunur. Bu iki eşitlik, $\sec^2 x - \tan^2 x = 1$ biçiminde de kullanılır.

**Örnek 2.** $(\sec^2 x - 1) \cdot \cot^2 x$ ifadesinin sadeleşmiş hâli: $\sec^2 x - 1 = \tan^2 x$ olduğundan ifade $\tan^2 x \cdot \cot^2 x = 1$ olur.

## ÖSYM tuzakları

> **Eşleşmeyi karıştırmak:** $\sec x = \frac{1}{\cos x}$, $\operatorname{cosec} x = \frac{1}{\sin x}$. Adı "s" ile başlayan sekant kosinüse bağlıdır; $\sec\frac{\pi}{6} = \frac{2\sqrt{3}}{3}$, $2$ değil.

> **Görüntü kümesini ters yazmak:** Sekant ve kosekant $(-1, 1)$ aralığının **dışında** kalır. $\sec x = \frac{1}{2}$ denkleminin çözümü yoktur, $\sec x = 5$ denkleminin vardır.

> **Uç noktaları kaybetmek:** $\sec x = 1$ ve $\sec x = -1$ mümkündür ($x = 0$ ve $x = \pi$). Bu yüzden "$a - 2$ alamaz" sorusunda aralık açıktır: $1 < a < 3$.

> **İşareti unutmak:** Sekant kosinüsle, kosekant sinüsle aynı işaretlidir. $\sec^2\alpha = 9$ iken $\sec\alpha = 3$ mü $-3$ mü olduğunu bölge söyler.

> **Tanımsız değerleri karıştırmak:** Sekant tanjantla aynı yerlerde ($\frac{\pi}{2} + k\pi$), kosekant kotanjantla aynı yerlerde ($k\pi$) tanımsızdır; ikisinde de payda aynıdır.

## Kendini dene

### Soru 1
$\sec\frac{2\pi}{3} \cdot \operatorname{cosec}\frac{5\pi}{6}$ işleminin sonucu kaçtır?

A) $-4$
B) $-2$
C) $-\frac{1}{4}$
D) $\frac{1}{4}$
E) $4$

**Cevap:** A
**Çözüm:** $\cos\frac{2\pi}{3} = -\frac{1}{2}$, yani $\sec\frac{2\pi}{3} = -2$. $\sin\frac{5\pi}{6} = \frac{1}{2}$, yani $\operatorname{cosec}\frac{5\pi}{6} = 2$. Çarpım $-4$. E, $\frac{2\pi}{3}$'ün 2. bölgede olduğunu unutup kosinüsü pozitif almaktır; C, tersini almadan $\cos\frac{2\pi}{3} \cdot \sin\frac{5\pi}{6}$ çarpımını hesaplamaktır; B yalnızca sekanttır.

### Soru 2
$\pi < \alpha < \frac{3\pi}{2}$ ve $\operatorname{cosec}\alpha = -3$ olduğuna göre $\sec\alpha$ kaçtır?

A) $-3$
B) $-\frac{3\sqrt{2}}{4}$
C) $-\frac{2\sqrt{2}}{3}$
D) $\frac{3\sqrt{2}}{4}$
E) $2\sqrt{2}$

**Cevap:** B
**Çözüm:** $\sin\alpha = -\frac{1}{3}$, $\cos^2\alpha = 1 - \frac{1}{9} = \frac{8}{9}$; 3. bölgede $\cos\alpha = -\frac{2\sqrt{2}}{3}$. $\sec\alpha = -\frac{3}{2\sqrt{2}} = -\frac{3\sqrt{2}}{4}$. C, kosinüsün kendisidir; D işaret hatasıdır; A, kosekantı kopyalamaktır.

### Soru 3
$\tan x = 2$ olduğuna göre $\sec^2 x + \operatorname{cosec}^2 x$ kaçtır?

A) $\frac{5}{4}$
B) $5$
C) $\frac{21}{4}$
D) $\frac{25}{4}$
E) $9$

**Cevap:** D
**Çözüm:** $\sec^2 x = 1 + \tan^2 x = 5$. $\cot x = \frac{1}{2}$, $\operatorname{cosec}^2 x = 1 + \frac{1}{4} = \frac{5}{4}$. Toplam $5 + \frac{5}{4} = \frac{25}{4}$. A ve B toplamın yalnızca birer terimidir.

## Özet kartı

- $\sec x = \frac{1}{\cos x}$, $\operatorname{cosec} x = \frac{1}{\sin x}$; birim çemberde $P$'deki teğetin eksenleri kestiği noktalar $(\sec\alpha, 0)$ ve $(0, \operatorname{cosec}\alpha)$.
- Sekant kosinüsle, kosekant sinüsle aynı işaretlidir.
- $\sec$, $x = \frac{\pi}{2} + k\pi$'de; $\operatorname{cosec}$, $x = k\pi$'de tanımsızdır.
- İkisinin de görüntü kümesi $\mathbb{R} - (-1, 1)$: $|\sec x| \ge 1$, $|\operatorname{cosec} x| \ge 1$.
- $1 + \tan^2 x = \sec^2 x$, $1 + \cot^2 x = \operatorname{cosec}^2 x$.
- Çiftler: $\sin \cdot \operatorname{cosec} = \cos \cdot \sec = \tan \cdot \cot = 1$.

## Sonraki adım

Alıştırmaya geç (aşağıdaki düğme). Sonraki ders **Trigonometrik Fonksiyonların Açı Değerlerine Göre Sıralanması**: aynı fonksiyonun iki açıdaki değerini, birim çemberde okları karşılaştırarak işlem yapmadan sıralamayı öğreneceksin.
