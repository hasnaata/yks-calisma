---
baslik: Işık, Işık Şiddeti, Işık Akısı ve Aydınlanma Şiddeti
ders: tyt-fizik
sure: 20 dk
kaynak: "MEBİ Konu Özeti 9267e611e5"
guncelleme: 2026-12-13
---
# Işık, Işık Şiddeti, Işık Akısı ve Aydınlanma Şiddeti

<div class="giris" dir="rtl" lang="ar">

**الدرس ده عن إيه؟** عن الضوء (ışık): العلماء فسّروه إزاي، مرة على إنه جسيمات ومرة على إنه موجات، وإزاي بنقيس قد إيه هو منوّر.

- هتعرف الفرق بين شدة المصدر الضوئي (ışık şiddeti) والفيض الضوئي (ışık akısı) وشدة الاستضاءة (aydınlanma şiddeti)، ووحدة كل واحد فيهم.
- هتفهم ليه الإضاءة بتقلّ بسرعة لما تبعد عن اللمبة، وليه بتقلّ لما الضوء يقع مايل على السطح.
- هتحسب شدة الاستضاءة على ترابيزة أو على ستارة بين لمبتين.

**ليه مهم؟** في TYT بييجي سؤال حسابي بسيط عن البعد عن اللمبة أو جمل "صح ولا غلط" عن الكلام ده، والغلطة المشهورة إنك تخلط بين شدة المصدر وشدة الاستضاءة.

الدرس ٢٠ دقيقة، وبعده هتبص للمبة المكتب بطريقة تانية.

</div>

**Bu dersin sonunda:** bir lambanın bir yüzeyde oluşturduğu aydınlanma şiddetini uzaklığa ve ışığın geliş açısına göre hesaplayabilecek, ışık şiddeti, ışık akısı ve aydınlanma şiddetini birbirinden ayırabileceksin.

> **TYT'de yeri:** Üç kalıp gelir: (1) "Aydınlanma şiddeti hangilerine bağlıdır?" diye soran I-II-III yargıları, (2) lambayı yaklaştırma-uzaklaştırma ya da iki kaynak arasındaki perde gibi bir durumda $E = \dfrac{I}{d^2}$ ile kısa hesap, (3) ışığın hangi olayları tanecik, hangilerini dalga modeliyle açıkladığı.

## Önce hatırla

<details><summary>Geçen dersten: Aynı deprem, merkez üssüne yakın bir kentte ağır, uzak bir kentte hafif hasar yapıyor. İki kentte depremin büyüklüğü mü farklıdır, şiddeti mi?</summary>
<b>Şiddeti</b> farklıdır, büyüklüğü aynıdır. Büyüklük açığa çıkan enerjiyi anlatır ve bir deprem için tek bir değerdir (Richter ölçeği). Şiddet, depremin bir yerdeki etkisidir; uzaklığa ve binaların dayanıklılığına göre yerden yere değişir. Bugün ışıkta da benzer bir ayrım göreceksin: kaynağın kendisine ait bir nicelik (<b>ışık şiddeti</b>) ve ışığın bir yüzeydeki etkisi (<b>aydınlanma şiddeti</b>).
</details>

<details><summary>Geçen dersten: Richter ölçeğine göre 6 büyüklüğündeki bir depremde yer sarsıntısı, 4 büyüklüğündekinin kaç katıdır?</summary>
Her birim artış 10 kat demektir: iki birim fark $10 \cdot 10 = 100$ kat eder. Yani ölçek doğrusal değildir; bugün aydınlanmada da uzaklıkla doğrusal olmayan (karesiyle değişen) bir ilişki göreceksin.
</details>

## 1. Işık nedir? İki model

Işık ve ışık olaylarını inceleyen fizik dalına **optik** denir. Bir cismi görmemizin nedeni, cisimden çıkan ya da cisimden yansıyan ışığın gözümüze gelmesidir.

Işığın ne olduğu yüzyıllarca tartışıldı:

- **Newton** ışığın küçük **taneciklerden** oluştuğunu savundu. Bu model yansımayı iyi açıklar, ama ışık bir ortamdan diğerine geçerken (kırılırken) **hızının neden değiştiğini** açıklayamadı.
- **Huygens** ışığın **dalga** gibi davrandığını öne sürdü.
- **Young**, girişim deneyiyle ışığın dalga doğasını kanıtladı.
- **Maxwell**, ışığın çok yüksek frekanslı bir **elektromanyetik dalga** olduğunu gösterdi. Bu yüzden ışık, sesin aksine **boşlukta da yayılır**; Güneş ışığı bize boş uzaydan gelir.
- **Planck**, ışık enerjisinin **foton** adı verilen küçük enerji paketleri hâlinde taşındığını söyledi; **Einstein** bu fikri geliştirdi. Böylece tanecik modeli yeniden güç kazandı.

Bugünkü sonuç: **ışık bazı olaylarda tanecik, bazı olaylarda dalga gibi davranır.** De Broglie ve Schrödinger iki modeli birleştirerek dalga mekaniğini kurdu.

| Yalnızca tanecik modeliyle açıklanır | Yalnızca dalga modeliyle açıklanır | İki modelle de açıklanır |
|---|---|---|
| Fotoelektrik olay | Kırılmada ışığın hızının değişmesi | Yansıma |
| Compton olayı | Prizmada renklere ayrılma | Işık demetlerinin birbirinin içinden geçmesi |
| Siyah cisim ışıması | Girişim, kırınım | Aydınlanma |

> **Tuzak:** "Yansıma yalnızca tanecik modeliyle açıklanır" demek. Yansıma ve aydınlanma **iki modelle de** açıklanır. Girişim ve kırınım ise yalnızca dalga modelinin işidir.

## 2. Işık şiddeti: kaynağın gücü

Odana 25 W'lık bir ampul yerine 50 W'lık bir ampul takarsan oda daha çok aydınlanır. Değişen şey **kaynağın kendisidir**: ikinci ampul her doğrultuda daha çok ışık yayar.

**Işık şiddeti**, bir kaynağın belirli bir doğrultuda birim zamanda yaydığı ışığın yoğunluğudur.

- Sembolü $I$, SI birimi **candela (cd)**'dır.
- Işık şiddeti SI'daki **yedi temel büyüklükten** biridir.
- Kaynağın özelliğidir: kaynaktan uzaklaşınca ya da yüzeyi çevirince **değişmez**.

Ders kitaplarında kaynak, her yöne çıkan doğrularla çizilir; ışık şiddeti büyük olan kaynak daha çok çizgiyle gösterilir.

## 3. Işık akısı: yüzeye düşen ışık

Bir lambayı içi boş bir kürenin tam merkezine koyduğunu düşün. Lamba her yöne ışık yayar; kürenin her yeri ışık alır. Kaynağın her yöne yaydığı toplam ışık **ışık akısıdır**.

**Işık akısı**, bir kaynağın bir yüzeye birim zamanda düşürdüğü ışık enerjisidir.

- Sembolü $\Phi$ (fi), SI birimi **lümen (lm)**'dir.
- Işık şiddeti **tek bir doğrultudaki** ışığı, ışık akısı **bir yüzeye düşen toplam** ışığı anlatır.

Işık şiddeti $I$ olan noktasal bir kaynağın her yöne yaydığı toplam ışık akısı:

$$\Phi = 4\pi I$$

Burada $\Phi$ toplam ışık akısı (lm), $I$ ışık şiddetidir (cd). Formüldeki $4\pi$, yarıçapı 1 m olan kürenin yüzey alanından gelir ($4\pi r^2$). **Lümenin tanımı:** yarıçapı 1 m olan kürenin merkezindeki 1 cd'lik kaynağın, küre yüzeyindeki 1 m²'lik alana düşürdüğü ışık akısı 1 lm'dir.

**Örnek 1.** Işık şiddeti 100 cd olan noktasal bir lamba her yöne ışık yayıyor. Lambanın yaydığı toplam ışık akısı kaç lümendir? ($\pi = 3$ alınız.)

**Çözüm.** $\Phi = 4\pi I = 4 \cdot 3 \cdot 100 = 1200$ lm.

### Yüzeyi döndürmek akıyı değiştirir

Güneşte ısınmak isteyen biri yüzünü güneşe döner; elini güneşe dik tutarsan avucuna daha çok ışık düşer, yan tutarsan daha az. Paralel bir ışık demetine bir yüzey koyduğunda da durum aynıdır:

![Yatay paralel ışınların içinde üç konumda mavi bir yüzey. Solda yüzey ışınlara dik, normali ışınlarla aynı doğrultuda, 8 ışının hepsi yüzeyden geçiyor. Ortada yüzey, normali ışınlarla 60 derece yapacak kadar yatık, ışınların yarısı geçiyor. Sağda yüzey ışınlara paralel, normali ışınlara dik, hiç ışın geçmiyor.](gorsel/tyt-fizik/10-01-egik-yuzey.svg "Yüzeyden geçen ışın sayısına bak: α büyüdükçe azalır, α = 90° olunca sıfırdır.")

- Yüzey ışınlara **dik** (normali ışınlara paralel, $\alpha = 0°$) iken akı **en büyüktür**.
- Yüzey yatırıldıkça akı **azalır**; normal ile ışınlar arasındaki açı $\alpha$ ise akı $\Phi \cdot \cos\alpha$ olur.
- Yüzey ışınlara **paralel** ($\alpha = 90°$) olunca akı **sıfırdır**.

> **Tuzak:** $\alpha$ açısını yüzeyle ışın arasında ölçmek. Açı her zaman **yüzeyin normali** (yüzeye dik doğru) ile ışın arasındaki açıdır. Işın yüzeye dik gelirse $\alpha = 0°$'dir.

## 4. Aydınlanma şiddeti: yüzey ne kadar aydınlık?

Kitap okurken masa lambasını kitaba yaklaştırırsın; lamba aynı lambadır ama sayfa daha aydınlık olur. Burada değişen, ışığın **sayfadaki etkisidir**.

**Aydınlanma şiddeti**, birim yüzeye düşen ışık akısıdır:

$$E = \frac{\Phi}{A}$$

Burada $E$ aydınlanma şiddeti (lüks, lx), $\Phi$ yüzeye düşen ışık akısı (lm), $A$ yüzeyin alanıdır (m²). Yani $1 \text{ lx} = 1 \text{ lm/m}^2$. Aydınlanma şiddetini ölçen alete **lüksmetre** denir.

### Uzaklığın etkisi: ters kare kuralı

Noktasal kaynağı yarıçapı $d$ olan bir kürenin merkezine koyalım. Toplam akı $4\pi I$, kürenin yüzey alanı $4\pi d^2$'dir:

$$E = \frac{\Phi}{A} = \frac{4\pi I}{4\pi d^2} \quad\Rightarrow\quad E = \frac{I}{d^2}$$

Burada $I$ ışık şiddeti (cd), $d$ kaynağın yüzeye uzaklığıdır (m). Işınlar yüzeye **dik** gelir.

![Solda noktasal bir kaynaktan açılan bir ışık demeti; d, 2d ve 3d uzaklıktaki üç perdede aydınlanma şiddeti E, E/4 ve E/9. Sağda yatay paralel ışınlar; iki perdede aydınlanma şiddeti eşit.](gorsel/tyt-fizik/10-01-ters-kare.svg "Noktasal kaynakta uzaklık 2 katına çıkınca aynı ışık 4 kat alana yayılır, aydınlanma 4'te 1'e iner. Paralel demette ışık yayılmadığı için uzaklık önemsizdir.")

**Örnek 2.** Işık şiddeti 90 cd olan bir lamba, bir duvara 3 m uzaktan dik ışık veriyor. Duvardaki aydınlanma şiddeti kaç lükstür? Lamba duvardan 6 m uzağa götürülürse ne olur?

**Çözüm.**

1. $E = \dfrac{I}{d^2} = \dfrac{90}{3^2} = 10$ lx.
2. Uzaklık 2 katına çıkınca $d^2$ 4 katına çıkar: $E = \dfrac{90}{6^2} = 2{,}5$ lx. Aydınlanma yarıya değil, **dörtte bire** iner.

> **Tuzak:** "Uzaklık 2 katına çıkarsa aydınlanma yarıya iner" demek. Aydınlanma **uzaklığın karesiyle** ters orantılıdır: $d$ iki katına çıkarsa $E$ dörtte birine, üç katına çıkarsa dokuzda birine iner.

