---
baslik: Doğrunun Grafiği, Doğruların Birbirlerine Göre Durumları
ders: ayt-matematik
sure: 25 dk
kaynak: MEBİ Konu Özeti df7e63ff6c
guncelleme: 2026-12-12
---
# Doğrunun Grafiği, Doğruların Birbirlerine Göre Durumları

<div class="giris" dir="rtl" lang="ar">

**الدرس ده عن إيه؟** إزاي ترسم الخط المستقيم (doğru) من معادلته، وإزاي تعرف علاقة خطين ببعض من غير ما ترسمهم.

- هترسم الخط بنقطتين بس: النقطة اللي بيقطع فيها محور y والنقطة اللي بيقطع فيها محور x.
- هتفرّق بين خطين منطبقين (çakışık)، ومتوازيين (paralel)، ومتقاطعين (kesişen) من نسب المعاملات.
- هتلاقي نقطة التقاطع (kesim noktası) بحل المعادلتين مع بعض، وهتعرف إن الخطين متعامدين (dik) لما حاصل ضرب الميلين (eğim) يساوي سالب واحد.

**ليه مهم؟** أسئلة «قيمة k كام عشان الخطين يبقوا متوازيين أو متعامدين؟» و«مساحة المثلث اللي بيعمله الخط مع المحاور» بتيجي كتير في AYT.

القواعد قليلة وواضحة، وكل واحدة معاها مثال محلول. ركّز في الفرق بين المتوازي والمنطبق.

</div>

**Bu dersin sonunda:** bir doğrunun grafiğini eksenleri kestiği noktalardan çizebilecek, iki doğrunun çakışık, paralel, kesişen ya da dik olduğuna denklemlerine bakarak karar verebileceksin.

> **AYT'de yeri:** Analitik geometride her yıl gelen kalıplar: "doğrunun eksenlerle oluşturduğu üçgenin alanı kaçtır?", "iki doğru paralel (ya da dik) olduğuna göre $k$ kaçtır?", "doğruların kesim noktasından geçen…", "$A$ noktasından geçen ve $d$ doğrusuna dik olan doğrunun denklemi nedir?". Grafikle verilen sorularda doğruyu iki noktasından okuman gerekir.

## Önce hatırla

<details><summary>Doğru denklemleri: Eğimi $-2$ olan ve $A(1, 3)$ noktasından geçen doğrunun denklemi nedir?</summary>
$y - y_1 = m(x - x_1)$ formülüyle: $y - 3 = -2(x - 1)$, yani $y = -2x + 5$.
</details>

<details><summary>Doğru denklemleri: Eksenleri $(4, 0)$ ve $(0, -2)$ noktalarında kesen doğrunun denklemi nedir?</summary>
$\frac{x}{a} + \frac{y}{b} = 1$ biçiminden: $\frac{x}{4} + \frac{y}{-2} = 1$. Paydaları eşitleyip düzenlersen $x - 2y - 4 = 0$. Kontrol: $(0, -2)$ için $0 + 4 - 4 = 0$.
</details>

## Doğrunun grafiği

**Örnek.** $d\colon 2x + 3y - 12 = 0$ doğrusunu çizelim. Bir doğru iki noktayla belli olur; en kolay iki nokta, eksenleri kestiği noktalardır.

- $x = 0$ yaz: $3y - 12 = 0$, $y = 4$. Doğru y eksenini $(0, 4)$ noktasında keser.
- $y = 0$ yaz: $2x - 12 = 0$, $x = 6$. Doğru x eksenini $(6, 0)$ noktasında keser.

İki noktayı işaretleyip birleştirirsen grafik çıkar. Doğru ile eksenler arasında dik kenarları $6$ ve $4$ olan bir dik üçgen oluşur: alanı $\frac{6 \cdot 4}{2} = 12$.

![Koordinat düzleminde soldan sağa inen mavi doğru. y eksenini (0, 4), x eksenini (6, 0) noktasında kesiyor. Doğru ile eksenler arasındaki dik üçgen açık mavi boyalı, içinde Alan = 12 yazıyor.](gorsel/ayt-matematik/22-06-grafik.svg "İki eksen noktasını bul, birleştir. Eksenlerle oluşan dik üçgenin dik kenarları bu noktaların uzaklıklarıdır.")

**Kural.** $d\colon ax + by + c = 0$ doğrusunda ($a \ne 0$, $b \ne 0$):

