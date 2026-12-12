---
baslik: Limit Özellikleri ve Uygulamaları
ders: ayt-matematik
sure: 25 dk
kaynak: MEBİ Konu Özeti e9ea83956f
guncelleme: 2026-12-12
---
# Limit Özellikleri ve Uygulamaları

<div class="giris" dir="rtl" lang="ar">

**الدرس ده عن إيه؟** عن إزاي تحسب النهاية (limit) من قاعدة الدالة نفسها، من غير ما تحتاج رسمة.

- هتعرف إن نهاية كثيرة الحدود (polinom) بتطلع بالتعويض المباشر، ونفس الكلام للجذر (kök) والقيمة المطلقة (mutlak değer) والدالة الأُسّية (üstel fonksiyon) واللوغاريتم (logaritma) والدوال المثلثية (trigonometrik fonksiyonlar) بشروطها.
- هتتعلم قواعد الجمع والطرح والضرب والقسمة في النهايات، وإمتى القسمة ماتنفعش.
- هتحسب نهاية الدالة المعرّفة على أجزاء (parçalı fonksiyon): جوّه الجزء تعوّض، وعند نقطة تغيير القاعدة تبص للشمال واليمين.

**ليه مهم؟** أسئلة «احسب النهاية» و«لو النهاية موجودة يبقى a كام؟» من أكتر الأسئلة اللي بتيجي في AYT.

القواعد كتير بس كلها بتقول حاجة واحدة تقريبًا: عوّض لو الشروط متحققة.

</div>

**Bu dersin sonunda:** polinom, köklü, mutlak değerli, üstel, logaritmik ve trigonometrik ifadelerin limitini özellikleri kullanarak hesaplayabilecek, parçalı tanımlı bir fonksiyonun bir noktadaki limitini bulabilecek ve limitin var olması koşulundan bilinmeyen katsayıyı çözebileceksin.

> **AYT'de yeri:** Her yıl en az bir soru bu kalıplardan gelir: "$\lim\limits_{x \to 2} (\dots)$ kaçtır?", "$\lim f = 3$ ve $\lim g = -1$ ise $\lim \frac{f^2 + g}{f - g}$ kaçtır?", "parçalı fonksiyonun $x = a$'da limiti olduğuna göre $k$ kaçtır?". Mutlak değerli ifadede sol ve sağ limit sorusu da sık görülür.

## Önce hatırla

<details><summary>Limit kavramından: $\lim\limits_{x \to 4^-} f(x) = 6$, $\lim\limits_{x \to 4^+} f(x) = 6$ ve $f(4) = 2$ ise $\lim\limits_{x \to 4} f(x)$ kaçtır?</summary>
Sol ve sağ limit eşit olduğu için limit vardır ve $6$'dır. $f(4) = 2$ olması limiti değiştirmez; limit, fonksiyonun o noktadaki değerinden farklı olabilir.
</details>

<details><summary>Limit kavramından: Bir fonksiyonun grafiği $x = 1$'de kopukluk içermiyorsa $\lim\limits_{x \to 1} f(x)$ hakkında ne söylenir?</summary>
$x = 1$ kritik nokta değildir. Kritik olmayan noktada limit, fonksiyonun o noktadaki değerine eşittir: $\lim\limits_{x \to 1} f(x) = f(1)$. Bu derste kuralı belli olan fonksiyonlarda bu fikri kullanacağız.
</details>

## Sabit ve polinom fonksiyonlar: yerine koy

**Örnek.** $\lim\limits_{x \to 2} (x^3 - 4x + 1)$ kaçtır?

Polinomun grafiği hiçbir yerde kopmaz, yani hiçbir noktası kritik değildir. Limit, fonksiyonun değeridir:

$$\lim_{x \to 2} (x^3 - 4x + 1) = 2^3 - 4 \cdot 2 + 1 = 8 - 8 + 1 = 1$$

**Kural.**

