---
baslik: Öteleme Dönüşümü
ders: ayt-matematik
sure: 20 dk
kaynak: MEBİ Konu Özeti 1afb230f48
guncelleme: 2026-12-12
---
# Öteleme Dönüşümü

<div class="giris" dir="rtl" lang="ar">

**الدرس ده عن إيه؟** عن الإزاحة (öteleme): إنك تحرّك نقطة أو شكل في المستوى يمين أو شمال أو فوق أو تحت، من غير ما تلفّه ولا تغيّر حجمه.

- هتعرف إزاي الإحداثيات بتتغير: الحركة يمين وشمال بتغيّر x بس، والحركة فوق وتحت بتغيّر y بس.
- هتتعلم تلاقي الإزاحة لو عندك نقطة وصورتها (görüntü)، وتطبّقها على نقط تانية.
- هتزحلق مثلث (üçgen) ودايرة (çember) وخط مستقيم (doğru)، وتشوف إن الأطوال والزوايا والمساحة ما بتتغيرش.

**ليه مهم؟** ده أول درس في التحويلات (dönüşümler)، وأسئلته في AYT سريعة ومضمونة لو مسكت قاعدة الإشارات.

الدرس قصير وسهل، بس خلي بالك من الإشارة السالبة.

</div>

**Bu dersin sonunda:** analitik düzlemde bir noktayı, bir çokgeni, bir çemberi ve bir doğruyu verilen yön ve miktarda öteleyebilecek, bir nokta ile görüntüsünden ötelemenin kuralını bulabileceksin.

> **AYT'de yeri:** "$A(2, -3)$ noktası 4 birim sola, 5 birim yukarı ötelenirse hangi nokta elde edilir?", "$A$ noktasını $A'$'ne götüren öteleme $B$'yi nereye götürür?", "Çember şu kadar ötelenirse denklemi ne olur?" gibi kısa sorular gelir. Ötelemeler sonraki derslerde dönme ve simetriyle birleştirilerek de sorulur.

## Önce hatırla

<details><summary>Doğru ile çemberin durumlarından: $y = 2x + 5$ doğrusu $x^2 + y^2 = 5$ çemberine göre nasıl bir konumdadır?</summary>
Merkez $(0, 0)$, $r = \sqrt{5}$. Doğru $2x - y + 5 = 0$; merkezin uzaklığı $\frac{|5|}{\sqrt{4 + 1}} = \frac{5}{\sqrt{5}} = \sqrt{5} = r$. Doğru çembere teğettir. Ortak çözümle: $x^2 + (2x + 5)^2 = 5 \Rightarrow 5x^2 + 20x + 20 = 0 \Rightarrow (x + 2)^2 = 0$; teğet noktası $(-2, 1)$.
</details>

<details><summary>Doğru ile çemberin durumlarından: $3x + 4y = k$ doğrusu $x^2 + y^2 = 25$ çemberinden 8 birimlik bir kiriş ayırıyorsa $k$ kaç olabilir?</summary>
Kiriş $2\sqrt{r^2 - d^2} = 8$ ise $\sqrt{25 - d^2} = 4$, $d = 3$. Merkezin doğruya uzaklığı $\frac{|k|}{5} = 3$, $k = 15$ ya da $k = -15$.
</details>

## Öteleme nedir?

Satranç tahtasında kale bir sütun boyunca ileri gider; şekli, yönü, boyu değişmez, yalnızca yeri değişir. Analitik düzlemde bir noktanın belli bir doğrultuda ve belli bir yönde yer değiştirmesine **öteleme** denir. Ötelenen noktaya **görüntü** denir ve genelde üs işaretiyle yazılır: $A$'nın görüntüsü $A'$.

## Eksenler boyunca öteleme

**Örnek.** $A(2, 3)$ noktasını dört ayrı yönde öteleyelim:

- 4 birim sağa: apsise 4 eklenir, $A'(6, 3)$.
- 3 birim sola: apsisten 3 çıkarılır, $A'(-1, 3)$.
- 2 birim yukarı: ordinata 2 eklenir, $A'(2, 5)$.
- 5 birim aşağı: ordinattan 5 çıkarılır, $A'(2, -2)$.

