---
baslik: Lineer ve Homojen Denklemlerin Çözüm Kümesi
ders: ayt-matematik
sure: 25 dk
kaynak: MEBİ Konu Özeti cad284d8ee
guncelleme: 2026-12-12
---
# Lineer ve Homojen Denklemlerin Çözüm Kümesi

<div class="giris" dir="rtl" lang="ar">

**الدرس ده عن إيه؟** عن المعادلات المثلثية اللي فيها sinx و cosx مع بعض في نفس المعادلة.

- هتعرف إمتى المعادلة الخطية (lineer denklem) ليها حل وإمتى مجموعة الحل (çözüm kümesi) بتبقى فاضية، بشرط بسيط بين المعاملات.
- هتتعلم تحوّل المعادلة لمعادلة جيب (sinüs) واحدة، وتحلها بالطريقة اللي اتعلمتها في الدرس اللي فات.
- هتحل المعادلة المتجانسة (homojen denklem) لما الطرف التاني يبقى صفر، بإنك تحوّلها لمعادلة ظل (tanjant).

**ليه مهم؟** أسئلة AYT بتسأل كتير عن مجموع الجذور في فترة معينة، أو عن القيم اللي ينفع تاخدها المعادلة عشان يبقى ليها حل.

الدرس فيه رسمة وشجرة قرار صغيرة بتختصر الطريق، ركّز فيهم.

</div>

**Bu dersin sonunda:** $a\sin x + b\cos x = c$ biçimindeki bir denklemin çözümü olup olmadığına $c^2 \le a^2 + b^2$ koşuluyla karar verebilecek, bu denklemi tek bir sinüs denklemine çevirip çözebilecek ve homojen denklemleri $\tan x$ denklemine dönüştürerek çözüm kümesini yazabileceksin.

> **AYT'de yeri:** Trigonometrik denklem sorularında sık gelen kalıplar: "$\sqrt{3}\sin x + \cos x = 1$ denkleminin $[0, 2\pi)$ aralığındaki köklerinin toplamı kaçtır?", "$3\sin x + 4\cos x = m$ denkleminin çözümü olması için $m$ hangi aralıkta olmalıdır?", "$\sin x = \sqrt{3}\cos x$ denkleminin çözüm kümesi nedir?". Ayrıca $a\sin x + b\cos x$ ifadesinin en büyük ve en küçük değeri de sorulur.

## Önce hatırla

<details><summary>Önceki dersten: $\sin x = \frac{1}{2}$ denkleminin $[0, 2\pi)$ aralığındaki kökleri nelerdir?</summary>
Bir kök $\theta = \frac{\pi}{6}$. Sinüs denkleminin ikinci kök ailesi $\pi - \theta$ ile gelir: $\pi - \frac{\pi}{6} = \frac{5\pi}{6}$. Genel çözüm $x = \frac{\pi}{6} + 2k\pi$ ya da $x = \frac{5\pi}{6} + 2k\pi$; aralıktaki kökler $\frac{\pi}{6}$ ve $\frac{5\pi}{6}$.
</details>

<details><summary>Önceki dersten: $\tan x = -1$ denkleminin çözüm kümesi nedir?</summary>
$\tan\frac{3\pi}{4} = -1$ olduğundan bir kök $\theta = \frac{3\pi}{4}$. Tanjantın periyodu $\pi$ olduğu için tek aile yeter: $Ç = \left\{x \mid x = \frac{3\pi}{4} + k\pi,\ k \in \mathbb{Z}\right\}$. $[0, 2\pi)$ aralığında $\frac{3\pi}{4}$ ve $\frac{7\pi}{4}$ vardır.
</details>

## İki fonksiyon, bir denklem

Önceki derste tek bir trigonometrik fonksiyon içeren denklemleri ($\sin x = a$, $\tan x = a$ gibi) çözdün. Bu derste aynı denklemde hem $\sin x$ hem $\cos x$ bulunuyor:

$$a\sin x + b\cos x = c$$

Çözümün fikri hep aynı: denklemi **tek bir** trigonometrik fonksiyona indir, sonra önceki dersteki çözüm kümesi kalıbını kullan. İki durum var:

| Denklem | Adı | Neye indirilir? |
|---|---|---|
| $a\sin x + b\cos x = c$, $c \ne 0$ | $\sin x$ ve $\cos x$'e göre **lineer (doğrusal)** denklem | $\sin(x + \alpha) = k$ |
| $a\sin x + b\cos x = 0$ | **birinci dereceden homojen** denklem | $\tan x = -\frac{b}{a}$ |