- $f(x) = c$ sabit fonksiyonsa her $a$ için $\lim\limits_{x \to a} c = c$ olur. Grafik yatay bir doğrudur; $x$ nereye giderse gitsin yükseklik hep $c$'dir.
- $f(x) = a_n x^n + a_{n-1} x^{n-1} + \dots + a_1 x + a_0$ polinom fonksiyonsa her $x_0$ gerçek sayısı için $\lim\limits_{x \to x_0} f(x) = f(x_0)$ olur.

## Dört işlem ve sabitle çarpma

**Örnek.** $\lim\limits_{x \to 1} f(x) = 3$ ve $\lim\limits_{x \to 1} g(x) = -2$ olsun.

$$\lim_{x \to 1} \frac{2f(x) - g(x)^2}{f(x) + g(x)} = \frac{2 \cdot 3 - (-2)^2}{3 + (-2)} = \frac{6 - 4}{1} = 2$$

Her $f$ ve $g$ yerine kendi limitini yazdık. Bunu yapabilmemizin nedeni aşağıdaki özelliklerdir.

**Kural.** $\lim\limits_{x \to a} f(x)$ ve $\lim\limits_{x \to a} g(x)$ limitleri var olsun.

| Özellik | Yazılışı |
|---|---|
| Toplam | $\lim\limits_{x \to a} [f(x) + g(x)] = \lim\limits_{x \to a} f(x) + \lim\limits_{x \to a} g(x)$ |
| Fark | $\lim\limits_{x \to a} [f(x) - g(x)] = \lim\limits_{x \to a} f(x) - \lim\limits_{x \to a} g(x)$ |
| Çarpım | $\lim\limits_{x \to a} [f(x) \cdot g(x)] = \lim\limits_{x \to a} f(x) \cdot \lim\limits_{x \to a} g(x)$ |
| Bölüm | $\lim\limits_{x \to a} \dfrac{f(x)}{g(x)} = \dfrac{\lim\limits_{x \to a} f(x)}{\lim\limits_{x \to a} g(x)}$, yalnızca $\lim\limits_{x \to a} g(x) \neq 0$ ise |
| Sabitle çarpım | $\lim\limits_{x \to a} [k \cdot f(x)] = k \cdot \lim\limits_{x \to a} f(x)$, $k \in \mathbb{R}$ |

Bölümde paydanın limiti $0$ ise bu özellik kullanılamaz. Örneğin $\lim\limits_{x \to 1} \frac{x^2 + 3}{x + 1} = \frac{4}{2} = 2$ olur; ama paydası $x = a$'da $0$ olan ifadeleri "Limitte Belirsizlik Durumları" dersinde ayrıca inceleyeceksin.

## Kuvvet, kök ve mutlak değer

**Örnek.**

$$\lim_{x \to 3} \sqrt{x^2 + 7} = \sqrt{9 + 7} = \sqrt{16} = 4, \qquad \lim_{x \to 2} \sqrt[3]{x^2 + 4} = \sqrt[3]{8} = 2, \qquad \lim_{x \to 2} |x - 5| = |-3| = 3$$

**Kural.** $\lim\limits_{x \to a} f(x)$ var olsun.

- **Kuvvet:** $n$ pozitif tam sayı ise $\lim\limits_{x \to a} [f(x)]^n = \left[\lim\limits_{x \to a} f(x)\right]^n$. ($n$ negatif tam sayıysa aynı eşitlik, $\lim\limits_{x \to a} f(x) \neq 0$ olmak koşuluyla geçerlidir; çünkü negatif kuvvet bir bölmedir.)
- **Tek dereceli kök** ($n$ tek doğal sayı): $\lim\limits_{x \to a} \sqrt[n]{f(x)} = \sqrt[n]{\lim\limits_{x \to a} f(x)}$, koşulsuz.
- **Çift dereceli kök** ($n$ çift doğal sayı): aynı eşitlik, $f(x) \ge 0$ ve $\lim\limits_{x \to a} f(x) \ge 0$ olmak koşuluyla geçerlidir. Negatif sayının çift dereceli kökü gerçek sayı değildir.
- **Mutlak değer:** $\lim\limits_{x \to a} |f(x)| = \left|\lim\limits_{x \to a} f(x)\right|$.

