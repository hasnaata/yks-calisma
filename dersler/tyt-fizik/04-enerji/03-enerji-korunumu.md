---
baslik: Enerji Korunumu
ders: tyt-fizik
sure: 20 dk
kaynak: MEBİ Konu Özeti 98edfad872
guncelleme: 2026-12-12
---
# Enerji Korunumu

<div class="giris" dir="rtl" lang="ar">

**الدرس ده عن إيه؟** عن بقاء الطاقة (enerjinin korunumu): الطاقة مش بتختفي، هي بس بتتحول من شكل لشكل.

- هتعرف إزاي طاقة الوضع (potansiyel enerji) بتتحول لطاقة حركة (kinetik enerji) والعكس، والطاقة الميكانيكية (mekanik enerji) بتفضل ثابتة لما مفيش احتكاك.
- هتفهم الاحتكاك (sürtünme) بيعمل إيه: الطاقة الميكانيكية بتقل، بس الطاقة الكلية بتفضل ثابتة لأن الجزء الناقص بيتحول لحرارة (ısı).
- هتتعلم الجسم بتاعنا بياخد طاقة من الأكل ويصرفها إزاي، ويعني إيه توازن الطاقة (enerji dengesi).

**ليه مهم؟** أسئلة TYT هنا بتيجي على قضبان وتلال وكور بتنط، وأغلبها بيتحل بمعادلة واحدة: الطاقة في الأول تساوي الطاقة في الآخر.

الدرس ٢٠ دقيقة، ولو مسكت الفكرة دي، هتحل أسئلة كتير في خطوة واحدة.

</div>

**Bu dersin sonunda:** sürtünmesiz bir yolda cismin herhangi bir noktadaki hızını ya da enerjisini enerji korunumuyla bulabilecek, sürtünmeli yolda ısıya dönüşen enerjiyi hesaplayabileceksin.

> **TYT'de yeri:** Sık gelen kalıplar: sürtünmesiz rayda bırakılan cismin bir noktadaki hızı ya da kinetik enerjisi, aynı yükseklikteki noktalarda hızların karşılaştırılması, sürtünmeli yolda "ısıya dönüşen enerji kaç J?", zıplayan topun her seferinde daha alçağa çıkması üzerine I-II-III yargıları, günlük hayattaki enerji dönüşümleri ve enerji dengesi.

## Önce hatırla

<details><summary>Geçen dersten: Hızı 2 katına çıkan bir cismin kinetik enerjisi kaç katına çıkar?</summary>
$E_k = \frac{1}{2} \cdot m \cdot v^2$ bağıntısında hızın <b>karesi</b> vardır: $2^2 = 4$ katına çıkar. Bu derste düşen cismin hızını bulurken bu kareyi geri çevireceksin (karekök alacaksın).
</details>

<details><summary>Geçen dersten: 1 kg kütleli bir top yerden 5 m yükseklikte 4 m/s hızla uçuyor. Topun yere göre mekanik enerjisi kaç J'dür? ($g = 10$ m/s²)</summary>
$E_p = 1 \cdot 10 \cdot 5 = 50$ J, $E_k = \frac{1}{2} \cdot 1 \cdot 4^2 = 8$ J. $E_{mek} = 50 + 8 = 58$ J. Bu derste bu toplamın, sürtünme yoksa top nereye giderse gitsin <b>aynı kaldığını</b> göreceksin.
</details>

## Mekanik enerjinin korunumu

**Örnek.** 2 kg kütleli bir top, yerden 20 m yükseklikteki A noktasından serbest bırakılıyor. Hava direnci yok, $g = 10$ m/s².

- **A noktasında (20 m):** Top duruyor, $E_k = 0$. $E_p = 2 \cdot 10 \cdot 20 = 400$ J. Mekanik enerji 400 J.
- **B noktasında (15 m):** $E_p = 2 \cdot 10 \cdot 15 = 300$ J. Kaybolan 100 J nereye gitti? Kinetik enerjiye: $E_k = 400 - 300 = 100$ J. Buradan $\frac{1}{2} \cdot 2 \cdot v^2 = 100$, $v = 10$ m/s.
- **C noktasında (yer):** $E_p = 0$, bütün enerji kinetik: $E_k = 400$ J, $\frac{1}{2} \cdot 2 \cdot v^2 = 400$, $v = 20$ m/s.

