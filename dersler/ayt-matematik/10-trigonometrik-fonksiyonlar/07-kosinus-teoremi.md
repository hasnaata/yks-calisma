---
baslik: Kosinüs Teoremi
ders: ayt-matematik
sure: 25 dk
kaynak: MEBİ Konu Özeti 2e2982fab5
guncelleme: 2026-12-12
---
# Kosinüs Teoremi

<div class="giris" dir="rtl" lang="ar">

**الدرس ده عن إيه؟** عن نظرية جيب التمام (kosinüs teoremi): علاقة بتربط أضلاع أي مثلث، مش بس المثلث القائم، بجيب تمام (kosinüs) زاوية من زواياه.

- هتحسب الضلع التالت لو عندك ضلعين والزاوية اللي بينهم.
- هتلاقي أي زاوية لو عندك الأضلاع التلاتة.
- هتعرف من الأضلاع بس هل أكبر زاوية حادة (dar açı) ولا قائمة (dik açı) ولا منفرجة (geniş açı).

**ليه مهم؟** في AYT بتيجي أسئلة كتير على المثلثات ومتوازي الأضلاع (paralelkenar) والمسافات، والنظرية دي هي المفتاح لما فيثاغورس (Pisagor) ما ينفعش.

خد الأمثلة واحد واحد، والقانون هيبقى سهل عليك.

</div>

**Bu dersin sonunda:** iki kenarı ve aradaki açısı bilinen üçgende üçüncü kenarı, üç kenarı bilinen üçgende herhangi bir açının kosinüsünü bulabilecek ve en büyük açının dar, dik ya da geniş olduğuna karar verebileceksin.

> **AYT'de yeri:** "İki kenarı ve aradaki açısı verilen üçgenin üçüncü kenarı kaçtır?", "Kenarları verilen üçgenin en büyük açısı kaç derecedir?", paralelkenarda köşegen, dörtgende ortak köşegen ve iki aracın arasındaki uzaklık gibi sorular doğrudan bu teoremle çözülür. Sinüs teoremiyle birlikte üçgen sorularının ana aracıdır.

## Önce hatırla

<details><summary>Dar açı cinsinden yazmadan: $\cos 120^\circ$ kaçtır?</summary>
$120^\circ = 180^\circ - 60^\circ$ ve $\cos(180^\circ - \theta) = -\cos\theta$ olduğu için $\cos 120^\circ = -\cos 60^\circ = -\frac{1}{2}$. Açı II. bölgede, kosinüs orada negatiftir.
</details>

<details><summary>Aynı kuralla: $\cos 135^\circ$ ve $\cos 150^\circ$ kaçtır?</summary>
$\cos 135^\circ = -\cos 45^\circ = -\frac{\sqrt{2}}{2}$ ve $\cos 150^\circ = -\cos 30^\circ = -\frac{\sqrt{3}}{2}$. Bu derste geniş açılı üçgenlerde bu değerleri kullanacaksın.
</details>

## Gösterim ve teorem

Pisagor teoremi yalnızca dik üçgende çalışır. Dik açı yoksa üçüncü kenarı bulmak için açının kosinüsü de hesaba girer.

Üçgende her kenar, **karşısındaki köşenin küçük harfiyle** adlandırılır: $A$ köşesinin karşısındaki kenar $a = |BC|$, $B$'nin karşısındaki $b = |AC|$, $C$'nin karşısındaki $c = |AB|$.

![ABC üçgeni. Altta A'dan C'ye b kenarı, sol tarafta A'dan B'ye c kenarı, sağda B'den C'ye a kenarı. A köşesindeki açı mavi yayla işaretli.](gorsel/ayt-matematik/10-07-teorem.svg "Her kenar, karşısındaki köşenin adını alır: a kenarı A açısının tam karşısındadır.")

**Kural (kosinüs teoremi).** Her $ABC$ üçgeninde

$$a^2 = b^2 + c^2 - 2bc\cos A$$
$$b^2 = a^2 + c^2 - 2ac\cos B$$
$$c^2 = a^2 + b^2 - 2ab\cos C$$

Üç satır aynı kalıptır: **bir kenarın karesi = öbür iki kenarın kareleri toplamı − 2 · o iki kenar · aradaki açının kosinüsü**. Soldaki kenar ile sağdaki açı her zaman **karşılıklıdır**.

### Neden doğru? (ispat)

