---
baslik: Birim Çember
ders: ayt-matematik
sure: 20 dk
kaynak: MEBİ Konu Özeti 752ef9ee33
guncelleme: 2026-12-12
---
# Birim Çember

<div class="giris" dir="rtl" lang="ar">

**الدرس ده عن إيه؟** عن الدايرة الواحدية (birim çember): دايرة مركزها نقطة الأصل (orijin) ونص قطرها ١ بالظبط، وهي الأساس اللي هيتبني عليه كل حساب المثلثات (trigonometri) الجاي.

- هتعرف إن أي نقطة على الدايرة دي بتحقق إن مربع الإحداثي الأفقي زائد مربع الإحداثي الرأسي يساوي ١، وإزاي تلاقي إحداثي ناقص من غير ما تنسى الإشارة.
- هتتعلم تحدد النقطة جوه الدايرة ولا عليها ولا براها، وفي أنهي ربع (bölge) هي.
- هتعرف ضلع النهاية (bitiş kenarı) بتاع أي زاوية بيقطع الدايرة فين، باستخدام القياس الأساسي (esas ölçü) اللي اتعلمته في الدرس اللي فات.

**ليه مهم؟** الدرس اللي بعده بيعرّف الجيب (sinüs) وجيب التمام (kosinüs) على الدايرة دي نفسها، فلو فهمتها كويس، باقي الوحدة هيمشي بسهولة.

درس قصير، ركّز في الرسومات وجرّب الأسئلة بنفسك.

</div>

**Bu dersin sonunda:** bir noktanın birim çemberin üzerinde, içinde ya da dışında olduğuna karar verebilecek, birim çember üzerindeki bir noktanın eksik koordinatını bölgesine göre doğru işaretle bulabilecek ve bir açının bitiş kenarının birim çemberi hangi noktada kestiğini söyleyebileceksin.

> **AYT'de yeri:** Birim çember tek başına az soru getirir ama trigonometri sorularının hepsi onun üzerine kuruludur. Bu dersten doğrudan gelen kalıplar: "$P\left(a, \frac{1}{4}\right)$ noktası birim çember üzerinde ve II. bölgede olduğuna göre $a$ kaçtır?", "Hangi nokta birim çemberin içindedir?", "Ölçüsü $-450^\circ$ olan açının bitiş kenarı birim çemberi hangi noktada keser?".

## Önce hatırla

<details><summary>Yönlü açılardan: Ölçüsü $-150^\circ$ olan açının esas ölçüsü kaç derecedir?</summary>
Esas ölçü $0^\circ$ ile $360^\circ$ arasında olmalı; $360^\circ$ ekle: $-150^\circ + 360^\circ = 210^\circ$. Negatif yönde $150^\circ$ dönmek, pozitif yönde $210^\circ$ dönmekle aynı yerde biter.
</details>

<details><summary>Açı ölçü birimlerinden: $\frac{7\pi}{4}$ radyan kaç derecedir?</summary>
$\pi$ yerine $180^\circ$ yaz: $\frac{7 \cdot 180^\circ}{4} = 315^\circ$.
</details>

## Birim çember nedir?

**Tanım.** Analitik düzlemde merkezi orijinde, yarıçapı **1 birim** olan çembere **birim çember** denir.

Birim çember eksenleri dört noktada keser: $A(1, 0)$, $B(0, 1)$, $C(-1, 0)$ ve $D(0, -1)$.

