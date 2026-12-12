---
baslik: Çemberin Standart Denklemi
ders: ayt-matematik
sure: 20 dk
kaynak: MEBİ Konu Özeti fe28b08474
guncelleme: 2026-12-12
---
# Çemberin Standart Denklemi

<div class="giris" dir="rtl" lang="ar">

**الدرس ده عن إيه؟** عن الدايرة (çember) في المستوى الإحداثي: إزاي نكتب معادلتها لو عارفين مركزها (merkez) ونصف قطرها (yarıçap).

- هتعرف إن المعادلة جاية من قانون المسافة بين نقطتين، وإن اسمها çemberin standart denklemi (المعادلة القياسية للدايرة).
- هتتعلم تقرا المركز ونصف القطر من المعادلة من غير ما تغلط في الإشارة.
- هتكتب المعادلة لو عندك المركز ونقطة، أو طرفين القطر (çap)، وتعرف النقطة جوّه الدايرة ولا عليها ولا برّه.

**ليه مهم؟** ده أول درس في الدايرة في الهندسة التحليلية، وكل الدروس اللي بعده مبنية على المعادلة دي.

الفكرة كلها مسافة واحدة ثابتة من المركز. لو فهمتها، المعادلة هتطلع لوحدها.

</div>

**Bu dersin sonunda:** merkezi ve yarıçapı verilen çemberin denklemini yazabilecek, denklemi verilen çemberin merkezini ve yarıçapını okuyabilecek, bir noktanın çemberin üzerinde, içinde ya da dışında olduğunu söyleyebileceksin.

> **AYT'de yeri:** "Merkezi $M(2, -1)$ olan ve $A(5, 3)$'ten geçen çemberin denklemi", "$(x + 3)^2 + (y - 4)^2 = 25$ çemberinin merkezi", "Çember $P(a, 1)$ noktasından geçiyorsa $a$ kaçtır?" gibi kısa sorular gelir. Çemberin analitik incelenmesi sorularının hepsi bu denklemle başlar.

## Önce hatırla

<details><summary>İçten bölen noktadan: $A(0, 1)$ ve $B(6, 4)$ için $[AB]$'yi $\frac{|AC|}{|CB|} = 2$ oranında içten bölen $C$ noktası nedir?</summary>
$C\left(\frac{0 + 2 \cdot 6}{3}, \frac{1 + 2 \cdot 4}{3}\right) = C(4, 3)$. $C$, $B$'ye daha yakındır.
</details>

<details><summary>Dıştan bölen noktadan: Aynı $A$ ve $B$ için $[AB]$'yi $\frac{|AC|}{|BC|} = 2$ oranında dıştan bölen nokta nedir?</summary>
$C\left(\frac{0 - 12}{1 - 2}, \frac{1 - 8}{1 - 2}\right) = C(12, 7)$. $k > 1$ olduğundan $C$, $B$'nin ötesindedir; $B$ de $[AC]$'nin orta noktasıdır.
</details>

## Çember: sabit bir noktaya eşit uzaklık

Düzlemde sabit bir noktadan **eşit uzaklıkta** bulunan noktaların kümesine **çember** denir. Sabit nokta çemberin **merkezi**, çember üzerindeki herhangi bir noktanın merkeze uzaklığı çemberin **yarıçapı**dır ($r$). İki ucu çember üzerinde olan ve merkezden geçen doğru parçası **çap**tır; uzunluğu $2r$'dir.

Pergelle çember çizerken yaptığın da budur: pergelin sivri ucu merkezde sabit durur, kalemli ucu hep aynı açıklıkta, yani hep $r$ uzaklıkta döner.

## Denklem nereden çıkar?

**Örnek.** Merkezi $M(2, -1)$, yarıçapı $3$ birim olan çember üzerindeki bir $P(x, y)$ noktası hangi eşitliği sağlar?

$P$ çember üzerindeyse $|MP| = 3$'tür. İki nokta arasındaki uzaklık formülüyle:

$$\sqrt{(x - 2)^2 + (y - (-1))^2} = 3$$

İki tarafın karesini al:

$$(x - 2)^2 + (y + 1)^2 = 9$$

Çember üzerindeki her nokta bu denklemi sağlar; denklemi sağlayan her nokta da merkeze $3$ birim uzaktadır, yani çemberin üzerindedir.

