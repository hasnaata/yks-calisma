---
baslik: Fonksiyon Grafiğinin Eksenleri Kestiği Noktalar, Fonksiyonun Pozitif ve Negatif Olduğu Aralıklar
ders: ayt-matematik
sure: 25 dk
kaynak: MEBİ Konu Özeti 26c23bee21
guncelleme: 2026-12-12
---
# Fonksiyon Grafiğinin Eksenleri Kestiği Noktalar, Fonksiyonun Pozitif ve Negatif Olduğu Aralıklar

<div class="giris" dir="rtl" lang="ar">

**الدرس ده عن إيه؟** عن النقط اللي رسمة الدالة بتقطع فيها المحاور (eksenleri kestiği noktalar)، وعن الفترات اللي الدالة فيها موجبة (pozitif) أو سالبة (negatif).

- هتعرف إن الرسمة بتقطع محور x عند جذور (kökler) الدالة، وبتقطع محور y عند قيمة الدالة لما x تبقى صفر.
- هتقرا من الرسمة فين الدالة فوق محور x (موجبة) وفين تحته (سالبة).
- هتتعلم تطلّع إشارة الدالة من القانون بنفسك: تحط الجذور على خط الأعداد وتجرّب رقم في كل فترة، وتاخد بالك من الجذر المكرر (çift katlı kök).

**ليه مهم؟** أسئلة زي «كام عدد صحيح بيخلّي الدالة سالبة؟» و«مساحة المثلث اللي بتعمله الرسمة مع المحاور» بتيجي كتير في AYT، والدرس ده أساس درس التزايد والتناقص اللي بعده.

الفكرة بسيطة: اسأل نفسك الرسمة فوق ولا تحت محور x، والباقي هييجي لوحده.

</div>

**Bu dersin sonunda:** bir fonksiyonun grafiğinin x ve y eksenini kestiği noktaları kuralından ya da grafiğinden bulabilecek, fonksiyonun pozitif ve negatif olduğu aralıkları grafikten okuyup çarpanlarına ayrılmış kuraldan hesaplayabileceksin.

> **AYT'de yeri:** "Grafiğin eksenleri kestiği noktaların oluşturduğu üçgenin alanı kaçtır?", "Grafiği verilen $f$ için $f(x) < 0$ (ya da $x \cdot f(x) \leq 0$) eşitsizliğini sağlayan kaç tam sayı vardır?" ve "Grafik x eksenini $x = 3$'te kestiğine göre $m$ kaçtır?" kalıpları gelir. Grafik okuma sorularının çoğu bu dersteki iki soruya dayanır: grafik eksenle nerede buluşuyor, x ekseninin üstünde mi altında mı?

## Önce hatırla

<details><summary>Önceki dersten: Eğimi $-2$ olan ve $(1, 4)$ noktasından geçen doğru y eksenini hangi noktada keser?</summary>
$y - 4 = -2(x - 1)$, yani $y = -2x + 6$. y ekseninde $x = 0$ olduğundan $y = 6$: nokta $(0, 6)$. Bu derste her fonksiyon için aynı işi yapacaksın: y eksenini kestiği nokta $(0, f(0))$'dır.
</details>

<details><summary>Önceki dersten: Depodaki yakıt $f(x) = 48 - 0{,}08x$ litre ($x$ km) ise depo kaçıncı kilometrede boşalır?</summary>
Depo boşken $f(x) = 0$: $48 - 0{,}08x = 0$, $x = 600$ km. Grafikteki "depo boş" noktası $(600, 0)$, yani grafiğin **x eksenini kestiği nokta**ydı. $x < 600$ iken yakıt pozitif, grafik x ekseninin üstündedir.
</details>

## Grafik eksenleri nerede keser?

**Örnek.** $f(x) = x^2 - 2x - 8$ fonksiyonunun grafiği eksenleri hangi noktalarda keser?

- **x ekseni:** Bu eksen üzerindeki her noktanın ordinatı $0$'dır. $y = 0$ yaz: $x^2 - 2x - 8 = 0$, $(x + 2)(x - 4) = 0$, yani $x = -2$ ya da $x = 4$. Noktalar $A(-2, 0)$ ve $B(4, 0)$.
- **y ekseni:** Bu eksen üzerindeki her noktanın apsisi $0$'dır. $x = 0$ yaz: $f(0) = -8$. Nokta $C(0, -8)$.

![Koordinat düzleminde yukarı açılan bir parabol. x eksenini kırmızı A(−2, 0) ve B(4, 0) noktalarında, y eksenini yeşil C(0, −8) noktasında kesiyor.](gorsel/ayt-matematik/01-02-kesim.svg "Kırmızı noktalar f(x) = 0 denkleminin kökleri, yeşil nokta f(0) değeridir.")

