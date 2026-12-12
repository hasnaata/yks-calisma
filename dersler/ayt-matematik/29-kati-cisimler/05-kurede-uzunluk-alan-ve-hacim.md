---
baslik: Kürede Uzunluk, Alan ve Hacim
ders: ayt-matematik
sure: 25 dk
kaynak: MEBİ Konu Özeti ef71321b9e
guncelleme: 2026-12-12
---
# Kürede Uzunluk, Alan ve Hacim

<div class="giris" dir="rtl" lang="ar">

**الدرس ده عن إيه؟** عن الكرة (küre): كل النقط اللي على نفس البُعد من نقطة ثابتة هي المركز (merkez)، والبُعد ده هو نص القطر (yarıçap).

- هتعرف إن أي مستوى بيقطع الكرة بيعمل دايرة (küre çemberi)، وإن أكبرهم هي اللي بتعدّي بالمركز (büyük çember).
- هتتعلم تحسب مساحة سطح الكرة (alan) وحجمها (hacim)، وكمان نص الكرة (yarım küre).
- هتشوف إزاي نص دايرة (yarım daire) لما تلف حوالين قطرها بتعمل كرة، وإزاي حجم المخروط (koni) والكرة والأسطوانة (silindir) بيبقوا بنسبة ١ : ٢ : ٣.

**ليه مهم؟** أسئلة الكرة في AYT بتيجي في الأجسام الصلبة (katı cisimler): مقطع الكرة، صهر كرة كبيرة لكرات صغيرة، ومية بتعلى في وعاء لما تحط فيه كرة.

ده آخر درس في الموضوع، ومعاك فيه أمثلة محلولة خطوة بخطوة. يلا نكمّل.

</div>

**Bu dersin sonunda:** kürenin bir düzlemle kesitini, yüzey alanını ve hacmini hesaplayabilecek; eritme, su yükselmesi ve silindir–koni–küre karşılaştırması sorularını çözebileceksin.

> **AYT'de yeri:** Katı cisimler sorularında küre üç kalıpta gelir: "Küre, merkezden $d$ uzaklıktaki düzlemle kesiliyor; kesitin alanı kaçtır?", "Büyük bir küre eritilip küçük kürelere dökülüyor; kaç küre elde edilir?" ve "Su dolu silindire bir bilye bırakılıyor; su kaç birim yükselir?". Hepsinin anahtarı $4\pi r^2$ ve $\frac{4}{3}\pi r^3$ formülleridir.

## Önce hatırla

<details><summary>Koninin hacminden: Taban yarıçapı 3 cm, yüksekliği 4 cm olan dik dairesel koninin hacmi kaç santimetreküptür?</summary>
$V = \frac{1}{3} \cdot \pi r^2 \cdot h = \frac{1}{3} \cdot \pi \cdot 9 \cdot 4 = 12\pi$ santimetreküp.
</details>

<details><summary>Koninin hacminden: Taban yarıçapları ve yükseklikleri eşit olan bir silindirin hacmi, koninin hacminin kaç katıdır?</summary>
Silindir $\pi r^2 h$, koni $\frac{1}{3}\pi r^2 h$ olduğundan silindir koninin **3 katıdır**. Bu derste bu ikisine kürenin de nasıl eklendiğini göreceksin.
</details>

## Küre ve elemanları

Bir topu, bir bilyeyi ya da bir portakalı düşün. Yüzeyindeki her nokta, tam ortadaki bir noktaya aynı uzaklıktadır.

Uzayda sabit bir $O$ noktasına eşit uzaklıktaki noktaların hepsi **küre yüzeyini** oluşturur. Bu yüzeyin sınırladığı katı cisme **küre** denir.

- Sabit $O$ noktası kürenin **merkezidir**.
- Merkez ile yüzey arasındaki sabit uzaklık **yarıçap uzunluğudur**. Yüzeyde bir $A$ noktası alınırsa $[OA]$ yarıçap, $|OA| = r$ yarıçap uzunluğudur.
- Merkezden geçen ve iki ucu yüzeyde olan doğru parçası **çaptır**; uzunluğu $2r$'dir.

