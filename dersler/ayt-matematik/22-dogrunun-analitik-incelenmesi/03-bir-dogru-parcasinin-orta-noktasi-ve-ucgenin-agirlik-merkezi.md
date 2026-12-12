---
baslik: Bir Doğru Parçasının Orta Noktası ve Üçgenin Ağırlık Merkezinin Koordinatları
ders: ayt-matematik
sure: 25 dk
kaynak: MEBİ Konu Özeti 828fa767c9
guncelleme: 2026-12-12
---
# Bir Doğru Parçasının Orta Noktası ve Üçgenin Ağırlık Merkezinin Koordinatları

<div class="giris" dir="rtl" lang="ar">

**الدرس ده عن إيه؟** إزاي تلاقي إحداثيات نقطة المنتصف (orta nokta) لقطعة مستقيمة، والنقطة اللي بتقسم القطعة بنسبة معيّنة، ومركز ثقل المثلث (ağırlık merkezi).

- هتعرف إن نقطة المنتصف هي متوسط الإحداثيات، وتلاقي الطرف التاني لو عارف طرف واحد والمنتصف.
- هتتعلم قانون النقطة اللي بتقسم القطعة بنسبة k، وإزاي تكمّل رؤوس متوازي الأضلاع (paralelkenar) من إن القطرين بينصّفوا بعض.
- هتحسب مركز ثقل المثلث من متوسط الرؤوس التلاتة، وتلاقي رأس ناقص لو عارف المركز.

**ليه مهم؟** القوانين دي قصيرة وبتيجي كتير في AYT، لوحدها أو جوّه أسئلة المستقيم والمثلث.

كلها فكرة واحدة: المتوسط. ركّز فيها وهتلاقي الباقي سهل.

</div>

**Bu dersin sonunda:** bir doğru parçasının orta noktasını ve onu verilen oranda bölen noktayı, paralelkenarın eksik köşesini ve üçgenin ağırlık merkezini koordinatlarla bulabileceksin.

> **AYT'de yeri:** "$[AB]$'nin orta noktası $M(3, 1)$ ve $A(1, -2)$ ise $B$ nedir?", "Köşeleri verilen üçgenin ağırlık merkezi", "$ABCD$ paralelkenarının $D$ köşesi" gibi kısa işlem soruları ve bilinmeyen koordinat bulma soruları gelir. Uzaklık formülüyle birlikte kullanıldığı karma sorular da sık görülür.

## Önce hatırla

<details><summary>İki nokta arasındaki uzaklıktan: $A(-2, 3)$ ile $B(4, -5)$ arası kaç birimdir?</summary>
$|AB| = \sqrt{(4 - (-2))^2 + (-5 - 3)^2} = \sqrt{36 + 64} = \sqrt{100} = 10$.
</details>

<details><summary>İki nokta arasındaki uzaklıktan: $A(a, 1)$, $B(4, 5)$ ve $|AB| = 5$ ise $a$ hangi değerleri alabilir?</summary>
$(4 - a)^2 + 16 = 25$, $(4 - a)^2 = 9$, $4 - a = \pm 3$: $a = 1$ ya da $a = 7$.
</details>

## Orta nokta: koordinatların ortalaması

**Örnek.** $A(2, 1)$ ve $B(6, 7)$ noktalarını birleştiren doğru parçasının orta noktası $M$'yi bulalım.

Noktalardan x eksenine dikmeler indir. $[AB]$ ikiye eşit bölünürse dikmelerin x eksenindeki izleri de eşit bölünür (paralel doğrular kestikleri doğruları orantılı böler). x ekseninde $2$ ile $6$'nın tam ortası $4$'tür. Aynı şekilde y ekseninde $1$ ile $7$'nin ortası $4$'tür. Sonuç: $M(4, 4)$.

![Koordinat düzleminde A(2, 1) ile B(6, 7) arasında mavi doğru parçası, ortasında kırmızı M(4, 4) noktası. Üç noktadan eksenlere noktalı dikmeler; x ekseninde 2, 4, 6, y ekseninde 1, 4, 7 işaretli. AM ve MB parçaları üzerinde eşitlik çentikleri.](gorsel/ayt-matematik/22-03-orta-nokta.svg "x ekseninde 4, 2 ile 6'nın tam ortası; y ekseninde 4, 1 ile 7'nin tam ortası.")