Sağa–sola giderken yalnızca $x$, yukarı–aşağı giderken yalnızca $y$ değişir.

**Kural.** $a > 0$ olmak üzere $A(x, y)$ noktası

| Öteleme | Görüntü |
|---|---|
| x ekseni boyunca pozitif yönde (sağa) $a$ birim | $A'(x + a,\ y)$ |
| x ekseni boyunca negatif yönde (sola) $a$ birim | $A'(x - a,\ y)$ |
| y ekseni boyunca pozitif yönde (yukarı) $a$ birim | $A'(x,\ y + a)$ |
| y ekseni boyunca negatif yönde (aşağı) $a$ birim | $A'(x,\ y - a)$ |

> **Tuzak:** "x ekseni boyunca" ifadesi noktanın x eksenine gideceği anlamına gelmez; nokta x eksenine **paralel** hareket eder ve yalnızca apsisi değişir.

## İki yönde birden öteleme

**Örnek.** $A(1, 1)$ noktası 4 birim sağa ve 3 birim yukarı ötelensin. Önce sağa: $(5, 1)$. Sonra yukarı: $(5, 4)$. Sonuç $A'(5, 4)$.

![Koordinat düzleminde A(1, 1) noktasından sağa doğru 4 birimlik mavi ok, oradan yukarı doğru 3 birimlik yeşil ok, A'(5, 4) noktasına varıyor. A'dan A' noktasına doğrudan giden sarı kesikli ok da çizili.](gorsel/ayt-matematik/24-01-nokta.svg "Önce sağa sonra yukarı gitmek ile önce yukarı sonra sağa gitmek aynı A' noktasına varır. Sarı ok ötelemenin tamamıdır.")

Önce yukarı, sonra sağa gitseydik $(1, 4)$ üzerinden yine $(5, 4)$'e varırdık: sıra önemli değildir.

**Kural.** $A(x, y)$ noktası yatayda $a$ birim, dikeyde $b$ birim ötelenirse

$$A'(x + a,\ y + b)$$

olur. Sağa ve yukarı için $a$, $b$ pozitif; sola ve aşağı için negatif alınır. Örneğin $A(-1, 4)$ noktası 3 birim sağa ve 6 birim aşağı ötelenirse $A'(-1 + 3,\ 4 - 6) = (2, -2)$.

### Ötelemeyi bulmak ve başka noktaya uygulamak

**Örnek.** Bir öteleme $A(3, -2)$ noktasını $A'(-1, 5)$ noktasına götürüyor. Aynı öteleme $B(0, 1)$ noktasını nereye götürür?

Apsis $3$'ten $-1$'e: $-1 - 3 = -4$, yani 4 birim sola. Ordinat $-2$'den $5$'e: $5 - (-2) = 7$, yani 7 birim yukarı. $B'(0 - 4,\ 1 + 7) = (-4, 8)$.

**Kural.** Öteleme miktarı **görüntü eksi ilk nokta** ile bulunur: $a = x' - x$, $b = y' - y$. Görüntüsü verilen noktanın kendisini bulmak için ters işlem yapılır: $x = x' - a$, $y = y' - b$.

## Şekillerin ötelenmesi

**Örnek.** Köşeleri $A(1, -2)$, $B(4, -2)$, $C(1, 1)$ olan $ABC$ üçgeni 5 birim sola ve 3 birim yukarı ötelensin. Her köşeye aynı öteleme uygulanır:

$$A'(-4, 1), \qquad B'(-1, 1), \qquad C'(-4, 4)$$

![Koordinat düzleminde mavi ABC dik üçgeni, köşeleri A(1, −2), B(4, −2), C(1, 1). Yeşil A'B'C' dik üçgeni, köşeleri A'(−4, 1), B'(−1, 1), C'(−4, 4). Her köşeden görüntüsüne giden sarı kesikli oklar birbirine paralel ve eşit uzunlukta.](gorsel/ayt-matematik/24-01-ucgen.svg "Üç ok da aynı yöne bakar ve aynı uzunluktadır. Üçgen dönmeden ve büyümeden kaymıştır.")

$|AB| = 3$, $|AC| = 3$, alan $\frac{3 \cdot 3}{2} = 4{,}5$. Görüntüde $|A'B'| = 3$, $|A'C'| = 3$, alan yine $4{,}5$; $A$ ve $A'$ köşelerindeki açılar diktir.

**Kural.** Öteleme bir şeklin

- kenar uzunluklarını, açılarını ve alanını **değiştirmez**,
- yönünü değiştirmez (şekil dönmez, ters dönmez),
- her noktasını aynı yöne ve aynı uzaklığa taşır.

Bu yüzden orta nokta, ağırlık merkezi gibi özel noktalar da aynı ötelemeyle taşınır.

### Çemberin ötelenmesi

**Örnek.** $(x - 1)^2 + (y + 2)^2 = 9$ çemberi 3 birim sağa ve 4 birim yukarı ötelensin. Yarıçap değişmez ($r = 3$), yalnızca merkez taşınır: $M(1, -2) \to M'(4, 2)$. Yeni çember

$$(x - 4)^2 + (y - 2)^2 = 9$$

Çember genel denklemle verilirse önce merkezi ve yarıçapı bul, sonra merkezi ötele.

### Doğrunun ötelenmesi

**Örnek.** $d\colon y = 2x + 1$ doğrusu 3 birim sağa ötelensin. Doğru üzerinden iki nokta seçip öteleyelim: $(0, 1) \to (3, 1)$ ve $(-1, -1) \to (2, -1)$. Bu iki noktadan geçen doğrunun eğimi $\frac{1 - (-1)}{3 - 2} = 2$; $y - 1 = 2(x - 3)$, yani $d'\colon y = 2x - 5$.

![Koordinat düzleminde mavi d: y = 2x + 1 doğrusu ve yeşil d': y = 2x − 5 doğrusu. (0, 1) noktasından (3, 1)'e ve (−1, −1) noktasından (2, −1)'e 3 birimlik sarı yatay oklar.](gorsel/ayt-matematik/24-01-dogru.svg "Ötelenen doğru eskisine paraleldir: eğim değişmez, yalnızca eksenleri kestiği yerler değişir.")

Kısa yol: Görüntü üzerindeki $(x, y)$ noktası, $d$ üzerindeki $(x - 3,\ y)$ noktasından gelmiştir. Bu yüzden $d$'nin denkleminde $x$ yerine $x - 3$ yazılır: $y = 2(x - 3) + 1 = 2x - 5$.

**Kural.** Bir doğru (ya da eğri) yatayda $a$, dikeyde $b$ birim ötelenirse denkleminde $x$ yerine $x - a$, $y$ yerine $y - b$ yazılır. Ötelenen doğru ilk doğruya paraleldir (ya da onunla çakışıktır).

> **Tuzak:** Sağa 3 birim ötelemede denkleme $x + 3$ değil $x - 3$ yazılır. Noktada apsise 3 eklenir, denklemde $x$'ten 3 çıkarılır. Emin değilsen iki nokta seçip öteleyerek kontrol et.

## ÖSYM tuzakları

> **Ekseni karıştırmak:** "y ekseni boyunca 5 birim" ötelemede ordinat değişir, apsis aynı kalır. $(2, 3)$ noktası y ekseni boyunca 5 birim yukarı giderse $(2, 8)$ olur, $(7, 3)$ değil.

> **Yönü ters almak:** Sola ve aşağı ötelemede koordinattan çıkarılır. Negatif koordinatta işaret dikkat ister: $(-3, -1)$ noktası 2 birim sola giderse $(-5, -1)$ olur.

> **Ötelemeyi ilk eksi görüntü almak:** $A(3, -2) \to A'(-1, 5)$ ötelemesi $(x' - x,\ y' - y) = (-4,\ 7)$'dir; $(4, -7)$ ters ötelemedir.

> **Çemberde yarıçapı değiştirmek:** Ötelemede yalnızca merkez taşınır; $r$ aynı kalır.

> **Doğru denkleminde işareti ters koymak:** Sağa $a$ birim ötelemede $x$ yerine $x - a$ yazılır.

## Kendini dene

### Soru 1
$A(-2, 5)$ noktası x ekseni boyunca pozitif yönde 4 birim, y ekseni boyunca negatif yönde 7 birim ötelendiğinde elde edilen nokta aşağıdakilerden hangisidir?

A) $(-6, 12)$
B) $(2, -2)$
C) $(-6, -2)$
D) $(2, 12)$
E) $(-9, 9)$

