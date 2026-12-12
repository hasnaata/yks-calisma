---
baslik: Bir Doğru Parçasını Belirli Bir Oranda İçten ve Dıştan Bölen Noktanın Koordinatları
ders: ayt-matematik
sure: 25 dk
kaynak: MEBİ Konu Özeti 28b75cfce2
guncelleme: 2026-12-12
---
# Bir Doğru Parçasını Belirli Bir Oranda İçten ve Dıştan Bölen Noktanın Koordinatları

<div class="giris" dir="rtl" lang="ar">

**الدرس ده عن إيه؟** عن النقطة اللي بتقسم قطعة مستقيمة بنسبة معيّنة: إمّا من جوّه القطعة، اسمها içten bölen nokta (النقطة اللي بتقسم من الداخل)، أو برّه القطعة على نفس الخط، اسمها dıştan bölen nokta (النقطة اللي بتقسم من الخارج).

- هتعرف تجيب القانونين من تشابه المثلثات (benzerlik)، وتفرّق بين قانون القسمة من جوّه وقانون القسمة من برّه.
- هتتعلم تحدد النقطة الخارجية فين: بعد B لو k أكبر من 1، وقبل A لو k أصغر من 1.
- هتحسب النقطة اللي محور x بيقطع فيها القطعة، والنقطة اللي منصّف الزاوية (açıortay) بيقسم بيها الضلع المقابل.

**ليه مهم؟** أسئلة النسبة بتيجي في AYT لوحدها أو جوّه أسئلة المثلث والمستقيم، وأغلب الغلط بيكون في اتجاه النسبة.

ارسم الخط الأول وحط النقط عليه، وهتلاقي القانون منطقي ومش محتاج حفظ كتير.

</div>

**Bu dersin sonunda:** bir doğru parçasını verilen oranda içten ya da dıştan bölen noktanın koordinatlarını bulabilecek, dıştan bölen noktanın hangi uçta kaldığını oranla söyleyebilecek, eksenlerin ve açıortayın bir doğru parçasını hangi oranda böldüğünü hesaplayabileceksin.

> **AYT'de yeri:** "$[AB]$'yi $\frac{|AC|}{|BC|} = 3$ oranında dıştan bölen nokta", "$AB$ doğrusu x eksenini hangi noktada keser?", "Açıortayın $[BC]$'yi kestiği nokta" gibi kısa işlem soruları gelir. Gölge, ışın ve sabit hızla hareket gibi durumlarda noktanın yerini soran yorum soruları da görülür.

## Önce hatırla

<details><summary>Bir noktanın bir doğruya uzaklığından: $A(1, 2)$ noktasının $3x + 4y - 1 = 0$ doğrusuna uzaklığı kaç birimdir?</summary>
$h = \dfrac{|3 \cdot 1 + 4 \cdot 2 - 1|}{\sqrt{3^2 + 4^2}} = \dfrac{10}{5} = 2$ birim.
</details>

<details><summary>Paralel iki doğru arasındaki uzaklıktan: $3x - 4y + 2 = 0$ ile $6x - 8y - 11 = 0$ doğruları arası kaç birimdir?</summary>
Önce katsayıları eşitle: ikinci doğru $3x - 4y - \frac{11}{2} = 0$ olur. $h = \dfrac{\left|2 - \left(-\frac{11}{2}\right)\right|}{5} = \dfrac{15/2}{5} = \dfrac{3}{2}$ birim. Katsayıları eşitlemeden $|2 - (-11)|$ yazmak yanlıştır.
</details>

## İçten bölen nokta

$A$ ve $B$ noktaları ile $[AB]$ üzerindeki bir $C$ noktası için $\frac{|AC|}{|BC|} = k$ ise $C$'ye **$[AB]$'yi $k$ oranında içten bölen nokta** denir. Önceki derslerden bu formülü tanıyorsun; şimdi nereden geldiğini görelim.

**Örnek.** $A(1, 1)$, $B(10, 7)$ ve $C \in [AB]$ için $\frac{|AC|}{|BC|} = 2$ ise $C(a, b)$ nedir?