Burada $a, b \ne 0$'dır. ($a$ ya da $b$ sıfır olsaydı denklem zaten tek fonksiyonlu olurdu.)

![Karar şeması: a sin x + b cos x = c denkleminde önce c sıfır mı diye bakılır. Evetse homojen denklemdir, tan x = −b/a yazılır. Hayırsa c kare ile a kare artı b kare karşılaştırılır; c kare büyükse çözüm kümesi boştur, değilse sin(x + α) = k biçimine getirilir ve önceki dersin kalıbıyla çözülür.](gorsel/ayt-matematik/12-02-karar.svg "İlk soru c sıfır mı, ikinci soru c kare a kare artı b kareyi geçiyor mu.")

## Lineer denklem: tek sinüse indirmek

**Örnek.** $\sqrt{3}\sin x + \cos x = 1$ denklemini $[0, 2\pi)$ aralığında çözelim.

1. Her iki tarafı $\sin x$'in katsayısı $a = \sqrt{3}$'e böl:
$$\sin x + \frac{1}{\sqrt{3}}\cos x = \frac{1}{\sqrt{3}}$$
2. $\cos x$'in katsayısını bir açının tanjantı olarak yaz: $\frac{1}{\sqrt{3}} = \tan\frac{\pi}{6} = \frac{\sin\frac{\pi}{6}}{\cos\frac{\pi}{6}}$. Yani $\alpha = \frac{\pi}{6}$:
$$\sin x + \frac{\sin\frac{\pi}{6}}{\cos\frac{\pi}{6}}\cos x = \frac{1}{\sqrt{3}}$$
3. Her iki tarafı $\cos\frac{\pi}{6} = \frac{\sqrt{3}}{2}$ ile çarp:
$$\sin x\cos\frac{\pi}{6} + \sin\frac{\pi}{6}\cos x = \frac{1}{\sqrt{3}} \cdot \frac{\sqrt{3}}{2} = \frac{1}{2}$$
4. Sol taraf, sinüs toplam formülünün açılımıdır: $\sin(x + y) = \sin x\cos y + \cos x\sin y$. Öyleyse
$$\sin\left(x + \frac{\pi}{6}\right) = \frac{1}{2}$$
5. Önceki dersin kalıbı: $x + \frac{\pi}{6} = \frac{\pi}{6} + 2k\pi$ ya da $x + \frac{\pi}{6} = \frac{5\pi}{6} + 2k\pi$. Buradan $x = 2k\pi$ ya da $x = \frac{2\pi}{3} + 2k\pi$.

$[0, 2\pi)$ aralığındaki kökler: $0$ ve $\frac{2\pi}{3}$.

Kontrol: $x = 0$ için $\sqrt{3}\cdot 0 + 1 = 1$. $x = \frac{2\pi}{3}$ için $\sqrt{3}\cdot\frac{\sqrt{3}}{2} + \left(-\frac{1}{2}\right) = \frac{3}{2} - \frac{1}{2} = 1$. İkisi de doğru.

![Koordinat düzleminde 0 ile 2π arasında mavi bir dalga: y = √3 sin x + cos x. Dalga en çok 2'ye çıkıyor, en az −2'ye iniyor; bu iki değer kesikli yatay çizgilerle gösterilmiş. Sarı y = 1 doğrusu dalgayı x = 0 ve x = 2π/3 noktalarında kesiyor; bu iki nokta kırmızı. 2π noktasında içi boş bir daire var.](gorsel/ayt-matematik/12-02-dalga.svg "Denklemin kökleri, dalga ile y = 1 doğrusunun kesişimleridir. Dalga −2 ile 2 arasında kalır; y = 3 doğrusu onu hiç kesmezdi.")

**Kural.** $a \ne 0$ olmak üzere $a\sin x + b\cos x = c$ denklemini çözmek için:

1. Denklemi $a$'ya böl.
2. $\frac{b}{a} = \tan\alpha = \frac{\sin\alpha}{\cos\alpha}$ olacak bir $\alpha$ seç ve yerine yaz.
3. $\cos\alpha$ ile çarp: $\sin x\cos\alpha + \sin\alpha\cos x = \frac{c}{a}\cos\alpha$.
4. Sol taraf $\sin(x + \alpha)$'dır: $\sin(x + \alpha) = \frac{c}{a}\cos\alpha$. Bu artık önceki dersteki $\sin u = k$ denklemidir.

