---
baslik: İvme Kavramı
ders: tyt-fizik
sure: 25 dk
kaynak: MEBİ Konu Özeti fb1f1065d3
guncelleme: 2026-12-13
---
# İvme Kavramı

<div class="giris" dir="rtl" lang="ar">

**الدرس ده عن إيه؟** عن التسارع (ivme): يعني السرعة (hız) بتتغير قد إيه في كل ثانية، ولما العربية تسرّع أو تفرمل بيحصل إيه.

- هتعرف إمتى الجسم بيسرّع وإمتى بيبطّأ، من اتجاه السرعة واتجاه التسارع مع بعض.
- هتتعلم الحركة المتسارعة بانتظام (düzgün hızlanan hareket) والمتباطئة بانتظام (düzgün yavaşlayan hareket)، وقاعدة المسافات x و3x و5x.
- هتقرا ميل (eğim) ومساحة (alan) رسم السرعة مع الزمن ورسم التسارع مع الزمن.

**ليه مهم؟** أسئلة الرسومات البيانية للحركة في TYT كلها بتعتمد على الفكرة دي، والفخ المشهور هو الخلط بين السرعة الكبيرة والتسارع الكبير.

الدرس ٢٥ دقيقة، ارسم كل رسمة بإيدك وإنت بتقرا وهتثبت معاك.

</div>

**Bu dersin sonunda:** bir hareketin ivmesini hız değişiminden hesaplayabilecek, hız ile ivmenin yönlerine bakarak cismin hızlandığını mı yavaşladığını mı söyleyebilecek ve hız–zaman, ivme–zaman grafiklerinden eğim ve alan okuyabileceksin.

> **TYT'de yeri:** İvme, TYT Fizik'te neredeyse her yıl bir grafik sorusuyla gelir: hız–zaman grafiğinden ivme okumak, ivme–zaman grafiğinden hız değişimini bulmak ya da "ivmesi büyük olanın hızı da büyüktür" gibi yargıları değerlendirmek. Hesap hafiftir; asıl iş kavramı doğru yorumlamaktır.

## Önce hatırla

<details><summary>Geçen dersten: Düzgün doğrusal harekette konum–zaman grafiğinin eğimi ve hız–zaman grafiğinin altındaki alan neyi verir?</summary>
Konum–zaman grafiğinin <b>eğimi hızı</b>, hız–zaman grafiğinin altındaki <b>alan yer değiştirmeyi</b> verir. Bugün bu listeye bir basamak daha ekleyeceksin: hız–zaman grafiğinin eğimi ivmeyi verir.
</details>

<details><summary>Geçen dersten: 54 km/h süratle giden bir aracın sürati kaç m/s'dir?</summary>
km/h'den m/s'ye geçerken 3,6'ya bölünür: $\frac{54}{3{,}6} = 15$ m/s. İvme sorularında da hızı hep m/s cinsinden kullanacaksın.
</details>

## İvme nedir?

Trafik ışığında duran bir araba yeşil yanınca harekete geçiyor. Göstergeye her saniye bakıyorsun: hız 0, 4, 8, 12, 16, 20 m/s. Her saniyede hız **4 m/s** artıyor. İşte bu "her saniyedeki hız değişimi" ivmedir.

**İvme ($\vec{a}$):** birim zamandaki hız değişimi.

$$\vec{a} = \frac{\Delta\vec{v}}{\Delta t} = \frac{\vec{v}_{son} - \vec{v}_{ilk}}{t_{son} - t_{ilk}}$$

($\vec{a}$: ivme, m/s²; $\Delta\vec{v}$: hız değişimi, m/s; $\Delta t$: geçen süre, s)

Arabanın ivmesi: $a = \frac{20 - 0}{5 - 0} = 4$ m/s². "4 m/s²" şöyle okunur: hız **her saniye 4 m/s** değişiyor.

