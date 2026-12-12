---
baslik: Yönlü Açılar ve Esas Ölçü
ders: ayt-matematik
sure: 25 dk
kaynak: MEBİ Konu Özeti b615bb8042
guncelleme: 2026-12-12
---
# Yönlü Açılar ve Esas Ölçü

<div class="giris" dir="rtl" lang="ar">

**الدرس ده عن إيه؟** ده أول درس في المثلثات (trigonometri) في AYT. هنعرف إن الزاوية ممكن يكون ليها اتجاه، ونقيسها بأكتر من وحدة.

- هتعرف الزاوية الموجّهة (yönlü açı): ضلع بداية وضلع نهاية، وإن عكس عقارب الساعة هو الاتجاه الموجب (pozitif yön) ومع عقارب الساعة هو السالب (negatif yön).
- هتحوّل بين الدرجة (derece) والدقيقة (dakika) والثانية (saniye)، وبين الدرجة والراديان (radyan).
- هتلاقي القياس الأساسي (esas ölçü) لأي زاوية كبيرة أو سالبة، يعني ترجّعها لزاوية من 0 لـ 360 درجة.

**ليه مهم؟** كل دروس المثلثات اللي جاية، زي دايرة الوحدة (birim çember)، مبنية على الراديان والقياس الأساسي، والتحويل بينهم بيتسأل في AYT على طول.

خد بالك من الإشارة واتجاه الدوران، وهتلاقي الحسابات سهلة.

</div>

**Bu dersin sonunda:** bir açıyı yönüyle okuyabilecek, derece–dakika–saniye ve derece–radyan dönüşümlerini yapabilecek ve verilen her açının esas ölçüsünü bulabileceksin.

> **AYT'de yeri:** "$\frac{47\pi}{4}$ radyanlık açının esas ölçüsü kaçtır?", "$-1000^\circ$'lik açının esas ölçüsü kaç derecedir?", "$\frac{5\pi}{6}$ kaç derecedir?" gibi kısa sorular gelir. Trigonometrinin bütün sorularında (birim çember, trigonometrik fonksiyonlar, denklemler) bu dönüşümleri yapmak zorundasın.

## Önce hatırla

<details><summary>Deneysel olasılıktan: Bir zar 80 kez atılıyor, 6 sayısı 16 kez geliyor. 6 gelmesinin deneysel olasılığı ile teorik olasılığı nedir?</summary>
Deneysel olasılık $\frac{16}{80} = \frac{1}{5}$, teorik olasılık $\frac{1}{6}$. Atış sayısı artırılırsa deneysel olasılığın $\frac{1}{6}$'ya yaklaşması beklenir.
</details>

<details><summary>Geometriden: Bir çember 6 eş yaya bölünüyor. Bu yaylardan birini gören merkez açı kaç derecedir?</summary>
Bir tam çemberi gören merkez açı $360^\circ$'dir ve merkez açının ölçüsü gördüğü yayın ölçüsüne eşittir: $360^\circ \div 6 = 60^\circ$. Derece de radyan da bu fikre, yani "çemberin ne kadarını görüyor?" sorusuna dayanır.
</details>

## Yönlü açı

Şimdiye kadar açıyı yalnızca "ne kadar açık" diye ölçtün. Trigonometride açıya bir **yön** de verilir: bir kenar başlangıç, diğeri bitiş kenarıdır ve başlangıç kenarından bitiş kenarına hangi yönde döndüğün önemlidir.

**Örnek.** $O$ köşeli bir açıda $OB$ yatay, $OA$ yukarı doğru olsun.

![İki açı yan yana. Solda başlangıç kenarı OB yatay mavi ok, bitiş kenarı OA yeşil ok; kırmızı yay OB'den OA'ya saat yönünün tersine dönüyor, altında pozitif yön yazıyor. Sağda başlangıç kenarı OA mavi, bitiş kenarı OB yeşil; kırmızı yay OA'dan OB'ye saat yönünde dönüyor, altında negatif yön yazıyor.](gorsel/ayt-matematik/09-01-yonlu-aci.svg "İki şekilde kenarlar aynı, yalnızca başlangıç kenarı değişiyor. Mavi kenardan yeşil kenara dönüş yönüne bak.")

- $OB$'den başlayıp saat yönünün **tersine** $OA$'ya dönersen açı **pozitif yönlüdür**. Başlangıç kenarından başlanarak $(\widehat{BOA})$ diye yazılır.
- $OA$'dan başlayıp saat **yönünde** $OB$'ye dönersen açı **negatif yönlüdür**. $(\widehat{AOB})$ diye yazılır.

