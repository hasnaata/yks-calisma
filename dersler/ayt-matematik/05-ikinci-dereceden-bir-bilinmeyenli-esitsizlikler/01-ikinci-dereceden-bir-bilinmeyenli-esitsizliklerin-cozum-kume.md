---
baslik: İkinci Dereceden Bir Bilinmeyenli Eşitsizliklerin Çözüm Kümesi
ders: ayt-matematik
sure: 25 dk
kaynak: MEBİ Konu Özeti 5fcffe057c
guncelleme: 2026-12-12
---
# İkinci Dereceden Bir Bilinmeyenli Eşitsizliklerin Çözüm Kümesi

<div class="giris" dir="rtl" lang="ar">

**الدرس ده عن إيه؟** عن المتباينات من الدرجة التانية في مجهول واحد (ikinci dereceden bir bilinmeyenli eşitsizlikler)، وإزاي نلاقي كل القيم اللي بتحققها.

- هتعرف إشارة العبارة التربيعية في كل فترة حسب المميّز (diskriminant): جذرين مختلفين، جذر مكرر (çift katlı kök)، أو مفيش جذور حقيقية.
- هتتعلم تعمل جدول الإشارة (işaret tablosu) وتعرف إمتى طرف الفترة يدخل في مجموعة الحل (çözüm kümesi) وإمتى لأ.
- هتعرف إمتى العبارة تفضل موجبة لكل القيم: لما المعامل الأول (başkatsayı) يكون موجب والمميّز يكون سالب.

**ليه مهم؟** في AYT بييجي سؤال «كام عدد صحيح بيحقق المتباينة؟» وسؤال «قيم البارامتر (parametre) اللي تخلّي العبارة موجبة دايمًا»، وكمان مسائل من الحياة زي ارتفاع كورة أو مكسب شركة.

القاعدة سهلة وبتتكرر: ارسم الإشارة مرة صح، والباقي هيمشي معاك.

</div>

**Bu dersin sonunda:** $ax^2 + bx + c$ ifadesinin işaret tablosunu $\Delta$'ya göre kurup ikinci dereceden bir eşitsizliğin çözüm kümesini aralık olarak yazabilecek, "her $x$ için pozitif" koşulundan parametre bulabileceksin.

> **AYT'de yeri:** "$x^2 - 2x - 15 < 0$ eşitsizliğini sağlayan kaç tam sayı vardır?", "Her $x$ gerçek sayısı için $x^2 + mx + 9 > 0$ ise $m$ kaç tam sayı değeri alır?", "Çözüm kümesi $(-1, 4)$ olan eşitsizlikte $b$ kaçtır?" kalıpları gelir. Bir topun yüksekliği ya da bir firmanın kârı gibi ikinci dereceden bir modelde "hangi aralıkta?" sorusu da bu derstir.

## Önce hatırla

<details><summary>Önceki dersten: $y = x^2 - 4$ ve $y = x + 2$ denklem sisteminin çözüm kümesi nedir?</summary>
Yerine koyma: $x^2 - 4 = x + 2$, yani $x^2 - x - 6 = 0$, $(x + 2)(x - 3) = 0$. $x = -2$ için $y = 0$, $x = 3$ için $y = 5$. Çözüm kümesi $\{(-2, 0), (3, 5)\}$: parabol ile doğrunun kesim noktaları. Bu derste aynı $x^2 - x - 6$ ifadesinin **sıfır değil, negatif** olduğu yerleri arayacağız.
</details>

<details><summary>Denklemlerden: $x^2 - 6x + 9 = 0$ ve $x^2 + 2x + 5 = 0$ denklemlerinin kaçar gerçek kökü vardır?</summary>
$\Delta = b^2 - 4ac$. İlkinde $\Delta = 36 - 36 = 0$: tek kök, $x = 3$ (çift katlı; $(x - 3)^2 = 0$). İkincisinde $\Delta = 4 - 20 = -16 < 0$: gerçek kök yok. $\Delta > 0$ olsaydı iki farklı kök olurdu. Bu üç durum, bu dersteki üç işaret tablosunun temelidir.
</details>

## Eşitsizlik ve çözüm kümesi

**Örnek.** $x^2 - x - 6 \leq 0$ eşitsizliğini hangi $x$ gerçek sayıları sağlar?

