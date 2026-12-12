---
baslik: İki İfadenin Çarpımı ve Bölümü Şeklinde Verilen Eşitsizliklerin Çözüm Kümesi
ders: ayt-matematik
sure: 25 dk
kaynak: MEBİ Konu Özeti 9d38b4fc8c
guncelleme: 2026-12-12
---
# İki İfadenin Çarpımı ve Bölümü Şeklinde Verilen Eşitsizliklerin Çözüm Kümesi

<div class="giris" dir="rtl" lang="ar">

**الدرس ده عن إيه؟** عن متباينات فيها حاصل ضرب أو قسمة عبارتين، وإزاي نحلّها بجدول إشارة (işaret tablosu) واحد.

- هتتعلم تحط جذور البسط (pay) والمقام (payda) كلها على خط الأعداد (sayı doğrusu)، وتعرف إشارة آخر فترة على اليمين من ضرب إشارات المعاملات الرئيسية (başkatsayılar).
- هتعرف إن الإشارة بتتغير عند الجذر البسيط (tek katlı kök) ومبتتغيرش عند الجذر المكرر (çift katlı kök).
- هتفهم ليه جذر المقام عمره ما يدخل في مجموعة الحل (çözüm kümesi)، وليه غلط تضرب في المقام وتشيله.

**ليه مهم؟** المتباينات اللي فيها كسر أو ضرب بتيجي في AYT كتير، وغالبًا السؤال بيبقى «كام عدد صحيح بيحقق المتباينة؟»، والأخطاء اللي بتضيّع النقط معروفة وهتتعلم تتجنبها.

خطوة خطوة، ومن غير ما تستعجل في جذر المقام.

</div>

**Bu dersin sonunda:** $f(x) \cdot g(x)$ ya da $\frac{f(x)}{g(x)}$ biçimindeki bir eşitsizliğin bütün köklerini tek bir işaret tablosuna yerleştirip çözüm kümesini bulabilecek, tek ve çift katlı kökleri ve paydanın köklerini doğru işleyebileceksin.

> **AYT'de yeri:** "$\frac{x + 2}{x - 3} \leq 0$ eşitsizliğini sağlayan kaç tam sayı vardır?", "$(x - 1)^2(x + 3) \leq 0$ eşitsizliğinin çözüm kümesi hangisidir?", "Grafikleri verilen $f$ ve $g$ için $\frac{f(x)}{g(x)} \geq 0$ eşitsizliğinin çözüm kümesi nedir?" kalıpları gelir. Seçenekler hemen hep aynı tuzaklarla kurulur: payda kökünü çözüme almak, çift katlı kökte işareti değiştirmek, paydayla çarpıp atmak.

## Önce hatırla

<details><summary>Önceki dersten: $-x^2 + x + 6 > 0$ eşitsizliğinin çözüm kümesi nedir?</summary>
Kökler: $x^2 - x - 6 = 0$, $x = -2$ ve $x = 3$. $a = -1 < 0$: köklerin dışı $a$ ile aynı (negatif), arası ters (pozitif). Çözüm $(-2, 3)$. Bu derste aynı mantığı, ikiden çok kökü olan ifadelere uygulayacağız.
</details>

<details><summary>Önceki dersten: $(x + 4)^2 > 0$ eşitsizliğinin çözüm kümesi nedir?</summary>
Kare hiçbir zaman negatif olmaz; yalnızca $x = -4$'te $0$ olur. "$> 0$" için çözüm $\mathbb{R} - \{-4\}$. Burada $-4$ **çift katlı köktür**: iki yanında işaret aynı kalır. Bu bilgi bu derste çok işe yarayacak.
</details>

## Çarpım biçimindeki eşitsizlik

**Örnek.** $(x + 3)(x^2 + x - 2) \leq 0$ eşitsizliğinin çözüm kümesini bulalım.

**1. Kökler.** Çarpım ancak bir çarpan sıfırsa sıfırdır.