**Paralel ışık demetinde uzaklık önemsizdir.** Işınlar birbirinden açılmadığı için yüzeye düşen ışık yüzeyden yüzeye değişmez. Dünya'ya gelen Güneş ışınları paralel kabul edilir; bu yüzden masanı pencereye bir metre yaklaştırmak, güneşin masada oluşturduğu aydınlanmayı fark edilir biçimde değiştirmez.

### Açının etkisi

Işınlar yüzeye eğik gelirse aynı ışık daha geniş bir alana yayılır ve aydınlanma azalır. Bu yüzden öğle güneşi (dike yakın) sabah güneşinden (yatık) daha çok aydınlatır.

$$E = \frac{I}{d^2} \cdot \cos\alpha$$

Burada $\alpha$, ışının yüzeyin **normaliyle** yaptığı açı; $d$ kaynağın o noktaya **uzaklığıdır** (yüksekliği değil).

![Masanın B noktasının 4 m tam üstünde ışık şiddeti I olan bir lamba. A noktası B'den 3 m uzakta. Lambadan A'ya giden ışın 5 m uzunlukta ve A'daki düşey normal ile alfa açısı yapıyor.](gorsel/tyt-fizik/10-01-egik-isik.svg "A noktasına ışın hem daha uzaktan hem eğik gelir: d = 5 m ve cos α = 4/5.")

**Örnek 3.** Işık şiddeti 400 cd olan lamba, şekildeki gibi masanın B noktasının 4 m tam üstündedir. A noktası B'den 3 m uzaktadır. B ve A noktalarındaki aydınlanma şiddetleri kaç lükstür?

**Çözüm.**

1. B noktası: ışın dik gelir ($\alpha = 0°$, $\cos\alpha = 1$), $d = 4$ m. $E_B = \dfrac{400}{4^2} = 25$ lx.
2. A noktası: lambaya uzaklık, dik üçgenden $d = \sqrt{4^2 + 3^2} = 5$ m.
3. Normal düşeydir; $\cos\alpha = \dfrac{\text{yükseklik}}{d} = \dfrac{4}{5}$.
4. $E_A = \dfrac{400}{5^2} \cdot \dfrac{4}{5} = 16 \cdot 0{,}8 = 12{,}8$ lx.

### Neye bağlıdır, neye bağlı değildir?

| Noktasal kaynağın bir yüzeyde oluşturduğu aydınlanma şiddeti | |
|---|---|
| **Bağlıdır** | Kaynağın ışık şiddetine ($I$ artarsa $E$ artar) |
| | Kaynağın yüzeye uzaklığına ($d$ artarsa $E$, $d^2$ ile azalır) |
| | Işınların geliş açısına ($\alpha$ büyürse $E$ azalır) |
| **Bağlı değildir** | Yüzeyin büyüklüğüne (alanına) |
| | Yüzeyin rengine ya da cinsine |

Yüzey büyürse üzerine düşen **akı** artar, ama birim alana düşen ışık, yani **aydınlanma** aynı kalır.

### Üç kavramı karıştırma

| | Işık şiddeti | Işık akısı | Aydınlanma şiddeti |
|---|---|---|---|
| Sembol | $I$ | $\Phi$ | $E$ |
| SI birimi | candela (cd) | lümen (lm) | lüks (lx) |
| Neyi anlatır? | Kaynağın bir doğrultudaki gücü | Yüzeye düşen toplam ışık | Birim alana düşen ışık |
| Kimin özelliği? | Kaynağın | Kaynak ve yüzeyin | Yüzeydeki bir noktanın |
| Uzaklaşınca | Değişmez | Azalır | $d^2$ ile azalır |
| Bağıntı | — | $\Phi = 4\pi I$ (toplam) | $E = \dfrac{\Phi}{A} = \dfrac{I}{d^2}$ |

> **Tuzak:** Depremde "şiddet" bir yerdeki etkidir; optikte ise **ışık şiddeti kaynağın** özelliğidir, bir yerdeki etki **aydınlanma şiddetidir**. Lambadan uzaklaşınca ışık şiddeti azalmaz, aydınlanma şiddeti azalır.

## 5. İki kaynak arasındaki perde

İki lamba arasına bir perde koyup perdeyi kaydırırsan, bir yerde perdenin iki yüzü **eşit aydınlanır**. Bu yöntemle ışık şiddeti bilinmeyen bir lamba, bilinen bir lambayla karşılaştırılabilir. Eşitlik şartı:

$$\frac{I_1}{d_1^2} = \frac{I_2}{d_2^2}$$

![K (20 cd) ve L (80 cd) kaynakları arasında düşey bir perde. Perde K'ye x, L'ye 3 − x uzaklıkta; toplam uzaklık 3 m.](gorsel/tyt-fizik/10-01-perde.svg "Işık şiddeti küçük olan kaynak perdeye daha yakın olmalıdır.")

**Örnek 4.** Işık şiddetleri 20 cd ve 80 cd olan K ve L kaynakları arası 3 m'dir. Aralarındaki perdenin iki yüzünün eşit aydınlanması için perde K'den kaç metre uzakta olmalıdır?

**Çözüm.**

1. $\dfrac{20}{x^2} = \dfrac{80}{(3 - x)^2}$ ise $\dfrac{(3 - x)^2}{x^2} = 4$.
2. İki tarafın karekökü: $\dfrac{3 - x}{x} = 2$, yani $3 - x = 2x$, $x = 1$ m.
3. Kontrol: $\dfrac{20}{1^2} = 20$ lx, $\dfrac{80}{2^2} = 20$ lx. Eşit.

Işık şiddeti **4 kat** olan kaynak, perdeye **2 kat** uzak olmalıdır (çünkü $\sqrt{4} = 2$).

## 6. Işık enerji taşır

Güneşte bırakılan koyu renkli bir araba ısınır: ışık **enerji** taşır. Işık enerjiyle birlikte **momentum** da taşır; bir yüzeye çarpan ışık o yüzeye çok küçük bir itme uygular. Buna **ışık basıncı** denir ve deneylerle gösterilmiştir. MEB kitabında bu konuda örnek olarak 1873'te William Crookes'un yaptığı **Crookes radyometresi** verilir: havası kısmen boşaltılmış bir cam fanus içinde, bir yüzü koyu bir yüzü parlak kanatlar ışık alınca döner.

## ÖSYM tuzakları

> **Işık şiddeti ile aydınlanma şiddetini karıştırmak.** Lambayı uzaklaştırmak ışık şiddetini ($I$) değiştirmez; yalnızca yüzeydeki aydınlanmayı ($E$) azaltır.

> **Uzaklıkla doğrusal düşünmek.** $E = \dfrac{I}{d^2}$: uzaklık 2 katına çıkarsa aydınlanma 4'te 1'e iner, yarıya değil.

> **Paralel ışında da uzaklığı hesaba katmak.** Uzaklık yalnızca noktasal kaynakta önemlidir; paralel ışık demetinde aydınlanma uzaklıkla değişmez.

> **Açıyı yanlış yerden ölçmek.** $\alpha$, ışınla yüzeyin **normali** arasındaki açıdır. Eğik gelişte $d$, kaynağın yüksekliği değil, o noktaya olan uzaklığıdır.

> **Aydınlanmayı yüzeyin alanına bağlamak.** Büyük yüzeye düşen akı artar, ama aydınlanma (birim alana düşen akı) aynı kalır.

> **Modelleri karıştırmak.** Fotoelektrik olay yalnızca tanecik, girişim ve kırınım yalnızca dalga modeliyle açıklanır; yansıma ve aydınlanma ikisiyle de açıklanır.

## Kendini dene

### Soru 1
Işık şiddeti $I$ olan özdeş iki noktasal ışık kaynağı, yarıçapları $r$ ve $2r$ olan içi boş K ve L kürelerinin tam merkezlerine yerleştiriliyor.

Buna göre kürelerin iç yüzeylerinin tamamına düşen toplam ışık akıları ($\Phi_K$, $\Phi_L$) ve iç yüzeylerdeki aydınlanma şiddetleri ($E_K$, $E_L$) arasındaki ilişkiler nedir?

A) $\Phi_K > \Phi_L$ ve $E_K > E_L$
B) $\Phi_K < \Phi_L$ ve $E_K < E_L$
C) $\Phi_K = \Phi_L$ ve $E_K > E_L$
D) $\Phi_K = \Phi_L$ ve $E_K = E_L$
E) $\Phi_K < \Phi_L$ ve $E_K > E_L$