Bu üç nokta bir üçgen oluşturur: taban $|AB| = 4 - (-2) = 6$, yükseklik $C$'nin x eksenine uzaklığı $8$. Alan $\frac{6 \cdot 8}{2} = 24$ birimkare.

**Kural.** $y = f(x)$ fonksiyonunun grafiği

- **x eksenini**, $f(x) = 0$ denkleminin kökleri olan $x$ değerlerinde keser: noktalar $(r, 0)$ biçimindedir.
- **y eksenini**, $x = 0$ için bulunan $y = f(0)$ değerinde keser: nokta $(0, f(0))$'dır.

![Karar şeması: Hangi eksen? x ekseni için y = 0 yaz, f(x) = 0 çöz, kökler (r, 0); sonra kökler arası işaret bul. y ekseni için x = 0 yaz, f(0) hesapla, nokta (0, f(0)).](gorsel/ayt-matematik/01-02-adimlar.svg "Hangi eksen soruluyorsa öbür koordinatı sıfır yap.")

$0$ tanım kümesindeyse grafik y eksenini **tam bir noktada** keser; çünkü fonksiyon $0$'a tek bir değer verir. x eksenini ise hiç kesmeyebilir, bir kez ya da birçok kez kesebilir: bu, $f(x) = 0$ denkleminin kaç kökü olduğuna bağlıdır.

### Polinomlarda sabit terim

**Örnek.** $f(x) = (x - 1)(x + 2)(x - 3)$ için:

- x ekseni: çarpanlardan biri sıfır olmalı, $x = 1$, $x = -2$, $x = 3$. Üç nokta.
- y ekseni: $f(0) = (-1) \cdot 2 \cdot (-3) = 6$. Nokta $(0, 6)$.

Çarpımı açarsan $f(x) = x^3 - 2x^2 - 5x + 6$ olur: $x$'li bütün terimler $x = 0$'da sıfırlanır, geriye **sabit terim** kalır.

**Kural.** Polinom fonksiyonlarda grafiğin y eksenini kestiği noktanın ordinatı **sabit terime** eşittir. İkinci dereceden $f(x) = ax^2 + bx + c$ fonksiyonunun grafiği y eksenini mutlaka bir noktada, $(0, c)$ noktasında keser.

**Örnek 2 (doğru).** $2x + 3y = 12$ doğrusu: $y = 0$ için $x = 6$, $x = 0$ için $y = 4$. Doğru eksenleri $(6, 0)$ ve $(0, 4)$'te keser; eksenlerle oluşturduğu üçgenin alanı $\frac{6 \cdot 4}{2} = 12$.

**Örnek 3 (parametre).** $f(x) = x^2 - (m + 2)x + 2m - 4$ grafiği orijinden geçiyorsa $m$ kaçtır ve grafik x eksenini başka hangi noktada keser?

Orijin hem x hem y ekseni üzerindedir, yani $f(0) = 0$: $2m - 4 = 0$, $m = 2$. O zaman $f(x) = x^2 - 4x = x(x - 4)$; öbür kesim noktası $(4, 0)$.

**Örnek 4 (kaydırılmış fonksiyon).** Yukarıdaki $f(x) = x^2 - 2x - 8$ için $g(x) = f(x - 3)$ grafiği eksenleri nerede keser?

- x ekseni: $f(x - 3) = 0$ olmalı. $f$ yalnızca $-2$ ve $4$'te sıfır olduğundan $x - 3 = -2$ ya da $x - 3 = 4$: $x = 1$ ve $x = 7$.
- y ekseni: $g(0) = f(0 - 3) = f(-3) = 9 + 6 - 8 = 7$.

> **Tuzak:** $f(x - 3)$'ün kökleri $f$'nin köklerinin $3$ eksiği değil, $3$ fazlasıdır. Parantezin içini köke eşitle: $x - 3 = -2$.

## Pozitif ve negatif olduğu aralıklar

Grafikteki bir noktanın yüksekliği $f(x)$ değeridir. Nokta x ekseninin **üstündeyse** $f(x) > 0$, **altındaysa** $f(x) < 0$, **üzerindeyse** $f(x) = 0$'dır.

**Örnek.** Grafiği aşağıda verilen $f$ fonksiyonunun pozitif ve negatif olduğu aralıkları bulalım.

![Koordinat düzleminde bir eğri. x eksenini −3, O, 2 ve 4 noktalarında kesiyor. −3 ile 0 arasında ve 2 ile 4 arasında x ekseninin üstünde, bu bölgeler yeşil boyalı ve + işaretli. −3'ün solunda, 0 ile 2 arasında ve 4'ün sağında x ekseninin altında, bu bölgeler kırmızı boyalı ve − işaretli.](gorsel/ayt-matematik/01-02-isaret.svg "Yeşil bölgelerde grafik x ekseninin üstünde (f pozitif), kırmızı bölgelerde altında (f negatif).")