## Üstel, logaritmik ve trigonometrik ifadeler

**Örnek.**

$$\lim_{x \to 1} 2^{x + 2} = 2^3 = 8, \qquad \lim_{x \to 4} \log_2 (x^2 - 8) = \log_2 8 = 3, \qquad \lim_{x \to \frac{\pi}{6}} (2\sin x + \cos 2x) = 2 \cdot \frac{1}{2} + \frac{1}{2} = \frac{3}{2}$$

Son örnekte $x \to \frac{\pi}{6}$ iken $2x \to \frac{\pi}{3}$ ve $\cos\frac{\pi}{3} = \frac{1}{2}$.

**Kural.** $\lim\limits_{x \to a} f(x)$ var olsun.

| İfade | Limit | Koşul |
|---|---|---|
| $c^{f(x)}$ | $c^{\lim\limits_{x \to a} f(x)}$ | $c > 0$ |
| $\log_b f(x)$ | $\log_b \left(\lim\limits_{x \to a} f(x)\right)$ | $f(x) > 0$, $\lim\limits_{x \to a} f(x) > 0$; $b > 0$, $b \neq 1$ |
| $\sin x$, $\cos x$ | $\sin a$, $\cos a$ | her $a \in \mathbb{R}$ |
| $\tan x$ | $\tan a$ | $a \neq \frac{\pi}{2} + k\pi$, $k \in \mathbb{Z}$ |
| $\cot x$ | $\cot a$ | $a \neq k\pi$, $k \in \mathbb{Z}$ |

Bu derste gördüğün bütün özelliklerin ortak fikri şudur: **ifade $x = a$'da tanımlıysa ve $a$ kritik nokta değilse, $x$ yerine $a$ yazılır.** Koşullar, ifadenin $a$'da tanımsız olduğu durumları dışarıda bırakır ($\tan \frac{\pi}{2}$, negatif sayının logaritması, sıfıra bölme gibi).

## Parçalı tanımlı fonksiyonların limiti

**Örnek.**

$$f(x) = \begin{cases} x^2 + 1, & x < 1 \\ 5, & x = 1 \\ 3x - 1, & x > 1 \end{cases}$$