$B$ köşesinden $[AC]$'ye $BH$ dikmesini indir. $|BH| = h$ ve $|AH| = x$ olsun; o zaman $|HC| = b - x$ olur.

![ABC üçgeninde B'den AC'ye kırmızı kesikli BH dikmesi, uzunluğu h. Soldaki ABH dik üçgeni sarı, sağdaki HBC dik üçgeni yeşil. Altta AH = x ve HC = b − x ölçüleri.](gorsel/ayt-matematik/10-07-ispat.svg "Sarı ve yeşil iki dik üçgen h kenarını paylaşır. Pisagor'u ikisine de yazıp h'yi yok edeceğiz.")

1. Sarı $ABH$ dik üçgeninde: $c^2 = x^2 + h^2$, yani $h^2 = c^2 - x^2$.
2. Yeşil $BHC$ dik üçgeninde: $a^2 = (b - x)^2 + h^2$, yani $h^2 = a^2 - (b - x)^2$.
3. İki $h^2$ eşit: $a^2 - (b - x)^2 = c^2 - x^2$. Açınca $a^2 - b^2 + 2bx - x^2 = c^2 - x^2$, buradan $a^2 = b^2 + c^2 - 2bx$.
4. $ABH$'de $\cos A = \dfrac{x}{c}$, yani $x = c\cos A$. Yerine yaz: $a^2 = b^2 + c^2 - 2bc\cos A$.

**Pisagor özel durumdur.** $A = 90^\circ$ ise $\cos 90^\circ = 0$, son terim kaybolur: $a^2 = b^2 + c^2$.

## İki kenar ve aradaki açı: üçüncü kenar

**Örnek 1.** $ABC$ üçgeninde $|AB| = 8$, $|AC| = 5$ ve $m(\widehat{A}) = 60^\circ$ ise $|BC|$ kaçtır?

1. Aranan $a = |BC|$, karşısındaki açı $A$. Verilen kenarlar $b = 5$, $c = 8$; açı bu ikisinin **arasında**.
2. $a^2 = 5^2 + 8^2 - 2 \cdot 5 \cdot 8 \cdot \cos 60^\circ = 25 + 64 - 80 \cdot \frac{1}{2} = 89 - 40 = 49$.
3. $a = 7$.

**Örnek 2 (geniş açı).** $|AB| = 10$, $|AC| = 6$ ve $m(\widehat{A}) = 120^\circ$ ise $|BC|$ kaçtır?

$\cos 120^\circ = -\frac{1}{2}$ olduğu için eksi ile eksi çarpılır ve terim **artıya** döner:

$$a^2 = 36 + 100 - 2 \cdot 6 \cdot 10 \cdot \left(-\tfrac{1}{2}\right) = 136 + 60 = 196 \quad\Rightarrow\quad a = 14$$

> **Tuzak:** Geniş açıda $-2bc\cos A$ terimi pozitif olur. $\cos 120^\circ$'yi $+\frac{1}{2}$ alan $a^2 = 136 - 60 = 76$ bulur; bu, $60^\circ$'lik açının cevabıdır.

## Üç kenar: açıyı bulmak

Teoremde $\cos A$'yı yalnız bırakırsan:

$$\cos A = \frac{b^2 + c^2 - a^2}{2bc}$$

**Örnek 3.** Kenarları $5$, $7$ ve $8$ olan üçgende $7$ birimlik kenarın karşısındaki açı kaç derecedir?

1. Açının karşısındaki kenar $a = 7$; öbür iki kenar $5$ ve $8$.
2. $\cos A = \dfrac{25 + 64 - 49}{2 \cdot 5 \cdot 8} = \dfrac{40}{80} = \dfrac{1}{2}$.
3. $\cos A = \frac{1}{2}$ ve $0^\circ < A < 180^\circ$ olduğundan $A = 60^\circ$.

Pay hesaplanırken **çıkarılan kare, açının karşısındaki kenarın** karesidir. Öbür iki kenar hem payda toplanır hem paydada çarpılır.

## Açı dar mı, dik mi, geniş mi?

**Örnek 4.** İki kenarı $5$ ve $4$ olan üçgende aradaki açı $60^\circ$, $90^\circ$ ve $120^\circ$ olunca karşı kenar ne olur?