**Cevap:** B
**Çözüm:** Pozitif yönde x ekseni boyunca: apsis $-2 + 4 = 2$. Negatif yönde y ekseni boyunca: ordinat $5 - 7 = -2$. Sonuç $(2, -2)$. A iki yönü de ters alır; C yalnızca yatay yönü, D yalnızca dikey yönü ters alır.

### Soru 2
Bir öteleme $A(1, 4)$ noktasını $A'(-2, 6)$ noktasına götürmektedir.

Bu öteleme $y = x + 1$ doğrusunu aşağıdaki doğrulardan hangisine götürür?

A) $y = x - 4$
B) $y = x$
C) $y = x + 3$
D) $y = x + 4$
E) $y = x + 6$

**Cevap:** E
**Çözüm:** Öteleme: $-2 - 1 = -3$ (3 birim sola), $6 - 4 = 2$ (2 birim yukarı). Denklemde $x$ yerine $x + 3$, $y$ yerine $y - 2$ yazılır: $y - 2 = (x + 3) + 1$, yani $y = x + 6$. Kontrol: doğrunun $(0, 1)$ noktası $(-3, 3)$'e gider ve $-3 + 6 = 3$. Yatay ötelemenin işaretini ters koyan $y = x$, yalnızca yatay ötelemeyi yapan $y = x + 4$, iki yönü de ters alan $y = x - 4$ bulur.

