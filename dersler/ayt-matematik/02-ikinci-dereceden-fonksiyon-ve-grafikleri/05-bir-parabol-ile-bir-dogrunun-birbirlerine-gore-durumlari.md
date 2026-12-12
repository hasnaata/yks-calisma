---
baslik: Bir Parabol ile Bir Doğrunun Birbirlerine Göre Durumları
ders: ayt-matematik
sure: 25 dk
kaynak: MEBİ Konu Özeti d15aa6e6fd
guncelleme: 2026-12-12
---
# Bir Parabol ile Bir Doğrunun Birbirlerine Göre Durumları

<div class="giris" dir="rtl" lang="ar">

**الدرس ده عن إيه؟** عن القطع المكافئ (parabol) والخط المستقيم (doğru): هل بيتقابلوا ولا لأ، وفي كام نقطة.

- هتعرف إنك تساوي المعادلتين وتحسب المميّز (diskriminant)، ومن إشارته تعرف: مفيش تقاطع، ولا الخط مماس (teğet)، ولا نقطتين.
- هتتعلم تلاقي أقرب نقطة على القطع لخط بعيد عنه، باستخدام مماس موازي للخط.
- هتعرف ليه لو المماسين المرسومين من نقطة الأصل (orijin) متعامدين يبقى المميّز سالب واحد، ولو المرسومين من نقط تقاطع القطع مع محور x يبقى المميّز واحد.

**ليه مهم؟** أسئلة «الخط ده مماس للقطع، يبقى m كام؟» و«نقط التقاطع فين؟» بتيجي كتير في AYT، وحلها كله خطوة واحدة: ساوي واحسب Δ.

الفكرة بسيطة وبتتكرر في كل الأسئلة، فركّز في أول مثال وهتلاقي الباقي سهل.

</div>

**Bu dersin sonunda:** bir parabol ile bir doğrunun kesişip kesişmediğini diskriminantla söyleyebilecek, teğetlik koşulundan bilinmeyen katsayıyı bulabilecek ve parabolün bir doğruya en yakın noktasını hesaplayabileceksin.

> **AYT'de yeri:** "$y = mx - 1$ doğrusu parabole teğet ise $m$ kaçtır?", "Parabol ile doğrunun kesişim noktalarının apsisleri toplamı kaçtır?", "Doğru ile parabol kesişmiyorsa $k$'nin alabileceği değerler" ve grafiği verilen bir parabolle doğrunun ortak noktalarını soran sorular gelir. Hepsi iki denklemi eşitleyip ikinci dereceden bir denklem kurmaya dayanır.

## Önce hatırla

<details><summary>Parabol denklemini yazmaktan: Tepe noktası $T(1, -2)$ olan ve $(0, 1)$ noktasından geçen parabolün denklemi nedir?</summary>
Tepe noktası biliniyorsa $f(x) = a(x - r)^2 + k$ yazılır: $f(x) = a(x - 1)^2 - 2$. $f(0) = a - 2 = 1$ ise $a = 3$. Sonuç $f(x) = 3(x - 1)^2 - 2 = 3x^2 - 6x + 1$.
</details>

<details><summary>Parabol denklemini yazmaktan: x eksenini $-1$ ve $3$ noktalarında kesen, $(0, -6)$ noktasından geçen parabolün denklemi nedir?</summary>
Kökler biliniyorsa $f(x) = a(x - x_1)(x - x_2)$ yazılır: $f(x) = a(x + 1)(x - 3)$. $f(0) = -3a = -6$ ise $a = 2$. Sonuç $f(x) = 2(x + 1)(x - 3) = 2x^2 - 4x - 6$.
</details>

## Ortak nokta: iki denklemi eşitle

**Örnek.** $f(x) = x^2 - x - 2$ parabolü ile $y = x + 1$ doğrusunun ortak noktalarını bulalım.

Ortak nokta iki grafiğin de üzerindedir, yani o noktada iki $y$ değeri aynıdır. Denklemleri eşitle:

$$x^2 - x - 2 = x + 1 \quad\Rightarrow\quad x^2 - 2x - 3 = 0 \quad\Rightarrow\quad (x - 3)(x + 1) = 0$$

$x = 3$ ya da $x = -1$. Ordinatı doğrudan (daha kolay olan denklemden) bul: $x = 3$ için $y = 4$, $x = -1$ için $y = 0$. Ortak noktalar $(-1, 0)$ ve $(3, 4)$.

Kontrol (parabolde): $f(3) = 9 - 3 - 2 = 4$, $f(-1) = 1 + 1 - 2 = 0$. Doğru.

**Kural.** $f(x) = ax^2 + bx + c$ parabolü ile $y = mx + n$ doğrusunun ortak noktalarının apsisleri