- $60^\circ$: $a^2 = 25 + 16 - 40 \cdot \frac{1}{2} = 21$
- $90^\circ$: $a^2 = 25 + 16 - 0 = 41$
- $120^\circ$: $a^2 = 25 + 16 + 20 = 61$

![Aynı iki kenarla (AB = 5, AC = 4) çizilmiş üç üçgen. A = 60° iken karşı kenar √21 (yeşil), A = 90° iken √41 (mavi), A = 120° iken √61 (kırmızı).](gorsel/ayt-matematik/10-07-aci-turu.svg "Açı büyüdükçe karşısındaki kenar uzar. Dik açıda tam Pisagor değeri 41 çıkar; dar açıda altında, geniş açıda üstünde kalır.")

**Kural.** $\cos A$'nın işareti, $b^2 + c^2 - a^2$ farkının işaretiyle aynıdır (payda $2bc$ hep pozitif). Bu yüzden:

| Karşılaştırma | $\cos A$ | $A$ açısı |
|---|---|---|
| $a^2 < b^2 + c^2$ | pozitif | dar ($A < 90^\circ$) |
| $a^2 = b^2 + c^2$ | $0$ | dik ($A = 90^\circ$) |
| $a^2 > b^2 + c^2$ | negatif | geniş ($A > 90^\circ$) |

Üçgenin türünü bulmak için yalnızca **en uzun kenarı** dene: en büyük açı en uzun kenarın karşısındadır. Kenarları $6$, $7$, $9$ olan üçgende $81 < 36 + 49 = 85$, en büyük açı dar; yani üçgen dar açılıdır.

### Kısa yol: kalıplar

Teoremdeki $2bc\cos A$ terimi açıya göre şu biçimleri alır. Soruda $a^2$ bu biçimlerden biriyle verilirse açıyı hemen okursun:

| Verilen ilişki | $\cos A$ | $A$ |
|---|---|---|
| $a^2 = b^2 + c^2 - bc$ | $\frac{1}{2}$ | $60^\circ$ |
| $a^2 = b^2 + c^2 + bc$ | $-\frac{1}{2}$ | $120^\circ$ |
| $a^2 = b^2 + c^2 - \sqrt{2}\,bc$ | $\frac{\sqrt{2}}{2}$ | $45^\circ$ |
| $a^2 = b^2 + c^2 + \sqrt{2}\,bc$ | $-\frac{\sqrt{2}}{2}$ | $135^\circ$ |

## Uygulama: paralelkenarın köşegenleri

**Örnek 5.** $ABCD$ paralelkenarında $|AB| = 10$, $|AD| = 6$ ve $m(\widehat{A}) = 60^\circ$'dir. Köşegenlerin uzunlukları kaçtır?

![ABCD paralelkenarı: AB = 10, AD = 6, A açısı 60°, B açısı 120°. Kırmızı kesikli BD köşegeni 2√19, mavi kesikli AC köşegeni 14.](gorsel/ayt-matematik/10-07-paralelkenar.svg "Kısa köşegen dar açının, uzun köşegen geniş açının karşısındadır.")

1. $ABD$ üçgeninde $[BD]$, $A$ açısının karşısında: $|BD|^2 = 100 + 36 - 2 \cdot 10 \cdot 6 \cdot \frac{1}{2} = 76$, $|BD| = 2\sqrt{19}$.
2. Paralelkenarda ardışık açılar bütünlerdir: $m(\widehat{B}) = 180^\circ - 60^\circ = 120^\circ$. $|BC| = |AD| = 6$.
3. $ABC$ üçgeninde $[AC]$, $B$ açısının karşısında: $|AC|^2 = 100 + 36 + 60 = 196$, $|AC| = 14$.

**Kural.** Dörtgen ya da çokgen sorusunda kosinüs teoremini uygulamak için bir köşegen çizip **iki kenarı ve aradaki açısı bilinen** bir üçgen ara. Bir köşegen iki üçgende ortak kenarsa önce birinden bulunur, sonra öbüründe kullanılır.

## ÖSYM tuzakları

> **Yanlış açıyı kullanmak:** $a^2$ yazılıyorsa açı $A$ olmalıdır; yani karşıdaki açı. Kenarların **arasında olmayan** bir açı verilmişse önce üçgenin iç açılarından (toplam $180^\circ$) aradaki açıyı bul.

