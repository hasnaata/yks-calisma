---
baslik: Analitik Düzlem
ders: ayt-matematik
sure: 20 dk
kaynak: MEBİ Konu Özeti bc7e4357b9
guncelleme: 2026-12-12
---
# Analitik Düzlem

<div class="giris" dir="rtl" lang="ar">

**الدرس ده عن إيه؟** عن المستوى الإحداثي (analitik düzlem): محورين (eksen) متعامدين بيقسموا المستوى، وكل نقطة ليها عنوان من رقمين.

- هتعرف تقرا إحداثيات النقطة: الإحداثي السيني (apsis) والإحداثي الصادي (ordinat)، وليه الترتيب مهم.
- هتعرف النقطة في أنهي ربع (bölge) من الأربعة من إشارات إحداثياتها، والنقطة اللي على محور بتبقى شكلها إزاي.
- هتحسب بعد (uzaklık) النقطة عن محور x وعن محور y بالقيمة المطلقة (mutlak değer).

**ليه مهم؟** ده أول درس في وحدة الخط المستقيم، وكل أسئلة الخط المستقيم (doğru) والدايرة (çember) بتتكتب بلغته.

الدرس قصير وسهل، ركّز في الإشارات وهتلاقيه بيمشي بسرعة.

</div>

**Bu dersin sonunda:** bir noktanın koordinatlarını okuyup yazabilecek, işaretlerinden hangi bölgede ya da hangi eksen üzerinde olduğunu bulabilecek ve eksenlere uzaklığını hesaplayabileceksin.

> **AYT'de yeri:** Bu konu genellikle tek başına değil, başka bir sorunun ilk adımı olarak gelir: "$A(a, b)$ II. bölgede ise $B(a \cdot b,\ b - a)$ hangi bölgededir?", "$A(2m - 6,\ m + 1)$ y ekseni üzerinde ise $m$ kaçtır?", "Noktanın x eksenine uzaklığı kaçtır?" gibi. Doğru ve çember sorularının hepsi bu dilde yazılır.

## Önce hatırla

<details><summary>İki fonksiyonun grafiği arasındaki alandan: $y = x^2$ ile $y = 2x$ arasında kalan sınırlı bölgenin alanı kaçtır?</summary>
Kesişimler $x^2 = 2x$ ise $x = 0$ ve $x = 2$. $[0, 2]$'de doğru üstte: $\int_0^2 (2x - x^2)\,dx = 4 - \frac{8}{3} = \frac{4}{3}$ birimkare. Grafikleri çizerken kullandığın koordinat düzlemini bu derste ayrıntılı tanıyacaksın.
</details>

<details><summary>TYT'deki mutlak değerden: $|-5|$ kaçtır ve sayı doğrusunda ne anlama gelir?</summary>
$|-5| = 5$. Mutlak değer, bir sayının sayı doğrusunda $0$'a olan uzaklığıdır; uzaklık negatif olmaz. Bu derste bir noktanın eksenlere uzaklığını bu fikirle bulacaksın.
</details>

## Dik koordinat sistemi

İki sayı doğrusu al: biri yatay, biri dikey. İkisini **$0$ noktalarında** dik kesiştir. Elde edilen sisteme **dik koordinat sistemi**, bu sistemin bulunduğu düzleme **analitik düzlem** denir.

- Yatay eksen: **x ekseni** ya da **apsis ekseni**. Sağa doğru sayılar büyür.
- Dikey eksen: **y ekseni** ya da **ordinat ekseni**. Yukarı doğru sayılar büyür.
- İki eksenin kesim noktası: **başlangıç noktası** ya da **orijin**, $O(0, 0)$.

**Örnek.** Şekildeki $A$ noktasını bulmak için x ekseninde $3$'ten dikey, y ekseninde $2$'den yatay bir doğru çizilir. Bu iki doğru, yani $x = 3$ ve $y = 2$ doğruları, $A$'da kesişir: $A(3, 2)$.

