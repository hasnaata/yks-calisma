---
baslik: Dizi Kavramı ve Dizinin Terimleri
ders: ayt-matematik
sure: 20 dk
kaynak: MEBİ Konu Özeti a120ad6d82
guncelleme: 2026-12-12
---
# Dizi Kavramı ve Dizinin Terimleri

<div class="giris" dir="rtl" lang="ar">

**الدرس ده عن إيه؟** عن المتتابعة (dizi): دالة (fonksiyon) بتاخد الأعداد الصحيحة الموجبة (pozitif tam sayılar) 1، 2، 3، … وتدّي لكل واحد منهم عدد حقيقي.

- هتعرف يعني إيه الحد العام (genel terim) وإزاي تحسب أي حد (terim) منه، زي الحد الخامس أو الحد اللي بعد أي حد.
- هتتعلم تحكم هل التعبير ده ينفع يبقى حد عام لمتتابعة ولا لأ: لازم يكون له قيمة عند كل n.
- هتلاقي ترتيب الحد اللي قيمته معروفة، وتعدّ الحدود اللي بتطلع أعداد صحيحة أو سالبة.

**ليه مهم؟** المتتابعات موضوع ثابت في AYT، والدرس ده أساس كل الدروس الجاية عن المتتابعات.

الفكرة بسيطة لو افتكرت الدوال، وكل قاعدة هنا قبلها مثال محلول.

</div>

**Bu dersin sonunda:** bir dizinin genel teriminden istenen terimi bulabilecek, verilen bir ifadenin dizi belirtip belirtmediğine karar verebilecek ve "kaçıncı terim?", "kaç terimi tam sayıdır?" sorularını çözebileceksin.

> **AYT'de yeri:** Dizi soruları AYT'de düzenli olarak yer alır. Bu dersten doğrudan gelen kalıplar: "$a_n$ dizisinin 5. terimi kaçtır?", "aşağıdakilerden hangisi bir dizinin genel terimi olabilir?", "dizinin kaçıncı terimi $\frac{5}{2}$'dir?", "dizinin kaç terimi tam sayıdır / negatiftir?". Aritmetik ve geometrik dizi soruları da bu gösterime dayanır.

## Önce hatırla

<details><summary>Üstel ve logaritmik fonksiyon problemlerinden: Richter ölçeğinde $R = \log d$ ($d$: en büyük genlik). Bir depremdeki en büyük genlik başka bir depremdekinin $1000$ katıysa büyüklükler arasındaki fark kaçtır?</summary>
$R_2 - R_1 = \log(1000\,d) - \log d = \log 1000 = 3$. Genlik $10$ katına çıktıkça büyüklük $1$ artar; $1000 = 10^3$ olduğundan fark $3$'tür.
</details>

<details><summary>Aynı dersten: Karbon 14'ün yarılanma süresi $5730$ yıldır. $11\,460$ yıl sonra başlangıçtaki Karbon 14 miktarının ne kadarı kalır?</summary>
$11\,460 = 2 \cdot 5730$, yani iki yarılanma süresi geçmiştir: $\left(\frac{1}{2}\right)^2 = \frac{1}{4}$'ü kalır.
</details>

## Dizi bir fonksiyondur

**Örnek.** Bir salonda 1. sırada 3, 2. sırada 5, 3. sırada 7 sandalye var; her sıra öncekinden 2 sandalye fazla. $n$. sıradaki sandalye sayısı $2n + 1$'dir.

Burada sıra numarası $n$ yalnızca $1, 2, 3, \dots$ olabilir: $0$. sıra, $-2$. sıra ya da $2{,}5$. sıra yoktur. Her sıra numarasına **tek bir** sayı karşılık gelir. Bu, tanım kümesi pozitif tam sayılar olan bir fonksiyondur.

![Ok şeması: solda pozitif tam sayılar kümesinde 1, 2, 3 ve n; sağda gerçek sayılar kümesinde a1 = 3, a2 = 5, a3 = 7 ve an = 2n + 1. Her sayıdan bir ok çıkıyor.](gorsel/ayt-matematik/16-01-eslesme.svg "Dizi, 1, 2, 3, … sayılarının her birine bir gerçek sayı eşleyen fonksiyondur. Sağdaki sayılar dizinin terimleridir.")