> **Geniş açıda işareti kaçırmak:** $\cos 120^\circ = -\frac{1}{2}$ olduğu için $-2bc\cos A$ terimi **eklenir**. Seçeneklerde hep dar açının cevabı da bulunur.

> **2 katsayısını unutmak:** Terim $2bc\cos A$'dır. $60^\circ$ için $bc$, $120^\circ$ için $+bc$ olur; $\frac{1}{2}bc$ değil.

> **Açıyı bulurken yanlış kareyi çıkarmak:** $\cos A = \dfrac{b^2 + c^2 - a^2}{2bc}$; çıkarılan kare, açının **karşısındaki** kenarındır.

> **En büyük açıyı yanlış yerde aramak:** Üçgenin türü sorulursa en uzun kenarın karesini öbür ikisinin kareleri toplamıyla karşılaştır.

## Kendini dene

### Soru 1
$ABC$ üçgeninde $|AB| = x$, $|AC| = 8$, $|BC| = 7$ ve $m(\widehat{A}) = 60^\circ$'dir.

Buna göre $x$'in alabileceği değerlerin toplamı kaçtır?

A) $5$
B) $8$
C) $11$
D) $13$
E) $15$

**Cevap:** B
**Çözüm:** $7$ birimlik kenar $A$ açısının karşısında: $49 = x^2 + 64 - 2 \cdot 8 \cdot x \cdot \frac{1}{2}$, yani $x^2 - 8x + 15 = 0$, $(x - 3)(x - 5) = 0$. İki değer de üçgen oluşturur ($3, 7, 8$ ve $5, 7, 8$); toplam $3 + 5 = 8$. Yalnızca $5$'i bulan ikinci kökü unutur; $15$ köklerin çarpımıdır.

### Soru 2
Kenar uzunlukları aşağıda verilen üçgenlerden hangisi **geniş açılıdır**?

A) $3,\ 4,\ 5$
B) $4,\ 5,\ 6$
C) $5,\ 7,\ 9$
D) $6,\ 8,\ 10$
E) $7,\ 8,\ 9$

**Cevap:** C
**Çözüm:** En uzun kenarın karesini öbür iki karenin toplamıyla karşılaştır. C'de $81 > 25 + 49 = 74$, en büyük açı geniştir. A ve D'de eşitlik var ($25 = 9 + 16$, $100 = 36 + 64$), dik üçgen; B'de $36 < 41$, E'de $81 < 113$, dar açılı.

### Soru 3
Kenarları $2$, $3$ ve $4$ birim olan üçgenin en büyük açısının kosinüsü kaçtır?

A) $-\frac{1}{2}$
B) $-\frac{1}{4}$
C) $\frac{1}{4}$
D) $\frac{11}{16}$
E) $\frac{7}{8}$

**Cevap:** B
**Çözüm:** En büyük açı en uzun kenarın ($4$) karşısındadır: $\cos\theta = \dfrac{4 + 9 - 16}{2 \cdot 2 \cdot 3} = -\dfrac{3}{12} = -\dfrac{1}{4}$. Negatif çıkması açının geniş olduğunu gösterir. $\frac{11}{16}$, $3$'ün; $\frac{7}{8}$, $2$'nin karşısındaki açının kosinüsüdür; $\frac{1}{4}$ işaret hatasıdır.

## Özet kartı

- Kenar, karşısındaki köşenin küçük harfiyle adlandırılır: $a = |BC|$, $b = |AC|$, $c = |AB|$.
- $a^2 = b^2 + c^2 - 2bc\cos A$; soldaki kenar ile sağdaki açı karşılıklıdır.
- Üç kenar verilirse: $\cos A = \dfrac{b^2 + c^2 - a^2}{2bc}$.
- $a^2 < b^2 + c^2$ ise $A$ dar, $=$ ise dik, $>$ ise geniş; türü bulmak için en uzun kenarı dene.
- $a^2 = b^2 + c^2 \mp bc$ ise $A = 60^\circ$ ya da $120^\circ$.
- Dörtgende köşegen çiz, iki kenarı ve aradaki açısı bilinen üçgeni bul.

## Sonraki adım

Alıştırmaya geç (aşağıdaki düğme). Sonraki ders **Sinüs Teoremi**: bir kenar ile karşısındaki açı biliniyorsa öbür kenarları sinüslerle bulacaksın. İki teoremden hangisinin kullanılacağına verilen bilgilere bakarak karar vermeyi de orada göreceksin.
