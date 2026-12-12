---
baslik: Çemberde Teğet, Kiriş, Çap, Yay ve Kesen
ders: ayt-matematik
sure: 20 dk
kaynak: MEBİ Konu Özeti d0f9fedc49
guncelleme: 2026-12-12
---
# Çemberde Teğet, Kiriş, Çap, Yay ve Kesen

<div class="giris" dir="rtl" lang="ar">

**الدرس ده عن إيه؟** عن الدايرة (çember) وأجزائها الأساسية: المركز (merkez)، نص القطر (yarıçap)، الوتر (kiriş)، القطر (çap)، القوس (yay)، والمستقيم اللي بيقطعها (kesen) أو بيلمسها (teğet).

- هتعرف إن القطر هو أطول وتر في الدايرة وطوله ضعف نص القطر.
- هتتعلم تفرّق بين قياس القوس بالدرجات وطوله، وإن الدايرة كلها ٣٦٠ درجة والقطر بيقسمها لقوسين كل واحد ١٨٠ درجة.
- هتقارن بُعد المستقيم عن المركز بنص القطر، وتعرف منها المستقيم بيقطع الدايرة في نقطتين ولا بيلمسها ولا مش بيقابلها خالص، وإن نص القطر عمودي على المماس عند نقطة التلامس.

**ليه مهم؟** كل أسئلة الدايرة في AYT بعد كده مبنية على الأسماء والقواعد دي.

الدرس قصير وواضح، والرسومات هتساعدك تثبّت كل اسم في مكانه.

</div>

**Bu dersin sonunda:** çemberin merkez, yarıçap, kiriş, çap, yay, teğet ve kesen elemanlarını şekil üzerinde adlandırabilecek, bir doğrunun çembere göre durumunu merkez uzaklığından bulabilecek ve yay ölçüleriyle işlem yapabileceksin.

> **AYT'de yeri:** Çember ve daire sorularının hepsi bu dersteki adlara dayanır. Doğrudan gelen kalıplar: "doğru çemberi kaç noktada keser?", "teğet ile yarıçap arasındaki açı", "çapın ayırdığı yaylar" ve "kiriş uzunluğu en çok kaç olabilir?". Geometri testinde genellikle çember sorusunun ilk adımıdır.

## Önce hatırla

<details><summary>Temel dönüşümlerin bileşkelerinden: $A(2, 3)$ noktasının önce x eksenine göre simetriği alınıp sonra 1 birim sola ötelenirse hangi nokta elde edilir?</summary>
x eksenine göre simetri: $(2, -3)$. 1 birim sola: $(1, -3)$. İkinci dönüşüm birincinin görüntüsüne uygulanır.
</details>

<details><summary>Temel dönüşümlerin bileşkelerinden: Bir üçgene ötelemeli dönme uygulanırsa kenar uzunlukları ve açıları değişir mi?</summary>
Değişmez. Ötelemeli dönmede iki nokta arasındaki uzaklık ve açıların ölçüleri aynı kalır; köşelerin dolanma yönü de korunur. Yalnızca ötelemeli simetride dolanma yönü ters döner.
</details>

## Çember, merkez ve yarıçap

Pergelin sivri ucunu kâğıda batırıp kalemli ucunu bir tur döndürdüğünde çizdiğin her nokta, sivri uca **aynı uzaklıktadır**.

**Tanım.** Düzlemde sabit bir noktaya eşit uzaklıktaki noktaların kümesine **çember** denir. Sabit noktaya çemberin **merkezi**, merkezi çember üzerindeki bir noktaya birleştiren doğru parçasına **yarıçap**, bu parçanın uzunluğuna **yarıçap uzunluğu** ($r$) denir. Merkezi $O$ olan çembere "$O$ merkezli çember" denir.

Çember yalnızca bu eğri çizgidir. Çember ile iç bölgesinin birleşimine **daire** denir: çember bir bilezik, daire bir madeni para gibidir.