**Kural.** $f\colon \mathbb{Z}^+ \to \mathbb{R}$ biçiminde tanımlanan her fonksiyona **gerçek sayı dizisi** ya da kısaca **dizi** denir.

- $f(n)$ yerine $a_n$ yazılır: $f(n) = a_n$.
- $a_n$'ye dizinin **$n$. terimi** ya da **genel terimi** denir. Genel terim, fonksiyonun kuralıdır.
- Dizi $(a_n)$ diye gösterilir ve "$a_n$ dizisi" diye okunur:

$$(a_n) = (a_1,\ a_2,\ a_3,\ \dots,\ a_n,\ \dots)$$

$a_1$ birinci terim, $a_2$ ikinci terim, $a_3$ üçüncü terimdir. Örnekteki dizi $(a_n) = (2n + 1) = (3, 5, 7, 9, \dots)$ olur.

> **Dikkat:** $a_n$ bir **sayıdır** (dizinin bir terimi), $(a_n)$ ise **dizinin kendisidir** (bütün terimleri).

## Terimleri hesaplamak

**Örnek.** $a_n = \dfrac{2n + 1}{n + 3}$ dizisinin ilk üç terimini, $a_{n+1}$ ve $a_{2n}$ terimlerini yazalım.

$$a_1 = \frac{3}{4}, \qquad a_2 = \frac{5}{5} = 1, \qquad a_3 = \frac{7}{6}$$

$a_{n+1}$ için **her** $n$ yerine $n + 1$ yaz:

$$a_{n+1} = \frac{2(n + 1) + 1}{(n + 1) + 3} = \frac{2n + 3}{n + 4}$$

$a_{2n}$ için her $n$ yerine $2n$ yaz: $a_{2n} = \dfrac{4n + 1}{2n + 3}$.

**Kural.** $a_k$'yı bulmak için genel terimdeki her $n$ yerine $k$ yazılır. $k$ bir sayı da olabilir ($a_5$), bir ifade de ($a_{n+1}$, $a_{2n}$).

> **Tuzak:** $a_{n+1}$ ile $a_n + 1$ farklıdır. Örnekte $a_n + 1 = \dfrac{3n + 4}{n + 3}$ olur, $a_{n+1}$ ise $\dfrac{2n + 3}{n + 4}$.

### Parçalı tanımlı dizi

**Örnek.** $a_n = \begin{cases} n^2, & n \text{ tek} \\ \dfrac{n}{2}, & n \text{ çift} \end{cases}$ ise $a_3 + a_4$ kaçtır?

$3$ tek: $a_3 = 9$. $4$ çift: $a_4 = 2$. Toplam $11$. Önce $n$'nin hangi satıra uyduğuna bak, sonra o satırdaki kuralı kullan.

## Dizinin grafiği noktalardan oluşur

Dizinin tanım kümesi $\{1, 2, 3, \dots\}$ olduğu için grafiği **ayrık noktalardır**; noktalar birleştirilmez.

![Koordinat düzleminde, yatay eksen n, dikey eksen an. a_n = 12/n dizisinin ilk sekiz terimi mavi noktalar: (1, 12), (2, 6), (3, 4), (4, 3) ve devamı. Arkada aynı kuralı izleyen kesikli gri bir eğri.](gorsel/ayt-matematik/16-01-grafik.svg "Mavi noktalar a_n = 12/n dizisidir. Kesikli eğri yalnızca karşılaştırma için: dizinin 1,5. terimi yoktur.")

Bu yüzden dizinin en büyük ya da en küçük terimi, aynı kurala sahip fonksiyonun en büyük ya da en küçük değeriyle her zaman aynı değildir: dizide yalnızca $n = 1, 2, 3, \dots$ noktalarına bakılır.

## Hangi ifade bir dizinin genel terimidir?

Dizi $\mathbb{Z}^+$'nın **her** elemanında tanımlı bir fonksiyondur. Bir ifadenin dizi belirtmesi için $n = 1, 2, 3, \dots$ değerlerinin **hepsinde** bir gerçek sayı vermesi gerekir.

