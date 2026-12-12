---
baslik: Analitik Düzlemde İki Nokta Arasındaki Uzaklık
ders: ayt-matematik
sure: 20 dk
kaynak: MEBİ Konu Özeti 5c57afc445
guncelleme: 2026-12-12
---
# Analitik Düzlemde İki Nokta Arasındaki Uzaklık

<div class="giris" dir="rtl" lang="ar">

**الدرس ده عن إيه؟** إزاي تحسب المسافة بين نقطتين في المستوى الإحداثي (analitik düzlem) لو عارف إحداثياتهم.

- هتعرف إن لو الإحداثي السيني (apsis) أو الصادي (ordinat) متساوي، المسافة بتبقى فرق بسيط بالقيمة المطلقة.
- هتتعلم قانون المسافة (iki nokta arasındaki uzaklık) اللي جاي من فيثاغورس (Pisagor)، ومسافة أي نقطة عن نقطة الأصل (orijin).
- هتستخدم القانون تلاقي نقطة مجهولة، ونقطة على بُعد متساوي من نقطتين، وتعرف نوع المثلث من أطوال أضلاعه.

**ليه مهم؟** قانون المسافة هو أول أداة في الهندسة التحليلية، وبيدخل في أسئلة المستقيم والدايرة اللي جاية في AYT.

القانون واحد بس، والمهم تتدرب عليه كويس. يلا بينا.

</div>

**Bu dersin sonunda:** koordinatları verilen iki nokta arasındaki uzaklığı hesaplayabilecek, uzaklık bilgisinden bilinmeyen koordinatı bulabilecek ve köşeleri verilen bir üçgenin kenar uzunluklarını yorumlayabileceksin.

> **AYT'de yeri:** "$A(-2, 3)$ ile $B(4, -5)$ arası kaç birimdir?" gibi doğrudan sorular, "$|AB| = 5$ ise $a$ kaçtır?" gibi bilinmeyen bulma soruları ve "x ekseni üzerinde $A$ ile $B$'ye eşit uzaklıkta olan nokta" kalıbı gelir. Uzaklık formülü sonraki konularda (doğru, çember, alan) sürekli kullanılır.

## Önce hatırla

<details><summary>Analitik düzlemden: $A(-3, 5)$ noktası hangi bölgededir? x eksenine ve y eksenine uzaklığı kaç birimdir?</summary>
Apsis negatif, ordinat pozitif: II. bölge. x eksenine uzaklık ordinatın mutlak değeridir, $|5| = 5$; y eksenine uzaklık apsisin mutlak değeridir, $|-3| = 3$.
</details>

<details><summary>Analitik düzlemden: $P(a - 2,\ 4 - a)$ noktası IV. bölgede ise $a$ hangi aralıktadır?</summary>
IV. bölgede $x > 0$ ve $y < 0$: $a - 2 > 0$ ise $a > 2$; $4 - a < 0$ ise $a > 4$. İkisi birlikte: $a > 4$.
</details>

## Aynı doğru üzerindeki iki nokta

**Örnek.** $A(2, 1)$ ile $B(2, 6)$ noktalarının apsisleri eşit. İkisi de $x = 2$ dikey doğrusu üzerinde; aralarındaki uzaklık yalnızca ordinatların farkıdır: $|6 - 1| = 5$ birim.

$C(-3, 4)$ ile $D(5, 4)$ noktalarının ordinatları eşit. İkisi de $y = 4$ yatay doğrusu üzerinde: $|CD| = |5 - (-3)| = 8$ birim.

**Kural.**

- Apsisleri eşit $A(a, b)$ ve $B(a, c)$ için $|AB| = |c - b|$.
- Ordinatları eşit $A(a, c)$ ve $B(b, c)$ için $|AB| = |a - b|$.

Uzaklık hiçbir zaman negatif olmaz; bu yüzden fark **mutlak değer** içinde yazılır. Negatif koordinatta işaret hatası yapmamak için "büyük eksi küçük" düşün: $5 - (-3) = 8$.