![Koordinat düzleminde A(3, 2) ve B(2, 3) noktaları. A'dan x eksenine 3'te, y eksenine 2'de inen mavi kesikli çizgiler; B'den x eksenine 2'de, y eksenine 3'te inen yeşil kesikli çizgiler. Orijin O(0, 0) işaretli. Yatay eksen x ekseni (apsis), dikey eksen y ekseni (ordinat).](gorsel/ayt-matematik/22-01-koordinat.svg "A(3, 2) ile B(2, 3) aynı sayılarla yazılır ama farklı noktalardır. Önce apsis, sonra ordinat.")

**Kural.** $A(a, b)$ noktasında:

- $a$, noktanın **apsisidir** (x koordinatı); $b$, noktanın **ordinatıdır** (y koordinatı).
- $(a, b)$ bir **sıralı ikilidir**: önce apsis, sonra ordinat yazılır. $a \ne b$ ise $(a, b)$ ile $(b, a)$ farklı noktalardır.
- $A$ noktası, $x = a$ ve $y = b$ doğrularının kesim noktasıdır.

## Eksenler üzerindeki noktalar

x ekseni üzerinde gidersen hiç yukarı ya da aşağı çıkmazsın; ordinat hep $0$'dır. y ekseninde de apsis hep $0$'dır.

| Nokta nerede? | Koordinatları | Örnek |
|---|---|---|
| x ekseni üzerinde | $(x, 0)$ | $(-5, 0)$, $(7, 0)$ |
| y ekseni üzerinde | $(0, y)$ | $(0, 4)$, $(0, -2)$ |
| Orijinde | $(0, 0)$ | iki eksenin ortak noktası |

**Örnek.** $A(2m - 6,\ m + 1)$ noktası y ekseni üzerindedir. $A$ noktasını bulalım.

y ekseni üzerindeki noktanın **apsisi** $0$'dır: $2m - 6 = 0$, $m = 3$. Ordinat $m + 1 = 4$. Buradan $A(0, 4)$.

**Kural.** "x ekseni üzerinde" diyorsa ordinatı, "y ekseni üzerinde" diyorsa apsisi $0$'a eşitle. Hangisini eşitleyeceğini karıştırmamak için şunu düşün: x ekseni üzerinde x serbesttir, sıfır olan diğeridir.

## Dört bölge

Eksenler analitik düzlemi **dört bölgeye** ayırır. Bölgeler, sağ üstten başlayıp saat yönünün tersine I, II, III, IV diye numaralanır.

![Koordinat düzlemi dört renkli bölgeye ayrılmış. Sağ üst mavi I. bölge, x > 0, y > 0. Sol üst yeşil II. bölge, x < 0, y > 0. Sol alt sarı III. bölge, x < 0, y < 0. Sağ alt kırmızı IV. bölge, x > 0, y < 0.](gorsel/ayt-matematik/22-01-bolgeler.svg "Bölgeyi apsisin ve ordinatın işareti belirler. Numaralar sağ üstten başlar, saat yönünün tersine ilerler.")

| Bölge | Apsis | Ordinat | Örnek nokta |
|---|---|---|---|
| I. bölge | $x > 0$ | $y > 0$ | $(2, 5)$ |
| II. bölge | $x < 0$ | $y > 0$ | $(-2, 5)$ |
| III. bölge | $x < 0$ | $y < 0$ | $(-2, -5)$ |
| IV. bölge | $x > 0$ | $y < 0$ | $(2, -5)$ |

Eksenler üzerindeki noktalar (koordinatlarından biri $0$ olan noktalar) **hiçbir bölgeye ait değildir**. Örneğin $(0, 3)$ ne I. ne II. bölgededir; y ekseni üzerindedir.

**Örnek.** $A(a, b)$ noktası II. bölgede olduğuna göre $B(a \cdot b,\ b - a)$ noktasının hangi bölgede olduğunu bulalım.

II. bölgede $a < 0$ ve $b > 0$.