- İvme **vektöreldir**; yönü, hız değişiminin yönüdür.
- Hızı artan ya da azalan cisim **ivmeli** hareket yapar.
- İvme sıfırdan farklı ve **sabitse**, hız her saniye ivmenin büyüklüğü kadar düzgün artar ya da azalır.
- Sabit hızla giden cismin ivmesi **sıfırdır**. Tersinden: ivmesi sıfır olan cisim ya **duruyordur** ya da **sabit hızla** gidiyordur.

| İvme neye bağlıdır? | İvme neye bağlı değildir? |
|---|---|
| Hızın ne kadar değiştiğine ($\Delta v$) | Hızın o anki büyüklüğüne |
| Bu değişimin ne kadar sürede olduğuna ($\Delta t$) | Cismin ne kadar yol aldığına |

> **Tuzak:** Otoyolda 30 m/s ile sabit giden otobüsün ivmesi **sıfırdır**; trafik ışığından 2 m/s'ye yeni çıkan bisikletin ivmesi ise sıfır değildir. Hızı büyük olanın ivmesi büyük olmak zorunda değildir.

## Hız ile ivme: karıştırılan iki kavram

| | Hız | İvme |
|---|---|---|
| Tanım | Birim zamandaki yer değiştirme | Birim zamandaki hız değişimi |
| Bağıntı | $\vec{v} = \frac{\Delta\vec{x}}{\Delta t}$ | $\vec{a} = \frac{\Delta\vec{v}}{\Delta t}$ |
| SI birimi | m/s | m/s² |
| Sıfırsa | Cisim durur | Hız değişmez (durur ya da sabit hızla gider) |
| Söylediği | Cisim ne kadar hızlı, hangi yöne gidiyor | Hız ne kadar hızlı değişiyor |

**Hız sıfırken ivme sıfır olmayabilir.** Yukarı atılan bir top en tepede bir an durur; o anda hızı sıfırdır ama hızı değişmeye devam ettiği için ivmesi sıfır değildir.

## Hızlanma mı, yavaşlama mı?

İvmenin işareti tek başına hızlanmayı ya da yavaşlamayı söylemez. Bakman gereken şey **hız ile ivmenin yönlerinin aynı olup olmadığıdır**.

| Hızın yönü | İvmenin yönü | Hareket |
|---|---|---|
| +x | +x | +x yönünde hızlanır |
| +x | −x | +x yönünde yavaşlar |
| −x | −x | −x yönünde hızlanır |
| −x | +x | −x yönünde yavaşlar |

**Kural:** Hız ile ivme **aynı yönlüyse** cisim hızlanır, **zıt yönlüyse** yavaşlar.

![Dört küçük hız-zaman grafiği. Üstte +x yönünde hızlanan (pozitif bölgede yükselen doğru, a büyüktür 0) ve −x yönünde hızlanan (negatif bölgede alçalan doğru, a küçüktür 0). Altta +x yönünde yavaşlayan (pozitif bölgede alçalan doğru, a küçüktür 0) ve −x yönünde yavaşlayan (negatif bölgede yükselip sıfıra yaklaşan doğru, a büyüktür 0).](gorsel/tyt-fizik/03-02-dort-durum.svg "Mavi doğrular zaman ekseninden uzaklaşıyor: hızın büyüklüğü artıyor. Kırmızı doğrular eksene yaklaşıyor: hızın büyüklüğü azalıyor. İvmenin işareti doğrunun eğiminin işaretidir.")

> **Tuzak:** "İvme negatifse cisim yavaşlar" yanlıştır. −x yönünde giden ve ivmesi −x yönünde olan araç **hızlanır**. Önce hızın yönüne, sonra ivmenin yönüne bak.

## Düzgün hızlanan doğrusal hareket

**Örnek 1.** Durgun bir araba düz bir yolda sabit ivmeyle hızlanıyor ve 5 s sonra hızı 20 m/s oluyor.