## Kiriş ve çap

**Örnek.** Yarıçapı 6 cm olan bir çemberde iki ucu da çember üzerinde olan bir doğru parçası en çok kaç cm olabilir?

Böyle bir doğru parçası $[KL]$ olsun. $O$ merkezden $K$ ve $L$'ye yarıçaplar çiz. $KOL$ üçgeninde (üçgen eşitsizliği) $|KL| \le |OK| + |OL| = 6 + 6 = 12$. Eşitlik ancak $O$, $[KL]$ üzerindeyse olur. Yani en uzun parça **merkezden geçen** parçadır ve uzunluğu 12 cm'dir.

![O merkezli çember: mavi [OA] yarıçapı r ile işaretli, merkezden geçen yeşil [BC] çapı ve merkezden geçmeyen kırmızı [KL] kirişi.](gorsel/ayt-matematik/25-01-elemanlar.svg "Yeşil çap merkezden geçer ve en uzun kiriştir. Kırmızı kiriş merkezden geçmediği için daha kısadır.")

**Kural.**

- Çember üzerindeki iki noktayı birleştiren doğru parçasına **kiriş** denir.
- Merkezden geçen kirişe **çap** denir. Çap uzunluğu $|BC| = 2r$'dir.
- Çap, çemberin **en uzun** kirişidir: her kiriş için $0 < |KL| \le 2r$. Eşitlik yalnızca çapta olur.

Çember üzerindeki farklı iki nokta tek bir kiriş belirler.

## Yay

Çember üzerindeki iki nokta, çemberi iki parçaya ayırır; her parçaya **yay** denir.

![Solda O merkezli çemberde A ve B noktaları arasında sarı küçük yay AB, C noktasından geçen mavi büyük yay ACB. Sağda [AB] çapı çemberi üstte K noktasını, altta L noktasını içeren iki 180 derecelik yaya ayırıyor.](gorsel/ayt-matematik/25-01-yay.svg "Solda: iki harfle yazılan küçük yay, üç harfle yazılan büyük yay. Sağda: çap çemberi iki eş yaya böler.")

| Gösterim | Anlamı |
|---|---|
| $\overset{\frown}{AB}$ | $A$ ile $B$ arasındaki (küçük) yay |
| $\overset{\frown}{ACB}$ | $A$'dan $C$ üzerinden $B$'ye giden yay |
| $m(\overset{\frown}{AB})$ | $AB$ yayının **ölçüsü** (derece) |
| $\lvert\overset{\frown}{AB}\rvert$ | $AB$ yayının **uzunluğu** (cm, birim) |

Yayın ölçüsü, yayın uçlarını merkeze birleştiren iki yarıçap arasındaki açının ölçüsüdür (bunu merkez açı dersinde ayrıntılı göreceksin). Yayın uzunluğu ise yayın üzerinde yürünen yoldur. Ölçü ile uzunluğu karıştırma: aynı $90^\circ$'lik yay, büyük çemberde uzun, küçük çemberde kısadır.

**Örnek.** Bir çemberde $m(\overset{\frown}{AB}) = 100^\circ$ ise $m(\overset{\frown}{ACB})$ kaçtır? İki yay birlikte bütün çemberi oluşturur: $360^\circ - 100^\circ = 260^\circ$.

**Kural.**

- Bir çemberin tamamının ölçüsü $360^\circ$'dir: $m(\overset{\frown}{AB}) + m(\overset{\frown}{ACB}) = 360^\circ$.
- Çap, çemberi ölçüleri eşit iki yaya ayırır. $[AB]$ çap ise $m(\overset{\frown}{AKB}) = m(\overset{\frown}{ALB}) = 180^\circ$.

## Bir doğru ile bir çemberin durumları

$O$ merkezli, $r$ yarıçaplı çember ile bir $d$ doğrusu verilsin. $O$'dan $d$'ye inen dikmenin uzunluğu $h$ olsun.