| Ne yapılır? | Sonuç | Kesim noktası |
|---|---|---|
| $x = 0$ yazılır | $y = -\frac{c}{b}$ | y ekseninde $\left(0, -\frac{c}{b}\right)$ |
| $y = 0$ yazılır | $x = -\frac{c}{a}$ | x ekseninde $\left(-\frac{c}{a}, 0\right)$ |

Doğrunun eksenlerle oluşturduğu üçgenin alanı, bu iki uzaklığın çarpımının yarısıdır. Uzunluk negatif olmaz: kesim noktası negatif tarafta olsa da kenar uzunluğu için mutlak değer alınır.

Özel durumlar:

- $c = 0$ ise doğru **orijinden** geçer; iki eksen noktası aynı noktadır ($O$). İkinci nokta için $x$'e başka bir değer ver. Örneğin $3x - 2y = 0$ doğrusunda $x = 2$ için $y = 3$: doğru $O(0, 0)$ ve $(2, 3)$ noktalarından geçer.
- $x = k$ doğrusu y eksenine paraleldir (dikeydir); $y = k$ doğrusu x eksenine paraleldir (yataydır).

## İki doğrunun birbirine göre durumu

**Örnek.** $d_1\colon x + 2y - 4 = 0$ doğrusunu üç farklı doğruyla karşılaştıralım. Her seferinde katsayıları **sırayla** oranla.

1. $d_2\colon 2x + 4y - 8 = 0$. Oranlar: $\frac{1}{2} = \frac{2}{4} = \frac{-4}{-8}$, üçü de $\frac{1}{2}$. $d_2$, $d_1$'in iki katıdır; ikisi **aynı doğrudur** (çakışık).
2. $d_3\colon 2x + 4y + 6 = 0$. Oranlar: $\frac{1}{2} = \frac{2}{4}$ ama $\frac{-4}{6} = -\frac{2}{3}$, farklı. Eğimler aynı ($-\frac{1}{2}$), doğrular farklı yerlerden geçiyor: **paralel**.
3. $d_4\colon x - y - 1 = 0$. Oranlar: $\frac{1}{1} = 1$ ama $\frac{2}{-1} = -2$, farklı. Eğimler farklı: doğrular **tek bir noktada kesişir**.

![Üç küçük koordinat düzlemi yan yana. Çakışık: iki doğru üst üste, ortak nokta sonsuz. Paralel: iki doğru aynı yönde, aralarında boşluk, ortak nokta yok. Kesişen: iki doğru bir noktada kesişiyor, kesim noktası (2, 1), ortak nokta bir.](gorsel/ayt-matematik/22-06-durumlar.svg "Ortak nokta sayısına bak: çakışıkta sonsuz, paralelde hiç, kesişende tam bir tane.")

**Kural.** $d_1\colon a_1x + b_1y + c_1 = 0$ ve $d_2\colon a_2x + b_2y + c_2 = 0$ olsun.

| Koşul | Durum | Eğimler | Ortak nokta |
|---|---|---|---|
| $\frac{a_1}{a_2} = \frac{b_1}{b_2} = \frac{c_1}{c_2}$ | Çakışık (aynı doğru) | $m_1 = m_2$ | sonsuz |
| $\frac{a_1}{a_2} = \frac{b_1}{b_2} \ne \frac{c_1}{c_2}$ | Paralel, $d_1 \parallel d_2$ | $m_1 = m_2$ | yok |
| $\frac{a_1}{a_2} \ne \frac{b_1}{b_2}$ | Tek noktada kesişen | $m_1 \ne m_2$ | bir |

Paralel doğruların eğim açıları eşittir; bu yüzden **paralel doğruların eğimleri eşittir**. Eğim eşit, ama $c$ oranı farklıysa doğrular üst üste gelmez.

![Karar şeması: İki doğru denklemi verilmiş. a1/a2 = b1/b2 mi? Hayırsa kesişen, tek ortak nokta. Evetse c1/c2 de aynı oranda mı? Evetse çakışık, aynı doğru. Hayırsa paralel, ortak nokta yok.](gorsel/ayt-matematik/22-06-karar.svg "Önce a ve b oranlarına bak; eşitse c oranı çakışık ile paraleli ayırır.")

Bir katsayı $0$ ise oran yazamazsın; o zaman eğimleri karşılaştır.

**Örnek (parametre).** $d_1\colon (k - 1)x + 3y + 2 = 0$ ve $d_2\colon 2x + 6y - 5 = 0$ doğruları paralel ise $k$ kaçtır?

