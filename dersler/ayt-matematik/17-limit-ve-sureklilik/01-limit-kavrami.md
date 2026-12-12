---
baslik: Limit Kavramı
ders: ayt-matematik
sure: 20 dk
kaynak: MEBİ Konu Özeti b6720c529a
guncelleme: 2026-12-12
---
# Limit Kavramı

<div class="giris" dir="rtl" lang="ar">

**الدرس ده عن إيه؟** عن فكرة النهاية (limit): لما x تقرّب من رقم معيّن من غير ما توصله، قيمة الدالة بتقرّب من إيه؟

- هتعرف الفرق بين التقريب من الشمال (soldan yaklaşma) والتقريب من اليمين (sağdan yaklaşma)، وإزاي تكتب كل واحد فيهم بالرموز.
- هتتعلم إن النهاية موجودة بس لما النهاية من الشمال (soldan limit) تساوي النهاية من اليمين (sağdan limit).
- هتقرا النهايات من الرسمة، وتعرف النقط الحرجة (kritik noktalar) اللي فيها قطع في الرسم.

**ليه مهم؟** أسئلة «اقرا النهاية من الرسمة» بتيجي كتير في AYT، وفي الاختيارات دايمًا إجابة بتلخبط بين النهاية وقيمة الدالة.

الفكرة جديدة عليك، فخد وقتك مع الأمثلة والرسومات.

</div>

**Bu dersin sonunda:** soldan ve sağdan yaklaşmayı gösterimiyle yazabilecek, bir fonksiyonun bir noktadaki soldan, sağdan limitini ve limitini grafikten okuyup limitin var olup olmadığına karar verebileceksin.

> **AYT'de yeri:** Limit sorularının çoğu bir grafikle gelir: "Grafiği verilen $f$ için $\lim\limits_{x \to 1^-} f(x) + \lim\limits_{x \to 3} f(x) + f(2)$ kaçtır?", "Hangi noktada limit yoktur?", "Aşağıdakilerden hangisi doğrudur?". Limitle fonksiyon değerini karıştıran seçenekler her zaman vardır.

## Önce hatırla

<details><summary>Dizi problemlerinden: Fibonacci dizisinin ilk iki terimi 1'dir ve her terim önceki iki terimin toplamıdır. Dizinin 8. terimi kaçtır?</summary>
Terimler $1, 1, 2, 3, 5, 8, 13, 21$. Sekizinci terim $21$'dir. İndirgeme bağıntısı: $a_1 = a_2 = 1$, $a_n = a_{n-1} + a_{n-2}$ ($n > 2$).
</details>

<details><summary>Dizi problemlerinden: Fibonacci dizisinde ardışık terimlerin oranlarını hesapla: $\frac{13}{8}$, $\frac{21}{13}$, $\frac{34}{21}$. Ne fark ediyorsun?</summary>
$\frac{13}{8} = 1{,}625$, $\frac{21}{13} \approx 1{,}615$, $\frac{34}{21} \approx 1{,}619$. Oranlar hiçbir zaman tam olarak aynı olmuyor ama gittikçe $1{,}618$ civarındaki bir sayıya **yaklaşıyor**. "Bir sayıya yaklaşma" fikri, bu dersin konusu olan limitin özüdür.
</details>

## Yaklaşma: soldan ve sağdan

**Örnek.** $x$ değişkeni $3$'e iki yoldan yaklaşabilir:

- $2{,}5;\ 2{,}8;\ 2{,}9;\ 2{,}99;\ 2{,}999; \dots$ $3$'ten küçük değerlerle **artarak**.
- $3{,}5;\ 3{,}2;\ 3{,}1;\ 3{,}01;\ 3{,}001; \dots$ $3$'ten büyük değerlerle **azalarak**.

İki durumda da $x$ hiçbir zaman $3$ olmaz; yalnızca $3$'e istediğimiz kadar yakın olur.

![İki sayı doğrusu. Üsttekinde 2,5; 2,8; 2,9 ve 2,97 noktaları kırmızı, 3 içi boş; sağa doğru bir ok ve x → 3⁻ soldan yazısı. Alttakinde 3,5; 3,2; 3,1 ve 3,03 noktaları mavi, 3 içi boş; sola doğru bir ok ve x → 3⁺ sağdan yazısı.](gorsel/ayt-matematik/17-01-yaklasim.svg "3'teki içi boş daire, x'in 3 değerini hiç almadığını gösterir. Noktalar 3'e gittikçe sıklaşır.")

