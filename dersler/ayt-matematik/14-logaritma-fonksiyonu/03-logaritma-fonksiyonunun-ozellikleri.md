---
baslik: Logaritma Fonksiyonunun Özellikleri
ders: ayt-matematik
sure: 25 dk
kaynak: MEBİ Konu Özeti e42b026d3c
guncelleme: 2026-12-12
---
# Logaritma Fonksiyonunun Özellikleri

<div class="giris" dir="rtl" lang="ar">

**الدرس ده عن إيه؟** عن قواعد اللوغاريتم (logaritma): إزاي تفك لوغاريتم الضرب والقسمة والأس، وإزاي تغيّر الأساس (taban) بتاعه.

- هتعرف إن لوغاريتم حاصل الضرب بيبقى مجموع، ولوغاريتم القسمة بيبقى فرق، والأس اللي جوه بينزل قدّام كمعامل.
- هتتعلم قاعدة تغيير الأساس (taban değiştirme) وإزاي حاصل ضرب لوغاريتمات ورا بعض بيختصر لواحد بس.
- هتعرف تحسب عدد خانات رقم كبير وتكتب لوغاريتم أي رقم بدلالة لوغاريتمات معروفة ليك.

**ليه مهم؟** مفيش سؤال لوغاريتم في AYT من غير القواعد دي، والدرس الجاي بتاع المعادلات مبني عليها بالكامل.

القواعد قليلة، وكل واحدة قبلها مثال محلول، فخدها واحدة واحدة.

</div>

**Bu dersin sonunda:** çarpım, bölüm, üs ve taban değiştirme kurallarıyla logaritmalı ifadeleri sadeleştirebilecek, bir logaritmayı $\log 2$, $\log 3$ gibi verilen değerler türünden yazabileceksin.

> **AYT'de yeri:** Her yıl en az bir soru doğrudan bu kurallarla çözülür: "$\log_2 3 \cdot \log_3 5 \cdot \log_5 8$ kaçtır?", "$\log 2 = a$ ise $\log 40$'ın $a$ türünden eşiti nedir?", "$9^{\log_3 5}$ kaçtır?". Ayrıca sonraki dersteki üstel ve logaritmik denklemlerin hepsi bu kurallarla çözülür.

## Önce hatırla

<details><summary>Onluk ve doğal logaritmadan: $\log 1000 + \ln 1$ kaçtır?</summary>
$\log 1000 = \log_{10} 10^3$; $10^3 = 1000$ olduğundan değer $3$. $\ln 1 = 0$, çünkü $e^0 = 1$. Toplam $3 + 0 = 3$.
</details>

<details><summary>Onluk ve doğal logaritmadan: $\ln x = 2$ ise $x$ kaçtır?</summary>
$\ln x = \log_e x = 2$ demek $x = e^2$ demektir. $e \approx 2{,}718$ olduğundan $x \approx 7{,}39$.
</details>

## Temel değerler: $\log_a a = 1$ ve $\log_a 1 = 0$

**Örnek.** $\log_7 7$ kaçtır? $7$'nin kaçıncı kuvveti $7$ eder? $7^1 = 7$, yani $\log_7 7 = 1$.

$\log_5 1$ kaçtır? $5^k = 1$ ise $k = 0$, yani $\log_5 1 = 0$.

**Kural.** $a \in \mathbb{R}^+ - \{1\}$ olmak üzere

$$\log_a a = 1, \qquad \log_a 1 = 0$$

Aynı fikirle $\log_a a^n = n$ olur. Örneğin $\log_3 81 = \log_3 3^4 = 4$ ve $\log_2 \frac{1}{8} = \log_2 2^{-3} = -3$.

Bu dersteki bütün kurallar tanımdan gelir: $\log_a x = n$ demek $x = a^n$ demektir. Kuralları üslü sayıların kurallarına çevirerek kanıtlayacağız. Önce kuralların haritası:

![Karar şeması: İçeride ne var? sorusundan dört kutuya ok iniyor: çarpım toplama, bölüm farka, içerideki üs katsayıya, tabandaki üs bölene dönüşür. Dördü de aynı tabanda hesapla kutusunda birleşiyor.](gorsel/ayt-matematik/14-03-kurallar.svg "Logaritmanın içine bak: çarpım, bölüm ya da üs görüyorsan ilgili kuralı uygula, sonra işlemi tek tabanda bitir.")

## Çarpım ve bölüm kuralı

**Örnek.** $\log_2 8 + \log_2 4 = 3 + 2 = 5$. Öte yandan $\log_2 (8 \cdot 4) = \log_2 32 = 5$. İki sonuç aynı.

Nedenini görelim. $\log_a x = n$ ve $\log_a y = k$ olsun. Tanımdan $x = a^n$ ve $y = a^k$. Çarparsak

$$x \cdot y = a^n \cdot a^k = a^{n + k} \quad\Rightarrow\quad \log_a (x \cdot y) = n + k$$

Bölersek $\frac{x}{y} = a^{n - k}$, yani $\log_a \frac{x}{y} = n - k$.

**Kural.** $a \in \mathbb{R}^+ - \{1\}$ ve $x, y \in \mathbb{R}^+$ olmak üzere

$$\log_a (x \cdot y) = \log_a x + \log_a y, \qquad \log_a \frac{x}{y} = \log_a x - \log_a y$$

**Örnek 2.** $\log_6 4 + \log_6 9 = \log_6 36 = 2$. Tek tek hesaplanamayan iki logaritmanın toplamı, çarpım kuralıyla tam sayı çıktı.

**Örnek 3.** $\log_3 54 - \log_3 2 = \log_3 \frac{54}{2} = \log_3 27 = 3$.

Çarpım kuralının grafikteki anlamı: $\log_2 (4x) = \log_2 4 + \log_2 x = 2 + \log_2 x$. Yani $y = \log_2 (4x)$ grafiği, $y = \log_2 x$ grafiğinin $2$ birim yukarı kaydırılmışıdır.

![Koordinat düzleminde iki artan logaritma eğrisi. Mavi eğri y = log₂ x, (1, 0) ve (4, 2) noktalarından geçiyor. Yeşil eğri y = log₂ 4x, (1, 2) ve (4, 4) noktalarından geçiyor. Her x için mavi noktadan yeşil noktaya +2 yazan sarı bir ok var.](gorsel/ayt-matematik/14-03-carpim-kaydirma.svg "Aynı x için iki eğri arasındaki fark hep log₂ 4 = 2'dir: içerideki 4 çarpanı dışarıya +2 olarak çıkar.")

> **Tuzak:** Toplamın logaritması için kural yoktur: $\log_a (x + y) \neq \log_a x + \log_a y$. Örneğin $\log_2 (4 + 4) = 3$ ama $\log_2 4 + \log_2 4 = 4$.

## Üs kuralı

**Örnek.** $\log_2 32 = \log_2 (2 \cdot 2 \cdot 2 \cdot 2 \cdot 2)$. Çarpım kuralını tekrar tekrar uygularsan $5$ tane $\log_2 2$ toplanır: $5 \cdot \log_2 2 = 5$.

**Kural.** $a \in \mathbb{R}^+ - \{1\}$ ve $x \in \mathbb{R}^+$ olmak üzere

$$\log_a x^n = n \cdot \log_a x$$

Kural yalnızca doğal sayı üsler için değil, her gerçek $n$ için geçerlidir. Örneğin $\log_a \sqrt{x} = \frac{1}{2}\log_a x$ ve $\log_a \frac{1}{x} = -\log_a x$.

### Verilen logaritmalar türünden yazmak

**Örnek.** $\log 2 = a$ olduğuna göre $\log 40$ ve $\log 5$'i $a$ türünden yazalım.