$A$'dan yatay, $C$'den düşey çizgiler çizerek $ADC$ dik üçgenini; $C$'den yatay, $B$'den düşey çizerek $CEB$ dik üçgenini kur. $[AD] \parallel [CE]$ olduğundan bu iki üçgen benzerdir ve benzerlik oranı $\frac{|AC|}{|CB|} = 2$'dir:

$$\frac{a - 1}{10 - a} = 2 \Rightarrow a - 1 = 20 - 2a \Rightarrow a = 7, \qquad \frac{b - 1}{7 - b} = 2 \Rightarrow b = 5$$

$C(7, 5)$. Şekilde yatay kenarlar $6$ ve $3$, düşey kenarlar $4$ ve $2$: ikisinde de oran $2$.

![Koordinat düzleminde A(1, 1) ile B(10, 7) arasında mavi doğru parçası ve üzerinde kırmızı C(7, 5). A, D(7, 1), C köşeli yeşil dik üçgenin kenarları 6 ve 4; C, E(10, 5), B köşeli sarı dik üçgenin kenarları 3 ve 2.](gorsel/ayt-matematik/22-08-ic-bolme.svg "Yeşil ve sarı üçgen benzerdir. Yatay kenarlar 6 ile 3, düşey kenarlar 4 ile 2: oran hep 2.")

**Kural.** $A(x_1, y_1)$, $B(x_2, y_2)$, $C \in [AB]$ ve $\frac{|AC|}{|BC|} = k$ ise

$$C\left(\frac{x_1 + k\,x_2}{1 + k},\ \frac{y_1 + k\,y_2}{1 + k}\right)$$

Örnekte: $\left(\frac{1 + 20}{3}, \frac{1 + 14}{3}\right) = (7, 5)$.

**Oran $m : n$ verilirse.** $|AC| : |CB| = m : n$ ise formül $C = \dfrac{n \cdot A + m \cdot B}{m + n}$ biçimini alır: her uç, **karşısındaki** parçanın payıyla çarpılır. $m > n$ ise $C$, $B$'ye daha yakındır.

**Oran bütün parçaya göre verilirse.** $|AC| = t \cdot |AB|$ ise $A$'dan $B$'ye giden yolun $t$ kadarı gidilir: $C = A + t\,(B - A)$. Örneğin $|AC| = \frac{2}{3}|AB|$ ise $\frac{|AC|}{|CB|} = 2$ ile aynı noktadır.

## Dıştan bölen nokta

$C$, $AB$ **doğrusu** üzerinde ama $[AB]$ **dışında** bir nokta olsun. $\frac{|AC|}{|BC|} = k$ ise $C$'ye **$[AB]$'yi $k$ oranında dıştan bölen nokta** denir.

**Örnek.** $A(1, 2)$, $B(4, 5)$ veriliyor. $AB$ doğrusu üzerinde, $[AB]$ dışındaki $C$ noktası için $\frac{|AC|}{|BC|} = 2$ ise $C$ nedir?

$C$, $A$'ya $B$'den iki kat uzak; o hâlde $B$ tarafında, $B$'nin ötesindedir. $|AC| = 2|BC|$ ve $|AC| = |AB| + |BC|$ olduğundan $|AB| = |BC|$: $B$, $[AC]$'nin orta noktasıdır. $A$'dan $B$'ye apsis $3$, ordinat $3$ arttı; $B$'den bir adım daha: $C(7, 8)$.

Aynı sonuca benzerlikle de ulaşılır. $A$'dan ve $B$'den yatay, $C$'den düşey çizgi çiz. $[AD] \parallel [BE]$ olduğundan $ADC$ ve $BEC$ üçgenleri benzerdir:

$$\frac{a - 1}{a - 4} = 2 \Rightarrow a - 1 = 2a - 8 \Rightarrow a = 7, \qquad \frac{b - 2}{b - 5} = 2 \Rightarrow b = 8$$

