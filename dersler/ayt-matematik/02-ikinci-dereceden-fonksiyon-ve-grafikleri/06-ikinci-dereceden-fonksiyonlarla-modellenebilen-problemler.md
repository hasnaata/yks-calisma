---
baslik: İkinci Dereceden Fonksiyonlarla Modellenebilen Problemler
ders: ayt-matematik
sure: 25 dk
kaynak: MEBİ Konu Özeti 3fc660465c
guncelleme: 2026-12-12
---
# İkinci Dereceden Fonksiyonlarla Modellenebilen Problemler

<div class="giris" dir="rtl" lang="ar">

**الدرس ده عن إيه؟** عن مسائل من الحياة بتتحوّل لدالة تربيعية (ikinci dereceden fonksiyon)، والإجابة بتطلع من رأس القطع المكافئ (tepe noktası).

- هتعرف إن لو a موجب، الرأس بيدّيك أصغر قيمة (en küçük değer)، ولو a سالب بيدّيك أكبر قيمة (en büyük değer).
- هتتعلم تكتب الدالة بنفسك من الحكاية: مساحة سور، كورة اترمت لفوق، سعر تذكرة وإيراد، نفق أو كوبري.
- هتعرف تتأكد إن الرأس جوّه القيم المسموحة، ولو برّه تجرّب أطراف الفترة.

**ليه مهم؟** أسئلة «أكبر مساحة كام؟» و«أعلى ارتفاع وصلته الكورة كام؟» من أشهر أسئلة الدوال التربيعية في AYT.

كل مسألة هنا ليها نفس الخطوات، فلو مسكت الطريقة هتحل أي واحدة.

</div>

**Bu dersin sonunda:** bir durumu ikinci dereceden fonksiyonla yazabilecek, tepe noktasından en büyük ya da en küçük değeri bulabilecek ve bu değerin durumda ne anlama geldiğini söyleyebileceksin.

> **AYT'de yeri:** "Çevresi verilen bahçenin alanı en çok kaç m² olur?", "Topun ulaştığı en büyük yükseklik kaç metredir?", "Gelirin en büyük olması için fiyat kaç TL olmalıdır?" ve kesiti parabol olan kemer, tünel ya da köprü soruları gelir. Hepsi fonksiyonu kurup tepe noktasını bulmaya dayanır.

## Önce hatırla

<details><summary>Parabol ile doğrudan: $y = x^2 - 2x + 4$ parabolü ile $y = 2x$ doğrusunun birbirine göre durumu nedir?</summary>
Eşitle: $x^2 - 2x + 4 = 2x \Rightarrow x^2 - 4x + 4 = 0$, $\Delta = 16 - 16 = 0$. Doğru parabole teğettir; değme noktası $x = 2$, $y = 4$, yani $(2, 4)$.
</details>

<details><summary>Parabol ile doğrudan: $y = x^2 + 3x$ parabolü ile $y = x + 8$ doğrusunun kesişim noktalarının apsisleri toplamı kaçtır?</summary>
$x^2 + 3x = x + 8 \Rightarrow x^2 + 2x - 8 = 0$. Apsisler toplamı $-\frac{2}{1} = -2$. Kontrol: kökler $2$ ve $-4$, toplam $-2$.
</details>

## Tepe noktası: en büyük ya da en küçük değer

**Örnek.** $f(x) = x^2 - 6x + 11$ fonksiyonunun alabileceği en küçük değeri bulalım.

Tepe noktasının apsisi $r = -\frac{b}{2a} = -\frac{-6}{2} = 3$, ordinatı $k = f(3) = 9 - 18 + 11 = 2$. Tepe noktası $T(3, 2)$.

$a = 1 > 0$ olduğu için parabol yukarı açılır; en alt nokta tepe noktasıdır. En küçük değer $2$'dir ve $x = 3$ iken alınır. Bu fonksiyonun en büyük değeri yoktur.