![Solda yerden 20 m yükseklikteki A noktasından bırakılan top, 15 m yükseklikteki B ve yerdeki C noktası. Sağda her noktada potansiyel ve kinetik enerji sütunları: A'da 400 ve 0, B'de 300 ve 100, C'de 0 ve 400 J. Kesikli çizgi 400 J'de sabit.](gorsel/tyt-fizik/04-03-dusen-cisim.svg "Mavi sütun (potansiyel) küçülürken yeşil sütun (kinetik) aynı miktarda büyüyor. İkisinin toplamı her noktada 400 J.")

**Kural:** Sürtünmenin ve hava direncinin olmadığı bir ortamda potansiyel enerji ile kinetik enerji birbirine dönüşür ama toplamları değişmez. Buna **mekanik enerjinin korunumu** denir.

$$E_{mek} = E_k + E_p = \text{sabit} \qquad E_{k,ilk} + E_{p,ilk} = E_{k,son} + E_{p,son}$$

($E_k$: kinetik enerji, J; $E_p$: potansiyel enerji, J; ilk ve son, hareketin iki noktası)

Cisim alçalırken potansiyel enerjinin **azalan** kısmı kadar kinetik enerji **artar**; yükselirken tersi olur.

### Durgun bırakılan cismin hızı

Yukarıdaki örnekte $m \cdot g \cdot h = \frac{1}{2} \cdot m \cdot v^2$ yazınca $m$ iki tarafta da var, sadeleşir:

$$v = \sqrt{2 \cdot g \cdot h}$$

($h$: cismin indiği yükseklik farkı, m; $v$: o noktadaki hız, m/s)

Yani 20 m'den bırakılan 2 kg'lık top da 50 kg'lık taş da yere 20 m/s hızla çarpar. Kütleleri farklı olduğu için **kinetik enerjileri** farklıdır, ama **hızları** aynıdır.

| Sürtünmesiz yolda inilen noktadaki hız neye bağlıdır? | Neye bağlı değildir? |
|---|---|
| İnilen yükseklik farkına ($h$) | Cismin kütlesine |
| Yer çekimi ivmesine ($g$) | Yolun şekline: düşey düşüş, eğik rampa ya da kıvrımlı ray aynı hızı verir |
| Cismin ilk hızına | Hareketin ne kadar sürdüğüne |

### İlk hızı olan cisim

**Örnek.** Bir kaykaycı 0,8 m yükseklikteki rampanın tepesinden 3 m/s hızla geçip yere iniyor. Sürtünme yok. Kaykaycı yere hangi hızla ulaşır?

1. İlk enerji (kütleye $m$ de): $\frac{1}{2} \cdot m \cdot 3^2 + m \cdot 10 \cdot 0{,}8 = 4{,}5\,m + 8\,m$.
2. Son enerji (yerde): $\frac{1}{2} \cdot m \cdot v^2$.
3. Eşitle, $m$'yi sadeleştir: $\frac{1}{2} \cdot v^2 = 12{,}5$, $v^2 = 25$, $v = 5$ m/s.

Kütle verilmediği hâlde soru çözüldü. Hız soruluyorsa kütleye çoğu zaman gerek yoktur.

> **Tuzak:** Hızları toplamak. "Rampadan inerken $\sqrt{2 \cdot 10 \cdot 0{,}8} = 4$ m/s kazanır, $3 + 4 = 7$ m/s olur" demek yanlıştır. Toplanan hızlar değil, **enerjilerdir**: $v^2 = 3^2 + 4^2 = 25$, $v = 5$ m/s.

## Enerji dönüşümleri: tepeyi aşan bisikletli

Bir bisikletli düz yolda hızlanıp pedal çevirmeden bir tepeye giriyor, tepeyi aşıp öbür taraftaki düz yola iniyor.

![Tepe biçiminde bir yol. Yer seviyesinde K, tepede L, öbür tarafta yer seviyesinde M noktası. K ve M'de yalnız kinetik enerji, L'de potansiyel enerji en büyük. Yokuşun ortalarında kinetik artı potansiyel enerji. Çıkarken kinetikten potansiyele, inerken potansiyelden kinetiğe dönüşüm okları.](gorsel/tyt-fizik/04-03-tepe-yolu.svg "Çıkarken kinetik enerji potansiyele, inerken potansiyel enerji kinetiğe dönüşüyor. Sürtünme yoksa K ve M'deki hızlar eşit olur.")

