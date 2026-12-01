---
baslik: Tam Yansıma, Sınır Açısı ve Görünür Uzaklık
ders: tyt-fizik
sure: 20 dk
kaynak: "MEBİ Konu Özeti 2b19e80ff2"
guncelleme: 2026-12-01
---
# Tam Yansıma, Sınır Açısı ve Görünür Uzaklık

<div class="giris" dir="rtl" lang="ar">

**الدرس ده عن إيه؟** عن النور لما يطلع من وسط كثيف زي الميّه أو الإزاز لوسط أخف زي الهوا، وعن الحاجات اللي بنشوفها في مكان غير مكانها الحقيقي.

- هتعرف يعني إيه الزاوية الحرجة (sınır açısı) وإمتى النور يرجع كله لنفس الوسط، وده اسمه الانعكاس الكلي (tam yansıma).
- هتفهم ليه قاع حمام السباحة بيبان أقرب من الحقيقة، وتحسب العمق الظاهري (görünür uzaklık) لما تبص من فوق على طول.
- هتعرف ليه الشعاع اللي بيعدّي في لوح إزاز بيطلع موازي للشعاع الأصلي بس متزحزح شوية، ودي اسمها الإزاحة الجانبية (paralel kayma).

**ليه مهم؟** في TYT بييجي سؤال عن شعاع جوّه الإزاز أو الميّه: هيطلع ولا هيرجع؟ وسؤال عن جسم تحت الميّه بيبان على عمق قد إيه. الدرس ٢٠ دقيقة، ولو فهمت الفكرة مرة مش هتنساها كل ما تبص في ميّه صافية.

</div>

**Bu dersin sonunda:** çok kırıcı bir ortamdan az kırıcı ortama giden bir ışının kırılarak mı geçeceğine yoksa tam yansıma mı yapacağına sınır açısıyla karar verebilecek, sudaki ya da havadaki bir cismin karşı ortamdan nerede görüneceğini hesaplayabileceksin.

> **TYT'de yeri:** Üç kalıp gelir: (1) camın ya da suyun içindeki birkaç ışından hangilerinin havaya çıktığı, hangilerinin tam yansıdığı (çoğu zaman yarım daire biçimli camla), (2) suyun içindeki bir cismin havadan, havadaki bir cismin sudan nasıl göründüğü üzerine I-II-III yargıları ya da kısa bir hesap, (3) paralel yüzlü camdan geçen ışının yolu.

## Önce hatırla

<details><summary>Geçen dersten: Işık havadan suya eğik girerken normale yaklaşır mı, uzaklaşır mı? Bunu hangi bağıntı söyler?</summary>
Su havadan <b>daha kırıcıdır</b> (kırılma indisi daha büyüktür), bu yüzden ışık <b>normale yaklaşarak</b> kırılır. Bağıntı Snell yasasıdır: $n_1 \cdot \sin i = n_2 \cdot \sin r$. İndisi büyük olan ortamda açı küçük olur. Işık tersinir yol izler: aynı ışın sudan havaya geri gönderilirse bu kez <b>normalden uzaklaşır</b>. Bugünkü dersin tamamı bu ikinci duruma dayanır.
</details>

<details><summary>Geçen dersten: Kırılma indisi $n = \frac{c}{v}$ ne anlatır? Işık bir ortamdan diğerine geçerken frekansı değişir mi?</summary>
$c$ ışığın boşluktaki sürati ($3 \cdot 10^8$ m/s), $v$ ortamdaki süratidir. İndis büyükse ışık o ortamda <b>daha yavaş</b> gider. Ortam değişince ışığın sürati ve dalga boyu değişir, <b>frekansı (rengi belirleyen) değişmez</b>; frekans yalnızca kaynağa bağlıdır. Aynı ortamda mor ışığın indisi kırmızıdan büyüktür; mor daha çok kırılır.
</details>

## 1. Sudan havaya çıkan ışın