- $x + 3 = 0$ ise $x = -3$.
- $x^2 + x - 2 = (x + 2)(x - 1) = 0$ ise $x = -2$ ya da $x = 1$.

Kökleri sayı doğrusuna yerleştir: $-3 < -2 < 1$. Doğru dört aralığa ayrılır.

**2. En sağdaki işaret.** $x$ çok büyükken (örneğin $x = 100$) her çarpan, en büyük dereceli teriminin işaretini taşır: $x + 3$ pozitif, $x^2 + x - 2$ pozitif. Başkatsayıların işaretleri çarpılır: $(+) \cdot (+) = +$. En sağdaki aralık pozitiftir.

**3. Sola doğru.** Her kök tek katlıdır (bir kez geçer), bu yüzden her kökte işaret değişir:

| $x$ | $x < -3$ | $-3 < x < -2$ | $-2 < x < 1$ | $x > 1$ |
|---|---|---|---|---|
| $(x + 3)(x^2 + x - 2)$ | $-$ | $+$ | $-$ | $+$ |

**4. Seç.** "$\leq 0$" isteniyor: negatif aralıklar ve kökler (dolu yuvarlak).

$$\text{Ç.K.} = (-\infty, -3] \cup [-2, 1]$$

![Koordinat düzleminde y = (x + 3)(x² + x − 2) eğrisi. Eğri x eksenini −3, −2 ve 1'de kesiyor. −3'ün solunda ve −2 ile 1 arasında eğri eksenin altında, bu bölgeler açık kırmızı ve eksi işaretli. −3 ile −2 arasında ve 1'in sağında eksenin üstünde, açık yeşil ve artı işaretli. x ekseni üzerinde −3'ün solu ve −2'den 1'e kadar kalın kırmızı çizgi, uçlarda dolu noktalar.](gorsel/ayt-matematik/05-02-carpim.svg "Kırmızı kalın çizgi çözüm kümesidir. Grafik bu bölgelerde x ekseninin altında ya da üzerindedir.")

Kontrol: $x = 0$ için $3 \cdot (-2) = -6 \leq 0$, doğru; $0 \in [-2, 1]$. $x = -2{,}5$ için $0{,}5 \cdot 1{,}75 > 0$, çözümde değil.

> **GeoGebra ile dene:** Girişe $x + 3$ ve $x^2 + x - 2$ yaz; çizilen grafikler $f$ ve $g$ adını alır. Sonra girişe `eğer(f * g <= 0, 0)` yaz. Çarpımın negatif ya da sıfır olduğu yerler x ekseni üzerinde ayrı renkte görünür: yine $(-\infty, -3] \cup [-2, 1]$.

## Bölüm biçimindeki eşitsizlik

**Örnek.** $\frac{x - 1}{x + 2} \geq 0$ eşitsizliğinin çözüm kümesini bulalım.

- Payın kökü: $x = 1$. Paydanın kökü: $x = -2$.
- En sağdaki işaret: $\frac{(+)}{(+)} = +$. Bölmede de işaretler çarpmadaki gibi işler.
- İki kök de tek katlı:

| $x$ | $x < -2$ | $-2 < x < 1$ | $x > 1$ |
|---|---|---|---|
| $\frac{x - 1}{x + 2}$ | $+$ | $-$ | $+$ |

"$\geq 0$" için pozitif aralıklar ve **payın** kökü $1$ alınır. $x = -2$ ise ifadeyi tanımsız yapar (sıfıra bölme), **hiçbir zaman** çözüme girmez:

$$\text{Ç.K.} = (-\infty, -2) \cup [1, \infty)$$

**Kural.** $f(x) \cdot g(x)$ ya da $\frac{f(x)}{g(x)}$ biçimindeki eşitsizlikte:

1. $f(x) = 0$ ve $g(x) = 0$ denklemlerinin kökleri bulunur ve hepsi sayı doğrusuna yerleştirilir.
2. $f$ ve $g$'nin en büyük dereceli terimlerinin katsayılarının işaretleri çarpılır. Bulunan işaret, tablonun **en sağındaki** aralığın işaretidir.
3. Sola doğru ilerlerken tek katlı kökte işaret değişir, çift katlı kökte değişmez.
4. $\frac{f(x)}{g(x)}$ ifadesinde $g(x) = 0$ denkleminin kökleri çözüm kümesine **dahil edilmez**.

