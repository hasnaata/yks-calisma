---
baslik: Doğrunun Eğimi
ders: ayt-matematik
sure: 20 dk
kaynak: MEBİ Konu Özeti a902246ea0
guncelleme: 2026-12-12
---
# Doğrunun Eğimi

<div class="giris" dir="rtl" lang="ar">

**الدرس ده عن إيه؟** عن ميل الخط المستقيم (eğim): رقم واحد بيقولك الخط طالع ولا نازل وقد إيه هو حاد.

- هتعرف إن زاوية الميل (eğim açısı) هي الزاوية اللي الخط بيعملها مع الاتجاه الموجب لمحور x، والميل هو الظل بتاعها (tanjant).
- هتحسب الميل من نقطتين على الخط، ومن معادلة الخط (doğru denklemi) نفسها.
- هتعرف إمتى الميل موجب أو سالب أو صفر، وإمتى ملوش قيمة خالص (الخط الرأسي).

**ليه مهم؟** الميل هو أساس كل أسئلة الخط المستقيم في الهندسة التحليلية (analitik geometri)، ومن غيره مش هتعرف تكتب معادلة الخط في الدرس الجاي.

الدرس قصير وكل قاعدة قبلها مثال محلول، ركّز في الإشارات.

</div>

**Bu dersin sonunda:** bir doğrunun eğimini eğim açısından, iki noktasından ya da denkleminden bulabilecek ve eğimin işaretinden doğrunun nasıl durduğunu söyleyebileceksin.

> **AYT'de yeri:** Analitik geometri sorularının neredeyse hepsi eğimle başlar. Doğrudan gelen kalıplar: "$A$ ve $B$ noktalarından geçen doğrunun eğimi kaçtır?", "eğim açısı $135^\circ$ ise $k$ kaçtır?", "$ax + by + c = 0$ doğrusunun eğimi nedir?", "üç nokta aynı doğru üzerinde ise $k$ kaçtır?". Paralellik ve diklik soruları da eğim üzerinden çözülür.

## Önce hatırla

<details><summary>Orta nokta: $A(-2, 5)$ ve $B(6, 1)$ noktalarını birleştiren doğru parçasının orta noktası nedir?</summary>
Koordinatların ortalaması alınır: $\left(\frac{-2 + 6}{2}, \frac{5 + 1}{2}\right) = (2, 3)$.
</details>

<details><summary>Ağırlık merkezi: Köşeleri $A(1, 2)$, $B(5, -1)$ ve $C(3, 8)$ olan üçgenin ağırlık merkezi nedir?</summary>
Üç köşenin koordinat ortalaması: $\left(\frac{1 + 5 + 3}{3}, \frac{2 - 1 + 8}{3}\right) = (3, 3)$.
</details>

## Eğim açısı ve eğim

**Örnek.** $d$ doğrusu $A(1, 2)$ ve $B(5, 5)$ noktalarından geçiyor. $C(5, 2)$ noktasını alırsak $ACB$ bir dik üçgen olur: $AC$ yatay, $BC$ dikeydir.

![Koordinat düzleminde yükselen d doğrusu. Üzerinde A(1, 2) ve B(5, 5) noktaları. A'dan sağa C(5, 2)'ye 4 birimlik, C'den yukarı B'ye 3 birimlik sarı kesikli kenarlarla bir dik üçgen boyalı. Doğrunun x ekseniyle yaptığı açı ve A köşesindeki açı kırmızı yayla α olarak işaretli.](gorsel/ayt-matematik/22-04-egim-ucgen.svg "A köşesindeki α ile doğrunun x ekseniyle yaptığı α eşittir, çünkü AC x eksenine paraleldir.")

$|AC| = 5 - 1 = 4$, $|BC| = 5 - 2 = 3$. Dik üçgende tanjant, **karşı dik kenarın komşu dik kenara oranıdır**:

$$\tan\alpha = \frac{|BC|}{|AC|} = \frac{3}{4}$$