1. İvme: $a = \frac{20 - 0}{5} = 4$ m/s². Hız ile aynı yönlü.
2. Hız–zaman grafiği orijinden çıkan eğik bir doğrudur. Grafikte 2 s'den 4 s'ye hız 8'den 16'ya çıkıyor: eğim $= \frac{8}{2} = 4$ m/s², yani ivme.
3. İvme–zaman grafiği 4 m/s²'de yatay bir doğrudur. Altındaki alan: $4 \cdot 5 = 20$ m/s, yani 5 s'deki hız değişimi.

![Solda hız-zaman grafiği: orijinden 5. saniyede 20 m/s'ye çıkan doğru, üzerinde 2 s ve 8 m/s kenarlı eğim üçgeni. Sağda ivme-zaman grafiği: 4 m/s² seviyesinde yatay doğru, altı yeşil taralı, alan 20 m/s.](gorsel/tyt-fizik/03-02-hiz-ivme.svg "Solda eğim ivmeyi verir: 8 m/s bölü 2 s = 4 m/s². Sağda alan hız değişimini verir: 4 · 5 = 20 m/s. İki grafik aynı hareketi anlatıyor.")

Hızın zamanla **düzgün arttığı** harekete **düzgün hızlanan doğrusal hareket** denir. Bu harekette:

- İvme sabittir ve hız ile aynı yönlüdür.
- Hız–zaman grafiği eğik bir doğrudur; eğimi her noktada aynıdır ve **ivmeyi** verir.
- İvme–zaman grafiği yatay bir doğrudur; altındaki alan **hız değişimini** verir: $\Delta v = a \cdot t$.

**x, 3x, 5x kuralı.** Durgun halden düzgün hızlanan cismin hızı her t sürede v kadar artar: $v$, $2v$, $3v$. Hız arttıkça cisim eşit sürelerde **daha fazla** yol alır. Hız–zaman grafiğinde her t aralığının altındaki alan 1, 3, 5 birimdir. Yani ilk t sürede $x$ yol alıyorsa sonraki aralıklarda $3x$, $5x$, $7x$... alır; konumu ise $x$, $4x$, $9x$ olur.

![Üstte mavi: düzgün hızlanan araç. 0, t, 2t, 3t anlarında hızı 0, v, 2v, 3v; aradaki yollar x, 3x, 5x. Altta kırmızı: düzgün yavaşlayan araç. Aynı anlarda hızı 3v, 2v, v, 0; aradaki yollar 5x, 3x, x.](gorsel/tyt-fizik/03-02-arac-konumlari.svg "Araçlar eşit zaman aralıklarında çizildi. Hızlanan araç her aralıkta daha uzun yol alıyor (x, 3x, 5x); yavaşlayan araç tersine her aralıkta daha kısa yol alıyor (5x, 3x, x).")

> **Tuzak:** Düzgün hızlanan cisim eşit sürelerde **eşit yol almaz**. Eşit sürelerde eşit yol, sabit hızlı (düzgün doğrusal) harekettir. İlk 1 s'de 2 m giden durgun başlamış cisim 3 s'nin sonunda $2 \cdot 9 = 18$ m gitmiş olur, $6$ m değil.

## Düzgün yavaşlayan doğrusal hareket

**Örnek 2.** 3v hızıyla giden bir araç frene basıyor; hızı her t sürede v kadar azalıyor: 3v, 2v, v, 0. Araç 3t sürede duruyor.

- İvme sabittir ama hıza **zıt yönlüdür**. Örnekte hız +x yönündeyse ivme $a = \frac{0 - v}{t} = -\frac{v}{t}$ olur.
- Hız–zaman grafiği zaman eksenine doğru inen bir doğrudur; eğimi sabittir ve ivmeyi verir.
- İvme–zaman grafiği zaman ekseninin altında yatay bir doğrudur; alanı negatif çıkar ve hız değişimini verir: $\Delta v = -\frac{v}{t} \cdot 3t = -3v$ (hız 3v'den 0'a iner).
- Durana kadar aldığı yollar $5x$, $3x$, $x$ biçiminde azalır. Bu, hızlanma hareketinin tersten oynatılmasıdır.

**Kural:** Düzgün değişen harekette ivme sabittir. Hız ile ivme aynı yönlüyse düzgün hızlanan, zıt yönlüyse düzgün yavaşlayan hareket olur.

> **Tuzak:** Yavaşlayan aracın ivmesi "azalan ivme" değildir. Fren sabitse ivmenin **büyüklüğü sabit** kalır; azalan şey **hızdır**.

## Grafikler arası geçiş

Üç grafik birbirine eğim ve alanla bağlıdır. Bunu ezberlemek yerine birimlerden kontrol edebilirsin: m/s ile s çarpılırsa m (yer değiştirme), m/s² ile s çarpılırsa m/s (hız değişimi) çıkar.

![Kavram haritası: Konum-zaman grafiğinin eğimi hız-zaman grafiğine götürür. Hız-zaman grafiğinin eğimi ivme-zaman grafiğine, alanı yer değiştirmeye götürür. İvme-zaman grafiğinin alanı hız değişimine götürür.](gorsel/tyt-fizik/03-02-grafik-donusum.svg "Aşağı inerken eğim al, yeşil kutulara giderken alan hesapla. İvme–zaman grafiğinin alanı hızın kendisini değil, hız değişimini verir.")

| Grafik | Eğimi | Altındaki alan |
|---|---|---|
| Konum–zaman | Hız | (kullanılmaz) |
| Hız–zaman | İvme | Yer değiştirme |
| İvme–zaman | (kullanılmaz) | Hız değişimi |

**Örnek 3.** Başlangıç hızı 6 m/s olan bir bisikletlinin ivmesi 4 s boyunca hareket yönünde 1,5 m/s²'dir. Son hızı nedir?

1. İvme–zaman alanı: $\Delta v = 1{,}5 \cdot 4 = 6$ m/s.
2. Son hız: $v_{son} = 6 + 6 = 12$ m/s.

> **Tuzak:** İvme–zaman grafiğinin alanını doğrudan "son hız" sanma. Alan **hız değişimidir**; son hızı bulmak için ilk hıza ekle.

Son bir not: hareket gibi hız da **görecelidir**. Otoyolda seninle aynı yönde aynı hızla giden araç sana göre hareketsiz görünür; ivme hesaplarında hızları hep aynı referansa (genellikle yere) göre al.

## ÖSYM tuzakları

> **Büyük hız = büyük ivme sanmak.** İvme hızın kendisine değil, hızın ne kadar çabuk değiştiğine bağlıdır. Sabit hızla giden hızlı trenin ivmesi sıfırdır.

> **Negatif ivme = yavaşlama sanmak.** Hızlanma ya da yavaşlamayı hız ile ivmenin yönlerinin aynı ya da zıt olması belirler, ivmenin tek başına işareti değil.

> **Hız sıfırsa ivme de sıfırdır sanmak.** Yön değiştiren cisim bir an durur ama ivmesi sürer.

> **İvme–zaman alanını son hız sanmak.** Alan $\Delta v$'dir; $v_{son} = v_{ilk} + \Delta v$.

> **Eşit sürede eşit yol sanmak.** Düzgün hızlanan harekette eşit sürelerde alınan yollar $x$, $3x$, $5x$ biçiminde artar; yavaşlayanda $5x$, $3x$, $x$ biçiminde azalır.

## Kendini dene

### Soru 1
Düz bir yolda 6 m/s hızla giden bir bisikletli fren yaparak düzgün yavaşlıyor ve 3 s'de duruyor.

Bisikletlinin ivmesinin büyüklüğü kaç m/s²'dir?

A) 0,5
B) 2
C) 3
D) 6
E) 18

