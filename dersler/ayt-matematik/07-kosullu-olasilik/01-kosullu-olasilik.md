---
baslik: Koşullu Olasılık
ders: ayt-matematik
sure: 20 dk
kaynak: MEBİ Konu Özeti 3d131ad7a5
guncelleme: 2026-12-12
---
# Koşullu Olasılık

<div class="giris" dir="rtl" lang="ar">

**الدرس ده عن إيه؟** عن الاحتمال الشرطي (koşullu olasılık): لما تعرف إن حاجة حصلت خلاص، احتمال الحاجة التانية بيتغيّر إزاي؟

- هتعرف إن المعلومة الجديدة بتصغّر فضاء العينة (örnek uzay)، وبنحسب جوّا الجزء اللي نعرف إنه حصل بس.
- هتتعلم القانون: احتمال إن الاتنين يحصلوا مع بعض مقسوم على احتمال الحاجة اللي عارفين إنها حصلت، والطريقة الأسرع إنك تعدّ النتايج جوّا الجزء ده بس.
- هتستخدم قاعدة الضرب (çarpma kuralı) في السحب من غير إرجاع (iadesiz çekiliş)، وهتقرا الجداول وأشكال فِن (Venn şeması).

**ليه مهم؟** في AYT بييجي سؤال «لو عرفنا إن…، يبقى احتمال… كام؟» كتير، من جدول أو شكل أو موقف من الحياة.

أهم حاجة: «احتمال A لو عرفنا B» مش زي «احتمال B لو عرفنا A». خلّي بالك منها وإنت بتحل.

</div>

**Bu dersin sonunda:** bir olayın gerçekleştiği bilindiğinde başka bir olayın olasılığını, daralan örnek uzayı kullanarak hesaplayabilecek; tablo, Venn şeması ve iadesiz çekiliş sorularında $P(A \mid B)$ ile çarpma kuralını kullanabileceksin.

> **AYT'de yeri:** "Seçilen öğrencinin erkek olduğu bilindiğine göre 11. sınıf olma olasılığı kaçtır?" gibi iki yönlü tablo soruları, "toplamın 8 olduğu bilindiğine göre…" gibi zar soruları, Venn şeması ve "iadesiz iki çekilişte ikisinin de kırmızı olma olasılığı" kalıbı gelir. Soru kökündeki **"olduğu bilindiğine göre"** ifadesi koşullu olasılığın işaretidir.

## Önce hatırla

<details><summary>TYT olasılıktan: İki zar birlikte atılıyor. Üst yüze gelen sayıların toplamının 8 olma olasılığı kaçtır?</summary>
Örnek uzayda $6 \cdot 6 = 36$ sıralı ikili var. Toplamı 8 olanlar $(2, 6), (3, 5), (4, 4), (5, 3), (6, 2)$: 5 tane. $P = \frac{5}{36}$.
</details>

<details><summary>TYT olasılıktan: $P(A) = 0{,}6$, $P(B) = 0{,}5$ ve $P(A \cup B) = 0{,}8$ ise $P(A \cap B)$ kaçtır?</summary>
$P(A \cup B) = P(A) + P(B) - P(A \cap B)$ olduğundan $0{,}8 = 0{,}6 + 0{,}5 - P(A \cap B)$, yani $P(A \cap B) = 0{,}3$.
</details>

## Bilgi gelince örnek uzay daralır

**Örnek.** Bir zar atılıyor. Gelen sayının $3$'ten büyük olma olasılığı $\frac{3}{6} = \frac{1}{2}$'dir.

Şimdi biri zara bakıp "**çift** geldi" diyor. Artık $1, 3, 5$ mümkün değil; geriye $\{2, 4, 6\}$ kaldı. Bu üç sayıdan $3$'ten büyük olanlar $4$ ve $6$:

$$P(\text{3'ten büyük} \mid \text{çift}) = \frac{2}{3}$$

Bilgi, olasılığı $\frac{1}{2}$'den $\frac{2}{3}$'e çıkardı. Çünkü artık bütün örnek uzaya değil, yalnızca **gerçekleştiği bilinen olaya** bakıyoruz.

**Kural.** $E$ eş olumlu bir örnek uzay, $A$ ve $B$ iki olay olsun. $B$'nin gerçekleştiği bilindiğinde $A$'nın gerçekleşme olasılığına **$A$'nın $B$'ye bağlı koşullu olasılığı** denir ve $P(A \mid B)$ ile gösterilir ("$B$ bilindiğine göre $A$'nın olasılığı" diye okunur; bazı kaynaklarda $P(A / B)$ yazılır).

$$P(A \mid B) = \frac{P(A \cap B)}{P(B)}, \qquad P(B) > 0$$

Koşul olan olay ($B$) **paydaya** gider; pay, iki olayın birlikte gerçekleştiği $A \cap B$'dir.

## Kısa yol: sayarak hesap

Örnek uzay eş olumluysa $P(A \cap B) = \frac{s(A \cap B)}{s(E)}$ ve $P(B) = \frac{s(B)}{s(E)}$ olur. Bölünce $s(E)$ sadeleşir:

$$P(A \mid B) = \frac{s(A \cap B)/s(E)}{s(B)/s(E)} = \frac{s(A \cap B)}{s(B)}$$

Yani iki olasılığı ayrı ayrı hesaplayıp bölmek yerine, **$B$'nin içindeki elemanları sayıp** bunların kaçının $A$'da olduğuna bakmak yeter. $B$, yeni örnek uzaydır.

**Örnek.** İki zar atılıyor. Toplamın $8$ olduğu bilindiğine göre zarlardan en az birinin $6$ olma olasılığı kaçtır?

![İki zarın 36 sonucunu gösteren 6'ya 6 tablo. Toplamı 8 olan beş kutu renkli: 2,6 ve 6,2 yeşil; 3,5, 4,4 ve 5,3 sarı. Diğer kutular beyaz.](gorsel/ayt-matematik/07-01-zar.svg "Bilgi gelince 36 kutunun 31'i oyundan çıkar. Yeni örnek uzay renkli 5 kutudur; bunların 2'si yeşil.")

- $B$ = toplam 8 = $\{(2, 6), (3, 5), (4, 4), (5, 3), (6, 2)\}$, $s(B) = 5$.
- $A \cap B$ = bunlardan en az birinde 6 olanlar = $\{(2, 6), (6, 2)\}$, $s(A \cap B) = 2$.

$$P(A \mid B) = \frac{2}{5}$$

Formülle de aynı sonuç: $\frac{2/36}{5/36} = \frac{2}{5}$.

## Tablodan koşullu olasılık

**Örnek.** Bir spor salonunun 50 üyesinin cinsiyete ve tercih ettiği saate göre dağılımı aşağıdadır.

| | Sabah | Akşam | Toplam |
|---|---|---|---|
| Kadın | 12 | 18 | 30 |
| Erkek | 8 | 12 | 20 |
| Toplam | 20 | 30 | 50 |

Rastgele bir üye seçiliyor.

**a)** Seçilen üyenin sabahçı olduğu bilindiğine göre kadın olma olasılığı: yeni örnek uzay **Sabah sütunu** (20 kişi), içinde kadın 12.

$$P(\text{Kadın} \mid \text{Sabah}) = \frac{12}{20} = \frac{3}{5}$$

Formülle: $P(K \cap S) = \frac{12}{50}$, $P(S) = \frac{20}{50}$; oran $\frac{12}{20} = \frac{3}{5}$. Sonuç aynı, yol daha uzun.

**b)** Seçilen üyenin kadın olduğu bilindiğine göre sabahçı olma olasılığı: yeni örnek uzay **Kadın satırı** (30 kişi), içinde sabahçı 12.

$$P(\text{Sabah} \mid \text{Kadın}) = \frac{12}{30} = \frac{2}{5}$$

Pay ikisinde de 12, ama paydalar farklı. **$P(A \mid B)$ ile $P(B \mid A)$ genellikle eşit değildir.**

**Kural.** Tablo sorusunda önce "bilindiğine göre"den önceki bilgiyi bul: o satır ya da sütun **payda** olur. Sonra o satır ya da sütun içinde istenen hücreyi **pay** olarak al.

## Olasılıklar verildiğinde: Venn şeması

**Örnek.** $P(A) = 0{,}5$, $P(B) = 0{,}4$ ve $P(A \cup B) = 0{,}7$ ise $P(A \mid B)$ ve $P(B \mid A)$ kaçtır?

Önce kesişim: $P(A \cap B) = 0{,}5 + 0{,}4 - 0{,}7 = 0{,}2$. Bölgeleri yerleştir: yalnız $A$ $0{,}3$, kesişim $0{,}2$, yalnız $B$ $0{,}2$, ikisinin de dışı $0{,}3$ (toplam 1).

![Dikdörtgen içinde iki kesişen çember, A ve B. Yalnız A bölgesinde 0,3; kesişimde 0,2; yalnız B bölgesinde 0,2; çemberlerin dışında 0,3. B çemberi sarıya boyalı.](gorsel/ayt-matematik/07-01-venn.svg "B bilindiğinde yalnızca sarı çembere bakılır: 0,4'ün 0,2'si A'dadır.")

$$P(A \mid B) = \frac{0{,}2}{0{,}4} = \frac{1}{2}, \qquad P(B \mid A) = \frac{0{,}2}{0{,}5} = \frac{2}{5}$$

$B$ bilindiğinde $B$'nin içinde $A$ ya vardır ya yoktur. Bu yüzden

$$P(A' \mid B) = 1 - P(A \mid B)$$

Örnekte $P(A' \mid B) = 1 - \frac{1}{2} = \frac{1}{2}$; çemberde de yalnız $B$ bölgesi $0{,}2$, $\frac{0{,}2}{0{,}4} = \frac{1}{2}$.

## Çarpma kuralı

Koşullu olasılık formülünün iki tarafını $P(B)$ ile çarp:

$$P(A \cap B) = P(B) \cdot P(A \mid B)$$

Bu eşitliğe olasılıkta **çarpma kuralı** denir. "İkisinin birlikte olması = birincinin olması · birinci olduktan sonra ikincinin olması." Ardışık deneylerde, özellikle **iadesiz** çekilişlerde kullanılır.

**Örnek.** Bir torbada 4 kırmızı ve 6 mavi top var. Torbadan art arda, geri atılmadan iki top çekiliyor. İkisinin de kırmızı olma olasılığı kaçtır?

- Birinci topun kırmızı olma olasılığı: $\frac{4}{10}$.
- Birinci kırmızı **çekildikten sonra** torbada 3 kırmızı, 9 top kalır: $P(\text{2. kırmızı} \mid \text{1. kırmızı}) = \frac{3}{9}$.

$$P(\text{ikisi de kırmızı}) = \frac{4}{10} \cdot \frac{3}{9} = \frac{12}{90} = \frac{2}{15}$$

![Olasılık ağacı. Başla noktasından 4/10 ile 1. K, 6/10 ile 1. M dalları çıkıyor. 1. K'dan 3/9 ile 2. K, 6/9 ile 2. M; 1. M'den 4/9 ile 2. K, 5/9 ile 2. M dalları çıkıyor. En üst yolun yanında 4/10 · 3/9 = 2/15 yazıyor.](gorsel/ayt-matematik/07-01-agac.svg "İkinci daldaki her sayı bir koşullu olasılıktır: birinci çekilişin sonucuna göre torba değişmiştir.")

Kontrol (sayarak): 10 toptan sıralı iki çekiliş $10 \cdot 9 = 90$, ikisi de kırmızı $4 \cdot 3 = 12$; $\frac{12}{90} = \frac{2}{15}$.

**Kural.** İadesiz çekilişte her adımda torba değişir; ikinci çekilişin olasılığı birinci çekilişe **bağlı** (koşullu) yazılır. Yol boyunca olasılıklar **çarpılır**.

## ÖSYM tuzakları

> **Koşulu ters çevirmek:** "Kadın olduğu bilindiğine göre sabahçı olma" sorusunda payda kadınların sayısıdır (30), sabahçıların sayısı (20) değil. "Bilindiğine göre"den önceki olay paydaya gider.

> **Paydaya bütün örnek uzayı yazmak:** Koşullu olasılıkta payda $s(E)$ değil $s(B)$'dir. $\frac{12}{50}$, "hem kadın hem sabahçı olma" olasılığıdır, koşullu olasılık değil.

> **Kesişim yerine $A$'nın tamamını saymak:** Pay $s(A \cap B)$'dir; $B$'nin **dışındaki** $A$ elemanları sayılmaz.

> **İadesiz çekilişte torbayı güncellememek:** İkinci çekilişte hem istenen renk hem toplam top bir azalır: $\frac{4}{10} \cdot \frac{3}{9}$, $\frac{4}{10} \cdot \frac{4}{10}$ değil.

> **Sıralı ikiliyi unutmak:** İki zarda $(2, 6)$ ile $(6, 2)$ farklı çıktılardır. Toplam 8 için $s(B) = 5$'tir, 3 değil.

## Kendini dene

### Soru 1
Bir zar atılıyor. Gelen sayının asal olduğu bilindiğine göre tek sayı olma olasılığı kaçtır?

A) $\frac{1}{6}$
B) $\frac{1}{3}$
C) $\frac{1}{2}$
D) $\frac{2}{3}$
E) $\frac{5}{6}$