$AC$, x eksenine paralel olduğu için $A$ köşesindeki $\alpha$, doğrunun x ekseniyle yaptığı açıya eşittir (yöndeş açılar).

**Kural.** Bir doğrunun **x ekseniyle pozitif yönde** yaptığı açıya **eğim açısı** denir. Eğim açısı $\alpha$ ise $\tan\alpha$ değerine doğrunun **eğimi** denir ve $m$ ile gösterilir:

$$m = \tan\alpha \qquad (0^\circ \le \alpha < 180^\circ)$$

Açı, x ekseninin sağ tarafından başlayıp saat yönünün tersine, doğruya kadar ölçülür.

## İki noktası bilinen doğrunun eğimi

**Örnek.** $A(-3, 5)$ ve $B(3, -4)$ noktalarından geçen doğrunun eğimi:

$$m = \frac{-4 - 5}{3 - (-3)} = \frac{-9}{6} = -\frac{3}{2}$$

Noktaların sırasını değiştirirsen sonuç aynıdır: $\frac{5 - (-4)}{-3 - 3} = \frac{9}{-6} = -\frac{3}{2}$. Önemli olan, pay ve paydada **aynı sırayı** kullanmaktır.

**Kural.** $A(x_1, y_1)$ ve $B(x_2, y_2)$ noktalarından geçen doğrunun eğimi:

$$m = \tan\alpha = \frac{y_2 - y_1}{x_2 - x_1} = \frac{\Delta y}{\Delta x}$$

Kesrin payında (üstte) **y farkı**, paydasında (altta) **x farkı** vardır. $x_1 = x_2$ ise payda sıfır olur: doğru dikeydir ve eğimi tanımsızdır.

## Eğimin işareti

![Dört küçük koordinat düzlemi yan yana. Birincide soldan sağa yükselen mavi doğru, m > 0, α dar açı. İkincide yatay sarı doğru, m = 0, α = 0°. Üçüncüde soldan sağa inen yeşil doğru, m < 0, α geniş açı. Dördüncüde dikey kırmızı doğru, eğim tanımsız, α = 90°.](gorsel/ayt-matematik/22-04-egim-isaret.svg "Doğruya soldan sağa bak: çıkıyorsa eğim pozitif, iniyorsa negatif.")

| Doğrunun durumu | Eğim açısı $\alpha$ | Eğim $m$ |
|---|---|---|
| Soldan sağa yükseliyor | $0^\circ < \alpha < 90^\circ$ | $m > 0$ |
| Yatay ($x$ eksenine paralel) | $\alpha = 0^\circ$ | $m = 0$ |
| Soldan sağa iniyor | $90^\circ < \alpha < 180^\circ$ | $m < 0$ |
| Dikey ($y$ eksenine paralel) | $\alpha = 90^\circ$ | tanımsız |

Geniş açının tanjantı negatiftir: $\tan\alpha = -\tan(180^\circ - \alpha)$. Sık kullanılan değerler:

| $\alpha$ | $30^\circ$ | $45^\circ$ | $60^\circ$ | $120^\circ$ | $135^\circ$ | $150^\circ$ |
|---|---|---|---|---|---|---|
| $m = \tan\alpha$ | $\frac{\sqrt{3}}{3}$ | $1$ | $\sqrt{3}$ | $-\sqrt{3}$ | $-1$ | $-\frac{\sqrt{3}}{3}$ |

Eğim ne kadar büyükse (mutlak değerce), doğru o kadar diktir: eğimi $3$ olan doğru, eğimi $\frac{1}{2}$ olandan daha diktir.

## Denklemden eğim

**Örnek 1.** $y = -2x + 5$ doğrusunda $x$, $1$ artınca $y$, $2$ azalır. Eğim $x$'in katsayısıdır: $m = -2$.

**Örnek 2.** $2y = 3x - 4$ doğrusunda önce $y$ yalnız bırakılır: $y = \frac{3}{2}x - 2$, yani $m = \frac{3}{2}$. Burada eğim $3$ **değildir**.