**Cevap:** C
**Çözüm:** Merkezdeki noktasal kaynağın her yöne yaydığı toplam ışık akısı $\Phi = 4\pi I$'dır ve kürenin yarıçapına bağlı değildir; bu nedenle $\Phi_K = \Phi_L$ olur. Aydınlanma şiddeti birim alana düşen akıdır ($E = \frac{\Phi}{A} = \frac{I}{r^2}$); yarıçapı küçük olan K küresinin yüzey alanı daha küçük olduğundan $E_K > E_L$ olur. E, büyük küreye daha çok toplam akı düştüğünü sanır; D ise akılar eşit olduğu için aydınlanmaların da eşit olacağını düşünür.

### Soru 2
Noktasal bir lamba, kendisine 4 m uzaktaki bir perdede 10 lx aydınlanma oluşturuyor. Işınlar perdeye dik geliyor.

Lamba perdeye 2 m uzaklığa getirilirse perdedeki aydınlanma şiddeti kaç lüks olur?

A) 5
B) 10
C) 20
D) 40
E) 80

**Cevap:** D
**Çözüm:** $E = \dfrac{I}{d^2}$: uzaklık yarıya inince $d^2$ dörtte birine iner, $E$ 4 katına çıkar: $4 \cdot 10 = 40$ lx. (İstersen $I = 10 \cdot 4^2 = 160$ cd bulup $\dfrac{160}{2^2} = 40$ lx yazabilirsin.) C, aydınlanmayı uzaklıkla doğrusal ters orantılı sanır. A, uzaklık azalınca aydınlanmanın da azaldığını düşünür. E, $d^2$ yerine $d^3$ gibi bir etki alır.