![Karar şeması: Sağ tarafı 0 yap; kesir ya da çarpım yap; pay ve paydanın köklerini bul; en sağ işaret başkatsayılar çarpımı; sola doğru ilerle; tek katta işaret değişir, çift katta işaret değişmez; seç, payda kökü hariç.](gorsel/ayt-matematik/05-02-adimlar.svg "Bu sırayla giden her soru aynı tabloyla çözülür.")

> **Tuzak:** $\frac{x - 1}{x + 2} \geq 0$ eşitsizliğini $(x + 2)$ ile çarpıp "$x - 1 \geq 0$" yazmak. $x + 2$ negatif olabilir; negatif sayıyla çarpınca yön değişir. Bu yol $(-\infty, -2)$ aralığını kaybettirir. Paydayla çarpma; işaret tablosu kur.

## Tek kat, çift kat ve işaret tablosu gösterimleri

Bir çarpan tek kuvvetle geçiyorsa ($x - a$, $(x - a)^3$, …) $a$ **tek katlı** köktür; işaret $a$'da değişir. Çift kuvvetle geçiyorsa ($(x - a)^2$, $(x - a)^4$, …) **çift katlı** köktür; işaret değişmez.

| | Payın kökü, tek kat | Payın kökü, çift kat | Paydanın kökü, tek kat | Paydanın kökü, çift kat |
|---|---|---|---|---|
| Eşittir var ($\leq$, $\geq$) | dolu yuvarlak (dahil) | iki dolu yuvarlak (dahil) | boş yuvarlak (dahil değil) | iki boş yuvarlak (dahil değil) |
| Eşittir yok ($<$, $>$) | boş yuvarlak (dahil değil) | iki boş yuvarlak (dahil değil) | boş yuvarlak (dahil değil) | iki boş yuvarlak (dahil değil) |

**Örnek.** $\frac{(x - 2)^2 (x + 1)}{x - 4} \geq 0$ eşitsizliğinin çözüm kümesini bulalım.

- Kökler: $-1$ (pay, tek kat), $2$ (pay, çift kat), $4$ (payda, tek kat).
- En sağ işaret: $\frac{(+)(+)}{(+)} = +$.
- $4$'te değişir ($-$), $2$'de değişmez ($-$), $-1$'de değişir ($+$).