**Kural.** $A(x_1, y_1)$ ve $B(x_2, y_2)$ noktalarının orta noktası:

$$M\left(\frac{x_1 + x_2}{2},\ \frac{y_1 + y_2}{2}\right)$$

**Örnek 2.** $A(-3, 5)$ ve $B(7, -1)$: $M\left(\frac{-3 + 7}{2}, \frac{5 + (-1)}{2}\right) = M(2, 2)$.

### Bir uç ve orta nokta biliniyorsa

**Örnek.** $[AB]$'nin orta noktası $M(3, 1)$ ve $A(1, -2)$ ise $B(x, y)$ nedir?

$$\frac{1 + x}{2} = 3 \Rightarrow x = 5, \qquad \frac{-2 + y}{2} = 1 \Rightarrow y = 4$$

$B(5, 4)$. Kısa yol: $A$'dan $M$'ye gelirken apsis $2$, ordinat $3$ arttı; $M$'den $B$'ye aynı miktar daha artar: $(3 + 2,\ 1 + 3) = (5, 4)$. Formülle: $x_2 = 2x_M - x_1$, $y_2 = 2y_M - y_1$.

> **Tuzak:** Bilinen uçla orta noktanın ortalamasını almak. $A(1, -2)$ ve $M(3, 1)$'in ortalaması $(2, -\frac{1}{2})$'dir; bu, $[AM]$'nin orta noktasıdır, $B$ değil.

Bu yöntem bir noktanın başka bir noktaya göre **simetriği** için de kullanılır: $A$'nın $M$'ye göre simetriği, $M$ orta nokta olacak biçimde alınan noktadır.

## Doğru parçasını bir oranda bölen nokta

**Örnek.** $A(1, 2)$ ve $B(7, 11)$ veriliyor. $[AB]$ üzerindeki $C$ noktası için $\frac{|AC|}{|CB|} = 2$ ise $C$ nedir?

$|AC| = 2|CB|$ ise $[AB]$ üç eşit parçaya ayrılır; $C$, $A$'dan başlayıp yolun $\frac{2}{3}$'ünü gitmiştir. $A$'dan $B$'ye apsis $6$, ordinat $9$ artıyor:

$$C = \left(1 + \tfrac{2}{3} \cdot 6,\ 2 + \tfrac{2}{3} \cdot 9\right) = (5, 8)$$

**Kural.** $C \in [AB]$ ve $\frac{|AC|}{|CB|} = k$ ise

$$C\left(\frac{x_1 + k\,x_2}{1 + k},\ \frac{y_1 + k\,y_2}{1 + k}\right)$$

Örnekte $k = 2$: $C\left(\frac{1 + 14}{3}, \frac{2 + 22}{3}\right) = C(5, 8)$. Aynı sonuç.

$k = 1$ yazılırsa $C$ orta nokta olur ve formül $\left(\frac{x_1 + x_2}{2}, \frac{y_1 + y_2}{2}\right)$'ye döner. Yani orta nokta formülü bu formülün özel hâlidir.

> **Tuzak:** $k$'yı yanlış uca yazmak. $k$, **$B$'nin** koordinatlarıyla çarpılır. $|AC| = 2|CB|$ ise $C$, $B$'ye daha yakındır; bulduğun nokta $A$'ya yakın çıktıysa oranı ters kullanmışsındır.

## Paralelkenarın köşeleri

**Örnek.** $ABCD$ paralelkenarında $A(1, 1)$, $B(6, 2)$, $C(8, 6)$ ise $D$ nedir?

Paralelkenarın köşegenleri birbirini ortalar. $[AC]$ ve $[BD]$ köşegenlerinin orta noktası aynı $K$ noktasıdır:

$$\frac{x_A + x_C}{2} = \frac{x_B + x_D}{2} \quad\Rightarrow\quad x_A + x_C = x_B + x_D$$

$1 + 8 = 6 + x_D$ ise $x_D = 3$; $1 + 6 = 2 + y_D$ ise $y_D = 5$. $D(3, 5)$.