![Koordinat düzleminde merkezi O olan birim çember. Çember x eksenini A(1, 0) ve C(−1, 0), y eksenini B(0, 1) ve D(0, −1) noktalarında kesiyor. Çember üzerinde birinci bölgede kırmızı P(x, y) noktası; O'dan P'ye uzunluğu 1 olan kırmızı doğru parçası, P'den x eksenine inen kesikli dikme ve dikme ayağı H. OH kenarı x, PH kenarı y ile işaretli.](gorsel/ayt-matematik/10-01-birim-cember.svg "POH bir dik üçgendir: dik kenarlar x ve y, hipotenüs yarıçap, yani 1.")

## Birim çemberin denklemi: $x^2 + y^2 = 1$

**Örnek.** Şekildeki $P(x, y)$ noktası birim çember üzerinde olsun. $P$'den x eksenine dikme in; ayağı $H$ olsun.

$POH$ dik üçgeninde dik kenarlar $|OH| = x$ ve $|PH| = y$, hipotenüs $|OP| = 1$ (yarıçap). Pisagor bağıntısı:

$$x^2 + y^2 = 1^2 = 1$$

Nokta başka bir bölgede olsa da kenar uzunlukları $|x|$ ve $|y|$ olur; kareleri alınınca işaret kaybolur, sonuç değişmez.

**Kural.** Birim çember üzerindeki her $P(x, y)$ noktası

$$x^2 + y^2 = 1$$

eşitliğini sağlar. Tersine, bu eşitliği sağlayan her nokta birim çember üzerindedir. Bu yüzden $-1 \le x \le 1$ ve $-1 \le y \le 1$ olur.

### Eksik koordinatı bulmak

**Örnek.** $P\left(-\frac{3}{5}, a\right)$ noktası birim çember üzerinde ve II. bölgededir. $a$ kaçtır?

$$\left(-\frac{3}{5}\right)^2 + a^2 = 1 \quad\Rightarrow\quad \frac{9}{25} + a^2 = 1 \quad\Rightarrow\quad a^2 = \frac{16}{25} \quad\Rightarrow\quad a = \mp\frac{4}{5}$$

Denklem iki değer verir: çember üzerinde apsisi $-\frac{3}{5}$ olan **iki** nokta vardır, biri x ekseninin üstünde, biri altında. II. bölgede ordinat pozitiftir, bu yüzden $a = \frac{4}{5}$.

Bölge verilmeseydi iki cevap da geçerli olurdu; o zaman soru "$a$'nın alabileceği değerlerin çarpımı" gibi iki değeri birden kullanır: $\frac{4}{5} \cdot \left(-\frac{4}{5}\right) = -\frac{16}{25}$.

**Örnek 2.** $P(k, k)$ noktası birim çember üzerinde ve III. bölgededir. $k$ kaçtır?

$$k^2 + k^2 = 1 \quad\Rightarrow\quad k^2 = \frac{1}{2} \quad\Rightarrow\quad k = \mp\frac{1}{\sqrt{2}} = \mp\frac{\sqrt{2}}{2}$$

III. bölgede iki koordinat da negatiftir: $k = -\frac{\sqrt{2}}{2}$.

**Kural.** Eksik koordinatı bulurken:

1. Noktayı $x^2 + y^2 = 1$ denklemine yaz, bilinmeyenin karesini bul.
2. Karekök al ve **iki işareti** de yaz ($\mp$).
3. Bölge bilgisiyle işareti seç; bölge yoksa iki değeri de tut.

## Bölgeler ve eksen üstündeki noktalar

![Birim çember ve eksenler dört bölgeye ayrılmış. I. bölgede x > 0, y > 0; II. bölgede x < 0, y > 0; III. bölgede x < 0, y < 0; IV. bölgede x > 0, y < 0 yazıyor. Eksen üstündeki noktalar: 0° için (1, 0), 90° için (0, 1), 180° için (−1, 0), 270° için (0, −1). Sağ üstte saat yönünün tersine dönen bir ok, pozitif yön olarak işaretli.](gorsel/ayt-matematik/10-01-bolgeler.svg "Bölgeler x ekseninin pozitif yönünden başlayıp saat yönünün tersine numaralanır. Bir koordinatın işaretini bölgeden oku.")

| Bölge | Açının esas ölçüsü | $x$ | $y$ |
|---|---|---|---|
| I. bölge | $0^\circ < \alpha < 90^\circ$ | $+$ | $+$ |
| II. bölge | $90^\circ < \alpha < 180^\circ$ | $-$ | $+$ |
| III. bölge | $180^\circ < \alpha < 270^\circ$ | $-$ | $-$ |
| IV. bölge | $270^\circ < \alpha < 360^\circ$ | $+$ | $-$ |

## Açının bitiş kenarı birim çemberi nerede keser?

Önceki derste açıyı, başlangıç kenarı x ekseninin pozitif yönü olacak biçimde yerleştirdin. Böyle bir açının **bitiş kenarı** (köşesi orijin olan ışın) birim çemberi **tek bir noktada** keser. Bu nokta yalnızca açının bitiş kenarına bağlıdır; bu yüzden esas ölçüleri aynı olan açılar aynı noktayı verir.

**Örnek.** Aşağıdaki açıların bitiş kenarları birim çemberi hangi noktalarda keser?

- $810^\circ = 2 \cdot 360^\circ + 90^\circ$; esas ölçü $90^\circ$: nokta $B(0, 1)$.
- $-90^\circ$: negatif yönde çeyrek tur; esas ölçü $-90^\circ + 360^\circ = 270^\circ$: nokta $D(0, -1)$.
- $900^\circ = 2 \cdot 360^\circ + 180^\circ$; esas ölçü $180^\circ$: nokta $C(-1, 0)$.
- $3\pi$ radyan $= 2\pi + \pi$; esas ölçü $\pi$, yani $180^\circ$: yine $C(-1, 0)$.
- $1000^\circ = 2 \cdot 360^\circ + 280^\circ$; esas ölçü $280^\circ$: nokta IV. bölgede, $x > 0$, $y < 0$.

**Kural.** Açının birim çemberde hangi noktaya ya da bölgeye düştüğünü bulmak için önce **esas ölçüsünü** bul, sonra yukarıdaki tabloya bak. Esas ölçü $0^\circ$, $90^\circ$, $180^\circ$ ya da $270^\circ$ ise nokta bir eksen üzerindedir ve hiçbir bölgeye ait değildir.

## Simetrik noktalar da çember üzerindedir

**Örnek.** $P\left(\frac{8}{17}, \frac{15}{17}\right)$ birim çember üzerindedir: $\frac{64}{289} + \frac{225}{289} = 1$. Koordinatların işaretini değiştirmek ya da yerlerini değiştirmek $x^2 + y^2$ toplamını değiştirmez.

| Simetri | Nokta | Bölge |
|---|---|---|
| x eksenine göre | $\left(\frac{8}{17}, -\frac{15}{17}\right)$ | IV |
| y eksenine göre | $\left(-\frac{8}{17}, \frac{15}{17}\right)$ | II |
| Orijine göre | $\left(-\frac{8}{17}, -\frac{15}{17}\right)$ | III |
| $y = x$ doğrusuna göre | $\left(\frac{15}{17}, \frac{8}{17}\right)$ | I |

**Kural.** $P(a, b)$ birim çember üzerindeyse $(\mp a, \mp b)$ ve $(\mp b, \mp a)$ biçimindeki bütün noktalar da birim çember üzerindedir. Bir koordinatı $1$ ve $-1$ dışında bir sayıyla çarpmak ise ($3b$ gibi) $x^2 + y^2$ toplamını değiştirir; o koordinat $0$ değilse nokta çemberden çıkar.

## Nokta çemberin içinde mi, dışında mı?

$x^2 + y^2$, $P(x, y)$ noktasının orijine uzaklığının karesidir: $|OP| = \sqrt{x^2 + y^2}$. Uzaklık $1$'den küçükse nokta içeride, büyükse dışarıdadır.

![Karar şeması: P(x, y) noktası için x² + y² değerini hesapla. Toplam 1 ise çemberin üzerinde, 1'den küçükse çemberin içinde, 1'den büyükse çemberin dışında.](gorsel/ayt-matematik/10-01-konum.svg "Tek bir hesap yeter: koordinatların karelerini topla ve 1 ile karşılaştır.")

**Örnek.**

| Nokta | $x^2 + y^2$ | Konum |
|---|---|---|
| $(0{,}6;\ 0{,}7)$ | $0{,}36 + 0{,}49 = 0{,}85$ | içinde |
| $\left(\frac{\sqrt{2}}{2}, \frac{\sqrt{2}}{2}\right)$ | $\frac{1}{2} + \frac{1}{2} = 1$ | üzerinde |
| $\left(1, \frac{1}{2}\right)$ | $1 + \frac{1}{4} = \frac{5}{4}$ | dışında |

Üçüncü noktada $x = 1$ olduğu hâlde nokta çember üzerinde değildir: $x = 1$ iken çember üzerindeki tek nokta $(1, 0)$'dır.

## ÖSYM tuzakları

> **Tek kök almak:** $a^2 = \frac{16}{25}$ ise $a = \frac{4}{5}$ **ya da** $a = -\frac{4}{5}$. Bölge bilgisi yoksa iki değer de geçerlidir; "değerler çarpımı" soruları tam bunu ölçer.

> **Kesrin karesini yanlış almak:** $\left(\frac{1}{\sqrt{2}}\right)^2 = \frac{1}{2}$, $\left(-\frac{3}{5}\right)^2 = +\frac{9}{25}$. Negatif koordinatın karesi pozitiftir.

> **Bölgede işareti karıştırmak:** II. bölgede apsis negatif, ordinat pozitiftir; IV. bölgede tersi. Tabloyu ezberleme, şekli düşün: "sol taraf $x < 0$, alt taraf $y < 0$".

> **Negatif açıda yönü kaybetmek:** $-90^\circ$ saat yönünde çeyrek turdur ve $D(0, -1)$'de biter, $B(0, 1)$'de değil. Önce esas ölçüyü bul: $-90^\circ + 360^\circ = 270^\circ$.

> **"Eksendeki nokta bir bölgededir" sanmak:** $(0, -1)$ ne III. ne IV. bölgededir; eksen üstündeki noktalar hiçbir bölgeye ait değildir.

## Kendini dene

### Soru 1
Aşağıdaki noktalardan hangisi birim çember üzerindedir?

A) $\left(\frac{1}{3}, \frac{2}{3}\right)$
B) $\left(\frac{1}{2}, \frac{\sqrt{2}}{2}\right)$
C) $\left(\frac{\sqrt{5}}{3}, \frac{2}{3}\right)$
D) $\left(\frac{3}{4}, \frac{1}{2}\right)$
E) $\left(\frac{\sqrt{3}}{3}, \frac{2}{3}\right)$