![Koordinat düzleminde A(1, 2), B(4, 5) ve AB doğrusu. B'nin ötesinde kırmızı C(7, 8), yanında k = 2 yazıyor; A'nın ötesinde sarı C′(−2, −1), yanında k = 1/2 yazıyor. A, D(7, 2), C köşeli yeşil dik üçgenin yatay kenarı 6; B'den E(7, 5)'e sarı kesikli kenar 3.](gorsel/ayt-matematik/22-08-dis-bolme.svg "k = 2 iken C, B'nin ötesindedir. Yatay kenarlar 6 ile 3. k = 1/2 olsaydı nokta A'nın ötesinde, C′ olurdu.")

**Kural.** $C$, $AB$ doğrusu üzerinde, $[AB]$ dışında ve $\frac{|AC|}{|BC|} = k$ $(k \neq 1)$ ise

$$C\left(\frac{x_1 - k\,x_2}{1 - k},\ \frac{y_1 - k\,y_2}{1 - k}\right)$$

Örnekte: $\left(\frac{1 - 8}{1 - 2}, \frac{2 - 10}{1 - 2}\right) = (7, 8)$. İçten bölme formülünde $k$ yerine $-k$ yazılmış hâlidir.

### Dıştan bölen nokta hangi uçta?

**Örnek.** Aynı $A(1, 2)$, $B(4, 5)$ için $\frac{|AC|}{|BC|} = \frac{1}{2}$ olsun. Formülle

$$C\left(\frac{1 - \frac{1}{2} \cdot 4}{1 - \frac{1}{2}},\ \frac{2 - \frac{1}{2} \cdot 5}{1 - \frac{1}{2}}\right) = C(-2, -1)$$

Bu kez $C$, $A$'ya daha yakın olduğu için $A$'nın ötesindedir: $A$'dan $B$'ye giden adımın tersine bir adım atılmıştır.

- $k > 1$ ise $C$, $A$'dan daha uzaktır: **$B$'nin ötesinde** kalır.
- $0 < k < 1$ ise $C$, $B$'den daha uzaktır: **$A$'nın ötesinde** kalır.
- $k = 1$ ise dıştan bölen nokta **yoktur**. İki uca eşit uzaklıktaki tek doğru noktası orta noktadır ve o, $[AB]$'nin içindedir. Formülde de payda $1 - 1 = 0$ olur.

![Akış şeması: oran k verilir. C, A ile B arasındaysa içten bölme, payda 1 + k. Değilse k > 1 mi diye bakılır: evetse C, B'nin ötesinde; hayırsa C, A'nın ötesinde. İki durumda da dıştan bölme, payda 1 − k.](gorsel/ayt-matematik/22-08-karar.svg "Önce C'nin yerine karar ver, sonra formülü seç. Sonucu uçlara uzaklıkla kontrol et.")

**Kısa yol: parçaları say.** $\frac{|AC|}{|BC|} = 3$ ve dıştan ise $|AC| = 3$ parça, $|BC| = 1$ parça; o hâlde $|AB| = 2$ parça. $C$, $B$'den $|AB|$'nin yarısı kadar daha ileridedir: $C = B + \frac{1}{2}(B - A)$.

## Eksenler doğru parçasını hangi oranda böler?

**Örnek.** $A(1, 4)$ ve $B(7, -2)$ veriliyor. $[AB]$, x eksenini $P$ noktasında kesiyor. $P$ nedir?

$A$'nın x eksenine uzaklığı $4$, $B$'ninki $2$. $A$'dan ve $B$'den eksene indirilen dikmelerle oluşan iki dik üçgen benzerdir; bu yüzden

$$\frac{|AP|}{|PB|} = \frac{4}{2} = 2 \quad\Rightarrow\quad P\left(\frac{1 + 2 \cdot 7}{3},\ \frac{4 + 2 \cdot (-2)}{3}\right) = P(5, 0)$$

![Koordinat düzleminde A(1, 4) ile B(7, −2) arasında mavi doğru parçası, x eksenini kırmızı P(5, 0) noktasında kesiyor. A'dan eksene yeşil kesikli dikme 4 birim, B'den eksene sarı kesikli dikme 2 birim.](gorsel/ayt-matematik/22-08-eksen.svg "Dikmelerin boyu 4 ve 2. P, doğru parçasını aynı oranda, 2'ye 1 böler.")