![Mavi bir küre. Merkez O'dan yüzeydeki A noktasına kırmızı r yarıçapı çizilmiş. Merkezden geçen yeşil yatay çember büyük çember, üst tarafta daha küçük sarı yatay çember küre çemberi olarak etiketlenmiş.](gorsel/ayt-matematik/29-05-elemanlar.svg "Yeşil çember merkezden geçer, bu yüzden en büyük kesittir. Sarı çember merkezden geçmez, yarıçapı r'den küçüktür.")

## Küre çemberi ve büyük çember

**Örnek.** Yarıçapı $10$ cm olan bir küre, merkezden $6$ cm uzaklıktaki bir düzlemle kesiliyor. Kesitin yarıçapı ve alanı kaçtır?

Merkez $O$'dan düzleme dik inen dikmenin ayağı $H$, kesit çemberinin merkezidir. Kesit çemberi üzerinde bir $P$ noktası al: $|OP| = 10$ (kürenin yarıçapı), $|OH| = 6$ ve $OHP$ üçgeni $H$'de diktir. Pisagor bağıntısından:

$$|HP|^2 = 10^2 - 6^2 = 100 - 36 = 64 \quad\Rightarrow\quad |HP| = 8$$

Kesitin yarıçapı $8$ cm, alanı $\pi \cdot 8^2 = 64\pi$ santimetrekaredir.

![Önden görülen mavi küre ve onu yatay kesen kesikli bir düzlem. Kesit sarı bir elips olarak görünüyor. Merkez O'dan kesitin merkezi H'ye dik d doğru parçası, H'den kesit üzerindeki P'ye r' doğru parçası ve O'dan P'ye kırmızı r doğru parçası bir dik üçgen oluşturuyor.](gorsel/ayt-matematik/29-05-kesit.svg "OHP dik üçgenine bak: hipotenüs kürenin yarıçapı r, dik kenarlar d ve kesitin yarıçapı r'. Şekil r = 10, d = 6, r' = 8 ölçüleriyle çizildi.")

**Kural.** Küre yüzeyi bir düzlemle kesilirse ara kesit bir **çemberdir**; bu çembere **küre çemberi** denir. Kesitin içi bir dairedir. Yarıçapı $r$ olan küre, merkezden $d$ uzaklıktaki bir düzlemle kesilirse kesitin yarıçapı $r'$:

$$r'^2 = r^2 - d^2$$

| Düzlemin merkeze uzaklığı | Kesit |
|---|---|
| $d = 0$ (düzlem merkezden geçer) | **Büyük çember**: yarıçapı $r$, en büyük kesit |
| $0 < d < r$ | Küre çemberi: yarıçapı $r' < r$ |
| $d = r$ | Düzlem küreye tek noktada değer (teğet düzlem) |
| $d > r$ | Düzlem küreyi kesmez |

Düzlem merkezden uzaklaştıkça kesit küçülür. Büyük çemberin çevresi $2\pi r$, sınırladığı dairenin (büyük dairenin) alanı $\pi r^2$'dir. Bir küreyi merkezinden geçen düzlem iki eş **yarım küreye** ayırır.

## Kürenin alanı

**Örnek.** Yarıçapı $7$ cm olan bir topun yüzeyini kaplamak için kaç santimetrekare kumaş gerekir?

$$A = 4 \cdot \pi \cdot 7^2 = 4 \cdot 49\pi = 196\pi \text{ cm}^2$$

**Kural.** Yarıçapı $r$ olan kürenin yüzey alanı

$$A = 4\pi r^2$$

dir. Bunu şöyle aklında tut: kürenin yüzeyi, **4 büyük dairenin** alanı kadardır ($4 \cdot \pi r^2$). Çap $2r$ verilirse önce yarıçapa geç.

**Yarım küre.** İçi dolu bir yarım kürenin iki yüzü vardır: kubbe biçimindeki eğri yüzey (kürenin yarısı) ve düz taban (bir büyük daire).

**Örnek.** Yarıçapı $4$ cm olan dolu bir yarım kürenin bütün yüzeyi boyanacak. Eğri yüzey $\frac{1}{2} \cdot 4\pi \cdot 16 = 32\pi$, taban $\pi \cdot 16 = 16\pi$; toplam $48\pi$ santimetrekare.

| Yüzey | Alan |
|---|---|
| Kürenin tamamı | $4\pi r^2$ |
| Yarım kürenin eğri yüzeyi | $2\pi r^2$ |
| Dolu yarım kürenin bütün yüzeyi | $2\pi r^2 + \pi r^2 = 3\pi r^2$ |

## Kürenin hacmi

**Örnek.** Yarıçapı $3$ cm olan bir bilyenin hacmi:

$$V = \frac{4}{3} \cdot \pi \cdot 3^3 = \frac{4}{3} \cdot 27\pi = 36\pi \text{ cm}^3$$

**Kural.** Yarıçapı $r$ olan kürenin hacmi

$$V = \frac{4}{3}\pi r^3$$

tür. Yarım kürenin hacmi bunun yarısıdır: $\frac{2}{3}\pi r^3$. Örneğin yarıçapı $4$ cm olan yarım kürenin hacmi $\frac{2}{3} \cdot \pi \cdot 64 = \frac{128\pi}{3}$ santimetreküptür.

Örnekteki bilyenin yüzey alanı da $4\pi \cdot 9 = 36\pi$ çıkar. Bu yalnızca $r = 3$ için olan bir rastlantıdır; alan birim kare, hacim birim küp ile ölçülür. Formülleri karıştırırsan bu sayıda hatanı fark etmezsin: kontrol için başka bir $r$ dene.

## Dönel cisim olarak küre

Bir **yarım daire**, çapı etrafında $360^\circ$ döndürülürse taradığı bölge bir küredir. Yarım dairenin yarıçapı, kürenin yarıçapı olur; çap ise dönme eksenidir.

![Dikey bir dönme ekseni ve ekseni çap olarak kullanan mavi yarım daire. Yarım dairenin merkezi O, yarıçapı kırmızı r. Ekseni çevreleyen kırmızı ok 360° dönmeyi gösteriyor; kesikli çizgiler oluşan kürenin öbür yarısını gösteriyor.](gorsel/ayt-matematik/29-05-donel.svg "Yarım dairenin düz kenarı eksenin üzerindedir. Dönme sırasında yay, kürenin yüzeyini tarar.")

Aynı düşünceyle bir **çeyrek daire**, sınırlayan yarıçaplarından biri etrafında $360^\circ$ döndürülürse **yarım küre** oluşur. Soruda dönel cisim varsa önce hangi kenarın eksende olduğuna bak, sonra cismin adını koy.

## Koni, küre, silindir: 1 : 2 : 3

Yarıçapı $r$ olan bir küre, taban yarıçapı $r$ ve yüksekliği $2r$ olan bir silindirin içine tam sığar: tabana, kapağa ve yan yüzeye değer. Aynı ölçülerdeki koniyle birlikte hacimleri hesapla:

| Cisim | Hacim | $r = 1$ için |
|---|---|---|
| Koni (taban $r$, yükseklik $2r$) | $\frac{1}{3} \cdot \pi r^2 \cdot 2r = \frac{2}{3}\pi r^3$ | $\frac{2}{3}\pi$ |
| Küre (yarıçap $r$) | $\frac{4}{3}\pi r^3$ | $\frac{4}{3}\pi$ |
| Silindir (taban $r$, yükseklik $2r$) | $\pi r^2 \cdot 2r = 2\pi r^3$ | $2\pi$ |

Hacimler $\frac{2}{3} : \frac{4}{3} : 2$, yani **$1 : 2 : 3$** oranındadır. Küre, içine tam sığdığı silindirin $\frac{2}{3}$'üdür; silindirde kürenin dışında kalan boşluk, koninin hacmi kadardır.

![Yan yana üç cisim: taban yarıçapı r ve yüksekliği 2r olan koni, yarıçapı r olan küre, taban yarıçapı r ve yüksekliği 2r olan silindir. Altlarında hacim payı 1, 2 ve 3 yazıyor.](gorsel/ayt-matematik/29-05-arsimet.svg "Üç cismin genişliği de 2r, yüksekliği de 2r. Hacimleri 1, 2, 3 oranında artar.")

Bu ilişkiyi ve kürenin alan ile hacim formüllerini ilk kanıtlayan **Arşimet**'tir. Alan için de benzer bir eşitlik vardır: silindirin yanal alanı $2\pi r \cdot 2r = 4\pi r^2$, yani kürenin yüzey alanına eşittir.

## Büyütme, eritme ve su yükselmesi

**Yarıçap $k$ katına çıkarsa** alan $k^2$, hacim $k^3$ katına çıkar; çünkü alan formülünde $r^2$, hacim formülünde $r^3$ vardır. İki kürenin yarıçapları oranı $\frac{2}{3}$ ise alanları oranı $\frac{4}{9}$, hacimleri oranı $\frac{8}{27}$'dir.

**Örnek (eritme).** Yarıçapı $6$ cm olan metal bir küre eritilip yarıçapı $2$ cm olan kürelere dökülüyor. Eritmede hacim korunur:

$$n \cdot \frac{4}{3}\pi \cdot 2^3 = \frac{4}{3}\pi \cdot 6^3 \quad\Rightarrow\quad n = \frac{216}{8} = 27$$

$27$ küre elde edilir. Yüzey alanı ise korunmaz: büyük küre $4\pi \cdot 36 = 144\pi$, küçüklerin toplamı $27 \cdot 4\pi \cdot 4 = 432\pi$, yani 3 katı.

**Örnek (su yükselmesi).** Taban yarıçapı $6$ cm olan silindir biçimindeki bir kapta su var. Yarıçapı $3$ cm olan bir bilye kaba bırakılıyor ve tamamen suya batıyor. Yükselen suyun hacmi bilyenin hacmine eşittir:

$$\pi \cdot 6^2 \cdot \Delta h = \frac{4}{3}\pi \cdot 3^3 \quad\Rightarrow\quad 36\pi \cdot \Delta h = 36\pi \quad\Rightarrow\quad \Delta h = 1 \text{ cm}$$

**Kural.** Eritme ve doldurma sorularında **hacim** eşitlenir. Batan cisim, kendi hacmi kadar suyun yerini alır; su yükselmesi = cismin hacmi ÷ kabın taban alanı.

## ÖSYM tuzakları

> **Çapı yarıçap sanmak:** "Çapı 10 cm olan küre" ise $r = 5$'tir. Formüle $10$ koyan, hacimde gerçek sonucun $2^3 = 8$ katını bulur.

> **Alan ile hacim formülünü karıştırmak:** Alan $4\pi r^2$ (kare), hacim $\frac{4}{3}\pi r^3$ (küp). $\frac{4}{3}$ katsayısı yalnızca hacimdedir.

> **Kesitte toplamak:** Kesitin yarıçapı $r'^2 = r^2 - d^2$ ile bulunur; $r$ hipotenüstür. $r^2 + d^2$ yazan, kesiti küreden büyük bulur.

> **Dolu yarım kürede tabanı unutmak:** Bütün yüzey $3\pi r^2$'dir. Yalnızca $2\pi r^2$ yazan tabanı, $4\pi r^2$ yazan da yarıya bölmeyi atlamıştır.

> **Eritmede alanın korunduğunu sanmak:** Eritme hacmi korur. Küçük kürelerin toplam alanı büyük kürenin alanından **fazladır**.

> **Yarıçap artışında doğrusal düşünmek:** Yarıçap 2 katına çıkınca hacim 2 değil $2^3 = 8$ katına çıkar.

## Kendini dene

### Soru 1
Yarıçapı $13$ cm olan bir küre, merkezinden $12$ cm uzaklıktaki bir düzlemle kesiliyor. Oluşan kesitin alanı kaç santimetrekaredir?

A) $10\pi$
B) $25\pi$
C) $144\pi$
D) $169\pi$
E) $313\pi$

