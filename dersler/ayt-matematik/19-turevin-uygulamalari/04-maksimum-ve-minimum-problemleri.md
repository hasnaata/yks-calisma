---
baslik: Maksimum ve Minimum Problemleri
ders: ayt-matematik
sure: 25 dk
kaynak: MEBİ Konu Özeti 3e7f041745
guncelleme: 2026-12-12
---
# Maksimum ve Minimum Problemleri

<div class="giris" dir="rtl" lang="ar">

**الدرس ده عن إيه؟** عن مسائل "أكبر قيمة وأصغر قيمة" (maksimum ve minimum problemleri): أكبر مساحة، أقل تكلفة، أعلى دخل، وإزاي المشتقة (türev) بتحلها.

- هتتعلم تحوّل الكلام لدالة فيها متغير واحد بس، وتحدد المدى اللي المتغير ده ممكن ياخده.
- هتلاقي رأس القطع المكافئ (parabol)، اللي اسمه نقطة الرأس (tepe noktası)، بالمشتقة، وتعرف إمتى بيبقى أكبر قيمة وإمتى أصغر قيمة.
- هتحل مسائل زي سور جنينة جنب حيطة، وعلبة من كرتونة، وسعر منتج لما يغلى بيقل بيعه.

**ليه مهم؟** المسائل دي بتيجي في AYT في صورة قصة قصيرة من الحياة، والطريقة دايمًا واحدة: دالة، مشتقة، وبعدين تتأكد من الإشارة.

لو فهمت الخطوات هنا، هتلاقي أغلب المسائل دي بتتحل في كام سطر.

</div>

**Bu dersin sonunda:** "en büyük alan", "en az malzeme", "en çok gelir" gibi bir durumu tek değişkenli bir fonksiyona dönüştürüp türevle en büyük ya da en küçük değerini bulabileceksin.

> **AYT'de yeri:** Türev uygulamalarının en sık gelen kalıbıdır. Kısa bir durum verilir (duvar kenarında bahçe, köşeleri kesilen karton, fiyat artınca azalan satış, bir eğri altındaki dikdörtgen, iki sayının çarpımı) ve en büyük ya da en küçük değer sorulur. İkinci dereceden fonksiyonun tepe noktası da bu dersin aracıdır.

## Önce hatırla

<details><summary>Grafik çiziminden: $f(x) = x^3 - 3x$ fonksiyonunun yerel maksimum ve yerel minimum değerleri nedir?</summary>
$f'(x) = 3x^2 - 3 = 3(x - 1)(x + 1)$; kökler $-1$ ve $1$. $x = -1$'de $f'$, $+$'dan $-$'ye geçer: yerel maks $f(-1) = 2$. $x = 1$'de $-$'den $+$'ya geçer: yerel min $f(1) = -2$.
</details>

<details><summary>Grafik çiziminden: $f'(x) = (x - 2)^2$ ise $f$'nin $x = 2$'de ekstremumu var mıdır?</summary>
Yoktur. $(x - 2)^2$ ifadesi $2$'nin iki yanında da pozitiftir; $f'$ işaret değiştirmez, $f$ hep artandır. $f'(2) = 0$ olması ekstremum için yetmez.
</details>

## Türev neden işe yarar?

Bilimde, mühendislikte ve iş hayatında hep "en iyi" sonuç aranır: en az harcamayla en çok kazanç, en kısa yol, en az malzemeyle en büyük hacim. Bu tür sorularda istenen büyüklük bir fonksiyon olarak yazılır ve o fonksiyonun en büyük ya da en küçük değeri bulunur. Önceki derslerde gördüğün gibi bu değerler, türevin sıfır olup **işaret değiştirdiği** noktalarda ya da aralığın **uç noktalarında** ortaya çıkar.

Fonksiyonun tanımlı olduğu noktalardan türevin sıfır olduğu ya da türevin tanımsız olduğu noktalara **kritik nokta** denir. Bir kritik nokta yerel maksimum, yerel minimum ya da ($x^3$ fonksiyonunda $x = 0$ gibi) ikisi de olmayan bir nokta olabilir; hangisi olduğunu işaret tablosu söyler.

![Altı adımlık akış şeması: 1. Neyi en büyük ya da en küçük yapacağız? 2. Tek değişkenli fonksiyon yaz. 3. Değişkenin aralığını belirle. 4. f′(x) = 0 çöz. 5. İşaret tablosu ve uç noktalar. 6. İstenen değeri hesapla.](gorsel/ayt-matematik/19-04-adimlar.svg "En sık hata 2. ve 3. adımdadır: iki değişkeni teke indirmek ve değişkenin hangi aralıkta olabileceğini yazmak.")