$f(x) = x^2 - x - 6 = (x + 2)(x - 3)$ fonksiyonunun grafiğine bakalım. Eşitsizlik "grafik x ekseninin **altında ya da üzerinde** nerede?" diye soruyor.

![Koordinat düzleminde yukarı açılan y = x² − x − 6 parabolü. x eksenini −2 ve 3'te kesiyor, y eksenini −6'da kesiyor. −2 ile 3 arasında parabol x ekseninin altında, bu bölge açık kırmızı ve eksi işaretli. Dışarıda parabol eksenin üstünde, bölgeler açık yeşil ve artı işaretli. x ekseni üzerinde −2'den 3'e kalın kırmızı bir çizgi, uçlarında dolu noktalar var.](gorsel/ayt-matematik/05-01-parabol-cozum.svg "Kırmızı kalın çizgi çözüm kümesidir. Uçlar dolu, çünkü eşitsizlikte eşittir de var.")

Kökler arasında grafik eksenin altında, köklerde eksenin üzerindedir. Çözüm kümesi:

$$\text{Ç.K.} = [-2, 3]$$

Bu aralıkta $6$ tam sayı vardır: $-2, -1, 0, 1, 2, 3$.

**Tanım.** $a, b, c \in \mathbb{R}$ ve $a \neq 0$ olmak üzere $f(x) = ax^2 + bx + c$ için

$$f(x) > 0, \quad f(x) \geq 0, \quad f(x) < 0, \quad f(x) \leq 0$$

biçimindeki eşitsizliklere **ikinci dereceden bir bilinmeyenli eşitsizlikler** denir. Eşitsizliği sağlayan $x$ gerçek sayılarının kümesine eşitsizliğin **çözüm kümesi** denir.

Her seferinde grafik çizmek gerekmez: grafiğin x ekseninin altında mı üstünde mi olduğunu, yani $f(x)$'in **işaretini** bir tabloyla bulabiliriz.

## İşaret tablosu: üç durum

$ax^2 + bx + c$ ifadesinin işareti iki şeye bağlıdır: $a$'nın işaretine (parabol yukarı mı aşağı mı açılıyor) ve **diskriminant** denen $\Delta = b^2 - 4ac$ sayısına (parabol x eksenini kaç noktada kesiyor).

![Yukarı açılan üç parabol yan yana. Δ > 0 olanda parabol x eksenini iki noktada keser; dışarıda artı, arada eksi. Δ = 0 olanda parabol x eksenine tek noktada değer; her iki yanda artı. Δ < 0 olanda parabol x ekseninin tamamen üstündedir; her yerde artı.](gorsel/ayt-matematik/05-01-uc-durum.svg "a > 0 iken. a < 0 olsaydı parabol aşağı açılır ve bütün işaretler tersine döner.")

**1) $\Delta > 0$:** İki farklı kök $x_1 < x_2$ vardır.

| $x$ | $x < x_1$ | $x_1 < x < x_2$ | $x > x_2$ |
|---|---|---|---|
| $ax^2 + bx + c$ | $a$ ile aynı işaretli | $a$ ile **ters** işaretli | $a$ ile aynı işaretli |

**2) $\Delta = 0$:** Kökler eşittir, $x_1 = x_2$ (çift katlı kök). İfade $a(x - x_1)^2$ biçimindedir.

| $x$ | $x < x_1$ | $x > x_1$ |
|---|---|---|
| $ax^2 + bx + c$ | $a$ ile aynı işaretli | $a$ ile aynı işaretli |

Kökte ifade $0$'dır; kökün iki yanında işaret **değişmez**.

**3) $\Delta < 0$:** Gerçek kök yoktur.

| $x$ | her $x \in \mathbb{R}$ |
|---|---|
| $ax^2 + bx + c$ | $a$ ile aynı işaretli |

Kısaca: **köklerin dışı $a$ ile aynı, kökler arası $a$ ile ters işaretlidir.** Kök yoksa ya da tek (çift katlı) kök varsa "kökler arası" diye bir bölge yoktur, her yer $a$ ile aynı işaretlidir.

### İşaret tablosundaki gösterimler

Kökleri sayı doğrusuna yerleştirirken kökün **çözüme girip girmediğini** bir yuvarlakla gösteririz:

| | Payın kökü, tek kat | Payın kökü, çift kat | Paydanın kökü, tek kat | Paydanın kökü, çift kat |
|---|---|---|---|---|
| Eşittir var ($\leq$, $\geq$) | dolu yuvarlak (dahil) | iki dolu yuvarlak (dahil) | boş yuvarlak (dahil değil) | iki boş yuvarlak (dahil değil) |
| Eşittir yok ($<$, $>$) | boş yuvarlak (dahil değil) | iki boş yuvarlak (dahil değil) | boş yuvarlak (dahil değil) | iki boş yuvarlak (dahil değil) |

- $\leq$ ya da $\geq$ varsa kök çözüme girer (dolu); $<$ ya da $>$ varsa girmez (boş).
- **Çift kat** (iki yuvarlak) işaretin o kökte değişmediğini hatırlatır.
- Paydayı sıfır yapan sayı hiçbir zaman çözüme girmez; bölüm biçimindeki eşitsizlikler bir sonraki dersin konusu.

## Çözüm kümesini bulma

**Örnek 1 ($a < 0$).** $-x^2 + 2x + 8 < 0$ eşitsizliğinin çözüm kümesini bulalım.

1. Kökler: $-x^2 + 2x + 8 = 0$, her iki tarafı $-1$ ile çarp: $x^2 - 2x - 8 = 0$, $(x + 2)(x - 4) = 0$. Kökler $-2$ ve $4$.
2. $a = -1 < 0$. Dış bölgeler $a$ ile aynı (negatif), arası ters (pozitif):

| $x$ | $x < -2$ | $-2 < x < 4$ | $x > 4$ |
|---|---|---|---|
| $-x^2 + 2x + 8$ | $-$ | $+$ | $-$ |

3. "$< 0$" isteniyor, kökler girmez (boş yuvarlak):

$$\text{Ç.K.} = (-\infty, -2) \cup (4, \infty)$$

Kontrol: $x = 0$ için $8 < 0$ yanlış, $0$ çözümde değil. $x = 5$ için $-25 + 10 + 8 = -7 < 0$, doğru.

**Örnek 2 ($\Delta = 0$).** $x^2 - 6x + 9 = (x - 3)^2$ ifadesi için dört eşitsizlik:

| Eşitsizlik | Çözüm kümesi | Neden? |
|---|---|---|
| $(x - 3)^2 > 0$ | $\mathbb{R} - \{3\}$ | $3$ dışında her yerde pozitif |
| $(x - 3)^2 \geq 0$ | $\mathbb{R}$ | Kare hiçbir zaman negatif değil |
| $(x - 3)^2 < 0$ | $\varnothing$ | Kare negatif olamaz |
| $(x - 3)^2 \leq 0$ | $\{3\}$ | Yalnızca kökte sıfır |

**Örnek 3 ($\Delta < 0$).** $x^2 + 2x + 5 > 0$: $\Delta = 4 - 20 = -16 < 0$ ve $a = 1 > 0$. İfade her $x$ için pozitiftir: $\text{Ç.K.} = \mathbb{R}$. Aynı ifade için $x^2 + 2x + 5 < 0$ eşitsizliğinin çözüm kümesi $\varnothing$'dir.

**Kural.**
1. Eşitsizliği $ax^2 + bx + c \ (>, \geq, <, \leq)\ 0$ biçimine getir: her şey bir tarafta, öbür taraf $0$.
2. $\Delta$'ya bak, kökleri bul.
3. İşaret tablosunu kur: kökler dışı $a$ ile aynı, kökler arası ters.
4. İstenen işaretli bölgeleri seç; eşittir varsa kökleri ekle.

![Karar şeması: Her şeyi bir tarafa topla, sonra Δ = b² − 4ac hesapla. Δ > 0 ise iki kök, arada a'ya ters. Δ = 0 ise çift kök, işaret değişmez. Δ < 0 ise kök yok, hep a'nın işareti. Üç yol da İstenen işareti seç, uçlara bak kutusunda birleşiyor.](gorsel/ayt-matematik/05-01-adimlar.svg "Son adımı unutma: eşitsizlikte eşittir varsa kökler çözüme girer.")

**Örnek 4 (önce düzenle).** $x^2 < 2x + 8$. Her şeyi sola topla: $x^2 - 2x - 8 < 0$, $(x + 2)(x - 4) < 0$. $a > 0$, kökler arası negatif: $\text{Ç.K.} = (-2, 4)$.

> **Tuzak:** $x^2 < 9$ eşitsizliğinden "$x < 3$" yazmak. Doğrusu $x^2 - 9 < 0$, $(x + 3)(x - 3) < 0$, yani $-3 < x < 3$. $x = -5$ için $x < 3$ sağlanır ama $25 < 9$ yanlıştır.

