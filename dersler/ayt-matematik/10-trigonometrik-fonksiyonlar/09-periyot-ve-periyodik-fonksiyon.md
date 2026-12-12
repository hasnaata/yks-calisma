---
baslik: Periyot ve Periyodik Fonksiyon
ders: ayt-matematik
sure: 20 dk
kaynak: MEBİ Konu Özeti dd5f46d12f
guncelleme: 2026-12-12
---
# Periyot ve Periyodik Fonksiyon

<div class="giris" dir="rtl" lang="ar">

**الدرس ده عن إيه؟** عن الدوال اللي قيمها بتتكرر كل مسافة ثابتة، اسمها الدوال الدورية (periyodik fonksiyon)، وأصغر مسافة بتتكرر بعدها القيم اسمها الدورة (periyot).

- هتعرف ليه دورة sin و cos هي 2π، ودورة tan و cot هي π، من دايرة الوحدة (birim çember).
- هتتعلم تحسب دورة الدوال المثلثية اللي فيها معامل قدام x بسرعة، وتعرف إيه اللي بيغيّر الدورة وإيه اللي مبيغيّرهاش.
- هتلاقي دورة الدالة المرفوعة لأُس (kuvvet) واللي جوه قيمة مطلقة (mutlak değer)، ودورة مجموع دالتين عن طريق المضاعف المشترك الأصغر (EKOK).

**ليه مهم؟** سؤال «دورة الدالة دي كام؟» بييجي في AYT كتير، وهو الأساس اللي هنرسم عليه رسومات الدوال المثلثية في الدرس الجاي.

القواعد قليلة وواضحة؛ ركّز في الأمثلة وهتمسكها بسرعة.

</div>

**Bu dersin sonunda:** bir fonksiyonun periyodik olup olmadığını tanımdan yorumlayabilecek ve $\sin$, $\cos$, $\tan$, $\cot$ içeren fonksiyonların periyodunu hesaplayabileceksin.

> **AYT'de yeri:** En sık kalıp "$f(x) = 2\cos(5x + 1) - 4$ fonksiyonunun esas periyodu kaçtır?" sorusudur. Ayrıca "periyodu $\frac{\pi}{2}$ ise $k$ kaçtır?", kuvvetli ya da toplam fonksiyonların periyodu ve "$f(x + T) = f(x)$ ise $f(23)$ kaçtır?" gibi tanım soruları gelir.

## Önce hatırla

<details><summary>Sinüs teoreminden: ABC üçgeninde $m(\widehat{A}) = 30^\circ$, $m(\widehat{B}) = 45^\circ$ ve $a = 6$ birim ise $b$ kaç birimdir?</summary>
$\frac{a}{\sin A} = \frac{b}{\sin B}$, yani $\frac{6}{1/2} = \frac{b}{\sqrt{2}/2}$. Buradan $b = 12 \cdot \frac{\sqrt{2}}{2} = 6\sqrt{2}$ birim.
</details>

<details><summary>Sinüs teoreminden: ABC üçgeninde $\sin A = 2\sin B$ ise $\frac{a}{b}$ oranı kaçtır?</summary>
Sinüs teoremine göre kenarlar karşılarındaki açıların sinüsleriyle orantılıdır: $\frac{a}{b} = \frac{\sin A}{\sin B} = 2$.
</details>

## Periyodik fonksiyon nedir?

**Örnek.** Aşağıdaki grafikte $f$ fonksiyonu $[0, 3]$ aralığında mavi çizilen biçimi alıyor ($[0, 1]$'de $f(x) = 2x$, $[1, 3]$'te $f(x) = 3 - x$), sonra aynı biçim her 3 birimde bir tekrar ediyor.

![Koordinat düzleminde testere dişine benzeyen kırık çizgi. 0'dan 1'e 0'dan 2'ye çıkıyor, 1'den 3'e 2'den 0'a iniyor; bu parça mavi. Aynı biçim −3 ile 0, 3 ile 6, 6 ile 9 arasında gri olarak tekrar ediyor. Üstte kırmızı oklarla her 3 birimde T = 3 yazıyor.](gorsel/ayt-matematik/10-09-periyodik.svg "Mavi parça bir periyottur. Grafiği 3 birim sağa kaydırırsan kendisiyle çakışır.")

- $f(10)$: $10 = 1 + 3 \cdot 3$, yani $10$ noktası $1$ ile aynı yere düşer: $f(10) = f(1) = 2$.
- $f(14{,}5)$: $14{,}5 - 12 = 2{,}5$, $f(2{,}5) = 3 - 2{,}5 = 0{,}5$.
- $f(-2)$: $-2 + 3 = 1$, $f(-2) = f(1) = 2$.

