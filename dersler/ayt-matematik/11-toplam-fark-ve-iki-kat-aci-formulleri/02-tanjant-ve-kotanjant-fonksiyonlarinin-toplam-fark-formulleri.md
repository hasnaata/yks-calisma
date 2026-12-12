---
baslik: Tanjant ve Kotanjant Fonksiyonlarının Toplam Fark Formülleri
ders: ayt-matematik
sure: 25 dk
kaynak: MEBİ Konu Özeti 5aa22338be
guncelleme: 2026-12-12
---
# Tanjant ve Kotanjant Fonksiyonlarının Toplam Fark Formülleri

<div class="giris" dir="rtl" lang="ar">

**الدرس ده عن إيه؟** عن ظل (tanjant) وظل تمام (kotanjant) مجموع زاويتين أو الفرق بينهم، يعني إزاي تحسب حاجة زي ظل ٧٥ درجة من غير آلة حاسبة.

- هتعرف تطلّع قانون ظل المجموع والفرق (toplam ve fark formülü) من قوانين الجيب (sinüs) وجيب التمام (kosinüs) اللي أخدتها في الدرس اللي فات.
- هتتعلم القانون المقابل لظل التمام.
- هتستخدم القوانين دي في الزاوية اللي بين خطين مستقيمين وفي الزوايا اللي جوه المثلث القائم.

**ليه مهم؟** في AYT بييجي سؤال إنك تحسب ظل زاوية مش مشهورة، أو تلاقي زاوية في شكل هندسي من الفرق بين زاويتين.

كل القوانين دي طالعة من قسمة قانونين أخدتهم قبل كده، ولو فهمت منين جت مش هتنساها.

</div>

**Bu dersin sonunda:** $\tan(\alpha \pm \beta)$ ve $\cot(\alpha \pm \beta)$ formüllerini sinüs ve kosinüs formüllerinden çıkarabilecek, özel olmayan açıların tanjantını hesaplayabilecek ve bir şekildeki açıyı iki açının farkı olarak yazıp tanjantını bulabileceksin.

> **AYT'de yeri:** "$\tan 75^\circ$ kaçtır?", "$\tan\alpha = 2$ ve $\tan\beta = 3$ ise $\alpha + \beta$ kaç derecedir?" gibi doğrudan sorular; kökleri $\tan\alpha$ ve $\tan\beta$ olan bir ikinci derece denklem; bir kare ya da dik üçgende iki açının farkı olan açının tanjantı ve iki doğru arasındaki açı soruları gelir.

## Önce hatırla

<details><summary>Geçen dersten: $\sin(\alpha + \beta)$ ve $\cos(\alpha + \beta)$ formülleri nedir?</summary>
$\sin(\alpha + \beta) = \sin\alpha\cos\beta + \cos\alpha\sin\beta$ ve $\cos(\alpha + \beta) = \cos\alpha\cos\beta - \sin\alpha\sin\beta$. Fark formüllerinde ortadaki işaretler değişir: $\sin(\alpha - \beta) = \sin\alpha\cos\beta - \cos\alpha\sin\beta$, $\cos(\alpha - \beta) = \cos\alpha\cos\beta + \sin\alpha\sin\beta$.
</details>

<details><summary>Geçen dersten: $\cos 15^\circ$ kaçtır?</summary>
$\cos 15^\circ = \cos(45^\circ - 30^\circ) = \frac{\sqrt{2}}{2}\cdot\frac{\sqrt{3}}{2} + \frac{\sqrt{2}}{2}\cdot\frac{1}{2} = \frac{\sqrt{6} + \sqrt{2}}{4}$.
</details>

## 1. Tanjant toplam formülü

Tanjant, sinüsün kosinüse bölümüdür. Toplamın tanjantını yazmak için geçen dersin iki formülünü birbirine bölmek yeter:

$$\tan(\alpha + \beta) = \frac{\sin(\alpha + \beta)}{\cos(\alpha + \beta)} = \frac{\sin\alpha\cos\beta + \cos\alpha\sin\beta}{\cos\alpha\cos\beta - \sin\alpha\sin\beta}$$

Pay ve paydadaki her terimi $\cos\alpha\cos\beta$'ya böl:

$$= \frac{\dfrac{\sin\alpha\cos\beta}{\cos\alpha\cos\beta} + \dfrac{\cos\alpha\sin\beta}{\cos\alpha\cos\beta}}{\dfrac{\cos\alpha\cos\beta}{\cos\alpha\cos\beta} - \dfrac{\sin\alpha\sin\beta}{\cos\alpha\cos\beta}} = \frac{\tan\alpha + \tan\beta}{1 - \tan\alpha\tan\beta}$$

**Örnek.** $\tan 75^\circ$ kaçtır?

$75^\circ = 45^\circ + 30^\circ$; $\tan 45^\circ = 1$, $\tan 30^\circ = \frac{\sqrt{3}}{3}$.

$$\tan 75^\circ = \frac{1 + \frac{\sqrt{3}}{3}}{1 - 1\cdot\frac{\sqrt{3}}{3}} = \frac{3 + \sqrt{3}}{3 - \sqrt{3}}$$

Paydayı eşleniği $3 + \sqrt{3}$ ile çarp: $\frac{(3 + \sqrt{3})^2}{9 - 3} = \frac{12 + 6\sqrt{3}}{6} = 2 + \sqrt{3}$.

Kontrol: $2 + \sqrt{3} \approx 3{,}73$; $75^\circ$, $60^\circ$'den büyük olduğu için tanjantı $\sqrt{3} \approx 1{,}73$'ten büyük olmalı. Tutuyor.

**Kural (tanjant toplam formülü).**

$$\tan(\alpha + \beta) = \frac{\tan\alpha + \tan\beta}{1 - \tan\alpha\cdot\tan\beta}$$

Payda **eksi**dir. $\tan\alpha\cdot\tan\beta = 1$ ise payda sıfır olur ve $\tan(\alpha + \beta)$ tanımsızdır; bu, $\alpha + \beta = 90^\circ + k\cdot180^\circ$ demektir.

![Akış şeması: Özel olmayan açı verildi; özel açılara ayır, örneğin 75 eşittir 45 artı 30; her açının tanjantını yaz; toplam ya da fark formülüne koy; paydayı eşlenikle köklüden kurtar.](gorsel/ayt-matematik/11-02-adimlar.svg "Açıyı 30, 45, 60 gibi değerini bildiğin açıların toplamı ya da farkı olarak yaz.")

## 2. Tanjant fark formülü

Toplam formülünde $\beta$ yerine $-\beta$ yaz. Tanjant tek fonksiyondur: $\tan(-\beta) = -\tan\beta$.

$$\tan(\alpha - \beta) = \frac{\tan\alpha + \tan(-\beta)}{1 - \tan\alpha\tan(-\beta)} = \frac{\tan\alpha - \tan\beta}{1 + \tan\alpha\tan\beta}$$

**Örnek.** $\tan 15^\circ = \tan(45^\circ - 30^\circ)$:

$$\frac{1 - \frac{\sqrt{3}}{3}}{1 + \frac{\sqrt{3}}{3}} = \frac{3 - \sqrt{3}}{3 + \sqrt{3}} = \frac{(3 - \sqrt{3})^2}{9 - 3} = \frac{12 - 6\sqrt{3}}{6} = 2 - \sqrt{3}$$

**Kural (tanjant fark formülü).**

$$\tan(\alpha - \beta) = \frac{\tan\alpha - \tan\beta}{1 + \tan\alpha\cdot\tan\beta}$$

Paydaki işaret ile paydadaki işaret **her zaman zıttır**: toplamda pay $+$, payda $-$; farkta pay $-$, payda $+$.

