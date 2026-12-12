---
baslik: Temel Dönüşümlerin Bileşkeleri
ders: ayt-matematik
sure: 20 dk
kaynak: MEBİ Konu Özeti 13cacb8bc0
guncelleme: 2026-12-12
---
# Temel Dönüşümlerin Bileşkeleri

<div class="giris" dir="rtl" lang="ar">

**الدرس ده عن إيه؟** عن إنك تطبّق تحويلتين ورا بعض على نفس النقطة أو الشكل: إزاحة (öteleme) ودوران (dönme) أو إزاحة وتماثل (simetri).

- هتعرف إن الترتيب بيفرق: لو بدّلت الترتيب ممكن توصل لنقطة تانية خالص.
- هتتعلم الإزاحة مع الدوران (ötelemeli dönme) والإزاحة مع التماثل (ötelemeli simetri)، وإيه اللي بيتغير وإيه اللي بيفضل زي ما هو: الأطوال وقياس الزوايا ثابتين، بس التماثل حوالين خط بيقلب اتجاه لفّ الشكل.
- هتشوف إن تماثلين ورا بعض ممكن يطلعوا دوران أو إزاحة.

**ليه مهم؟** أسئلة AYT في التحويلات غالبًا بتطلب تطبيق تحويلتين بالترتيب، أو ترجع من الصورة للنقطة الأصلية.

الحسابات سهلة، المهم تمشي خطوة خطوة وما تلخبطش الترتيب.

</div>

**Bu dersin sonunda:** bir noktaya ya da şekle art arda uygulanan öteleme, dönme ve simetri dönüşümlerinin sonucunu sırasıyla bulabilecek, görüntüden başlangıç noktasına geri dönebilecek ve hangi bileşkenin uzunluğu, açıyı ve dolanma yönünü koruduğunu söyleyebileceksin.

> **AYT'de yeri:** "$A$ noktası önce ... ötelenip sonra orijin etrafında $90^\circ$ döndürülürse görüntüsü nedir?", "görüntüsü verilen noktanın kendisi nedir?", "şekildeki $T$ üçgeni hangi dönüşümlerle $T'$ üçgenine dönüşür?" kalıpları gelir. Bileşke uzunluk ve açıyı koruduğu için alan ve çevre soruları da hesapsız çözülür.

## Önce hatırla