**Cevap:** C
**Çözüm:** $\frac{5}{9} + \frac{4}{9} = 1$. Ötekiler: A'da $\frac{1}{9} + \frac{4}{9} = \frac{5}{9}$, B'de $\frac{1}{4} + \frac{1}{2} = \frac{3}{4}$, D'de $\frac{9}{16} + \frac{4}{16} = \frac{13}{16}$, E'de $\frac{1}{3} + \frac{4}{9} = \frac{7}{9}$; dördü de çemberin içindedir.

### Soru 2
$P\left(a, -\frac{12}{13}\right)$ noktası birim çember üzerinde ve III. bölgededir.

Buna göre $a$ kaçtır?

A) $-\frac{12}{13}$
B) $-\frac{5}{13}$
C) $\frac{1}{13}$
D) $\frac{5}{13}$
E) $\frac{12}{13}$

**Cevap:** B
**Çözüm:** $a^2 = 1 - \frac{144}{169} = \frac{25}{169}$, $a = \mp\frac{5}{13}$. III. bölgede apsis negatiftir: $a = -\frac{5}{13}$. $\frac{5}{13}$ IV. bölgedeki noktanın apsisidir; $\frac{1}{13}$, karesini almadan $1 - \frac{12}{13}$ yapmaktan gelir.