- $\log 40 = \log (4 \cdot 10) = \log 2^2 + \log 10 = 2a + 1$
- $\log 5 = \log \frac{10}{2} = \log 10 - \log 2 = 1 - a$

Yöntem: sayıyı verilen tabanların ve $10$'un çarpımı ya da bölümü olarak yaz, sonra çarpım, bölüm ve üs kurallarını uygula. $\log 10 = 1$ olduğunu unutma.

### Bir sayının basamak sayısı

$\log 2 \approx 0{,}301$ ise $\log 2^{10} = 10 \cdot \log 2 \approx 3{,}01$. Yani $10^3 < 2^{10} < 10^4$: $2^{10}$ sayısı $1000$ ile $10\,000$ arasındadır ve $4$ basamaklıdır (gerçekten $2^{10} = 1024$).

**Kural.** Pozitif bir $N$ tam sayısı için $\log N$'nin tam kısmı $k$ ise $N$, $k + 1$ basamaklıdır.

> **Tuzak:** $(\log_a x)^n$ ile $\log_a x^n$ farklıdır. $\log_2 8^2 = 2 \cdot 3 = 6$ ama $(\log_2 8)^2 = 3^2 = 9$. Üs kuralı yalnızca üs **logaritmanın içindeyken** uygulanır.

## Taban değiştirme kuralı

**Örnek.** $\log_4 32$ kaçtır? $4$'ün kaçıncı kuvvetinin $32$ olduğu hemen görünmüyor. İkisini de $2$ tabanında yazalım: $\log_2 32 = 5$, $\log_2 4 = 2$. Sonuç

$$\log_4 32 = \frac{\log_2 32}{\log_2 4} = \frac{5}{2}$$

Kontrol: $4^{5/2} = (\sqrt{4})^5 = 2^5 = 32$.

Kanıt: $\log_a b = p$ ve $\log_c a = r$ olsun. Tanımdan $b = a^p$ ve $a = c^r$. İkinci eşitliğin $p$. kuvvetini alırsak $a^p = c^{r \cdot p}$, yani $b = c^{r \cdot p}$ ve $\log_c b = r \cdot p = \log_c a \cdot \log_a b$. İki tarafı $\log_c a$'ya bölünce kural çıkar.

**Kural.** $a, c \in \mathbb{R}^+ - \{1\}$ ve $b \in \mathbb{R}^+$ olmak üzere

$$\log_a b = \frac{\log_c b}{\log_c a}$$

