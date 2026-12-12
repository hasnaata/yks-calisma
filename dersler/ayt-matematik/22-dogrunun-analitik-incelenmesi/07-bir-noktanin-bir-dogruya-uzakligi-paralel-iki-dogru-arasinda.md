---
baslik: Bir Noktanın Bir Doğruya Uzaklığı, Paralel İki Doğru Arasındaki Uzaklık
ders: ayt-matematik
sure: 20 dk
kaynak: MEBİ Konu Özeti 6a2d3b5468
guncelleme: 2026-12-12
---
# Bir Noktanın Bir Doğruya Uzaklığı, Paralel İki Doğru Arasındaki Uzaklık

<div class="giris" dir="rtl" lang="ar">

**الدرس ده عن إيه؟** إزاي تحسب المسافة بين نقطة وخط مستقيم، والمسافة بين خطين متوازيين (paralel)، بقانون واحد بسيط.

- هتعرف إن بُعد النقطة عن الخط (uzaklık) هو طول العمود (dikme) النازل منها على الخط، لأنه أقصر طريق.
- هتحسب البُعد ده بالقانون من غير ما تدوّر على رجل العمود.
- هتحسب المسافة بين خطين متوازيين، وهتتعلم إن لازم تخلّي معاملات x و y (katsayılar) زي بعض الأول.

**ليه مهم؟** القانون ده بيدخل في أسئلة مساحة المثلث والمربع، وفي أسئلة «قيمة k كام لو البُعد كذا؟» في AYT.

هو قانون واحد بس، وكل اللي محتاجه إنك تكتب المعادلة صح وما تنساش القيمة المطلقة (mutlak değer).

</div>

**Bu dersin sonunda:** bir noktanın bir doğruya ve paralel iki doğrunun birbirine uzaklığını formülle hesaplayabilecek, bu uzaklığı üçgen ve dörtgen alanı sorularında yükseklik olarak kullanabileceksin.

> **AYT'de yeri:** Doğrudan gelen kalıplar: "$A$ noktasının $d$ doğrusuna uzaklığı kaç birimdir?", "paralel iki doğru arasındaki uzaklık kaçtır?", "uzaklık 3 birim olduğuna göre $k$'nin alabileceği değerler toplamı kaçtır?". Ayrıca köşeleri verilen üçgenin alanı, bir kenarı paralel doğrular üzerinde olan karenin alanı gibi sorularda yükseklik bu formülle bulunur.

## Önce hatırla

<details><summary>Doğruların durumu: $y = 2x + 3$ doğrusuna dik olan ve orijinden geçen doğrunun denklemi nedir?</summary>
Dik doğrunun eğimi $-\frac{1}{2}$ olur ($2 \cdot \left(-\frac{1}{2}\right) = -1$). Orijinden geçtiği için denklem $y = -\frac{1}{2}x$, yani $x + 2y = 0$.
</details>

<details><summary>Doğruların durumu: $3x - y + 1 = 0$ ile $6x - 2y + 5 = 0$ doğruları birbirine göre nasıldır?</summary>
$\frac{3}{6} = \frac{-1}{-2} = \frac{1}{2}$, ama $\frac{1}{5} \ne \frac{1}{2}$. Eğimler eşit, $c$ oranı farklı: doğrular paraleldir.
</details>

## Uzaklık = dikmenin uzunluğu

**Örnek.** $A(5, 6)$ noktasının $d\colon 3x + 4y - 14 = 0$ doğrusuna uzaklığını, önce uzun yoldan bulalım.

1. $d$'nin eğimi $-\frac{3}{4}$. $A$'dan $d$'ye inilen dikmenin eğimi $\frac{4}{3}$: $y - 6 = \frac{4}{3}(x - 5)$, yani $4x - 3y - 2 = 0$.
2. Dikmenin ayağı $H$, iki doğrunun kesim noktasıdır. $3x + 4y = 14$ ve $4x - 3y = 2$ birlikte çözülürse $x = 2$, $y = 2$: $H(2, 2)$.
3. $|AH| = \sqrt{(5 - 2)^2 + (6 - 2)^2} = \sqrt{9 + 16} = 5$.

