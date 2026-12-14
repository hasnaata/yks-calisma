---
baslik: Süreklilik
ders: ayt-matematik
sure: 20 dk
kaynak: MEBİ Konu Özeti 5c252e8174
guncelleme: 2026-12-14
---
# Süreklilik

<div class="giris" dir="rtl" lang="ar">

**الدرس ده عن إيه؟** عن الاتصال (süreklilik): إمتى نقول إن الدالة متصلة عند نقطة، يعني رسمتها ماشية من غير ما تتقطع.

- هتعرف الشروط التلاتة: الدالة معرّفة عند النقطة، والنهاية (limit) موجودة، والنهاية تساوي قيمة الدالة.
- هتفرّق بين الاتصال من اليمين (sağdan süreklilik) والاتصال من الشمال (soldan süreklilik).
- هتتعلم إن كثيرات الحدود (polinom) متصلة في كل مكان، وإزاي تلاقي المجهول اللي يخلّي دالة متعددة القواعد (parçalı fonksiyon) متصلة.

**ليه مهم؟** في AYT بييجي سؤال «الدالة متصلة، يبقى المجهول قيمته كام؟» وأسئلة رسم «الدالة مش متصلة عند كام نقطة؟»، وكمان الاتصال أساس درس المشتقة (türev) اللي جاي.

الدرس قصير، والرسومات هتوضّحلك كل حالة.

</div>

**Bu dersin sonunda:** bir fonksiyonun bir noktada sürekli olup olmadığına üç koşulla karar verebilecek, sürekli olduğu en geniş kümeyi yazabilecek ve parçalı bir fonksiyonu sürekli yapan parametreyi bulabileceksin.

> **AYT'de yeri:** "Fonksiyon her $x$ gerçek sayısı için sürekli olduğuna göre $a + b$ kaçtır?", "Grafiği verilen fonksiyon kaç noktada sürekli değildir?" ve "$f$'nin sürekli olduğu en geniş küme nedir?" kalıpları gelir. Limit hesabını (sağdan, soldan limit ve $\frac{0}{0}$) burada yeniden kullanırsın.

## Önce hatırla

<details><summary>Belirsizlik dersinden: $\lim\limits_{x \to 1} \dfrac{x^2 - 1}{x - 1}$ kaçtır?</summary>
Yerine yazınca $\frac{0}{0}$. $\frac{(x - 1)(x + 1)}{x - 1} = x + 1$, $x = 1$ için $2$. Fonksiyon $x = 1$'de tanımsız olsa da limiti vardır.
</details>

<details><summary>Belirsizlik dersinden: $f(x) = \dfrac{x^3 - 4x^2 + x + 6}{x - 2}$ ile $g(x) = x^2 - 2x - 3$ grafikleri nerede ayrılır?</summary>
Yalnızca $x = 2$'de (kritik nokta). $f$'nin grafiğinde orada boş nokta vardır, $g(2) = -3$'tür. Limitleri ikisinde de $-3$'tür.
</details>

## Sürekli ne demek?

Bir grafiği **kalemini kâğıttan kaldırmadan** çizebiliyorsan fonksiyon o aralıkta süreklidir. Bir noktada kalemi kaldırman gerekiyorsa (boşluk, sıçrama ya da yerinden kopmuş bir nokta varsa) fonksiyon orada sürekli değildir. Bu sezgiyi limitle kesin hâle getirelim.

**Örnek.** $f(x) = x^2 + 1$ fonksiyonu $x = 2$'de sürekli midir?

- $f(2) = 5$: fonksiyon $2$'de tanımlı.
- Soldan ve sağdan limit: polinom olduğu için ikisi de $2^2 + 1 = 5$. Limit var ve $5$.
- Limit, fonksiyonun değerine eşit: $5 = 5$.

Üç koşul da sağlanıyor; $f$, $x = 2$'de süreklidir.

**Kural.** $A \subseteq \mathbb{R}$, $f\colon A \to \mathbb{R}$ ve $a \in A$ olsun.

$$\lim_{x \to a^+} f(x) = \lim_{x \to a^-} f(x) = f(a)$$

ise $f$ fonksiyonu $x = a$ noktasında **süreklidir**. Yani: $f(a)$ tanımlı, limit var ve limit $f(a)$'ya eşit. $f$, $A$'nın her noktasında sürekliyse $f$, $A$ kümesinde süreklidir.

