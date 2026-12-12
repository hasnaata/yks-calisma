---
baslik: Türev Yardımıyla Bir Fonksiyonun Grafiğinin Çizimi
ders: ayt-matematik
sure: 25 dk
kaynak: MEBİ Konu Özeti 46c71b0699
guncelleme: 2026-12-12
---
# Türev Yardımıyla Bir Fonksiyonun Grafiğinin Çizimi

<div class="giris" dir="rtl" lang="ar">

**الدرس ده عن إيه؟** عن إزاي ترسم شكل دالة كثيرة الحدود (polinom fonksiyon) بنفسك، باستخدام المشتقة (türev).

- هتمشي على خطوات ثابتة: مجموعة التعريف (tanım kümesi)، النقط اللي بتقطع فيها المحاور، وجدول إشارة المشتقة.
- هتعرف إن الجذر البسيط (tek katlı kök) الرسمة بتقطع عنده محور x، والجذر المكرر (çift katlı kök) بتلمسه بس.
- هتكتب معادلة المماس (teğet) عند نقطة، وتعرف شرط التوازي (eğimler eşit) والتعامد (eğimlerin çarpımı −1).

**ليه مهم؟** أسئلة AYT كتير بتديك رسمة الدالة أو رسمة المشتقة وتسألك عن الزيادة والنقصان والقيم العظمى والصغرى، والدرس ده بيجمع كل ده في طريقة واحدة.

لو مشيت الخطوات بالترتيب، أي رسمة هتطلع معاك صح.

</div>

**Bu dersin sonunda:** bir polinom fonksiyonun grafiğini türevle adım adım çizebilecek, grafiği ya da türevinin grafiği verilen fonksiyonun artan–azalan aralıklarını ve ekstremumlarını okuyabilecek, eğrinin bir noktadaki teğetinin denklemini yazabileceksin.

> **AYT'de yeri:** Her yıl türev uygulamalarından birkaç soru gelir. Bu dersten gelen kalıplar: "$f'$ fonksiyonunun grafiği verilmiştir, buna göre hangileri doğrudur?", "grafiği verilen $f$ için $f(x) \cdot f'(x) < 0$ eşitsizliğini sağlayan tam sayılar", "$x^3 - 3x + k = 0$ denkleminin üç farklı reel kökü olması için $k$", "eğrinin $x = a$ noktasındaki teğetinin denklemi" ve "teğeti verilen doğruya paralel ya da dik olan nokta".

## Önce hatırla

<details><summary>Ekstremum noktalarından: $f(x) = x^3$ için $f'(0) = 0$'dır. $x = 0$ noktası bir ekstremum noktası mıdır?</summary>
Hayır. $f'(x) = 3x^2$, $0$'ın solunda da sağında da pozitiftir; fonksiyon $0$'dan önce de sonra da artandır. Türevin işareti değişmediği için yön değişmez, ekstremum yoktur. $f'(x_0) = 0$ olması tek başına yetmez; $f'$'nin $x_0$'da **işaret değiştirmesi** gerekir.
</details>

<details><summary>Ekstremum noktalarından: $f(x) = |x - 2|$ fonksiyonunun $x = 2$'de türevi var mıdır, ekstremumu var mıdır?</summary>
$x = 2$ bir kırılma noktasıdır; soldan eğim $-1$, sağdan eğim $1$ olduğu için türev yoktur. Ama $f(2) = 0$ ve fonksiyon her yerde $0$'dan büyük ya da eşit olduğu için $(2, 0)$ bir yerel (hatta mutlak) minimum noktasıdır. Türevin olmadığı yerde de ekstremum olabilir.
</details>

## Grafik çizmenin adımları

Şimdiye kadar türevle bir fonksiyonun nerede arttığını, nerede azaldığını ve tepe ile çukur noktalarını buldun. Bu bilgileri birleştirince, birkaç nokta hesaplayarak bir polinomun grafiğini çizebilirsin.

![Beş adımlık akış şeması: 1. Tanım kümesi; 2. Eksen kesişimleri, f(0) ve f(x) = 0; 3. f′(x) = 0 çöz, işaret tablosu yap; 4. Ekstremum değerlerini hesapla; 5. Uç davranış, sonra çiz.](gorsel/ayt-matematik/19-03-adimlar.svg "Adımları bu sırayla yaparsan grafikteki her önemli nokta elinde olur.")