**Cevap:** B
**Çözüm:** $a = \frac{\Delta v}{\Delta t} = \frac{0 - 6}{3} = -2$ m/s²; büyüklüğü 2 m/s², yönü hıza zıttır. 0,5, süreyi hıza bölmektir; 18, hız ile süreyi çarpmaktır; 6 ise hız değişimidir, ivme değil.

### Soru 2
Düz bir pistte $15 \text{ m/s}$ hızla ilerleyen bir uçak, hareket yönünde $2{,}5 \text{ m/s}^2$ sabit ivmeyle hızlanarak $45 \text{ m/s}$ hıza ulaşıyor.

Uçağın hızının $15 \text{ m/s}$'den $45 \text{ m/s}$'ye çıkması kaç saniye sürer?

A) 3
B) 6
C) 12
D) 18
E) 24

**Cevap:** C
**Çözüm:** Hız değişimi $\Delta v = 45 - 15 = 30 \text{ m/s}$'dir. $a = \frac{\Delta v}{\Delta t}$ bağıntısından $\Delta t = \frac{30}{2{,}5} = 12 \text{ s}$ bulunur. 18, ilk hızı çıkarmadan $\frac{45}{2{,}5}$ almak; 6, yalnızca ilk hızı ivmeye bölmek ($\frac{15}{2{,}5}$); 24 ise hızları toplayıp ivmeye bölmektir.