![Koordinat düzleminde M(a, b) merkezli açık mavi çember. Merkezden çember üzerindeki P(x, y) noktasına kırmızı yarıçap r. M'den sağa sarı kesikli x − a kenarı, oradan P'ye yukarı sarı kesikli y − b kenarı; eksenlerde a, x ve b, y işaretli.](gorsel/ayt-matematik/23-01-tanim.svg "Yarıçap, dik kenarları x − a ve y − b olan dik üçgenin hipotenüsüdür. Pisagor teoremi denklemi verir.")

**Kural.** Merkezi $M(a, b)$ ve yarıçapı $r$ birim olan çemberin **standart denklemi**:

$$(x - a)^2 + (y - b)^2 = r^2$$

Bu, $|MP| = r$ eşitliğinin karesi alınmış hâlidir; şekildeki dik üçgende Pisagor teoremidir.

## Denklemden merkez ve yarıçap okumak

**Örnek.** $(x + 3)^2 + (y - 4)^2 = 25$ çemberinin merkezi ve yarıçapı nedir?

Denklemi kalıba benzet: $x + 3 = x - (-3)$ ve $y - 4$. O hâlde $a = -3$, $b = 4$; $r^2 = 25$ ise $r = 5$. Merkez $M(-3, 4)$, yarıçap $5$.

![Koordinat düzleminde M(−3, 4) merkezli, 5 birim yarıçaplı açık mavi çember. Merkezden sağa kırmızı kesikli yarıçap. Çemberin en sağ (2, 4), en sol (−8, 4), en üst (−3, 9) ve en alt (−3, −1) noktaları işaretli; çember orijinden de geçiyor.](gorsel/ayt-matematik/23-01-ornek.svg "Merkezden sağa, sola, yukarı ve aşağı 5'er birim git: en sağ nokta 2, en sol −8, en üst 9, en alt −1.")

Çember orijinden de geçer: $(0 + 3)^2 + (0 - 4)^2 = 9 + 16 = 25$.

Dikkat edilecek üç durum:

- **İşaret:** Parantezin içindeki sayının işareti merkezin koordinatının **tersidir**. $(x + 3)$ ise $a = -3$.
- **Eksik terim:** $(x - 1)^2 + y^2 = 7$ çemberinde $y^2 = (y - 0)^2$; merkez $M(1, 0)$, $r^2 = 7$ ise $r = \sqrt{7}$. Sağdaki sayı yarıçapın kendisi değil, **karesidir**.
- **Katsayı:** $3(x - 1)^2 + 3(y + 2)^2 = 27$ ise önce iki tarafı $3$'e böl: $(x - 1)^2 + (y + 2)^2 = 9$, merkez $M(1, -2)$, $r = 3$.

Sağ taraf $0$ olursa ($(x - 1)^2 + (y + 2)^2 = 0$) denklemi yalnızca $(1, -2)$ noktası sağlar; sağ taraf negatifse denklemi sağlayan hiçbir nokta yoktur. İki kare toplamı negatif olamaz. Çember için sağ tarafın pozitif olması gerekir.

## Bir nokta çemberin üzerinde mi?

**Örnek.** $A(5, 2)$ noktası $(x - 2)^2 + (y + 1)^2 = 18$ çemberinin üzerinde midir?

Koordinatları yerine yaz: $(5 - 2)^2 + (2 + 1)^2 = 9 + 9 = 18$. Denklem sağlanıyor; $A$ çemberin üzerindedir.

**Örnek.** $P(k, 1)$ noktası $(x - 2)^2 + (y + 1)^2 = 13$ çemberinin üzerindeyse $k$ kaçtır?

$(k - 2)^2 + (1 + 1)^2 = 13 \Rightarrow (k - 2)^2 = 9 \Rightarrow k - 2 = \pm 3$: $k = 5$ ya da $k = -1$. Aynı ordinata sahip iki nokta vardır, çünkü $y = 1$ yatay doğrusu çemberi iki yerde keser.

### Noktanın çembere göre konumu

Bir $P$ noktasının merkeze uzaklığını yarıçapla karşılaştır. Karekök almadan da yapılabilir: $(x - a)^2 + (y - b)^2$ değerini $r^2$ ile karşılaştır.