### Kısa yol: $\sqrt{a^2 + b^2}$ ile bölmek

Aynı işi tek adımda yapabilirsin. $a$ ve $b$'yi dik kenar kabul eden dik üçgende hipotenüs $\sqrt{a^2 + b^2}$'dir.

![Dik üçgen: yatay dik kenar √3, düşey dik kenar 1, hipotenüs 2. Sol alt köşedeki α açısı 30 derece olarak işaretli. Yanında cos α = √3/2 ve sin α = 1/2 yazıyor.](gorsel/ayt-matematik/12-02-ucgen.svg "Katsayılar dik kenar olursa hipotenüs √(a² + b²) olur. Katsayıları hipotenüse bölünce α açısının kosinüsü ve sinüsü çıkar.")

Örnekteki denklemi $\sqrt{(\sqrt{3})^2 + 1^2} = 2$'ye bölelim:

$$\frac{\sqrt{3}}{2}\sin x + \frac{1}{2}\cos x = \frac{1}{2} \quad\Rightarrow\quad \sin x\cos\frac{\pi}{6} + \cos x\sin\frac{\pi}{6} = \frac{1}{2} \quad\Rightarrow\quad \sin\left(x + \frac{\pi}{6}\right) = \frac{1}{2}$$

Aynı denklem çıktı. Genel olarak $a > 0$ iken

$$a\sin x + b\cos x = c \quad\Longrightarrow\quad \sin(x + \alpha) = \frac{c}{\sqrt{a^2 + b^2}}$$

olur; burada $\cos\alpha = \frac{a}{\sqrt{a^2 + b^2}}$ ve $\sin\alpha = \frac{b}{\sqrt{a^2 + b^2}}$'dir.

**Örnek 2.** $\sin x + \cos x = 1$, $[0, 2\pi)$ aralığında. $\sqrt{1 + 1} = \sqrt{2}$'ye böl: $\frac{\sqrt{2}}{2}\sin x + \frac{\sqrt{2}}{2}\cos x = \frac{\sqrt{2}}{2}$, yani $\alpha = \frac{\pi}{4}$ ve

$$\sin\left(x + \frac{\pi}{4}\right) = \frac{\sqrt{2}}{2}$$

$x + \frac{\pi}{4} = \frac{\pi}{4} + 2k\pi$ ya da $x + \frac{\pi}{4} = \frac{3\pi}{4} + 2k\pi$; buradan $x = 2k\pi$ ya da $x = \frac{\pi}{2} + 2k\pi$. Aralıktaki kökler $0$ ve $\frac{\pi}{2}$. Kontrol: $\sin 0 + \cos 0 = 1$, $\sin\frac{\pi}{2} + \cos\frac{\pi}{2} = 1$.

## Çözüm var mı? $c^2 \le a^2 + b^2$

**Örnek.** $2\sin x + \cos x = 3$ denkleminin çözümü var mı?

$\sqrt{2^2 + 1^2} = \sqrt{5}$'e bölersek $\sin(x + \alpha) = \frac{3}{\sqrt{5}}$ olur. $\frac{3}{\sqrt{5}} \approx 1{,}34$ ve sinüs $1$'i geçemez. Denklemin çözümü yoktur: $Ç = \varnothing$.

**Kural.** Sinüsün değer kümesi $[-1, 1]$ olduğundan $\sin(x + \alpha) = \frac{c}{a}\cos\alpha$ denkleminin çözümü olması için $-1 \le \frac{c}{a}\cos\alpha \le 1$ olmalıdır. Kare alıp $\frac{1}{\cos^2\alpha} = 1 + \tan^2\alpha = 1 + \frac{b^2}{a^2}$ eşitliğini kullanınca

$$c^2 \le a^2\left(1 + \frac{b^2}{a^2}\right) \quad\Longrightarrow\quad \boxed{c^2 \le a^2 + b^2}$$

bulunur. Bu eşitsizlik sağlanıyorsa çözüm kümesi bulunur; sağlanmıyorsa $Ç = \varnothing$ olur.

Aynı sonuç şunu da söyler: $a\sin x + b\cos x = \sqrt{a^2 + b^2}\,\sin(x + \alpha)$ olduğundan bu ifade

$$-\sqrt{a^2 + b^2} \le a\sin x + b\cos x \le \sqrt{a^2 + b^2}$$

aralığındaki her değeri alır. Örnekteki $\sqrt{3}\sin x + \cos x$ ifadesi $-2$ ile $2$ arasında kalır (yukarıdaki dalga grafiği).