**Örnek.** Yarıçapı 5 olan çemberin merkezine uzaklıkları 3, 5 ve 7 olan üç doğru düşün.

- $h = 3$: doğru merkeze yarıçaptan yakın, çemberin içinden geçer ve çemberi **iki noktada** keser.
- $h = 5$: doğru çembere yalnızca **bir noktada** değer.
- $h = 7$: doğru çemberin tamamen dışında kalır, **ortak nokta yoktur**.

![Aynı çember ve üç doğru. Solda merkeze uzaklık h yarıçaptan küçük, doğru çemberi iki noktada kesiyor. Ortada h yarıçapa eşit, doğru çembere tek noktada değiyor. Sağda h yarıçaptan büyük, doğru çemberi kesmiyor.](gorsel/ayt-matematik/25-01-durumlar.svg "Kırmızı kesikli h ile yeşil r'yi karşılaştır: h küçükse kesen, eşitse teğet, büyükse ortak nokta yok.")

**Kural.**

| Karşılaştırma | Durum | Ortak nokta |
|---|---|---|
| $h < r$ | Doğru çemberi iki noktada keser; doğruya **kesen** denir. | 2 |
| $h = r$ | Doğru çembere **teğettir**; ortak noktaya **değme noktası** denir. | 1 |
| $h > r$ | Doğru çemberi kesmez. | 0 |

Kesen doğrunun çember içinde kalan parçası bir kiriştir. Merkezden geçen kesen, çapı içerir.

**Analitik düzlemde örnek.** Merkezi $M(3, 2)$, yarıçapı 2 olan çember için x eksenine uzaklık $h = 2 = r$: x ekseni çembere teğettir. y eksenine uzaklık $h = 3 > 2$: y ekseni çemberi kesmez. $x = 4$ doğrusuna uzaklık $h = \lvert 4 - 3\rvert = 1 < 2$: bu doğru çemberi iki noktada keser.

## Teğet ve yarıçap

**Örnek.** $O$ merkezli, yarıçapı 5 olan çembere $T$ noktasında teğet olan doğru üzerinde $|PT| = 12$ olacak biçimde bir $P$ noktası alınıyor. $|OP|$ kaçtır?

![O merkezli çember, T noktasında teğet olan mavi doğru, [OT] yarıçapı 5, [PT] 12; T noktasında dik açı işareti, O ile P kesikli çizgiyle birleştirilmiş.](gorsel/ayt-matematik/25-01-teget.svg "Değme noktasına çizilen yarıçap teğete diktir; OTP dik üçgeni oluşur.")

Teğete değme noktasından çizilen yarıçap teğete **diktir**: teğet üzerindeki her nokta çemberin dışındadır, merkeze en yakın nokta $T$'dir ve bir noktadan doğruya en kısa yol dikmedir. Bu yüzden $OTP$ dik üçgendir:

$$|OP|^2 = 5^2 + 12^2 = 169, \qquad |OP| = 13.$$

**Kural.** Çembere $T$ noktasında teğet olan doğru, $[OT]$ yarıçapına $T$ noktasında diktir. Teğet sorularında ilk iş, değme noktasına yarıçapı çizip dik açıyı görmektir.

![Eski bir gravür: pergeli tepesinden tutan bir el; pergelin bir ucu kâğıda batırılmış, öbür ucu çember çiziyor. Çember yandan bakıldığı için basık görünüyor.](gorsel/ayt-matematik/25-01-pergel.jpg "Pergelin iki ucu arasındaki açıklık yarıçaptır; sabit ucun battığı nokta merkezdir. Çember, eğik bakıldığı için basık görünür.")

## ÖSYM tuzakları

> **Çapı en uzun kiriş olarak görmemek:** Yarıçapı $r$ olan çemberde $2r$'den uzun kiriş yoktur. "Kiriş uzunluğu en çok kaç olabilir?" sorusunun cevabı çaptır.