1. **Tanım kümesi.** Polinomlar bütün reel sayılarda tanımlıdır. Soruda bir aralık verilmişse grafik yalnızca o aralıkta çizilir.
2. **Eksenleri kestiği noktalar.** $x = 0$ yazıp $f(0)$'ı bul (y eksenini kestiği nokta), $f(x) = 0$ denklemini çözüp kökleri bul (x eksenini kestiği ya da ona değdiği noktalar).
3. **Türev ve işaret tablosu.** $f'(x) = 0$ denkleminin köklerini bul, $f'$'nin işaretini tabloya yaz. $f' > 0$ olan aralıkta $f$ artan, $f' < 0$ olan aralıkta azalandır.
4. **Ekstremum değerleri.** $f'$'nin işaret değiştirdiği noktalarda $f$'nin değerini hesapla.
5. **Uç davranış.** $x$ çok büyüdüğünde ve çok küçüldüğünde $f(x)$'in işaretine bak: polinomda bunu en büyük dereceli terim belirler.

**Örnek.** $f(x) = x^3 - 3x$ fonksiyonunun grafiğini çizelim.

- Tanım kümesi: $\mathbb{R}$.
- $f(0) = 0$: grafik orijinden geçer. $x^3 - 3x = x(x^2 - 3) = 0$ ise $x = 0$, $x = -\sqrt{3}$, $x = \sqrt{3}$.
- $f'(x) = 3x^2 - 3 = 3(x - 1)(x + 1)$; kökler $x = -1$ ve $x = 1$.

| $x$ | $(-\infty, -1)$ | $-1$ | $(-1, 1)$ | $1$ | $(1, \infty)$ |
|---|---|---|---|---|---|
| $f'(x)$ | $+$ | $0$ | $-$ | $0$ | $+$ |
| $f(x)$ | artan | yerel maks $2$ | azalan | yerel min $-2$ | artan |

- $f(-1) = -1 + 3 = 2$ ve $f(1) = 1 - 3 = -2$.
- Baş terim $x^3$: $x$ çok büyükken $f(x)$ çok büyük pozitif, $x$ çok küçükken (büyük negatif) $f(x)$ çok küçük negatif olur. Grafik soldan aşağıdan gelir, sağa doğru yukarı gider.

![Koordinat düzleminde f(x) = x³ − 3x grafiği. Eğri soldan aşağıdan geliyor, x eksenini −√3'te kesiyor, (−1, 2) noktasında yerel maksimuma çıkıyor, orijinden geçerek iniyor, (1, −2) noktasında yerel minimuma ulaşıyor, sonra x eksenini √3'te kesip yukarı çıkıyor.](gorsel/ayt-matematik/19-03-kubik.svg "İşaret tablosundaki artan–azalan–artan sırası grafikte tepe ve çukur olarak görünür.")

**Kural.** Türevin işaret tablosu grafiğin iskeletidir: $f'$'nin $+$'dan $-$'ye geçtiği yerde tepe (yerel maksimum), $-$'den $+$'ya geçtiği yerde çukur (yerel minimum) vardır. Bu noktaların yüksekliğini $f$'de yerine yazarak bulursun.

### Uç davranış: baş terime bak

Polinom $f(x) = a_n x^n + \dots$ ise grafiğin iki ucunu $a_n x^n$ belirler.

| Baş terim | Sol uç ($x \to -\infty$) | Sağ uç ($x \to \infty$) |
|---|---|---|
| Tek derece, $a_n > 0$ (örn. $x^3$) | aşağı | yukarı |
| Tek derece, $a_n < 0$ (örn. $-x^3$) | yukarı | aşağı |
| Çift derece, $a_n > 0$ (örn. $x^4$) | yukarı | yukarı |
| Çift derece, $a_n < 0$ (örn. $-x^4$) | aşağı | aşağı |

## Tek katlı ve çift katlı kök

**Örnek.** $f(x) = x(x - 3)^2$ fonksiyonunun grafiğini çizelim.