![Sayı doğrusu: −1, 2 ve 4 işaretli. −1'de dolu yuvarlak (pay, tek kat), 2'de üst üste iki dolu yuvarlak (pay, çift kat), 4'te boş yuvarlak (payda). Aralıkların üstünde soldan sağa artı, eksi, eksi, artı. −1'in solu ve 4'ün sağı yeşil kalın çizgiyle çözüm olarak boyalı.](gorsel/ayt-matematik/05-02-isaret-tablosu.svg "2'nin iki yanında işaret aynı kaldı. Ama 2 payın kökü olduğu için ifade orada 0'dır ve ≥ 0'ı sağlar.")

"$\geq 0$" için: pozitif aralıklar, payın kökleri ($-1$ ve $2$); paydanın kökü $4$ hariç.

$$\text{Ç.K.} = (-\infty, -1] \cup \{2\} \cup (4, \infty)$$

$2$ negatif bölgenin ortasında **tek başına** bir çözümdür. Bunu unutan, tam sayı sayarken bir eksik bulur.

**Örnek 2 (yüksek kuvvet).** $(x - 1)^3 (x + 2)^4 < 0$:

- $1$ tek katlı (kuvvet $3$, tek), $-2$ çift katlı (kuvvet $4$, çift). En sağ işaret $+$.
- $x > 1$: $+$; $1$'de değişir: $(-2, 1)$ aralığında $-$; $-2$'de değişmez: $x < -2$ için de $-$.
- "$< 0$": $\text{Ç.K.} = (-\infty, -2) \cup (-2, 1)$. $-2$'de ifade $0$ olduğu için çıkarılır.

## Başkatsayısı negatif ya da kökü olmayan çarpan

**Örnek.** $\frac{(x^2 + x + 1)(2 - x)}{x + 3} > 0$

- $x^2 + x + 1$ için $\Delta = 1 - 4 = -3 < 0$: gerçek kökü yok, $a = 1 > 0$ olduğundan **her zaman pozitif**. Tabloya kök eklemez; işaretine $+$ olarak katılır.
- $2 - x$: kök $2$, başkatsayı $-1$ (negatif).
- $x + 3$: kök $-3$ (payda).
- En sağ işaret: $\frac{(+)(-)}{(+)} = -$.

| $x$ | $x < -3$ | $-3 < x < 2$ | $x > 2$ |
|---|---|---|---|
| İfade | $-$ | $+$ | $-$ |

"$> 0$": $\text{Ç.K.} = (-3, 2)$. Kontrol: $x = 0$ için $\frac{1 \cdot 2}{3} > 0$, doğru.

> **Tuzak:** $2 - x$ çarpanını görüp en sağı ezbere "$+$" almak. $x$ büyüdükçe $2 - x$ negatiftir; en sağ işaret başkatsayıların işaretinden gelir.

## Önce bir tarafı sıfır yap

**Örnek.** $\frac{x + 1}{x - 1} \leq 2$

İşaret tablosu yalnızca "$\ldots \leq 0$" biçiminde kurulabilir. $2$'yi sola at ve paydaları eşitle:

$$\frac{x + 1}{x - 1} - 2 \leq 0 \quad\Rightarrow\quad \frac{x + 1 - 2(x - 1)}{x - 1} \leq 0 \quad\Rightarrow\quad \frac{3 - x}{x - 1} \leq 0$$

- Kökler: $3$ (pay), $1$ (payda). En sağ işaret $\frac{(-)}{(+)} = -$.
- $x > 3$: $-$; $1 < x < 3$: $+$; $x < 1$: $-$.
- "$\leq 0$": $\text{Ç.K.} = (-\infty, 1) \cup [3, \infty)$.

Kontrol: $x = 0$ için $\frac{1}{-1} = -1 \leq 2$, doğru; $x = 2$ için $\frac{3}{1} = 3 \leq 2$, yanlış.

### Günlük hayatta: ortalama maliyet

**Örnek.** Bir atölyenin bir siparişteki sabit gideri $200$ TL, ürün başına maliyeti $4$ TL'dir. $x$ ürünlük bir siparişte ürün başına ortalama maliyet $\frac{200 + 4x}{x}$ TL'dir. Ortalama maliyetin $6$ TL'yi geçmemesi için sipariş en az kaç ürün olmalıdır?

$$\frac{200 + 4x}{x} \leq 6 \quad\Rightarrow\quad \frac{200 + 4x - 6x}{x} \leq 0 \quad\Rightarrow\quad \frac{200 - 2x}{x} \leq 0$$

Kökler $100$ (pay) ve $0$ (payda). En sağ işaret $\frac{(-)}{(+)} = -$: $x > 100$ için $-$, $0 < x < 100$ için $+$. Ürün sayısı pozitif olduğundan $x \geq 100$: sipariş en az $100$ ürün olmalıdır. Kontrol: $\frac{200 + 400}{100} = 6$.

## ÖSYM tuzakları

> **Payda kökünü çözüme almak:** $\frac{x - 5}{x + 1} \leq 0$ eşitsizliğinde $-1$ ifadeyi tanımsız yapar. Eşitsizlikte eşittir olsa da paydanın kökü boş yuvarlaktır.

> **Paydayla çarpıp atmak:** Payda negatif olabilir. $\frac{f}{g} \geq 0$ eşitsizliğini $f \geq 0$'a çevirmek, çözümün bir parçasını kaybettirir.

> **Çift katlı kökte işaret değiştirmek:** $(x - 2)^2$ çarpanının kökünde işaret aynı kalır. "Artı, eksi, artı, eksi" diye ezbere sıralayan yanılır.

> **Tek başına kalan kökü unutmak:** $(x - 1)^2(x + 3) \leq 0$ eşitsizliğinin çözümü $(-\infty, -3] \cup \{1\}$'dir. $1$, negatif bölgeden uzakta olsa bile ifadeyi $0$ yapar.

> **Başkatsayının işaretini atlamak:** $(2 - x)$, $(-x^2 + \dots)$ gibi çarpanlar en sağdaki işareti değiştirir.

## Kendini dene

### Soru 1
$(x - 3)(x + 1)(x + 5) < 0$ eşitsizliğini sağlayan kaç **pozitif** tam sayı vardır?

A) $1$
B) $2$
C) $3$
D) $4$
E) $5$

