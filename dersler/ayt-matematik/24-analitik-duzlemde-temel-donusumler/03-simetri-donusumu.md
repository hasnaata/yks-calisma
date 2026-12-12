---
baslik: Simetri Dönüşümü
ders: ayt-matematik
sure: 25 dk
kaynak: MEBİ Konu Özeti 0af475de44
guncelleme: 2026-12-12
---
# Simetri Dönüşümü

<div class="giris" dir="rtl" lang="ar">

**الدرس ده عن إيه؟** عن التماثل (simetri): إزاي تلاقي صورة نقطة أو خط في المراية، لما المراية تكون نقطة أو محور أو خط.

- هتعرف تماثل نقطة حوالين نقطة تانية باستخدام نقطة المنتصف (orta nokta).
- هتحفظ القواعد السريعة للتماثل حوالين محور x ومحور y ونقطة الأصل (orijin) والخط y = x.
- هتتعلم خطوات تماثل نقطة حوالين أي خط، وإزاي تجيب صورة خط كامل.

**ليه مهم؟** أسئلة التماثل بتيجي في AYT لوحدها، وكمان جوه أسئلة معادلات الخطوط (doğru denklemi).

القواعد بسيطة، والرسومات هتوضّح كل خطوة. يلا بينا.

</div>

**Bu dersin sonunda:** bir noktanın bir noktaya, eksenlere, $y = x$ doğrusuna ve herhangi bir doğruya göre simetriğini; bir doğrunun bir noktaya göre simetriğini bulabileceksin.

> **AYT'de yeri:** "$A$ noktasının $B$ noktasına göre simetriği", "$y = x$ doğrusuna göre simetriği", "$d$ doğrusuna göre simetriği hangi noktadır?" gibi doğrudan sorular ile "simetriği verilen doğrunun denklemi", "bir doğru üzerindeki noktadan iki noktaya en kısa yol" gibi simetri fikrini kullanan yorum soruları gelir.

## Önce hatırla

<details><summary>Dönme dönüşümünden: $A(2, 5)$ noktası orijin etrafında pozitif yönde $90^\circ$ döndürülürse hangi nokta elde edilir?</summary>
$R_{90^\circ}(x, y) = (-y, x)$: $(-5, 2)$. Nokta birinci bölgeden ikinci bölgeye geçer, orijine uzaklığı ($\sqrt{29}$) değişmez.
</details>

<details><summary>Dönme dönüşümünden: $B(-3, 4)$ noktası orijin etrafında $180^\circ$ döndürülürse hangi nokta elde edilir?</summary>
$R_{180^\circ}(x, y) = (-x, -y)$: $(3, -4)$. Orijin, $B$ ile görüntüsünü birleştiren doğru parçasının tam ortasındadır. Bu derste bu dönüşümü "orijine göre simetri" olarak göreceksin.
</details>

## Bir noktanın bir noktaya göre simetriği

**Örnek.** $A(1, 5)$ noktasının $B(3, 2)$ noktasına göre simetriği $A'$ nedir?