$d$ üzerindeki başka bir nokta, örneğin $B(6, -1)$, $A$'ya daha uzaktır: $|AB| = \sqrt{1 + 49} = \sqrt{50}$. Dik üçgende hipotenüs her zaman dik kenardan uzundur; bu yüzden **en kısa yol dikmedir**.

![Koordinat düzleminde mavi d: 3x + 4y − 14 = 0 doğrusu. A(5, 6) noktasından doğruya inen kırmızı dikme H(2, 2) noktasında dik açıyla doğruya değiyor, üzerinde h = 5 yazıyor. A'dan doğru üzerindeki B noktasına kesikli gri bir çizgi daha uzun.](gorsel/ayt-matematik/22-07-dikme.svg "Noktanın doğruya uzaklığı kırmızı dikmedir. Doğrudaki başka bir noktaya giden kesikli çizgi her zaman daha uzundur.")

**Kural.** Bir noktanın bir doğruya uzaklığı, noktadan doğruya inilen **dikmenin uzunluğudur**. $A(x_1, y_1)$ noktasının $d\colon ax + by + c = 0$ doğrusuna uzaklığı:

$$h = \frac{|ax_1 + by_1 + c|}{\sqrt{a^2 + b^2}}$$

Örnekle kontrol: $h = \frac{|3 \cdot 5 + 4 \cdot 6 - 14|}{\sqrt{9 + 16}} = \frac{|25|}{5} = 5$. Uzun yolla aynı sonuç, üç adım yerine tek satır.

- **Pay:** Noktanın koordinatlarını doğru denkleminin sol tarafına yaz, **mutlak değer** al. Uzaklık negatif olamaz.
- **Payda:** Yalnızca $x$ ve $y$'nin katsayıları kullanılır; $c$ paydaya girmez.
- Nokta doğrunun üzerindeyse pay $0$ olur, uzaklık $0$'dır.

## Formülü kullanırken

**Örnek 1 (önce düzenle).** $A(-2, 3)$ noktasının $y = 2x + 1$ doğrusuna uzaklığı:

Formül $ax + by + c = 0$ biçimini ister: $2x - y + 1 = 0$. Şimdi yerine yaz:

$$h = \frac{|2 \cdot (-2) - 3 + 1|}{\sqrt{4 + 1}} = \frac{|-6|}{\sqrt{5}} = \frac{6}{\sqrt{5}} = \frac{6\sqrt{5}}{5}$$

**Örnek 2 (iki cevap).** $A(k, 1)$ noktasının $4x - 3y + 2 = 0$ doğrusuna uzaklığı $3$ birim ise $k$ kaçtır?

$$\frac{|4k - 3 + 2|}{5} = 3 \quad\Rightarrow\quad |4k - 1| = 15$$

Mutlak değerin iki durumu var: $4k - 1 = 15$ ise $k = 4$; $4k - 1 = -15$ ise $k = -\frac{7}{2}$. Doğrunun iki yanında da 3 birim uzakta nokta vardır; iki değer de doğrudur.

**Özel durumlar.**

| Durum | Uzaklık |
|---|---|
| Orijinin $ax + by + c = 0$ doğrusuna | $\frac{|c|}{\sqrt{a^2 + b^2}}$ |
| $A(x_1, y_1)$ noktasının $x = k$ doğrusuna | $|x_1 - k|$ |
| $A(x_1, y_1)$ noktasının $y = k$ doğrusuna | $|y_1 - k|$ |

Dikey ve yatay doğrularda formüle gerek yok: $A(4, -3)$ noktasının $y = 1$ doğrusuna uzaklığı $|-3 - 1| = 4$'tür.

## Paralel iki doğru arasındaki uzaklık

**Örnek.** $d_1\colon 3x - 4y + 2 = 0$ ve $d_2\colon 3x - 4y - 13 = 0$ doğruları paraleldir ($a$ ve $b$ aynı, $c$ farklı). Aralarındaki uzaklık, birinden diğerine inilen dikmenin uzunluğudur; dikmeyi nereden inersen in, uzunluk aynıdır.

$d_2$ üzerinden bir nokta seç: $x = 3$ için $9 - 4y - 13 = 0$, $y = -1$, yani $P(3, -1)$. $P$'nin $d_1$'e uzaklığı:

$$h = \frac{|3 \cdot 3 - 4 \cdot (-1) + 2|}{5} = \frac{15}{5} = 3$$

Aynı sonucu doğrudan $c$ değerlerinden de bulursun: $\frac{|2 - (-13)|}{\sqrt{9 + 16}} = \frac{15}{5} = 3$.

![Koordinat düzleminde birbirine paralel mavi d1: 3x − 4y + 2 = 0 ve yeşil d2: 3x − 4y − 13 = 0 doğruları. d2 üzerindeki P(3, −1) noktasından d1'e inen kırmızı dikme, üzerinde h = 3 yazıyor, d1'e dik açıyla değiyor.](gorsel/ayt-matematik/22-07-paralel.svg "Paralel doğrular arasındaki dikme her yerde aynı uzunluktadır. Bir doğrudan nokta seçip öbürüne uzaklığını da hesaplayabilirsin.")

**Kural.** $d_1\colon ax + by + c_1 = 0$ ve $d_2\colon ax + by + c_2 = 0$ paralel doğruları arasındaki uzaklık:

$$h = \frac{|c_1 - c_2|}{\sqrt{a^2 + b^2}}$$

Formül yalnızca **$a$ ve $b$ katsayıları iki denklemde aynıyken** kullanılır.

**Örnek (önce eşitle).** $d_1\colon x + 2y - 3 = 0$ ve $d_2\colon 2x + 4y + 9 = 0$ arasındaki uzaklık:

$d_1$'i $2$ ile genişlet: $2x + 4y - 6 = 0$. Şimdi katsayılar aynı:

$$h = \frac{|-6 - 9|}{\sqrt{4 + 16}} = \frac{15}{\sqrt{20}} = \frac{15}{2\sqrt{5}} = \frac{3\sqrt{5}}{2}$$

![Karar şeması: Hangi uzaklık? Nokta ile doğruysa noktayı genel denkleme yaz, mutlak değer bölü kök a kare artı b kare. Paralel iki doğruysa önce a ve b katsayılarını eşitle, sonra c1 eksi c2'nin mutlak değeri bölü kök a kare artı b kare.](gorsel/ayt-matematik/22-07-yol.svg "Paralel doğrularda kırmızı adımı atlama: katsayılar aynı olmadan c'leri çıkaramazsın.")

## Alan sorularında uzaklık

**Örnek.** $ABC$ üçgeninde $A(4, 5)$ ve $BC$ kenarı $3x + 4y - 7 = 0$ doğrusu üzerindedir. $|BC| = 6$ birim ise üçgenin alanı kaçtır?

$BC$ kenarına ait yükseklik, $A$'nın bu doğruya uzaklığıdır:

$$h = \frac{|12 + 20 - 7|}{5} = \frac{25}{5} = 5, \qquad \text{Alan} = \frac{6 \cdot 5}{2} = 15$$

Kenarları paralel iki doğru üzerinde olan kare ya da dikdörtgende de aynı fikir geçerlidir: iki doğru arasındaki uzaklık, şeklin bir kenar uzunluğu (ya da yüksekliği) olur.

## ÖSYM tuzakları

> **Katsayıları eşitlemeden $c$'leri çıkarmak:** $x + 2y - 3 = 0$ ile $2x + 4y + 9 = 0$ arasında $\frac{|-3 - 9|}{\sqrt{5}}$ yazmak yanlıştır. Önce iki denklemde $a$ ve $b$ aynı olmalı.

> **Mutlak değeri unutmak:** Pay negatif çıkabilir; uzaklık negatif olmaz. $|{-6}| = 6$ al.

> **Uzaklık verilince tek cevap yazmak:** $|4k - 1| = 15$ iki denklem verir. "Alabileceği değerler toplamı" sorulduysa iki kökü de bul.

> **Denklemi düzenlemeden yerine yazmak:** $y = 2x + 1$ doğrusunda formül $2x - y + 1 = 0$ ile kullanılır; $2x + 1$'e noktayı yazıp $y$'yi unutursan yanlış bulursun.

> **Paydaya $c$'yi katmak ya da kök almayı unutmak:** Payda $\sqrt{a^2 + b^2}$'dir. $3x + 4y - 14 = 0$ için $5$; $\sqrt{9 + 16 + 196}$ ya da $3 + 4 = 7$ değil.

## Kendini dene

### Soru 1
$A(3, 1)$ noktasının $y = 2x + 5$ doğrusuna uzaklığı kaç birimdir?

A) $\sqrt{5}$
B) $2\sqrt{5}$
C) $3\sqrt{5}$
D) $4\sqrt{5}$
E) $10$