Havuzun dibine yerleştirilmiş bir lamba düşün. Lambanın tam üstündeki ışık yüzeyden doğrudan çıkar. Daha eğik giden ışınlar yüzeyden çıkarken normalden uzaklaşır. Çok eğik giden ışınlar ise yüzeyden hiç çıkamaz; yüzey onları bir ayna gibi suya geri gönderir. Havuzun dışından bakınca lambanın yalnızca üstündeki bir daireden ışık geldiğini görürsün.

**Örnek 1.** Suyun ($n = \frac{4}{3}$) içinden yüzeye $30°$ gelme açısıyla gelen ışın havaya ($n = 1$) hangi açıyla çıkar?

**Çözüm.**

1. Snell yasası: $n_{su} \cdot \sin 30° = n_{hava} \cdot \sin r$.
2. $\frac{4}{3} \cdot \frac{1}{2} = 1 \cdot \sin r$, yani $\sin r = \frac{2}{3} \approx 0{,}67$.
3. $r \approx 41{,}8°$. Kırılma açısı gelme açısından büyüktür: ışın normalden uzaklaşmıştır.

Gelme açısını büyütürsen kırılma açısı da büyür ve ondan **daha hızlı** büyür. Bir yerde kırılma açısı $90°$'ye ulaşır; ışın artık havaya çıkmaz, iki ortamı ayıran yüzeyin üzerinde ilerler. Gelme açısı bundan da büyük olursa ışığın tamamı suya geri döner.