Simetri, $B$'yi ayna gibi kullanır: $A$'dan $B$'ye ne kadar gidildiyse $B$'den aynı yönde o kadar daha gidilir. Yani $B$, $[AA']$'nın **orta noktasıdır**. $A'(x', y')$ için:

$$\frac{1 + x'}{2} = 3 \Rightarrow x' = 5, \qquad \frac{5 + y'}{2} = 2 \Rightarrow y' = -1$$

$A'(5, -1)$.

![Koordinat düzleminde A(1, 5), B(3, 2) ve A'(5, −1) noktaları aynı kesikli doğru üzerinde. AB ve BA' parçalarında eşitlik çentikleri var.](gorsel/ayt-matematik/24-03-noktaya-gore.svg "B, AA' parçasının orta noktası. A'dan B'ye 2 sağa 3 aşağı, B'den A'ya yine 2 sağa 3 aşağı.")

**Kural.** $A(x, y)$ noktasının $B(a, b)$ noktasına göre simetriği

$$A'(2a - x,\ 2b - y)$$

olur. Özel olarak $B$ orijinse $A'(-x, -y)$ elde edilir. Bu, orijin etrafında $180^\circ$ dönmeyle aynı sonuçtur.

## Eksenlere ve $y = x$ doğrusuna göre simetri

**Örnek.** $A(4, 2)$ noktasının x eksenine, y eksenine, orijine ve $y = x$ doğrusuna göre simetriklerini bul.

- x eksenine göre: ayna yatay; nokta x ekseninin öbür yanına geçer, $x$ aynı kalır: $(4, -2)$.
- y eksenine göre: ayna dikey; $y$ aynı kalır: $(-4, 2)$.
- Orijine göre: $(-4, -2)$.
- $y = x$ doğrusuna göre: koordinatlar yer değiştirir: $(2, 4)$. Kontrol: $(4, 2)$ ile $(2, 4)$'ün orta noktası $(3, 3)$, $y = x$ üzerinde; iki noktayı birleştiren doğrunun eğimi $\frac{4 - 2}{2 - 4} = -1$, yani $y = x$'e diktir.

![Koordinat düzleminde A(4, 2) ve dört simetriği: x eksenine göre (4, −2), y eksenine göre (−4, 2), orijine göre (−4, −2), kesikli çizilmiş y = x doğrusuna göre (2, 4). A her simetriğine noktalı çizgiyle bağlı.](gorsel/ayt-matematik/24-03-eksenler.svg "Aynaya bak: x ekseni yalnızca y'nin işaretini, y ekseni yalnızca x'in işaretini değiştirir; y = x koordinatların yerini değiştirir.")

**Kural.** $A(a, b)$ noktasının simetriği:

| Neye göre? | Simetrik nokta |
|---|---|
| x ekseni | $(a, -b)$ |
| y ekseni | $(-a, b)$ |
| Orijin | $(-a, -b)$ |
| $y = x$ doğrusu | $(b, a)$ |
| $y = -x$ doğrusu | $(-b, -a)$ |
| $x = k$ doğrusu | $(2k - a, b)$ |
| $y = k$ doğrusu | $(a, 2k - b)$ |

Son iki satır orta nokta fikrinden gelir: $x = k$ dikey bir aynadır, $y$ değişmez, $x$ için $k$ orta noktadır.

## Bir noktanın bir doğruya göre simetriği

**Örnek.** $A(5, 1)$ noktasının $d\colon 2x - y + 1 = 0$ doğrusuna göre simetriği $A'$ nedir?

$A$ ile $A'$'yı birleştiren doğru $d$'ye **diktir** ve $d$, $[AA']$'yı **ortalar**. Bu iki bilgiyle adım adım ilerleriz:

1. $d$'nin eğimi: $y = 2x + 1$, yani $m = 2$.
2. $[AA']$, $d$'ye dik olduğu için eğimi $-\frac{1}{2}$.
3. $A$'dan geçen dik doğru: $y - 1 = -\frac{1}{2}(x - 5)$.
4. Kesişim: $2x + 1 - 1 = -\frac{1}{2}(x - 5)$, yani $4x = -x + 5$, $x = 1$, $y = 3$. Dikmenin ayağı $K(1, 3)$.
5. $K$, $[AA']$'nın orta noktası: $A' = (2 \cdot 1 - 5,\ 2 \cdot 3 - 1) = (-3, 5)$.

![Koordinat düzleminde d: 2x − y + 1 = 0 doğrusu. A(5, 1) noktasından d'ye dik kesikli doğru çizilmiş; d'yi K(1, 3)'te dik açıyla kesiyor ve öbür tarafta A'(−3, 5)'e uzanıyor.](gorsel/ayt-matematik/24-03-dogruya-gore.svg "K, hem d üzerinde hem AA' parçasının ortasında. AK ve KA' eşit uzunlukta.")

![Akış şeması: A noktası ve d doğrusu; birinci adım d'nin eğimi m; ikinci adım dik eğim eksi 1 bölü m; üçüncü adım A'dan dik doğru; dördüncü adım kesişim K noktası; beşinci adım A' eşittir 2K eksi A.](gorsel/ayt-matematik/24-03-adimlar.svg "Beş adım: eğim, dik eğim, dik doğru, kesişim, orta nokta.")

**Kural.** $A(x_1, y_1)$ noktasının $ax + by + c = 0$ doğrusuna göre simetriğini bulmak için:

- Doğrunun eğimi $m = -\frac{a}{b}$; ona dik $[AA']$'nın eğimi $\frac{b}{a}$ olur (çarpımları $-1$).
- $A$'dan geçen dik doğru: $y - y_1 = \frac{b}{a}(x - x_1)$.
- Bu doğru ile verilen doğru ortak çözülür, kesişim $K(m, n)$ bulunur.
- $A$'nın $K$'ye göre simetriği alınır: $A'(2m - x_1,\ 2n - y_1)$.

## Bir doğrunun bir noktaya göre simetriği

**Örnek.** $d_1\colon 2x - y + 3 = 0$ doğrusunun $A(1, 2)$ noktasına göre simetriği olan $d_2$ doğrusunun denklemi nedir?

$d_1$ üzerindeki her $(x, y)$ noktasının simetriği $(2 - x,\ 4 - y)$'dir ve $d_2$ üzerindedir. Bu yüzden $d_1$'in denkleminde $x$ yerine $2 - x$, $y$ yerine $4 - y$ yazarız:

$$2(2 - x) - (4 - y) + 3 = 0 \;\Rightarrow\; -2x + y + 3 = 0 \;\Rightarrow\; d_2\colon 2x - y - 3 = 0$$

Kontrol: $B(0, 3) \in d_1$; simetriği $C(2, 1)$ ve $2 \cdot 2 - 1 - 3 = 0$, yani $C \in d_2$.

![Koordinat düzleminde birbirine paralel iki doğru: mavi d₁ ve yeşil d₂. d₁ üzerindeki B(0, 3) noktası, ortadaki A(1, 2) noktasından geçen kesikli doğruyla d₂ üzerindeki C(2, 1) noktasına bağlı.](gorsel/ayt-matematik/24-03-dogru-noktaya-gore.svg "A, BC parçasının ortası. d₁ ile d₂ paraleldir ve A'ya eşit uzaklıktadır.")

**Kural.** $d_1$'in $A(a, b)$ noktasına göre simetriğini bulmak için $d_1$'in denkleminde $x$ yerine $2a - x$, $y$ yerine $2b - y$ yazılır. Bulunan $d_2$, $d_1$'e **paraleldir** (eğimleri aynı) ve $A$ iki doğrudan eşit uzaklıktadır. $A$, $d_1$ üzerindeyse $d_2 = d_1$ olur.

Aynı "yerine yazma" fikri eksenler için de çalışır. Örneğin $y = 3x + 6$ doğrusunun:

- x eksenine göre simetriği ($y$ yerine $-y$): $-y = 3x + 6$, yani $y = -3x - 6$.
- $y = x$ doğrusuna göre simetriği ($x$ ile $y$ yer değiştirir): $x = 3y + 6$, yani $y = \frac{x - 6}{3}$.

## ÖSYM tuzakları

> **Simetriği orta nokta sanmak:** $A$'nın $B$'ye göre simetriği $\left(\frac{x + a}{2}, \frac{y + b}{2}\right)$ değildir; orta nokta $B$'nin kendisidir. Doğrusu $(2a - x,\ 2b - y)$.

> **Eksenleri karıştırmak:** x eksenine göre simetride $x$ **değişmez**, $y$'nin işareti değişir. "x eksenine göre" deyince $x$'in işaretini değiştirirsen yanlış noktayı bulursun.

> **$y = x$ ile $y = -x$'i karıştırmak:** $y = x$'te yalnızca yer değişir: $(b, a)$. $y = -x$'te yer değişir ve iki işaret de değişir: $(-b, -a)$.

> **Doğruya göre simetride dikmenin ayağında durmak:** $K$, simetrik nokta değil orta noktadır. Son adımda $A'(2m - x_1, 2n - y_1)$'i hesaplamayı unutma.

> **Doğrunun simetriğinde yalnızca sabit terimi değiştirmek:** Yerine yazma işlemini tam yap; paralel olduğunu bilmek $d_2$'nin eğimini verir, ama sabit terimi ancak hesapla bulunur.

## Kendini dene

### Soru 1
$A(-2, 7)$ noktasının $B(1, 3)$ noktasına göre simetriği aşağıdakilerden hangisidir?

A) $(-5, 11)$
B) $(3, -4)$
C) $(4, -1)$
D) $(4, 1)$
E) $(5, -1)$

**Cevap:** C
**Çözüm:** $A' = (2 \cdot 1 - (-2),\ 2 \cdot 3 - 7) = (4, -1)$. Kontrol: $(-2, 7)$ ile $(4, -1)$'in orta noktası $(1, 3)$. $(-5, 11)$, $B$'nin $A$'ya göre simetriğidir; $(3, -4)$, $B - A$ farkıdır.

### Soru 2
$A(-1, 4)$ noktasının $x = 3$ doğrusuna göre simetriği aşağıdakilerden hangisidir?

A) $(-7, 4)$
B) $(1, 4)$
C) $(4, 4)$
D) $(5, 4)$
E) $(7, 4)$

