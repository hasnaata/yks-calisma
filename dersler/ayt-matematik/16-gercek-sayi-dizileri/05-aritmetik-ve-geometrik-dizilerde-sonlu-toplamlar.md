---
baslik: Aritmetik ve Geometrik Dizilerde Sonlu Toplamlar
ders: ayt-matematik
sure: 25 dk
kaynak: MEBİ Konu Özeti 6cb310c89e
guncelleme: 2026-12-12
---
# Aritmetik ve Geometrik Dizilerde Sonlu Toplamlar

<div class="giris" dir="rtl" lang="ar">

**الدرس ده عن إيه؟** عن إزاي تجمع أول n حد من متتالية (dizi) بسرعة، من غير ما تكتب الحدود كلها واحد واحد.

- هتتعلم رمز المجموع Σ (sigma)، وتعرف يعني إيه الدليل (indis) والحد الأدنى (alt sınır) والحد الأعلى (üst sınır).
- هتعرف قانون مجموع المتتالية الحسابية (aritmetik dizi) وقانون مجموع المتتالية الهندسية (geometrik dizi)، ومنين جم.
- هتعرف تطلع أي حد من المجموع نفسه، لأن أي حد هو الفرق بين مجموعين ورا بعض.

**ليه مهم؟** أسئلة المجموع ورمز Σ بتيجي في AYT كتير، وكمان مسائل الحياة اليومية في الدرس الجاي مبنية على القوانين دي.

خد القوانين بالراحة، كل قانون قبله مثال محلول يوضّح الفكرة.

</div>

**Bu dersin sonunda:** $\sum$ sembolüyle yazılmış bir toplamı açıp hesaplayabilecek, aritmetik ve geometrik dizilerin ilk $n$ teriminin toplamını formülle bulabilecek ve toplamı verilen bir dizinin terimlerini bulabileceksin.

> **AYT'de yeri:** "$\sum_{k=1}^{12}(2k - 5)$ toplamı kaçtır?", "İlk $n$ terim toplamı $S_n = 2n^2 - n$ olan dizinin genel terimi nedir?", "$3 + 7 + 11 + \dots$ toplamı kaç terimde 210 olur?", "Ortak çarpanı 3 olan geometrik dizide $S_4 = 120$ ise ilk terim kaçtır?" gibi doğrudan sorular gelir. Ayrıca bir sonraki dersteki gerçek hayat problemlerinin çoğu bu formüllerle biter.

## Önce hatırla

<details><summary>Geometrik diziden: İlk terimi 3, ortak çarpanı 2 olan geometrik dizinin 6. terimi kaçtır?</summary>
Genel terim $a_n = a_1 \cdot r^{n-1}$. $a_6 = 3 \cdot 2^5 = 3 \cdot 32 = 96$. Üs $n - 1 = 5$'tir; $2^6$ alan $192$ bulur.
</details>

<details><summary>Geometrik diziden: Pozitif terimli bir geometrik dizide $a_2 = 4$ ve $a_4 = 36$ ise $a_3$ kaçtır?</summary>
Ortadaki terim, eşit uzaklıktaki iki terimin geometrik ortalamasıdır: $a_3^2 = a_2 \cdot a_4 = 144$, terimler pozitif olduğu için $a_3 = 12$. Kontrol: ortak çarpan $3$; $4, 12, 36$.
</details>

## Toplam sembolü $\sum$

**Örnek.** $2 + 5 + 8 + 11 + 14$ toplamının terimleri $3k - 1$ kuralına uyar: $k = 1$ için $2$, $k = 2$ için $5$, …, $k = 5$ için $14$. Bu toplamı kısaca

$$\sum_{k=1}^{5} (3k - 1) = 2 + 5 + 8 + 11 + 14 = 40$$

diye yazarız. "$k = 1$'den $5$'e kadar $3k - 1$ sayılarının toplamı" diye okunur.

**Kural.** $\sum$ (sigma) sembolü çok terimli toplamları kısaca yazmaya yarar:

$$a_1 + a_2 + \dots + a_n = \sum_{k=1}^{n} a_k$$

| Parça | Adı | Örnekte |
|---|---|---|
| $k$ | indis (değişken) | $k$ |
| $\sum$ altındaki sayı | alt sınır | $1$ |
| $\sum$ üstündeki sayı | üst sınır | $5$ |
| $\sum$ sağındaki ifade | toplanan terim | $3k - 1$ |

İndis alt sınırdan üst sınıra kadar **birer birer** artar. Terim sayısı:

$$\text{terim sayısı} = \text{üst sınır} - \text{alt sınır} + 1$$

**Örnek 2.** $\sum_{k=3}^{6} k^2 = 3^2 + 4^2 + 5^2 + 6^2 = 9 + 16 + 25 + 36 = 86$. Burada $6 - 3 + 1 = 4$ terim var.