Her $x$ için $f(x + 3) = f(x)$ oluyor. $f(x + 6) = f(x)$ ve $f(x + 9) = f(x)$ da doğrudur, ama bu eşitliği sağlayan **en küçük** pozitif sayı $3$'tür.

**Kural.** $f$'nin tanım kümesindeki **her** $x$ için

$$f(x + T) = f(x)$$

eşitliğini sağlayan bir $T > 0$ sayısı varsa $f$ **periyodik fonksiyondur**. Bu eşitliği sağlayan **en küçük** pozitif $T$'ye $f$'nin **(esas) periyodu** denir. Periyot, değerlerin tekrar etmeye başladığı en kısa aralıktır.

$T$ periyot ise $k \in \mathbb{Z}$ için $f(x + kT) = f(x)$ olur. Bu yüzden periyodik fonksiyonda değer ararken $x$'ten periyodun katlarını çıkarır ya da $x$'e ekleriz.

**Örnek 2.** $f$ periyodu $4$ olan bir fonksiyon, $f(1) = 5$ ve $f(2) = -3$ olsun.

- $f(13) = f(13 - 3 \cdot 4) = f(1) = 5$
- $f(-6) = f(-6 + 2 \cdot 4) = f(2) = -3$

## Sinüs ve kosinüsün periyodu: $2\pi$

**Örnek.** $\sin\frac{13\pi}{6}$ kaçtır?

$\frac{13\pi}{6} = \frac{\pi}{6} + 2\pi$. Birim çemberde $\frac{\pi}{6}$ açısına bir tam tur ($2\pi$) eklersen **aynı noktaya** dönersin. Noktanın koordinatları değişmediği için $\sin\frac{13\pi}{6} = \sin\frac{\pi}{6} = \frac{1}{2}$.

![İki birim çember yan yana. Solda α açısının noktası; aynı noktanın yanında α ve α + 2π yazıyor, merkezde bir tam tur dönen kırmızı yay var. Sağda α noktası ve onun merkeze göre tam karşısındaki α + π noktası bir çapla birleştirilmiş.](gorsel/ayt-matematik/10-09-cember.svg "Solda 2π eklemek aynı noktaya getirir. Sağda π eklemek karşı noktaya getirir: iki koordinat da işaret değiştirir, oranları değişmez.")

**Kural.** $k \in \mathbb{Z}$ olmak üzere

$$\sin\alpha = \sin(\alpha + 2k\pi), \qquad \cos\alpha = \cos(\alpha + 2k\pi)$$

Bu eşitliği sağlayan en küçük pozitif sayı $2\pi$'dir (sinüs $1$ değerini bir turda yalnızca bir kez alır). Bu yüzden $\sin x$ ve $\cos x$ fonksiyonlarının periyodu $2\pi$'dir.

**Örnek 2.** $\cos\frac{17\pi}{3}$: $\frac{17\pi}{3} - 4\pi = \frac{5\pi}{3}$ (iki tam tur çıkardık). $\cos\frac{5\pi}{3} = \cos\frac{\pi}{3} = \frac{1}{2}$.

## Tanjant ve kotanjantın periyodu: $\pi$

**Örnek.** $\tan\frac{4\pi}{3}$ kaçtır?

$\frac{4\pi}{3} = \frac{\pi}{3} + \pi$. Açıya $\pi$ eklemek, birim çemberde merkeze göre **tam karşı noktaya** gitmektir (yukarıdaki sağ şekil). $\alpha$'nın noktası $(\cos\alpha, \sin\alpha)$ ise karşı nokta $(-\cos\alpha, -\sin\alpha)$ olur. İki koordinat da işaret değiştirir, ama oranları değişmez:

$$\tan(\alpha + \pi) = \frac{-\sin\alpha}{-\cos\alpha} = \tan\alpha$$

Buna göre $\tan\frac{4\pi}{3} = \tan\frac{\pi}{3} = \sqrt{3}$.

**Kural.** $k \in \mathbb{Z}$ olmak üzere

$$\tan\alpha = \tan(\alpha + k\pi), \qquad \cot\alpha = \cot(\alpha + k\pi)$$

$\tan x$ ve $\cot x$ fonksiyonlarının periyodu $\pi$'dir.

**Örnek 2.** $\cot\frac{11\pi}{4}$: $\frac{11\pi}{4} - 2\pi = \frac{3\pi}{4}$, $\cot\frac{3\pi}{4} = -1$.

Dikkat: $\sin(\alpha + \pi) = -\sin\alpha$ olduğu için sinüsün periyodu $\pi$ **değildir**; $\pi$ eklemek yalnızca tanjant ve kotanjantı korur.

## $\sin(ax + b) + c$ biçimindeki fonksiyonlar