**Cevap:** E
**Çözüm:** $x = 3$ dikey bir aynadır; $y = 4$ aynı kalır. $3$, $-1$ ile $x'$'in ortası: $x' = 2 \cdot 3 - (-1) = 7$. $(1, 4)$, y eksenine göre simetriktir; $(5, 4)$, $2k + x$ yazmaktır.

### Soru 3
$d\colon x + 3y - 6 = 0$ doğrusunun orijine göre simetriği olan doğrunun y eksenini kestiği noktanın ordinatı kaçtır?

A) $-6$
B) $-2$
C) $2$
D) $3$
E) $6$

**Cevap:** B
**Çözüm:** Orijine göre simetride $x$ yerine $-x$, $y$ yerine $-y$: $-x - 3y - 6 = 0$, yani $x + 3y + 6 = 0$. $x = 0$ için $y = -2$. $2$, $d$'nin kendi kesişim değeridir; $-6$ ise yeni doğrunun x eksenini kestiği değerdir.

## Özet kartı

- Noktaya göre: $A(x, y)$'nin $B(a, b)$'ye göre simetriği $(2a - x,\ 2b - y)$; $B$ orta noktadır.
- x ekseni $(a, -b)$, y ekseni $(-a, b)$, orijin $(-a, -b)$.
- $y = x$: $(b, a)$; $y = -x$: $(-b, -a)$; $x = k$: $(2k - a, b)$; $y = k$: $(a, 2k - b)$.
- Doğruya göre: dik doğru, kesişim $K$, sonra $A$'nın $K$'ye göre simetriği.
- Doğrunun $A(a, b)$'ye göre simetriği: $x \to 2a - x$, $y \to 2b - y$ yaz; sonuç paralel doğrudur.
- Simetri uzunlukları korur; simetrik iki noktanın ortası aynanın üzerindedir.

## Sonraki adım

Alıştırmaya geç (aşağıdaki düğme). Sonraki ders **Temel Dönüşümlerin Bileşkeleri**: öteleme, dönme ve simetriyi art arda uygulayınca hangi özelliklerin korunduğunu, hangisinin değiştiğini göreceksin.