## Genel formül: Pisagor'dan gelir

**Örnek.** $A(1, 2)$ ile $B(7, 10)$ arasındaki uzaklığı bulalım. İki nokta aynı yatay ya da dikey doğruda değil.

$A$'dan sağa, $B$'den aşağı çizgi çek; iki çizgi $C(7, 2)$ noktasında dik açıyla kesişir. Böylece $ABC$ dik üçgeni oluşur.

![Koordinat düzleminde A(1, 2) ile B(7, 10) arasında mavi doğru parçası. A'dan sağa C(7, 2)'ye sarı kesikli yatay kenar, üzerinde 7 − 1 = 6 yazıyor. C'den B'ye sarı kesikli dikey kenar, yanında 10 − 2 = 8 yazıyor. C'de dik açı işareti. Hipotenüs üzerinde |AB| = 10.](gorsel/ayt-matematik/22-02-pisagor.svg "Yatay kenar apsis farkı, dikey kenar ordinat farkıdır. Aranan uzaklık hipotenüstür.")

- Yatay dik kenar: $|AC| = 7 - 1 = 6$
- Dikey dik kenar: $|CB| = 10 - 2 = 8$
- Pisagor: $|AB|^2 = 6^2 + 8^2 = 100$, yani $|AB| = 10$.

**Kural.** $A(x_1, y_1)$ ve $B(x_2, y_2)$ noktaları arasındaki uzaklık:

$$|AB| = \sqrt{(x_2 - x_1)^2 + (y_2 - y_1)^2}$$

Farklar karesi alındığı için çıkarma sırası önemli değildir: $(x_2 - x_1)^2 = (x_1 - x_2)^2$. Önceki bölümdeki özel durumlar da bu formülden çıkar; örneğin apsisler eşitse $\sqrt{0 + (c - b)^2} = |c - b|$ olur.

![Karar şeması: A ve B noktaları verilir. Apsisler eşit mi? Evetse dikey doğru, uzaklık ordinat farkının mutlak değeri. Hayırsa ordinatlar eşit mi? Evetse yatay doğru, uzaklık apsis farkının mutlak değeri. Hayırsa dik üçgen kur, Pisagor formülü.](gorsel/ayt-matematik/22-02-adimlar.svg "Önce noktaların aynı yatay ya da dikey doğruda olup olmadığına bak; değilse formülü kullan.")

**Örnek 2.** $A(-2, 3)$ ve $B(6, -12)$:

$$|AB| = \sqrt{(6 - (-2))^2 + (-12 - 3)^2} = \sqrt{8^2 + (-15)^2} = \sqrt{64 + 225} = \sqrt{289} = 17$$

**Orijine uzaklık.** $O(0, 0)$ ile $P(x, y)$ arasında formül kısalır: $|OP| = \sqrt{x^2 + y^2}$. Örneğin $P(-6, 8)$ için $|OP| = \sqrt{36 + 64} = 10$.

> **Tuzak:** Kökü dağıtmak. $\sqrt{6^2 + 8^2} \ne 6 + 8$. Önce kareler toplanır, sonra kök alınır: $\sqrt{100} = 10$.

## Uzaklığı verilen noktada bilinmeyen

**Örnek.** $A(a, 1)$ ve $B(3, 5)$ için $|AB| = 5$ ise $a$ kaçtır?

Kökten kurtulmak için iki tarafın karesini al:

$$(3 - a)^2 + (5 - 1)^2 = 25 \quad\Rightarrow\quad (3 - a)^2 = 9 \quad\Rightarrow\quad 3 - a = 3 \ \text{ya da}\ 3 - a = -3$$

$a = 0$ ya da $a = 6$. İki cevap da doğrudur: $B$'den $5$ birim uzaklıkta ve $y = 1$ doğrusu üzerinde iki nokta vardır, $(0, 1)$ ve $(6, 1)$. Soruda "$a$ pozitif" gibi bir koşul varsa yalnızca uygun olanı seçilir.

**Kural.** Uzaklık verilen sorularda iki tarafın karesini al. Karesi alınmış ifade $(\ldots)^2 = k$ biçimine gelince **iki işareti de** düşün.

## İki noktaya eşit uzaklıktaki nokta

**Örnek.** x ekseni üzerinde, $A(1, 3)$ ve $B(5, 1)$ noktalarına eşit uzaklıkta olan $P$ noktasını bulalım.

x ekseni üzerindeki nokta $P(x, 0)$ biçimindedir. $|PA| = |PB|$ ise kareleri de eşittir:

$$(x - 1)^2 + (0 - 3)^2 = (x - 5)^2 + (0 - 1)^2$$

$$x^2 - 2x + 1 + 9 = x^2 - 10x + 25 + 1 \quad\Rightarrow\quad 8x = 16 \quad\Rightarrow\quad x = 2$$

$P(2, 0)$. Kontrol: $|PA| = \sqrt{1 + 9} = \sqrt{10}$, $|PB| = \sqrt{9 + 1} = \sqrt{10}$.

![Koordinat düzleminde A(1, 3) ve B(5, 1) mavi noktalar, x ekseni üzerinde kırmızı P(2, 0) noktası. P'den A'ya ve B'ye yeşil doğru parçaları, ikisinin yanında √10 yazıyor.](gorsel/ayt-matematik/22-02-esit-uzaklik.svg "P noktası x ekseni üzerinde; A'ya ve B'ye olan uzaklıkları eşit, ikisi de √10.")

**Kural.** "Eşit uzaklıkta" sorularında karekök almadan **kareleri eşitle**. $x^2$ (ya da $y^2$) terimleri iki tarafta da bulunduğu için sadeleşir ve birinci dereceden bir denklem kalır. y ekseni üzerindeki nokta için $P(0, y)$ yazılır.

## Kenar uzunluklarından üçgeni tanımak

**Örnek.** Köşeleri $A(-2, 1)$, $B(1, 3)$, $C(5, -3)$ olan üçgenin kenarlarını bulalım.

| Kenar | Hesap | Karesi |
|---|---|---|
| $\lvert AB \rvert$ | $\sqrt{3^2 + 2^2} = \sqrt{13}$ | $13$ |
| $\lvert BC \rvert$ | $\sqrt{4^2 + (-6)^2} = 2\sqrt{13}$ | $52$ |
| $\lvert AC \rvert$ | $\sqrt{7^2 + (-4)^2} = \sqrt{65}$ | $65$ |

$13 + 52 = 65$, yani $|AB|^2 + |BC|^2 = |AC|^2$. Pisagor bağıntısı sağlandığı için üçgen **$B$ köşesinde dik**tir. Alanı dik kenarların çarpımının yarısıdır: $\frac{\sqrt{13} \cdot 2\sqrt{13}}{2} = 13$ birimkare.

**Kural.** Köşeleri verilen üçgende üç kenarı formülle bul:

- İki kenar eşitse ikizkenar, üçü eşitse eşkenardır.
- En uzun kenarın karesi öbür iki kenarın kareleri toplamına eşitse üçgen diktir; dik açı en uzun kenarın **karşısındaki** köşededir.

Karşılaştırmayı kökler yerine **kareler** üzerinden yapmak hesabı kolaylaştırır.

## ÖSYM tuzakları

> **Farkı toplamla karıştırmak:** Formülde koordinatların **farkı** kullanılır. $A(-1, 2)$, $B(5, -6)$ için $(5 - (-1))^2 + (-6 - 2)^2 = 36 + 64$; koordinatları toplayan yanlış sonuç bulur.

> **Kökü dağıtmak:** $\sqrt{a^2 + b^2} \ne a + b$. Dik kenarları toplamak, ızgarada "sokaklardan" yürünen yolu verir, kuş uçuşu uzaklığı değil.

> **Kök almayı unutmak:** $(x_2 - x_1)^2 + (y_2 - y_1)^2$ uzaklığın **karesidir**. $25$ bulduysan uzaklık $5$'tir.

> **İkinci çözümü kaybetmek:** $(3 - a)^2 = 9$ denkleminin iki kökü vardır. Seçeneklerde çoğu zaman ikisi de bulunur; soru kökündeki koşula ($a < 0$ gibi) bak.

> **Dik köşeyi yanlış yere koymak:** Dik açı, en uzun kenarın karşısındaki köşededir; en uzun kenarın uç noktalarında değil.

## Kendini dene

### Soru 1
Aşağıdaki noktalardan hangisi orijine **en uzak**tır?

A) $(4, -3)$
B) $(-5, 2)$
C) $(1, -5)$
D) $(0, -5)$
E) $(-3, -3)$

