---
baslik: Çemberde Merkez Açı ve Çevre Açı
ders: ayt-matematik
sure: 25 dk
kaynak: MEBİ Konu Özeti f1fb7dd192
guncelleme: 2026-12-12
---
# Çemberde Merkez Açı ve Çevre Açı

<div class="giris" dir="rtl" lang="ar">

**الدرس ده عن إيه؟** عن نوعين من الزوايا في الدايرة (çember): الزاوية المركزية (merkez açı) اللي راسها في المركز، والزاوية المحيطية (çevre açı) اللي راسها على الدايرة نفسها.

- هتعرف إن الزاوية المركزية بتساوي قياس القوس (yay) اللي قدامها، والزاوية المحيطية بتساوي نصه.
- هتتعلم إن الزوايا المحيطية اللي شايفة نفس القوس متساوية، وإن الزاوية المحيطية اللي شايفة القطر (çap) زاوية قايمة (dik açı)، يعني 90 درجة.
- هتعرف إن في الرباعي الدايري (kirişler dörtgeni) كل زاويتين قصاد بعض مجموعهم 180 درجة.

**ليه مهم؟** دي أساس كل أسئلة الزوايا في الدايرة في AYT، وكل الدروس الجاية في الموضوع ده مبنية عليها.

القاعدة الأساسية بسيطة: "نص القوس"، ولو فهمتها كويس هتحل أسئلة كتير بسرعة.

</div>

**Bu dersin sonunda:** merkez açı ile çevre açıyı ayırt edip gördükleri yayla ilişkilendirebilecek, aynı yayı gören açıları, çapı gören açıyı ve kirişler dörtgeninin karşılıklı açılarını kullanarak bilinmeyen açıyı bulabileceksin.

> **AYT'de yeri:** Çemberde açı sorularının temeli bu derstir. Doğrudan gelen kalıplar: "merkez açısı verilen yayı gören çevre açı kaç derecedir?", "aynı yayı gören iki çevre açı cebirsel ifadeyle verilmiş, $x$ kaçtır?", "$[AB]$ çap olduğuna göre..." ve şekilde birkaç açının birlikte kullanıldığı açı bulma soruları.

## Önce hatırla

<details><summary>Çemberde kirişin özelliklerinden: Yarıçapı 13 cm olan bir çemberde merkeze uzaklığı 12 cm olan kirişin uzunluğu kaç cm'dir?</summary>
Merkezden kirişe dikme kirişi ortalar. Yarım kiriş $\sqrt{13^2 - 12^2} = \sqrt{25} = 5$, kiriş $10$ cm.
</details>

<details><summary>Çemberde kirişin özelliklerinden: Aynı çemberde iki kirişten hangisi merkeze daha yakındır?</summary>
Uzun olanı. Eşit kirişler ise merkeze eşit uzaklıktadır. En uzun kiriş, merkezden geçen çaptır.
</details>

## Yay ve yayın ölçüsü

Çember üzerindeki iki nokta, çemberi iki yaya ayırır. $A$ ve $B$ noktaları arasındaki küçük yaya $\overset{\frown}{AB}$, ölçüsüne $m(\overset{\frown}{AB})$ denir. Büyük yayı adlandırırken araya bir nokta daha yazılır: $\overset{\frown}{ACB}$.

Bütün çemberin ölçüsü $360^\circ$'dir. Bu yüzden

$$m(\overset{\frown}{AB}) + m(\overset{\frown}{ACB}) = 360^\circ$$

Yayın **ölçüsü** derece ile söylenir ve çemberin büyüklüğüne bağlı değildir. Yayın **uzunluğu** ise cm gibi bir uzunluk birimiyle ölçülür. Bu derste hep yayın ölçüsünü kullanacağız.

## Merkez açı

**Örnek.** O merkezli çemberde $m(\widehat{AOB}) = 70^\circ$ ise $A$ ile $B$ arasındaki küçük yay kaç derecedir, büyük yay kaç derecedir?

