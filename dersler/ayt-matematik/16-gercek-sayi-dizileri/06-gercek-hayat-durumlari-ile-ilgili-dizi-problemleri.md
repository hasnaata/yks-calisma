---
baslik: Gerçek Hayat Durumları ile İlgili Dizi Problemleri
ders: ayt-matematik
sure: 25 dk
kaynak: MEBİ Konu Özeti 10ce58779b
guncelleme: 2026-12-12
---
# Gerçek Hayat Durumları ile İlgili Dizi Problemleri

<div class="giris" dir="rtl" lang="ar">

**الدرس ده عن إيه؟** عن إزاي تحوّل موقف من الحياة لمتتالية (dizi) وتحلّه: كراسي المسرح، فلوس بتزيد كل سنة، بكتيريا بتتضاعف، وكورة بتنط.

- هتتعرف على متتالية فيبوناتشي (Fibonacci dizisi): كل حد فيها مجموع الحدين اللي قبله، وهتشوف حكاية الأرانب اللي طلعت منها.
- هتعرف إمتى الموقف يبقى متتالية حسابية (aritmetik dizi): لما بنزوّد نفس المقدار كل مرة، وإمتى يبقى متتالية هندسية (geometrik dizi): لما بنضرب في نفس الرقم كل مرة.
- هتتعلم تاخد بالك من رقم الحد: «بعد ٣ سنين» مش دايمًا هو الحد التالت.

**ليه مهم؟** أسئلة AYT في الموضوع ده غالبًا بتيجي على شكل حكاية من الحياة، والمطلوب تعرف نوع المتتالية وتختار القانون الصح.

لو فهمت الحكاية صح، الحساب نفسه بيبقى سهل.

</div>

**Bu dersin sonunda:** bir günlük hayat durumunu Fibonacci, aritmetik ya da geometrik diziyle modelleyip istenen terimi ya da toplamı doğru terim numarasıyla bulabileceksin.

> **AYT'de yeri:** Bu konudan "Bir salonda ilk sırada 20 koltuk var, her sıra bir öncekinden 2 fazla…", "Fiyat her yıl %10 artıyor…", "Top her sıçramada önceki yüksekliğin $\frac{3}{4}$'ü kadar yükseliyor…" ya da "$a_n = a_{n-1} + a_{n-2}$ bağıntısıyla tanımlanan dizide…" diye başlayan sorular gelir. Zor kısım hesap değil, modeli doğru kurmaktır.

## Önce hatırla

<details><summary>Sonlu toplamlardan: $\sum_{k=1}^{6} (2k + 1)$ toplamı kaçtır?</summary>
$2\sum_{k=1}^{6} k + \sum_{k=1}^{6} 1 = 2 \cdot 21 + 6 = 48$. Kontrol: $3 + 5 + 7 + 9 + 11 + 13 = 48$. Sabit $1$, altı kez eklenir.
</details>

<details><summary>Sonlu toplamlardan: $5 + 10 + 20 + 40 + 80 + 160$ toplamını formülle bul.</summary>
Geometrik dizi, $a_1 = 5$, $r = 2$, 6 terim: $S_6 = 5 \cdot \frac{2^6 - 1}{2 - 1} = 5 \cdot 63 = 315$.
</details>

## Fibonacci dizisi

### Tavşan problemi

İtalyan matematikçi Leonardo Fibonacci, kitaplarından birinde şöyle bir problem sorar: Yeni doğmuş bir çift tavşan, doğduğu ilk iki ay yavru yapmaz; üçüncü aydan başlayarak her ay bir çift yavru yapar. Bir çiftle başlanırsa her ay kaç çift tavşan olur? (Tavşanların öldüğü düşünülmez.)

**Örnek.** Ay ay sayalım:

- **1. ay:** Yeni doğan 1 çift var.
- **2. ay:** Bu çift henüz yavrulamaz; yine 1 çift.
- **3. ay:** İlk çift bir çift yavru yapar: $1 + 1 = 2$ çift.
- **4. ay:** İlk çift yine yavrular, geçen ay doğan çift henüz yavrulamaz: $2 + 1 = 3$ çift.
- **5. ay:** Yavru yapabilecek yaşta 2 çift var: $3 + 2 = 5$ çift.

Her ay, bir önceki aydaki bütün çiftler yerinde durur; üstüne, **iki ay önce** var olan her çift bir çift yavru ekler.

