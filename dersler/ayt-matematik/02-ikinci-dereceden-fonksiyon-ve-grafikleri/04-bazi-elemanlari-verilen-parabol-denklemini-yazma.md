---
baslik: Bazı Elemanları Verilen Parabol Denklemini Yazma
ders: ayt-matematik
sure: 20 dk
kaynak: MEBİ Konu Özeti 1f809f117a
guncelleme: 2026-12-12
---
# Bazı Elemanları Verilen Parabol Denklemini Yazma

<div class="giris" dir="rtl" lang="ar">

**الدرس ده عن إيه؟** عن العكس: عندك رسمة قطع مكافئ (parabol) أو شوية معلومات عنه، وعايز تكتب معادلته.

- لو عندك الرأس (tepe noktası) ونقطة، هتستخدم a(x − r)² + k وتطلّع a.
- لو عندك نقط القطع مع محور x (kökler) ونقطة، هتستخدم a(x − x₁)(x − x₂).
- لو عندك تلات نقط عادية، هتعوّض في ax² + bx + c وتحل تلات معادلات.

**ليه مهم؟** في AYT كتير بيدّوك رسمة عليها نقط وبيسألوك عن قيمة الدالة عند نقطة تانية، والحل كله إنك تختار الشكل الصح من الأول.

الفكرة بسيطة: اختار الشكل المناسب، عوّض بالنقطة، وطلّع a.

</div>

**Bu dersin sonunda:** tepe noktası, x eksenini kestiği noktalar ya da herhangi üç noktası verilen bir parabolün denklemini, verilene uygun biçimi seçerek yazabileceksin.

> **AYT'de yeri:** Soru çoğunlukla bir grafikle gelir: tepe noktası ya da x eksenini kestiği noktalar ve bir nokta daha işaretlidir; "$f(4)$ kaçtır?", "$a + b + c$ kaçtır?", "tepe noktasının ordinatı kaçtır?" diye sorulur. Köprü kemeri, top atışı gibi günlük durumlarda da önce parabolün denklemi kurulur.

## Önce hatırla

<details><summary>Önceki dersten: $f(x) = x^2 - 6x + 11$ fonksiyonunu tepe noktası biçiminde yaz.</summary>
$x^2 - 6x = (x - 3)^2 - 9$, yani $f(x) = (x - 3)^2 - 9 + 11 = (x - 3)^2 + 2$. Tepe noktası $T(3, 2)$.
</details>

<details><summary>Önceki dersten: $f(x) = 2x^2 - 2x - 12$ fonksiyonunu çarpanlara ayrılmış biçimde yaz.</summary>
$2(x^2 - x - 6) = 2(x - 3)(x + 2)$. Kökler $3$ ve $-2$; baştaki $2$ unutulmaz.
</details>

## Hangi biçimi seçeceksin?

Bir parabolde üç bilinmeyen vardır: $a$, $b$, $c$. Tepe noktası biçimi ve çarpan biçimi, verilen bilgiyi doğrudan denklemin içine koyar; geriye yalnızca $a$ kalır.

![Karar şeması: Ne verildi? Tepe noktası ve bir nokta verildiyse a(x − r)² + k; kökler ve bir nokta verildiyse a(x − x₁)(x − x₂); herhangi üç nokta verildiyse ax² + bx + c ile üç denklem.](gorsel/ayt-matematik/02-04-karar.svg "Önce ne verildiğine bak, biçimi ona göre seç. İlk iki durumda tek bilinmeyen a'dır.")

## Tepe noktası ve bir nokta verilirse

**Örnek.** Tepe noktası $T(2, -3)$ olan parabol y eksenini $A(0, 5)$ noktasında kesiyor. Parabolün denklemini yazalım.

![Koordinat düzleminde kolları yukarı doğru mavi parabol. Tepe noktası T(2, −3) kırmızı, kesikli sarı çizgilerle eksenlere bağlanmış. Parabol y eksenini yeşil A(0, 5) noktasında kesiyor.](gorsel/ayt-matematik/02-04-tepe.svg "Tepe noktası r ve k'yi, A noktası a'yı verir.")

1. Tepe biçimine $r = 2$, $k = -3$ yaz: $f(x) = a(x - 2)^2 - 3$.
2. $A(0, 5)$ grafiğin üstünde, yani $f(0) = 5$: $a(0 - 2)^2 - 3 = 5 \Rightarrow 4a = 8 \Rightarrow a = 2$.
3. $f(x) = 2(x - 2)^2 - 3 = 2x^2 - 8x + 5$.

Kontrol: $f(0) = 5$, $r = -\frac{-8}{4} = 2$, $f(2) = 8 - 16 + 5 = -3$. Doğru.