**Örnek 2 (açıyı geri bulmak).** $\tan\alpha = 2$, $\tan\beta = 3$ ve $\alpha$, $\beta$ dar açılar ise $\alpha + \beta$ kaç derecedir?

$$\tan(\alpha + \beta) = \frac{2 + 3}{1 - 6} = \frac{5}{-5} = -1$$

İki dar açının toplamı $0^\circ$ ile $180^\circ$ arasındadır; bu aralıkta tanjantı $-1$ olan açı $135^\circ$'dir. $45^\circ$ değil: tanjant negatifse açı geniştir.

**Örnek 3 (bilinen toplamdan bir açı).** $\tan(\alpha + \beta) = 4$ ve $\tan\alpha = \frac{1}{3}$ ise $\tan\beta$?

$\beta = (\alpha + \beta) - \alpha$ diye yaz ve fark formülünü kullan:

$$\tan\beta = \frac{4 - \frac{1}{3}}{1 + 4\cdot\frac{1}{3}} = \frac{\frac{11}{3}}{\frac{7}{3}} = \frac{11}{7}$$

## 3. Kotanjant toplam ve fark formülleri

Kotanjant, kosinüsün sinüse bölümüdür. Bu kez pay ve paydayı $\sin\alpha\sin\beta$'ya bölersin:

$$\cot(\alpha + \beta) = \frac{\cos\alpha\cos\beta - \sin\alpha\sin\beta}{\sin\alpha\cos\beta + \cos\alpha\sin\beta} = \frac{\cot\alpha\cot\beta - 1}{\cot\beta + \cot\alpha}$$

$\beta$ yerine $-\beta$ yazınca ($\cot(-\beta) = -\cot\beta$):

$$\cot(\alpha - \beta) = \frac{-\cot\alpha\cot\beta - 1}{\cot\alpha - \cot\beta} = \frac{\cot\alpha\cot\beta + 1}{\cot\beta - \cot\alpha}$$

**Kural (kotanjant formülleri).**

| | Formül |
|---|---|
| Toplam | $\cot(\alpha + \beta) = \dfrac{\cot\alpha\cdot\cot\beta - 1}{\cot\alpha + \cot\beta}$ |
| Fark | $\cot(\alpha - \beta) = \dfrac{\cot\alpha\cdot\cot\beta + 1}{\cot\beta - \cot\alpha}$ |

Fark formülünde paydanın sırası ters döner: $\cot\beta - \cot\alpha$. Sırayı karıştırırsan sonucun işareti değişir.

**Örnek.** $\cot\alpha = 2$ ve $\cot\beta = 3$ ise $\cot(\alpha - \beta)$:

$$\cot(\alpha - \beta) = \frac{2\cdot 3 + 1}{3 - 2} = 7$$

Kontrol (tanjantla): $\tan\alpha = \frac{1}{2}$, $\tan\beta = \frac{1}{3}$; $\tan(\alpha - \beta) = \frac{\frac{1}{2} - \frac{1}{3}}{1 + \frac{1}{6}} = \frac{1/6}{7/6} = \frac{1}{7}$. Kotanjant bunun tersi, $7$. Tutuyor.

> **Kısa yol:** Kotanjant formülünü unutursan $\cot = \frac{1}{\tan}$ yaz, tanjant formülüyle hesapla, sonucu ters çevir.

## 4. Şekilde açı farkı

Geometride sorulan açı çoğu zaman, tanjantı kolay bulunan iki açının **farkıdır**.

**Örnek.** $ABC$ dik üçgeninde $m(\widehat{B}) = 90^\circ$, $|AB| = 4$, $D \in [BC]$, $|BD| = 2$ ve $|DC| = 4$'tür. $\theta = m(\widehat{DAC})$ ise $\tan\theta$ kaçtır?

