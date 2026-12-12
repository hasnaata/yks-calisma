---
baslik: İkinci Dereceden İki Bilinmeyenli Denklem Sistemleri
ders: ayt-matematik
sure: 25 dk
kaynak: MEBİ Konu Özeti cbb59f226c
guncelleme: 2026-12-12
---
# İkinci Dereceden İki Bilinmeyenli Denklem Sistemleri

<div class="giris" dir="rtl" lang="ar">

**الدرس ده عن إيه؟** عن نظام معادلتين (denklem sistemi) فيهم مجهولين x و y، وواحدة منهم على الأقل من الدرجة التانية (ikinci dereceden)، يعني فيها مربع x أو مربع y أو حاصل ضربهم.

- هتعرف إن الحل هو الأزواج (ikililer) اللي بتحقق المعادلتين مع بعض، وإن دي نقط تقاطع الرسمتين (kesim noktaları).
- هتتعلم طريقة التعويض (yerine koyma) وطريقة الحذف (yok etme)، وحيلة المجموع والضرب (toplam ve çarpım).
- هتعرف من المميز (diskriminant) عدد الحلول: اتنين، واحد، ولا مفيش خالص.

**ليه مهم؟** الدرس ده بيربط الجبر بالرسم: سؤال «كام عنصر في مجموعة الحل؟» هو نفسه «الرسمتين بيتقاطعوا في كام نقطة؟». ومسائل المستطيل في AYT بتتحل بيه.

خطوة خطوة، وكل طريقة قبلها مثال محلول.

</div>

**Bu dersin sonunda:** en az bir denklemi ikinci dereceden olan iki bilinmeyenli bir sistemi yerine koyma ya da yok etme yöntemiyle çözebilecek, çözüm sayısını iki grafiğin kesim noktalarıyla ve diskriminantla yorumlayabileceksin.

> **AYT'de yeri:** "Sistemin çözüm kümesi kaç elemanlıdır?", "$x + y = 7$ ve $xy = 10$ ise $x^2 + y^2$ kaçtır?", "Doğru ile parabolün tek noktada kesişmesi için $k$ kaçtır?" kalıpları ve çevresi, köşegeni ya da alanı verilen dikdörtgen gibi problemler gelir. Bu dersteki yöntemler eşitsizlik ve analitik geometri sorularında da kullanılır.

## Önce hatırla

<details><summary>Fonksiyon dönüşümlerinden: $y = x^2$ parabolü 2 birim sağa ve 1 birim yukarı ötelenirse yeni parabolün denklemi ve tepe noktası nedir?</summary>
Sağa öteleme parantezin içinden: $y = (x - 2)^2 + 1$. Tepe $(0, 0)$ noktasından $(2, 1)$ noktasına gider. Bu derste parabolleri doğrularla ve çemberlerle kesiştireceksin.
</details>

<details><summary>Tek fonksiyonlardan: $f$ tek fonksiyon ve $f(3) = -4$ ise $f(-3)$ kaçtır?</summary>
Tek fonksiyonda $f(-x) = -f(x)$: $f(-3) = -(-4) = 4$. Grafik orijine göre simetrik olduğu için $(3, -4)$ noktasının karşılığı $(-3, 4)$'tür.
</details>

## İkinci dereceden iki bilinmeyenli denklem

TYT'de $2x + y = 7$ gibi **birinci dereceden** denklemlerle sistem çözdün; grafikleri doğruydu. Şimdi denklemlerde $x^2$, $y^2$ ya da $xy$ terimi de bulunabilir.

**Tanım.** $a, b, c, d, e, f$ gerçek sayılar ve $a, b, c$ sayılarından **en az biri sıfırdan farklı** olmak üzere

$$ax^2 + by^2 + cxy + dx + ey + f = 0$$

biçimindeki denkleme **ikinci dereceden iki bilinmeyenli denklem** denir. Örnekler: $x^2 + y = 9$ (yalnız $a \ne 0$), $x^2 + y^2 = 25$, $xy = 6$.

- İki bilinmeyen içeren ve **en az biri ikinci dereceden** olan birden fazla denklemin oluşturduğu sisteme **ikinci dereceden iki bilinmeyenli denklem sistemi** denir.
- Sistemdeki **bütün** denklemleri sağlayan $(x, y)$ gerçek sayı ikilileri, sistemin **çözüm kümesini** oluşturur.
- Her denklemin grafiği düzlemde bir eğridir. Bir ikili iki denklemi birden sağlıyorsa iki eğrinin de üzerindedir: **çözümler, grafiklerin kesim noktalarıdır.**

## Yerine koyma yöntemi

**Örnek.** Sistemi çöz:

$$\begin{cases} y = x^2 - 3 \\ y = x - 1 \end{cases}$$