- $a \cdot b$: negatif çarpı pozitif, **negatif**.
- $b - a$: pozitif sayıdan negatif sayı çıkarmak, pozitife pozitif eklemektir ($b - a = b + |a|$), **pozitif**.

$B$'nin apsisi negatif, ordinatı pozitif: $B$, **II. bölgededir**.

**Kural.** Bölge sorularında harflerin yerine işaretlerini yaz, her koordinatın işaretini ayrı bul, sonra tabloya bak. Takıldığında harflere uygun birer sayı ver ($a = -1$, $b = 2$ gibi) ve kontrol et.

**Örnek 2 (aralık).** $K(m - 3,\ 2m + 4)$ noktası III. bölgede ise $m$ hangi aralıktadır? Apsis negatif: $m < 3$. Ordinat negatif: $2m + 4 < 0$, $m < -2$. İkisi birlikte: $m < -2$.

## Bir noktanın eksenlere uzaklığı

**Örnek.** $A(-4, 3)$ noktasının eksenlere uzaklıklarını bulalım.

![Koordinat düzleminde A(−4, 3) noktası. A'dan x eksenine inen kırmızı dikey parça, uzunluğu |3| = 3. A'dan y eksenine giden mavi yatay parça, uzunluğu |−4| = 4.](gorsel/ayt-matematik/22-01-uzaklik.svg "x eksenine uzaklık dikey parçadır ve ordinatı kullanır. y eksenine uzaklık yatay parçadır ve apsisi kullanır.")

- $A$'dan x eksenine dikey inersin; bu parçanın uzunluğu, noktanın ne kadar yukarıda olduğudur: $|3| = 3$.
- $A$'dan y eksenine yatay gidersin; bu parçanın uzunluğu, noktanın ne kadar solda olduğudur: $|-4| = 4$.

**Kural.** $A(a, b)$ noktasının

- **x eksenine** uzaklığı $|b|$ (ordinatın mutlak değeri),
- **y eksenine** uzaklığı $|a|$ (apsisin mutlak değeri)dir.

Uzaklık negatif olamaz; mutlak değer bunun için vardır. $a < 0$ ise $|a| = -a$ yazılır.

**Örnek 2.** $A(m + 1,\ 5)$ noktası II. bölgededir ve y eksenine uzaklığı $4$ birimdir. II. bölgede apsis negatif olduğundan $m + 1 = -4$, $m = -5$. ($m + 1 = 4$ alırsan nokta I. bölgeye düşer.)

## Koordinatlarla alan

Bir kenarı eksenlere paralel olan şekillerde uzunlukları koordinatlardan okuyabilirsin. Ordinatları aynı iki nokta yatay bir doğru üzerindedir ve aralarındaki uzaklık apsislerin farkıdır.

**Örnek.** Köşeleri $A(-1, -2)$, $B(4, -2)$ ve $C(2, 2)$ olan üçgenin alanını bulalım.

![Koordinat düzleminde ABC üçgeni: A(−1, −2), B(4, −2), C(2, 2). AB kenarı yatay. C'den AB'ye inen kırmızı kesikli yükseklik H(2, −2) noktasına iniyor, h = 4.](gorsel/ayt-matematik/22-01-ucgen.svg "AB yatay olduğu için taban apsis farkından, yükseklik ordinat farkından okunur.")

- $A$ ve $B$'nin ordinatı aynı ($-2$), yani $AB$ yataydır: $|AB| = 4 - (-1) = 5$.
- $C$'den $AB$'ye inen dikme dikeydir ve $H(2, -2)$'ye iner: $h = 2 - (-2) = 4$.
- Alan $= \frac{5 \cdot 4}{2} = 10$ birimkare.

Benzer biçimde $P(a, b)$ noktasından eksenlere inilen dikmeler, eksenlerle birlikte kenarları $|a|$ ve $|b|$ olan bir dikdörtgen oluşturur; alanı $|a| \cdot |b|$'dir.

## ÖSYM tuzakları

> **Uzaklıkta koordinatı karıştırmak:** x eksenine uzaklık **ordinattır** ($|b|$), apsis değil. "x" sözcüğünü görünce apsisi almak en sık yapılan hatadır.