**Cevap:** B
**Çözüm:** $r'^2 = 13^2 - 12^2 = 169 - 144 = 25$, kesit alanı $\pi r'^2 = 25\pi$. $10\pi$ kesitin çevresidir; $169\pi$ büyük dairenin alanı, $313\pi$ ise karelerin toplanmasıyla bulunur.

### Soru 2
Yüzey alanı $100\pi$ birimkare olan kürenin hacmi kaç birimküptür?

A) $100\pi$
B) $\frac{500\pi}{3}$
C) $250\pi$
D) $500\pi$
E) $\frac{4000\pi}{3}$

**Cevap:** B
**Çözüm:** $4\pi r^2 = 100\pi$ ise $r^2 = 25$, $r = 5$. $V = \frac{4}{3}\pi \cdot 125 = \frac{500\pi}{3}$. $\frac{4}{3}$ yerine $4$ alan $500\pi$, alanı $\pi r^2$ sanıp $r = 10$ bulan $\frac{4000\pi}{3}$, silindir gibi $2\pi r^3$ hesaplayan $250\pi$ bulur.

### Soru 3
Bir balonun yarıçapı şişirilerek $\%50$ artırılıyor. Balonun hacmi yüzde kaç artar?

A) $50$
B) $125$
C) $150$
D) $237{,}5$
E) $337{,}5$