<details><summary>Simetri dönüşümünden: $A(4, -1)$ noktasının $B(1, 2)$ noktasına göre simetriği nedir?</summary>
$B$, $[AA']$'nın orta noktasıdır: $A'(2 \cdot 1 - 4,\ 2 \cdot 2 - (-1)) = (-2, 5)$. Kontrol: $\frac{4 + (-2)}{2} = 1$, $\frac{-1 + 5}{2} = 2$.
</details>

<details><summary>Simetri dönüşümünden: $(a, b)$ noktasının x eksenine, y eksenine, orijine ve $y = x$ doğrusuna göre simetrikleri nedir?</summary>
x eksenine göre $(a, -b)$, y eksenine göre $(-a, b)$, orijine göre $(-a, -b)$, $y = x$ doğrusuna göre $(b, a)$. Bu derste bunları öteleme ve dönmeyle art arda kullanacaksın.
</details>

## Dönüşümleri art arda uygulamak

Şimdiye kadar üç temel dönüşüm gördün:

| Dönüşüm | Kural |
|---|---|
| Öteleme ($a$ birim sağa, $b$ birim yukarı) | $(x, y) \to (x + a,\ y + b)$ |
| Orijin etrafında pozitif yönde dönme | $90^\circ$: $(x, y) \to (-y, x)$, $\ 180^\circ$: $(x, y) \to (-x, -y)$, $\ 270^\circ$: $(x, y) \to (y, -x)$ |
| Simetri | x ekseni: $(x, -y)$, y ekseni: $(-x, y)$, orijin: $(-x, -y)$, $y = x$: $(y, x)$ |

Bir noktaya önce bir dönüşüm, sonra ikinci dönüşüm uygulanırsa sonuçta elde edilen dönüşüme bu iki dönüşümün **bileşkesi** denir. İkinci dönüşüm, birincinin **görüntüsüne** uygulanır.

**Örnek.** $A(3, 1)$ noktası önce 2 birim sağa ve 1 birim yukarı ötelensin, sonra orijin etrafında pozitif yönde $90^\circ$ döndürülsün.

1. Öteleme: $A(3, 1) \to (3 + 2,\ 1 + 1) = (5, 2)$.
2. Dönme: $(5, 2) \to (-2, 5)$.

Aynı iki dönüşümü **ters sırayla** uygulayalım:

1. Dönme: $A(3, 1) \to (-1, 3)$.
2. Öteleme: $(-1, 3) \to (-1 + 2,\ 3 + 1) = (1, 4)$.

![Koordinat düzleminde A(3, 1) noktası. Mavi yol: A önce (5, 2) noktasına ötelenmiş, sonra döndürülerek (−2, 5) noktasına gitmiş. Yeşil yol: A önce döndürülerek (−1, 3) noktasına, sonra ötelenerek (1, 4) noktasına gitmiş.](gorsel/ayt-matematik/24-04-sira.svg "Aynı iki dönüşüm, farklı sıra: mavi yol (−2, 5) noktasında, yeşil yol (1, 4) noktasında biter. Düz oklar öteleme, kesikli oklar dönmedir.")

**Kural.** Bileşkede **sıra önemlidir**. Soruda "önce" denen dönüşümü önce uygula; sırayı değiştirirsen çoğu zaman başka bir nokta bulursun. (İki öteleme ya da aynı noktanın etrafındaki iki dönme gibi bazı bileşkelerde sıra sonucu değiştirmez; ama bunu bilmeden sırayı değiştirme.)

### Görüntüden başlangıca dönmek

**Örnek.** Bir $P$ noktası önce orijine göre simetriği alınıp sonra 3 birim sola ötelenince $P''(1, -4)$ bulunuyor. $P$ nedir?

Son yapılanı ilk geri al:

1. Öteleme geri alınır (3 birim sağa): $(1 + 3,\ -4) = (4, -4)$. Bu, simetriden çıkan noktadır.
2. Orijine göre simetri geri alınır (simetri kendi kendini geri alır): $(-4, 4)$.

$P(-4, 4)$. Kontrol: $(-4, 4) \to (4, -4) \to (4 - 3,\ -4) = (1, -4)$.

**Kural.** Görüntüden başlangıca giderken dönüşümleri **ters sırayla** ve **tersleriyle** uygula: öteleme ters yönde, $90^\circ$ dönme yerine $270^\circ$ dönme, simetri yine aynı simetri.

## Ötelemeli dönme dönüşümü

Öteleme ve dönme dönüşümünün birlikte uygulandığı dönüşüme **ötelemeli dönme dönüşümü** denir.

**Örnek.** $A(1, 1)$, $B(4, 1)$, $C(1, 3)$ köşeli üçgen önce orijin etrafında pozitif yönde $90^\circ$ döndürülüyor, sonra 4 birim aşağı öteleniyor.

| Köşe | $90^\circ$ dönme $(-y, x)$ | 4 birim aşağı $(x, y - 4)$ |
|---|---|---|
| $A(1, 1)$ | $A'(-1, 1)$ | $A''(-1, -3)$ |
| $B(4, 1)$ | $B'(-1, 4)$ | $B''(-1, 0)$ |
| $C(1, 3)$ | $C'(-3, 1)$ | $C''(-3, -3)$ |

![Koordinat düzleminde mavi ABC üçgeni, orijin etrafında 90 derece döndürülmüş gri kesikli A'B'C' üçgeni ve onun 4 birim aşağı ötelenmiş yeşil A''B''C'' üçgeni.](gorsel/ayt-matematik/24-04-otelemeli-donme.svg "Mavi üçgen önce döner (gri), sonra aşağı kayar (yeşil). Yeşil üçgenin kenarları ve açıları mavininkilerle aynıdır.")

Uzunlukları karşılaştır: $|AB| = 4 - 1 = 3$ ve $|A''B''| = 0 - (-3) = 3$; $|AC| = 2$ ve $|A''C''| = 2$. $A$ köşesindeki dik açı $A''$ köşesinde de diktir.

**Kural.** Ötelemeli dönme dönüşümünde şeklin üzerindeki herhangi iki nokta arasındaki **uzaklık değişmez**, şeklin üzerindeki **açıların ölçüleri de aynı kalır**. Bu yüzden şeklin çevresi ve alanı da değişmez. Köşelerin dolanma yönü de korunur: $A \to B \to C$ saat yönünün tersindeyse $A'' \to B'' \to C''$ de öyledir.

## Ötelemeli simetri dönüşümü

Öteleme ve simetri dönüşümünün birlikte uygulandığı dönüşüme **ötelemeli simetri dönüşümü** denir. Kumda yürüyen birinin ayak izlerini düşün: sol iz, yürüyüş çizgisine göre simetriği alınıp ileri kaydırılınca sağ ize dönüşür.

**Örnek.** $A(-3, 1)$, $B(-1, 1)$, $C(-3, 3)$ köşeli üçgenin önce x eksenine göre simetriği alınıyor, sonra 4 birim sağa öteleniyor. Kural: $(x, y) \to (x, -y) \to (x + 4,\ -y)$.

$A'(1, -1)$, $B'(3, -1)$, $C'(1, -3)$.

![Koordinat düzleminde mavi ABC üçgeni, x eksenine göre simetriği olan gri kesikli üçgen ve onun 4 birim sağa ötelenmiş yeşil A'B'C' üçgeni. Mavi üçgende dolanma oku saat yönünün tersine, yeşil üçgende saat yönüne dönüyor.](gorsel/ayt-matematik/24-04-otelemeli-simetri.svg "Uzunluklar ve açılar aynı kaldı ama A'dan B'ye, oradan C'ye giderken dönüş yönü tersine döndü.")

$|AB| = 2 = |A'B'|$, $|AC| = 2 = |A'C'|$ ve $A$'daki dik açı $A'$'da da diktir. Ama $A \to B \to C$ saat yönünün tersine dolanırken $A' \to B' \to C'$ saat yönüne dolanır: şekil "ters yüz" olmuştur.

**Kural.** Ötelemeli simetri dönüşümünde şeklin üzerindeki iki nokta arasındaki **uzaklık değişmez**, açıların **ölçüleri** de değişmez; fakat açıların **yönü** (köşelerin dolanma yönü) tersine döner. Bunun sebebi bir **doğruya** göre simetridir; öteleme yönü değiştirmez.

> **Dikkat:** Orijine (bir noktaya) göre simetri, $180^\circ$ dönmeyle aynıdır: $(x, y) \to (-x, -y)$. Bu yüzden noktaya göre simetri dolanma yönünü **değiştirmez**. Yönü değiştiren, x ekseni, y ekseni, $y = x$ gibi bir **doğruya** göre simetridir.

| Dönüşüm | Uzunluk | Açı ölçüsü | Dolanma yönü |
|---|---|---|---|
| Öteleme | korunur | korunur | korunur |
| Dönme | korunur | korunur | korunur |
| Doğruya göre simetri | korunur | korunur | **ters döner** |
| Ötelemeli dönme | korunur | korunur | korunur |
| Ötelemeli simetri | korunur | korunur | **ters döner** |

## İki simetrinin bileşkesi

Bir doğruya göre simetri yönü ters çevirir; ikinci bir doğru simetrisi onu yeniden düzeltir. Bu yüzden iki doğru simetrisinin bileşkesi bir dönme ya da öteleme olur.

**Örnek 1.** $(x, y)$ noktasının önce x eksenine, sonra $y = x$ doğrusuna göre simetriği: $(x, y) \to (x, -y) \to (-y, x)$. Bu, orijin etrafında pozitif yönde $90^\circ$ dönmedir. Örneğin $(2, 5) \to (2, -5) \to (-5, 2)$.

**Örnek 2.** $(x, y)$ noktasının önce x eksenine, sonra y eksenine göre simetriği: $(x, y) \to (x, -y) \to (-x, -y)$. Bu, orijine göre simetri, yani $180^\circ$ dönmedir.

**Örnek 3.** Paralel iki doğru: $x = a$ doğrusuna göre simetri $(x, y) \to (2a - x,\ y)$ kuralıyla yapılır ($[PP']$'nın orta noktasının apsisi $a$ olmalı). $P(5, 3)$ önce $x = 1$, sonra $x = 4$ doğrusuna göre yansıtılsın: $(5, 3) \to (2 - 5,\ 3) = (-3, 3) \to (8 - (-3),\ 3) = (11, 3)$. Nokta $6$ birim sağa gitti. Genel olarak $x \to 2a - x \to 2b - (2a - x) = x + 2(b - a)$: önce $x = a$, sonra $x = b$ doğrusuna göre simetri, $2(b - a)$ birimlik ötelemedir.

### Doğrunun görüntüsü

Bir doğrunun bileşke altındaki görüntüsünü bulmak için doğru üzerinden **iki nokta** seç, ikisini de dönüştür ve görüntülerden geçen doğruyu yaz. Uzunluk korunduğu için doğru yine doğruya gider.

**Örnek.** $y = x + 2$ doğrusu önce x eksenine göre yansıtılıp sonra 1 birim sağa ötelensin. Noktalar: $(0, 2) \to (0, -2) \to (1, -2)$ ve $(1, 3) \to (1, -3) \to (2, -3)$. Eğim $\frac{-3 - (-2)}{2 - 1} = -1$; $(1, -2)$'den geçen doğru $y = -x - 1$.

## Doğada ve sanatta dönüşümler

Simetri, dönme ve öteleme çevrenin her yerindedir. Bir kuş tüyündeki desenler simetriktir; bir çiçeğin taç yaprakları merkez etrafında dönmeyle ve simetriyle dizilir. Mimarlar yüzyıllardır binaların yapımında ve süslemesinde bu dönüşümleri kullanır. Halı, kilim, çini ve el işlerindeki desenler çoğunlukla bir motifin ötelenmesi, döndürülmesi ya da simetriğinin alınmasıyla oluşur.

![On altıncı yüzyıl Osmanlı çini paneli: kırmızı yaprak biçimli motifler ve mavi kıvrık yapraklar, kareler halinde tekrar ediyor.](gorsel/ayt-matematik/24-04-cini.jpg "İznik çinisi, yaklaşık 1580. Kırmızı motifin ortasından geçen dikey doğruya göre desen simetriktir; aynı motif yukarı, aşağı ve yana ötelenerek tekrar eder. Görsel: VeronikaB (Wikipedia Loves Art), CC BY 2.5.")

## ÖSYM tuzakları

> **Sırayı karıştırmak:** "Önce öteleme, sonra dönme" ile "önce dönme, sonra öteleme" genellikle farklı nokta verir. Seçeneklerde ters sıranın sonucu hep bulunur.

> **İkinci dönüşümü başlangıç noktasına uygulamak:** İkinci dönüşüm, birinci dönüşümün **görüntüsüne** uygulanır; $A$'ya değil $A'$'ya.

> **Geri dönerken sırayı korumak:** Görüntüden başlangıca giderken son yapılanı ilk geri al ve her dönüşümün tersini kullan: $90^\circ$ dönmenin tersi $270^\circ$ dönmedir.

> **Ötelemeli simetride açının değiştiğini sanmak:** Açıların ölçüsü değişmez, yalnızca dolanma yönü ters döner. Alan, çevre, kenar uzunlukları aynıdır.

> **Orijine göre simetriyi doğru simetrisi sanmak:** Orijine göre simetri $180^\circ$ dönmedir; dolanma yönünü değiştirmez.

## Kendini dene

### Soru 1
$A(2, -1)$ noktasının önce orijine göre simetriği alınıyor, sonra elde edilen nokta 3 birim sağa öteleniyor.

Buna göre son elde edilen nokta aşağıdakilerden hangisidir?

A) $(-5, 1)$
B) $(-2, 4)$
C) $(1, -1)$
D) $(1, 1)$
E) $(5, -1)$