| İfade | Kontrol | Dizi mi? |
|---|---|---|
| $\dfrac{n + 1}{n - 2}$ | $n = 2$'de payda $0$ | Hayır |
| $\dfrac{n^2 + n}{2n - 3}$ | $2n - 3 = 0$ ise $n = \frac{3}{2}$, pozitif tam sayı değil | Evet |
| $\sqrt{n - 1}$ | $n = 1$'de $\sqrt{0} = 0$, sonra hep pozitif | Evet |
| $\sqrt{n - 3}$ | $n = 1$'de $\sqrt{-2}$ tanımsız | Hayır |
| $\log_2 n$ | $n = 1$'de $\log_2 1 = 0$ | Evet |
| $\log(n - 1)$ | $n = 1$'de $\log 0$ tanımsız | Hayır |

![Karar şeması: an ifadesine n = 1, 2, 3 ve devamını koy. Payda sıfır olur mu? Kök içi negatif olur mu? Logaritma içi sıfır ya da negatif olur mu? Herhangi birine evet ise dizi değildir; hepsine hayır ise dizidir.](gorsel/ayt-matematik/16-01-karar.svg "Üç soruyu sırayla sor. Yalnızca pozitif tam sayıları dene: payda n = 1,5'te sıfır oluyorsa sorun yoktur.")

**Kural.** İfadenin tanımsız olduğu bir **pozitif tam sayı** varsa ifade dizi belirtmez. Tanımsız olduğu yer kesirli ya da negatif bir sayıysa önemli değildir.

### Genel terimi verilmeyen sayılar dizi belirtmez

"$2, 4, 8, \dots$" yazmak bir dizi tanımlamaz. Bu sayılar $a_n = 2^n$ dizisinin ilk üç terimi olabilir (4. terim $16$), $b_n = n^2 - n + 2$ dizisinin ilk üç terimi de olabilir ($b_1 = 2$, $b_2 = 4$, $b_3 = 8$, ama $b_4 = 14$). Dizi, ancak **genel terimi** verilince belirlidir.

## Kaçıncı terim?

**Örnek.** $a_n = 4n - 7$ dizisinin kaçıncı terimi $33$'tür? $34$ bu dizinin bir terimi midir?

$4n - 7 = 33$ ise $4n = 40$, $n = 10$: $33$, dizinin 10. terimidir.

$4n - 7 = 34$ ise $n = \frac{41}{4}$. Bu bir pozitif tam sayı değil; $34$ dizinin terimi **değildir**.

**Kural.** "Kaçıncı terim?" sorusunda $a_n$'yi verilen sayıya eşitle ve $n$'yi çöz. Bulunan $n$ pozitif tam sayıysa cevap odur; değilse sayı dizinin terimi değildir.

## Kaç terimi tam sayıdır? Kaç terimi negatiftir?

**Örnek 1.** $a_n = \dfrac{2n + 10}{n + 1}$ dizisinin kaç terimi tam sayıdır?

Payı paydaya göre düzenle: $2n + 10 = 2(n + 1) + 8$, yani

$$a_n = 2 + \frac{8}{n + 1}$$

$a_n$'nin tam sayı olması için $n + 1$, $8$'i bölmeli. $n \ge 1$ olduğundan $n + 1 \ge 2$: $n + 1 \in \{2, 4, 8\}$, yani $n \in \{1, 3, 7\}$. Terimler $a_1 = 6$, $a_3 = 4$, $a_7 = 3$: **3 terim**.

**Örnek 2.** $a_n = \dfrac{n - 5}{n + 2}$ dizisinin kaç terimi negatiftir?

Payda $n + 2$ her zaman pozitif. Terimin işareti payın işaretidir: $n - 5 < 0$ ise $n < 5$, yani $n = 1, 2, 3, 4$: **4 terim**. $a_5 = 0$ ne negatif ne pozitiftir.

**Kural.** Tam sayı sorusunda kesri "tam kısım + kalan / payda" biçimine getir, paydanın $1$'den büyük bölenlerini say ($n \ge 1$ koşulunu unutma). İşaret sorusunda $n = 1, 2, 3, \dots$ içinden eşitsizliği sağlayan değerleri say.