## Her $x$ için pozitif ya da negatif

**Örnek.** $x^2 - 2x + m > 0$ eşitsizliği **her** $x$ gerçek sayısı için sağlanıyorsa $m$ hangi değerleri alır?

Parabol yukarı açılıyor ($a = 1 > 0$). Grafiğin tamamının x ekseninin üstünde kalması için x eksenine hiç değmemeli: kök olmamalı, $\Delta < 0$.

$$\Delta = (-2)^2 - 4 \cdot 1 \cdot m = 4 - 4m < 0 \quad\Rightarrow\quad m > 1$$

Kontrol: $m = 1$ olsaydı $(x - 1)^2 > 0$ olur, $x = 1$'de sağlanmazdı. Bu yüzden eşitlik yok.

**Kural.** $a \neq 0$ olmak üzere

- Her $x \in \mathbb{R}$ için $ax^2 + bx + c > 0$ ise $a > 0$ ve $\Delta < 0$ olmalıdır.
- Her $x \in \mathbb{R}$ için $ax^2 + bx + c < 0$ ise $a < 0$ ve $\Delta < 0$ olmalıdır.
- Eşitsizlikte eşittir varsa ($\geq 0$ ya da $\leq 0$) kökte $0$ olmasına izin verilir: koşul $\Delta \leq 0$ olur.

**Örnek 2.** Her $x$ için $-x^2 + 4x + m < 0$ ise: $a = -1 < 0$ zaten sağlanıyor. $\Delta = 16 + 4m < 0$, yani $m < -4$.

> **Tuzak:** Başkatsayıda parametre varsa ($mx^2 + \dots$) $a$'nın işaretini de koşula yaz. $mx^2 + 4x + m > 0$ her $x$ için sağlanacaksa $m > 0$ ve $\Delta = 16 - 4m^2 < 0$ olmalı, yani $m > 2$. $m < -2$ değerleri de $\Delta < 0$ yapar ama o zaman parabol aşağı açılır ve ifade hep negatiftir.

## Kökler verilmişse katsayılar

**Örnek.** $x^2 + bx + c < 0$ eşitsizliğinin çözüm kümesi $(-1, 4)$ ise $b$ ve $c$ kaçtır?

$a = 1 > 0$ iken ifade yalnızca kökler arasında negatiftir. Demek ki kökler $-1$ ve $4$:

$$x^2 + bx + c = (x + 1)(x - 4) = x^2 - 3x - 4 \quad\Rightarrow\quad b = -3,\ c = -4$$

Çözüm kümesinin uçları (eşitsizlik açık ya da kapalı fark etmez) ifadenin kökleridir.

## Günlük hayatta: ne zaman, hangi aralıkta?

**Örnek.** Yerden yukarı atılan bir topun $t$ saniye sonraki yüksekliği $h(t) = -5t^2 + 30t$ metredir. Top kaç saniye boyunca $40$ metreden yüksektir?

![Yükseklik–zaman grafiği. Mavi parabol t = 0'da 0 m'den başlıyor, t = 3'te 45 m'ye çıkıyor, t = 6'da yere iniyor. 40 m yüksekliğinde kırmızı kesikli yatay çizgi var. Parabol bu çizgiyi t = 2 ve t = 4'te kesiyor; aradaki bölge açık yeşil boyalı ve h(t) > 40 yazıyor.](gorsel/ayt-matematik/05-01-top.svg "Parabol kırmızı çizginin üstünde kaldığı sürece top 40 m'den yüksektir.")

$$-5t^2 + 30t > 40 \quad\Rightarrow\quad -5t^2 + 30t - 40 > 0 \quad\Rightarrow\quad t^2 - 6t + 8 < 0$$