### Soru 3
Işık ve ışığın özellikleri ile ilgili,

I. Işık enerjiyle birlikte momentum da taşır ve çarptığı yüzeylere çok küçük bir basınç uygular.
II. Işık, ses gibi mekanik bir dalga olduğu için uzay boşluğunda yayılamaz.
III. Işık şiddeti, SI birim sistemindeki yedi temel büyüklükten biridir.

yargılarından hangileri doğrudur?

A) Yalnız I
B) Yalnız II
C) I ve II
D) I ve III
E) II ve III

**Cevap:** D
**Çözüm:** Işık enerjiyle birlikte momentum da taşır ve çarptığı yüzeylere ışık basıncı uygular (I doğru). Işık mekanik değil, yüksek frekanslı bir elektromanyetik dalgadır; boşlukta da yayılır (II yanlış). Işık şiddeti SI birim sistemindeki yedi temel büyüklükten biridir ve birimi candela'dır (III doğru). C ve E, ışığı mekanik dalgayla karıştırmaktan; A ise ışık şiddetini türetilmiş büyüklük sanmaktan gelir.

## Özet kartı

- Işık bazı olaylarda **tanecik** (fotoelektrik, Compton), bazılarında **dalga** (girişim, kırınım, kırılmada hız değişimi) gibi davranır; yansıma ve aydınlanma ikisiyle de açıklanır.
- **Işık şiddeti** $I$ (cd): kaynağın özelliği, temel büyüklük; uzaklıkla değişmez.
- **Işık akısı** $\Phi$ (lm): yüzeye düşen toplam ışık; noktasal kaynağın toplam akısı $\Phi = 4\pi I$. Yüzey ışınlara dikken en büyük, paralelken sıfırdır.
- **Aydınlanma şiddeti** $E$ (lx): $E = \dfrac{\Phi}{A} = \dfrac{I}{d^2} \cdot \cos\alpha$; $\alpha$ ışınla **normal** arasındaki açı.
- Noktasal kaynakta uzaklık 2 katına çıkınca $E$ 4'te 1'e iner; **paralel** ışında uzaklık önemsizdir. Perdenin iki yüzü eşitse $\dfrac{I_1}{d_1^2} = \dfrac{I_2}{d_2^2}$.
- Işık **enerji ve momentum** taşır, boşlukta da yayılır.

## Sonraki adım

Alıştırmaya geç (aşağıdaki düğme). 12 soruda birimleri, ışık modellerini, $E = \dfrac{I}{d^2}$ ile uzaklık hesabını, eğik gelen ışığı, iki kaynak arasındaki perdeyi ve bir lüksmetre grafiğini çalışacaksın. Bir sonraki derste **gölgeyi** göreceksin: ışığın doğrusal yolla yayılmasının en basit sonucu.