### Toplamın özellikleri

Bir toplam, terimleri yeniden gruplanarak parçalanabilir:

| Özellik | Neden? |
|---|---|
| $\sum_{k=1}^{n} c = n \cdot c$ | $c$ sayısı $n$ kez toplanır. |
| $\sum_{k=1}^{n} c \cdot a_k = c \cdot \sum_{k=1}^{n} a_k$ | Ortak çarpan dışarı alınır. |
| $\sum_{k=1}^{n} (a_k \pm b_k) = \sum_{k=1}^{n} a_k \pm \sum_{k=1}^{n} b_k$ | Toplamlar ayrı ayrı yapılabilir. |

**Örnek 3.** $\sum_{k=1}^{10} (2k + 3) = 2 \sum_{k=1}^{10} k + \sum_{k=1}^{10} 3 = 2 \cdot 55 + 10 \cdot 3 = 140$.

($1 + 2 + \dots + 10 = 55$ toplamını bir sonraki bölümde formülle bulacaksın.)

> **Tuzak:** $\sum_{k=1}^{10} 3$ toplamı $3$ değil, $30$'dur: indis $10$ değer alır ve her seferinde $3$ eklenir.

### İlk $n$ terim toplamı $S_n$ ve terimi geri bulmak

Bir dizinin ilk $n$ teriminin toplamı $S_n$ ile gösterilir: $S_n = a_1 + a_2 + \dots + a_n = \sum_{k=1}^{n} a_k$.

**Örnek.** Bir dizinin ilk $n$ terim toplamı $S_n = n^2 + 2n$ ise $a_6$ kaçtır?

$S_6 = a_1 + \dots + a_5 + a_6$ ve $S_5 = a_1 + \dots + a_5$. Farkları yalnızca $a_6$'dır:

$$a_6 = S_6 - S_5 = 48 - 35 = 13$$

**Kural.** $n \ge 2$ için $a_n = S_n - S_{n-1}$; ilk terim ise $a_1 = S_1$.

Örnekte genel terim: $a_n = (n^2 + 2n) - \big((n-1)^2 + 2(n-1)\big) = 2n + 1$. Kontrol: $a_6 = 13$ ve $a_1 = 3 = S_1$.

## Aritmetik dizide ilk $n$ terim toplamı