**Kural.** x ekseni, $AB$ doğrusunu $\frac{|AP|}{|PB|} = \frac{|y_1|}{|y_2|}$ oranında böler. y ekseni için oran $\frac{|x_1|}{|x_2|}$'dir.

- $y_1$ ile $y_2$ **ters işaretliyse** $A$ ve $B$ eksenin iki yanındadır: x ekseni $[AB]$'yi **içten** böler.
- **Aynı işaretliyse** $A$ ve $B$ eksenin aynı yanındadır: $AB$ doğrusu x eksenini **dıştan** bölen noktada keser.

Örneğin $A(1, 6)$ ve $B(3, 2)$ için oran $\frac{6}{2} = 3$ ve dıştandır: $P\left(\frac{1 - 9}{1 - 3}, 0\right) = P(4, 0)$.

## Açıortay ile bölme

Geometriden **açıortay teoremini** hatırla: $ABC$ üçgeninde $A$ köşesinden çizilen iç açıortay $[BC]$'yi $D$'de keserse

$$\frac{|BD|}{|DC|} = \frac{|AB|}{|AC|}$$

Yani iç açıortay karşı kenarı, komşu kenarların oranında **içten** böler.

**Örnek.** $A(1, 1)$, $B(4, 5)$, $C(7, -7)$ köşeli üçgende $A$'dan çizilen iç açıortay $[BC]$'yi $D$'de kesiyor. $D$ nedir?

$|AB| = \sqrt{9 + 16} = 5$, $|AC| = \sqrt{36 + 64} = 10$. $\frac{|BD|}{|DC|} = \frac{1}{2}$; $D$, $[BC]$'yi $\frac{1}{2}$ oranında içten böler:

$$D\left(\frac{4 + \frac{1}{2} \cdot 7}{1 + \frac{1}{2}},\ \frac{5 + \frac{1}{2} \cdot (-7)}{1 + \frac{1}{2}}\right) = D(5, 1)$$

![ABC üçgeni açık mavi: A(1, 1), B(4, 5), C(7, −7). AB kenarında 5, AC kenarında 10 yazıyor. A'dan çizilen kırmızı kesikli açıortay BC kenarını kırmızı D noktasında kesiyor; A'daki iki eş açı kırmızı yaylarla gösterilmiş.](gorsel/ayt-matematik/22-08-aciortay.svg "D, kısa kenara bitişik B köşesine daha yakındır: BD, DC'nin yarısıdır.")

Dış açıortay ise $BC$ doğrusunu aynı oranda **dıştan** böler. Bu üçgende dış açıortayın $BC$ doğrusunu kestiği nokta $\left(\frac{4 - \frac{1}{2} \cdot 7}{1 - \frac{1}{2}}, \frac{5 + \frac{7}{2}}{1 - \frac{1}{2}}\right) = (1, 17)$ olur; $k < 1$ olduğundan $B$'nin ötesindedir.

## ÖSYM tuzakları

> **$k$'yı yanlış uca yazmak:** $\frac{|AC|}{|BC|} = k$ ise $k$, **$B$'nin** koordinatlarıyla çarpılır. Sonucu "hangi uca daha yakın?" sorusuyla kontrol et.

> **Dıştan bölmede işaret hatası:** Pay $x_1 - kx_2$, payda $1 - k$'dır. Payı eksiyle yazıp paydayı $1 + k$ bırakmak ya da tersini yapmak yanlış nokta verir.

> **Dıştan bölen noktayı yanlış tarafa koymak:** $k > 1$ ise $C$, $B$'nin ötesinde; $k < 1$ ise $A$'nın ötesindedir. $\frac{|AC|}{|BC|} = \frac{1}{3}$ verilip $C$'yi $B$'nin ötesinde arayan, seçeneklerdeki hazır yanlışı bulur.

> **$\frac{|AC|}{|AB|}$ ile $\frac{|AC|}{|CB|}$'yi karıştırmak:** $|AC| = \frac{1}{4}|AB|$ ise $\frac{|AC|}{|CB|} = \frac{1}{3}$'tür, $\frac{1}{4}$ değil.

> **$k = 1$ için dıştan nokta aramak:** İki uca eşit uzaklıktaki doğru noktası yalnızca orta noktadır; $[AB]$'yi dıştan $1$ oranında bölen nokta yoktur.