**Örnek.** $f(x) = \sin 3x$ fonksiyonunda $x$, $0$'dan $\frac{2\pi}{3}$'e giderken $3x$, $0$'dan $2\pi$'ye gider: sinüs bir tam turunu tamamlar. Yani değerler her $\frac{2\pi}{3}$ birimde tekrar eder. $x$'in katsayısı büyüdükçe grafik sıkışır, periyot kısalır.

![Aynı koordinat düzleminde 0 ile 2π arasında iki eğri. Mavi y = sin x bir tam dalga çiziyor, üstte periyot 2π oku var. Yeşil y = sin 2x iki tam dalga çiziyor, altta 0'dan π'ye periyot π oku var.](gorsel/ayt-matematik/10-09-sin2x.svg "x'in katsayısı 2 olunca aynı dalga yarı sürede tamamlanır: periyot 2π / 2 = π.")

**Kural.** $a, b, c \in \mathbb{R}$ ve $a \neq 0$ olmak üzere

| Fonksiyon | Periyot |
|---|---|
| $\sin(ax + b) + c$ ve $\cos(ax + b) + c$ | $T = \dfrac{2\pi}{\lvert a\rvert}$ |
| $\tan(ax + b) + c$ ve $\cot(ax + b) + c$ | $T = \dfrac{\pi}{\lvert a\rvert}$ |

Periyodu yalnızca $x$'in katsayısı $a$ belirler. Öteleme $b$, eklenen sabit $c$ ve fonksiyonun önündeki katsayı periyodu değiştirmez.

**Örnekler.**

- $f(x) = 5\cos\left(\frac{\pi x}{2} - 1\right) + 3$: $T = \frac{2\pi}{\pi/2} = 4$.
- $g(x) = \tan\left(\frac{2x}{3} + \pi\right)$: $T = \frac{\pi}{2/3} = \frac{3\pi}{2}$.
- $h(x) = \cot(-4x)$: $T = \frac{\pi}{\lvert -4\rvert} = \frac{\pi}{4}$. Periyot negatif olmaz; katsayının mutlak değeri alınır.

## Kuvvet, mutlak değer ve toplam

**Kuvvet.** $n$ pozitif tam sayı olsun.

- $\sin^n(ax + b)$ ve $\cos^n(ax + b)$: $n$ **tek** ise $T = \frac{2\pi}{\lvert a\rvert}$, $n$ **çift** ise $T = \frac{\pi}{\lvert a\rvert}$.
- $\tan^n(ax + b)$ ve $\cot^n(ax + b)$: her $n$ için $T = \frac{\pi}{\lvert a\rvert}$.

Neden? $\sin(x + \pi) = -\sin x$ olduğundan $\sin^2(x + \pi) = (-\sin x)^2 = \sin^2 x$ olur. Çift kuvvet eksi işaretini yok eder, periyot yarıya iner. Tek kuvvette eksi kalır, periyot değişmez.

**Mutlak değer.** Aynı neden $\lvert\sin(ax + b)\rvert$ ve $\lvert\cos(ax + b)\rvert$ için de geçerlidir: eksi işaret yok olur, periyot $\frac{\pi}{\lvert a\rvert}$ olur. Örneğin $\lvert\sin x\rvert$'in periyodu $\pi$'dir.

**Toplam.** Periyotları $T_1$ ve $T_2$ olan iki fonksiyonun toplamının (ya da farkının) periyodu, $T_1$ ile $T_2$'nin **en küçük ortak katıdır** (EKOK): ikisinin de aynı anda tamamladığı ilk tur. Bu kural, iki terim birbirini kısmen götürmüyorsa geçerlidir; örneğin $\sin^2 x + \cos^2 x = 1$ sabittir ve periyodu yoktur. Sınavdaki $\sin ax \pm \cos bx$, $\sin ax \pm \tan bx$ gibi toplamlarda kural doğrudan uygulanır.

**Örnek.** $f(x) = \sin 3x + \cos 2x$: periyotlar $\frac{2\pi}{3}$ ve $\pi$.

Bu sayıları $\frac{\pi}{3}$ cinsinden yaz: $\frac{2\pi}{3} = 2 \cdot \frac{\pi}{3}$, $\pi = 3 \cdot \frac{\pi}{3}$. $\text{EKOK}(2, 3) = 6$, yani $T = 6 \cdot \frac{\pi}{3} = 2\pi$.

**Örnek 2.** $g(x) = \sin\frac{x}{2} + \tan\frac{x}{3}$: periyotlar $\frac{2\pi}{1/2} = 4\pi$ ve $\frac{\pi}{1/3} = 3\pi$. $\text{EKOK}(4\pi, 3\pi) = 12\pi$.