## Parabolün en büyük ve en küçük değeri

**Örnek.** $f(x) = x^2 - 6x + 5$ fonksiyonunun en küçük değerini türevle bulalım.

$f'(x) = 2x - 6 = 0$ ise $x = 3$. $x < 3$ iken $f' < 0$, $x > 3$ iken $f' > 0$: $x = 3$'te minimum var. En küçük değer $f(3) = 9 - 18 + 5 = -4$.

![Koordinat düzleminde f(x) = x² − 6x + 5 parabolü. Kolları yukarı bakıyor, x eksenini 1 ve 5'te, y eksenini 5'te kesiyor. Tepe noktası T(3, −4) kırmızı ile en küçük değer olarak işaretli; x = 3 simetri ekseni kesikli çizgiyle gösterilmiş.](gorsel/ayt-matematik/19-04-parabol.svg "Tepe noktası iki kökün tam ortasındadır: (1 + 5) / 2 = 3.")

**Kural.** $a \neq 0$ olmak üzere $f(x) = ax^2 + bx + c$ parabolünde $f'(x) = 2ax + b = 0$ denkleminin kökü tepe noktasının apsisidir:

$$r = -\frac{b}{2a}$$

Bunu fonksiyonda yerine yazarsan tepe noktasının ordinatı çıkar:

$$k = f\!\left(-\frac{b}{2a}\right) = a \cdot \frac{b^2}{4a^2} - \frac{b^2}{2a} + c = \frac{4ac - b^2}{4a}$$

- $a > 0$ ise kollar yukarı bakar; $k$ fonksiyonun **en küçük** değeridir.
- $a < 0$ ise kollar aşağı bakar; $k$ fonksiyonun **en büyük** değeridir.

Kontrol: $x^2 - 6x + 5$ için $k = \frac{4 \cdot 1 \cdot 5 - 36}{4} = \frac{-16}{4} = -4$.

## Sayı problemleri

**Örnek.** Toplamları $20$ olan iki pozitif reel sayının çarpımı en çok kaç olabilir?

- Sayılar $x$ ve $20 - x$, $0 < x < 20$.
- Çarpım: $P(x) = x(20 - x) = 20x - x^2$.
- $P'(x) = 20 - 2x = 0$ ise $x = 10$; $P'$, $+$'dan $-$'ye geçer: maksimum.
- $P(10) = 10 \cdot 10 = 100$.

İki değişken ($x$ ve $y$) varken önce aralarındaki ilişkiyi ($x + y = 20$) kullanıp birini yok et. Türev tek değişkenli fonksiyona uygulanır.

## Geometri problemleri

### Duvar kenarındaki bahçe

**Örnek.** $40$ m telle, bir kenarı düz bir duvar olan dikdörtgen bir bahçenin öbür üç kenarı çevrilecek. Bahçenin alanı en çok kaç m² olur?

![Üstte taranmış uzun bir duvar. Duvarın altında yeşil dikdörtgen bahçe; duvara dik iki kenar x, duvara paralel alt kenar 40 − 2x olarak işaretli. Tel yalnızca bu üç kenarda, mavi kalın çizgiyle gösterilmiş.](gorsel/ayt-matematik/19-04-bahce.svg "Duvar tarafına tel çekilmez; telin tamamı iki x ve bir 40 − 2x kenarına harcanır.")

- Duvara dik kenarlar $x$, paralel kenar $40 - 2x$. Kenarlar pozitif olmalı: $0 < x < 20$.
- Alan: $A(x) = x(40 - 2x) = 40x - 2x^2$.
- $A'(x) = 40 - 4x = 0$ ise $x = 10$; $A'$, $+$'dan $-$'ye geçer.
- $A(10) = 10 \cdot 20 = 200$ m².

Bahçe $10 \times 20$ çıkar: duvara paralel kenar, dik kenarın iki katıdır. Dört kenarı da telle çevrilen dikdörtgende ise en büyük alan **kare**de elde edilir.

### Üstü açık kutu

**Örnek.** Bir kenarı $12$ cm olan kare kartonun dört köşesinden kenarı $x$ cm olan eş kareler kesiliyor, kenarlar katlanarak üstü açık bir kutu yapılıyor. Kutunun hacmi en çok kaç cm³ olur?

![Kenarı 12 cm olan mavi kare karton. Dört köşesinde kenarı x olan kırmızı taralı kareler kesilecek. Ortadaki tabanın kenarı 12 − 2x; katlama çizgileri kesikli.](gorsel/ayt-matematik/19-04-kutu.svg "Kesilen karelerin kenarı kutunun yüksekliği olur, taban kenarı ise 12 − 2x kalır.")