$$ax^2 + (b - m)x + (c - n) = 0$$

denkleminin kökleridir. Bu denklemin diskriminantı $\Delta = (b - m)^2 - 4a(c - n)$ ise:

| $\Delta$ | Kök sayısı | Parabol ile doğru |
|---|---|---|
| $\Delta < 0$ | Gerçek kök yok | Kesişmez |
| $\Delta = 0$ | Çakışık iki kök (tek kök) | Bir noktada değer, doğru parabole **teğettir** |
| $\Delta > 0$ | Farklı iki kök | Farklı iki noktada kesişir |

![Üç küçük koordinat düzlemi yan yana, her birinde y = x² parabolü ve kırmızı bir doğru. Solda doğru parabolün altından geçiyor, ortak nokta yok, başlık Δ < 0. Ortada doğru parabole bir noktada değiyor, başlık Δ = 0 teğet. Sağda doğru parabolü iki noktada kesiyor, başlık Δ > 0.](gorsel/ayt-matematik/02-05-uc-durum.svg "Eşitlemeden çıkan denklemin kök sayısı, ortak nokta sayısıdır.")

**Örnek 2 (teğet).** $y = x^2 - 2x + 3$ ve $y = 2x - 1$: $x^2 - 4x + 4 = 0$, $\Delta = 16 - 16 = 0$. Tek kök $x = 2$, $y = 2 \cdot 2 - 1 = 3$. Doğru parabole $(2, 3)$ noktasında teğettir.

**Örnek 3 (kesişmez).** $y = x^2 + 1$ ve $y = x - 1$: $x^2 - x + 2 = 0$, $\Delta = 1 - 8 = -7 < 0$. Ortak nokta yoktur.

> **Dikkat:** Dikey bir doğru ($x = k$) parabolü her zaman tek noktada keser, ama teğet değildir. Teğetlik koşulu ($\Delta = 0$) yalnızca $y = mx + n$ biçimindeki doğrular içindir.

## Parametreli sorular

**Örnek.** $y = mx - 1$ doğrusu $y = x^2 + 3$ parabolüne teğet ise $m$ kaçtır?

$$x^2 + 3 = mx - 1 \quad\Rightarrow\quad x^2 - mx + 4 = 0$$

Teğet: $\Delta = m^2 - 16 = 0$, yani $m = 4$ ya da $m = -4$. İki cevap vardır: $(0, -1)$ noktasından parabole biri sağa, biri sola iki teğet çizilir.

**Örnek 2.** $y = x^2 - 4x + k$ parabolü ile $y = 2x - 3$ doğrusu farklı iki noktada kesişiyorsa $k$ hangi aralıktadır?

$x^2 - 4x + k = 2x - 3 \Rightarrow x^2 - 6x + (k + 3) = 0$. Farklı iki nokta için $\Delta > 0$:

$$36 - 4(k + 3) > 0 \quad\Rightarrow\quad 24 - 4k > 0 \quad\Rightarrow\quad k < 6$$

**Kökler ve katsayılar.** Kökleri bulmadan da çalışabilirsin. $ax^2 + (b - m)x + (c - n) = 0$ denkleminin kökleri $x_1, x_2$ ise

$$x_1 + x_2 = -\frac{b - m}{a}, \qquad x_1 \cdot x_2 = \frac{c - n}{a}$$

**Örnek 3.** $y = 2x^2 - 3x + 1$ parabolü ile $y = x + 7$ doğrusu $A$ ve $B$ noktalarında kesişiyor. $[AB]$'nin orta noktası nedir?

$2x^2 - 4x - 6 = 0$, apsisler toplamı $x_1 + x_2 = \frac{4}{2} = 2$. Orta noktanın apsisi $1$. Orta nokta **doğrunun** üzerindedir: $y = 1 + 7 = 8$. Orta nokta $(1, 8)$.

Kontrol: kökler $3$ ve $-1$, noktalar $(3, 10)$ ve $(-1, 6)$; orta nokta $(1, 8)$. Doğru.

## Doğruya en yakın nokta

**Örnek.** $y = x^2$ parabolünün $d\colon y = 2x - 5$ doğrusuna en yakın noktası hangisidir?

Önce kesişip kesişmediklerine bak: $x^2 - 2x + 5 = 0$, $\Delta = 4 - 20 < 0$. Kesişmezler, parabol tamamen doğrunun bir yanındadır.

$d$'yi kendine paralel kaydırarak parabole yaklaştır. Parabole ilk değdiği yer en yakın noktadır. Paralel doğruların eğimi aynıdır: $y = 2x + n$ doğrusunu parabole teğet yap.

