---
baslik: Belirli İntegral ile Alan Hesabı
ders: ayt-matematik
sure: 25 dk
kaynak: MEBİ Konu Özeti b4ac16b9bb
guncelleme: 2026-12-12
---
# Belirli İntegral ile Alan Hesabı

<div class="giris" dir="rtl" lang="ar">

**الدرس ده عن إيه؟** عن حساب المساحة (alan) بالتكامل المحدود (belirli integral): المساحة اللي بين منحنى الدالة ومحور x وخطين رأسيين عند أول الفترة وآخرها.

- هتعرف إن لو المنحنى فوق محور x التكامل هو المساحة على طول، ولو تحته التكامل بيطلع سالب والمساحة هي سالب التكامل.
- هتتعلم لما المنحنى يقطع محور x: تجيب الجذور (kökler)، تقسم الفترة عندها، وتجمع القيمة المطلقة (mutlak değer) لكل جزء.
- هتفرّق بين الإزاحة (yer değiştirme) والمسافة الكلية (toplam yol) لما يكون عندك دالة السرعة.

**ليه مهم؟** سؤال المساحة بييجي في AYT كل سنة تقريبًا، وأكتر غلطة إن الطالب يحسب التكامل على الفترة كلها من غير ما يشوف الجزء اللي تحت المحور.

ارسم الشكل الأول دايمًا، وهتلاقي الحل ماشي خطوة خطوة.

</div>

**Bu dersin sonunda:** bir fonksiyonun grafiği, $x = a$ ve $x = b$ doğruları ile x ekseni arasında kalan bölgenin alanını, grafik x ekseninin altına inse de, belirli integralle hesaplayabileceksin.

> **AYT'de yeri:** Her yıl genellikle bir soru: "$y = x^2 - 6x$ eğrisi, x ekseni ve $x = 7$ doğrusu arasında kalan bölgenin alanı kaçtır?", "şekildeki boyalı bölgelerin alanları verildiğine göre $\int_a^c f(x)\,dx$ kaçtır?", "hızı $v(t)$ olan hareketlinin aldığı toplam yol kaçtır?".

## Önce hatırla

<details><summary>Belirli integralin özelliklerinden: $\int_0^3 |x - 2|\,dx$ kaçtır?</summary>
Kırılma noktası $x = 2$. $\int_0^2 (2 - x)\,dx = 4 - 2 = 2$ ve $\int_2^3 (x - 2)\,dx = \left(\frac{9}{2} - 6\right) - (2 - 4) = \frac{1}{2}$. Toplam $\frac{5}{2}$.
</details>

<details><summary>Belirli integralin özelliklerinden: $\int_1^4 f(x)\,dx = 6$ ve $\int_4^1 g(x)\,dx = 2$ ise $\int_1^4 \big(f(x) + g(x)\big)\,dx$ kaçtır?</summary>
Sınırlar ters olduğundan $\int_1^4 g(x)\,dx = -2$. Toplam $6 - 2 = 4$.
</details>

## Alan hep pozitiftir, integral değil

Belirli integral kavramı dersinde gördük: $f(x) \ge 0$ ise $\int_a^b f(x)\,dx$, grafiğin altındaki alanı verir; $f(x) < 0$ ise integral negatif çıkar. Alan ise negatif olamaz. Bu derste bu farkı yöneteceğiz.

$y = f(x)$ grafiği, $x = a$ ve $x = b$ doğruları ile x ekseni arasında kalan sınırlı bölgenin alanı:

$$A = \int_a^b |f(x)|\,dx$$

Mutlak değer, x ekseninin altındaki parçaları pozitife çevirir. Bu formülü üç duruma ayırarak kullanırız.

## 1. Grafik x ekseninin üstünde

**Örnek.** $y = x^2 + 1$, $x = 0$, $x = 3$ ve x ekseni arasındaki bölge. $[0, 3]$ aralığında $x^2 + 1 > 0$:

$$A = \int_0^3 (x^2 + 1)\,dx = \Big[\frac{x^3}{3} + x\Big]_0^3 = 9 + 3 = 12$$

**Kural.** $[a, b]$ aralığında $f(x) \ge 0$ ise $|f(x)| = f(x)$ olur ve

$$A = \int_a^b f(x)\,dx$$

## 2. Grafik x ekseninin altında

**Örnek.** $y = x^2 - 4$, $x = 0$, $x = 2$ ve x ekseni arasındaki bölge. $[0, 2]$ aralığında $x^2 - 4 \le 0$:

$$\int_0^2 (x^2 - 4)\,dx = \Big[\frac{x^3}{3} - 4x\Big]_0^2 = \frac{8}{3} - 8 = -\frac{16}{3}$$

İntegral negatif çıktı; alan bunun ters işaretlisidir: $A = \frac{16}{3}$.

![İki grafik yan yana. Solda y = x² + 1 eğrisinin altında 0 ile 3 arasında yeşil bölge, içinde 12. Sağda y = x² − 4 eğrisi ile x ekseni arasında 0 ile 2 arasında, eksenin altında kırmızı bölge, içinde 16/3.](gorsel/ayt-matematik/21-04-ust-alt.svg "Soldaki bölge eksenin üstünde, integral doğrudan alandır. Sağdakinde integral −16/3 çıkar, alan 16/3'tür.")

**Kural.** $[a, b]$ aralığında $f(x) \le 0$ ise $|f(x)| = -f(x)$ olur ve

$$A = -\int_a^b f(x)\,dx$$

## 3. Grafik x eksenini kesiyor

**Örnek.** $y = x^2 - 1$, $x = 0$, $x = 2$ ve x ekseni arasındaki bölge.

Önce kökleri bul: $x^2 - 1 = 0 \Rightarrow x = \pm 1$. Aralıktaki kök $x = 1$. $[0, 1]$'de grafik eksenin altında, $[1, 2]$'de üstünde.

$$\int_0^1 (x^2 - 1)\,dx = \frac{1}{3} - 1 = -\frac{2}{3} \quad\Rightarrow\quad A_1 = \frac{2}{3}$$

$$\int_1^2 (x^2 - 1)\,dx = \left(\frac{8}{3} - 2\right) - \left(\frac{1}{3} - 1\right) = \frac{2}{3} + \frac{2}{3} = \frac{4}{3} \quad\Rightarrow\quad A_2 = \frac{4}{3}$$

$$A = A_1 + A_2 = \frac{2}{3} + \frac{4}{3} = 2$$

![y = x² − 1 eğrisi. 0 ile 1 arasında eğri eksenin altında, kırmızı bölge A₁ = 2/3. 1 ile 2 arasında eğri eksenin üstünde, yeşil bölge A₂ = 4/3.](gorsel/ayt-matematik/21-04-isaret.svg "Eğri x = 1'de ekseni keser. Kırmızı parça integrale eksi, alana artı olarak girer.")

Aynı aralıkta tek integral alsaydın: $\int_0^2 (x^2 - 1)\,dx = -\frac{2}{3} + \frac{4}{3} = \frac{2}{3}$. Bu sayı alan **değildir**; alttaki parça üstteki parçadan düşülmüştür.

**Kural.** $f$, $[a, c]$ aralığında pozitif, $[c, b]$ aralığında negatif değerli ise

$$A = A_1 + A_2 = \int_a^c f(x)\,dx - \int_c^b f(x)\,dx$$

Sıra tersse (önce altta, sonra üstte) eksi işareti ilk integrale gelir. Kısacası: her parçanın integralini ayrı al, mutlak değerlerini topla.

![Akış şeması: alan sorusu; önce f(x) = 0 köklerini bul. Kök a ile b arasında değilse tek integralin mutlak değeri alınır. Arasındaysa aralık köklerden bölünür, parçaların mutlak değerleri alınıp toplanır.](gorsel/ayt-matematik/21-04-adimlar.svg "Alan sorusunda ilk iş kökleri bulmaktır.")