- Pozitif olduğu aralık: $(-3, 0) \cup (2, 4)$.
- Negatif olduğu aralık: $(-\infty, -3) \cup (0, 2) \cup (4, \infty)$.

Kesim noktalarında ($-3$, $0$, $2$, $4$) $f(x) = 0$'dır; sıfır ne pozitif ne negatiftir. Bu yüzden aralıklar **açık** yazılır. Soru $f(x) \geq 0$ ya da $f(x) \leq 0$ diyorsa kökler de çözüme girer.

**Kural.** $f\colon \mathbb{R} \to \mathbb{R}$ olsun.

- Her $x$ için $f(x) > 0$ ise $f$ **pozitif değerlidir**; grafiğin tamamı x ekseninin üstündedir. Örnek: $f(x) = x^2 + 4$, grafiği y eksenini $(0, 4)$'te keser, x eksenini hiç kesmez.
- Her $x$ için $f(x) < 0$ ise $f$ **negatif değerlidir**; grafiğin tamamı x ekseninin altındadır. Örnek: $f(x) = -x^2 - 1$.
- Kalemi kaldırmadan çizilen (kopuksuz) bir grafik, işaret değiştirmek için x eksenini kesmek zorundadır. Polinom fonksiyonların grafikleri böyledir. Bu yüzden **işaret yalnızca köklerde değişebilir**; iki komşu kök arasında işaret sabittir.

## Kuraldan işaret bulmak

**Örnek.** $f(x) = (x + 1)(x - 3)$ hangi aralıkta negatiftir?

1. Kökler: $x = -1$ ve $x = 3$. Sayı doğrusunu üç parçaya ayırırlar.
2. Her parçadan bir **deneme değeri** seç ve işareti bul:
   - $x = -2$: $(-1)(-5) = 5 > 0$
   - $x = 0$: $(1)(-3) = -3 < 0$
   - $x = 4$: $(5)(1) = 5 > 0$
3. $f$, $(-1, 3)$ aralığında negatif; $(-\infty, -1) \cup (3, \infty)$ aralığında pozitiftir.

**Örnek 2 (çift katlı kök).** $g(x) = (x - 2)^2(x + 1)$:

- $x = -2$: $16 \cdot (-1) = -16 < 0$
- $x = 0$: $4 \cdot 1 = 4 > 0$
- $x = 3$: $1 \cdot 4 = 4 > 0$

$2$'nin iki yanında da işaret pozitif kaldı. $(x - 2)^2$ bir kare olduğu için hiçbir zaman negatif olmaz; $2$'de grafik x eksenine değer ama ekseni kesip öbür tarafa geçmez.

![İki sayı doğrusu. Üstte f(x) = (x + 1)(x − 3) için kökler −1 ve 3; işaretler soldan sağa artı, eksi, artı. Altta g(x) = (x − 2)² (x + 1) için kökler −1 ve 2; işaretler soldan sağa eksi, artı, artı; 2'nin üstünde çift katlı kök yazıyor.](gorsel/ayt-matematik/01-02-test-degeri.svg "Tek katlı kökte işaret değişir, çift katlı kökte değişmez.")

**Kural.** Çarpanlarına ayrılmış bir fonksiyonun işaretini bulmak için kökleri sayı doğrusuna yerleştir ve her aralıktan bir deneme değeri seç. Tek katlı kökte (çarpan bir kez) işaret değişir; çift katlı kökte (çarpanın karesi) değişmez.

## İki fonksiyonun çarpımı

**Örnek.** Yukarıdaki grafikte verilen $f$ için $x \cdot f(x) < 0$ olan aralıkları bulalım.

Çarpım negatifse çarpanların işaretleri **farklıdır**:

- $x < 0$ ve $f(x) > 0$: grafikten $(-3, 0)$.
- $x > 0$ ve $f(x) < 0$: grafikten $(0, 2) \cup (4, \infty)$.

Çözüm: $(-3, 0) \cup (0, 2) \cup (4, \infty)$. $x = 0$'da çarpım $0$ olduğu için $0$ çözüme girmez.

**Kural.** $f(x) \cdot g(x) > 0$ için iki fonksiyon **aynı** işaretli, $f(x) \cdot g(x) < 0$ için **farklı** işaretli olmalıdır. Grafikleri verilmişse önce her birinin köklerini işaretle, sonra her aralıkta iki işareti karşılaştır.

### Günlük hayatta işaret

Önceki dersteki atölyenin kâr fonksiyonu $K(x) = 60x - 6000$ idi. $K(x) = 0$ çözümü $x = 100$ (başabaş). $x > 100$ için $K(x) > 0$ (kâr), $x < 100$ için $K(x) < 0$ (zarar). Bir fonksiyonun pozitif olduğu aralık, bir durumun "lehte" olduğu aralığı söyler: kârın pozitif, sıcaklığın sıfırın altında, depodaki yakıtın sıfırdan çok olduğu zaman gibi.

## ÖSYM tuzakları

> **$f(0)$ ile $f(x) = 0$'ı karıştırmak:** $f(0)$ y eksenini kestiği noktayı, $f(x) = 0$ denkleminin kökleri x eksenini kestiği noktaları verir. Seçeneklerde ikisi de bulunur.

> **Kökü pozitif saymak:** Kökte $f(x) = 0$'dır. "$f(x) > 0$ olan tam sayılar" sorusunda kökleri sayma; "$f(x) \geq 0$" sorusunda say.

> **İşaretin her kökte değiştiğini sanmak:** $(x - a)^2$ çarpanı varsa $a$'da işaret değişmez. "Artı, eksi, artı, eksi" diye ezbere sıralayan yanılır; deneme değeri kullan.

> **Kaydırmada yön hatası:** $f$'nin kökleri $-2$ ve $4$ ise $f(x - 3)$'ün kökleri $1$ ve $7$'dir, $-5$ ve $1$ değil.

> **Negatifi azalanla karıştırmak:** "Negatif" grafiğin x ekseninin altında olması demektir. Grafik x ekseninin altındayken yükseliyor (artıyor) olabilir; artma ve azalma sonraki dersin konusudur.

## Kendini dene

### Soru 1
$f(x) = (x - 2)(x + a) + 6$ fonksiyonunun grafiği y eksenini $(0, -4)$ noktasında kesmektedir.

Buna göre $a$ kaçtır?

A) $-5$
B) $1$
C) $2$
D) $5$
E) $7$