![Karar şeması: 1. f(a) tanımlı mı? Hayırsa sürekliliğe bakılmaz. Evetse 2. sağdan ve soldan limit eşit mi? Hayırsa sürekli değil. Evetse 3. limit f(a)'ya eşit mi? Hayırsa sürekli değil, evetse x = a'da sürekli.](gorsel/ayt-matematik/17-04-karar.svg "Üç soruyu sırayla sor. Birine hayır cevabı geldiği anda dur.")

### Sağdan ve soldan süreklilik

Yalnızca bir yandaki limite bakmak da işe yarar:

| Eşitlik | Anlamı |
|---|---|
| $\lim\limits_{x \to a^+} f(x) = f(a)$ | $f$, $x = a$'da **sağdan süreklidir** |
| $\lim\limits_{x \to a^-} f(x) = f(a)$ | $f$, $x = a$'da **soldan süreklidir** |
| İkisi birden | $f$, $x = a$'da süreklidir |

## Dört durum

Aşağıda dört fonksiyonun $x = a$ civarındaki grafiği var.

![Dört küçük grafik. f: a noktasından kopmadan geçen yeşil eğri, a'daki nokta dolu. g: kırmızı eğri a'da b yüksekliğinde boş bir noktadan geçiyor, g(a) ise daha aşağıda dolu bir nokta. t: sarı doğru a'da boş bir noktadan geçiyor, başka nokta yok. h: mavi grafik a'da kopuyor; sol parça a'da dolu bir noktada bitiyor, sağ parça daha yukarıda boş bir noktadan başlıyor.](gorsel/ayt-matematik/17-04-dort-durum.svg "Her grafikte a'daki noktaya bak: dolu mu, boş mu, iki yandan gelen parçalar aynı yere mi varıyor?")

| Fonksiyon | $x = a$'da tanımlı mı? | Limit var mı? | Limit $=$ değer mi? | Sonuç | Sürekli olduğu en geniş küme |
|---|---|---|---|---|---|
| $f$ | Evet | Evet | Evet | Sürekli | $\mathbb{R}$ |
| $g$ | Evet | Evet, $b$ | Hayır, $g(a) \ne b$ | Sürekli değil | $\mathbb{R} - \{a\}$ |
| $t$ | Hayır | Evet | — | Sürekliliğe bakılmaz | $\mathbb{R} - \{a\}$ |
| $h$ | Evet | Hayır (sıçrama) | — | Sürekli değil | $\mathbb{R} - \{a\}$ |

- $g$'de limit vardır ama fonksiyonun değeri "yerinden kopmuştur".
- $t$, $a$'da tanımsızdır; tanım kümesinde olmayan bir noktada süreklilik araştırılmaz. Yine de sürekli olduğu en geniş küme $a$'yı içermez.
- $h$'de soldan ve sağdan limitler farklıdır. Şekilde $h(a)$ soldan limite eşittir: $h$, $a$'da **soldan süreklidir** ama sağdan sürekli değildir.

## Hangi fonksiyonlar her yerde süreklidir?

**Polinom fonksiyonlar.** Tanım kümeleri $\mathbb{R}$'dir ve her noktadaki limit o noktadaki değere eşittir. Bu yüzden her polinom her $x$ gerçek sayısı için süreklidir: $3x^5 - x + 7$, $x^2 + 1$, sabit fonksiyonlar...

**Rasyonel fonksiyonlar.** $f$ ve $g$ polinom olmak üzere $h(x) = \dfrac{f(x)}{g(x)}$ fonksiyonu, paydayı sıfır yapmayan her noktada, yani tanımlı olduğu en geniş kümede süreklidir.

**Örnek 1.** $h(x) = \dfrac{x + 1}{x^2 - 4}$: payda $x = 2$ ve $x = -2$'de sıfır. Sürekli olduğu en geniş küme $\mathbb{R} - \{-2, 2\}$.

**Örnek 2.** $k(x) = \dfrac{2x}{x^2 + 1}$: $x^2 + 1 \ge 1$, payda hiç sıfır olmaz. $k$, $\mathbb{R}$'de süreklidir.

**Kural.** Rasyonel fonksiyonda sürekli olduğu en geniş kümeyi bulmak için paydayı sıfıra eşitle; bulduğun kökleri $\mathbb{R}$'den çıkar. Payda ikinci dereceden ve diskriminantı negatifse kök yoktur, fonksiyon her yerde süreklidir.

### Kapalı aralıkta süreklilik

$[a, b]$ aralığında tanımlı bir fonksiyon $(a, b)$ açık aralığında sürekli, $x = a$'da **sağdan** sürekli ve $x = b$'de **soldan** sürekli ise $f$, $[a, b]$ aralığında süreklidir. Uç noktalarda yalnızca aralığın içinde kalan yandan bakılır; çünkü aralığın dışında fonksiyon tanımlı değildir.

## Parçalı fonksiyonu sürekli yapmak

Parçaların kendisi polinomsa her parça kendi aralığında süreklidir. Tek şüpheli yer, kuralın değiştiği **kritik noktadır**.

**Örnek 1.**

$$f(x) = \begin{cases} x^2 + a, & x < 1 \\ 3x - 1, & x \ge 1 \end{cases}$$

her $x$ gerçek sayısı için sürekli olduğuna göre $a$ kaçtır?

- Soldan limit: $1 + a$.
- Sağdan limit ve $f(1)$: $3 \cdot 1 - 1 = 2$.
- Süreklilik için $1 + a = 2$, $a = 1$.

**Örnek 2.**

$$f(x) = \begin{cases} \dfrac{x^2 - 9}{x - 3}, & x \ne 3 \\[2mm] k, & x = 3 \end{cases}$$

$x = 3$'te sürekli olduğuna göre $k$ kaçtır?

Limit: $\frac{(x - 3)(x + 3)}{x - 3} = x + 3 \to 6$. Süreklilik için $f(3) = k = 6$. Başka bir $k$ seçilirse limit yine $6$ olur ama fonksiyon $g$ gibi "yerinden kopmuş" olur.

**Kural.** Parçalı fonksiyonun kritik noktasında sürekliliği için soldan limit, sağdan limit ve fonksiyonun o noktadaki değeri eşitlenir. İki bilinmeyen varsa iki kritik noktadan iki denklem kurulur.

## Günlük hayatta süreksizlik: otopark ücreti

Bir otopark ilk saat için $20$ TL, ikinci saat bitene kadar $35$ TL, üçüncü saat bitene kadar $50$ TL alıyor. $t$ saatlik park için ücret $f(t)$ olsun: $0 < t \le 1$ ise $20$, $1 < t \le 2$ ise $35$, $2 < t \le 3$ ise $50$.

![Basamak biçiminde grafik. Yatay eksen süre (saat), dikey eksen ücret (TL). 0 ile 1 arasında 20 TL'lik yatay çizgi, solda boş sağda dolu nokta. 1 ile 2 arasında 35 TL'lik, 2 ile 3 arasında 50 TL'lik çizgiler; her birinde sol uç boş, sağ uç dolu.](gorsel/ayt-matematik/17-04-otopark.svg "Ücret her tam saatte sıçrar. Dolu nokta, o anın ücretini gösterir.")

$t = 1$'de: $f(1) = 20$, soldan limit $20$, sağdan limit $35$.

- Soldan limit $= f(1)$: $f$, $t = 1$'de **soldan süreklidir**.
- Sağdan limit $\ne f(1)$: sağdan sürekli değildir.
- Limit yoktur; $f$, $t = 1$'de sürekli değildir. Aynısı $t = 2$ için de geçerlidir.

Ücret, bir dakika farkla birden $15$ TL artar. Grafiği çizerken kalemi her tam saatte kaldırırsın.

## ÖSYM tuzakları

> **Yalnızca limite bakmak:** Limitin var olması süreklilik için yetmez; limitin $f(a)$'ya da eşit olması gerekir. $g$ türü grafiklerde limit vardır ama fonksiyon sürekli değildir.

> **Köşeyi süreksiz saymak:** Grafiğin sivri döndüğü bir noktada kalem kalkmıyorsa fonksiyon orada süreklidir. Köşe, süreksizlik değildir.

> **Sağdan ve soldan sürekliliği karıştırmak:** "Sağdan sürekli" için $\lim\limits_{x \to a^+} f(x) = f(a)$ bakılır; dolu noktanın hangi parçada olduğunu kontrol et.

> **Paydanın köklerini unutmak:** Rasyonel fonksiyonda paydanın her kökü sürekli olunan kümeden çıkar. $x^2 - 4$'ün iki kökü vardır: $2$ ve $-2$.

> **Parçalı fonksiyonda yalnızca iki tarafı eşitlemek:** Kritik noktadaki değer, eşitliğin işaretinin ($\le$, $\ge$) hangi parçada olduğuna göre bulunur; üçü de eşit olmalıdır.

## Kendini dene

### Soru 1
$f(x) = \dfrac{x - 2}{x^2 + 2x - 8}$ fonksiyonunun sürekli olduğu en geniş küme aşağıdakilerden hangisidir?

A) $\mathbb{R} - \{2\}$
B) $\mathbb{R} - \{-4, 2\}$
C) $\mathbb{R} - \{-2, 4\}$
D) $\mathbb{R} - \{-4\}$
E) $\mathbb{R}$