**Kural.** Tepe noktası $T(r, k)$ ve üzerindeki bir $A(x_0, y_0)$ noktası verilen parabol için $f(x) = a(x - r)^2 + k$ yazılır; $A$'nın koordinatları yerine konup $a$ bulunur.

**Özel durum: x eksenine teğet.** Parabol x eksenine $(r, 0)$ noktasında teğetse tepe noktası x ekseni üzerindedir, $k = 0$: $f(x) = a(x - r)^2$.

Örnek: x eksenine $x = 3$'te teğet olan ve $(1, 8)$'den geçen parabol: $a(1 - 3)^2 = 8$, $a = 2$, $f(x) = 2(x - 3)^2$.

## x eksenini kestiği noktalar ve bir nokta verilirse

**Örnek.** x eksenini $-1$ ve $3$ noktalarında, y eksenini $A(0, -6)$ noktasında kesen parabolün denklemini yazalım.

![Koordinat düzleminde kolları yukarı doğru mavi parabol. x eksenini kırmızı x₁ = −1 ve x₂ = 3 noktalarında, y eksenini yeşil A(0, −6) noktasında kesiyor.](gorsel/ayt-matematik/02-04-kokler.svg "İki kök çarpanları, A noktası baştaki a katsayısını verir.")

1. Çarpan biçimine kökleri yaz: $f(x) = a(x + 1)(x - 3)$.
2. $f(0) = -6$: $a \cdot 1 \cdot (-3) = -6 \Rightarrow a = 2$.
3. $f(x) = 2(x + 1)(x - 3) = 2x^2 - 4x - 6$.

Tepe noktası da artık hazır: $r = \frac{-1 + 3}{2} = 1$, $f(1) = 2 \cdot 2 \cdot (-2) = -8$.

**Kural.** x eksenini $x_1$ ve $x_2$ noktalarında kesen ve $A(x_0, y_0)$ noktasından geçen parabol için $f(x) = a(x - x_1)(x - x_2)$ yazılır; $A$'nın koordinatları yerine konup $a$ bulunur.

> **Tuzak:** Kök $-1$ ise çarpan $(x + 1)$'dir. Kökü işaretiyle birlikte $x$'ten çıkar: $x - (-1)$.

## Herhangi üç nokta verilirse

**Örnek.** $f(x) = ax^2 + bx + c$ parabolü $(1, 4)$, $(-1, 6)$ ve $(2, 9)$ noktalarından geçiyor. Denklemi bulalım.

Her nokta fonksiyonu sağlar, üç denklem çıkar:

$$\begin{aligned} f(1) = 4 &: \quad a + b + c = 4 \\ f(-1) = 6 &: \quad a - b + c = 6 \\ f(2) = 9 &: \quad 4a + 2b + c = 9 \end{aligned}$$

1. İlk iki denklemi çıkar (yok etme): $2b = -2$, $b = -1$. Topla: $2a + 2c = 10$, $a + c = 5$.
2. Üçüncüde $b = -1$ yaz: $4a + c = 11$.
3. $4a + c = 11$ ile $a + c = 5$'i çıkar: $3a = 6$, $a = 2$; $c = 3$.

$$f(x) = 2x^2 - x + 3$$

Kontrol: $f(2) = 8 - 2 + 3 = 9$, $f(-1) = 2 + 1 + 3 = 6$. Doğru.

**Kural.** Tepe noktası ve kökler bilinmiyorsa, verilen üç nokta $f(x) = ax^2 + bx + c$'de yerine yazılır; üç bilinmeyenli üç denklem yok etme ya da yerine koyma yöntemiyle çözülür.

İpuçları:

- Noktalardan biri y ekseni üzerindeyse ($x = 0$) doğrudan $c$ bulunur, iş iki denkleme iner.
- $x = 1$ ve $x = -1$ noktaları verildiyse iki denklemi toplamak ve çıkarmak $b$'yi hemen verir.

## Simetri ipucu: eşit değerler

**Örnek.** Bir parabol $(1, 5)$ ve $(5, 5)$ noktalarından geçiyor ve en küçük değeri $-3$'tür. Denklemi nedir?

$f(1) = f(5)$ olduğu için bu iki nokta simetri ekseninin iki yanında eşit uzaklıktadır: $r = \frac{1 + 5}{2} = 3$. Tepe $T(3, -3)$ olur ve iş ilk duruma döner: $f(x) = a(x - 3)^2 - 3$, $f(1) = 4a - 3 = 5$, $a = 2$.

$$f(x) = 2(x - 3)^2 - 3$$