($-5$'e bölünce eşitsizlik yön değiştirir.) $(t - 2)(t - 4) < 0$, kökler arası: $2 < t < 4$. Top $4 - 2 = 2$ saniye boyunca $40$ metreden yüksektir.

Kontrol: $h(3) = -45 + 90 = 45 > 40$; $h(1) = 25 < 40$.

## ÖSYM tuzakları

> **Kökleri sayıp saymamak:** "$< 0$" sorusunda kökler çözüme girmez, "$\leq 0$" sorusunda girer. Tam sayı sayma sorularında seçeneklerde bu ikisinin farkı (genellikle $2$) hep bulunur.

> **$a < 0$ iken ezbere "arası negatif" demek:** Kökler arası $a$ ile **ters** işaretlidir. $a < 0$ ise arası pozitif, dışı negatiftir.

> **Negatif sayıyla bölüp yönü çevirmemek:** $-5t^2 + 30t - 40 > 0$ eşitsizliğini $-5$'e bölen $t^2 - 6t + 8 < 0$ yazmalıdır.

> **"Her $x$ için" koşulunda $a$'yı unutmak:** $\Delta < 0$ tek başına yetmez; $> 0$ için $a > 0$, $< 0$ için $a < 0$ şartı da vardır.

> **$\Delta = 0$ durumunu karıştırmak:** $(x - 3)^2 > 0$ eşitsizliğinin çözümü $\mathbb{R}$ değil, $\mathbb{R} - \{3\}$'tür; $(x - 3)^2 \leq 0$ eşitsizliğinin çözümü boş küme değil, $\{3\}$'tür.

## Kendini dene

### Soru 1
$x^2 - 2x - 15 < 0$ eşitsizliğini sağlayan kaç tam sayı vardır?

A) $6$
B) $7$
C) $8$
D) $9$
E) $10$

**Cevap:** B
**Çözüm:** $(x + 3)(x - 5) < 0$; $a > 0$ olduğundan kökler arası negatiftir: $-3 < x < 5$. Tam sayılar $-2, -1, 0, 1, 2, 3, 4$: $7$ tane. $9$, kökleri de sayanın cevabıdır; "$< 0$" olduğu için kökler girmez.

### Soru 2
Her $x$ gerçek sayısı için $x^2 + mx + 9 > 0$ olduğuna göre $m$ kaç farklı tam sayı değeri alabilir?

A) $5$
B) $6$
C) $11$
D) $12$
E) $13$

**Cevap:** C
**Çözüm:** $a = 1 > 0$; gereken koşul $\Delta = m^2 - 36 < 0$, yani $-6 < m < 6$. Tam sayılar $-5$'ten $5$'e: $11$ tane. $13$, $\Delta \leq 0$ alıp $\pm 6$'yı da sayanın; $5$, yalnızca pozitif değerleri sayanın cevabıdır.

### Soru 3
$-x^2 + 4x + 12 \geq 0$ eşitsizliğinin çözüm kümesi aşağıdakilerden hangisidir?

A) $(-\infty, -2] \cup [6, \infty)$
B) $[-6, 2]$
C) $(-2, 6)$
D) $[-2, 6]$
E) $(-\infty, -6] \cup [2, \infty)$

**Cevap:** D
**Çözüm:** $-1$ ile çarpıp yönü çevir: $x^2 - 4x - 12 \leq 0$, $(x + 2)(x - 6) \leq 0$; kökler arası ve kökler: $[-2, 6]$. A, $a < 0$ iken dışarıyı seçmek; C, eşittiri unutup uçları atmaktır. B ve E kökleri ters işaretle bulur.

## Özet kartı

- $ax^2 + bx + c$: kökler dışı $a$ ile **aynı**, kökler arası $a$ ile **ters** işaretlidir.
- $\Delta = 0$ ise kökün iki yanı da $a$ ile aynı işaretli (çift katlı kök); $\Delta < 0$ ise her yerde $a$'nın işareti.
- Önce her şeyi bir tarafa topla; negatif sayıyla çarpar ya da bölersen yönü çevir.
- $\leq$, $\geq$: kökler dahil (dolu yuvarlak); $<$, $>$: dahil değil (boş yuvarlak).
- Her $x$ için $> 0$: $a > 0$ ve $\Delta < 0$. Her $x$ için $< 0$: $a < 0$ ve $\Delta < 0$.
- Çözüm kümesinin uçları ifadenin kökleridir; buradan katsayılar bulunur.

## Sonraki adım

Alıştırmaya geç (aşağıdaki düğme). Sonraki ders **İki İfadenin Çarpımı ve Bölümü Şeklinde Verilen Eşitsizliklerin Çözüm Kümesi**: $(x + 3)(x^2 + x - 2) \leq 0$ ya da $\frac{x - 1}{x + 2} \geq 0$ gibi eşitsizliklerde aynı işaret tablosunu birden çok çarpanla kuracak, paydanın köklerini neden hiç çözüme almadığımızı göreceksin.