İkinci denklemde $y$ zaten yalnız. Birinci denklemde $y$ yerine $x - 1$ yaz:

$$x - 1 = x^2 - 3 \quad\Rightarrow\quad x^2 - x - 2 = 0 \quad\Rightarrow\quad (x - 2)(x + 1) = 0$$

$x = 2$ ise $y = 2 - 1 = 1$; $x = -1$ ise $y = -1 - 1 = -2$. Çözüm kümesi $\{(-1, -2),\ (2, 1)\}$.

Kontrol: $(2, 1)$ için $2^2 - 3 = 1$; $(-1, -2)$ için $(-1)^2 - 3 = -2$. İkisi de iki denklemi sağlıyor.

![Koordinat düzleminde mavi y = x² − 3 parabolü ve kırmızı y = x − 1 doğrusu. İkisi (−1, −2) ve (2, 1) noktalarında kesişiyor; bu noktalar yeşil.](gorsel/ayt-matematik/04-01-kesisim.svg "Yeşil noktalar sistemin iki çözümüdür: ikisi de hem parabolün hem doğrunun üzerinde.")

**Kural.** Denklemlerden birinde bir bilinmeyeni yalnız bırak, öbür denklemde yerine yaz. Tek bilinmeyenli ikinci dereceden denklemi çöz, sonra her kökü **geri yazarak** öbür bilinmeyeni bul.

### Çember ile doğru

**Örnek.** $\begin{cases} x^2 + y^2 = 25 \\ x + y = 7 \end{cases}$

$x^2 + y^2 = 25$, orijine uzaklığı $5$ olan noktaları anlatır (Pisagor: $\sqrt{x^2 + y^2} = 5$). Grafiği merkezi orijin, yarıçapı $5$ olan **çemberdir**.

$y = 7 - x$ yaz: $x^2 + (7 - x)^2 = 25 \Rightarrow 2x^2 - 14x + 24 = 0 \Rightarrow x^2 - 7x + 12 = 0$, yani $x = 3$ ya da $x = 4$.

$x = 3$ ise $y = 4$; $x = 4$ ise $y = 3$. Çözüm kümesi $\{(3, 4),\ (4, 3)\}$.

![Koordinat düzleminde merkezi orijin, yarıçapı 5 olan mavi çember ve kırmızı x + y = 7 doğrusu. Doğru çemberi (3, 4) ve (4, 3) noktalarında kesiyor. Orijinden çembere sarı kesikli yarıçap, üzerinde 5 yazıyor.](gorsel/ayt-matematik/04-01-cember.svg "Doğru çemberin içinden geçtiği için iki kesim noktası var. Yeşil noktaların ikisi de orijine 5 birim uzaklıkta.")

## Çözüm sayısı: diskriminant

Yerine koyunca $ax^2 + bx + c = 0$ biçiminde bir denklem çıkarsa ve her $x$'e tek bir $y$ karşılık geliyorsa (bir doğru ya da $y = \ldots$ biçiminde bir parabol ile), çözüm sayısını $\Delta = b^2 - 4ac$ söyler.

**Örnek.** $y = x^2 + 1$ ile $y = 2x + k$ kaç noktada kesişir?

$x^2 + 1 = 2x + k \Rightarrow x^2 - 2x + 1 - k = 0$, $\Delta = 4 - 4(1 - k) = 4k$.

![Üç küçük koordinat düzleminde aynı y = x² + 1 parabolü ve y = 2x + k doğrusu. k = 1 iken doğru parabolü iki noktada kesiyor (Δ > 0). k = 0 iken doğru parabole (1, 2) noktasında teğet (Δ = 0). k = −2 iken doğru parabolün altından geçiyor, kesişim yok (Δ < 0).](gorsel/ayt-matematik/04-01-durumlar.svg "Doğru aşağı kaydıkça iki kesim noktası birbirine yaklaşır, teğet olunca birleşir, sonra kaybolur.")

| $\Delta$ | Örnekte | Grafikte | Çözüm kümesi |
|---|---|---|---|
| $\Delta > 0$ | $k > 0$ | Doğru parabolü kesiyor | 2 elemanlı |
| $\Delta = 0$ | $k = 0$ | Doğru parabole teğet | 1 elemanlı |
| $\Delta < 0$ | $k < 0$ | Ortak nokta yok | Boş küme |

Bu, parabol ile doğrunun birbirine göre durumları dersinde gördüğün kuralın sistem diliyle söylenişidir.

## Yok etme yöntemi

**Örnek.** $\begin{cases} x^2 + y^2 = 13 \\ x^2 - y^2 = 5 \end{cases}$

Hiçbir bilinmeyen kolayca yalnız kalmıyor, ama $y^2$ terimleri zıt işaretli. Denklemleri **taraf tarafa topla**: $2x^2 = 18$, $x^2 = 9$, $x = \pm 3$.