**Cevap:** B
**Çözüm:** Uzaklıkların karelerini karşılaştır: $16 + 9 = 25$, $25 + 4 = 29$, $1 + 25 = 26$, $0 + 25 = 25$, $9 + 9 = 18$. En büyüğü $29$, yani $(-5, 2)$, uzaklığı $\sqrt{29}$. $(1, -5)$'in kare toplamı $26$ olduğundan biraz daha yakındır.

### Soru 2
$A(3, a)$ ve $B(3, -2)$ noktaları arasındaki uzaklık $7$ birimdir. $a$ pozitif olduğuna göre $a$ kaçtır?

A) $-9$
B) $1$
C) $5$
D) $7$
E) $9$

**Cevap:** C
**Çözüm:** Apsisler eşit, uzaklık ordinat farkıdır: $|a - (-2)| = |a + 2| = 7$. $a + 2 = 7$ ise $a = 5$; $a + 2 = -7$ ise $a = -9$. Pozitif olan $5$'tir. $9$, $-2$'yi $+2$ alıp $a - 2 = 7$ yazmanın sonucudur.

### Soru 3
Köşeleri $A(1, 1)$, $B(5, 1)$ ve $C(3, 6)$ olan $ABC$ üçgeni için aşağıdakilerden hangisi doğrudur?