**Örnek 2.** $3\sin x + 4\cos x = m$ denkleminin çözümü olması için $m^2 \le 9 + 16 = 25$, yani $-5 \le m \le 5$ olmalıdır. Bu koşulu sağlayan $11$ tam sayı vardır ($-5$'ten $5$'e).

## Birinci dereceden homojen denklem

**Örnek.** $\sin x - \sqrt{3}\cos x = 0$ denklemini $[0, 2\pi)$ aralığında çözelim.

Her iki tarafı $\cos x$'e böl:

$$\frac{\sin x}{\cos x} - \sqrt{3}\,\frac{\cos x}{\cos x} = 0 \quad\Rightarrow\quad \tan x - \sqrt{3} = 0 \quad\Rightarrow\quad \tan x = \sqrt{3}$$

$\tan\frac{\pi}{3} = \sqrt{3}$ ve tanjantın periyodu $\pi$: $x = \frac{\pi}{3} + k\pi$. Aralıktaki kökler $\frac{\pi}{3}$ ve $\frac{4\pi}{3}$.

Bölerken kök kaybettik mi? $\cos x = 0$ olsaydı $\sin x = \pm 1$ olurdu ve denklem $\pm 1 - 0 = 0$ gibi yanlış bir eşitliğe dönüşürdü. Yani $\cos x = 0$ zaten kök değildir; bölmek güvenlidir.

**Kural.** $a, b \ne 0$ olmak üzere $a\sin x + b\cos x = 0$ biçimindeki denkleme **birinci dereceden homojen trigonometrik denklem** denir. $\cos x \ne 0$ kabul edilip iki taraf $\cos x$'e bölünür:

$$a\tan x + b = 0 \quad\Longrightarrow\quad \tan x = -\frac{b}{a}$$

Sonra önceki dersteki kalıp kullanılır: bir kök $\theta$ ise $Ç = \{x \mid x = \theta + k\pi,\ k \in \mathbb{Z}\}$. Homojen denklemin **her zaman** çözümü vardır ($c = 0$ için $c^2 \le a^2 + b^2$ hep doğru).

"$\sin x = \sqrt{3}\cos x$" ya da "$2\sin x = 2\cos x$" gibi yazılışlar da homojen denklemdir: terimleri bir tarafa topla.

### İkinci dereceden homojen denklem

Her terimin derecesi $2$ olan denklemler de aynı yolla çözülür:

$$a\sin^2 x + b\sin x\cos x + c\cos^2 x = 0$$

**Örnek.** $\sin^2 x - (1 + \sqrt{3})\sin x\cos x + \sqrt{3}\cos^2 x = 0$.

$\cos^2 x$'e bölünce $\tan^2 x - (1 + \sqrt{3})\tan x + \sqrt{3} = 0$ olur. $t = \tan x$ dersen $(t - 1)(t - \sqrt{3}) = 0$: $\tan x = 1$ ya da $\tan x = \sqrt{3}$.

$$x = \frac{\pi}{4} + k\pi \quad\text{ya da}\quad x = \frac{\pi}{3} + k\pi$$

**Dikkat.** Bu bölme ancak $\sin^2 x$'in katsayısı sıfır değilse güvenlidir. Örneğin $\sin x\cos x = \cos^2 x$ denkleminde $\cos^2 x$'e bölersen $\cos x = 0$ köklerini kaybedersin. Böyle denklemi çarpanlarına ayır: $\cos x(\sin x - \cos x) = 0$, yani $\cos x = 0$ ya da $\tan x = 1$.

## ÖSYM tuzakları

> **Koşulu ters kurmak:** Çözüm için $c^2 \le a^2 + b^2$ gerekir, $c \le a + b$ değil. $3\sin x + 4\cos x = 6$ denkleminde $6 < 3 + 4$ olsa da $36 > 25$ olduğu için çözüm yoktur.

> **Sınırı dışarıda bırakmak:** $c^2 = a^2 + b^2$ iken çözüm **vardır**: $3\sin x + 4\cos x = 5$ denkleminin her periyotta bir kökü bulunur. Parametre aralığı sorulduğunda uç değerler dahildir.

> **Tanjant işaretini kaybetmek:** $a\sin x + b\cos x = 0$ ise $\tan x = -\frac{b}{a}$'dır. $\sin x + \cos x = 0$ denkleminde $\tan x = -1$ olur, $\tan x = 1$ değil.