### Soru 3
Ölçüsü $-1000^\circ$ olan açının bitiş kenarı birim çemberi $P$ noktasında kesmektedir.

Buna göre $P$ noktası nerededir?

A) I. bölgede
B) II. bölgede
C) III. bölgede
D) IV. bölgede
E) x ekseni üzerinde

**Cevap:** A
**Çözüm:** $-1000^\circ + 3 \cdot 360^\circ = 80^\circ$; esas ölçü $80^\circ$, yani $0^\circ$ ile $90^\circ$ arasında: I. bölge. $1000^\circ$'nin esas ölçüsü ($280^\circ$) IV. bölgededir; negatif işareti görmezden gelen D'yi seçer.

## Özet kartı

- Birim çember: merkezi orijin, yarıçapı $1$; eksenleri $(\mp 1, 0)$ ve $(0, \mp 1)$'de keser.
- Üzerindeki her nokta $x^2 + y^2 = 1$ sağlar; $-1 \le x, y \le 1$.
- Eksik koordinat: karekökte $\mp$ yaz, işareti bölgeden seç.
- Bölgeler: I $(+, +)$, II $(-, +)$, III $(-, -)$, IV $(+, -)$; eksendeki nokta bölgeye ait değil.
- Açının noktası esas ölçüsüne bağlıdır: $90^\circ \to (0, 1)$, $180^\circ \to (-1, 0)$, $270^\circ \to (0, -1)$.
- $x^2 + y^2 < 1$ içinde, $= 1$ üzerinde, $> 1$ dışında.

## Sonraki adım

Alıştırmaya geç (aşağıdaki düğme). Sonraki ders **Sinüs ve Kosinüs Fonksiyonları**: bir açının bitiş kenarının birim çemberi kestiği noktanın apsisine o açının kosinüsü, ordinatına sinüsü diyeceğiz. Bugün bulduğun her nokta, aslında bir açının kosinüs ve sinüs değerleridir.