![Mavi su bölgesinin dibinde bir S noktası. S'den yüzeye dört ışın çıkıyor. 1 numaralı siyah ışın yüzeye dik gelip doğrultusunu değiştirmeden yukarı çıkıyor. 2 numaralı yeşil ışın yüzeye 30 derece ile gelip havaya 41,8 derece ile, normalden uzaklaşarak çıkıyor. 3 numaralı sarı ışın sınır açısıyla gelip yüzeyin üzerinde yatay ilerliyor. 4 numaralı kırmızı ışın 65 derece ile gelip aynı açıyla suya geri yansıyor.](gorsel/tyt-fizik/10-07-sinir-acisi.svg "Gelme açısı büyüdükçe: 1 dik geçer, 2 normalden uzaklaşarak çıkar, 3 sınır açısıyla gelip yüzeyi yalar, 4 tam yansır. Normaller kesikli çizgidir.")

| Işın | Gelme açısı | Ne olur? |
|---|---|---|
| 1 | $0°$ (yüzeye dik) | Kırılmadan, doğrultusunu değiştirmeden geçer |
| 2 | Sınır açısından küçük | Normalden uzaklaşarak havaya geçer (bir kısmı da yansır) |
| 3 | Sınır açısına eşit | Kırılma açısı $90°$ olur; ışın yüzeyi yalayarak ilerler |
| 4 | Sınır açısından büyük | Havaya hiç geçmez; tamamı aynı açıyla geri yansır |

## 2. Sınır açısı

Kırılma açısını $90°$ yapan gelme açısına **sınır açısı** denir; $\theta_s$ ile gösterilir. Snell yasasında kırılma açısı yerine $90°$ yazılır ($\sin 90° = 1$):

$$\sin \theta_s = \frac{n_{az}}{n_{çok}}$$

Burada $n_{çok}$ ışının geldiği (çok kırıcı) ortamın, $n_{az}$ geçmeye çalıştığı (az kırıcı) ortamın kırılma indisidir. Oran 1'den küçük olduğu için bu bağıntı yalnızca **çok kırıcıdan az kırıcıya** giden ışın için anlamlıdır.

**Örnek 2.** Kırılma indisi $1{,}5$ olan camla hava arasındaki sınır açısının sinüsü kaçtır? Camın içinde yüzeye $45°$ ile gelen ışın havaya çıkar mı?

**Çözüm.**

1. $\sin \theta_s = \frac{1}{1{,}5} = \frac{2}{3} \approx 0{,}67$, yani $\theta_s \approx 41{,}8°$ (soru kökünde genellikle "yaklaşık $42°$" verilir).
2. $45° > 42°$: gelme açısı sınır açısından büyüktür. Işın havaya çıkmaz, **tam yansır**.

| Ortam (havaya göre) | Kırılma indisi | Sınır açısı |
|---|---|---|
| Su | $\frac{4}{3} \approx 1{,}33$ | yaklaşık $49°$ ($\sin \theta_s = 0{,}75$) |
| Cam | $1{,}5$ | yaklaşık $42°$ |
| Elmas | $2{,}42$ | yaklaşık $24°$ |

Tablodan kural: **indis farkı büyüdükçe sınır açısı küçülür**. Elmasın içine giren ışık, sınır açısı çok küçük olduğu için yüzeylerde defalarca tam yansır ve sonunda üst yüzlerden toplu hâlde çıkar; elmas bu yüzden ışıl ışıl parlar.

| Sınır açısı | |
|---|---|
| **Bağlıdır** | İki ortamın kırılma indislerine (oranlarına) |
| | Işığın rengine: mor ışığın indisi büyük olduğundan mor ışığın sınır açısı kırmızıdan **küçüktür** |
| **Bağlı değildir** | Işığın şiddetine, gelme açısına, ışık kaynağının ortamdaki derinliğine |

> **Tuzak:** "Havadan suya giden ışın da yeterince eğik gelirse tam yansır" demek. Az kırıcıdan çok kırıcıya giden ışın normale yaklaşır; kırılma açısı hep gelme açısından küçüktür ve $90°$'ye ulaşamaz. Bu yönde ışın **her zaman** karşı ortama geçer; sınır açısı ve tam yansıma yoktur.

## 3. Tam yansıma

Gelme açısı sınır açısını aştığında ışığın **tamamının**, iki ortamı ayıran yüzeyden ayna varmış gibi geri dönmesine **tam yansıma** denir. Yansıma kanunu geçerlidir: yansıma açısı gelme açısına eşittir. İki koşul birlikte gerekir:

1. Işık kırılma indisi **büyük** ortamdan **küçük** ortama gidiyor olmalı.
2. Gelme açısı **sınır açısından büyük** olmalı.

Suyla dolu bir deney tüpünün dibinden eğik bir lazer gönderirsen ışın tüpün yan duvarına sınır açısından büyük açıyla çarpar ve dışarı çıkamaz. Duvardan duvara sekerek tüpün öbür ucuna kadar ilerler.

![Karanlıkta eğik tutulmuş, suyla dolu bir deney tüpü yeşil parlıyor. Tüpün altında bir lazer var. Tüpün içinde ince yeşil ışık çizgileri bir yan duvardan öbürüne zikzak çizerek yukarı doğru ilerliyor.](gorsel/tyt-fizik/10-07-deney-tupu.jpg "Lazer ışığı tüpün duvarlarında tam yansıma yaparak zikzak çizer ve dışarı kaçmadan ilerler. Görsel: Tanver Hossain Refat, CC BY 4.0.")

Optik lifler (fiber kablolar) aynı fikirle çalışır: ince bir cam ya da plastik lifin içine giren ışık, lifin kenarlarında tam yansıyarak kilometrelerce taşınır. İnternet verisi ve doktorların vücudun içine bakmak için kullandığı endoskop bu yolla ışık taşır.

| | Aynada yansıma | Tam yansıma |
|---|---|---|
| Nerede olur? | Parlak bir yüzeyde, her gelme açısında | Çok kırıcıdan az kırıcıya geçişte, yalnızca $\theta > \theta_s$ iken |
| Işığın ne kadarı döner? | Bir kısmı (ayna ışığın bir kısmını soğurur) | Tamamı |
| Yansıma kanunu | Geçerli | Geçerli |

> **Tuzak:** Gelme açısı sınır açısına **eşit** olan ışını tam yansımış saymak. Eşitlikte ışın yüzeyi yalar ($r = 90°$); tam yansıma için gelme açısı sınır açısından **büyük** olmalıdır.

## 4. Yarım daire biçimli cam

TYT'de en sık görülen düzenek yarım daire (yarım silindir) biçimli camdır. Anahtar bilgi şudur: eğri yüzeyin normali her noktada **merkezden (O) geçer**. Bu yüzden eğri yüzeye, uzantısı merkezden geçecek biçimde gönderilen ışın yüzeye **dik** gelir ve kırılmadan cama girer. Merkeze gelen bu ışın düz yüzde ya kırılır ya tam yansır; yansırsa yine bir yarıçap boyunca ilerler ve eğri yüzden kırılmadan çıkar.

**Örnek 3.** Kırılma indisi $1{,}5$ olan yarım daire biçimli camın eğri yüzünden merkeze doğru iki ışın gönderiliyor. Biri düz yüze $30°$, öbürü $60°$ ile geliyor. Işınlar ne yapar?

**Çözüm.**

1. İki ışın da eğri yüze dik geldiği için girişte kırılmaz.
2. Sınır açısı yaklaşık $42°$'dir. $30° < 42°$: birinci ışın havaya çıkar. $\sin r = 1{,}5 \cdot \sin 30° = 0{,}75$, yani $r \approx 48{,}6°$; normalden uzaklaşır.
3. $60° > 42°$: ikinci ışın tam yansır. Yansıyan ışın normalin öbür yanında yine $60°$ yapar, bir yarıçap boyunca ilerler ve eğri yüzden kırılmadan çıkar.

![Düz yüzü üstte olan yarım daire biçimli mavi cam, merkezi O, O'dan geçen düşey kesikli normal. Sağ alttan gelen yeşil ışın O'ya normalle 30 derece yaparak geliyor ve havaya normalle 48,6 derece yaparak çıkıyor. Sol alttan gelen kırmızı ışın O'ya 60 derece ile geliyor, havaya çıkmadan sağ alta doğru yansıyor ve eğri yüzden doğrultusunu değiştirmeden çıkıyor.](gorsel/tyt-fizik/10-07-yarim-silindir.svg "Merkeze doğru gelen ışınlar eğri yüzde kırılmaz. 30 derecelik yeşil ışın havaya çıkar; 60 derecelik kırmızı ışın tam yansır ve aynı açıyla geri döner.")

> **Tuzak:** Işının eğri yüzden girerken ya da çıkarken kırıldığını çizmek. Yol yarıçap boyuncaysa yüzeye dik gelir; doğrultu değişmez. Kırılmanın ya da tam yansımanın olduğu tek yer **düz yüzdeki O noktasıdır**.

## 5. Görünür uzaklık

Berrak bir havuza kenardan bakınca dip yakın görünür; içine atlayan biri suyun beklediğinden derin olduğunu fark eder. Sebep kırılmadır. Dipteki bir taştan gözüne gelen ışınlar sudan havaya çıkarken normalden uzaklaşır. Beynin ışınların düz geldiğini varsayar ve taşı, kırılan ışınların **uzantılarının kesiştiği** yerde görür. Bu nokta gerçek yerden daha yukarıdadır.

Tersini de düşün: sudaki bir balık, havadaki bir kuşa bakıyor. Kuştan gelen ışınlar suya girerken normale yaklaşır; uzantıları kuşun gerçek yerinden daha yukarıda kesişir. Balık kuşu **olduğundan uzakta** görür.

![İki panel. Solda: havadan suya bakış. Suyun dibinde dolu sarı bir nokta, cisim. Ondan çıkan bir ışın yüzeyde normalden uzaklaşarak kırılıp sağ üstteki göze gidiyor; noktalı uzantısı geriye doğru uzatılınca cismin üstünde, içi boş bir görüntü noktasında kesişiyor. h gerçek derinlik, h' ondan kısa görünür derinlik. Sağda: sudan havaya bakış. Havadaki cisimden çıkan ışın suya girerken normale yaklaşıyor ve aşağıdaki göze gidiyor; uzantısı cismin üstünde bir görüntü noktasında kesişiyor. Burada h' gerçek yükseklik h'den uzun.](gorsel/tyt-fizik/10-07-gorunur-derinlik.svg "Gözlemci cismi, kırılan ışınların uzantılarının kesiştiği yerde görür. Havadan bakan suyun dibini yakın, sudan bakan havadaki cismi uzak görür.")

Cisme **tam yukarıdan (dik doğrultuda)** bakılıyorsa görünür uzaklık şöyle bulunur:

$$h' = h \cdot \frac{n_{gözlemci}}{n_{cisim}}$$

$h$ cismin yüzeye gerçek uzaklığı, $h'$ görünür uzaklığı, $n_{gözlemci}$ gözün bulunduğu ortamın, $n_{cisim}$ cismin bulunduğu ortamın kırılma indisidir. Uzaklıklar hep **ayırıcı yüzeyden** ölçülür.

**Örnek 4.** Derinliği $2$ m olan bir havuzun dibindeki bir para, tam yukarıdan bakan birine kaç m derinde görünür? ($n_{su} = \frac{4}{3}$, $n_{hava} = 1$)

**Çözüm.** Gözlemci havada, cisim suda: $h' = 2 \cdot \frac{1}{4/3} = 2 \cdot \frac{3}{4} = 1{,}5$ m. Para $0{,}5$ m yukarıda, daha sığda görünür.

**Örnek 5.** Su yüzeyinden $3$ m yukarıda duran bir martıya, tam altındaki bir balık bakıyor. Balık martıyı yüzeyden kaç m yukarıda görür?

**Çözüm.** Gözlemci suda, cisim havada: $h' = 3 \cdot \frac{4/3}{1} = 4$ m. Martı olduğundan $1$ m daha uzakta görünür.

| | Cisim çok kırıcı ortamda (havuzdaki para) | Cisim az kırıcı ortamda (havadaki martı) |
|---|---|---|
| Işınlar yüzeyde | Normalden uzaklaşır | Normale yaklaşır |
| Cisim nasıl görünür? | Daha yakın ($h' < h$) | Daha uzak ($h' > h$) |
| İndis farkı artarsa | Daha da yakın görünür | Daha da uzak görünür |

| Görünür uzaklık | |
|---|---|
| **Bağlıdır** | Cismin gerçek uzaklığına (derinlik artarsa görünür uzaklık da artar) |
| | Ortamların kırılma indislerine (fark büyüdükçe görünür ve gerçek uzaklık arasındaki fark büyür) |
| | Işığın rengine: kırmızı az kırılır; suyun içindeki kırmızı cisim mor cisme göre daha derinde (gerçeğe yakın) görünür |
| **Bağlı değildir** | Cismin büyüklüğüne, kütlesine, ışığın şiddetine |

> **Tuzak:** Görünür derinliği yalnızca "yakın görünür" diye ezberlemek. Hangi tarafın gözlemci olduğuna bak: cisim **çok kırıcı** ortamdaysa yakın, **az kırıcı** ortamdaysa uzak görünür. Kesrin payına gözlemcinin indisi yazılır.

## 6. Paralel yüzlü saydam ortamdan geçiş

Kalın bir cam masanın üstüne eğik bakınca camın altındaki çizgiler biraz kaymış görünür. Işık camın üst yüzünde normale yaklaşarak kırılır, alt yüzünde aynı miktarda normalden uzaklaşır. İki yüz paralel olduğu için camdan çıkan ışın, gelen ışınla **aynı açıyı** yapar: **gelen ışına paraleldir**, yalnızca yana kaymıştır. Bu kaymaya **paralel kayma** denir.

![Havada duran, kalınlığı d olan mavi dikdörtgen bir cam. Sol üstten gelen kırmızı ışın üst yüze alfa açısıyla geliyor, camın içinde normale yaklaşıp r açısıyla ilerliyor, alt yüzden yine alfa açısıyla çıkıyor. Gelen ışının kesikli uzantısı ile çıkan ışın birbirine paralel; aralarındaki dik uzaklık yeşil x ile gösterilmiş.](gorsel/tyt-fizik/10-07-paralel-kayma.svg "Çıkan ışın gelen ışına paraleldir. Kesikli çizgi ışının cam olmasaydı izleyeceği yoldur; aradaki dik uzaklık x paralel kaymadır.")

| Paralel kayma (x) | Ne olursa ne olur? |
|---|---|
| Camın kalınlığı (d) artarsa | Artar |
| Gelme açısı (α) artarsa | Artar; dik gelen ışında ($α = 0$) kayma olmaz |
| Camın kırılma indisi artarsa | Artar (ışın camda daha çok kırılır) |

> **Tuzak:** Çıkan ışının her durumda gelene paralel olduğunu sanmak. Paralellik için camın iki yanındaki ortam **aynı** olmalıdır (örneğin iki yanı da hava). Cam havayla su arasındaysa çıkan ışın gelen ışına paralel olmaz.

## ÖSYM tuzakları

> **Tam yansımayı her geçişte aramak.** Tam yansıma yalnızca indisi **büyük** ortamdan **küçük** ortama giden ışında olur. Havadan suya ya da camdan gelen ışın her zaman karşı ortama geçer.

> **Eşitlik durumunu karıştırmak.** Gelme açısı sınır açısına eşitse ışın yüzeyi yalar; sınır açısından **büyükse** tam yansır, **küçükse** normalden uzaklaşarak kırılır.

> **Sınır açısını ters ilişkilendirmek.** İndisler arasındaki fark büyüdükçe sınır açısı **küçülür**. Elmasın sınır açısı camınkinden, camınki suyunkinden küçüktür. Mor ışığın sınır açısı kırmızıdan küçüktür.

> **Yarım daire camda eğri yüzde kırılma çizmek.** Merkeze doğru giden ya da merkezden çıkan ışın eğri yüze dik gelir; doğrultu değiştirmez.

> **Görünür uzaklıkta kesri ters kurmak.** $h' = h \cdot \frac{n_{gözlemci}}{n_{cisim}}$. Sudaki cisim havadan $\frac{3}{4}$ katı, havadaki cisim sudan $\frac{4}{3}$ katı uzaklıkta görünür.

> **Paralel kaymayı sapma sanmak.** Paralel yüzlü camdan çıkan ışının doğrultusu değişmez (iki yanı aynı ortamsa); yalnızca yana kayar.

## Kendini dene

### Soru 1
Suyun içindeki bir ışık kaynağından çıkan ışın, su yüzeyine $60°$ gelme açısıyla geliyor. Su ile hava arasındaki sınır açısı yaklaşık $49°$'dir.

Bu ışın için aşağıdakilerden hangisi doğrudur?

A) Normale yaklaşarak havaya geçer.
B) Doğrultusunu değiştirmeden havaya geçer.
C) Normalden uzaklaşarak havaya geçer.
D) Su yüzeyini yalayarak ilerler.
E) Tamamı suya geri yansır.