**Cevap:** B
**Çözüm:** $x^2 + 2x - 8 = (x + 4)(x - 2)$; payda $x = -4$ ve $x = 2$'de sıfırdır. Fonksiyon bu iki noktada tanımsız olduğundan sürekli olduğu en geniş küme $\mathbb{R} - \{-4, 2\}$. $x = 2$'de limitin var olması ($\frac{1}{6}$) fonksiyonu orada tanımlı yapmaz; D bu yüzden yanlıştır.

### Soru 2
$$f(x) = \begin{cases} x^2 - 3, & x < 2 \\ 2x - m, & x \ge 2 \end{cases}$$

fonksiyonu $x = 2$'de soldan sürekli olduğuna göre $m$ kaçtır?

A) $-1$
B) $1$
C) $2$
D) $3$
E) $5$

**Cevap:** D
**Çözüm:** Soldan süreklilik için $\lim\limits_{x \to 2^-} f(x) = f(2)$ olmalı. Soldan limit $4 - 3 = 1$; $f(2)$, $x \ge 2$ parçasından $4 - m$. $4 - m = 1$, $m = 3$. $1$, soldan limitin kendisidir; $5$, $4 - m = 1$ denklemini $m = 4 + 1$ diye çözmektir.

### Soru 3
Bir kargo şirketi $x$ kilogramlık paket için ücreti şöyle alıyor: $0 < x \le 2$ ise $30$ TL, $2 < x \le 5$ ise $45$ TL, $5 < x \le 10$ ise $60$ TL. Ücret fonksiyonu $f$ olsun.