**Cevap:** D
**Çözüm:** Yeni örnek uzay asal sayılar: $\{2, 3, 5\}$. Bunlardan tek olanlar $3$ ve $5$: $P = \frac{2}{3}$. $\frac{1}{3}$, tek asalların sayısını ($2$) bütün örnek uzaya ($6$) bölmektir. $\frac{1}{2}$, koşulu hiç kullanmayıp tek olma olasılığını yazmaktır.

### Soru 2
$A$ ve $B$ aynı örnek uzayda iki olaydır. $P(A) = 0{,}6$, $P(B) = 0{,}3$ ve $P(A \cap B) = 0{,}12$ olduğuna göre $P(B \mid A)$ kaçtır?

A) $0{,}12$
B) $0{,}2$
C) $0{,}3$
D) $0{,}4$
E) $0{,}5$

**Cevap:** B
**Çözüm:** Koşul $A$ olduğu için paydaya $P(A)$ gelir: $P(B \mid A) = \frac{0{,}12}{0{,}6} = 0{,}2$. $0{,}4$, paydaya $P(B)$ yazarak bulunan $P(A \mid B)$'dir. $0{,}12$, koşulu kullanmayan birinin yazdığı kesişim olasılığıdır.

### Soru 3
Bir sınıftaki 30 öğrencinin 12'si gözlüklüdür. Gözlüklülerin 5'i, gözlüksüzlerin 9'u kızdır. Rastgele seçilen öğrencinin kız olduğu bilindiğine göre gözlüklü olma olasılığı kaçtır?