$x^2 = 9$'u birinci denklemde yerine yaz: $y^2 = 4$, $y = \pm 2$.

Denklemlerde yalnızca $x^2$ ve $y^2$ olduğundan işaretler birbirinden bağımsızdır; dört ikilinin hepsi sağlar:

$$\{(3, 2),\ (3, -2),\ (-3, 2),\ (-3, -2)\}$$

Çözüm kümesi **4 elemanlıdır**.

> **Tuzak:** $x = \pm 3$ ve $y = \pm 2$ bulunca "çözüm 2 tane" demek. Her $x$ değeri her $y$ değeriyle eşleşir; ikili sayısı $2 \cdot 2 = 4$'tür. Ama sistemde $xy$ ya da $x + y$ varsa işaretler bağımsız değildir; her ikiliyi denklemde dene.

## Toplam ve çarpım; çarpanlara ayırma

**Örnek 1.** $\begin{cases} x + y = 5 \\ xy = 6 \end{cases}$

Toplamı $5$, çarpımı $6$ olan iki sayı, $t^2 - 5t + 6 = 0$ denkleminin kökleridir (kök–katsayı bağıntısı): $t = 2$ ve $t = 3$. Çözüm kümesi $\{(2, 3),\ (3, 2)\}$.

Çoğu soruda $x$ ve $y$'yi bulmak gerekmez; şu özdeşlik yeter:

$$x^2 + y^2 = (x + y)^2 - 2xy$$

Örneğin $x + y = 5$ ve $xy = 6$ ise $x^2 + y^2 = 25 - 12 = 13$. Kontrol: $2^2 + 3^2 = 13$.

**Örnek 2 (çarpanlara ayrılan denklem).** $\begin{cases} x^2 - xy - 2y^2 = 0 \\ x + 2y = 8 \end{cases}$

Birinci denklem $(x - 2y)(x + y) = 0$ biçiminde ayrılır. İki durum var:

- $x = 2y$ ise $4y = 8$, $y = 2$: $(4, 2)$.
- $x = -y$ ise $y = 8$, $x = -8$: $(-8, 8)$.

Çözüm kümesi $\{(-8, 8),\ (4, 2)\}$.

![Yöntem seçme şeması: Denklem sisteminde bir bilinmeyen yalnız kalıyor mu? Evetse yerine koyma. Hayırsa x² ya da y² yok edilebilir mi? Evetse yok etme, taraf tarafa topla; hayırsa x + y, xy kullan ya da çarpanlara ayır. Her yol bulunanı geri yazıp ikilileri kontrol etmekle biter.](gorsel/ayt-matematik/04-01-yontem.svg "Önce sistemin biçimine bak, sonra yöntemi seç. Son adım hep aynıdır: ikilileri kontrol et.")

### Problemde sistem kurmak

**Örnek.** Bir dikdörtgenin alanı $48$ cm², köşegeni $10$ cm'dir. Çevresi kaç cm'dir?

Kenarlar $x$ ve $y$: $xy = 48$; Pisagor'dan $x^2 + y^2 = 100$.

$$(x + y)^2 = x^2 + y^2 + 2xy = 100 + 96 = 196 \quad\Rightarrow\quad x + y = 14$$

Uzunluklar pozitif olduğu için $x + y = -14$ alınmaz. Çevre $2(x + y) = 28$ cm. (Kenarlar $6$ ve $8$: $6 \cdot 8 = 48$, $36 + 64 = 100$.)

## Grafikle çözüm

Bazı sistemlerde cebirsel çözüm uzun sürer; grafik, çözüm **sayısını** hemen gösterir.

**Örnek.** $\begin{cases} x^2 + y^2 - xy - 16 = 0 \\ x^2 + y = 9 \end{cases}$ sistemini grafik yardımıyla yorumla.

İkinci denklem $y = 9 - x^2$, kolları aşağı, tepesi $(0, 9)$ olan bir paraboldür. Birinci denklemin grafiği, orijin çevresinde eğik duran kapalı bir eğridir (bir bilgisayar programıyla çizilebilir).

![Koordinat düzleminde mavi x² + y = 9 parabolü, tepesi (0, 9). Yeşil x² + y² − xy − 16 = 0 eğrisi orijin çevresinde eğik bir oval. İki eğri dört kırmızı noktada kesişiyor: biri yaklaşık (−3,6; −4,3), biri (−2,7; 1,9), biri (2,1; 4,6), biri (3,2; −1,3) civarında.](gorsel/ayt-matematik/04-01-kaynak.svg "Kırmızı noktaları say: dört kesim noktası, dört çözüm demektir.")

İki grafik **dört farklı noktada** kesiştiği için çözüm kümesi **4 elemanlıdır**. Kesim noktalarının koordinatları tam sayı değildir; soru yalnızca kaç çözüm olduğunu sorduğunda grafik yeter.