**Cevap:** D
**Çözüm:** Orijine göre simetri: $(2, -1) \to (-2, 1)$. 3 birim sağa: $(-2 + 3,\ 1) = (1, 1)$. Ötelemeyi sola yapan $(-5, 1)$, simetriyi atlayan $(5, -1)$, ikinci koordinatın işaretini değiştirmeyen $(1, -1)$ bulur.

### Soru 2
Bir üçgene ötelemeli simetri dönüşümü uygulanıyor.

Buna göre üçgenin aşağıdaki özelliklerinden hangisi **değişir**?

A) Kenar uzunlukları
B) Açılarının ölçüleri
C) Köşelerinin dolanma yönü
D) Alanı
E) Çevresi

**Cevap:** C
**Çözüm:** Öteleme ve simetri iki nokta arasındaki uzaklığı korur; bu yüzden kenarlar, çevre ve alan aynı kalır. Açıların ölçüleri de korunur. Doğruya göre simetri yalnızca köşelerin dolanma yönünü tersine çevirir.

### Soru 3
Bir $P$ noktasının önce orijine göre simetriği alınıyor, sonra elde edilen noktanın $y = x$ doğrusuna göre simetriği alınınca $(4, 1)$ noktası bulunuyor.

Buna göre $P$ noktası aşağıdakilerden hangisidir?