![Parçalı fonksiyonun grafiği. x = 1'in solunda mavi parabol x² + 1, (1, 2) noktasındaki içi boş daireye çıkıyor. x = 1'in sağında yeşil doğru 3x − 1, aynı içi boş daireden başlayıp (2, 5)'e yükseliyor. (1, 5) noktasında sarı dolu nokta, f(1) = 5 yazıyor.](gorsel/ayt-matematik/17-02-parcali.svg "Kuralın değiştiği x = 1'de iki parça aynı yüksekliğe (2) geliyor; sarı nokta yalnızca f(1)'i gösterir.")

- $\lim\limits_{x \to 0} f(x)$: $0 < 1$ olduğu için $0$ ilk parçadadır: $0^2 + 1 = 1$.
- $\lim\limits_{x \to 2} f(x)$: $2 > 1$, üçüncü parça: $3 \cdot 2 - 1 = 5$.
- $\lim\limits_{x \to 1} f(x)$: kural $x = 1$'de değişiyor, iki yönü ayrı bul:
  - Soldan ($x < 1$): $\lim\limits_{x \to 1^-} (x^2 + 1) = 2$.
  - Sağdan ($x > 1$): $\lim\limits_{x \to 1^+} (3x - 1) = 2$.
  - Eşit oldukları için $\lim\limits_{x \to 1} f(x) = 2$. Ortadaki $f(1) = 5$ satırı limite katılmaz.

**Kural.** $f(x) = \begin{cases} g(x), & x < a \\ c, & x = a \\ h(x), & x > a \end{cases}$ biçimindeki fonksiyonda:

1. $x = a$ dışındaki bir $t$ noktasında $t$ hangi parçadaysa limit o parçada alınır: $t < a$ ise $\lim\limits_{x \to t} f(x) = \lim\limits_{x \to t} g(x)$, $t > a$ ise $\lim\limits_{x \to t} f(x) = \lim\limits_{x \to t} h(x)$.
2. $x = a$'da kural değiştiği için bu nokta **kritik noktadır**. Soldan limit $L_1 = \lim\limits_{x \to a^-} g(x)$, sağdan limit $L_2 = \lim\limits_{x \to a^+} h(x)$ bulunur. $L_1 = L_2$ ise limit bu ortak değerdir; $L_1 \neq L_2$ ise limit yoktur.

![Karar şeması: parçalı f için x → t. t kuralın değiştiği nokta mı? Hayırsa t'nin bulunduğu parçayı seç ve o kuralda limiti al. Evetse soldan sol kuralı, sağdan sağ kuralı kullan; iki limit eşitse limit var, değilse limit yok.](gorsel/ayt-matematik/17-02-adimlar.svg "Parçalı fonksiyonda ilk iş: nokta, kuralın değiştiği yer mi?")

### Limitin var olması koşulundan bilinmeyen bulma

**Örnek.** $f(x) = \begin{cases} ax + 1, & x < 2 \\ x^2 + a, & x \ge 2 \end{cases}$ fonksiyonunun $x = 2$'de limiti olduğuna göre $a$ kaçtır ve limit kaçtır?

Soldan: $2a + 1$. Sağdan: $4 + a$. Limit var olduğundan $2a + 1 = 4 + a$, yani $a = 3$. Limit $2 \cdot 3 + 1 = 7$; kontrol: $4 + 3 = 7$.

### Mutlak değer de bir parçalı fonksiyondur

**Örnek.** $f(x) = \dfrac{|x - 2|}{x - 2} + x$ için $\lim\limits_{x \to 2} f(x)$ var mıdır?

$|x - 2|$, içi pozitifken kendisine, negatifken ters işaretlisine eşittir:

- $x > 2$ ise $|x - 2| = x - 2$ ve $\frac{|x - 2|}{x - 2} = 1$: $\lim\limits_{x \to 2^+} f(x) = 1 + 2 = 3$.
- $x < 2$ ise $|x - 2| = -(x - 2)$ ve $\frac{|x - 2|}{x - 2} = -1$: $\lim\limits_{x \to 2^-} f(x) = -1 + 2 = 1$.

$1 \neq 3$ olduğundan limit yoktur. Mutlak değerin içini $0$ yapan nokta, kuralın değiştiği **kritik noktadır**.

## Tarihten bir not

Limit, süreklilik, türev ve integral üzerine çalışan, bu kavramların bugün kullandığımız hesaplama yöntemlerini veren matematikçilerden biri Fransız **Augustin Louis Cauchy**'dir (1789–1857). Karmaşık fonksiyonlar teorisinin kurucularındandır; Cauchy–Schwarz eşitsizliği ve Cauchy dizisi gibi pek çok sonuç onun adıyla anılır.

![Augustin Louis Cauchy'nin 19. yüzyıldan kalma taş baskı portresi; altında imzası var.](gorsel/ayt-matematik/17-02-cauchy.jpg "Augustin Louis Cauchy (1789–1857). Bugün derste kullandığın limit dilinin kurucularından.")

## ÖSYM tuzakları

> **Parçalı fonksiyonda $x = a$ satırını limite katmak:** Kuralın değiştiği noktada $f(a)$ ayrı bir satırla verilse bile limit, yalnızca sol ve sağ kurallardan bulunur.

> **Yanlış parçayı seçmek:** $\lim\limits_{x \to 4}$ sorulan bir fonksiyonda $4$'ün hangi aralıkta olduğuna bak; $x \ge 3$ parçası $4$'ü kapsıyorsa öbür parça hiç kullanılmaz.

> **Paydanın limiti $0$ iken bölüm özelliğini kullanmak:** $\lim g(x) = 0$ ise $\frac{\lim f}{\lim g}$ yazılamaz.

> **Mutlak değeri kaldırırken işareti unutmak:** $x \to 2^-$ iken $|x - 2| = -(x - 2)$ olur. Seçeneklerde iki tarafı da $+$ alan cevap hep vardır.

> **Çift dereceli kökte koşulu atlamak:** $\sqrt{f(x)}$ için kökün içi ve limiti negatif olmamalıdır; $\log_b f(x)$ için ise limit pozitif olmalıdır.

## Kendini dene

### Soru 1
$$\lim_{x \to 2} \frac{x^2 + 1}{x - 3}$$

limitinin değeri kaçtır?

A) $-5$
B) $-1$
C) $1$
D) $3$
E) $5$