Yeni taban $c$ istediğin pozitif ($1$'den farklı) sayı olabilir. Hesap makinesi ya da verilen değerler genellikle $10$ tabanında olduğu için $\log_a b = \dfrac{\log b}{\log a}$ biçimi çok kullanılır.

### Taban değiştirmenin üç sonucu

| Sonuç | Yazılışı | Örnek |
|---|---|---|
| Ters çevirme | $\log_a b = \dfrac{1}{\log_b a}$ | $\dfrac{1}{\log_2 6} + \dfrac{1}{\log_3 6} = \log_6 2 + \log_6 3 = \log_6 6 = 1$ |
| Onluk tabana geçiş | $\log_a b = \dfrac{\log b}{\log a}$ | $\log_5 2 = \dfrac{\log 2}{\log 5}$ |
| Zincir | $\log_a b \cdot \log_b c \cdot \log_c d = \log_a d$ | $\log_2 3 \cdot \log_3 5 \cdot \log_5 8 = \log_2 8 = 3$ |

Zincirde her logaritmanın içi, bir sonrakinin tabanıdır. Onluk tabana geçince $\dfrac{\log 3}{\log 2} \cdot \dfrac{\log 5}{\log 3} \cdot \dfrac{\log 8}{\log 5}$ olur; ortadakiler sadeleşir, $\dfrac{\log 8}{\log 2} = \log_2 8$ kalır. Kaç halka olursa olsun ilk taban ile son içerik kalır.

> **Tuzak:** $\dfrac{\log_a b}{\log_a c}$ ifadesi $\log_a \dfrac{b}{c}$ değildir; taban değiştirme kuralına göre $\log_c b$'dir. Bölüm kuralı, logaritmaların **farkı** içindir.

## Tabanda ve içeride üs

**Örnek.** $\log_8 16$ kaçtır? $8 = 2^3$ ve $16 = 2^4$. Taban değiştirme ile

$$\log_8 16 = \frac{\log_2 2^4}{\log_2 2^3} = \frac{4}{3}$$

**Kural.** $a \in \mathbb{R}^+ - \{1\}$, $x \in \mathbb{R}^+$, $m \in \mathbb{R}$ ve $n \in \mathbb{R} - \{0\}$ olmak üzere

$$\log_{a^n} x^m = \frac{m}{n} \log_a x$$

İçerideki üs paya, tabandaki üs paydaya gider. Kanıtı: $\log_{a^n} x^m = \dfrac{\log_a x^m}{\log_a a^n} = \dfrac{m \log_a x}{n}$.

**Örnek 2.** $\log_{\sqrt{3}} 9 = \log_{3^{1/2}} 3^2 = \dfrac{2}{1/2} = 4$. Kontrol: $(\sqrt{3})^4 = 9$.

Grafikte: $\log_4 x = \log_{2^2} x = \frac{1}{2}\log_2 x$. Her $x$ için $y = \log_4 x$ grafiğinin yüksekliği, $y = \log_2 x$ grafiğinin yarısıdır.

![Koordinat düzleminde iki artan eğri, ikisi de (1, 0) noktasından geçiyor. Mavi eğri y = log₂ x, (16, 4) noktasından; kırmızı eğri y = log₄ x, (16, 2) noktasından geçiyor. x = 16'da iki nokta kesikli dikey çizgiyle birleştirilmiş.](gorsel/ayt-matematik/14-03-taban-kuvvet.svg "x = 16'da mavi eğri 4, kırmızı eğri 2 yüksekliğinde. Taban karesine çıkınca logaritma yarıya iner.")

## Üsse yazılan logaritma

**Örnek.** $9^{\log_3 5}$ kaçtır? $9 = 3^2$ yazalım:

$$9^{\log_3 5} = 3^{2 \log_3 5} = 3^{\log_3 5^2} = 3^{\log_3 25} = 25$$

Son adımda $a^{\log_a x} = x$ kullanıldı: $\log_a x$, "$a$'nın $x$'i veren kuvveti" olduğundan $a$'yı bu kuvvete yükseltince $x$ çıkar.

**Kural.** $b \in \mathbb{R}^+ - \{1\}$ ve $a, c \in \mathbb{R}^+$ olmak üzere

$$a^{\log_b c} = c^{\log_b a}$$

Taban ile logaritmanın içi yer değiştirebilir. Kanıtı: iki tarafın $b$ tabanında logaritmasını al. Sol taraf $\log_b c \cdot \log_b a$, sağ taraf $\log_b a \cdot \log_b c$; ikisi eşit. $c = 1$ ise iki taraf da $1$'dir.

**Örnek 2.** $4^{\log_2 7} = 7^{\log_2 4} = 7^2 = 49$.

**Örnek 3.** $5^{\log_3 2}$ değeri hesaplanamaz ama $2^{\log_3 5}$'e eşittir. Bu yüzden $5^{\log_3 2} - 2^{\log_3 5} = 0$.

## ÖSYM tuzakları

> **Toplamı çarpım sanmak:** $\log (x + y)$ için kural yoktur. $\log x + \log y = \log (xy)$; tersine $\log (x + y)$ parçalanamaz.

> **Logaritmaların çarpımını çarpımın logaritması sanmak:** $\log_a x \cdot \log_a y \neq \log_a (xy)$. Çarpım kuralı logaritmaların **toplamı** içindir.

> **Bölümü fark sanmak:** $\dfrac{\log_a b}{\log_a c} = \log_c b$'dir, $\log_a b - \log_a c$ değil.

> **Tabandaki üssü çarpan yapmak:** $\log_{a^n} x = \frac{1}{n}\log_a x$. Örneğin $\log_9 x = \frac{1}{2}\log_3 x$; $2\log_3 x$ yazan ters sonuç bulur.

> **$\log 10 = 1$'i unutmak:** $\log 5$, $\log 20$, $\log 0{,}2$ gibi sayılar $\log 2$ türünden yazılırken $10$ çarpanı $1$ olarak eklenir ya da çıkarılır: $\log 0{,}2 = \log 2 - 1$.

## Kendini dene

### Soru 1
$\log_5 50 + \log_5 \frac{1}{2}$ işleminin sonucu kaçtır?

A) $2$
B) $4$
C) $5$
D) $10$
E) $25$

