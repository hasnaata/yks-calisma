---
baslik: 10 ve e tabanında Logaritma Fonksiyonu
ders: ayt-matematik
sure: 20 dk
kaynak: MEBİ Konu Özeti fecc3d451e
guncelleme: 2026-12-12
---
# 10 ve e tabanında Logaritma Fonksiyonu

<div class="giris" dir="rtl" lang="ar">

**الدرس ده عن إيه؟** عن أشهر أساسين للوغاريتم: الأساس 10، واسمه اللوغاريتم العشري (onluk logaritma)، والعدد e، واسمه اللوغاريتم الطبيعي (doğal logaritma).

- هتعرف إن log x يعني الأساس 10، و ln x يعني الأساس e من غير ما يتكتب.
- هتتعرّف على عدد أويلر (Euler sayısı) e، وهو عدد غير نسبي (irrasyonel) قيمته تقريبًا 2,718.
- هتستخدمهم في مواقف حقيقية زي الحموضة (pH) والفايدة المركبة (bileşik faiz)، وتعرف اللوغاريتم بتاع أي رقم واقع بين أنهي عددين صحيحين (tam sayılar).

**ليه مهم؟** في AYT بتيجي أسئلة مباشرة على log و ln، وأسئلة فيها موقف من الحياة زي الـ pH أو زيادة البكتيريا (bakteri)، والقانون بيبقى مكتوب في السؤال.

الدرس قصير، وكل اللي اتعلمته في الدرس اللي فات شغّال هنا زي ما هو.

</div>

**Bu dersin sonunda:** $\log x$ ve $\ln x$ gösterimlerini okuyup değerlerini hesaplayabilecek, bir sayının logaritmasının hangi iki tam sayı arasında olduğunu bulabilecek ve onluk ya da doğal logaritma içeren bir modeli yorumlayabileceksin.

> **AYT'de yeri:** "$\log 0{,}001 + \ln e^2$ kaçtır?", "$\ln x = 3$ ise $x$ hangi aralıktadır?" gibi doğrudan sorular ile pH, ses düzeyi (desibel), nüfus ya da bakteri artışı gibi bir formülün verildiği yeni nesil sorular gelir. Formül soruda verilir; senden istenen, tanımı doğru kullanmaktır.

## Önce hatırla

<details><summary>Önceki dersten: $\log_5 x = -1$ ise $x$ kaçtır?</summary>
Tanıma göre $x = 5^{-1} = \frac{1}{5}$. Logaritmanın değeri negatif olabilir; logaritması alınan sayı ise hep pozitiftir.
</details>

<details><summary>Önceki dersten: $a > 1$ iken $y = \log_a x$ grafiği için taban büyüdükçe ne olur?</summary>
Grafik artandır, $(1, 0)$ ve $(a, 1)$ noktalarından geçer. Taban büyüdükçe kol **x eksenine yaklaşır**: $x > 1$ iken büyük tabanlı logaritmanın değeri daha küçüktür.
</details>

## Onluk logaritma: $\log x$

Tabanı $10$ olan logaritma fonksiyonuna **onluk logaritma** (bayağı logaritma) denir. Taban yazılmaz:

$$f\colon \mathbb{R}^+ \to \mathbb{R}, \qquad f(x) = \log_{10} x = \log x$$

Tanım aynıdır: $\log x = n \iff x = 10^n$. Bu yüzden $10$'un kuvvetlerinin logaritması hemen okunur:

| $x$ | $0{,}001$ | $0{,}01$ | $0{,}1$ | $1$ | $\sqrt{10}$ | $10$ | $100$ | $1000$ |
|---|---|---|---|---|---|---|---|---|
| $\log x$ | $-3$ | $-2$ | $-1$ | $0$ | $\frac{1}{2}$ | $1$ | $2$ | $3$ |

İki değeri ezberle: $\log 10 = 1$ ve $\log 1 = 0$.