### Soru 3
Durgun hâlden harekete geçen bir tramvay, düz bir rayda −x yönünde düzgün hızlanarak $4 \text{ s}$ sonunda hızının büyüklüğünü $12 \text{ m/s}$'ye çıkarıyor.

Bu 4 saniyelik hareket için,

I. Tramvayın ivmesi −x yönünde ve $3 \text{ m/s}^2$ büyüklüğündedir.
II. Tramvayın hız–zaman grafiği zaman ekseninin altında, eğimi negatif bir doğrudur.
III. Tramvay bu 4 saniyede −x yönünde $24 \text{ m}$ yer değiştirmiştir.

yargılarından hangileri doğrudur?

A) Yalnız I
B) Yalnız III
C) I ve II
D) II ve III
E) I, II ve III

**Cevap:** E
**Çözüm:** Tramvay −x yönünde hızlandığı için ivmesi de −x yönündedir ve büyüklüğü $a = \frac{12 - 0}{4} = 3 \text{ m/s}^2$'dir (I doğru). Hız negatif değerler alarak $0$'dan $-12 \text{ m/s}$'ye indiğinden hız–zaman grafiği zaman ekseninin altındadır ve eğimi $-3 \text{ m/s}^2$ ile negatiftir (II doğru). Grafiğin zaman ekseniyle oluşturduğu üçgenin alanı $\frac{4 \cdot (-12)}{2} = -24 \text{ m}$ olduğundan yer değiştirme −x yönünde $24 \text{ m}$'dir (III doğru). I ve II'yi yanlış sayanlar, negatif ivmenin her zaman yavaşlama anlamına geldiğini sanır.

## Özet kartı

- İvme, birim zamandaki hız değişimidir: $\vec{a} = \frac{\Delta\vec{v}}{\Delta t}$; vektöreldir, birimi m/s².
- İvme sıfırsa cisim durur ya da sabit hızla gider; hız sıfırsa ivme sıfır olmak zorunda değildir.
- Hız ile ivme aynı yönlüyse hızlanma, zıt yönlüyse yavaşlama vardır.
- Düzgün değişen harekette ivme sabittir; hız her saniye ivmenin büyüklüğü kadar değişir.
- Hız–zaman eğimi = ivme, hız–zaman alanı = yer değiştirme, ivme–zaman alanı = hız değişimi.
- Durgun halden düzgün hızlanmada eşit sürelerde yollar $x$, $3x$, $5x$; durana kadar yavaşlamada $5x$, $3x$, $x$.

## Sonraki adım

Alıştırmaya geç (aşağıdaki düğme). Sonraki ders: **Kuvvet Kavramı**. Orada hızı ve hareketi değiştiren nedene, kuvvete geçeceksin; ivmenin neden oluştuğunu orada göreceksin.