> **Yarıçap ile çapı karıştırmak:** Soruda çap verildiyse yarıçap yarısıdır. $h$ ile karşılaştırılan, **yarıçap**tır.

> **Yay ölçüsü ile yay uzunluğunu karıştırmak:** $m(\overset{\frown}{AB})$ derecedir; $\lvert\overset{\frown}{AB}\rvert$ uzunluktur. Bütün çemberin ölçüsü her çemberde $360^\circ$'dir, uzunluğu ise yarıçapa bağlıdır.

> **$h = r$ durumunu kesen saymak:** Doğru merkezden yarıçap kadar uzaktaysa tek ortak nokta vardır; doğru teğettir.

> **Teğetteki dik açıyı görmemek:** Değme noktasına yarıçap çizilmeden teğet sorusu çözülmez. Dik açı her zaman **değme noktasındadır**.

## Kendini dene

### Soru 1
Yarıçapı 6 olan bir çemberin merkezine uzaklığı $h$ olan bir $d$ doğrusu, çemberi kesmiyor.

Buna göre $h$ aşağıdakilerden hangisi olabilir?

A) 0
B) 3
C) 5
D) 6
E) 8

**Cevap:** E
**Çözüm:** Doğrunun çemberle ortak noktası olmaması için $h > r = 6$ olmalı; seçeneklerde yalnızca 8 var. $h = 6$ teğet, $h < 6$ kesen olur; $h = 0$ ise doğru merkezden geçer ve bir çapı içerir.

### Soru 2
Bir çemberde $m(\overset{\frown}{AB}) = 140^\circ$ olan küçük yay veriliyor. $C$ noktası büyük yay üzerindedir.

Buna göre $m(\overset{\frown}{ACB})$ kaç derecedir?

A) 40
B) 70
C) 180
D) 220
E) 320

**Cevap:** D
**Çözüm:** İki yay birlikte çemberin tamamını oluşturur: $m(\overset{\frown}{ACB}) = 360^\circ - 140^\circ = 220^\circ$. 40, $180^\circ$'den çıkarmak; 320, $40^\circ$'yi $360^\circ$'den çıkarmaktır.

### Soru 3
Yarıçapı 5 cm olan bir çemberde $[KL]$ bir kiriştir ve çap **değildir**.

$|KL|$ bir tam sayı olduğuna göre en çok kaç cm olabilir?

A) 5
B) 8
C) 9
D) 10
E) 11

**Cevap:** C
**Çözüm:** Çap, en uzun kiriştir: $|KL| \le 2 \cdot 5 = 10$. Eşitlik yalnızca çapta olur, $[KL]$ çap olmadığı için $|KL| < 10$; en büyük tam sayı 9'dur. 10, "çap değildir" koşulunu atlamak; 5 ise yarıçapı kiriş sınırı sanmaktır.

## Özet kartı

- Çember: merkeze eşit uzaklıktaki noktalar; yarıçap $r$, daire = çember + iç bölge.
- Kiriş: çember üzerindeki iki noktayı birleştirir; çap merkezden geçen kiriştir, $2r$, en uzun kiriştir.
- Yay: $m(\overset{\frown}{AB}) + m(\overset{\frown}{ACB}) = 360^\circ$; çap iki $180^\circ$'lik yay ayırır.
- Ölçü derece, uzunluk birimdir; karıştırma.
- $h < r$ kesen (2 nokta), $h = r$ teğet (1 nokta), $h > r$ ortak nokta yok.
- Teğet, değme noktasındaki yarıçapa diktir.

## Sonraki adım

Alıştırmaya geç (aşağıdaki düğme). Sonraki ders **Çemberde Kirişin Özellikleri**; merkezden kirişe inen dikmenin kirişi nasıl ikiye böldüğünü ve eş kirişlerin merkeze uzaklığını göreceksin. Bu dersteki $h$ ve $r$ karşılaştırması orada bir dik üçgene dönüşecek.