## ÖSYM tuzakları

> **$a_{n+1}$ ile $a_n + 1$'i karıştırmak:** $a_{n+1}$, genel terimde her $n$ yerine $n + 1$ yazmaktır; $a_n + 1$ ise terime $1$ eklemektir.

> **Kesirli $n$ ile karar vermek:** Payda $n = \frac{3}{2}$'de sıfır oluyorsa ifade yine dizidir. Yalnızca $1, 2, 3, \dots$ değerleri önemlidir.

> **$n = 1$'i kontrol etmemek:** $\sqrt{n - 3}$ ve $\log(n - 1)$ büyük $n$'lerde tanımlıdır ama $n = 1$'de tanımsızdır; dizi belirtmezler.

> **Tam sayı terimlerde $n + 1 = 1$ almak:** $n + 1$'in alabileceği en küçük değer $2$'dir. $8$'in böleni $1$'i sayan "4 terim" der.

> **Sıfırı negatif saymak:** $a_5 = 0$ olan terim negatif değildir; "kaç terimi negatiftir?" sorusunda sayılmaz.

## Kendini dene

### Soru 1
$a_n = \dfrac{n + 3}{2n - 1}$ dizisinin 4. terimi kaçtır?

A) $\frac{7}{9}$
B) $1$
C) $\frac{6}{5}$
D) $\frac{7}{4}$
E) $2$

**Cevap:** B
**Çözüm:** $a_4 = \dfrac{4 + 3}{2 \cdot 4 - 1} = \dfrac{7}{7} = 1$. $\frac{7}{9}$ paydayı $2n + 1$ almaktır; $\frac{6}{5}$ ise 3. terimdir.

### Soru 2
$a_n = \dfrac{3n + 1}{n + 2}$ dizisinin kaçıncı terimi $\dfrac{5}{2}$'dir?

A) 6
B) 7
C) 8
D) 9
E) 10

**Cevap:** C
**Çözüm:** $\dfrac{3n + 1}{n + 2} = \dfrac{5}{2}$ ise $6n + 2 = 5n + 10$, $n = 8$. Kontrol: $a_8 = \frac{25}{10} = \frac{5}{2}$. Terim sadeleşmiş olabilir: payı $5$'e, paydayı $2$'ye ayrı ayrı eşitleyen pozitif tam sayı bulamaz; doğru yol içler dışlar çarpımıdır.

### Soru 3
$a_n = n^2 - 7n + 10$ dizisinin en küçük terimi kaçtır?

A) $-\frac{9}{4}$
B) $-2$
C) $-1$
D) $0$
E) $4$

**Cevap:** B
**Çözüm:** Terimler $a_1 = 4$, $a_2 = 0$, $a_3 = -2$, $a_4 = -2$, $a_5 = 0$, $a_6 = 4$; sonra büyür. En küçük terim $-2$'dir. $-\frac{9}{4}$, aynı kuralı izleyen fonksiyonun $x = 3{,}5$'teki değeridir; dizinin $3{,}5$. terimi yoktur.

## Özet kartı

- Dizi: $f\colon \mathbb{Z}^+ \to \mathbb{R}$, $f(n) = a_n$; $(a_n) = (a_1, a_2, a_3, \dots)$.
- $a_n$ genel terimdir; $a_k$ için her $n$ yerine $k$ yazılır ($a_{n+1} \ne a_n + 1$).
- İfade, $n = 1, 2, 3, \dots$'ün **hepsinde** tanımlıysa dizidir (payda, kök, logaritma kontrolü).
- Genel terimi verilmeyen sayılar dizi belirtmez.
- Kaçıncı terim: $a_n = $ sayı, $n$ pozitif tam sayı olmalı.
- Grafik ayrık noktalardır; tam sayı terimler için kesri "tam kısım + kalan / payda" yaz.

## Sonraki adım

Alıştırmaya geç (aşağıdaki düğme). Sonraki ders **Dizi Çeşitleri ve İndirgeme Bağıntısı**: sonlu, sabit ve eşit dizileri, ayrıca bir terimin kendinden önceki terimlerle tanımlandığı dizileri göreceksin.