**Cevap:** A
**Çözüm:** Paydanın limiti $2 - 3 = -1 \neq 0$, bölüm özelliği kullanılır: $\frac{4 + 1}{-1} = -5$. Paydanın işaretini kaybeden $5$ bulur.

### Soru 2
$$\lim_{x \to -1} \left(\sqrt{x^2 + 8} + |x - 3|\right)$$

limitinin değeri kaçtır?

A) $4$
B) $5$
C) $6$
D) $7$
E) $8$

**Cevap:** D
**Çözüm:** $\sqrt{1 + 8} = 3$ ve $|-1 - 3| = |-4| = 4$. Toplam $3 + 4 = 7$. Mutlak değeri $|-1 - 3| = 2$ diye hesaplayan $5$ bulur.

### Soru 3
$$f(x) = \begin{cases} x + 2k, & x < 3 \\ x^2 - k, & x \ge 3 \end{cases}$$

fonksiyonunun $x = 3$'te limiti olduğuna göre $\lim\limits_{x \to 3} f(x)$ kaçtır?

A) $2$
B) $5$
C) $7$
D) $9$
E) $11$

**Cevap:** C
**Çözüm:** Soldan $3 + 2k$, sağdan $9 - k$. Eşitlikten $3k = 6$, $k = 2$. Limit $3 + 4 = 7$; kontrol: $9 - 2 = 7$. $2$, limit değil $k$'dır.

## Özet kartı

- Sabit: $\lim c = c$. Polinom: $\lim\limits_{x \to x_0} f(x) = f(x_0)$, doğrudan yerine koy.
- Toplam, fark, çarpım, sabitle çarpım limitleri ayrı ayrı alınır; bölümde paydanın limiti $0$ olmamalı.
- Kuvvet, tek kök, mutlak değer, $c^{f(x)}$: limit içeri girer. Çift kökte limit $\ge 0$, logaritmada limit $> 0$ olmalı.
- $\sin$, $\cos$ her yerde; $\tan$ ve $\cot$ tanımlı oldukları yerde yerine koyarak.
- Parçalı fonksiyon: nokta bir parçanın içindeyse o kural; kuralın değiştiği noktada sol ve sağ kuralı karşılaştır.
- Limit var deniyorsa sol limit $=$ sağ limit yaz, bilinmeyeni bul.

## Sonraki adım

Alıştırmaya geç (aşağıdaki düğme). Sonraki ders **Limitte Belirsizlik Durumları ve Uygulamaları**: yerine koyunca $\frac{0}{0}$ çıkan ifadeleri (Limit Kavramı dersindeki $\frac{x^2 - 4}{x - 2}$ gibi) çarpanlara ayırarak hesaplamayı öğreneceksin.