**Cevap:** D
**Çözüm:** $f(0) = (-2) \cdot a + 6 = -4$, buradan $-2a = -10$, $a = 5$. $2$, sondaki $+6$'yı unutup $-2a = -4$ yazanın; $-5$ ise işareti kaybedenin cevabıdır.

### Soru 2
$f(x) = (x + 2)(x - 5)$ fonksiyonu için $f(x) < 0$ eşitsizliğini sağlayan kaç tam sayı vardır?

A) $4$
B) $5$
C) $6$
D) $7$
E) $8$

**Cevap:** C
**Çözüm:** Kökler $-2$ ve $5$; aradaki $x = 0$ için $f(0) = -10 < 0$, yani $f$ $(-2, 5)$ aralığında negatiftir. Tam sayılar $-1, 0, 1, 2, 3, 4$: $6$ tane. $8$, kökleri de sayanın cevabıdır; kökte $f(x) = 0$'dır.

### Soru 3
$f$ fonksiyonunun grafiği x eksenini yalnızca $-3$ ve $2$ noktalarında kesmektedir.

Buna göre $y = f(x + 1)$ fonksiyonunun grafiğinin x eksenini kestiği noktaların apsisleri toplamı kaçtır?

A) $-5$
B) $-3$
C) $-1$
D) $1$
E) $3$

**Cevap:** B
**Çözüm:** $f(x + 1) = 0$ için $x + 1 = -3$ ya da $x + 1 = 2$; $x = -4$ ve $x = 1$, toplam $-3$. $-1$, $f$'nin köklerinin toplamıdır; $1$, kökleri $1$ artırıp $-2$ ve $3$ bulanın cevabıdır.

## Özet kartı

- x ekseni: $y = 0$ yaz, $f(x) = 0$ çöz; noktalar $(r, 0)$.
- y ekseni: $x = 0$ yaz; nokta $(0, f(0))$. Polinomda $f(0)$ sabit terimdir; $ax^2 + bx + c$ için $(0, c)$.
- Grafik x ekseninin üstünde: $f(x) > 0$; altında: $f(x) < 0$; köklerde $f(x) = 0$ (aralıklar açık).
- İşaret yalnızca köklerde değişebilir; her aralıkta bir deneme değeri yeter. Çift katlı kökte işaret değişmez.
- $f \cdot g < 0$: işaretler farklı; $f \cdot g > 0$: işaretler aynı.
- $f(x - a)$'nın kökleri $f$'nin köklerinin $a$ fazlasıdır.

## Sonraki adım

Alıştırmaya geç (aşağıdaki düğme). Sonraki ders **Fonksiyonun Artan ve Azalan Olduğu Aralıklar, Bir Fonksiyonun Maksimum ve Minimum Değerleri**: bugün grafiğin x ekseninin üstünde mi altında mı olduğuna baktın; şimdi grafiğin yükseliyor mu alçalıyor mu olduğuna ve en yüksek, en alçak noktasına bakacaksın.