**Örnek (Gauss'un yolu).** $1 + 2 + 3 + \dots + 100$ toplamını bulalım. Toplamı bir de tersten yaz ve alt alta topla:

$$\begin{array}{rcl} S &=& 1 + 2 + \dots + 99 + 100 \\ S &=& 100 + 99 + \dots + 2 + 1 \\ \hline 2S &=& \underbrace{101 + 101 + \dots + 101}_{100 \text{ tane}} \end{array}$$

$2S = 100 \cdot 101$, yani $S = 5050$. Her çiftin toplamı aynıdır, çünkü bir satırda sayılar $1$'er artarken öbür satırda $1$'er azalır.

![Beş sütunlu kare ızgara. Mavi kareler soldan sağa 1, 2, 3, 4, 5 yüksekliğinde bir merdiven; yeşil kareler aynı merdivenin ters çevrilmiş hali, 5, 4, 3, 2, 1 yüksekliğinde, mavilerin üstüne oturuyor. Her sütunda toplam 6 kare var; sütunların altında 1+5, 2+4, 3+3, 4+2, 5+1 yazıyor. Altta: toplam 5 · 6 = 30, mavi kareler bunun yarısı, 15.](gorsel/ayt-matematik/16-05-gauss.svg "Aynı merdiveni ters çevirip üstüne koyunca dikdörtgen oluşur. 1 + 2 + 3 + 4 + 5 toplamı, 5 · 6 dikdörtgeninin yarısıdır.")

**Kural.** İlk terimi $a_1$, ortak farkı $d$ olan aritmetik dizinin ilk $n$ terim toplamı:

$$S_n = \frac{n}{2}\,(a_1 + a_n) = \frac{n}{2}\,\big(2a_1 + (n - 1)\,d\big)$$

Sözle: **terim sayısı çarpı ilk ve son terimin ortalaması**. İkinci biçim, $a_n = a_1 + (n-1)d$ yerine yazılarak elde edilir: toplamda $n$ tane $a_1$ ve $d + 2d + \dots + (n-1)d = \frac{(n-1)\,n}{2}\,d$ vardır.

**Örnek 2.** $7, 11, 15, \dots$ aritmetik dizisinin ilk 20 teriminin toplamı: $d = 4$, $a_{20} = 7 + 19 \cdot 4 = 83$.

$$S_{20} = \frac{20}{2}\,(7 + 83) = 10 \cdot 90 = 900$$

Kontrol (ikinci biçim): $10 \cdot (14 + 19 \cdot 4) = 10 \cdot 90 = 900$.

**Sık kullanılan toplamlar** (hepsi aritmetik dizi):

| Toplam | Sonuç |
|---|---|
| $1 + 2 + 3 + \dots + n$ | $\frac{n(n+1)}{2}$ |
| $2 + 4 + 6 + \dots + 2n$ | $n(n+1)$ |
| $1 + 3 + 5 + \dots + (2n - 1)$ | $n^2$ |

**Örnek 3 (terim sayısını bulmak).** $3 + 7 + 11 + \dots$ toplamı kaç terimde $210$ olur?

$a_1 = 3$, $d = 4$: $S_n = \frac{n}{2}\big(6 + 4(n-1)\big) = \frac{n}{2}(4n + 2) = n(2n + 1)$.

$n(2n + 1) = 210$ denkleminde $n = 10$ sağlar: $10 \cdot 21 = 210$. ($2n^2 + n - 210 = 0$ denkleminin öbür kökü negatiftir.)

## Geometrik dizide ilk $n$ terim toplamı

**Örnek.** $1 + 2 + 4 + 8 + 16$ toplamına bak. Ara toplamlar $1, 3, 7, 15, 31$: her biri bir sonraki terimden $1$ eksik.

![Beş yığılmış sütun. n = 1'de yalnızca 1; n = 2'de 1 ve 2; n = 5'te 1, 2, 4, 8, 16 üst üste. Sütun boyları S₁ = 1, S₂ = 3, S₃ = 7, S₄ = 15, S₅ = 31. Her sütunun hemen üstünde 2, 4, 8, 16, 32 yüksekliğinde kesikli çizgi var.](gorsel/ayt-matematik/16-05-ikiye-katlama.svg "Her sütun, kesikli çizgiye (bir sonraki terime) tam 1 birim kala durur: Sₙ = 2ⁿ − 1.")

Bunu her geometrik dizi için yapan bir yöntem var: toplamı $r$ ile çarp ve çıkar.

$$\begin{aligned} S_n &= a_1 + a_1 r + a_1 r^2 + \dots + a_1 r^{n-1} \\ r \cdot S_n &= a_1 r + a_1 r^2 + \dots + a_1 r^{n-1} + a_1 r^n \end{aligned}$$

Alttakini üsttekinden çıkarınca ortadaki bütün terimler gider:

$$S_n - r S_n = a_1 - a_1 r^n \quad\Rightarrow\quad (1 - r)\,S_n = a_1 (1 - r^n)$$

**Kural.** İlk terimi $a_1$, ortak çarpanı $r$ olan geometrik dizinin ilk $n$ terim toplamı:

$$S_n = a_1 \cdot \frac{1 - r^n}{1 - r} \qquad (r \ne 1)$$

$r > 1$ iken aynı formülü $S_n = a_1 \cdot \frac{r^n - 1}{r - 1}$ diye yazmak işlemi kolaylaştırır (pay ile paydanın ikisi de $-1$ ile çarpılmıştır). $r = 1$ ise bütün terimler $a_1$'dir ve $S_n = n \cdot a_1$ olur.

**Örnek 2.** $6, 12, 24, \dots$ dizisinin ilk 5 teriminin toplamı: $a_1 = 6$, $r = 2$.

$$S_5 = 6 \cdot \frac{2^5 - 1}{2 - 1} = 6 \cdot 31 = 186$$

Kontrol: $6 + 12 + 24 + 48 + 96 = 186$.

**Örnek 3 (negatif çarpan).** $2, -4, 8, \dots$ dizisinin ilk 5 teriminin toplamı: $a_1 = 2$, $r = -2$.

$$S_5 = 2 \cdot \frac{1 - (-2)^5}{1 - (-2)} = 2 \cdot \frac{1 + 32}{3} = 22$$

Kontrol: $2 - 4 + 8 - 16 + 32 = 22$.

**Örnek 4 ($\sum$ ile).** $\sum_{k=1}^{5} 3^k = 3 + 9 + 27 + 81 + 243$. İlk terim $3$, $r = 3$, $5$ terim: $3 \cdot \frac{3^5 - 1}{3 - 1} = 3 \cdot 121 = 363$.

> **Tuzak:** $\sum_{k=1}^{5} 3^k$ toplamında ilk terim $1$ değil $3^1 = 3$'tür. İlk terimi her zaman alt sınırı yerine yazarak bul.

### Hangi formül?

![Karar şeması: İlk n terim toplamı isteniyor. Dizi türü aritmetikse Sₙ, n çarpı ilk ve son terimin ortalaması. Geometrikse r = 1 mi diye sor; evetse Sₙ = n · a₁, hayırsa Sₙ = a₁ · (1 − rⁿ) ÷ (1 − r).](gorsel/ayt-matematik/16-05-karar.svg "Önce dizinin türüne karar ver: ardışık terimlerin farkı sabitse aritmetik, oranı sabitse geometrik.")

| | Aritmetik dizi | Geometrik dizi ($r \ne 1$) |
|---|---|---|
| Ardışık terimler | farkı sabit, $d$ | oranı sabit, $r$ |
| Genel terim | $a_n = a_1 + (n-1)d$ | $a_n = a_1 \cdot r^{n-1}$ |
| İlk $n$ terim toplamı | $S_n = \frac{n}{2}(a_1 + a_n)$ | $S_n = a_1 \cdot \frac{1 - r^n}{1 - r}$ |

## ÖSYM tuzakları

> **Terim sayısını bir eksik saymak:** $\sum_{k=3}^{10}$ toplamında $10 - 3 = 7$ değil, $10 - 3 + 1 = 8$ terim vardır. Aritmetik dizide de $3, 7, \dots, 79$ için terim sayısı $\frac{79 - 3}{4} + 1 = 20$'dir.

> **Sabitin toplamını tek saymak:** $\sum_{k=1}^{n} c = n \cdot c$. $\sum_{k=1}^{15} (4k - 1)$ hesabında $-1$ on beş kez eklenir.

> **Geometrik toplamda üssü $n - 1$ yazmak:** Genel terimde $r^{n-1}$, toplam formülünde $r^n$ vardır. İlk 6 terimin toplamında $2^6$ kullanılır, $2^5$ değil.

> **$a_n = S_n - S_{n-1}$'i ilk terime uygulamak:** Bu bağıntı $n \ge 2$ içindir; ilk terim doğrudan $a_1 = S_1$'dir.

> **$r = 1$ durumunu unutmak:** Bütün terimler eşitse formülde payda sıfır olur; toplam $n \cdot a_1$'dir.

## Kendini dene

### Soru 1
$$\sum_{k=1}^{8} (5 - 2k)$$

toplamı kaçtır?

A) $-67$
B) $-40$
C) $-36$
D) $-32$
E) $32$