$\frac{k - 1}{2} = \frac{3}{6} = \frac{1}{2}$ ise $k - 1 = 1$, $k = 2$. Çakışık olmadığını kontrol et: $\frac{2}{-5} \ne \frac{1}{2}$. Doğrular paraleldir.

## Kesim noktası

Kesişen iki doğrunun ortak noktası, iki denklemi **birlikte sağlayan** noktadır. Bu yüzden kesim noktası, iki denklemden oluşan denklem sisteminin çözümüdür.

**Örnek.** Yukarıdaki $d_1\colon x + 2y - 4 = 0$ ve $d_4\colon x - y - 1 = 0$ doğrularının kesim noktası:

$d_4$'ten $x = y + 1$. Bunu $d_1$'de yerine yaz: $y + 1 + 2y - 4 = 0$, $3y = 3$, $y = 1$; $x = 2$. Kesim noktası $(2, 1)$.

Kontrol: $d_1$'de $2 + 2 - 4 = 0$, $d_4$'te $2 - 1 - 1 = 0$. İki denklem de sağlanıyor.

## Dik doğrular

**Örnek.** $d_1\colon y = 2x - 1$ ve $d_2\colon x + 2y - 8 = 0$ doğrularına bakalım. $m_1 = 2$, $m_2 = -\frac{1}{2}$. Eğimlerin çarpımı $2 \cdot \left(-\frac{1}{2}\right) = -1$.

Kesim noktası: $x + 2(2x - 1) - 8 = 0$, $5x = 10$, $x = 2$, $y = 3$. Grafikte iki doğru $(2, 3)$ noktasında dik açıyla kesişiyor.

![Izgaralı koordinat düzleminde mavi d1: y = 2x − 1 ve yeşil d2: x + 2y − 8 = 0 doğruları. İki doğru (2, 3) noktasında kesişiyor, kesim noktasında kırmızı dik açı işareti var.](gorsel/ayt-matematik/22-06-dik.svg "Eğimler 2 ve −1/2: biri diğerinin ters işaretlisinin tersi. Çarpımları −1.")

**Kural.** Eğimleri $m_1$ ve $m_2$ olan iki doğru için

$$d_1 \perp d_2 \iff m_1 \cdot m_2 = -1$$

Yani birinin eğimi $m$ ise ona dik doğrunun eğimi $-\frac{1}{m}$ olur: eğimi **ters çevir, işaretini değiştir**. İstisna: dikey ($x = k$) ve yatay ($y = k$) doğrular da birbirine diktir, ama dikey doğrunun eğimi tanımsız olduğu için çarpım kuralı burada kullanılmaz.

Denklemler $ax + by + c = 0$ biçimindeyse kısa yol: $m_1 m_2 = \frac{a_1 a_2}{b_1 b_2} = -1$ koşulu $a_1a_2 + b_1b_2 = 0$ demektir. Örnekte $d_1\colon 2x - y - 1 = 0$, $d_2\colon x + 2y - 8 = 0$: $2 \cdot 1 + (-1) \cdot 2 = 0$.

**Örnek (parametre).** $d_1\colon kx + 4y - 1 = 0$ ve $d_2\colon 2x - y + 3 = 0$ dik ise $k$ kaçtır?

$m_1 = -\frac{k}{4}$, $m_2 = 2$. $-\frac{k}{4} \cdot 2 = -1$ ise $k = 2$. Kısa yolla: $2k + 4 \cdot (-1) = 0$, $k = 2$.

## Paralel ve dik doğru yazmak

**Örnek.** $A(1, 4)$ noktasından geçen ve $3x - y + 2 = 0$ doğrusuna dik olan doğrunun denklemi nedir?

Verilen doğrunun eğimi $m = -\frac{3}{-1} = 3$. Dik doğrunun eğimi $-\frac{1}{3}$. Nokta–eğim formülüyle:

$$y - 4 = -\frac{1}{3}(x - 1) \quad\Rightarrow\quad 3y - 12 = -x + 1 \quad\Rightarrow\quad x + 3y - 13 = 0$$

Kontrol: $A$ için $1 + 12 - 13 = 0$.

**Kural.** $ax + by + c = 0$ doğrusuna **paralel** her doğru $ax + by + k = 0$ biçimindedir ($a$ ve $b$ aynı kalır). İstenen doğrunun geçtiği noktayı yerine yazıp $k$'yi bulursun. Dik doğruda ise eğimi $-\frac{1}{m}$ alıp nokta–eğim formülünü kullan.

## ÖSYM tuzakları