**Cevap:** D
**Çözüm:** Yarıçap $1{,}5$ katına çıkar, hacim $1{,}5^3 = 3{,}375$ katına çıkar. Artış $3{,}375 - 1 = 2{,}375$, yani $\%237{,}5$. $337{,}5$ artışı değil yeni hacmin yüzdesini verir; $125$ alan artışıdır ($1{,}5^2 - 1$); $50$ doğrusal düşünmektir.

## Özet kartı

- Küre: merkezden $r$ uzaklıktaki noktalar; çap $2r$.
- Kesit: $r'^2 = r^2 - d^2$. $d = 0$ ise büyük çember (yarıçapı $r$).
- Alan $4\pi r^2$ (4 büyük daire); dolu yarım kürenin bütün yüzeyi $3\pi r^2$.
- Hacim $\frac{4}{3}\pi r^3$; yarım küre $\frac{2}{3}\pi r^3$.
- Yarım daire çapı etrafında döndürülünce küre oluşur. Koni : küre : silindir ($r$, $2r$) $= 1 : 2 : 3$.
- Eritme ve su yükselmesinde hacim eşitlenir; yarıçap $k$ katı olursa alan $k^2$, hacim $k^3$ katı.

## Sonraki adım

Alıştırmaya geç (aşağıdaki düğme). Bu ders AYT Matematik derslerinin sonuncusu. Sırada deneme sınavları var: konu dağılımı gerçek sınavdaki gibi, süre tutarak çöz ve yanlış yaptığın konunun dersine geri dön.