- Kökler: $x = 0$ (tek katlı) ve $x = 3$ (çift katlı, çünkü $(x - 3)$ çarpanı iki kez var).
- $f(x) = x^3 - 6x^2 + 9x$, $f'(x) = 3x^2 - 12x + 9 = 3(x - 1)(x - 3)$; kökler $1$ ve $3$.
- İşaret: $x < 1$ iken $f' > 0$, $1 < x < 3$ iken $f' < 0$, $x > 3$ iken $f' > 0$.
- $f(1) = 1 \cdot 4 = 4$ (yerel maks), $f(3) = 0$ (yerel min).

![Koordinat düzleminde f(x) = x(x − 3)² grafiği. Eğri orijinde x eksenini kesip geçiyor, (1, 4) noktasında yerel maksimuma çıkıyor, iniyor ve (3, 0) noktasında x eksenine değip geri yukarı dönüyor. Orijin tek katlı kök, 3 çift katlı kök olarak işaretli.](gorsel/ayt-matematik/19-03-cift-kok.svg "Tek katlı kökte grafik ekseni keser; çift katlı kökte eksene teğet olup aynı tarafa geri döner.")

$x = 3$'te grafik x eksenine **teğettir**: eksenin altına geçmez, değip geri döner. Bu yüzden orası aynı zamanda bir yerel minimumdur.

**Kural.** $f(x) = 0$ denkleminin

- **tek katlı** (ya da tek sayıda katlı) kökünde grafik x eksenini **keser**, $f$ işaret değiştirir;
- **çift katlı** kökünde grafik x eksenine **teğet** olur, $f$ işaret değiştirmez ve o nokta bir yerel ekstremumdur.

Aynı kural türeve de uygulanır: $f'$'nin çift katlı kökünde $f'$ işaret değiştirmez, $f$'nin orada ekstremumu **yoktur**.

## Türevin grafiğinden fonksiyonu okumak

AYT'de çoğu zaman $f$'nin değil, $f'$'nin grafiği verilir. O zaman grafiğe "yükseklik" gözüyle değil, **işaret** gözüyle bakarsın.

**Örnek.** Aşağıda $f'$'nin grafiği verilmiştir. $f$'nin artan–azalan olduğu aralıkları ve ekstremum noktalarını bulalım.

![Koordinat düzleminde y = f′(x) grafiği. Eğri −2'den önce x ekseninin üstünde (yeşil, +), −2 ile 1 arasında altında (kırmızı, −), 1 ile 3 arasında üstünde (+), 3'te x eksenine değip geri yukarı dönüyor ve 3'ten sonra yine üstünde (+). 3'ün altında işaret değişmiyor notu var.](gorsel/ayt-matematik/19-03-turev-grafigi.svg "Grafiğin x ekseninin üstünde mi altında mı olduğuna bak; yüksekliği önemli değil.")

| $x$ | $(-\infty, -2)$ | $-2$ | $(-2, 1)$ | $1$ | $(1, 3)$ | $3$ | $(3, \infty)$ |
|---|---|---|---|---|---|---|---|
| $f'(x)$ | $+$ | $0$ | $-$ | $0$ | $+$ | $0$ | $+$ |
| $f(x)$ | artan | yerel maks | azalan | yerel min | artan | ekstremum yok | artan |

- $x = -2$'de $f'$, $+$'dan $-$'ye geçiyor: $f$'nin **yerel maksimumu** var.
- $x = 1$'de $-$'den $+$'ya geçiyor: **yerel minimum**.
- $x = 3$'te $f'(3) = 0$ ama $f'$ işaret değiştirmiyor: $f$ orada yatay teğetli bir noktadan geçer, ekstremum **yoktur**.

**Kural.** $f'$'nin grafiğinde x ekseninin **üstü** $f$'nin arttığı, **altı** azaldığı aralıklardır. $f'$'nin x eksenini **kestiği** noktalar $f$'nin ekstremum noktalarıdır; $f'$'nin x eksenine yalnızca **değdiği** noktalar ekstremum değildir.

> **Tuzak:** $f'$'nin grafiğinin en alçak noktasını $f$'nin minimumu sanmak. $f'$'nin tepe ve çukurları $f$'nin ekstremumları değildir; $f$'nin ekstremumları $f'$'nin **sıfır olup işaret değiştirdiği** yerlerdedir.

## Eğim ve teğet doğrusu

Türev, eğrinin bir noktasındaki teğet doğrusunun eğimidir: $m = f'(x_0)$. Teğetin denklemini yazmak için önce doğrunun eğimini ve denklemini hatırlayalım.