| Konum | Hız | Kinetik enerji | Potansiyel enerji |
|---|---|---|---|
| K (yer seviyesi) | Büyük | Var (yalnız bu) | Sıfır |
| Tepeye çıkarken | Azalıyor | Azalıyor | Artıyor |
| L (tepe) | En küçük | En küçük | **En büyük** |
| Tepeden inerken | Artıyor | Artıyor | Azalıyor |
| M (yer seviyesi) | Büyük | Var (yalnız bu) | Sıfır |

Bisikletli tepede dursaydı yalnızca potansiyel enerjisi olurdu.

- **Sürtünme yoksa:** K ve M aynı yükseklikte olduğu için bisikletlinin bu iki noktadaki hızı **eşittir**.
- **Sürtünme varsa:** M'deki hız K'dekinden **küçüktür**. Aradaki fark, yol ve hava sürtünmesiyle ısıya dönüşen enerjidir.

> **Tuzak:** "Tepe noktasında hız sıfırdır." Bisikletli tepeyi **aşıyorsa** tepede hâlâ hızı vardır; kinetik enerjisi en küçüktür ama sıfır değildir. Hız yalnızca cismin geri döndüğü noktada sıfır olur.

## Sürtünme varsa: enerji nereye gider?

**Örnek.** 1 kg kütleli bir cisim, sürtünmeli bir rayın 4 m yükseklikteki A noktasından serbest bırakılıyor. Cisim karşı tarafta en çok 3 m yükseklikteki D noktasına çıkıp orada bir an duruyor. ($g = 10$ m/s²)

![U biçiminde sürtünmeli ray. Cisim sol tarafta 4 m yükseklikteki A noktasından serbest bırakılıyor, sağ tarafta 3 m yükseklikteki D noktasında bir an duruyor. Aradaki 1 m fark kırmızı okla gösterilmiş.](gorsel/tyt-fizik/04-03-surtunmeli-ray.svg "Cisim bırakıldığı yüksekliğe çıkamıyor. Kayıp 1 m'lik yüksekliğe karşılık gelen enerji ısıya dönüştü.")

1. A'da: $E_p = 1 \cdot 10 \cdot 4 = 40$ J, $E_k = 0$.
2. D'de: $E_p = 1 \cdot 10 \cdot 3 = 30$ J, $E_k = 0$ (bir an duruyor).
3. Mekanik enerji 10 J azaldı. Bu 10 J yok olmadı: sürtünme kuvvetinin yaptığı iş ile ısıya dönüştü (cisim ve ray ısındı).

**Kural:** Sürtünmeli ortamda mekanik enerji **korunmaz**, ama **toplam enerji** korunur:

$$E_{mek,ilk} = E_{mek,son} + Q$$

($Q$: sürtünme yüzünden ısıya, sese ve başka türlere dönüşen enerji, J; sürtünme kuvvetinin yaptığı işin büyüklüğüne, $W_{sürtünme}$, eşittir)

Cisim D'den geri dönüp sonunda rayın dibinde durursa başlangıçtaki 40 J'ün **tamamı** ısıya dönüşmüş olur.

**Enerjinin korunumu ilkesi:** Enerji yoktan var edilemez, var olan enerji yok edilemez; yalnızca bir türden başka bir türe dönüşür. Bir sistemin **toplam** enerjisi her zaman sabittir.

| | Mekanik enerji | Toplam enerji |
|---|---|---|
| Neyi kapsar? | Yalnızca kinetik + potansiyel | Isı, ses, ışık, kimyasal… hepsi |
| Sürtünmesiz ortamda | Korunur | Korunur |
| Sürtünmeli ortamda | **Azalır** (bir kısmı ısıya döner) | Korunur |
| Günlük hayatta | Hiçbir olayda tam olarak korunmaz | Her zaman korunur |

### Zıplayan top

Yere bırakılan bir top her sıçrayışta bir öncekinden daha alçağa çıkar ve bir süre sonra yerde durur.

![Yere bırakılan topun düşey sıçrayışları yan yana çizilmiş; her sıçrayışta tepe yüksekliği azalıyor. h1 en büyük, sonra h2, h3 ve h4 giderek küçülüyor.](gorsel/tyt-fizik/04-03-ziplayan-top.svg "Top düşey doğrultuda iner ve çıkar; sıçrayışlar okunsun diye yan yana çizildi. Her tepe bir öncekinden alçak: h1 > h2 > h3 > h4. Tepe noktalarında top bir an durduğu için mekanik enerjisi tam olarak m·g·h'dir.")