![Altı satır, her satır bir ay. Mavi daireler önceki aydan kalan çiftler, yeşil daireler o ay doğan çiftler. 1. ay: 1 yeşil. 2. ay: 1 mavi. 3. ay: 1 mavi, 1 yeşil, 2 çift. 4. ay: 2 mavi, 1 yeşil, 3 çift. 5. ay: 3 mavi, 2 yeşil, 5 çift. 6. ay: 5 mavi, 3 yeşil, 8 çift.](gorsel/ayt-matematik/16-06-tavsan.svg "Mavilerin sayısı bir önceki ayın toplamı, yeşillerin sayısı iki önceki ayın toplamıdır.")

**Kural.** $1, 1, 2, 3, 5, 8, 13, 21, 34, 55, \dots$ biçiminde devam eden diziye **Fibonacci dizisi** denir. İlk iki terimi $1$'dir, sonraki her terim kendinden önceki iki terimin toplamıdır:

$$a_1 = 1, \quad a_2 = 1, \quad a_n = a_{n-1} + a_{n-2} \quad (n > 2)$$

Terimleri önceki terimlerle tanımlandığı için Fibonacci dizisi bir **indirgemeli dizidir**. Tavşan probleminde 12. ayın sonunda $a_{12} = 144$ çift tavşan olur.

### Genel terim

Fibonacci dizisinin genel terimi de bir formülle yazılabilir:

$$a_n = \frac{1}{\sqrt{5}}\left[\left(\frac{1 + \sqrt{5}}{2}\right)^{n} - \left(\frac{1 - \sqrt{5}}{2}\right)^{n}\right]$$

Kontrol: $n = 1$ için köşeli parantezin içi $\frac{2\sqrt{5}}{2} = \sqrt{5}$, yani $a_1 = 1$. İçinde $\sqrt{5}$ olmasına rağmen formül her $n$ için tam sayı verir. Soru çözerken çoğunlukla bu formül değil, **indirgeme bağıntısı** kullanılır: terimleri sırayla toplayarak ilerlemek daha hızlıdır.

### İki gözlem

**1. Ardışık terimlerin oranı.** $\frac{8}{5} = 1{,}6$; $\frac{13}{8} = 1{,}625$; $\frac{21}{13} \approx 1{,}615$; $\frac{34}{21} \approx 1{,}619$; $\frac{55}{34} \approx 1{,}618$. Oran, genel terimdeki $\frac{1 + \sqrt{5}}{2} \approx 1{,}618$ sayısına gittikçe yaklaşır. Bu sayıya **altın oran** denir.

![Kenarları 1, 1, 2, 3, 5 ve 8 birim olan kareler, birlikte 13'e 8'lik bir dikdörtgen oluşturuyor. Her karenin içinden çeyrek çember yayı geçiyor; yaylar birleşip en küçük kareden dışa doğru açılan kırmızı bir sarmal çiziyor.](gorsel/ayt-matematik/16-06-spiral.svg "Her yeni karenin kenarı, önceki iki karenin kenarlarının toplamıdır. Oluşan dikdörtgenin kenarları da ardışık Fibonacci sayılarıdır (8 ve 13).")

**2. İlk $n$ terimin toplamı.** $1 + 1 = 2 = 3 - 1$; $1 + 1 + 2 = 4 = 5 - 1$; $1 + 1 + 2 + 3 = 7 = 8 - 1$. Genel olarak

$$a_1 + a_2 + \dots + a_n = a_{n+2} - 1$$

Örneğin ilk 5 terimin toplamı $1 + 1 + 2 + 3 + 5 = 12 = a_7 - 1 = 13 - 1$.

Fibonacci sayıları doğada da karşına çıkar: ayçiçeği tablasındaki tohumlar sağa ve sola dönen sarmallar çizer ve bu sarmalların sayısı çoğu zaman ardışık iki Fibonacci sayısıdır (örneğin 34 ve 55).

![Yakından çekilmiş bir ayçiçeği tablası. Tohumlar merkezden dışa doğru, biri saat yönünde, öbürü ters yönde kıvrılan iki sarmal takımı oluşturuyor.](gorsel/ayt-matematik/16-06-aycicegi.jpg "Merkezden kenara giden sarmalları izle: bir takım sağa, öbürü sola kıvrılır. Görsel: Chiswick Chap, CC BY-SA 3.0.")

> **Tuzak:** Fibonacci benzeri bir dizide ilk iki terim $1$ ve $1$ olmak zorunda değildir. $a_1 = 2$, $a_2 = 5$ ve $a_n = a_{n-1} + a_{n-2}$ ise dizi $2, 5, 7, 12, 19, \dots$ olur. Kuralı uygula, ezberlenmiş $1, 1, 2, 3$ dizisini yazma.

## Sabit miktar ekleniyorsa: aritmetik dizi

**Örnek.** Bir tiyatro salonunun ilk sırasında 20 koltuk var; her sırada bir öncekinden 2 koltuk fazla. Salonda 15 sıra varsa son sırada kaç koltuk, salonda toplam kaç koltuk vardır?