**Kural.** $f(m) = f(n)$ ise simetri ekseni $x = \frac{m + n}{2}$'dir. Bu bilgi, "üç nokta" sorusunu çoğu zaman "tepe noktası ve bir nokta" sorusuna çevirir.

## ÖSYM tuzakları

> **$a$'yı $1$ sanmak:** Kökleri $-1$ ve $3$ olan parabolü $(x + 1)(x - 3)$ diye yazıp bırakmak. Grafikteki üçüncü nokta tam da $a$'yı bulmak için verilmiştir.

> **Tepe noktasının işaretini ters koymak:** $T(-2, 1)$ için $a(x - 2)^2 + 1$ değil $a(x + 2)^2 + 1$ yazılır. Ters işaretli parabol de y ekseninde aynı noktadan geçebilir; bu yüzden y eksenindeki noktayla yapılan kontrol hatayı yakalamaz.

> **Simetrik noktayı görmemek:** Grafikte aynı yükseklikteki iki nokta simetri eksenini verir; bunu görmeyen üç denklemle uzun yoldan gider ve işlem hatası riskini artırır.

> **Teğet bilgisini kaçırmak:** "x eksenine teğet" demek tepe noktasının ordinatının $0$ olması demektir: $f(x) = a(x - r)^2$.

## Kendini dene

### Soru 1
Tepe noktası $T(-1, 2)$ olan bir parabol $(1, 10)$ noktasından geçmektedir.

Bu parabolün belirttiği $f$ fonksiyonu için $f(2)$ kaçtır?

A) $4$
B) $8$
C) $14$
D) $18$
E) $20$

**Cevap:** E
**Çözüm:** $f(x) = a(x + 1)^2 + 2$; $f(1) = 4a + 2 = 10$, $a = 2$. $f(2) = 2 \cdot 9 + 2 = 20$. $18$, sondaki $+2$'yi eklemeyi unutmaktır; $8$, kareyi unutup $2 \cdot 3 + 2$ hesaplamaktır.

### Soru 2
Bir parabol x eksenini $2$ ve $4$ noktalarında kesmektedir ve fonksiyonun en büyük değeri $2$'dir.

Bu parabol y eksenini hangi ordinatlı noktada keser?

A) $-32$
B) $-16$
C) $-8$
D) $8$
E) $16$

**Cevap:** B
**Çözüm:** $f(x) = a(x - 2)(x - 4)$. Tepe köklerin ortasında, $r = 3$; en büyük değer $f(3) = a \cdot 1 \cdot (-1) = -a = 2$, yani $a = -2$. $f(0) = -2 \cdot (-2) \cdot (-4) = -16$. $16$, $a$'nın işaretini kaçırıp $a = 2$ almaktır; $8$, $a$'yı hiç bulmadan $(x - 2)(x - 4)$'te $x = 0$ yazmaktır.

### Soru 3
$f(x) = ax^2 + bx + c$ parabolü $(0, 1)$, $(1, 2)$ ve $(2, 7)$ noktalarından geçmektedir.

Buna göre $f(-1)$ kaçtır?

A) $0$
B) $2$
C) $4$
D) $6$
E) $8$

**Cevap:** C
**Çözüm:** $f(0) = 1$ ise $c = 1$. $a + b + 1 = 2$ ve $4a + 2b + 1 = 7$: $a + b = 1$, $2a + b = 3$, buradan $a = 2$, $b = -1$. $f(x) = 2x^2 - x + 1$, $f(-1) = 2 + 1 + 1 = 4$. $2$, $f(-1)$ hesaplanırken $-b$ teriminin işaretini kaçırmaktır.

## Özet kartı

- Tepe $T(r, k)$ ve bir nokta: $f(x) = a(x - r)^2 + k$, noktayı yaz, $a$'yı bul.
- Kökler $x_1$, $x_2$ ve bir nokta: $f(x) = a(x - x_1)(x - x_2)$, noktayı yaz, $a$'yı bul.
- x eksenine $r$'de teğet: $f(x) = a(x - r)^2$.
- Üç nokta: $ax^2 + bx + c$'de üç denklem; $x = 0$ noktası doğrudan $c$'yi verir.
- $f(m) = f(n)$ ise simetri ekseni $x = \frac{m + n}{2}$.
- Bulduğun denklemi verilen bütün noktalarla kontrol et.

## Sonraki adım

Alıştırmaya geç (aşağıdaki düğme). Sonraki ders **Bir Parabol ile Bir Doğrunun Birbirlerine Göre Durumları**: parabolün denklemini artık yazabiliyorsun; şimdi onu bir doğrunun denklemiyle eşitleyip kesişip kesişmediklerine bakacaksın.