Neden? Top her yere çarptığında enerjisinin bir kısmı ısıya ve sese dönüşür (top ve zemin biraz ısınır, ses duyulur). Havada giderken de hava sürtünmesi top ile hava moleküllerini ısıtır. Tepe noktasında hız sıfır olduğu için mekanik enerji orada tamamen potansiyeldir. Yükseklik azaldıysa mekanik enerji de o kadar azalmıştır. Top durduğunda enerjinin tamamı ısıya, sese dönüşmüştür, **kaybolmamıştır**.

Aynı düşünce günlük hayatta her yerdedir: bilardo masasında yuvarlanan top sürtünmeyle yavaşlayıp durur; atmosfere giren gök taşı (meteor) hava sürtünmesiyle ısınıp yanar; fren yapan otomobilin balataları ısınır. Sürtünme hareket yönüne zıt olduğu için yaptığı iş **negatiftir** ve kinetik enerjiyi azaltır.

## Günlük hayatta enerji dönüşümleri

| Araç ya da olay | Giren enerji | Çıkan enerji |
|---|---|---|
| Ütü, elektrikli soba | Elektrik | Isı |
| Ampul | Elektrik | Işık (bir kısmı ısı) |
| Hoparlör | Elektrik | Ses |
| Güneş paneli | Güneş (ışık) | Elektrik |
| Jeneratör, hidroelektrik santral | Mekanik (akan suyun hareketi) | Elektrik |
| Fren yapan araç | Kinetik | Isı |
| Pil | Kimyasal | Elektrik |

Hiçbir dönüşümde enerjinin tamamı istenen türe dönüşmez; bir kısmı çoğunlukla ısı olarak çevreye yayılır. Ama toplam miktar yine değişmez.

> **Tuzak:** "Jeneratör enerji üretir." Jeneratör enerjiyi **yoktan üretmez**, mekanik enerjiyi elektrik enerjisine **dönüştürür**. Soruda "enerji üretildi" ifadesi gördüğünde bunu "dönüştürüldü" diye oku.

## Canlılar ve enerji

İnsan vücudu da enerji korunumuna uyar. Büyümek, solumak, vücut sıcaklığını korumak, sindirmek ve hareket etmek için enerji gerekir. Bu enerji besinlerdeki **kimyasal enerjiden** gelir.

| Alınan enerji | Harcanan enerji |
|---|---|
| Besinlerle alınır: karbonhidrat, yağ, protein | Dinlenirken bile harcanır |
| **Karbonhidratlar** vücudun ana enerji kaynağıdır | **Bazal metabolizma:** tam dinlenme hâlinde gereken en az enerji; harcanan enerjinin yaklaşık %70'i |
| Fazla alınan karbonhidrat **yağa** dönüştürülüp depolanır | Fiziksel etkinlikler (yürüme, koşma, spor): yaklaşık %20–30 |
| | Büyüme çağındaki gençlerde ayrıca **büyüme enerjisi** (yeni kemik, kas, kan hücreleri) |

- Alınan enerji > harcanan enerji: fazlası depolanır, **kilo artar**.
- Alınan enerji < harcanan enerji: depolar kullanılır, **kilo azalır**.
- Alınan enerji = harcanan enerji: kilo değişmez. Bu duruma **enerji dengesi** denir.

## ÖSYM tuzakları

> **Hız kütleye bağlı değildir.** Sürtünmesiz ortamda aynı yükseklikten bırakılan ağır ve hafif cisimler aynı noktadan aynı hızla geçer. Kinetik enerjileri ise kütleleriyle orantılı olarak farklıdır.

> **Aynı yükseklik, aynı hız (yalnız sürtünmesizse).** Sürtünmesiz yolda aynı seviyedeki iki noktada hızlar eşittir. Soruda "sürtünmeli" varsa sonraki noktada hız daha küçüktür.

> **Mekanik enerji ile toplam enerjiyi karıştırma.** Sürtünmeli ortamda mekanik enerji azalır, toplam enerji korunur. "Sürtünmeli ortamda enerji korunmaz" yargısı yanlıştır.

> **Bırakılan cisim daha yükseğe çıkamaz.** Durgun bırakılan bir cisim hiçbir yolda bırakıldığı yükseklikten daha yükseğe çıkamaz; sürtünme varsa o yüksekliğe bile ulaşamaz.

> **Isıya dönüşen enerji = mekanik enerjideki azalma.** İlk ve son mekanik enerjiyi ayrı ayrı hesapla, farkını al. Yalnızca son kinetik enerjiyi ya da yalnızca potansiyel enerjiyi cevap sanma.