**Cevap:** A
**Çözüm:** Çarpım kuralıyla $\log_5 \left(50 \cdot \frac{1}{2}\right) = \log_5 25 = 2$. $25$, logaritmanın içindeki sayıdır, logaritmanın değeri değildir; $5$ ise $25$'i $5$'e bölerek bulunur.

### Soru 2
$\log 2 = a$ ve $\log 3 = b$ olduğuna göre $\log 12$'nin $a$ ve $b$ türünden eşiti aşağıdakilerden hangisidir?

A) $a + b$
B) $2a + b$
C) $a + 2b$
D) $2ab$
E) $a^2 b$

**Cevap:** B
**Çözüm:** $12 = 2^2 \cdot 3$ olduğundan $\log 12 = 2\log 2 + \log 3 = 2a + b$. $2ab$ ve $a^2 b$, logaritmaları toplamak yerine çarpar; $a + 2b$, $12$'yi $2 \cdot 3^2 = 18$ gibi ayırmaktır.

### Soru 3
$\log_2 3 = a$ olduğuna göre $\log_9 8$'in $a$ türünden eşiti aşağıdakilerden hangisidir?

A) $\dfrac{2a}{3}$
B) $\dfrac{3a}{2}$
C) $\dfrac{3}{2a}$
D) $\dfrac{2}{3a}$
E) $6a$

**Cevap:** C
**Çözüm:** $2$ tabanına geç: $\log_9 8 = \dfrac{\log_2 8}{\log_2 9} = \dfrac{3}{2\log_2 3} = \dfrac{3}{2a}$. Kesri ters kuran $\dfrac{2a}{3}$ bulur; $\dfrac{3a}{2}$ ise $\log_2 3$'ü paya yazmaktır.

## Özet kartı

- $\log_a a = 1$, $\log_a 1 = 0$, $\log_a a^n = n$, $a^{\log_a x} = x$.
- Çarpım ve bölüm: $\log_a (xy) = \log_a x + \log_a y$, $\log_a \frac{x}{y} = \log_a x - \log_a y$.
- Üs: $\log_a x^n = n \log_a x$; tabandaki üs paydaya gider: $\log_{a^n} x^m = \frac{m}{n}\log_a x$.
- Taban değiştirme: $\log_a b = \dfrac{\log_c b}{\log_c a}$; özel olarak $\log_a b = \dfrac{1}{\log_b a}$.
- Zincir: $\log_a b \cdot \log_b c \cdot \log_c d = \log_a d$.
- $a^{\log_b c} = c^{\log_b a}$; $\log N$'nin tam kısmı $k$ ise $N$, $k + 1$ basamaklıdır.

## Sonraki adım

Alıştırmaya geç (aşağıdaki düğme). Sonraki ders **Üstel ve Logaritmik Denklemler**: $3^x = 10$ gibi bir denklemi çözmek için iki tarafın logaritmasını alacak, $\log (x - 2) + \log (x - 3) = \log 2$ gibi denklemleri bu dersteki çarpım kuralıyla tek logaritmaya indireceksin.