![ABCD paralelkenarı açık mavi: A(1, 1), B(6, 2), C(8, 6), D(3, 5). Köşegenler kesikli: AC yeşil, BD sarı. İkisi kırmızı K noktasında kesişiyor.](gorsel/ayt-matematik/22-03-paralelkenar.svg "İki köşegen K noktasında kesişir ve K ikisinin de orta noktasıdır. Karşılıklı köşelerin toplamları eşittir.")

**Kural.** $ABCD$ paralelkenarında **karşılıklı** köşelerin koordinat toplamları eşittir:

$$x_1 + x_3 = x_2 + x_4 \qquad y_1 + y_3 = y_2 + y_4$$

Karşılıklı köşeler $A$–$C$ ve $B$–$D$'dir. Köşe sırası verilmeden "üç köşesi verilen paralelkenar" sorulursa hangi köşelerin karşılıklı olduğu değişebileceğinden üç farklı dördüncü köşe çıkabilir; bu yüzden harflerin sırasına dikkat et.

## Üçgenin ağırlık merkezi

Üçgende bir köşeyi karşı kenarın orta noktasına birleştiren doğru parçasına **kenarortay** denir. Üç kenarortay tek bir noktada kesişir; bu nokta **ağırlık merkezi** $G$'dir.

**Örnek.** Köşeleri $A(1, 5)$, $B(-2, -1)$, $C(7, 2)$ olan üçgenin ağırlık merkezi:

$$G\left(\frac{1 + (-2) + 7}{3},\ \frac{5 + (-1) + 2}{3}\right) = G(2, 2)$$

![ABC üçgeni açık mavi: A(1, 5), B(−2, −1), C(7, 2). Kenarların orta noktaları D, E, F yeşil; köşelerden karşı kenarın orta noktasına yeşil kesikli kenarortaylar. Üç kenarortay kırmızı G(2, 2) noktasında kesişiyor.](gorsel/ayt-matematik/22-03-agirlik.svg "Üç kenarortay aynı noktada, G'de kesişir. G'den köşeye olan parça, G'den kenara olan parçanın iki katıdır.")

**Kural.** Köşeleri $A(x_1, y_1)$, $B(x_2, y_2)$, $C(x_3, y_3)$ olan üçgenin ağırlık merkezi:

$$G\left(\frac{x_1 + x_2 + x_3}{3},\ \frac{y_1 + y_2 + y_3}{3}\right)$$

**Neden böyle?** Geometriden bildiğin gibi $G$, kenarortayı köşeden itibaren $2 : 1$ oranında böler. $[BC]$'nin orta noktası $D\left(\frac{5}{2}, \frac{1}{2}\right)$; $G$, $[AD]$'yi $\frac{|AG|}{|GD|} = 2$ oranında böler:

$$G\left(\frac{1 + 2 \cdot \frac{5}{2}}{3},\ \frac{5 + 2 \cdot \frac{1}{2}}{3}\right) = G(2, 2)$$

İki yol aynı sonucu verir.

### Ağırlık merkezinden eksik köşe

**Örnek.** Ağırlık merkezi $G(1, 2)$ olan üçgenin iki köşesi $A(-1, 4)$ ve $B(3, -1)$ ise üçüncü köşe $C$ nedir?

Köşelerin toplamı, $G$'nin üç katıdır: $x_C = 3 \cdot 1 - (-1) - 3 = 1$, $y_C = 3 \cdot 2 - 4 - (-1) = 3$. $C(1, 3)$. Kontrol: $\frac{-1 + 3 + 1}{3} = 1$, $\frac{4 - 1 + 3}{3} = 2$.

## ÖSYM tuzakları

> **Ağırlık merkezinde ikiye bölmek:** Orta noktada $2$'ye, ağırlık merkezinde **$3$'e** bölünür. Üç köşenin toplamını $2$'ye bölen, seçeneklerdeki hazır yanlışı bulur.

> **Uç yerine orta noktayı bulmak:** $A$ ve $M$ verilip $B$ istenirse $A$ ile $M$'nin ortalaması alınmaz; $B = 2M - A$ yapılır.

> **Oranı ters kullanmak:** $\frac{|AC|}{|CB|} = k$ ise $k$, $B$'nin koordinatlarının katsayısıdır. Sonucu "hangi uca daha yakın?" sorusuyla kontrol et.