**Kural.**

| Yaklaşım | Anlamı | Gösterim |
|---|---|---|
| Soldan yaklaşma | $x$, $a$'dan küçük değerlerle artarak $a$'ya yaklaşır | $x \to a^-$ |
| Sağdan yaklaşma | $x$, $a$'dan büyük değerlerle azalarak $a$'ya yaklaşır | $x \to a^+$ |

$x \to a^-$ ve $x \to a^+$ gösterimlerinde $x$, $a$ değerini **almaz**. Üstteki "$-$" ve "$+$" işaretleri sayının işareti değildir: $x \to (-2)^+$ demek, $x$ değerleri $-1{,}9;\ -1{,}99; \dots$ gibi $-2$'den büyük sayılarla $-2$'ye yaklaşıyor demektir.

## Soldan limit ve sağdan limit

**Örnek.** Aşağıdaki $f$ fonksiyonunda $x$, $2$'ye yaklaşırken $f(x)$ değerlerine bakalım.

![Koordinat düzleminde iki parçalı bir grafik. x = 2'nin solunda bir doğru (2, 3) noktasındaki içi boş daireye yükseliyor; kırmızı ok bu noktayı gösteriyor, soldan limit 3 yazıyor. x = 2'nin sağında bir eğri (2, 1) noktasındaki dolu noktadan başlıyor; mavi ok bu noktayı gösteriyor, sağdan limit 1 yazıyor.](gorsel/ayt-matematik/17-01-sol-sag.svg "Okları izle: x soldan 2'ye gelirken grafik 3'e, sağdan gelirken 1'e yaklaşıyor. Dolu nokta f(2) = 1'i gösterir.")

- $x \to 2^-$ iken grafiğin sol parçası $3$ yüksekliğine yaklaşıyor. Bu sayıya **soldan limit** denir: $\lim\limits_{x \to 2^-} f(x) = 3$.
- $x \to 2^+$ iken grafiğin sağ parçası $1$ yüksekliğine yaklaşıyor. Bu sayıya **sağdan limit** denir: $\lim\limits_{x \to 2^+} f(x) = 1$.
- Dolu nokta $f(2) = 1$ olduğunu söyler.

Burada iki yön farklı sayılara gidiyor. $f(x)$'in tek bir değere yaklaştığı söylenemez: $\lim\limits_{x \to 2} f(x)$ **yoktur**.

**Kural.** $x$, $a$'ya soldan yaklaşırken $f(x)$ değerleri $L_1$ gerçek sayısına yaklaşıyorsa $\lim\limits_{x \to a^-} f(x) = L_1$; sağdan yaklaşırken $L_2$'ye yaklaşıyorsa $\lim\limits_{x \to a^+} f(x) = L_2$ yazılır. Grafikte limit, $x$ ekseninde değil **$y$ ekseninde** okunur: eğrinin yaklaştığı yüksekliktir.

$$\lim_{x \to a^-} f(x) = \lim_{x \to a^+} f(x) = L \ \text{ ise } \ \lim_{x \to a} f(x) = L$$

$$\lim_{x \to a^-} f(x) \neq \lim_{x \to a^+} f(x) \ \text{ ise } \ \lim_{x \to a} f(x) \text{ yoktur.}$$

## Limit, fonksiyonun değeri değildir

**Örnek.** $g(x) = \dfrac{x^2 - 4}{x - 2}$ fonksiyonu $x = 2$'de tanımsızdır (payda $0$ olur). Yine de $2$'nin yakınındaki değerlere bakalım:

| $x$ | $1{,}9$ | $1{,}99$ | $1{,}999$ | $2$ | $2{,}001$ | $2{,}01$ | $2{,}1$ |
|---|---|---|---|---|---|---|---|
| $g(x)$ | $3{,}9$ | $3{,}99$ | $3{,}999$ | tanımsız | $4{,}001$ | $4{,}01$ | $4{,}1$ |