![ABC dik üçgeni, dik açı B'de. AB kenarı 4, BC kenarı üzerinde D noktası; BD 2, DC 4 birim. A'dan D'ye mavi doğru parçası. A köşesinde AB ile AD arası mavi β, AD ile AC arası kırmızı θ ile işaretli.](gorsel/ayt-matematik/11-02-ucgen.svg "θ, büyük açı BAC'den küçük açı β'nın çıkarılmasıyla kalan açıdır. İki açının da tanjantı B'deki dik açıdan okunur.")

1. $ABC$ dik üçgeninde $\tan(\widehat{BAC}) = \frac{|BC|}{|AB|} = \frac{6}{4} = \frac{3}{2}$.
2. $ABD$ dik üçgeninde $\tan\beta = \frac{|BD|}{|AB|} = \frac{2}{4} = \frac{1}{2}$.
3. $\theta = \widehat{BAC} - \beta$:

$$\tan\theta = \frac{\frac{3}{2} - \frac{1}{2}}{1 + \frac{3}{2}\cdot\frac{1}{2}} = \frac{1}{\frac{7}{4}} = \frac{4}{7}$$

**Kural.** Açı bir dik üçgenin içinde değilse onu dik üçgenlerdeki açıların toplamı ya da farkı olarak yaz; her parçanın tanjantı "karşı dik kenar bölü komşu dik kenar" olur.

### İki doğru arasındaki açı

Geçen dönemden biliyorsun: bir doğrunun eğimi, x ekseniyle yaptığı açının tanjantıdır.

**Örnek.** $d_1\colon y = 3x$ ve $d_2\colon y = \frac{x}{2}$ doğruları arasındaki dar açı kaç derecedir?

![Koordinat düzleminde orijinden geçen iki doğru: mavi d1 y eşittir 3x, yeşil d2 y eşittir x bölü 2. d2'nin x ekseniyle açısı α2, d1'in x ekseniyle açısı α1 kesikli yayla, iki doğru arasındaki açı kırmızı θ ile işaretli.](gorsel/ayt-matematik/11-02-iki-dogru.svg "θ = α1 − α2. Eğimler bu iki açının tanjantıdır.")

$\tan\alpha_1 = 3$, $\tan\alpha_2 = \frac{1}{2}$ ve $\theta = \alpha_1 - \alpha_2$:

$$\tan\theta = \frac{3 - \frac{1}{2}}{1 + 3\cdot\frac{1}{2}} = \frac{\frac{5}{2}}{\frac{5}{2}} = 1 \quad\Rightarrow\quad \theta = 45^\circ$$

**Kural.** Eğimleri $m_1$ ve $m_2$ olan iki doğru arasındaki açı $\theta$ ise $\tan\theta = \dfrac{m_1 - m_2}{1 + m_1 m_2}$. Sonuç negatif çıkarsa bu geniş açıdır; dar açı için mutlak değerini al.

## ÖSYM tuzakları

> **Paydadaki işareti karıştırmak:** $\tan(\alpha + \beta)$ paydasında $1 - \tan\alpha\tan\beta$ vardır. Pay ile paydanın işareti zıttır; payda $1 + \dots$ yazan $\tan 75^\circ$ yerine anlamsız bir sayı bulur.

> **$\tan(\alpha + \beta) = \tan\alpha + \tan\beta$ sanmak:** $\tan 30^\circ + \tan 45^\circ \approx 1{,}58$, ama $\tan 75^\circ \approx 3{,}73$. Tanjant toplamı dağıtmaz.

> **Negatif tanjantı dar açıya çevirmek:** $\tan(\alpha + \beta) = -1$ ve $\alpha$, $\beta$ dar ise $\alpha + \beta = 135^\circ$'dir, $45^\circ$ değil.

> **Kotanjant farkında payda sırası:** $\cot(\alpha - \beta)$ paydası $\cot\beta - \cot\alpha$'dır. Sırayı çeviren, doğru sonucun negatifini bulur.

> **Kökleri tek tek bulmaya çalışmak:** $\tan\alpha$ ve $\tan\beta$ bir denklemin kökleri ise toplam ve çarpımı katsayılardan oku; kökleri bulmana gerek yok.

## Kendini dene

### Soru 1
$\tan 105^\circ$ kaçtır?

A) $-2 - \sqrt{3}$
B) $1 - \sqrt{3}$
C) $-2 + \sqrt{3}$
D) $2 - \sqrt{3}$
E) $2 + \sqrt{3}$