A) $(-4, -1)$
B) $(-1, -4)$
C) $(-1, 4)$
D) $(1, 4)$
E) $(4, -1)$

**Cevap:** B
**Çözüm:** Son yapılanı ilk geri al: $(4, 1)$'in $y = x$'e göre simetriği $(1, 4)$; bunun orijine göre simetriği $(-1, -4)$. Kontrol: $(-1, -4) \to (1, 4) \to (4, 1)$. $(-4, -1)$, $y = x$ simetrisini unutmaktır; $(1, 4)$ ise orijin simetrisini unutmaktır.

## Özet kartı

- Bileşke: ikinci dönüşüm birincinin görüntüsüne uygulanır; **sıra önemlidir**.
- Geri dönerken: ters sırayla ve terslerle (öteleme ters yöne, $90^\circ$ yerine $270^\circ$).
- Ötelemeli dönme: uzunluk, açı ölçüsü ve dolanma yönü korunur.
- Ötelemeli simetri: uzunluk ve açı ölçüsü korunur, dolanma yönü ters döner.
- İki doğru simetrisi = dönme (kesişen doğrular) ya da öteleme (paralel doğrular, $2(b - a)$ birim).
- Doğrunun görüntüsü: iki noktasını dönüştür, yeni doğruyu yaz.

## Sonraki adım

Alıştırmaya geç (aşağıdaki düğme). Sonraki ders **Çemberde Teğet, Kiriş, Çap, Yay ve Kesen**; yeni bir üniteye, çemberin temel elemanlarına geçiyoruz. Uzunluğu ve açıyı koruyan dönüşüm fikri, çemberde eş kirişler ve eş yaylar konusunda yine işine yarayacak.