| $(x - a)^2 + (y - b)^2$ | Uzaklık | $P$ nerede? |
|---|---|---|
| $= r^2$ | $\lvert MP \rvert = r$ | çemberin üzerinde |
| $< r^2$ | $\lvert MP \rvert < r$ | çemberin içinde |
| $> r^2$ | $\lvert MP \rvert > r$ | çemberin dışında |

**Örnek.** $M(1, 1)$ merkezli, $5$ birim yarıçaplı çember için $A(4, 5)$, $B(3, -1)$ ve $C(-4, 5)$ noktalarının yeri:

- $A$: $3^2 + 4^2 = 25 = r^2$, üzerinde.
- $B$: $2^2 + (-2)^2 = 8 < 25$, içinde.
- $C$: $(-5)^2 + 4^2 = 41 > 25$, dışında.

![M(1, 1) merkezli açık mavi çember. A(4, 5) çemberin üzerinde, B(3, −1) çemberin içinde, C(−4, 5) çemberin dışında; her biri merkeze kesikli çizgiyle bağlı.](gorsel/ayt-matematik/23-01-konum.svg "Merkeze olan kesikli çizgi yarıçapa eşitse nokta üzerinde, kısaysa içinde, uzunsa dışındadır.")

Dışarıdaki bir $P$ noktasından çembere en kısa ve en uzun yol, $P$'yi merkeze bağlayan doğru üzerindedir: çember üzerindeki en yakın noktanın $P$'ye uzaklığı $|MP| - r$, en uzak noktanınki $|MP| + r$'dir. Örnekte $|MC| = \sqrt{41}$ olduğundan bu uzaklıklar $\sqrt{41} - 5$ ve $\sqrt{41} + 5$'tir.

## Denklemi yazmak: merkez ve yarıçapı bul

Standart denklemi yazmak için iki şey gerekir: merkez ve yarıçap. Soru bunları doğrudan vermiyorsa önce onları bul.

![Akış şeması: Ne verilmiş? Merkez M ve bir nokta A verildiyse r = MA uzunluğu. Çapın uçları A ve B verildiyse M orta noktadır, r = AB uzunluğunun yarısı. Çemberin üç noktası verildiyse M, üç noktaya eşit uzaktadır. Üç yol da (x − a)² + (y − b)² = r² denklemine çıkar.](gorsel/ayt-matematik/23-01-adimlar.svg "Her yolun sonunda aynı kalıp var: önce M ve r, sonra denklem.")

**Örnek (merkez ve bir nokta).** Merkezi $M(1, 2)$ olan ve $A(4, 6)$'dan geçen çember: $r = |MA| = \sqrt{9 + 16} = 5$. Denklem $(x - 1)^2 + (y - 2)^2 = 25$.

**Örnek (çapın uçları).** $A(-1, 3)$ ve $B(5, -5)$ bir çapın uç noktaları olsun. Merkez çapın orta noktasıdır: $M\left(\frac{-1 + 5}{2}, \frac{3 - 5}{2}\right) = M(2, -1)$. Yarıçap çapın yarısıdır: $|AB| = \sqrt{36 + 64} = 10$, $r = 5$. Denklem $(x - 2)^2 + (y + 1)^2 = 25$.

**Örnek (üç nokta).** Çember $A(-2, 1)$, $B(4, 1)$ ve $C(-2, -7)$ noktalarından geçiyor. Merkez $M(a, b)$ üç noktaya eşit uzaktadır.

- $A$ ile $B$'nin ordinatları eşit; $M$ bu ikisine eşit uzak olduğundan apsisi tam ortadadır: $a = \frac{-2 + 4}{2} = 1$.
- $|MA| = |MC|$: $(1 + 2)^2 + (b - 1)^2 = (1 + 2)^2 + (b + 7)^2 \Rightarrow (b - 1)^2 = (b + 7)^2 \Rightarrow b = -3$.

$M(1, -3)$, $r = |MA| = \sqrt{9 + 16} = 5$. Denklem $(x - 1)^2 + (y + 3)^2 = 25$. Kontrol: $C$ için $9 + 16 = 25$.

## ÖSYM tuzakları

> **Merkezin işaretini ters okumak:** $(x + 3)^2 + (y - 4)^2 = 25$ çemberinin merkezi $(3, -4)$ değil, $(-3, 4)$'tür.