> **Tanjantta iki aile yazmak:** $\tan x = k$ denkleminin kökleri $\pi$ arayla tekrar eder; $[0, 2\pi)$ aralığında tam **iki** kök vardır. Sinüs kalıbındaki $\pi - \theta$ ailesini buraya ekleme.

> **Bölerken kök kaybetmek:** $\cos x$ ya da $\cos^2 x$ ile bölmeden önce $\cos x = 0$ değerlerinin kök olup olmadığına bak. Kök oluyorsa bölme, çarpanlarına ayır.

## Kendini dene

### Soru 1
$5\sin x + 12\cos x = c$ denkleminin çözüm kümesi boş küme olduğuna göre $c$ aşağıdakilerden hangisi olabilir?

A) $-13$
B) $-5$
C) $0$
D) $12$
E) $14$

**Cevap:** E
**Çözüm:** Çözüm olması için $c^2 \le 25 + 144 = 169$, yani $-13 \le c \le 13$ olmalı. Bu aralığın dışında kalan tek seçenek $14$'tür. $-13$ sınırda olduğu için çözümü vardır; uç değeri dışarıda sayan A'yı seçer.

### Soru 2
$3\sin x + \sqrt{3}\cos x = 0$ denkleminin $[0, 2\pi)$ aralığındaki köklerinin toplamı kaçtır?

A) $\frac{5\pi}{6}$
B) $\frac{4\pi}{3}$
C) $2\pi$
D) $\frac{8\pi}{3}$
E) $3\pi$

**Cevap:** D
**Çözüm:** $\cos x$'e bölünce $\tan x = -\frac{\sqrt{3}}{3}$. Kökler $\frac{5\pi}{6}$ ve $\frac{5\pi}{6} + \pi = \frac{11\pi}{6}$; toplam $\frac{16\pi}{6} = \frac{8\pi}{3}$. İşareti kaybedip $\tan x = \frac{\sqrt{3}}{3}$ alan $\frac{\pi}{6} + \frac{7\pi}{6} = \frac{4\pi}{3}$ bulur; A yalnızca ilk köktür.

### Soru 3
$\sin x - \sqrt{3}\cos x = 1$ denkleminin $[0, 2\pi)$ aralığındaki köklerinin toplamı kaçtır?

A) $\pi$
B) $\frac{4\pi}{3}$
C) $\frac{5\pi}{3}$
D) $2\pi$
E) $\frac{7\pi}{3}$

**Cevap:** C
**Çözüm:** $\sqrt{1 + 3} = 2$'ye böl: $\frac{1}{2}\sin x - \frac{\sqrt{3}}{2}\cos x = \frac{1}{2}$, yani $\sin\left(x - \frac{\pi}{3}\right) = \frac{1}{2}$. $x - \frac{\pi}{3} = \frac{\pi}{6}$ ya da $\frac{5\pi}{6}$ ($+2k\pi$): $x = \frac{\pi}{2}$ ya da $x = \frac{7\pi}{6}$. Toplam $\frac{3\pi}{6} + \frac{7\pi}{6} = \frac{5\pi}{3}$.

## Özet kartı

- $a\sin x + b\cos x = c$ ($c \ne 0$): lineer denklem; $\sqrt{a^2 + b^2}$'ye bölüp $\sin(x + \alpha) = \frac{c}{\sqrt{a^2 + b^2}}$ biçimine getir.
- $\alpha$ açısı: $\tan\alpha = \frac{b}{a}$; dik kenarları $a$ ve $b$ olan üçgenin açısı.
- Çözüm var $\iff c^2 \le a^2 + b^2$. Eşitlik durumunda da çözüm vardır.
- $a\sin x + b\cos x$ ifadesi $-\sqrt{a^2 + b^2}$ ile $\sqrt{a^2 + b^2}$ arasındaki her değeri alır.
- Homojen denklem $a\sin x + b\cos x = 0$: $\cos x$'e böl, $\tan x = -\frac{b}{a}$; kökler $\pi$ arayla tekrar eder.
- İkinci derece homojende $\cos^2 x$'e böl, $\tan x$ için ikinci dereceden denklem çöz; bölmeden önce $\cos x = 0$ kök mü diye bak.

## Sonraki adım

Alıştırmaya geç (aşağıdaki düğme). Sonraki ders **Üstel Fonksiyon ve Üstel Fonksiyonun Grafiği**: trigonometriden yeni bir fonksiyon ailesine, $f(x) = a^x$ fonksiyonlarına geçeceksin.