$f$'nin $(0, 10)$ aralığında sürekli olmadığı $x$ değerlerinin toplamı kaçtır?

A) $2$
B) $5$
C) $7$
D) $10$
E) $17$

**Cevap:** C
**Çözüm:** Ücret yalnızca $x = 2$'de ($30$'dan $45$'e) ve $x = 5$'te ($45$'ten $60$'a) sıçrar; bu noktalarda soldan ve sağdan limitler farklıdır. Toplam $2 + 5 = 7$. $17$, $10$'u da katmaktır; oysa $10$ açık aralığın içinde değildir.

## Özet kartı

- $x = a$'da süreklilik: $f(a)$ tanımlı, $\lim\limits_{x \to a^-} f(x) = \lim\limits_{x \to a^+} f(x)$ ve bu limit $f(a)$'ya eşit.
- Sağdan sürekli: $\lim\limits_{x \to a^+} f(x) = f(a)$; soldan sürekli: $\lim\limits_{x \to a^-} f(x) = f(a)$.
- Tanımsız noktada sürekliliğe bakılmaz; bu nokta sürekli olunan en geniş kümede yer almaz.
- Polinomlar $\mathbb{R}$'de süreklidir; rasyonel fonksiyon paydanın kökleri dışında süreklidir.
- $[a, b]$'de süreklilik: içeride sürekli, $a$'da sağdan, $b$'de soldan sürekli.
- Parçalı fonksiyonda kritik noktada soldan limit $=$ sağdan limit $=$ değer.

## Sonraki adım

Alıştırmaya geç (aşağıdaki düğme). Sonraki ünite **Türev**: ilk ders **Türev Kavramı**, anlık değişim oranını bir $\frac{0}{0}$ limitiyle tanımlar. Bir fonksiyonun bir noktada türevli olması için önce orada sürekli olması gerekir.