- Taban kenarı $12 - 2x$, yükseklik $x$; $0 < x < 6$.
- Hacim: $V(x) = x(12 - 2x)^2$.
- Çarpımın türevi: $V'(x) = (12 - 2x)^2 + x \cdot 2(12 - 2x)(-2) = (12 - 2x)(12 - 2x - 4x) = (12 - 2x)(12 - 6x)$.
- $V'(x) = 0$ ise $x = 6$ ya da $x = 2$. $x = 6$ aralıkta değil (taban yok olur). $x = 2$'de $V'$, $+$'dan $-$'ye geçer.
- $V(2) = 2 \cdot 8^2 = 128$ cm³.

> **Tuzak:** $f'(x) = 0$ denkleminin bütün köklerini cevap sanmak. Aralığın dışında kalan ($x = 6$ gibi) kökler atılır.

## Kapalı aralıkta en büyük ve en küçük değer

**Örnek.** $f(x) = x^3 - 6x^2 + 9x$ fonksiyonunun $[0, 5]$ aralığındaki en büyük ve en küçük değeri nedir?

$f'(x) = 3(x - 1)(x - 3)$; kritik noktalar $1$ ve $3$, ikisi de aralıkta. Kritik noktalarda ve uçlarda değerleri hesapla:

| $x$ | $0$ (uç) | $1$ | $3$ | $5$ (uç) |
|---|---|---|---|---|
| $f(x)$ | $0$ | $4$ | $0$ | $20$ |

En büyük değer $20$ (uç noktada), en küçük değer $0$. Yerel maksimum $4$ olsa da aralıktaki **en büyük** değer o değildir.

**Kural.** Kapalı bir $[a, b]$ aralığında sürekli bir fonksiyonun en büyük ve en küçük değeri ya bir kritik noktada ya da uç noktalardan birindedir. Hepsini hesapla, karşılaştır.

## Ekonomi problemleri

**Örnek.** Bir ürün $50$ TL'ye satıldığında günde $200$ adet satılıyor. Fiyattaki her $1$ TL artış, günlük satışı $2$ adet azaltıyor. Günlük gelirin en çok olması için ürünün fiyatı kaç TL olmalıdır?

- Fiyat $x$ TL artırılsın: fiyat $50 + x$, satış $200 - 2x$.
- Gelir: $R(x) = (50 + x)(200 - 2x) = 10\,000 + 100x - 2x^2$.
- $R'(x) = 100 - 4x = 0$ ise $x = 25$; $R'$, $+$'dan $-$'ye geçer.
- Fiyat $75$ TL, satış $150$ adet, gelir $75 \cdot 150 = 11\,250$ TL.

Kontrol: zam yokken gelir $50 \cdot 200 = 10\,000$ TL; $25$ TL zamla gelir artmış.

> **Tuzak:** Soruda sorulanı karıştırmak. Bulunan $x = 25$ "artış miktarıdır"; fiyat soruluyorsa $75$, gelir soruluyorsa $11\,250$ yazılır.

### Günlük hayatta türev

Türev, bir büyüklüğün başka bir büyüklüğe göre **değişim hızıdır**. Bu yüzden:

- Ekonomide bir malın talep fonksiyonunun türevi, fiyattaki küçük bir değişikliğin talebi ne kadar değiştirdiğini gösterir. Maliyet fonksiyonunun türevine **marjinal maliyet** denir: bir birim daha üretmenin yaklaşık ek maliyetidir.
- Bir şirketin gelirinin zamanla ne kadar hızlı değiştiği ya da bir hisse senedi fiyatının değişim hızı türevle incelenir.
- Maliyeti en aza indirmek, kârı en üst düzeye çıkarmak ya da yolculuk süresini kısaltmak gibi **optimizasyon** problemlerinde kritik noktalar aranır.
- İstatistikte bir veri setindeki eğilimi ve bir değişkenin öbürüne etkisini incelemek için de türevden yararlanılır.

## Uzaklık problemleri: karesini al

**Örnek.** $y = \sqrt{x}$ eğrisi üzerindeki noktalardan $A(3, 0)$ noktasına en yakın olanı bulalım.

Eğri üzerindeki nokta $P(x, \sqrt{x})$. Uzaklığın kendisi kareköklüdür; uzaklık en küçükken **karesi de** en küçüktür. Bu yüzden karesiyle çalış:

$$d^2 = (x - 3)^2 + (\sqrt{x})^2 = x^2 - 5x + 9$$

$(d^2)' = 2x - 5 = 0$ ise $x = \frac{5}{2}$. $d^2 = \frac{25}{4} - \frac{25}{2} + 9 = \frac{11}{4}$, en kısa uzaklık $d = \frac{\sqrt{11}}{2}$. Nokta $P\left(\frac{5}{2}, \frac{\sqrt{10}}{2}\right)$.