A) $\frac{1}{6}$
B) $\frac{1}{3}$
C) $\frac{5}{14}$
D) $\frac{5}{12}$
E) $\frac{9}{14}$

**Cevap:** C
**Çözüm:** Kızların sayısı $5 + 9 = 14$; yeni örnek uzay budur. Gözlüklü kız 5: $P = \frac{5}{14}$. $\frac{5}{12}$, koşulu ters çevirip gözlüklüler içindeki kızların oranını bulmaktır; $\frac{1}{6}$, $5$'i bütün sınıfa ($30$) bölmektir.

## Özet kartı

- "Olduğu bilindiğine göre" → koşullu olasılık; bilinen olay yeni örnek uzaydır.
- $P(A \mid B) = \dfrac{P(A \cap B)}{P(B)}$, $P(B) > 0$.
- Eş olumlu örnek uzayda kısa yol: $P(A \mid B) = \dfrac{s(A \cap B)}{s(B)}$.
- $P(A \mid B) \ne P(B \mid A)$ (genellikle); payda koşul olan olaydır.
- $P(A' \mid B) = 1 - P(A \mid B)$.
- Çarpma kuralı: $P(A \cap B) = P(B) \cdot P(A \mid B)$; iadesiz çekilişte torbayı her adımda güncelle.

## Sonraki adım

Alıştırmaya geç (aşağıdaki düğme). Sonraki ders **Bağımlı ve Bağımsız Olayların Olasılıkları**: bugün bilgi gelince olasılığın değiştiğini gördün ($\frac{1}{2}$'den $\frac{2}{3}$'e). Bilginin olasılığı hiç değiştirmediği, yani $P(A \mid B) = P(A)$ olduğu olaylara bağımsız olaylar denir.