**Örnek 3.** $3x - 4y + 12 = 0$ doğrusunda $y$'yi yalnız bırakalım:

$$-4y = -3x - 12 \quad\Rightarrow\quad y = \frac{3}{4}x + 3 \quad\Rightarrow\quad m = \frac{3}{4}$$

**Kural.**

- $y = mx + n$ biçimindeki doğrunun eğimi $m$'dir ($y$'nin katsayısı $1$ olmalı).
- $ax + by + c = 0$ biçimindeki doğrunun eğimi

$$m = -\frac{a}{b} \qquad (b \ne 0)$$

olur. Nedeni: $by = -ax - c$ ise $y = -\frac{a}{b}x - \frac{c}{b}$. Örnek 3'te $m = -\frac{3}{-4} = \frac{3}{4}$; aynı sonuç.

Özel durumlar: $b = 0$ ise denklem $x = k$ biçimindedir, doğru dikeydir, eğimi tanımsızdır. $a = 0$ ise denklem $y = k$ biçimindedir, doğru yataydır, $m = 0$.

![Karar şeması: Ne verilmiş? Eğim açısı α verilmişse m = tan α. İki nokta verilmişse m = Δy / Δx. y = mx + n verilmişse m, x'in katsayısı. ax + by + c = 0 verilmişse m = −a / b.](gorsel/ayt-matematik/22-04-yol.svg "Soruda ne verildiğine bak, eğimi ona göre bul.")

## Eksenleri kestiği noktalardan eğim

**Örnek.** Bir doğru x eksenini $A(4, 0)$, y eksenini $B(0, 3)$ noktasında kesiyor.

![Koordinat düzleminde soldan sağa inen yeşil doğru. Doğru y eksenini B(0, 3), x eksenini A(4, 0) noktasında kesiyor. O, A, B üçgeni açık yeşil boyalı; OA kenarında 4, OB kenarında 3 yazıyor. A noktasında doğrunun x ekseniyle yaptığı geniş açı α ile işaretli. Yanda m = −3/4 yazıyor.](gorsel/ayt-matematik/22-04-eksen.svg "Doğru iniyor, eğim negatif. Büyüklüğü dik kenarların oranı: 3/4.")

İki nokta formülüyle: $m = \frac{3 - 0}{0 - 4} = -\frac{3}{4}$. Doğru soldan sağa indiği için işaret negatiftir; büyüklük, $OAB$ dik üçgeninde karşı dik kenarın komşu dik kenara oranıdır.

**Kural.** Eksenleri $(a, 0)$ ve $(0, b)$ noktalarında kesen doğrunun eğimi $m = -\frac{b}{a}$ olur.

## Üç nokta aynı doğru üzerinde mi?

**Örnek.** $A(1, 3)$, $B(3, 7)$ ve $C(k, 13)$ noktaları aynı doğru üzerindeyse $k$ kaçtır?

Bir doğrunun eğimi her yerde aynıdır; bu yüzden $AB$ ile $BC$'nin eğimi eşit olmalı:

$$m_{AB} = \frac{7 - 3}{3 - 1} = 2, \qquad m_{BC} = \frac{13 - 7}{k - 3} = 2 \quad\Rightarrow\quad k - 3 = 3, \quad k = 6$$

Kontrol: $m_{AC} = \frac{13 - 3}{6 - 1} = 2$.

**Kural.** $A$, $B$, $C$ noktaları aynı doğru üzerindeyse (doğrusal ise) $m_{AB} = m_{BC} = m_{AC}$ olur.

## ÖSYM tuzakları

> **Eğimi ters yazmak:** $m = \frac{\Delta y}{\Delta x}$. Paya $x$ farkını, paydaya $y$ farkını yazan eğimin tersini bulur; seçeneklerde bu cevap hep vardır.

> **$-\frac{a}{b}$'deki işareti unutmak:** $10x + 2y + 3 = 0$ doğrusunun eğimi $-\frac{10}{2} = -5$'tir, $5$ değil. Emin olamıyorsan $y$'yi yalnız bırak.

> **$y$'nin katsayısı 1 değilken $x$'in katsayısını eğim sanmak:** $3y = 6x + 1$ doğrusunun eğimi $6$ değil, $2$'dir.

> **Açıyı yanlış taraftan ölçmek:** İnen doğru x ekseniyle sol tarafta dar açı yapar, ama eğim açısı sağdan ölçülen geniş açıdır. Eğimi $-1$ olan doğrunun eğim açısı $45^\circ$ değil $135^\circ$'dir.

> **Dikey doğruya "eğimi 0" demek:** $x = 3$ doğrusunun eğimi tanımsızdır. Eğimi $0$ olan doğru yataydır ($y = 3$ gibi).

## Kendini dene

### Soru 1
Aşağıdaki doğrulardan hangisinin eğimi **negatiftir**?

A) $y = 3x - 5$
B) $2x - y + 1 = 0$
C) $x - 3y = 6$
D) $4x + 2y - 1 = 0$
E) $y = 7$