**Cevap:** E
**Çözüm:** Işın çok kırıcı ortamdan (su) az kırıcı ortama (hava) gidiyor ve gelme açısı ($60°$) sınır açısından ($49°$) büyük. Bu iki koşul birlikte tam yansıma demektir; ışın $60°$ yansıma açısıyla suya döner. C, gelme açısı sınır açısından küçük olsaydı doğru olurdu. D, gelme açısı tam $49°$ olsaydı doğru olurdu. A, havadan suya geçişi anlatır. B yalnızca dik gelen ışın için geçerlidir.

### Soru 2
Derinliği $60$ cm olan su dolu bir akvaryumun dibindeki bir taşa tam yukarıdan bakılıyor.

Taş, su yüzeyinden kaç cm derinde görünür? ($n_{su} = \frac{4}{3}$, $n_{hava} = 1$)

A) 30
B) 40
C) 45
D) 60
E) 80

**Cevap:** C
**Çözüm:** Gözlemci havada, cisim suda: $h' = 60 \cdot \frac{1}{4/3} = 60 \cdot \frac{3}{4} = 45$ cm. Taş daha sığda görünür. E, kesri ters kurup $60 \cdot \frac{4}{3}$ hesaplar; bu sudan havadaki cisme bakış içindir. D, kırılmayı yok sayar. B, suyun indisi yerine camın indisini ($1{,}5$) kullanıp $60 \cdot \frac{2}{3}$ hesaplar. A, derinliği yarıya indirir; görünür derinlik gerçeğin yarısı değil, $\frac{3}{4}$'üdür.