> **$r^2$ yerine $r$ yazmak:** $(x - 1)^2 + y^2 = 16$ ise $r = 4$'tür, $16$ değil. Denklemi yazarken de tersini yapma: $r = 3$ ise sağ taraf $9$'dur.

> **Çapı yarıçap sanmak:** Çapın uçları verilirse $r = \frac{|AB|}{2}$'dir. $|AB|$'yi yarıçap alan, alanı ya da denklemi yanlış bulur.

> **Katsayıyı bölmeden okumak:** $2(x - 1)^2 + 2(y + 3)^2 = 18$ çemberinde $r^2 = 9$'dur, $18$ değil.

> **İki çözümden birini atmak:** $P(k, 1)$ gibi bir koordinatı bilinmeyen nokta çoğunlukla iki değer verir ($k - 2 = \pm 3$). Soru "değerler toplamı" isterse ikisini de kullan.

## Kendini dene

### Soru 1
$2(x + 1)^2 + 2(y - 3)^2 = 32$ denklemiyle verilen çemberin çapı kaç birimdir?

A) $4$
B) $4\sqrt{2}$
C) $8$
D) $8\sqrt{2}$
E) $16$

**Cevap:** C
**Çözüm:** İki tarafı $2$'ye böl: $(x + 1)^2 + (y - 3)^2 = 16$, $r = 4$, çap $2r = 8$. $4$, yarıçaptır; $4\sqrt{2}$, bölmeden $\sqrt{32}$ almaktır; $16$ ise $r^2$'dir.

### Soru 2
$(x - 1)^2 + (y + 3)^2 = m - 3$ denklemi, yarıçapı $4$ birimden küçük bir çember belirtmektedir.

Buna göre $m$'nin alabileceği kaç farklı tam sayı değeri vardır?

A) $3$
B) $4$
C) $15$
D) $16$
E) $17$

**Cevap:** C
**Çözüm:** Sağ taraf $r^2$'dir: $0 < m - 3 < 16$, yani $3 < m < 19$. Tam sayılar $4, 5, \dots, 18$: $15$ tane. $m = 3$'te sağ taraf $0$ olur ve denklem yalnızca bir nokta belirtir; $m = 19$'da $r = 4$ olur. Bunlardan birini sayan $16$, ikisini sayan $17$ bulur. Sağ tarafı $r$ sanıp $m - 3 < 4$ yazan $3$ bulur.

### Soru 3
Merkezi $M(2, 3)$ olan çember $P(5, 7)$ noktasından geçiyor. $Q(k, 3)$ noktası bu çemberin **içinde** kalıyor.

Buna göre $k$'nin alabileceği kaç farklı tam sayı değeri vardır?

A) $5$
B) $7$
C) $9$
D) $10$
E) $11$

**Cevap:** C
**Çözüm:** $r = |MP| = \sqrt{9 + 16} = 5$. İçinde olma şartı $(k - 2)^2 + 0 < 25$, yani $-5 < k - 2 < 5$, $-3 < k < 7$. Tam sayılar $-2, -1, \dots, 6$: $9$ tane. $11$, çemberin üzerindeki $-3$ ve $7$'yi de saymaktır.

## Özet kartı

- Çember: merkeze uzaklığı $r$ olan noktaların kümesi; çap $2r$.
- Standart denklem: $(x - a)^2 + (y - b)^2 = r^2$, merkez $M(a, b)$, yarıçap $r$.
- Parantezdeki sayının işareti merkezin koordinatının tersidir; sağdaki sayı $r^2$'dir.
- Nokta denklemi sağlıyorsa çemberin üzerindedir; $(x - a)^2 + (y - b)^2$ değeri $r^2$'den küçükse içinde, büyükse dışındadır.
- Merkez ve bir nokta: $r = |MA|$. Çapın uçları: $M$ orta nokta, $r = \frac{|AB|}{2}$.
- Katsayılı denklemde önce $x^2$ ve $y^2$'li karelerin katsayısını $1$ yap.

## Sonraki adım

Alıştırmaya geç (aşağıdaki düğme). Sonraki ders **Özel Çember Denklemleri**: merkezi orijinde ya da eksen üzerinde olan, eksenlere teğet olan çemberlerin denklemlerinin bu standart denklemden nasıl sadeleştiğini göreceksin.