> **Mutlak değeri unutmak:** $A(-8, 1)$'in y eksenine uzaklığı $-8$ değil $8$'dir. Uzaklık seçeneklerinde negatif sayı görürsen çeldiricidir.

> **Eksen üzerindeki noktayı bir bölgeye koymak:** $(0, -3)$ III. ya da IV. bölgede değildir, y eksenindedir. "Bölgede" demek için iki koordinat da sıfırdan farklı olmalı.

> **Sıralı ikilide yer değiştirmek:** $(2, -5)$ IV. bölgede, $(-5, 2)$ II. bölgededir. Önce apsis yazılır.

> **İşaret sorusunda çıkarmayı yanlış yorumlamak:** $a < 0 < b$ ise $b - a > 0$ ama $a - b < 0$'dır. Emin değilsen sayı ver.

## Kendini dene

### Soru 1
Analitik düzlemde $B(4, -7)$ noktasının x eksenine uzaklığı kaç birimdir?

A) $-7$
B) $-4$
C) $4$
D) $7$
E) $11$

**Cevap:** D
**Çözüm:** x eksenine uzaklık ordinatın mutlak değeridir: $|-7| = 7$. $4$, y eksenine uzaklıktır; negatif seçenekler mutlak değeri unutmaktır, $11$ iki uzaklığın toplamıdır.

### Soru 2
Ordinatı $0$ olan ve y eksenine uzaklığı $5$ birim olan noktalar aşağıdakilerden hangisinde verilmiştir?

A) $(0, 5)$ ve $(0, -5)$
B) $(5, 0)$ ve $(-5, 0)$
C) $(5, 5)$ ve $(-5, -5)$
D) Yalnız $(5, 0)$
E) Yalnız $(0, 5)$

**Cevap:** B
**Çözüm:** Ordinatı $0$ olan noktalar x ekseni üzerindedir: $(a, 0)$. y eksenine uzaklık $|a| = 5$ ise $a = 5$ ya da $a = -5$. A'daki noktalar y ekseni üzerindedir; D, $a = -5$ çözümünü kaybeder.

### Soru 3
$K(m - 3,\ m + 2)$ noktası II. bölgede olduğuna göre $m$'nin alabileceği kaç farklı tam sayı değeri vardır?

A) $3$
B) $4$
C) $5$
D) $6$
E) $7$

**Cevap:** B
**Çözüm:** II. bölgede apsis negatif: $m - 3 < 0$, $m < 3$. Ordinat pozitif: $m + 2 > 0$, $m > -2$. Tam sayılar $-1, 0, 1, 2$: $4$ değer. Uç değerleri ($-2$ ve $3$) katan $6$ bulur; bu değerlerde nokta eksen üzerindedir.

## Özet kartı

- Analitik düzlem: $0$'da dik kesişen x (apsis) ve y (ordinat) eksenleri; kesim noktası orijin $O(0, 0)$.
- $A(a, b)$: önce apsis $a$, sonra ordinat $b$; $x = a$ ile $y = b$ doğrularının kesim noktası.
- x ekseni üzerinde $(x, 0)$, y ekseni üzerinde $(0, y)$; eksendeki nokta hiçbir bölgede değildir.
- Bölgeler: I $(+, +)$, II $(-, +)$, III $(-, -)$, IV $(+, -)$.
- $A(a, b)$'nin x eksenine uzaklığı $|b|$, y eksenine uzaklığı $|a|$.
- Eksenlere paralel kenarlarda uzunluk = aynı olmayan koordinatların farkı.

## Sonraki adım

Alıştırmaya geç (aşağıdaki düğme). Sonraki ders **Analitik Düzlemde İki Nokta Arasındaki Uzaklık**: bu derste yalnızca yatay ya da dikey uzaklıkları buldun; iki nokta herhangi bir yerde olduğunda Pisagor bağıntısıyla uzaklığı hesaplamayı öğreneceksin.