**Örnek 2.** $g(x) = -2x^2 + 8x - 3$: $r = -\frac{8}{2 \cdot (-2)} = 2$, $k = g(2) = -8 + 16 - 3 = 5$. $a < 0$, parabol aşağı açılır; en büyük değer $5$'tir.

**Kural.** $f(x) = ax^2 + bx + c$ parabolünün tepe noktası $T(r, k)$ ise

$$r = -\frac{b}{2a}, \qquad k = f(r)$$

| $a$ | Parabol | Tepe noktasının ordinatı $k$ |
|---|---|---|
| $a > 0$ | Kolları yukarı | Fonksiyonun **en küçük** değeri |
| $a < 0$ | Kolları aşağı | Fonksiyonun **en büyük** değeri |

**$x$ sınırlıysa.** Problemlerde $x$ her değeri alamayabilir (uzunluk pozitiftir, süre bir aralıktadır). Tepe noktası izin verilen aralığın **dışındaysa** cevap aralığın uçlarındadır. Örneğin $f(x) = x^2 - 6x + 11$ için $4 \le x \le 7$ ise $r = 3$ aralıkta değildir. Bu aralıkta fonksiyon artandır: en küçük değer $f(4) = 3$, en büyük değer $f(7) = 18$.

![Akış şeması: Değişkeni seç x; büyüklüğü x ile fonksiyon yaz; tepe r = −b / 2a, k = f(r); r izin verilen aralıkta mı? Evet ise cevap k, en büyük ya da en küçük. Hayır ise aralık uçlarını da dene.](gorsel/ayt-matematik/02-06-adimlar.svg "Her modelleme sorusunda bu dört adımı sırayla uygula.")

## Alan problemi: en büyük alan

**Örnek.** $40$ m telle, bir kenarı duvar olan dikdörtgen bir bahçe çevrilecek. Duvar tarafına tel konmayacak. Bahçenin alanı en çok kaç m² olur?

Duvara dik kenarlar $x$ olsun. Tel üç kenara gider: iki $x$ ve duvara paralel kenar. Paralel kenar $40 - 2x$.

$$A(x) = x(40 - 2x) = -2x^2 + 40x, \qquad 0 < x < 20$$

$r = -\frac{40}{2 \cdot (-2)} = 10$ (aralıkta), $A(10) = 10 \cdot 20 = 200$. En büyük alan $200$ m²; kenarlar $10$ m ve $20$ m.

> **Tuzak:** Duvarı unutup dört kenara tel koymak. O zaman $x(20 - x)$ yazılır ve $100$ m² bulunur. Telin kaç kenara gittiğini şekil çizerek say.

## Atış problemi: en yüksek nokta

**Örnek.** $25$ m yükseklikteki bir terastan yukarı atılan bir topun $t$ saniye sonraki yerden yüksekliği $h(t) = -5t^2 + 20t + 25$ metredir.

- En yüksek an: $r = -\frac{20}{2 \cdot (-5)} = 2$ s. En büyük yükseklik $h(2) = -20 + 40 + 25 = 45$ m.
- Yere düşme: $h(t) = 0 \Rightarrow -5(t^2 - 4t - 5) = 0 \Rightarrow -5(t - 5)(t + 1) = 0$, $t = 5$ s ($t = -1$ anlamsız).
- Başlangıç: $h(0) = 25$ m, terasın yüksekliği.