![O merkezli çemberde OA ve OB yarıçapları arasında 70° işaretli bir açı. A ile B arasındaki küçük yay kalın mavi çizilmiş ve yanında 70° yazıyor.](gorsel/ayt-matematik/26-01-merkez-aci.svg "Köşesi merkezde olan açı, kolları arasında kalan yayın ölçüsüne eşittir.")

Merkez açı, kolları arasında kalan yayın ölçüsüne eşittir: $m(\overset{\frown}{AB}) = 70^\circ$. Büyük yay: $360^\circ - 70^\circ = 290^\circ$.

**Kural.** Köşesi çemberin merkezinde olan, kolları iki yarıçap olan açıya **merkez açı** denir.

$$m(\widehat{AOB}) = m(\overset{\frown}{AB})$$

Aynı çemberde eşit merkez açılar eşit yaylar görür; eşit yayların kirişleri de eşittir.

**Günlük hayattan: saat kadranı.** Akrep ile yelkovan kadranın merkezinden çıkar; aralarındaki açı bir merkez açıdır. Kadrandaki 12 sayı çemberi 12 eş yaya böler, her biri $\frac{360^\circ}{12} = 30^\circ$. Saat tam $4{:}00$'te akrep 4'te, yelkovan 12'dedir; aralarında 4 yay vardır: $4 \cdot 30^\circ = 120^\circ$.

## Çevre açı

**Örnek.** O merkezli çemberde $m(\overset{\frown}{AB}) = 100^\circ$ ve $C$ noktası büyük yay üzerindedir. $m(\widehat{ACB})$ kaç derecedir?