### Soru 3
Bir $A$ noktası 3 birim sola ve 2 birim yukarı ötelendiğinde $A'(1, -4)$ noktası elde ediliyor.

Buna göre $A$ noktası aşağıdakilerden hangisidir?

A) $(4, -6)$
B) $(-2, -2)$
C) $(4, -2)$
D) $(-2, -6)$
E) $(3, -6)$

**Cevap:** A
**Çözüm:** Geri gitmek için ters öteleme yapılır: 3 birim sağa, 2 birim aşağı. $A(1 + 3,\ -4 - 2) = (4, -6)$. $(-2, -2)$, ötelemeyi $A'$'ne bir kez daha uygulamaktır; kontrol: $(4 - 3,\ -6 + 2) = (1, -4)$.

## Özet kartı

- Öteleme: noktanın belli doğrultu ve yönde yer değiştirmesi; görüntü $A'$.
- Sağa $a$: $(x + a, y)$; sola $a$: $(x - a, y)$; yukarı $a$: $(x, y + a)$; aşağı $a$: $(x, y - a)$.
- Yatayda $a$, dikeyde $b$: $(x + a,\ y + b)$; sıra önemli değil.
- Öteleme miktarı $=$ görüntü $-$ ilk nokta; ters öteleme ile ilk nokta bulunur.
- Uzunluk, açı ve alan korunur; çemberde yalnızca merkez taşınır.
- Doğru ötelenince denklemde $x \to x - a$, $y \to y - b$; yeni doğru eskisine paraleldir.

## Sonraki adım

Alıştırmaya geç (aşağıdaki düğme). Sonraki ders **Dönme Dönüşümü**: bir noktayı orijin etrafında belli bir açı kadar, özellikle $90^\circ$, $180^\circ$ ve $270^\circ$ döndürmeyi öğreneceksin. Ötelemede şeklin yönü değişmiyordu; dönmede ise şekil döner ama yine boyu ve alanı korunur.