**Cevap:** B
**Çözüm:** Kökler $-5, -1, 3$, en sağ işaret $+$. Soldan sağa: $-, +, -, +$. Negatif aralıklar $(-\infty, -5) \cup (-1, 3)$. Pozitif tam sayılar $1$ ve $2$: $2$ tane. $3$, kök olan $3$'ü de sayanın cevabıdır.

### Soru 2
$\frac{x + 2}{x - 3} \leq 0$ eşitsizliğinin çözüm kümesi aşağıdakilerden hangisidir?

A) $[-2, 3)$
B) $[-2, 3]$
C) $(-2, 3)$
D) $(-\infty, -2] \cup (3, \infty)$
E) $(-3, 2]$

**Cevap:** A
**Çözüm:** Kökler $-2$ (pay) ve $3$ (payda), en sağ işaret $+$; arası negatif. "$\leq 0$" için payın kökü $-2$ dahil, paydanın kökü $3$ hariç: $[-2, 3)$. B, payda kökünü de alanın; D, pozitif bölgeyi seçenin cevabıdır.

### Soru 3
$(x - 3)^2 (x + 2) \leq 0$ eşitsizliğinin çözüm kümesi aşağıdakilerden hangisidir?

A) $[-2, 3]$
B) $(-\infty, -2]$
C) $(-\infty, 3]$
D) $(-\infty, -2) \cup \{3\}$
E) $(-\infty, -2] \cup \{3\}$

**Cevap:** E
**Çözüm:** $(x - 3)^2 \geq 0$ olduğundan işaret $(x + 2)$'den gelir: $x < -2$ için negatif, $x > -2$ için ($3$ dışında) pozitif. Kökler $-2$ ve $3$'te ifade $0$'dır ve "$\leq 0$" sağlanır. B, tek başına kalan $3$'ü unutur; A ve C, $3$'te işareti değiştirir; D, $-2$'yi dışarıda bırakır.

## Özet kartı

- Bütün kökleri (pay ve payda) tek bir sayı doğrusuna koy.
- En sağdaki işaret = başkatsayıların işaretlerinin çarpımı (bölümde de aynı).
- Tek katlı kökte işaret değişir, çift katlı kökte değişmez. $\Delta < 0$ olan çarpan kök eklemez, işaretini katar.
- Paydanın kökü hiçbir zaman çözüme girmez; payın kökü yalnızca $\leq$, $\geq$ varsa girer.
- Paydayla çarpma; önce bir tarafı $0$ yapıp tek kesir haline getir.
- Çift katlı kök negatif bölgede tek başına kalabilir: $\{a\}$ biçiminde çözüme ekle.

## Sonraki adım

Alıştırmaya geç (aşağıdaki düğme). Sonraki ders **İkinci Dereceden Bir Bilinmeyenli Eşitsizlik Sistemleri**: birden çok eşitsizliği aynı anda sağlayan $x$ değerlerini arayacaksın. Her eşitsizliği bu iki dersteki gibi ayrı ayrı çözüp çözüm kümelerinin kesişimini alacaksın.