**Cevap:** A
**Çözüm:** $105^\circ = 60^\circ + 45^\circ$: $\frac{\sqrt{3} + 1}{1 - \sqrt{3}}$. Eşlenikle çarpınca $\frac{(\sqrt{3} + 1)(1 + \sqrt{3})}{1 - 3} = \frac{4 + 2\sqrt{3}}{-2} = -2 - \sqrt{3}$. $105^\circ$ geniş açı olduğu için tanjant negatiftir; E işareti kaybetmektir, D ise $\tan 15^\circ$'dir.

### Soru 2
$\cot\alpha = 2$ ve $\cot\beta = 3$ olduğuna göre $\alpha + \beta$ toplamı aşağıdakilerden hangisi olabilir?

A) $30^\circ$
B) $45^\circ$
C) $60^\circ$
D) $120^\circ$
E) $135^\circ$

**Cevap:** B
**Çözüm:** $\cot(\alpha + \beta) = \frac{2\cdot 3 - 1}{2 + 3} = \frac{5}{5} = 1$. Kotanjantı $1$ olan seçenek $45^\circ$'dir. $\cot 135^\circ = -1$ olduğu için E olamaz; payda $1$'i ekleyen ($\frac{7}{5}$) hiçbir seçeneğe ulaşamaz.

### Soru 3
$y = 2x$ ve $y = 3x$ doğruları arasındaki dar açı $\theta$ olduğuna göre $\tan\theta$ kaçtır?

A) $\frac{1}{7}$
B) $\frac{1}{5}$
C) $\frac{1}{3}$
D) $1$
E) $7$

**Cevap:** A
**Çözüm:** $\tan\theta = \frac{3 - 2}{1 + 3\cdot 2} = \frac{1}{7}$. B, paydaya $1 - 6$ yazıp işareti atmaktır; D, eğimlerin farkını doğrudan açının tanjantı saymaktır; E, kesri ters çevirmektir.

## Özet kartı

- $\tan(\alpha \pm \beta) = \dfrac{\tan\alpha \pm \tan\beta}{1 \mp \tan\alpha\tan\beta}$: pay ve paydanın işaretleri zıt.
- $\cot(\alpha + \beta) = \dfrac{\cot\alpha\cot\beta - 1}{\cot\alpha + \cot\beta}$, $\cot(\alpha - \beta) = \dfrac{\cot\alpha\cot\beta + 1}{\cot\beta - \cot\alpha}$.
- $\tan 75^\circ = 2 + \sqrt{3}$, $\tan 15^\circ = 2 - \sqrt{3}$.
- $\tan\alpha\cdot\tan\beta = 1$ ise $\tan(\alpha + \beta)$ tanımsız: $\alpha + \beta = 90^\circ + k\cdot 180^\circ$.
- Şekildeki açıyı dik üçgen açılarının toplamı ya da farkı olarak yaz.
- İki doğru arasındaki açı: $\tan\theta = \dfrac{m_1 - m_2}{1 + m_1 m_2}$.

## Sonraki adım

Alıştırmaya geç (aşağıdaki düğme). Sonraki ders **Sinüs ve Kosinüs Fonksiyonlarının İki Kat Açı Formülleri**: toplam formüllerinde $\beta$ yerine $\alpha$ yazınca $\sin 2\alpha$ ve $\cos 2\alpha$ için yeni ve çok kullanılan formüller çıkacak.