**Tanım.** Kenarlarından biri **başlangıç kenarı**, diğeri **bitiş kenarı** olarak belirlenmiş açıya **yönlü açı** denir. Saatin dönme yönünün tersi pozitif yön, saatin dönme yönü negatif yöndür. Gösterimde ilk yazılan harf başlangıç kenarındaki noktadır.

Negatif yönde $60^\circ$ dönen açının ölçüsü $-60^\circ$ yazılır.

## Derece, dakika, saniye

**Örnek.** Bir çemberin çevresini 360 eş yaya böl. Bir yayı gören merkez açı **1 derece**dir ($1^\circ$). Daha küçük ölçüler için derece 60'a, dakika da 60'a bölünür:

$$1^\circ = 60', \qquad 1' = 60'', \qquad 1^\circ = 3600''$$

**Örnek 1 (saniyeden dereceye).** $7385''$ kaç derece, kaç dakika, kaç saniyedir?

- $7385 \div 60$: bölüm $123$, kalan $5$. Kalan **saniye** olur: $7385'' = 123'\,5''$.
- $123 \div 60$: bölüm $2$, kalan $3$. Kalan **dakika** olur: $123' = 2^\circ\,3'$.

$$7385'' = 2^\circ\,3'\,5''$$

**Örnek 2 (toplama).** $25^\circ\,40'\,50'' + 14^\circ\,35'\,20''$ işlemini yapalım. Birimleri ayrı ayrı topla: $39^\circ\,75'\,70''$. Şimdi taşı:

- $70'' = 1'\,10''$, dakika $76'$ olur.
- $76' = 1^\circ\,16'$, derece $40^\circ$ olur.

Sonuç $40^\circ\,16'\,10''$.

**Örnek 3 (çıkarma).** $60^\circ - 23^\circ\,47'\,15''$ işleminde önce $60^\circ$'yi bozmak gerekir: $60^\circ = 59^\circ\,59'\,60''$. Sonra birim birim çıkar:

$$59^\circ\,59'\,60'' - 23^\circ\,47'\,15'' = 36^\circ\,12'\,45''$$

**Kural.** Saniyeyi 60'a böldüğünde kalan saniye, bölüm dakikadır; dakikayı 60'a böldüğünde kalan dakika, bölüm derecedir. Toplamada $60$'ı aşan birimden bir üst birime $1$ taşı; çıkarmada yetmeyen birim için üst birimden $1$ bozup $60$ ekle.

## Radyan

**Örnek.** Yarıçapı $r$ olan bir çemberde, uzunluğu tam $r$ olan bir yay al. Bu yayı gören merkez açıya **1 radyan** denir.

![O merkezli çember. OA ve OB yarıçapları mavi, r ile işaretli. A ile B arasındaki kırmızı kalın yay, yay = r diye işaretli. Merkezdeki yeşil açı 1 radyan.](gorsel/ayt-matematik/09-01-radyan.svg "Yayın uzunluğu yarıçapa eşit olduğunda merkez açı 1 radyandır, yaklaşık 57 derece.")

Çemberin çevresi $2\pi r$'dir; yani çevrede $2\pi$ tane "$r$ uzunluğunda yay" sığar. Bu yüzden tam açı $2\pi$ radyandır:

$$360^\circ = 2\pi \text{ radyan}, \qquad 180^\circ = \pi \text{ radyan}$$

**Kural.** Bir açının derece cinsinden ölçüsü $D$, radyan cinsinden ölçüsü $R$ ise

$$\frac{D}{360} = \frac{R}{2\pi} \quad\Rightarrow\quad \frac{D}{180} = \frac{R}{\pi}$$

$1$ radyan $= \frac{180^\circ}{\pi} \approx 57{,}3^\circ$ eder. Radyan yazılırken birim çoğu zaman yazılmaz: $\frac{\pi}{3}$ demek $\frac{\pi}{3}$ radyan demektir.

### Kısa yol

**Dereceden radyana.** Açıyı $\frac{\pi}{180}$ ile çarp ve sadeleştir ($\frac{\pi}{180^\circ} = 1$ olduğu için değer değişmez):

$$120^\circ \cdot \frac{\pi}{180^\circ} = \frac{2\pi}{3}, \qquad 225^\circ \cdot \frac{\pi}{180^\circ} = \frac{5\pi}{4}$$

**Radyandan dereceye.** $\frac{a\pi}{n}$ ifadesinde $\pi$ yerine $180^\circ$ yaz:

$$\frac{5\pi}{6} = \frac{5 \cdot 180^\circ}{6} = 150^\circ, \qquad \frac{7\pi}{4} = \frac{7 \cdot 180^\circ}{4} = 315^\circ$$