Koltuk sayıları $20, 22, 24, \dots$: $a_1 = 20$, $d = 2$.

- Son sıra: $a_{15} = 20 + 14 \cdot 2 = 48$ koltuk.
- Toplam: $S_{15} = \frac{15}{2}(20 + 48) = 15 \cdot 34 = 510$ koltuk.

**Kural.** Her adımda **aynı miktar eklenen ya da çıkarılan** durumlar aritmetik dizidir: her yıl aynı miktarda artan maaş, her gün aynı miktar artırılan koşu mesafesi, her sırada sabit sayıda artan koltuk ya da tuğla. Ortak fark, bir adımdaki değişimdir.

## Sabit oranla çarpılıyorsa: geometrik dizi

**Örnek 1 (çoğalma).** Bir kültürde başlangıçta 500 bakteri var ve bakteri sayısı her 20 dakikada 2 katına çıkıyor. 2 saat sonra kaç bakteri olur?

2 saat $= 120$ dakika, yani $\frac{120}{20} = 6$ kez ikiye katlanma. Bakteri sayısı $500 \cdot 2^6 = 500 \cdot 64 = 32\,000$.

| Geçen süre | 0 dk | 20 dk | 40 dk | … | 120 dk |
|---|---|---|---|---|---|
| Katlanma sayısı | 0 | 1 | 2 | … | 6 |
| Bakteri | 500 | 1000 | 2000 | … | 32 000 |

Tablodaki sayılar dizinin terimleri olarak yazılırsa $a_1 = 500$ ve 2 saat sonraki sayı $a_7 = 500 \cdot 2^{6}$ olur. Başlangıç birinci terimdir; bu yüzden "6 katlanma sonra" 7. terimdir.

**Örnek 2 (yüzde artış).** Fiyatı 2000 TL olan bir ürünün fiyatı her yıl bir önceki yılın fiyatının %10'u kadar artıyor. 3 yıl sonra fiyat kaç TL olur?

%10 artış, $1{,}1$ ile çarpmak demektir: $2000 \cdot 1{,}1^3 = 2000 \cdot 1{,}331 = 2662$ TL. Her yıl aynı miktar ($200$ TL) eklenseydi fiyat $2600$ TL olurdu; fark, artışın her yıl **yeni fiyat** üzerinden hesaplanmasından gelir.

**Örnek 3 (değer kaybı).** $800\,000$ TL'lik bir araç her yıl değerinin %25'ini kaybediyor. 2 yıl sonra değeri: $800\,000 \cdot 0{,}75^2 = 450\,000$ TL. %25 azalış, $0{,}75$ ile çarpmaktır.

**Örnek 4 (sıçrayan top).** 16 m yükseklikten bırakılan bir top, her yere çarpışında bir önceki düştüğü yüksekliğin $\frac{3}{4}$'ü kadar yükseliyor. Top yere 3. kez çarptığında toplam kaç metre yol almıştır?

![Yatay zemin. Mavi top 16 metreden dik düşüyor ve 1. çarpma noktasına iniyor. Sonra 12 metre yüksekliğe çıkan bir yay çizip 2. çarpma noktasına, oradan 9 metrelik bir yay çizip 3. çarpma noktasına iniyor. Sonraki yay noktalı.](gorsel/ayt-matematik/16-06-top.svg "İlk düşüş bir kez, sonraki her yükseklik iki kez (çıkış ve iniş) yol olur.")

Yükseklikler $16, 12, 9, \dots$ ($r = \frac{3}{4}$). İlk düşüşten sonra top 12 m çıkar, 12 m iner (2. çarpma), 9 m çıkar, 9 m iner (3. çarpma):

$$16 + 2 \cdot 12 + 2 \cdot 9 = 16 + 24 + 18 = 58 \text{ m}$$

**Kural.** Her adımda **aynı sayıyla çarpılan** durumlar geometrik dizidir. Yüzde $p$ artış $1 + \frac{p}{100}$ ile, yüzde $p$ azalış $1 - \frac{p}{100}$ ile çarpmaktır. Başlangıç değeri $a_1$ ise $k$ adım sonraki değer $a_1 \cdot r^k$, yani dizinin $(k+1)$'inci terimidir.

### Modeli seç

| Durumda ne oluyor? | Dizi | Kullan |
|---|---|---|
| Her adımda aynı miktar ekleniyor | Aritmetik | $a_n = a_1 + (n-1)d$, $S_n = \frac{n}{2}(a_1 + a_n)$ |
| Her adımda aynı sayıyla çarpılıyor | Geometrik | $a_n = a_1 \cdot r^{n-1}$, $S_n = a_1 \cdot \frac{1 - r^n}{1 - r}$ |
| Her terim önceki iki terimin toplamı | Fibonacci türü | $a_n = a_{n-1} + a_{n-2}$ ile sırayla ilerle |