![Karar şeması: Fonksiyon hangisi? sin ya da cos ise T = 2π bölü mutlak a; üs çiftse periyodu yarıya böl, değilse aynı kalır. tan ya da cot ise T = π bölü mutlak a; üs periyodu değiştirmez. Toplam ise periyotların EKOK'u.](gorsel/ayt-matematik/10-09-adimlar.svg "Önce temel periyodu bul, sonra kuvvet ve toplam düzeltmesini yap.")

## ÖSYM tuzakları

> **Katsayıyla çarpmak:** $\sin 4x$'in periyodu $2\pi \cdot 4 = 8\pi$ değil, $\frac{2\pi}{4} = \frac{\pi}{2}$'dir. Katsayı büyüdükçe periyot **kısalır**.

> **Tanjanta $2\pi$ yazmak:** $\tan$ ve $\cot$ için pay $\pi$'dir. $\tan 2x$'in periyodu $\frac{\pi}{2}$'dir, $\pi$ değil.

> **Önündeki sayıya ya da sabite bakmak:** $7\cos(2x - 5) + 9$'da $7$, $5$ ve $9$ periyodu değiştirmez; $T = \pi$.

> **Çift kuvveti görmemek:** $\cos^2 3x$'in periyodu $\frac{2\pi}{3}$ değil, $\frac{\pi}{3}$'tür. Tanjantta kuvvet bir şey değiştirmez.

> **Toplamda periyotları toplamak:** $\sin 3x + \cos 2x$'in periyodu $\frac{2\pi}{3} + \pi$ değil, iki periyodun EKOK'u olan $2\pi$'dir.

## Kendini dene

### Soru 1
$f(x) = 3\sin(4x - \pi) + 2$ fonksiyonunun esas periyodu kaçtır?

A) $\frac{\pi}{4}$
B) $\frac{\pi}{2}$
C) $\pi$
D) $2\pi$
E) $8\pi$

**Cevap:** B
**Çözüm:** $x$'in katsayısı $4$: $T = \frac{2\pi}{4} = \frac{\pi}{2}$. $3$, $-\pi$ ve $2$ periyodu etkilemez. $\frac{\pi}{4}$, sinüse tanjantın payını ($\pi$) yazmaktır; $8\pi$, katsayıyla çarpmaktır.

### Soru 2
Her $x$ için $f(x + 5) = f(x)$ olan $f$ fonksiyonu, $0 \le x < 5$ aralığında $f(x) = x^2 - 1$ kuralıyla tanımlıdır.

Buna göre $f(23)$ kaçtır?

A) $3$
B) $8$
C) $15$
D) $24$
E) $528$

**Cevap:** B
**Çözüm:** $23 = 3 + 4 \cdot 5$, yani $f(23) = f(3) = 3^2 - 1 = 8$. Kural yalnızca $[0, 5)$'te geçerli olduğu için $23$ doğrudan yazılamaz; yazan $528$ bulur. $15$, kalanı yanlışlıkla $4$ alıp $f(4)$'ü hesaplamaktır; $24$, $f(5)$'i $5^2 - 1$ diye yazmaktır ($f(5) = f(0) = -1$).

### Soru 3
$f(x) = \cos\frac{2x}{3} + \tan\frac{x}{2}$ fonksiyonunun esas periyodu kaçtır?

A) $\pi$
B) $2\pi$
C) $3\pi$
D) $5\pi$
E) $6\pi$

**Cevap:** E
**Çözüm:** $\cos\frac{2x}{3}$'ün periyodu $\frac{2\pi}{2/3} = 3\pi$, $\tan\frac{x}{2}$'nin periyodu $\frac{\pi}{1/2} = 2\pi$. $\text{EKOK}(3\pi, 2\pi) = 6\pi$. $5\pi$, periyotları toplamaktır; $3\pi$ ve $2\pi$ yalnızca birer terimin periyodudur.

## Özet kartı

- Periyodik: her $x$ için $f(x + T) = f(x)$; en küçük pozitif $T$ periyottur ve $f(x + kT) = f(x)$.
- $\sin$ ve $\cos$: $2\pi$ eklemek aynı noktaya getirir, periyot $2\pi$.
- $\tan$ ve $\cot$: $\pi$ eklemek karşı noktaya getirir, oran aynı kalır, periyot $\pi$.
- $\sin(ax + b) + c$, $\cos(ax + b) + c$: $T = \frac{2\pi}{\lvert a\rvert}$; $\tan$, $\cot$: $T = \frac{\pi}{\lvert a\rvert}$.
- $\sin^n$, $\cos^n$ ve mutlak değer: çift kuvvette ve mutlak değerde periyot yarıya iner; $\tan^n$, $\cot^n$ değişmez.
- Toplamın periyodu, periyotların EKOK'udur.

## Sonraki adım

Alıştırmaya geç (aşağıdaki düğme). Sonraki ders **Trigonometrik Fonksiyonların Grafikleri**: bugün hesapladığın periyot, grafikte bir dalganın genişliği olarak görünecek; $\sin$, $\cos$, $\tan$ ve $\cot$ grafiklerini çizip okuyacaksın.