> **Çakışığı paralel saymak:** $x + 3y - 2 = 0$ ile $3x + 9y - 6 = 0$ aynı doğrudur; paralel değildir. Paralellik için $c$ oranının **farklı** olması gerekir. "Ortak noktası yok" ifadesi yalnızca paralel doğrular için doğrudur.

> **Dik eğimde işareti unutmak:** Eğimi $3$ olan doğruya dik doğrunun eğimi $-\frac{1}{3}$'tür. $\frac{1}{3}$ ya da $-3$ yazan yanlış bulur; ikisi de seçeneklerde olur.

> **Katsayıları karışık sırayla oranlamak:** Oranlar $x$'in katsayısı $x$'in katsayısına, $y$'ninki $y$'ninkine olacak biçimde yazılır. Önce iki denklemi de $ax + by + c = 0$ düzenine getir.

> **Eksenlerle oluşan alanda işaret:** $x - 2y + 6 = 0$ doğrusu x eksenini $-6$'da keser; üçgenin kenarı $-6$ değil $6$'dır. Alan $\frac{6 \cdot 3}{2} = 9$.

> **Paralellik parametresinde kontrolü atlamak:** Oran eşitliğinden çıkan $k$ değeri doğruları çakışık da yapabilir. $c$ oranını kontrol etmeden "paralel" deme.

## Kendini dene

### Soru 1
$3x - 4y + 24 = 0$ doğrusunun koordinat eksenleriyle oluşturduğu üçgenin alanı kaç birimkaredir?

A) 12
B) 18
C) 24
D) 36
E) 48

**Cevap:** C
**Çözüm:** $x = 0$ için $-4y = -24$, $y = 6$; $y = 0$ için $3x = -24$, $x = -8$. Dik kenarlar $8$ ve $6$: alan $\frac{8 \cdot 6}{2} = 24$. Yarıya bölmeyi unutan $48$ bulur.

### Soru 2
$A(2, 1)$ noktasından geçen ve $y = 2x - 3$ doğrusuna dik olan doğru y eksenini hangi noktada keser?

A) $(0, -3)$
B) $(0, 0)$
C) $(0, 1)$
D) $(0, 2)$
E) $(0, 5)$

**Cevap:** D
**Çözüm:** Dik doğrunun eğimi $-\frac{1}{2}$: $y - 1 = -\frac{1}{2}(x - 2)$, yani $y = -\frac{1}{2}x + 2$. $x = 0$ için $y = 2$. Eğimi $\frac{1}{2}$ alan (işareti değiştirmeyen) $(0, 0)$, $-2$ alan (ters çevirmeyen) $(0, 5)$ bulur.

### Soru 3
$2x + y - 8 = 0$ ve $x - y - 1 = 0$ doğrularının kesim noktası aşağıdakilerden hangisidir?

A) $(2, 3)$
B) $(3, 2)$
C) $(3, 4)$
D) $(4, 0)$
E) $(4, 3)$

**Cevap:** B
**Çözüm:** İki denklemi taraf tarafa topla: $3x - 9 = 0$, $x = 3$; ikinci denklemden $y = x - 1 = 2$. Nokta $(3, 2)$. $(2, 3)$ koordinatları ters yazanın cevabıdır; $(4, 0)$ yalnızca birinci doğruyu sağlar.

## Özet kartı

- Grafik için eksen noktaları: $x = 0$ ise $y = -\frac{c}{b}$; $y = 0$ ise $x = -\frac{c}{a}$.
- Eksenlerle oluşan üçgenin alanı: iki kesim uzaklığının çarpımının yarısı (uzunluklar pozitif).
- $\frac{a_1}{a_2} = \frac{b_1}{b_2} = \frac{c_1}{c_2}$ çakışık; $\frac{a_1}{a_2} = \frac{b_1}{b_2} \ne \frac{c_1}{c_2}$ paralel; $\frac{a_1}{a_2} \ne \frac{b_1}{b_2}$ kesişen.
- Paralel doğrular: $m_1 = m_2$. Dik doğrular: $m_1 \cdot m_2 = -1$ (ya da $a_1a_2 + b_1b_2 = 0$).
- Kesim noktası: iki denklemi birlikte çöz.
- $ax + by + c = 0$'a paralel doğru: $ax + by + k = 0$.

## Sonraki adım

Alıştırmaya geç (aşağıdaki düğme). Sonraki ders **Bir Noktanın Bir Doğruya Uzaklığı, Paralel İki Doğru Arasındaki Uzaklık**: bir noktadan doğruya inilen dikmenin uzunluğunu formülle bulacaksın; dikliği ve paralelliği orada da kullanacaksın.