![O merkezli çemberde altta A ve B noktaları, aralarındaki küçük yay kalın mavi ve 100° olarak yazılı. Üstteki C noktasından A ve B'ye kirişler çizilmiş, C'deki açı 50°. O'dan A ve B'ye kesikli yeşil yarıçaplar, O'daki açı 100°.](gorsel/ayt-matematik/26-01-cevre-aci.svg "Aynı yayı gören merkez açı 100°, çevre açı bunun yarısı, 50°.")

$\widehat{ACB}$'nin köşesi çemberin üzerindedir; kolları $\overset{\frown}{AB}$ yayını görür. Çevre açı, gördüğü yayın **yarısıdır**:

$$m(\widehat{ACB}) = \frac{100^\circ}{2} = 50^\circ$$

Aynı yayı gören merkez açı $m(\widehat{AOB}) = 100^\circ$ olduğundan merkez açı, çevre açının **iki katıdır**.

**Neden yarısı?** Önce açının bir kolunun merkezden geçtiği durumu düşün: $C$, $O$ ve $A$ aynı doğru üzerinde olsun. $|OC| = |OB| = r$ olduğundan $OCB$ üçgeni ikizkenardır; $C$ ve $B$'deki açılar eşittir, ikisine de $\beta$ diyelim. $\widehat{AOB}$, bu üçgenin $O$'daki dış açısıdır ve iki iç açının toplamına eşittir: $m(\widehat{AOB}) = 2\beta$. Yani merkez açı, çevre açının iki katıdır. Genel durumda $C$'den geçen çap çizilir; açı iki parçaya ayrılır (ya da çap açının dışında kalır) ve her parçaya aynı hesap uygulanıp sonuçlar toplanır (ya da çıkarılır).

**Kural.** Köşesi çemberin üzerinde olan ve kolları çemberi kesen açıya **çevre açı** denir.

$$m(\widehat{ACB}) = \frac{m(\overset{\frown}{AB})}{2} \qquad\qquad m(\widehat{AOB}) = 2 \cdot m(\widehat{ACB})$$

**Örnek 2.** O merkezli çemberde aynı $\overset{\frown}{AB}$ yayını gören merkez açı $m(\widehat{AOB}) = 3x + 10$, çevre açı $m(\widehat{ACB}) = x + 15$ ise: $3x + 10 = 2(x + 15)$, $x = 20$. Merkez açı $70^\circ$, çevre açı $35^\circ$. Kontrol: $70 = 2 \cdot 35$.

> **Tuzak:** Çevre açının hangi yayı gördüğünü yanlış seçmek. Çevre açı, **kollarının arasında kalan** ve köşeyi içermeyen yayı görür. Şekilde $C$ büyük yaydaysa açı küçük yayı görür; $C$ küçük yaydaysa açı büyük yayı görür ve $\frac{360^\circ - m(\overset{\frown}{AB})}{2}$ olur.

## Çevre açının sonuçları

### Aynı yayı gören çevre açılar eşittir

Çevre açının ölçüsü yalnızca gördüğü yaya bağlıdır; köşenin çember üzerinde nerede olduğu önemli değildir (yeter ki aynı yayı görsün).

### Çapı gören çevre açı dik açıdır

$[AB]$ çap ise $\overset{\frown}{AB}$ yayı $180^\circ$'dir. Bu yayı gören çevre açı $\frac{180^\circ}{2} = 90^\circ$ olur.

![İki çember yan yana. Solda A ve B arasındaki alt yay 120°; üstteki C ve D noktalarından A ve B'ye çizilen açılar ikisi de 60°. Sağda yatay AB çapı, üstteki C noktasında dik açı işareti var.](gorsel/ayt-matematik/26-01-ayni-yay-cap.svg "Solda: C ve D aynı yayı görür, açıları eşittir. Sağda: çapı gören çevre açı 90°'dir.")

**Örnek.** $[AB]$ çap, $C$ çember üzerinde ve $m(\widehat{CAB}) = 35^\circ$ ise $m(\widehat{ACB}) = 90^\circ$, dolayısıyla $m(\widehat{CBA}) = 180^\circ - 90^\circ - 35^\circ = 55^\circ$.

> **Thales:** Çapı gören çevre açının dik açı olduğu özellik, Milet'te (bugünkü Aydın ilinde, Anadolu'da) MÖ 6. yüzyılda yaşamış matematikçi ve filozof Thales'in adıyla anılır (**Thales teoremi**). Thales, geometrik bilgiyi akıl yürütmeyle gerekçelendiren ilk düşünürlerden sayılır.

### Kirişler dörtgeninde karşılıklı açılar bütünlerdir

Dört köşesi de çember üzerinde olan dörtgene **kirişler dörtgeni** denir.

![Çember içine çizilmiş ABCD dörtgeni. A köşesindeki açı 95°, karşısındaki C köşesindeki açı 85° olarak işaretli.](gorsel/ayt-matematik/26-01-kirisler-dortgeni.svg "A ve C karşılıklı köşeler: 95° + 85° = 180°.")

$\widehat{A}$ ile $\widehat{C}$ çevre açıdır ve ikisinin gördüğü yaylar birlikte bütün çemberi oluşturur. Bu yüzden

$$m(\widehat{A}) + m(\widehat{C}) = \frac{360^\circ}{2} = 180^\circ$$

Aynısı $\widehat{B}$ ile $\widehat{D}$ için de geçerlidir. Şekilde $m(\widehat{A}) = 95^\circ$ ise $m(\widehat{C}) = 85^\circ$'dir.

**Kural.**

| Durum | Sonuç |
|---|---|
| Merkez açı | Gördüğü yaya eşit |
| Çevre açı | Gördüğü yayın yarısı |
| Aynı yayı gören iki çevre açı | Eşit |
| Aynı yayı gören merkez ve çevre açı | Merkez açı $= 2 \cdot$ çevre açı |
| Çapı gören çevre açı | $90^\circ$ |
| Kirişler dörtgeninde karşılıklı açılar | Toplamı $180^\circ$ |

## ÖSYM tuzakları

> **Merkez açıyı da yarıya bölmek:** Yarıya bölme kuralı yalnızca **çevre** açı içindir. Köşe merkezdeyse açı yayın kendisine eşittir.

> **Yanlış yayı almak:** Çevre açı, köşeyi içermeyen yayı görür. Köşe küçük yay üzerindeyse açı büyük yayın yarısıdır.

> **Çapı görmemek:** Şekilde merkezden geçen bir kiriş varsa, onu gören her çevre açı $90^\circ$'dir. Bu dik açı çoğu zaman şekilde işaretlenmez.

> **Kirişler dörtgeninde komşu açıları toplamak:** $180^\circ$ eden, **karşılıklı** açılardır ($\widehat{A}$ ile $\widehat{C}$, $\widehat{B}$ ile $\widehat{D}$). Komşu açılar için böyle bir kural yoktur.

> **Yay ölçüsü ile yay uzunluğunu karıştırmak:** $m(\overset{\frown}{AB}) = 60^\circ$ bir açı ölçüsüdür; yayın cm cinsinden uzunluğu çemberin yarıçapına bağlıdır.

## Kendini dene

### Soru 1
Bir çemberde $C$ noktası çember üzerinde olmak üzere $m(\widehat{ACB}) = 38^\circ$'dir ve bu açı $\overset{\frown}{AB}$ yayını görmektedir.

Buna göre $m(\overset{\frown}{AB})$ kaç derecedir?

A) $19$
B) $38$
C) $76$
D) $104$
E) $142$