Soldan da sağdan da değerler $4$'e yaklaşıyor: $\lim\limits_{x \to 2} g(x) = 4$. Fonksiyon $2$'de tanımlı olmadığı hâlde limit **vardır**. (Bu tür ifadelerin limitini cebirle bulmayı "Limitte Belirsizlik Durumları" dersinde öğreneceksin.)

**Kural.** Limit, $x$'in $a$'ya **yaklaşırken** $f(x)$'in nereye gittiğini söyler; $x = a$ anında ne olduğuyla ilgilenmez. Bu yüzden:

- Limitin var olup olmaması, fonksiyonun o noktada tanımlı olup olmamasına bağlı değildir.
- Fonksiyon o noktada tanımlı olsa bile limit, fonksiyonun o noktadaki değerinden **farklı** olabilir.

## Kritik noktalar ve grafikten limit okuma

Bir fonksiyonun grafiğinde **kopukluk** olan noktalara **kritik noktalar** denir: delik (içi boş daire), sıçrama ya da yerinden ayrılmış tek bir nokta. Limit sorularında yalnızca bu noktalarda dikkatli olman gerekir.

**Örnek.** Aşağıda $f$ fonksiyonunun grafiği var. $x = -3$, $-1$, $1$ ve $3$ için limitleri ve fonksiyon değerlerini okuyalım.

![Koordinat düzleminde iki parçalı bir eğri. Sol parça aşağıdan yükseliyor, (−3, −1) noktasından geçiyor; (−1, 2) noktasında içi boş daire var, bu noktanın tam üstünde (−1, 4) dolu noktası duruyor; sol parça (1, 3) noktasındaki içi boş dairede bitiyor. Sağ parça (1, 1) dolu noktasından başlıyor, (3, 2) noktasında içi boş daire var ve yükselerek devam ediyor.](gorsel/ayt-matematik/17-01-kritik.svg "Kritik noktalar x = −1, 1 ve 3. Her birinde önce eğrinin iki taraftan yaklaştığı yüksekliğe, sonra dolu noktaya bak.")

| $a$ | Soldan limit | Sağdan limit | $\lim\limits_{x \to a} f(x)$ | $f(a)$ | Grafikte ne var? |
|---|---|---|---|---|---|
| $-3$ | $-1$ | $-1$ | $-1$ | $-1$ | Kopukluk yok, kritik değil |
| $-1$ | $2$ | $2$ | $2$ | $4$ | Delik, değer yukarıda |
| $1$ | $3$ | $1$ | yok | $1$ | Sıçrama |
| $3$ | $2$ | $2$ | $2$ | tanımsız | Delik, dolu nokta yok |

- $x = -1$'de eğri iki taraftan $2$'ye gidiyor; yukarıdaki dolu nokta yalnızca $f(-1) = 4$ olduğunu söyler, limiti değiştirmez.
- $x = 1$'de soldan $3$'e, sağdan $1$'e gidiliyor: limit yok. $f(1) = 1$ olması bunu değiştirmez.
- $x = -3$ kritik nokta değil; burada limit doğrudan fonksiyonun değeridir.

![Karar şeması: x → a için limit. a kritik nokta mı? Hayırsa limit f(a)'ya eşittir. Evetse soldan ve sağdan limitleri bul; ikisi eşitse limit vardır ve ortak değerdir, eşit değilse limit yoktur.](gorsel/ayt-matematik/17-01-karar.svg "Her limit sorusunda ilk soru: nokta kritik mi?")

**Kural.** Limiti araştırılan nokta kritik nokta **değilse** fonksiyonun limiti, fonksiyonun o noktadaki değerine eşittir. Kritik noktada ise sağdan ve soldan limitler ayrı ayrı incelenir.

## ÖSYM tuzakları

> **Dolu noktayı limit sanmak:** Grafikte yerinden ayrılmış dolu nokta $f(a)$'dır. Limit, eğrinin iki taraftan yaklaştığı yüksekliktir. Seçeneklerde hep $f(a)$'yı limit yerine koyan cevap bulunur.

> **Tanımsız noktada "limit yok" demek:** Fonksiyon $a$'da tanımsız olabilir ama iki taraftan aynı sayıya gidiliyorsa limit vardır.

> **Tek tarafa bakmak:** Sıçrama noktasında $f(a)$ sağ parçadaysa sağdan limit $f(a)$'ya eşit olabilir; ama soldan limit farklıysa limit yine **yoktur**.

> **Üstteki işareti sayının işareti sanmak:** $x \to 3^-$, "$-3$'e yaklaşma" değildir; $3$'e soldan, yani $3$'ten küçük değerlerle yaklaşmadır.

> **Köşeyi kopukluk sanmak:** Grafiğin sivri bir köşe yaptığı ama kopmadığı nokta kritik nokta değildir; orada limit vardır ve fonksiyonun değerine eşittir.

## Kendini dene

### Soru 1
Bir $f$ fonksiyonu ve bir $a$ gerçek sayısı için aşağıdaki ifadeler veriliyor.

I. $f$, $x = a$'da tanımsızsa $\lim\limits_{x \to a} f(x)$ yoktur.

II. $\lim\limits_{x \to a^-} f(x) = \lim\limits_{x \to a^+} f(x) = 5$ ise $\lim\limits_{x \to a} f(x) = 5$ olur.

III. $\lim\limits_{x \to a} f(x)$ varsa bu limit $f(a)$'ya eşittir.

Bu ifadelerden hangileri her zaman doğrudur?

A) Yalnız I
B) Yalnız II
C) I ve II
D) II ve III
E) I, II ve III