## Grafikten okuma: integral mi, alan mı?

**Örnek.** $y = x - 2$ doğrusu, x ekseni ve $x = 0$, $x = 5$ doğruları iki üçgen oluşturur.

![y = x − 2 doğrusu. 0 ile 2 arasında eksenin altında kırmızı üçgen, A₁ = 2. 2 ile 5 arasında eksenin üstünde yeşil üçgen, A₂ = 9/2.](gorsel/ayt-matematik/21-04-dogru.svg "Üçgen alanlarını formülle bul: 2 · 2 ÷ 2 = 2 ve 3 · 3 ÷ 2 = 9/2.")

- Alttaki üçgen: taban $2$, yükseklik $2$, $A_1 = 2$.
- Üstteki üçgen: taban $3$, yükseklik $3$, $A_2 = \frac{9}{2}$.

Buradan integral hesap yapmadan bulunur: $\int_0^5 (x - 2)\,dx = -A_1 + A_2 = -2 + \frac{9}{2} = \frac{5}{2}$. Kontrol: $\Big[\frac{x^2}{2} - 2x\Big]_0^5 = \frac{25}{2} - 10 = \frac{5}{2}$. Toplam alan ise $A_1 + A_2 = \frac{13}{2}$.

**Kural.** Grafikte eksenin altındaki bölgelerin alanları $A_1$, üstündekilerin alanları $A_2$ ise

| İstenen | Değeri |
|---|---|
| Belirli integral $\int_a^b f(x)\,dx$ | $A_2 - A_1$ (üsttekiler artı, alttakiler eksi) |
| Toplam alan $\int_a^b \lvert f(x)\rvert\,dx$ | $A_1 + A_2$ (hepsi artı) |

İntegral ile toplam alan verilirse bu iki denklemden $A_1$ ve $A_2$ ayrı ayrı bulunur.

## Yalnızca eğri ve x ekseni

Soruda $x = a$ ve $x = b$ doğruları verilmeyip "eğri ile x ekseni arasında kalan sınırlı bölge" denirse sınırlar eğrinin x eksenini kestiği noktalardır.

**Örnek.** $y = x^2 - 2x$ eğrisi ile x ekseni arasındaki bölge. Kökler $x = 0$ ve $x = 2$; arada eğri eksenin altındadır:

$$\int_0^2 (x^2 - 2x)\,dx = \frac{8}{3} - 4 = -\frac{4}{3} \quad\Rightarrow\quad A = \frac{4}{3}$$

## Hız, yer değiştirme ve toplam yol

Bir hareketlinin hızı $v(t)$ ise $\int_a^b v(t)\,dt$ **yer değiştirmedir**: geri gidilen yol, ileri gidilen yoldan düşülür. Alınan **toplam yol** ise hız grafiği ile zaman ekseni arasındaki alandır: $\int_a^b |v(t)|\,dt$.

**Örnek.** Bir doğru boyunca hareket eden aracın hızı $v(t) = 6 - 2t$ m/s, $0 \le t \le 5$. $t = 3$'te $v = 0$ olur; sonra hız negatif, yani araç geri döner.

$$\int_0^3 (6 - 2t)\,dt = 18 - 9 = 9, \qquad \int_3^5 (6 - 2t)\,dt = (30 - 25) - (18 - 9) = -4$$

Yer değiştirme $9 - 4 = 5$ m, toplam yol $9 + 4 = 13$ m.

## ÖSYM tuzakları

> **Kök aramadan tek integral almak:** $\int_0^{2\pi} \sin x\,dx = 0$ çıkar, ama sinüs eğrisi ile x ekseni arasındaki alan $2 + 2 = 4$'tür. Aralıkta kök varsa mutlaka böl.