![Koordinat düzleminde yatay eksen t (s), dikey eksen h (m). Mavi parabol (0, 25) noktasından başlayıp T(2, 45) en yüksek noktasına çıkıyor, sonra inip t = 5'te yatay eksene değiyor; burası yere düşer olarak işaretli.](gorsel/ayt-matematik/02-06-atis.svg "Tepe noktasının apsisi en yüksek an, ordinatı en büyük yüksekliktir. Grafik topun yolu değil, yüksekliğin zamana göre değişimidir.")

## Gelir problemi: en uygun fiyat

**Örnek.** Bir kafede bir tatlı $50$ TL'ye satıldığında günde $200$ tane satılıyor. Fiyattaki her $1$ TL artış günlük satışı $2$ tane azaltıyor. Günlük gelirin en büyük olması için fiyat kaç TL olmalıdır?

Fiyat $x$ TL artırılsın. Fiyat $50 + x$, satış $200 - 2x$:

$$G(x) = (50 + x)(200 - 2x) = -2x^2 + 100x + 10\,000$$

$r = -\frac{100}{2 \cdot (-2)} = 25$. Fiyat $50 + 25 = 75$ TL, satış $200 - 50 = 150$, gelir $75 \cdot 150 = 11\,250$ TL.

Kısa yol: $G(x) = -2(x + 50)(x - 100)$; kökler $-50$ ve $100$, tepe noktası köklerin tam ortasında: $r = \frac{-50 + 100}{2} = 25$.

> **Tuzak:** Soru fiyatı soruyorsa $75$, artışı soruyorsa $25$, geliri soruyorsa $11\,250$ cevaptır. $x$'i neye dedin, cevabı yazmadan önce tekrar bak.

## Kemer, tünel, köprü: parabolü koordinata yerleştir

Kesiti parabol olan yapılarda **ekseni simetri ekseni** olacak biçimde koordinat seç; tepe noktası y ekseni üzerine gelir ve denklem $f(x) = ax^2 + k$ olur.

**Örnek (tünel, $a < 0$).** Kesiti parabol biçiminde olan bir tünelin girişi tabanda $8$ m genişliğinde, ortada $6$ m yüksekliktedir. Genişliği $4$ m olan bir araç tünelin tam ortasından geçecek. Aracın yüksekliği en çok kaç m olabilir?

Tepe $(0, 6)$, tabandaki uçlar $(-4, 0)$ ve $(4, 0)$: $f(x) = ax^2 + 6$, $f(4) = 16a + 6 = 0$, $a = -\frac{3}{8}$. Aracın köşeleri $x = \pm 2$'de: $f(2) = -\frac{3}{8} \cdot 4 + 6 = 4{,}5$ m.

![Parabol biçiminde bir tünel girişi; tabanda genişlik 8 m, ortadaki kesikli çizgide yükseklik 6 m. Ortada genişliği 4 m olan sarı dikdörtgen bir araç duruyor; aracın üst köşeleri parabole değiyor, yüksekliği h = ? diye işaretli.](gorsel/ayt-matematik/02-06-tunel.svg "Aracın üst köşeleri ortadan 2 m uzakta. O noktadaki parabol yüksekliği aracın en büyük yüksekliğidir.")

**Örnek (asma köprü, $a > 0$).** Asma köprülerde iki ana kule arasındaki taşıyıcı kablolar, kolları yukarı açılan bir parabole benzer. Kuleler arası $200$ m, kablonun kulelerdeki yüksekliği yoldan $50$ m, ortadaki en alçak noktası $10$ m olsun. Yolun ortasını orijin alırsak $f(x) = ax^2 + 10$ ve $f(100) = 10\,000a + 10 = 50$, $a = 0{,}004$. Ortadan $50$ m uzakta kablonun yüksekliği $f(50) = 0{,}004 \cdot 2500 + 10 = 20$ m'dir.

![İstanbul Boğazı üzerinde bir asma köprü. İki yüksek kule arasında ana kablolar aşağı doğru sarkarak yukarı açılan bir eğri çiziyor.](gorsel/ayt-matematik/02-06-asma-kopru.jpg "Kuleler arasındaki ana kabloya bak: en alçak noktası ortada, kollar kulelere doğru yükselir. Bu, a > 0 olan bir parabole örnektir. Görsel: Jorge Láscar, CC BY 2.0.")

Parabollerin günlük hayatta başka kullanım alanları da vardır: çanak antenler ve fenerlerin yansıtıcıları parabol kesitlidir; atılan bir topun ya da fıskiyeden çıkan suyun izlediği yol, kolları aşağı açılan bir parabole benzer.

## ÖSYM tuzakları

> **$a$'nın işaretine bakmamak:** $a > 0$ iken tepe noktası en küçük değeri verir, en büyük değer yoktur. "En büyük değer" sorulan bir soruda $a > 0$ ise ya $x$ sınırlıdır ya da bir şeyi yanlış kurmuşsundur.

> **$r$ ile $k$'yi karıştırmak:** $r$ değerin **alındığı yer** (kaç saniyede, kaç TL artışta), $k$ ise **değerin kendisi**dir (kaç metre, kaç TL). Soruda hangisinin istendiğini oku.

> **Tanım aralığını unutmak:** Uzunluk, süre, adet pozitiftir. Tepe noktası izin verilen aralığın dışındaysa cevap aralığın ucundadır.

> **Yükseklik grafiğini yol sanmak:** $h(t)$ grafiği topun havada çizdiği yol değil, yüksekliğin zamana göre değişimidir; yatay eksen zamandır.

> **Koordinatı kötü seçmek:** Kemer ve köprüde orijini simetri ekseni üzerine koy. Böylece $b = 0$ olur ve tek bilinmeyen $a$ kalır.

## Kendini dene

### Soru 1
$f(x) = -x^2 + 6x + 1$ fonksiyonunun alabileceği en büyük değer kaçtır?

A) $1$
B) $3$
C) $9$
D) $10$
E) $19$