### Soru 3
Aynı renkteki ışık için havaya göre sınır açısı camda $42°$, elmasta $24°$'dir.

I. Elmasın kırılma indisi camınkinden büyüktür.
II. Elmasın içinde yüzeye $30°$ ile gelen ışın tam yansır.
III. Camın içinde yüzeye $30°$ ile gelen ışın tam yansır.

yargılarından hangileri doğrudur?

A) Yalnız I
B) Yalnız II
C) I ve II
D) II ve III
E) I, II ve III

**Cevap:** C
**Çözüm:** $\sin \theta_s = \frac{1}{n}$: sınır açısı küçük olan maddenin indisi büyüktür; elmasın indisi camınkinden büyüktür (I doğru). Elmasta $30° > 24°$ olduğundan ışın tam yansır (II doğru). Camda $30° < 42°$ olduğundan ışın tam yansımaz, normalden uzaklaşarak havaya çıkar (III yanlış). E, III'teki karşılaştırmayı ters yapar. B, sınır açısı ile indis arasındaki ters ilişkiyi kuramaz.

## Özet kartı

- Çok kırıcıdan az kırıcıya giden ışın **normalden uzaklaşır**. Kırılma açısını $90°$ yapan gelme açısı **sınır açısıdır**: $\sin \theta_s = \frac{n_{az}}{n_{çok}}$.
- Gelme açısı sınır açısından küçükse ışın kırılarak geçer, eşitse yüzeyi yalar, **büyükse tam yansır** (ışığın tamamı geri döner).
- İndis farkı büyüdükçe sınır açısı küçülür (su ~$49°$, cam ~$42°$, elmas ~$24°$). Az kırıcıdan çok kırıcıya giden ışında tam yansıma olmaz.
- Yarım daire camda merkeze yönelen ışın eğri yüzde kırılmaz; karar düz yüzdeki O noktasında verilir.
- Görünür uzaklık (dik bakış): $h' = h \cdot \frac{n_{gözlemci}}{n_{cisim}}$. Sudaki cisim havadan yakın, havadaki cisim sudan uzak görünür.
- Paralel yüzlü camdan çıkan ışın gelene paraleldir (iki yanı aynı ortamsa); kayma kalınlık, gelme açısı ve indisle artar.

## Sonraki adım

Alıştırmaya geç (aşağıdaki düğme). 12 soruda tam yansımanın koşullarını, sınır açısını indisten ve grafikten bulmayı, yarım daire camda ışının yolunu, havuz ve kuş-balık örnekleriyle görünür uzaklığı, paralel yüzlü cam düzeneğini çalışacaksın. Her soruda önce ışığın **hangi ortamdan hangi ortama** gittiğini yaz.