## Kendini dene

### Soru 1
0,5 kg kütleli bir top, yerden 5 m yükseklikten serbest bırakılıyor. Hava direnci önemsizdir. ($g = 10$ m/s²)

Topun yere çarptığı andaki kinetik enerjisi kaç J'dür?

A) 2,5
B) 5
C) 10
D) 25
E) 50

**Cevap:** D
**Çözüm:** Sürtünme yok, mekanik enerji korunur. Başlangıçtaki potansiyel enerjinin tamamı yerde kinetik enerjiye dönüşür: $E_k = m \cdot g \cdot h = 0{,}5 \cdot 10 \cdot 5 = 25$ J. E, kütleyi unutup $g \cdot h$ almaktır; A, $g$'yi unutmaktır ($0{,}5 \cdot 5$); C, yere çarpma hızını (10 m/s) enerji sanmaktır.

### Soru 2
Enerji ile ilgili,

I. Sürtünmeli bir ortamda hareket eden cismin mekanik enerjisi korunmaz.
II. Sürtünmeli bir ortamda sistemin toplam enerjisi azalır.
III. Jeneratör, mekanik enerjiyi elektrik enerjisine dönüştürür.

yargılarından hangileri doğrudur?

A) Yalnız I
B) Yalnız III
C) I ve II
D) I ve III
E) II ve III

**Cevap:** D
**Çözüm:** Sürtünmeli ortamda mekanik enerjinin bir kısmı ısıya dönüşür, mekanik enerji azalır (I doğru). Isıya dönüşen enerji kaybolmaz; toplam enerji her zaman korunur (II yanlış). Jeneratör hareket enerjisini elektriğe dönüştürür (III doğru). C ve E, "sürtünme enerjiyi yok eder" yanılgısıdır.

### Soru 3
2 kg kütleli bir cisim, sürtünmeli bir rayın yerden 3 m yükseklikteki noktasından serbest bırakılıyor. Cisim rayın karşı tarafında en çok 2 m yüksekliğe çıkabiliyor. ($g = 10$ m/s²)

Bu sırada sürtünme nedeniyle ısıya dönüşen enerji kaç J'dür?

A) 10
B) 20
C) 40
D) 60
E) 100

**Cevap:** B
**Çözüm:** İlk mekanik enerji $2 \cdot 10 \cdot 3 = 60$ J; en yüksek noktada cisim bir an durduğu için son mekanik enerji $2 \cdot 10 \cdot 2 = 40$ J. Isıya dönüşen $60 - 40 = 20$ J. C, son enerjiyi cevap sanmaktır; D, ilk enerjiyi; A, kütleyi hesaba katmamaktır ($10 \cdot 1$).

## Özet kartı

- Sürtünmesiz ortamda **mekanik enerji korunur**: $E_{k,ilk} + E_{p,ilk} = E_{k,son} + E_{p,son}$. Cisim alçaldıkça $E_p$ azalır, $E_k$ aynı miktarda artar.
- Durgun bırakılan cismin $h$ kadar aşağıdaki hızı $v = \sqrt{2 \cdot g \cdot h}$: kütleye ve yolun şekline bağlı değildir.
- Sürtünmesiz yolda aynı yükseklikteki noktalarda hızlar eşittir; sürtünmeli yolda sonraki noktada hız küçüktür.
- Sürtünmeli ortamda mekanik enerji azalır: $E_{mek,ilk} = E_{mek,son} + Q$. Toplam enerji **her zaman** korunur.
- Enerji yoktan var edilemez, yok edilemez; yalnızca tür değiştirir (elektrik → ısı, ışık, ses; mekanik → elektrik; kinetik → ısı).
- Vücutta alınan enerji harcanana eşitse **enerji dengesi** vardır; bazal metabolizma harcanan enerjinin yaklaşık %70'idir.

## Sonraki adım

Alıştırmaya geç (aşağıdaki düğme). Özellikle ÖSYM tarzı sorularda her seferinde iki noktayı seç, iki noktadaki enerjileri yaz ve eşitle; sürtünme varsa araya $Q$'yu ekle. Sonraki ders: **Verim ve Enerji Kaynakları**. Orada bir makineye verilen enerjinin ne kadarının işe yarayan enerjiye dönüştüğünü hesaplayacak ve enerji kaynaklarını tanıyacaksın.