## Kendini dene

### Soru 1
$A(-3, 1)$ ve $B(6, 7)$ noktalarını birleştiren doğru parçası y eksenini $P$ noktasında kesiyor.

Buna göre $P$ noktası aşağıdakilerden hangisidir?

A) $(0, 2)$
B) $(0, 3)$
C) $(0, 4)$
D) $(0, 5)$
E) $(0, 6)$

**Cevap:** B
**Çözüm:** y eksenine uzaklıklar $|-3| = 3$ ve $6$: $\frac{|AP|}{|PB|} = \frac{1}{2}$. $P\left(\frac{-3 + \frac{1}{2} \cdot 6}{\frac{3}{2}}, \frac{1 + \frac{1}{2} \cdot 7}{\frac{3}{2}}\right) = (0, 3)$. Oranı ters alan ($2$) $(0, 5)$ bulur; $(0, 4)$, orta noktanın ordinatıdır.

### Soru 2
$A(-4, 10)$ ve $B(16, -10)$ noktaları veriliyor. $[AB]$ üzerindeki $C$ noktası için $|AC| : |CB| = 3 : 2$'dir.

Buna göre $C$ noktası aşağıdakilerden hangisidir?

A) $(0, 6)$
B) $(4, 2)$
C) $(6, 0)$
D) $(8, -2)$
E) $(12, -6)$

**Cevap:** D
**Çözüm:** Her uç, karşısındaki parçanın payıyla çarpılır: $C = \frac{2A + 3B}{5} = \left(\frac{-8 + 48}{5}, \frac{20 - 30}{5}\right) = (8, -2)$. $|AC| > |CB|$ olduğundan $C$, $B$'ye yakındır. Payları ters çarpan $(4, 2)$ bulur, bu nokta $A$'ya yakındır; $(6, 0)$ orta noktadır.

### Soru 3
$A(1, 2)$, $B(3, 5)$ ve $C(9, 14)$ noktaları doğrusaldır.

Buna göre $C$ noktası, $[AB]$'yi dıştan hangi oranda böler? ($\frac{|AC|}{|BC|}$)

A) $\frac{3}{4}$
B) $\frac{4}{3}$
C) $\frac{3}{2}$
D) $3$
E) $4$

**Cevap:** B
**Çözüm:** $A$'dan $B$'ye adım $(2, 3)$; $A$'dan $C$'ye $(8, 12)$, yani $4$ adım; $B$'den $C$'ye $(6, 9)$, $3$ adım. $\frac{|AC|}{|BC|} = \frac{4}{3}$. $4$, $\frac{|AC|}{|AB|}$; $3$, $\frac{|BC|}{|AB|}$; $\frac{3}{4}$ ise oranın tersidir.

## Özet kartı

- İçten: $\frac{|AC|}{|BC|} = k$ ise $C\left(\frac{x_1 + kx_2}{1 + k}, \frac{y_1 + ky_2}{1 + k}\right)$.
- Dıştan: $C\left(\frac{x_1 - kx_2}{1 - k}, \frac{y_1 - ky_2}{1 - k}\right)$, $k \neq 1$.
- Dıştan bölmede $k > 1$ ise $C$, $B$'nin ötesinde; $k < 1$ ise $A$'nın ötesindedir.
- $|AC| : |CB| = m : n$ ise $C = \frac{nA + mB}{m + n}$; $|AC| = t|AB|$ ise $C = A + t(B - A)$.
- x ekseni $AB$'yi $\frac{|y_1|}{|y_2|}$ oranında böler: ordinatlar ters işaretliyse içten, aynı işaretliyse dıştan.
- İç açıortay karşı kenarı komşu kenarlar oranında içten, dış açıortay dıştan böler.

## Sonraki adım

Alıştırmaya geç (aşağıdaki düğme). Doğrunun analitik incelenmesi bu dersle bitiyor. Sonraki ders **Çemberin Standart Denklemi**: bu ünitede kullandığın iki nokta arasındaki uzaklık formülüyle, merkezi ve yarıçapı verilen çemberin denklemini yazacaksın.