**Kural.** Bir eğrinin bir **doğruya** en yakın noktasında eğrinin teğeti o doğruya paraleldir. Bu yüzden doğruya en yakın noktayı ararken teğetin eğimini doğrunun eğimine eşitlemek yeter (önceki dersteki paralel teğet).

## ÖSYM tuzakları

> **İki değişkenle türev almak:** $A = x \cdot y$ yazıp hemen türev alınmaz. Önce verilen koşulla ($x + y = 20$, çevre, hacim) bir değişkeni yok et.

> **Aralığı unutmak:** Uzunluk, adet, fiyat pozitif olur. $f'(x) = 0$'ın aralık dışındaki kökü (kutuda $x = 6$) cevap değildir.

> **Uç noktaları atlamak:** Kapalı aralıkta en büyük değer uçta çıkabilir. Yalnızca yerel ekstremuma bakan yanlış cevabı bulur.

> **Sorulanı vermemek:** $x$'i bulmak çoğu zaman yarım iştir. Soru alanı, hacmi, fiyatı ya da geliri istiyor olabilir; son satırda soruyu bir kez daha oku.

> **Tepe noktasında işaret:** $a < 0$ ise $\frac{4ac - b^2}{4a}$ en büyük değerdir; $a > 0$ ise en küçük değer. Kolların yönüne bakmadan "maksimum" deme.

## Kendini dene

### Soru 1
Toplamları $12$ olan iki pozitif reel sayıdan birinin karesi ile diğerinin çarpımı en çok kaç olabilir?

A) $128$
B) $216$
C) $256$
D) $288$
E) $324$

**Cevap:** C
**Çözüm:** Sayılar $x$ ve $y = 12 - x$ ise $P = x \cdot y^2 = (12 - y)y^2 = 12y^2 - y^3$. $P' = 24y - 3y^2 = 3y(8 - y) = 0$ ise $y = 8$, $x = 4$; $P = 4 \cdot 64 = 256$. $216$, sayıları eşit ($6$ ve $6$) alan birinin cevabıdır; eşit bölmek yalnızca $x \cdot y$ çarpımında en büyük sonucu verir.

### Soru 2
$f(x) = -2x^2 + 8x + 3$ fonksiyonunun en büyük değeri kaçtır?

A) $3$
B) $5$
C) $8$
D) $11$
E) $19$

**Cevap:** D
**Çözüm:** $f'(x) = -4x + 8 = 0$ ise $x = 2$; $a < 0$ olduğu için burası maksimumdur. $f(2) = -8 + 16 + 3 = 11$. $19$, $-2x^2$ teriminin işaretini kaçıranın ($8 + 8 + 3$) cevabıdır.

### Soru 3
$y = 6 - x$ doğrusu üzerinde, birinci bölgede bir $P$ noktası alınıyor. $P$'den eksenlere inen dikmeler eksenlerle birlikte bir dikdörtgen oluşturuyor.

Bu dikdörtgenin alanı en çok kaç birimkaredir?

A) $6$
B) $9$
C) $12$
D) $18$
E) $36$

**Cevap:** B
**Çözüm:** $P(x, 6 - x)$ ve $0 < x < 6$; alan $A(x) = x(6 - x) = 6x - x^2$. $A'(x) = 6 - 2x = 0$ ise $x = 3$; $A(3) = 3 \cdot 3 = 9$. $18$, doğrunun eksenlerle oluşturduğu üçgenin alanıdır; dikdörtgen bunun yarısını kaplar.

## Özet kartı

- Adımlar: istenen büyüklüğü tek değişkenle yaz, aralığı belirle, $f'(x) = 0$ çöz, işaret tablosu ve uçlarla karar ver.
- Parabolde tepe: $r = -\frac{b}{2a}$, $k = \frac{4ac - b^2}{4a}$; $a > 0$ ise en küçük, $a < 0$ ise en büyük değer.
- İki değişken varsa önce aradaki koşulla birini yok et.
- Kapalı aralıkta uç noktaların değerini de hesapla.
- Uzaklıkta kareköklü ifadeyle değil, $d^2$ ile çalış.
- Son adımda sorulanı ver: $x$ mi, alan mı, fiyat mı?

## Sonraki adım

Alıştırmaya geç (aşağıdaki düğme). Sonraki ders **Belirsiz İntegral ve İntegral Alma Kuralları**: şimdiye kadar fonksiyondan türeve gittin; integralde yönü tersine çevirip türevi verilen fonksiyonu bulacaksın.