**Cevap:** D
**Çözüm:** $r = -\frac{6}{2 \cdot (-1)} = 3$, $f(3) = -9 + 18 + 1 = 10$. $3$, en büyük değerin alındığı $x$'tir, değerin kendisi değildir; $9$, sabit terim $1$'i eklemeyi unutanın cevabıdır.

### Soru 2
Toplamları $14$ olan iki gerçek sayının çarpımı en çok kaçtır?

A) $13$
B) $24$
C) $40$
D) $48$
E) $49$

**Cevap:** E
**Çözüm:** Sayılar $x$ ve $14 - x$: $P(x) = x(14 - x) = -x^2 + 14x$, $r = 7$, $P(7) = 49$. $48$, sayıları tam sayı ve farklı sanıp $6 \cdot 8$ alanın cevabıdır; sayılar eşit olabilir.

### Soru 3
Yerden yukarı doğru atılan bir topun $t$ saniye sonraki yüksekliği $h(t) = -5t^2 + 30t$ metredir. Top en çok kaç metre yükselir?

A) $15$
B) $30$
C) $45$
D) $60$
E) $90$

**Cevap:** C
**Çözüm:** $r = -\frac{30}{2 \cdot (-5)} = 3$ s, $h(3) = -45 + 90 = 45$ m. $3$ s en yüksek an; topun yere düştüğü an $t = 6$ s'dir. $90$, $h(3)$ hesabında $-5t^2$ terimini unutanın cevabıdır.

## Özet kartı

- Tepe noktası: $r = -\frac{b}{2a}$, $k = f(r)$.
- $a > 0$: $k$ en küçük değer; $a < 0$: $k$ en büyük değer.
- Adımlar: değişkeni seç, fonksiyonu yaz, tepeyi bul, aralığı kontrol et.
- $r$ değerin alındığı yer, $k$ değerin kendisi; soruda hangisi isteniyor oku.
- Kökler biliniyorsa tepe noktası köklerin tam ortasındadır.
- Kemer, tünel, köprü: orijini simetri eksenine koy, $f(x) = ax^2 + k$ yaz.

## Sonraki adım

Alıştırmaya geç (aşağıdaki düğme). Sonraki ders **Tek ve Çift Fonksiyonların Grafiklerinin Simetri Özellikleri**: bugün kemer ve köprüde kullandığın y eksenine göre simetri, çift fonksiyonların temel özelliğidir.