A) Eşkenar üçgendir.
B) $|AC| = |BC|$ olan ikizkenar üçgendir.
C) $A$ köşesinde dik olan dik üçgendir.
D) Kenarlarının hepsi farklı uzunluktadır.
E) En uzun kenarı $[AB]$'dir.

**Cevap:** B
**Çözüm:** $|AB| = |5 - 1| = 4$, $|AC| = \sqrt{2^2 + 5^2} = \sqrt{29}$, $|BC| = \sqrt{(-2)^2 + 5^2} = \sqrt{29}$. İki kenar eşit, üçüncüsü farklı: ikizkenar. $16 + 29 \ne 29$ olduğundan dik değildir; en uzun kenarlar $\sqrt{29} > 5$ uzunluğundaki $[AC]$ ve $[BC]$'dir.

## Özet kartı

- Apsisler eşitse $|AB| = |y_2 - y_1|$, ordinatlar eşitse $|AB| = |x_2 - x_1|$.
- Genel formül: $|AB| = \sqrt{(x_2 - x_1)^2 + (y_2 - y_1)^2}$; Pisagor bağıntısından gelir.
- Orijine uzaklık: $\sqrt{x^2 + y^2}$.
- Uzaklık verilmişse karesini al; $(\ldots)^2 = k$ denkleminde iki işareti de düşün.
- Eşit uzaklıkta nokta: kareleri eşitle, ikinci dereceden terimler sadeleşir.
- Üçgen türü: kenar karelerini karşılaştır; en uzunun karesi öbür ikisinin toplamıysa dik üçgen.

## Sonraki adım

Alıştırmaya geç (aşağıdaki düğme). Sonraki ders **Bir Doğru Parçasının Orta Noktası ve Üçgenin Ağırlık Merkezinin Koordinatları**: iki noktanın tam ortasını, bir doğru parçasını belli oranda bölen noktayı ve üçgenin ağırlık merkezini koordinatlarla bulacaksın.