> **Negatif sonucu alan diye yazmak:** Alan sorusunda seçeneklerde negatif bir sayı varsa o, eksenin altındaki bölge için işareti çevrilmemiş integraldir.

> **İntegral sorusunu alan sanmak:** Soru $\int_a^b f(x)\,dx$ istiyorsa alttaki bölgeler eksi girer. Önce sorunun alan mı integral mi istediğini oku.

> **Aralığın dışındaki kökü kullanmak:** $x^2 - 1$ için $x = -1$ de köktür ama $[0, 2]$ aralığında değildir; bölmeye yalnızca aralıktaki kökler girer.

> **Yer değiştirme ile yolu karıştırmak:** "Kaç metre yol aldı?" sorusu $\int |v|$, "başlangıçtan ne kadar uzakta?" sorusu $\int v$ ister.

## Kendini dene

### Soru 1
$y = 4 - x^2$ eğrisi ile x ekseni arasında kalan sınırlı bölgenin alanı kaç birimkaredir?

A) $\frac{16}{3}$
B) $8$
C) $\frac{32}{3}$
D) $12$
E) $16$

**Cevap:** C
**Çözüm:** Kökler $x = \pm 2$; arada eğri eksenin üstündedir. $\int_{-2}^{2} (4 - x^2)\,dx = \left(8 - \frac{8}{3}\right) - \left(-8 + \frac{8}{3}\right) = \frac{32}{3}$. Yalnızca $[0, 2]$ aralığını alan $\frac{16}{3}$ bulur.

### Soru 2
$y = 2x - 4$ doğrusu, x ekseni, $x = 0$ ve $x = 4$ doğruları arasında kalan bölgelerin alanları toplamı kaç birimkaredir?

A) $0$
B) $2$
C) $4$
D) $8$
E) $16$

**Cevap:** D
**Çözüm:** Kök $x = 2$. $[0, 2]$'de doğru eksenin altında, üçgenin alanı $\frac{2\cdot 4}{2} = 4$; $[2, 4]$'te üstünde, alan yine $4$. Toplam $8$. Tek integral alan $\int_0^4 (2x - 4)\,dx = 16 - 16 = 0$ bulur; yalnızca bir üçgeni sayan $4$ bulur.

### Soru 3
$y = -\frac{2}{x}$ eğrisi, x ekseni, $x = 1$ ve $x = e$ doğruları arasında kalan bölgenin alanı kaç birimkaredir?

A) $-2$
B) $1$
C) $2$
D) $e$
E) $2e$

**Cevap:** C
**Çözüm:** $[1, e]$ aralığında $-\frac{2}{x} < 0$, bölge eksenin altındadır. $\int_1^e -\frac{2}{x}\,dx = -2(\ln e - \ln 1) = -2$; alan bunun ters işaretlisi, $2$'dir. $-2$ integralin kendisidir, alan olamaz.

## Özet kartı

- Alan $= \int_a^b |f(x)|\,dx$; alan hep pozitiftir, integral negatif olabilir.
- Grafik eksenin üstündeyse $A = \int_a^b f(x)\,dx$, altındaysa $A = -\int_a^b f(x)\,dx$.
- Grafik ekseni kesiyorsa önce aralıktaki kökleri bul, aralığı böl, parçaların mutlak değerlerini topla.
- Grafikte üstteki alanlar $A_2$, alttakiler $A_1$ ise $\int f = A_2 - A_1$, toplam alan $= A_1 + A_2$.
- $x = a$, $x = b$ verilmezse sınırlar eğrinin x eksenini kestiği noktalardır.
- Hızın integrali yer değiştirme, hızın mutlak değerinin integrali toplam yoldur.

## Sonraki adım

Alıştırmaya geç (aşağıdaki düğme). Sonraki ders **İki Fonksiyonun Grafiği Arasında Kalan Sınırlı Bölgenin Alanı**: x ekseni yerine ikinci bir eğri gelince alanı "üstteki eksi alttaki" fonksiyonun integraliyle bulacaksın.