**Cevap:** D
**Çözüm:** $\sum_{k=1}^{8} 5 = 8 \cdot 5 = 40$ ve $2\sum_{k=1}^{8} k = 2 \cdot 36 = 72$; toplam $40 - 72 = -32$. $\sum 5$'i yalnızca $5$ alan $5 - 72 = -67$ bulur; $32$ işareti ters çevirmektir.

### Soru 2
İlk terimi $5$, ortak çarpanı $2$ olan geometrik dizinin ilk 5 teriminin toplamı kaçtır?

A) $80$
B) $155$
C) $160$
D) $315$
E) $320$

**Cevap:** B
**Çözüm:** $S_5 = 5 \cdot \frac{2^5 - 1}{2 - 1} = 5 \cdot 31 = 155$. Kontrol: $5 + 10 + 20 + 40 + 80 = 155$. $80$ beşinci terimdir; $2^5$ yerine $2^6$ kullanan $315$ (ilk 6 terimin toplamı) bulur.

### Soru 3
$1 + 3 + 5 + \dots + 39$ toplamı kaçtır?

A) $361$
B) $380$
C) $400$
D) $441$
E) $800$

**Cevap:** C
**Çözüm:** Terim sayısı $\frac{39 - 1}{2} + 1 = 20$. $S = \frac{20}{2}(1 + 39) = 400$ (ilk $20$ tek sayının toplamı $20^2$). Terim sayısını $19$ alan $361$, $21$ alan $441$ bulur; $800$, ikiye bölmeyi unutmaktır.

## Özet kartı

- $\sum_{k=a}^{b}$ toplamında $b - a + 1$ terim vardır; $\sum_{k=1}^{n} c = n \cdot c$.
- $\sum$ toplamı parçalanır: $\sum (c\,a_k \pm b_k) = c \sum a_k \pm \sum b_k$.
- $a_1 = S_1$; $n \ge 2$ için $a_n = S_n - S_{n-1}$.
- Aritmetik: $S_n = \frac{n}{2}(a_1 + a_n) = \frac{n}{2}\big(2a_1 + (n-1)d\big)$.
- $1 + 2 + \dots + n = \frac{n(n+1)}{2}$, $1 + 3 + \dots + (2n-1) = n^2$.
- Geometrik: $S_n = a_1 \cdot \frac{1 - r^n}{1 - r}$ ($r \ne 1$); $r = 1$ ise $S_n = n\,a_1$.

## Sonraki adım

Alıştırmaya geç (aşağıdaki düğme). Sonraki ders **Gerçek Hayat Durumları ile İlgili Dizi Problemleri**: tiyatro sıraları, birikim, faiz, bakteri çoğalması ve sıçrayan top gibi durumları aritmetik ve geometrik diziyle modelleyip bu dersteki toplam formülleriyle çözeceksin; ayrıca Fibonacci dizisini tanıyacaksın.