**Cevap:** D
**Çözüm:** Eğimler sırasıyla $3$, $-\frac{2}{-1} = 2$, $-\frac{1}{-3} = \frac{1}{3}$, $-\frac{4}{2} = -2$ ve $0$. Yalnızca D'de eğim negatiftir. $y = 7$ yatay doğrudur; eğimi negatif değil, $0$'dır.

### Soru 2
$A(2, 1)$ ve $B(5, k)$ noktalarından geçen doğrunun eğim açısı $135^\circ$ olduğuna göre $k$ kaçtır?

A) $-4$
B) $-2$
C) $1$
D) $2$
E) $4$

**Cevap:** B
**Çözüm:** $m = \tan 135^\circ = -1$. $\frac{k - 1}{5 - 2} = -1$ ise $k - 1 = -3$, $k = -2$. Eğimi $1$ alan ($45^\circ$ ile karıştıran) $k = 4$ bulur.

### Soru 3
x eksenini $-2$ noktasında, y eksenini $6$ noktasında kesen doğrunun eğimi kaçtır?

A) $-3$
B) $-\frac{1}{3}$
C) $\frac{1}{3}$
D) $3$
E) $6$

**Cevap:** D
**Çözüm:** Doğru $(-2, 0)$ ve $(0, 6)$ noktalarından geçer: $m = \frac{6 - 0}{0 - (-2)} = 3$. Doğru soldan sağa yükseldiği için eğim pozitiftir. $-3$, $-2$'nin işaretini kaybedenin; $\frac{1}{3}$, eğimi ters yazanın cevabıdır.

## Özet kartı

- Eğim açısı: doğrunun x ekseniyle **pozitif yönde** yaptığı açı, $0^\circ \le \alpha < 180^\circ$; eğim $m = \tan\alpha$.
- İki noktadan: $m = \frac{y_2 - y_1}{x_2 - x_1}$ (payında y farkı, paydasında x farkı).
- $y = mx + n$ ise eğim $m$; $ax + by + c = 0$ ise $m = -\frac{a}{b}$.
- Yükselen doğru $m > 0$, inen $m < 0$, yatay $m = 0$, dikey doğrunun eğimi tanımsız.
- Eksenleri $(a, 0)$ ve $(0, b)$'de kesen doğru: $m = -\frac{b}{a}$.
- Üç nokta doğrusal ise ikişer ikişer eğimleri eşittir.

## Sonraki adım

Alıştırmaya geç (aşağıdaki düğme). Sonraki ders **Doğru Denklemleri**: eğimi ve bir noktası bilinen doğrunun denklemini $y - y_1 = m(x - x_1)$ formülüyle yazacaksın; bu formül, bugünkü eğim tanımından çıkıyor.