| Doğru nasıl verilmiş? | Eğim |
|---|---|
| $y = mx + n$ | $m$ |
| $ax + by + c = 0$ | $m = -\frac{a}{b}$ |
| x ekseniyle pozitif yönde $\alpha$ açısı yapıyor | $m = \tan\alpha$ |
| $A(x_1, y_1)$ ve $B(x_2, y_2)$ noktalarından geçiyor | $m = \frac{y_2 - y_1}{x_2 - x_1}$ |

Eğimleri $m_1$ ve $m_2$ olan $d_1$ ve $d_2$ doğruları için:

- **Paralel:** $d_1 \parallel d_2 \iff m_1 = m_2$ (iki doğru x ekseniyle aynı açıyı yapar).
- **Dik:** $d_1 \perp d_2 \iff m_1 \cdot m_2 = -1$.

$A(x_0, y_0)$ noktasından geçen, eğimi $m$ olan doğru: $y - y_0 = m(x - x_0)$.

**Örnek.** $f(x) = x^2 - 4x + 5$ eğrisinin $x = 3$ apsisli noktasındaki teğetinin denklemini bulalım.

- Nokta: $f(3) = 9 - 12 + 5 = 2$, yani $A(3, 2)$.
- Eğim: $f'(x) = 2x - 4$, $f'(3) = 2$.
- Teğet: $y - 2 = 2(x - 3)$, yani $y = 2x - 4$.

![Koordinat düzleminde f(x) = x² − 4x + 5 parabolü, tepe noktası (2, 1). A(3, 2) noktasında parabole değen kırmızı teğet doğrusu y = 2x − 4. A'dan sağa 1 birim, yukarı 2 birim çizilmiş sarı kesikli eğim üçgeni.](gorsel/ayt-matematik/19-03-teget.svg "Teğet, eğriye A noktasında değer; eğimi f′(3) = 2 olduğu için sağa 1 birimde yukarı 2 birim çıkar.")

**Kural.** Teğet denklemi için iki şey gerekir: **nokta** $(x_0, f(x_0))$ ve **eğim** $f'(x_0)$. Sonra $y - f(x_0) = f'(x_0)(x - x_0)$ yazılır.

**Örnek 2 (paralel teğet).** $f(x) = x^2 + 1$ eğrisinin hangi noktasındaki teğeti $y = 4x - 7$ doğrusuna paraleldir?

Paralel ise eğimler eşittir: $f'(x) = 2x = 4$, $x = 2$. Nokta $(2, f(2)) = (2, 5)$; teğet $y - 5 = 4(x - 2)$, yani $y = 4x - 3$.

**Örnek 3 (dik doğru).** Aynı eğride teğeti $x + 2y - 6 = 0$ doğrusuna dik olan nokta: bu doğrunun eğimi $-\frac{1}{2}$, dik teğetin eğimi $m$ için $m \cdot \left(-\frac{1}{2}\right) = -1$, $m = 2$. $2x = 2$, $x = 1$; nokta $(1, 2)$.

> **Tuzak:** $ax + by + c = 0$ doğrusunun eğimini $\frac{a}{b}$ ya da $-\frac{b}{a}$ yazmak. Doğruyu $y$'ye göre çöz: $y = -\frac{a}{b}x - \frac{c}{b}$; eğim $-\frac{a}{b}$'dir.

## Grafikle kök sayısı

Grafiği çizmek, denklemin kaç kökü olduğunu da gösterir.

**Örnek.** $x^3 - 3x + k = 0$ denkleminin üç farklı reel kökü olması için $k$ hangi aralıkta olmalıdır?

$g(x) = x^3 - 3x + k$ grafiği, yukarıda çizdiğin $x^3 - 3x$ grafiğinin $k$ birim yukarı kaydırılmışıdır. Yerel maks değeri $2 + k$, yerel min değeri $-2 + k$ olur. Grafiğin x eksenini üç kez kesmesi için tepe eksenin **üstünde**, çukur eksenin **altında** kalmalı:

$$2 + k > 0 \quad \text{ve} \quad -2 + k < 0 \quad\Rightarrow\quad -2 < k < 2$$

$k = 2$ ya da $k = -2$ olursa ekstremumlardan biri eksene değer: o kök çift katlı olur ve farklı kök sayısı $2$'ye düşer.

## ÖSYM tuzakları

> **$f'(x_0) = 0$ ise ekstremum var sanmak:** Türevin çift katlı kökünde işaret değişmez. Önce işaret tablosunu yap, sonra karar ver.

> **$f$ ile $f'$ grafiğini karıştırmak:** Soruda hangi grafiğin verildiğini oku. $f'$ grafiği verilmişse x ekseninin üstü "artan", altı "azalan" demektir; eğrinin inip çıkması bir şey söylemez.

> **Çift katlı kökü kesişim saymak:** $(x - a)^2$ çarpanında grafik eksene değer ama geçmez; işaret iki tarafta da aynıdır.

> **Teğette noktayı unutmak:** Eğim $f'(x_0)$'dır ama doğru $(x_0, f(x_0))$ noktasından geçer; $f(x_0)$'ı hesaplamadan denklem yazılamaz.

> **Dik doğruda yalnızca işaret değiştirmek:** Eğimi $2$ olan doğruya dik doğrunun eğimi $-2$ değil, $-\frac{1}{2}$'dir: $m_1 \cdot m_2 = -1$.

## Kendini dene

### Soru 1
$f(x) = x^3 - 12x$ fonksiyonu aşağıdaki aralıkların hangisinde azalandır?

A) $(-\infty, -2)$
B) $(-3, 0)$
C) $(-1, 1)$
D) $(0, 3)$
E) $(2, \infty)$