| Derece | $30^\circ$ | $45^\circ$ | $60^\circ$ | $90^\circ$ | $180^\circ$ | $270^\circ$ | $360^\circ$ |
|---|---|---|---|---|---|---|---|
| Radyan | $\frac{\pi}{6}$ | $\frac{\pi}{4}$ | $\frac{\pi}{3}$ | $\frac{\pi}{2}$ | $\pi$ | $\frac{3\pi}{2}$ | $2\pi$ |

> **Tuzak:** $\pi = 180^\circ$ yazımı yalnızca **açı ölçüsü** için geçerlidir. $\pi$ sayısı yine $3{,}14\ldots$'tür; "1 radyan" ile "$1^\circ$" aynı şey değildir.

## Esas ölçü

**Örnek.** Başlangıç kenarından saat yönünün tersine bir tam tur ($360^\circ$) döndükten sonra $45^\circ$ daha dön. Toplam $405^\circ$ döndün ama bitiş kenarın, yalnızca $45^\circ$ dönseydin duracağın yerde.

![Yatay mavi başlangıç kenarı, 45 derecelik yeşil bitiş kenarı. Kırmızı sarmal ok başlangıç kenarından bir tam tur dönüp bitiş kenarında bitiyor. Üstte 405° = 360° + 45°, altta esas ölçü: 45° yazıyor.](gorsel/ayt-matematik/09-01-esas-olcu.svg "Tam turlar bitiş kenarını değiştirmez. Sarmal ne kadar dönerse dönsün, ok 45 derecelik kenarda biter.")

**Tanım.** $k \in \mathbb{Z}$ ve $0^\circ \le \alpha < 360^\circ$ olmak üzere ölçüsü $\alpha + k \cdot 360^\circ$ olan açının **esas ölçüsü** $\alpha$'dır. Radyanda: $0 \le \alpha < 2\pi$ olmak üzere ölçüsü $\alpha + k \cdot 2\pi$ olan açının esas ölçüsü $\alpha$'dır.

Kısacası esas ölçü, açının tam turları atılınca kalan, $[0^\circ, 360^\circ)$ aralığındaki ölçüsüdür. Esas ölçüleri aynı olan açıların bitiş kenarları da aynıdır.

### Derecede

**Örnek 1.** $1230^\circ$: içinde 3 tam tur var ($3 \cdot 360^\circ = 1080^\circ$). $1230^\circ - 1080^\circ = 150^\circ$. Esas ölçü $150^\circ$.

**Örnek 2.** $-1000^\circ$: negatif açıya, sonuç $0$ ile $360^\circ$ arasına girene kadar $360^\circ$ ekle. $-1000^\circ + 3 \cdot 360^\circ = -1000^\circ + 1080^\circ = 80^\circ$. Esas ölçü $80^\circ$.

Kontrol: $-1000^\circ + 2 \cdot 360^\circ = -280^\circ$ hâlâ negatif; bir tur daha eklemek gerekir.

### Radyanda

**Örnek 3.** $\frac{47\pi}{4}$: tam tur $2\pi = \frac{8\pi}{4}$. $47 \div 8$: bölüm $5$, kalan $7$. Yani $\frac{47\pi}{4} = 5 \cdot 2\pi + \frac{7\pi}{4}$. Esas ölçü $\frac{7\pi}{4}$.

**Örnek 4.** $-\frac{17\pi}{3}$: tam tur $\frac{6\pi}{3}$. $-\frac{17\pi}{3} + 3 \cdot \frac{6\pi}{3} = \frac{-17\pi + 18\pi}{3} = \frac{\pi}{3}$. Esas ölçü $\frac{\pi}{3}$.

![Akış şeması: açının esas ölçüsü; birim derece ise 360° katlarını at, radyan ise 2π katlarını at. Sonuç negatif mi? Evetse bir tur ekle, +360° ya da +2π. Sonra esas ölçü bulundu.](gorsel/ayt-matematik/09-01-esas-adimlar.svg "Her soruda aynı iki adım: tam turları at, sonuç negatifse bir tur ekle.")

**Kural.** $\frac{a\pi}{b}$ biçimindeki açıda tam tur $\frac{2b\,\pi}{b}$'dir. Payı $2b$'ye böl; pozitif açıda kalan, esas ölçünün payıdır. Negatif açıda, sonuç pozitif olana kadar $2\pi$'nin katlarını ekle.

## Saat ve dönme problemleri

**Örnek.** Bir saatin yelkovanı 25 dakikada kaç derecelik yönlü açı tarar?

Yelkovan 60 dakikada $360^\circ$ döner, yani dakikada $6^\circ$. 25 dakikada $25 \cdot 6^\circ = 150^\circ$ döner. Saat yönünde döndüğü için yönlü açı $-150^\circ$'dir.