**Cevap:** B
**Çözüm:** Önce düzenle: $2x - y + 5 = 0$. $h = \frac{|2 \cdot 3 - 1 + 5|}{\sqrt{4 + 1}} = \frac{10}{\sqrt{5}} = 2\sqrt{5}$. Paydaya bölmeyi unutan $10$ bulur.

### Soru 2
$3x + 4y - 2 = 0$ doğrusuna paralel olan ve bu doğruya $2$ birim uzaklıkta bulunan doğrulardan biri aşağıdakilerden hangisidir?

A) $3x + 4y - 8 = 0$
B) $3x + 4y + 12 = 0$
C) $3x + 4y + 8 = 0$
D) $4x - 3y + 8 = 0$
E) $3x + 4y + 10 = 0$

**Cevap:** C
**Çözüm:** Paralel doğru $3x + 4y + c = 0$ biçimindedir. $\frac{|c - (-2)|}{5} = 2$ ise $|c + 2| = 10$: $c = 8$ ya da $c = -12$. Seçeneklerde $3x + 4y + 8 = 0$ var. B'de işaret ters alınmıştır ($c = 12$ uzaklığı $\frac{14}{5}$ yapar); D paralel değil, diktir.

### Soru 3
Orijinin $y = -x + k$ doğrusuna uzaklığı $2\sqrt{2}$ birimdir. $k > 0$ olduğuna göre $k$ kaçtır?