**Cevap:** B
**Çözüm:** II limitin tanımıdır, doğrudur. I yanlıştır: $\frac{x^2 - 4}{x - 2}$ fonksiyonu $2$'de tanımsız ama limiti $4$'tür. III yanlıştır: grafikte yerinden ayrılmış nokta varsa limit $f(a)$'dan farklıdır.

### Soru 2
$x \to 5^-$ gösteriminde $x$ aşağıdaki değerlerden hangisini **alamaz**?

A) $4$
B) $4{,}5$
C) $4{,}9$
D) $4{,}999$
E) $5$

**Cevap:** E
**Çözüm:** $x \to 5^-$ ifadesinde $x$, $5$'ten küçük değerlerle $5$'e yaklaşır ama $5$ değerini hiç almaz. $4$, $4{,}5$, $4{,}9$, $4{,}999$ sayılarının hepsi $5$'ten küçüktür ve yaklaşma sırasında alınabilir.
### Soru 3
Bir $f$ fonksiyonunun grafiği $x = 2$'de kopuyor: sol parça $(2, 4)$ noktasındaki **dolu** noktada bitiyor, sağ parça $(2, 1)$ noktasındaki **içi boş** daireden başlayıp yükseliyor. Buna göre aşağıdakilerden hangisi doğrudur?

A) $\lim\limits_{x \to 2^+} f(x) = 4$
B) $\lim\limits_{x \to 2} f(x) = 4$
C) $f(2) = 1$
D) $\lim\limits_{x \to 2^-} f(x) = f(2)$
E) $\lim\limits_{x \to 2} f(x) = 1$

**Cevap:** D
**Çözüm:** Sol parça $4$ yüksekliğine gidiyor ve dolu nokta sol parçada: soldan limit $4$, $f(2) = 4$, D doğru. Sağ parça $1$'e yaklaşır (içi boş daire limiti değiştirmez); iki yön farklı olduğu için limit yoktur, B ve E yanlış. A sağdan limiti dolu noktadan, C ise $f(2)$'yi içi boş daireden okur.


## Özet kartı

- $x \to a^-$: $a$'dan küçük değerlerle, $x \to a^+$: $a$'dan büyük değerlerle yaklaşma; $x$, $a$ değerini almaz.
- Soldan ve sağdan limit, eğrinin yaklaştığı **yüksekliktir** ($y$ değeri).
- Sol limit $=$ sağ limit ise limit vardır ve bu ortak değere eşittir; farklıysa limit yoktur.
- Limit, $f(a)$'dan farklı olabilir; $f$, $a$'da tanımsız olsa da limit olabilir.
- Kopukluk olan noktalar kritik noktadır; orada iki yönü ayrı incele.
- Kritik olmayan noktada limit $= f(a)$.

## Sonraki adım

Alıştırmaya geç (aşağıdaki düğme). Sonraki ders **Limit Özellikleri ve Uygulamaları**: grafik olmadan, fonksiyonun kuralından limit hesaplamayı ve parçalı fonksiyonlarda sol ve sağ limiti kurala göre bulmayı öğreneceksin.