## ÖSYM tuzakları

> **Eşleştirmeyi yanlış yapmak:** $x + y = 5$, $xy = 6$ sisteminde $x \in \{2, 3\}$, $y \in \{2, 3\}$ deyip $(2, 2)$ ya da $(3, 3)$ yazmak. Her $x$, kendi $y$'siyle eşleşir: $(2, 3)$ ve $(3, 2)$.

> **Bağımsız işaretleri saymamak:** Yalnızca $x^2$ ve $y^2$ içeren sistemde $x = \pm 3$, $y = \pm 2$ ise çözüm 4 tanedir.

> **Geri yazmayı unutmak:** Yerine koymada bulunan $x$ değerleri cevap değildir; her biri için $y$ de bulunur ve ikili yazılır.

> **$x^2 + y^2$'yi $(x + y)^2$ sanmak:** $(x + y)^2 = x^2 + 2xy + y^2$; aradaki $2xy$ unutulursa alan ya da çarpım yanlış çıkar.

> **Negatif kareyi çözüm saymak:** Yok etmede $x^2 = -4$ gibi negatif bir değer çıkarsa o dal gerçek çözüm vermez; çözüm kümesine eklenmez.

## Kendini dene

### Soru 1
$$\begin{cases} y = x^2 - 2x \\ y = x + 4 \end{cases}$$

sisteminin çözüm kümesindeki ikililerin ordinatları toplamı kaçtır?

A) $3$
B) $5$
C) $8$
D) $11$
E) $12$

**Cevap:** D
**Çözüm:** $x^2 - 2x = x + 4 \Rightarrow x^2 - 3x - 4 = 0 \Rightarrow x = 4$ ya da $x = -1$. Ordinatlar $y = 8$ ve $y = 3$, toplam $11$. $3$, apsislerin toplamıdır; $8$ ise yalnızca bir ikilinin ordinatıdır.

### Soru 2
$$\begin{cases} x^2 - y^2 = 7 \\ xy = 12 \end{cases}$$

sisteminin çözüm kümesi kaç elemanlıdır?

A) $0$
B) $1$
C) $2$
D) $3$
E) $4$

**Cevap:** C
**Çözüm:** $y = \frac{12}{x}$ yazınca $x^2 - \frac{144}{x^2} = 7$, yani $x^4 - 7x^2 - 144 = 0$ ve $(x^2 - 16)(x^2 + 9) = 0$. $x^2 = -9$ gerçek çözüm vermez; $x = \pm 4$. $xy = 12$ olduğu için $x$ ile $y$ aynı işaretlidir: $(4, 3)$ ve $(-4, -3)$. 4 diyen, işaretleri bağımsız sanmıştır.

### Soru 3
$x - y = 2$ ve $x \cdot y = 15$ olduğuna göre $x^2 + y^2$ kaçtır?

A) $19$
B) $26$
C) $34$
D) $49$
E) $64$

**Cevap:** C
**Çözüm:** $(x - y)^2 = x^2 - 2xy + y^2$ olduğundan $x^2 + y^2 = (x - y)^2 + 2xy = 4 + 30 = 34$. Kontrol: $x = 5$, $y = 3$ için $25 + 9 = 34$. $26$, $2xy$ ile $(x - y)^2$'nin farkıdır ($30 - 4$): toplamak yerine çıkaran bunu bulur. $64$, $(x + y)^2$ değeridir.

## Özet kartı

- İkinci dereceden iki bilinmeyenli sistem: en az bir denklemde $x^2$, $y^2$ ya da $xy$ var.
- Çözüm kümesi, bütün denklemleri sağlayan $(x, y)$ ikilileri; grafikte kesim noktaları.
- Yerine koyma: bir bilinmeyeni yalnız bırak, öbür denklemde yerine yaz, kökleri geri yaz.
- Yok etme: $x^2$ ya da $y^2$ terimlerini taraf tarafa toplayarak yok et; işaretler bağımsızsa $\pm$ ikilileri say.
- $x + y$ ve $xy$ verilirse $t^2 - (x + y)t + xy = 0$; $x^2 + y^2 = (x + y)^2 - 2xy$.
- Doğru ile parabolde $\Delta > 0$ iki, $\Delta = 0$ bir çözüm (teğet), $\Delta < 0$ çözüm yok.

## Sonraki adım

Alıştırmaya geç (aşağıdaki düğme). Sonraki ders **İkinci Dereceden Bir Bilinmeyenli Eşitsizliklerin Çözüm Kümesi**: bu derste "$\Delta < 0$ olmalı" gibi koşullarla karşılaştın; orada bu tür koşulları eşitsizlik olarak çözmeyi ve işaret tablosu kurmayı öğreneceksin.