A) $1$
B) $2$
C) $2\sqrt{2}$
D) $4$
E) $8$

**Cevap:** D
**Çözüm:** Doğru $x + y - k = 0$. Orijinin uzaklığı $\frac{|-k|}{\sqrt{2}} = 2\sqrt{2}$ ise $|k| = 4$; $k > 0$ olduğundan $k = 4$. Paydayı unutan $2\sqrt{2}$, uzaklığı $\sqrt{2}$ ile çarpacağına ona bölen $2$ bulur.

## Özet kartı

- Noktanın doğruya uzaklığı = dikmenin uzunluğu, en kısa yol.
- $A(x_1, y_1)$'in $ax + by + c = 0$'a uzaklığı: $\frac{|ax_1 + by_1 + c|}{\sqrt{a^2 + b^2}}$.
- Orijinin uzaklığı $\frac{|c|}{\sqrt{a^2 + b^2}}$; $x = k$'ya $|x_1 - k|$, $y = k$'ya $|y_1 - k|$.
- Paralel doğrular: önce $a$, $b$ eşitle, sonra $\frac{|c_1 - c_2|}{\sqrt{a^2 + b^2}}$.
- Uzaklık verilen parametre sorularında mutlak değer iki cevap verir.
- Üçgen alanında yükseklik = köşenin karşı kenar doğrusuna uzaklığı.

## Sonraki adım

Alıştırmaya geç (aşağıdaki düğme). Sonraki ders **Bir Doğru Parçasını Belirli Bir Oranda İçten ve Dıştan Bölen Noktanın Koordinatları**: orta nokta formülünü genelleştirip bir doğru parçasını istediğin oranda bölen noktayı bulacaksın.