**Örnek.** $\log x = 4$ ise $x = 10^4 = 10\,000$. $\log x = -1{,}5$ ise $x = 10^{-1{,}5}$; bu sayı $10^{-2} = 0{,}01$ ile $10^{-1} = 0{,}1$ arasındadır.

### Logaritma hangi iki tam sayı arasında?

**Örnek.** $\log 350$ kaç ile kaç arasındadır?

$100 < 350 < 1000$, yani $10^2 < 350 < 10^3$. Onluk logaritma artan bir fonksiyon olduğundan sıra korunur: $2 < \log 350 < 3$. (Hesap makinesiyle $\log 350 \approx 2{,}54$.)

![Yatay bir sayı doğrusu. Üstte mavi sayılar 1, 10, 100, 1000, 10 000; altta yeşil log değerleri 0, 1, 2, 3, 4. Kırmızı nokta: üstte 350, altta 2,54; 100 ile 1000 arasında.](gorsel/ayt-matematik/14-02-olcek.svg "Her adımda sayı 10 katına çıkar, logaritması yalnızca 1 artar. 350, 100 ile 1000 arasında olduğu için logaritması 2 ile 3 arasındadır.")

**Kural.** $10^k \le x < 10^{k+1}$ ise $k \le \log x < k + 1$. Buradan basamak sayısı da okunur: $k \le \log N < k + 1$ olan $N$ pozitif tam sayısı **$k + 1$ basamaklıdır**. Örneğin $\log N \approx 2{,}54$ ise $N$, $100$ ile $1000$ arasında, yani 3 basamaklıdır.

### Günlük hayatta onluk logaritma: pH

Bir çözeltinin asitliği, içindeki hidrojen iyonu derişimiyle ($[\mathrm{H}^+]$, mol/L) ölçülür. Bu sayılar çok küçük olduğu için **pH** kullanılır:

$$\mathrm{pH} = -\log\,[\mathrm{H}^+]$$

**Örnek.** $[\mathrm{H}^+] = 10^{-4}$ mol/L olan çözeltide $\mathrm{pH} = -\log 10^{-4} = -(-4) = 4$. Saf su için $\mathrm{pH} = 7$ ise $-\log[\mathrm{H}^+] = 7$, $[\mathrm{H}^+] = 10^{-7}$ mol/L.

pH değeri $1$ azalınca $[\mathrm{H}^+]$ $10$ katına çıkar. Logaritma, çok büyük ya da çok küçük sayıları küçük ve kolay karşılaştırılan sayılara çevirir; ses düzeyi (desibel) ve deprem büyüklüğü ölçekleri de bu yüzden logaritmiktir.

## Euler sayısı: $e$

$e$, matematikte en sık karşılaşılan sabitlerden biridir. Bu sayıyı $e$ harfiyle gösteren ve **irrasyonel** olduğunu gösteren matematikçi Leonhard Euler'dir; bu yüzden **Euler sayısı** denir. Euler, $e$'yi sonsuz bir toplam olarak yazmıştır:

$$e = \frac{1}{0!} + \frac{1}{1!} + \frac{1}{2!} + \frac{1}{3!} + \frac{1}{4!} + \cdots \approx 2{,}718$$

Toplama yeni terim ekledikçe sonuç $e$'ye yaklaşır:

![Sütun grafiği: n = 0'dan 6'ya kadar kısmi toplamlar 1; 2; 2,5; 2,667; 2,708; 2,717; 2,718. Kırmızı kesikli yatay çizgi e ≈ 2,718 değerinde. Sütunlar çizgiye hızla yaklaşıyor.](gorsel/ayt-matematik/14-02-e-toplam.svg "Terimler hızla küçülür: 1/4! = 0,042, 1/6! = 0,0014. Yedi terimde değer 2,718 olur. Sonsuz toplamın değeri olan e ise hiçbir kesire eşit değildir.")

$e$ sayısı şu hesaplarda kullanılır:

- Matematik ve ekonomide **bileşik faiz** hesaplarında,
- Tıpta ilaçların vücutta **etki süresinin** hesaplanmasında,
- Kimyada **buhar basıncı** ve **tepkime hızı** hesaplarında,
- Fizikte **elektromotor kuvvet** hesaplarında.

## Doğal logaritma: $\ln x$

Tabanı $e$ olan logaritma fonksiyonuna **doğal logaritma** denir:

$$f\colon \mathbb{R}^+ \to \mathbb{R}, \qquad f(x) = \log_e x = \ln x$$

**Kural.**

$$y = \ln x \iff x = e^y, \qquad \ln e = 1, \qquad \ln 1 = 0$$

**Örnekler.**

- $\ln e^3 = 3$, çünkü $e$'nin $3$. kuvveti $e^3$'tür. Aynı şekilde $\ln \sqrt{e} = \frac{1}{2}$, $\ln \frac{1}{e} = -1$.
- $\ln x = 2$ ise $x = e^2$ (yaklaşık $7{,}39$).
- $\ln 5$ kaç ile kaç arasında? $e^1 \approx 2{,}72 < 5 < 7{,}39 \approx e^2$, yani $1 < \ln 5 < 2$.

![Koordinat düzleminde mavi y = ln x ve yeşil y = log x eğrileri. İkisi de (1, 0) noktasından geçiyor. Kırmızı kesikli y = 1 doğrusu mavi eğriyi (e, 1), yeşil eğriyi (10, 1) noktasında kesiyor. x > 1 iken mavi eğri yeşilin üstünde.](gorsel/ayt-matematik/14-02-ln-log.svg "İki taban da 1'den büyük, iki fonksiyon da artan. e < 10 olduğu için x > 1 iken ln x eğrisi üstte kalır.")

İki taban da $1$'den büyük olduğundan $\log x$ ve $\ln x$ **artan** fonksiyonlardır ve önceki dersteki grafik kuralları aynen geçerlidir. $e \approx 2{,}7 < 10$ olduğu için (büyük taban, x eksenine daha yakın kol):

- $x > 1$ iken $\ln x > \log x$; örneğin $\ln 10 > 1 = \log 10$.
- $0 < x < 1$ iken $\ln x < \log x$.
- İki grafik yalnızca $(1, 0)$ noktasında kesişir.

$\ln x$ fonksiyonu $e^x$ üstel fonksiyonunun tersidir: iki grafik $y = x$ doğrusuna göre simetriktir.

### Doğal logaritmayla model çözmek

**Örnek.** Sürekli bileşik faizle bankaya yatırılan bir paranın $t$ yıl sonraki değeri $A(t) = A_0 \cdot e^{0{,}05t}$ formülüyle hesaplanıyor ($A_0$ başlangıçtaki para). Para kaç yılda iki katına çıkar? ($\ln 2 \approx 0{,}69$)

İki kat: $A_0 \cdot e^{0{,}05t} = 2A_0$, yani $e^{0{,}05t} = 2$. Tanıma göre

$$0{,}05t = \ln 2 \approx 0{,}69 \quad\Rightarrow\quad t \approx \frac{0{,}69}{0{,}05} = 13{,}8 \text{ yıl}$$

Başlangıçtaki para ($A_0$) sonucu etkilemez; iki taraftan sadeleşir.

**Kural.** Model sorusunda bilinmeyen üsteyse önce üstel ifadeyi yalnız bırak, sonra tanımı uygula: $e^{\square} = k \iff \square = \ln k$; $10^{\square} = k \iff \square = \log k$.

## ÖSYM tuzakları

> **$\log x$'in tabanını $e$ sanmak:** Bu derste ve ÖSYM'de $\log x$ tabanı $10$, $\ln x$ tabanı $e$ olan logaritmadır.

> **pH'deki eksiyi unutmak:** $[\mathrm{H}^+] = 10^{-3}$ ise $\log[\mathrm{H}^+] = -3$ ama $\mathrm{pH} = 3$'tür. pH küçüldükçe çözelti daha asidik olur.