**Cevap:** C
**Çözüm:** Çevre açı gördüğü yayın yarısıdır: $m(\overset{\frown}{AB}) = 2 \cdot 38^\circ = 76^\circ$. $38$, açıyı merkez açı sanmaktır; $19$, açıyı bir kez daha yarıya bölmektir.

### Soru 2
$[AB]$ bir çemberin çapıdır. Çember üzerindeki $C$ noktası için $|AC| = 6$ cm ve $|BC| = 8$ cm'dir.

Buna göre çemberin yarıçapı kaç cm'dir?

A) $4$
B) $5$
C) $6$
D) $7$
E) $10$

**Cevap:** B
**Çözüm:** Çapı gören çevre açı dik açıdır: $m(\widehat{ACB}) = 90^\circ$. Pisagor ile $|AB| = \sqrt{36 + 64} = 10$ cm; bu çaptır, yarıçap $5$ cm. $10$, çapı yarıçap sanmaktır; $7$, dik kenarların ortalamasıdır.

### Soru 3
$ABCD$ bir kirişler dörtgenidir. $m(\widehat{A}) = 2x + 10$ ve $m(\widehat{C}) = 3x - 5$ derecedir.

Buna göre $m(\widehat{C})$ kaç derecedir?

A) $35$
B) $80$
C) $85$
D) $95$
E) $100$

**Cevap:** E
**Çözüm:** Karşılıklı açılar bütünlerdir: $2x + 10 + 3x - 5 = 180$, $5x = 175$, $x = 35$. $m(\widehat{C}) = 3 \cdot 35 - 5 = 100^\circ$. $35$ yalnızca $x$'tir; $80$, $m(\widehat{A})$'dır.

## Özet kartı

- Merkez açı gördüğü yaya eşittir: $m(\widehat{AOB}) = m(\overset{\frown}{AB})$.
- Çevre açı gördüğü yayın yarısıdır: $m(\widehat{ACB}) = \frac{m(\overset{\frown}{AB})}{2}$.
- Aynı yayı gören merkez açı, çevre açının iki katıdır; aynı yayı gören çevre açılar eşittir.
- Çevre açı köşeyi içermeyen yayı görür; büyük yay $= 360^\circ -$ küçük yay.
- Çapı gören çevre açı $90^\circ$'dir (Thales teoremi).
- Kirişler dörtgeninde karşılıklı açıların toplamı $180^\circ$'dir.

## Sonraki adım

Alıştırmaya geç (aşağıdaki düğme). Sonraki ders **Çemberde Teğet-Kiriş Açı ve İç-Dış Açı**: köşesi yine çember üzerinde olan ama bir kolu teğet olan açıyı, sonra köşesi çemberin içinde ya da dışında olan açıları göreceksin. Hepsinde bugünkü "yayın yarısı" fikri kullanılır.