**Cevap:** C
**Çözüm:** $f'(x) = 3x^2 - 12 = 3(x - 2)(x + 2)$; $f'$, $(-2, 2)$ aralığında negatif, dışında pozitiftir. $(-1, 1)$ bu aralığın içinde kaldığı için $f$ orada azalandır. $(-3, 0)$ ve $(0, 3)$ aralıklarının bir parçası $f'$'nin pozitif olduğu bölgeye taşar; A ve E'de ise $f$ artandır.

### Soru 2
$f(x) = x^3 - 2x$ eğrisinin $x = 1$ apsisli noktasındaki teğeti x eksenini hangi apsisli noktada keser?

A) $-2$
B) $-1$
C) $1$
D) $2$
E) $3$

**Cevap:** D
**Çözüm:** $f(1) = -1$, $f'(x) = 3x^2 - 2$ ve $f'(1) = 1$. Teğet $y + 1 = 1 \cdot (x - 1)$, yani $y = x - 2$; $y = 0$ için $x = 2$. $-2$, teğetin y eksenini kestiği ordinattır; $-1$ ise teğet noktasının ordinatıdır.

### Soru 3
$f'(x) = x^2(x - 3)$ olduğuna göre $f$ fonksiyonunun yerel minimum noktasının apsisi kaçtır?

A) $0$
B) $1$
C) $2$
D) $3$
E) $4$

**Cevap:** D
**Çözüm:** $f'$'nin kökleri $0$ (çift katlı) ve $3$. $x = 0$'ın iki yanında $f'$ negatiftir, işaret değişmez: ekstremum yok. $x = 3$'te $f'$, $-$'den $+$'ya geçer: yerel minimum. $0$'ı seçen, çift katlı kökte işaret değişmediğini atlamıştır.

## Özet kartı

- Adımlar: tanım kümesi, eksen kesişimleri, $f'$ işaret tablosu, ekstremum değerleri, uç davranış.
- $f'$, $+$'dan $-$'ye geçerse yerel maks; $-$'den $+$'ya geçerse yerel min; işaret değişmezse ekstremum yok.
- $f(x) = 0$'ın tek katlı kökünde grafik ekseni keser, çift katlı kökünde eksene teğet olur.
- $f'$ grafiği verilmişse: x ekseninin üstü $f$ artan, altı $f$ azalan.
- Eğim: $y = mx + n$ ise $m$; $ax + by + c = 0$ ise $-\frac{a}{b}$; paralelde $m_1 = m_2$, dikte $m_1 \cdot m_2 = -1$.
- Teğet: $y - f(x_0) = f'(x_0)(x - x_0)$.

## Sonraki adım

Alıştırmaya geç (aşağıdaki düğme). Sonraki ders **Maksimum ve Minimum Problemleri**: bugün grafikte gördüğün tepe ve çukur noktalarını, "en az malzeme", "en büyük alan", "en çok kâr" gibi günlük hayat sorularını çözmek için kullanacaksın.