> **Paralelkenarda yanlış köşeleri eşleştirmek:** Toplamları eşit olan köşeler **karşılıklı** olanlardır ($A + C = B + D$). Komşu köşeleri ($A + B = C + D$) eşitlemek yanlış nokta verir.

> **İşaretli koordinatı toplarken hata:** $1 + (-2) + 7 = 6$; eksi işaretli koordinatı toplamda unutma.

## Kendini dene

### Soru 1
Uç noktalarından biri x ekseni, diğeri y ekseni üzerinde olan $[AB]$ doğru parçasının orta noktası $M(3, -2)$'dir.

Buna göre $|AB|$ kaç birimdir?

A) $\sqrt{13}$
B) $5$
C) $2\sqrt{13}$
D) $10$
E) $4\sqrt{13}$

**Cevap:** C
**Çözüm:** $A(a, 0)$ ve $B(0, b)$ için orta nokta $\left(\frac{a}{2}, \frac{b}{2}\right) = (3, -2)$: $A(6, 0)$, $B(0, -4)$. $|AB| = \sqrt{36 + 16} = \sqrt{52} = 2\sqrt{13}$. $\sqrt{13}$, $M$'nin orijine uzaklığıdır (yani $|AB|$'nin yarısı); $10$, $6 + 4$ toplamıdır.

### Soru 2
Köşeleri $A(0, 0)$, $B(6, 0)$ ve $C(0, 9)$ olan üçgenin ağırlık merkezinin orijine uzaklığı kaç birimdir?

A) $3$
B) $\sqrt{13}$
C) $5$
D) $3\sqrt{5}$
E) $3\sqrt{13}$

**Cevap:** B
**Çözüm:** $G\left(\frac{0 + 6 + 0}{3}, \frac{0 + 0 + 9}{3}\right) = G(2, 3)$, $|OG| = \sqrt{4 + 9} = \sqrt{13}$. $3\sqrt{13}$, $3$'e bölmeyi unutup $(6, 9)$ noktasının uzaklığını almaktır.

### Soru 3
$A(-2, 6)$ ve $B(6, -2)$ noktaları veriliyor. $[AB]$'nin orta noktası $M$, $[AM]$'nin orta noktası $N$'dir.

Buna göre $N$ noktası aşağıdakilerden hangisidir?

A) $(0, 4)$
B) $(1, 3)$
C) $(2, 2)$
D) $(4, 0)$
E) $(4, 4)$

**Cevap:** A
**Çözüm:** $M\left(\frac{-2 + 6}{2}, \frac{6 - 2}{2}\right) = M(2, 2)$. $N\left(\frac{-2 + 2}{2}, \frac{6 + 2}{2}\right) = N(0, 4)$. $(2, 2)$, $M$'nin kendisidir; $(4, 0)$, $[MB]$'nin orta noktasıdır.

## Özet kartı

- Orta nokta: $M\left(\frac{x_1 + x_2}{2}, \frac{y_1 + y_2}{2}\right)$; bir uç ve orta nokta biliniyorsa öbür uç $2M - A$.
- $\frac{|AC|}{|CB|} = k$ ise $C\left(\frac{x_1 + kx_2}{1 + k}, \frac{y_1 + ky_2}{1 + k}\right)$; $k = 1$ orta noktadır.
- Paralelkenar $ABCD$: $x_1 + x_3 = x_2 + x_4$, $y_1 + y_3 = y_2 + y_4$ (köşegenler birbirini ortalar).
- Ağırlık merkezi: $G\left(\frac{x_1 + x_2 + x_3}{3}, \frac{y_1 + y_2 + y_3}{3}\right)$.
- $G$, kenarortayı köşeden itibaren $2 : 1$ oranında böler.
- Eksik köşe: köşelerin toplamı $3G$'dir.

## Sonraki adım

Alıştırmaya geç (aşağıdaki düğme). Sonraki ders **Doğrunun Eğimi**: iki noktası verilen doğrunun ne kadar dik olduğunu koordinatlarla ölçeceksin; bu derste bulduğun orta nokta ve köşe hesapları orada doğru denklemi yazarken işine yarayacak.