## ÖSYM tuzakları

> **Terim numarasını kaydırmak:** "Başlangıçta 500, her saat 2 katı" ise 3 saat sonra $500 \cdot 2^3$ olur, $500 \cdot 2^2$ değil. Başlangıç değeri $a_1$ ise $k$ adım sonrası $a_{k+1}$'dir.

> **Yüzde artışı sabit miktar sanmak:** Her yıl %10 artış, her yıl ilk fiyatın %10'u kadar artış değildir. Çarpan $1{,}1$'dir ve her yıl yeni değere uygulanır.

> **Sıçrayan topta ilk düşüşü iki kez saymak:** İlk düşüş yalnızca iner; sonraki her yükseklik bir çıkış, bir iniştir ve iki kez yazılır.

> **Toplam ile terimi karıştırmak:** "20. sırada kaç koltuk var?" terim ($a_{20}$), "salonda kaç koltuk var?" toplamdır ($S_{20}$). Soru kökünü dikkatle oku.

> **Fibonacci türü dizide başlangıcı ezberden yazmak:** İlk iki terim soruda verilir; $a_n = a_{n-1} + a_{n-2}$ kuralını bu terimlerle başlat.

## Kendini dene

### Soru 1
Bir $(a_n)$ dizisi $a_1 = 2$, $a_2 = 3$ ve $n > 2$ için $a_n = a_{n-1} + a_{n-2}$ bağıntısıyla tanımlanıyor.

Buna göre $a_6$ kaçtır?

A) $13$
B) $18$
C) $21$
D) $26$
E) $34$

**Cevap:** C
**Çözüm:** Terimler $2, 3, 5, 8, 13, 21$; altıncı terim $21$. $13$ beşinci terimdir. Diziyi $1, 1, 2, \dots$ diye ezberden başlatan $a_6 = 8$ bulur; $34$ ise yedinci terimdir.

### Soru 2
Bir hücre kültürü 3 hücreyle başlıyor ve her saat sonunda hücre sayısı 2 katına çıkıyor. 5 saat sonra kültürde kaç hücre olur?

A) $30$
B) $48$
C) $93$
D) $96$
E) $192$

**Cevap:** D
**Çözüm:** 5 saatte 5 katlanma olur: $3 \cdot 2^5 = 96$. Başlangıcı $a_1$ sayıp 5 saat sonrasını $a_5 = 3 \cdot 2^4$ sanan $48$ bulur; $93 = 3 + 6 + \dots + 48$ bir toplamdır, sorulan değil.

### Soru 3
Bir kerestecide kütükler üst üste yığılmıştır. En alt sırada 15 kütük vardır ve her sırada bir alttakinden 1 eksik kütük bulunur. En üst sırada 6 kütük olduğuna göre yığında toplam kaç kütük vardır?

A) $99$
B) $105$
C) $110$
D) $120$
E) $210$

**Cevap:** B
**Çözüm:** Sıralar $15, 14, \dots, 6$: $15 - 6 + 1 = 10$ sıra. Toplam $\frac{10}{2}(15 + 6) = 105$. Sıra sayısını $15 - 6 = 9$ alıp $15$'ten $7$'ye kadar toplayan $99$, $11$ sıra alıp $5$'e kadar inen $110$ bulur; $210$, ikiye bölmeyi unutmaktır.

## Özet kartı

- Fibonacci: $a_1 = a_2 = 1$, $a_n = a_{n-1} + a_{n-2}$ ($n > 2$); $1, 1, 2, 3, 5, 8, 13, 21, 34, 55, \dots$
- Fibonacci indirgemeli bir dizidir; ardışık terimlerin oranı altın orana ($\approx 1{,}618$) yaklaşır.
- İlk $n$ Fibonacci sayısının toplamı $a_{n+2} - 1$'dir.
- Aynı miktar ekleniyorsa aritmetik, aynı sayıyla çarpılıyorsa geometrik dizi kur.
- %$p$ artış: $\times\left(1 + \frac{p}{100}\right)$; %$p$ azalış: $\times\left(1 - \frac{p}{100}\right)$.
- Başlangıç $a_1$ ise $k$ adım sonrası $a_1 \cdot r^k$; terim mi toplam mı sorulduğuna bak.

## Sonraki adım

Alıştırmaya geç (aşağıdaki düğme). Sonraki ders **Limit Kavramı**: Fibonacci oranlarının $1{,}618$'e "yaklaşması" gibi, bir fonksiyonun bir değere yaklaşmasını matematiksel olarak ifade etmeyi öğreneceksin.