> **Basamak sayısını bir eksik saymak:** $\log N \approx 3{,}4$ ise $N$, $1000$ ile $10\,000$ arasındadır ve **4** basamaklıdır, 3 değil.

> **$e$'yi kesir sanmak:** $e \approx 2{,}718$ yalnızca yaklaşık değerdir; $e$ irrasyoneldir, hiçbir kesire eşit değildir.

> **Modelde başlangıç değerini sadeleştirmemek:** $A_0 \cdot e^{kt} = 2A_0$ denkleminde $A_0$ sadeleşir; "iki katına çıkma süresi" başlangıç miktarına bağlı değildir.

## Kendini dene

### Soru 1
Aşağıdakilerden hangisinin değeri **negatiftir**?

A) $\ln 3$
B) $\log 1$
C) $\log 0{,}5$
D) $\ln e$
E) $\log 20$

**Cevap:** C
**Çözüm:** $0 < 0{,}5 < 1$ ve taban $10 > 1$ olduğundan $\log 0{,}5 < 0$ (aslında $-1 < \log 0{,}5 < 0$). $\log 1 = 0$ negatif değildir; $\ln 3$, $\ln e = 1$ ve $\log 20$ pozitiftir, çünkü logaritması alınan sayılar $1$'den büyüktür.

### Soru 2
$\ln x = 3$ olduğuna göre $x$ aşağıdaki aralıkların hangisindedir?

A) $(7, 8)$
B) $(8, 9)$
C) $(9, 10)$
D) $(20, 21)$
E) $(27, 28)$

**Cevap:** D
**Çözüm:** $x = e^3 \approx 2{,}718^3 \approx 7{,}39 \cdot 2{,}718 \approx 20{,}09$. $3e \approx 8{,}15$ çarpma ile üssü karıştırmaktır; $27 = 3^3$ tabanı $3$ sanmaktır; $(7, 8)$ ise $e^2$'nin aralığıdır.

### Soru 3
$\log N \approx 4{,}2$ olan $N$ pozitif tam sayısı kaç basamaklıdır?

A) 3
B) 4
C) 5
D) 6
E) 7

**Cevap:** C
**Çözüm:** $\log N$, $4$ ile $5$ arasında ($4 < 4{,}2 < 5$) olduğundan $10^4 \le N < 10^5$: $N$, $10\,000$ ile $100\,000$ arasında, 5 basamaklıdır. 4 diyen, logaritmanın tam kısmını basamak sayısı sanır.

## Özet kartı

- $\log x = \log_{10} x$ (onluk logaritma): $\log x = n \iff x = 10^n$; $\log 10 = 1$, $\log 1 = 0$.
- $10^k \le x < 10^{k+1}$ ise $k \le \log x < k + 1$; böyle bir tam sayı $k + 1$ basamaklıdır.
- $e = \frac{1}{0!} + \frac{1}{1!} + \frac{1}{2!} + \cdots \approx 2{,}718$, irrasyonel, Euler sayısı.
- $\ln x = \log_e x$: $\ln x = y \iff x = e^y$; $\ln e = 1$, $\ln 1 = 0$.
- $\log x$ ve $\ln x$ artandır; $x > 1$ iken $\ln x > \log x$, kesişim yalnızca $(1, 0)$.
- Modelde üstel ifadeyi yalnız bırak, sonra $\ln$ ya da $\log$ ile üssü indir.

## Sonraki adım

Alıştırmaya geç (aşağıdaki düğme). Sonraki ders **Logaritma Fonksiyonunun Özellikleri**: $\log(x \cdot y)$, $\log\frac{x}{y}$, $\log x^n$ ve taban değiştirme kuralları. Bu kurallarla $\log 2 \approx 0{,}301$ gibi tek bir değerden $\log 8$ ya da $\log 50$ gibi pek çok değeri hesaplayabileceksin.