$$x^2 = 2x + n \quad\Rightarrow\quad x^2 - 2x - n = 0, \qquad \Delta = 4 + 4n = 0 \quad\Rightarrow\quad n = -1$$

Teğet $y = 2x - 1$; değme noktası $x^2 - 2x + 1 = 0$ denkleminden $x = 1$, $y = 1$. En yakın nokta $A(1, 1)$.

![Koordinat düzleminde mavi y = x² parabolü ve onun sağ altında kırmızı d: y = 2x − 5 doğrusu. Yeşil kesikli y = 2x − 1 doğrusu d'ye paralel ve parabole A(1, 1) noktasında değiyor. A'dan d'ye gri noktalı dik bir çizgi iniyor.](gorsel/ayt-matematik/02-05-en-yakin.svg "Yeşil teğet kırmızı doğruya paraleldir. Parabolün kırmızı doğruya en yakın noktası, teğetin değdiği A noktasıdır.")

**Kural.** Parabolün kendisini kesmeyen $y = mx + n$ doğrusuna en yakın noktası için eğimi **aynı** ($m$) olan teğet doğru bulunur; teğetin parabole değdiği nokta en yakın noktadır.

## Dik teğetler: $\Delta = -1$ ve $\Delta = 1$

İki doğru birbirine dikse eğimleri çarpımı $-1$'dir: $m_1 \cdot m_2 = -1$. Bu bilgiyle iki ezber gerektirmeyen kural çıkar. Aşağıda $\Delta$, parabolün kendi denklemi $ax^2 + bx + c = 0$ için hesaplanan $b^2 - 4ac$'dir.

**Orijinden çizilen teğetler.** Orijinden geçen doğru $y = mx$ olsun. Parabole teğet olması için

$$ax^2 + (b - m)x + c = 0 \ \text{ için } \ (b - m)^2 - 4ac = 0 \quad\Rightarrow\quad m^2 - 2bm + (b^2 - 4ac) = 0$$

Bu, $m$'ye göre ikinci dereceden bir denklemdir; iki kökü iki teğetin eğimleridir. Kökler çarpımı $m_1 \cdot m_2 = b^2 - 4ac = \Delta$. Teğetler dikse $\Delta = -1$ olur.

**Örnek.** $f(x) = x^2 + x + c$ parabolüne orijinden çizilen teğetler dik ise $\Delta = 1 - 4c = -1$, yani $c = \frac{1}{2}$.

**x eksenini kestiği noktalardan çizilen teğetler.** Parabol x eksenini $x_1$ ve $x_2$'de kessin: $f(x) = a(x - x_1)(x - x_2)$. $(x_1, 0)$ noktasından geçen $y = m(x - x_1)$ doğrusunu eşitle:

$$a(x - x_1)(x - x_2) - m(x - x_1) = (x - x_1)\big(a(x - x_2) - m\big) = 0$$

Teğet olması için ikinci kök de $x_1$ olmalı: $m_1 = a(x_1 - x_2)$. Aynı yolla $m_2 = a(x_2 - x_1)$. Çarpım $m_1 m_2 = -a^2(x_1 - x_2)^2$; kökler–katsayılar bağıntısından $(x_1 - x_2)^2 = (x_1 + x_2)^2 - 4x_1x_2 = \frac{b^2}{a^2} - \frac{4c}{a} = \frac{\Delta}{a^2}$ olduğundan $m_1 m_2 = -\Delta$. Teğetler dikse $\Delta = 1$ olur.

**Örnek.** $g(x) = x^2 - 3x + c$ parabolüne x eksenini kestiği noktalardan çizilen teğetler dik ise $\Delta = 9 - 4c = 1$, $c = 2$. Kontrol: $g(x) = (x - 1)(x - 2)$; eğimler $1 \cdot (1 - 2) = -1$ ve $1 \cdot (2 - 1) = 1$, çarpım $-1$.

![İki küçük koordinat düzlemi. Solda x² + x + 1/2 parabolü ve orijinden ona çizilen iki kırmızı teğet; teğetler birbirine dik, başlık Orijinden teğetler Δ = −1. Sağda x² − 3x + 2 parabolü, x eksenini 1 ve 2'de kesiyor; bu noktalardaki iki kırmızı teğet birbirine dik, başlık Köklerden teğetler Δ = 1.](gorsel/ayt-matematik/02-05-dik-teget.svg "İki şekilde de kırmızı teğetler dik açıyla kesişir. Hangi noktadan çizildiğine göre Δ'nın işareti değişir.")

| Teğetler nereden çiziliyor? | Teğetler dik ise |
|---|---|
| Orijinden | $\Delta = -1$ (parabol x eksenini kesmez) |
| Parabolün x eksenini kestiği noktalardan | $\Delta = 1$ |

## ÖSYM tuzakları

> **Eşitlerken işaret kaybı:** $ax^2 + bx + c = mx + n$ denkleminde her şeyi bir tarafa toplarken sabit terim $c - n$, birinci derece katsayısı $b - m$ olur. $c + n$ yazan yanlış $\Delta$ bulur.

> **Koşulu karıştırmak:** "Teğet" $\Delta = 0$, "kesişmez" $\Delta < 0$, "farklı iki noktada kesişir" $\Delta > 0$, "en az bir ortak noktası var" $\Delta \ge 0$ demektir. Eşitsizliğin yönüne ve eşit olup olmadığına dikkat et.

> **Yalnızca apsisi yazmak:** Ortak nokta sorulursa $x$'i bulduktan sonra $y$'yi de hesapla; seçeneklerde apsis doğru, ordinat yanlış olan noktalar bulunur.

> **Orta noktayı parabolde aramak:** Kesişim noktalarını birleştiren doğru parçasının orta noktası **doğru** üzerindedir, parabol üzerinde değil. Ordinatı doğrunun denkleminden bul.

> **$\Delta = -1$ ile $\Delta = 1$'i karıştırmak:** Orijinden çizilen dik teğetler $\Delta = -1$, köklerden çizilen dik teğetler $\Delta = 1$ verir. Orijinden teğet çizilebilmesi için parabol x eksenini kesmemelidir; bu yüzden orada $\Delta$ negatiftir.

## Kendini dene

### Soru 1
$y = x^2 + 2x$ parabolü ile $y = 4x + 3$ doğrusunun ortak noktalarından biri aşağıdakilerden hangisidir?

A) $(-3, -9)$
B) $(-1, 1)$
C) $(1, 7)$
D) $(3, 9)$
E) $(3, 15)$