**Kural.** Yelkovan dakikada $6^\circ$, akrep saatte $30^\circ$ (dakikada $0{,}5^\circ$) döner. Saat ibreleri her zaman **negatif** yönde döner; soru yönlü açıyı istiyorsa işareti unutma.

## ÖSYM tuzakları

> **Esas ölçüde negatif bırakmak:** $-1000^\circ + 2 \cdot 360^\circ = -280^\circ$ esas ölçü değildir. Esas ölçü $0^\circ$ ile $360^\circ$ arasında olmalı: $-280^\circ + 360^\circ = 80^\circ$.

> **Negatif açıda işareti atmak:** $-470^\circ$'nin esas ölçüsü, $470^\circ$'ninki ($110^\circ$) değildir. $-470^\circ + 720^\circ = 250^\circ$; ikisinin toplamı $360^\circ$ eder.

> **Radyanda $\pi$ katlarını tam tur sanmak:** Tam tur $2\pi$'dir. $\frac{47\pi}{4}$'ten $11\pi$ çıkarıp $\frac{3\pi}{4}$ bulmak yanlıştır; $\pi$ yarım turdur.

> **Dakika–saniyede 100'lük düşünmek:** $1^\circ = 60'$, $1' = 60''$. $2^\circ\,30'$ ifadesi $2{,}3^\circ$ değil, $2{,}5^\circ$'dir.

> **Kalanı yanlış birime yazmak:** Saniyeyi 60'a bölerken kalan **saniye**, dakikayı 60'a bölerken kalan **dakika** olarak kalır.

> **Esas ölçüde $0$'ı unutmak:** $720^\circ$'nin esas ölçüsü $0^\circ$'dir; esas ölçü $0^\circ$ olabilir ama $360^\circ$ olamaz.

## Kendini dene

### Soru 1
$\frac{3\pi}{5}$ radyanlık açı kaç derecedir?

A) $54$
B) $72$
C) $108$
D) $120$
E) $135$

**Cevap:** C
**Çözüm:** $\pi$ yerine $180^\circ$ yaz: $\frac{3 \cdot 180^\circ}{5} = 108^\circ$. $72$, $\frac{2\pi}{5}$'in; $54$ ise $\frac{3\pi}{10}$'un derece karşılığıdır.

### Soru 2
Ölçüsü $-850^\circ$ olan açının esas ölçüsü kaç derecedir?

A) $130$
B) $140$
C) $220$
D) $230$
E) $310$

**Cevap:** D
**Çözüm:** $-850^\circ + 3 \cdot 360^\circ = -850^\circ + 1080^\circ = 230^\circ$; $0^\circ$ ile $360^\circ$ arasında. $130^\circ$, işareti atıp $850^\circ - 720^\circ$ işlemini yapmaktır; $130^\circ + 230^\circ = 360^\circ$ olduğuna dikkat et.

### Soru 3
$3^\circ\,14'\,25''$ kaç saniyedir?

A) $194$
B) $865$
C) $1045$
D) $11\,329$
E) $11\,665$

**Cevap:** E
**Çözüm:** $1^\circ = 3600''$ ve $1' = 60''$: $3 \cdot 3600 + 14 \cdot 60 + 25 = 10\,800 + 840 + 25 = 11\,665$. $1045$, dereceyi yalnızca 60 ile çarpmaktır ($180 + 840 + 25$); $865$ dereceyi unutmak, $194$ toplam dakika sayısıyla ($3 \cdot 60 + 14$) durmak, $11\,329$ ise $3^\circ\,14'$'yü $3{,}14^\circ$ sanmaktır.

## Özet kartı

- Yönlü açı: başlangıç kenarından bitiş kenarına; saat yönünün tersi pozitif, saat yönü negatif.
- $1^\circ = 60'$, $1' = 60''$; bölmede kalan aynı birimde kalır, bölüm bir üst birime geçer.
- 1 radyan: yarıçap uzunluğundaki yayı gören merkez açı; $\frac{D}{180} = \frac{R}{\pi}$.
- Dönüşüm: dereceyi $\frac{\pi}{180}$ ile çarp; radyanda $\pi$ yerine $180^\circ$ yaz.
- Esas ölçü: $0^\circ \le \alpha < 360^\circ$ (ya da $0 \le \alpha < 2\pi$); tam turları at, negatifse bir tur ekle.
- Yelkovan dakikada $6^\circ$, akrep dakikada $0{,}5^\circ$, ikisi de negatif yönde döner.

## Sonraki adım

Alıştırmaya geç (aşağıdaki düğme). Sonraki ders **Birim Çember**: esas ölçüsünü bulduğun açının bitiş kenarını, merkezi orijinde ve yarıçapı 1 olan bir çemberin üzerine yerleştirecek, açıyı çember üzerindeki bir noktayla eşleyeceksin.