**Cevap:** E
**Çözüm:** $x^2 + 2x = 4x + 3 \Rightarrow x^2 - 2x - 3 = 0$, kökler $3$ ve $-1$. Noktalar $(3, 15)$ ve $(-1, -1)$. $(3, 9)$ apsisi doğru ama ordinatı $3^2$ alınmış; $(-1, 1)$ ordinatın işareti kaybedilmiş hâlidir.

### Soru 2
$y = kx$ doğrusu $y = x^2 + x + 4$ parabolüne teğettir. $k$'nin pozitif değeri kaçtır?

A) $2$
B) $3$
C) $4$
D) $5$
E) $10$

**Cevap:** D
**Çözüm:** $x^2 + (1 - k)x + 4 = 0$ için $\Delta = (1 - k)^2 - 16 = 0$, $1 - k = \pm 4$, yani $k = 5$ ya da $k = -3$. Pozitif değer $5$'tir. $4$, $x$'li terimi unutup $k^2 = 16$ yazanın cevabıdır; $2$ ve $10$, değme noktasının $(2, 10)$ apsisi ve ordinatıdır.

### Soru 3
$f(x) = x^2 - 5x + c$ parabolüne, x eksenini kestiği noktalardan çizilen teğetler birbirine diktir. Buna göre $c$ kaçtır?

A) $4$
B) $5$
C) $6$
D) $\frac{13}{2}$
E) $7$

**Cevap:** C
**Çözüm:** Köklerden çizilen dik teğetlerde $\Delta = 1$: $25 - 4c = 1$, $c = 6$. Kontrol: $f(x) = (x - 2)(x - 3)$, eğimler $-1$ ve $1$. $\frac{13}{2}$, kuralı $\Delta = -1$ diye karıştıran birinin cevabıdır.

## Özet kartı

- Ortak nokta: $ax^2 + bx + c = mx + n$ eşitle, $ax^2 + (b - m)x + (c - n) = 0$ çöz.
- $\Delta < 0$ kesişmez, $\Delta = 0$ teğet, $\Delta > 0$ iki noktada keser.
- Apsisler toplamı ve çarpımı kökler–katsayılar bağıntısından; orta nokta doğrunun üzerindedir.
- Doğruya en yakın nokta: aynı eğimli teğeti bul, değme noktası cevaptır.
- Orijinden çizilen teğetler dik ise $\Delta = -1$.
- x eksenini kestiği noktalardan çizilen teğetler dik ise $\Delta = 1$.

## Sonraki adım

Alıştırmaya geç (aşağıdaki düğme). Sonraki ders **İkinci Dereceden Fonksiyonlarla Modellenebilen Problemler**: parabolün tepe noktasını kullanarak en büyük alanı, en yüksek noktayı ya da en çok geliri bulacaksın.
