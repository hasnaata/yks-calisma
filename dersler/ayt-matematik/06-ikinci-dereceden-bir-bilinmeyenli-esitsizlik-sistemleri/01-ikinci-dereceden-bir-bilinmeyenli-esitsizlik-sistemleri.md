---
baslik: İkinci Dereceden Bir Bilinmeyenli Eşitsizlik Sistemleri
ders: ayt-matematik
sure: 20 dk
kaynak: MEBİ Konu Özeti b7c9ce5f6e
guncelleme: 2026-12-12
---
# İkinci Dereceden Bir Bilinmeyenli Eşitsizlik Sistemleri

<div class="giris" dir="rtl" lang="ar">

**الدرس ده عن إيه؟** عن نظام المتباينات (eşitsizlik sistemi): لما يكون عندك متباينتين أو أكتر لازم يتحققوا مع بعض في نفس الوقت، وواحدة منهم على الأقل من الدرجة التانية.

- هتحل كل متباينة لوحدها، وبعدين تاخد الجزء المشترك بينهم، يعني التقاطع (kesişim).
- هتتعلم تعمل جدول إشارات مشترك (ortak işaret tablosu) لكل الجذور (kökler) على خط أعداد (sayı doğrusu) واحد.
- هتعرف تتعامل مع أطراف الفترة (uç noktalar)، إمتى تبقى داخلة وإمتى لأ، ومع المتباينة اللي إشارتها ثابتة لأن مالهاش جذور، ومع النظام اللي حله فاضي.

**ليه مهم؟** أسئلة زي «مجموعة الحل إيه؟» و«كام عدد صحيح بيحقق النظام؟» بتيجي في AYT، وساعات النظام بيتدي على شكل رسمة.

لو فاكر جدول الإشارات من الدرس اللي فات، الدرس ده هيبقى سهل عليك.

</div>

**Bu dersin sonunda:** en az biri ikinci dereceden olan iki eşitsizliğin oluşturduğu bir sistemin çözüm kümesini ortak işaret tablosuyla bulabilecek, uç noktaların dahil olup olmadığına karar verebilecek ve çözüm kümesindeki tam sayıları sayabileceksin.

> **AYT'de yeri:** "$x^2 - 2x - 15 < 0$ ve $x + 1 \ge 0$ sisteminin çözüm kümesi nedir?", "$-2 < x^2 - 3x \le 4$ eşitsizliğini sağlayan kaç tam sayı vardır?" gibi doğrudan sorular ile iki fonksiyonun grafiği verilip "$f(x) < 0$ ve $g(x) \ge 0$ koşullarını birlikte sağlayan $x$ değerleri" sorulur. Bazen çözüm kümesi verilir, içindeki bir katsayı istenir.

## Önce hatırla

<details><summary>Çarpım biçimindeki eşitsizliklerden: $(x - 1)(x^2 - 4) \ge 0$ eşitsizliğinin çözüm kümesi nedir?</summary>
Kökler $1$, $-2$ ve $2$. En büyük dereceli terimlerin katsayıları $1$ ve $1$, çarpımları pozitif: tablonun en sağı $+$. Sağdan sola işaretler $+, -, +, -$ olur. $\ge 0$ istendiği için artı aralıklar ve kökler alınır: $[-2, 1] \cup [2, \infty)$.
</details>

<details><summary>Bölüm biçimindeki eşitsizliklerden: $\dfrac{x - 2}{x + 3} < 0$ eşitsizliğinin çözüm kümesi nedir?</summary>
Kökler $2$ (pay) ve $-3$ (payda). En sağ $+$, sonra $-$, sonra $+$. Negatif aralık $(-3, 2)$. Paydanın kökü $-3$ hiçbir zaman çözüme girmez; burada eşitsizlik kesin olduğu için $2$ de girmez.
</details>

## Eşitsizlik sistemi nedir?

**Örnek.** Bir sayı hem $x^2 - 4x - 5 \le 0$ hem de $2x - 6 > 0$ koşulunu sağlıyor. Bu sayılar hangileridir?

İki koşulu ayrı ayrı çöz:

- $x^2 - 4x - 5 = (x - 5)(x + 1)$; kökler $-1$ ve $5$. Kollar yukarı (baş katsayı pozitif), kökler arası negatif: $-1 \le x \le 5$.
- $2x - 6 > 0$ ise $x > 3$.

İkisini birlikte sağlayanlar, iki kümenin **ortak** kısmıdır: $3 < x \le 5$, yani $(3, 5]$.

**Kural.** İki ya da daha fazla eşitsizliğin birlikte yazılmasıyla oluşan yapıya **eşitsizlik sistemi** denir. Sistemdeki **bütün** eşitsizlikleri sağlayan değerlerin kümesi, sistemin **çözüm kümesidir**. Bu küme, tek tek çözüm kümelerinin **kesişimidir**:

$$Ç = Ç_1 \cap Ç_2$$

İkinci dereceden bir bilinmeyenli eşitsizlik sisteminde eşitsizliklerden **en az biri** ikinci derecedendir; diğeri birinci ya da ikinci dereceden olabilir. Sistem şöyle yazılır:

$$\begin{cases} f(x) < 0 \\ g(x) > 0 \end{cases} \qquad \begin{cases} f(x) \ge 0 \\ g(x) \le 0 \end{cases} \qquad \dots$$

Süslü parantez "ve" demektir. "Ya da" bağlacıyla verilen iki eşitsizlikte kesişim değil **birleşim** alınır; bu bir sistem değildir.

## Ortak işaret tablosu

**Örnek.** $\begin{cases} x^2 + x - 6 > 0 \\ x^2 - 5x - 14 \le 0 \end{cases}$ sisteminin çözüm kümesini bulalım.

1. Kökleri bul: $x^2 + x - 6 = (x + 3)(x - 2)$, kökler $-3$ ve $2$. $x^2 - 5x - 14 = (x - 7)(x + 2)$, kökler $-2$ ve $7$.
2. Dört kökü **tek** bir sayı doğrusuna sırayla yerleştir: $-3 < -2 < 2 < 7$.
3. Her eşitsizlik için ayrı bir satırda işaret yaz. İki ifadede de baş katsayı pozitif: her satırın en sağı $+$, kendi köklerinde işaret değişir.

| $x$ | $(-\infty, -3)$ | $(-3, -2)$ | $(-2, 2)$ | $(2, 7)$ | $(7, \infty)$ |
|---|---|---|---|---|---|
| $x^2 + x - 6$ | $+$ | $-$ | $-$ | $+$ | $+$ |
| $x^2 - 5x - 14$ | $+$ | $+$ | $-$ | $-$ | $+$ |

4. Birinci satırda $+$, ikinci satırda $-$ ya da $0$ istenen aralığı seç. Bu yalnızca $(2, 7)$ aralığıdır.
5. Uç noktaları denetle: $x = 2$ birinci ifadeyi $0$ yapar, ama birinci eşitsizlik **kesin** ($> 0$): $2$ dahil değil. $x = 7$ ikinci ifadeyi $0$ yapar, ikinci eşitsizlik $\le 0$: $7$ dahil. Bu arada $7$ birinci eşitsizliği de sağlar ($49 + 7 - 6 = 50 > 0$).

$$Ç = (2, 7]$$

![Üç sayı doğrusu alt alta. Birincide −3'ün solu ve 2'nin sağı mavi, −3 ve 2 içi boş noktalı. İkincide −2 ile 7 arası yeşil, iki uç dolu. Üçüncüde 2 ile 7 arası kırmızı; 2 içi boş, 7 dolu. 2 ve 7'den aşağı kesikli çizgiler iniyor.](gorsel/ayt-matematik/06-01-kesisim.svg "Kesişim, iki rengin üst üste geldiği yerdir. 2 birinci satırda içi boş olduğu için kesişimde de içi boştur.")

Bu sistemi sağlayan tam sayılar $3, 4, 5, 6, 7$: **5 tane**.

**Kural.** Sistem çözülürken bütün eşitsizliklerin kökleri tek bir sayı doğrusuna dizilir, her eşitsizliğin işareti ayrı bir satıra yazılır (**ortak işaret tablosu**). Çözüm kümesi, her satırda istenen işaretin bulunduğu aralıklardır. Bir uç nokta, ancak **bütün** eşitsizlikleri sağlıyorsa çözüme girer.

![Akış şeması: eşitsizlik sistemi; her eşitsizliği sıfıra göre düzenle; bütün kökleri sayı doğrusuna diz; her satırın işaretini yaz; istenen işaretleri satır satır seç; ortak aralığı al, kesişim; uç noktaları tek tek denetle.](gorsel/ayt-matematik/06-01-adimlar.svg "Son adım en çok unutulandır: bir uç nokta bir satırda dahil, öbüründe hariç olabilir.")

## İki taraflı eşitsizlik bir sistemdir

**Örnek.** $-4 < x^2 - 5x \le 6$ eşitsizliğini sağlayan tam sayıları bulalım.

Bu yazılış, iki eşitsizliğin birlikte sağlanması demektir:

$$\begin{cases} x^2 - 5x > -4 \\ x^2 - 5x \le 6 \end{cases} \quad\Rightarrow\quad \begin{cases} x^2 - 5x + 4 > 0 \\ x^2 - 5x - 6 \le 0 \end{cases}$$

- $(x - 1)(x - 4) > 0$: $x < 1$ ya da $x > 4$.
- $(x - 6)(x + 1) \le 0$: $-1 \le x \le 6$.

| $x$ | $(-\infty, -1)$ | $(-1, 1)$ | $(1, 4)$ | $(4, 6)$ | $(6, \infty)$ |
|---|---|---|---|---|---|
| $x^2 - 5x + 4$ | $+$ | $+$ | $-$ | $+$ | $+$ |
| $x^2 - 5x - 6$ | $+$ | $-$ | $-$ | $-$ | $+$ |

Birinci satır $+$, ikinci satır $-$ (ya da $0$): $(-1, 1)$ ve $(4, 6)$ aralıkları. Uçlar: $-1$ ve $6$ ikinci ifadeyi $0$ yapar ve dahildir; $1$ ve $4$ birinci ifadeyi $0$ yapar ve kesin eşitsizlik yüzünden hariçtir.

$$Ç = [-1, 1) \cup (4, 6]$$

Tam sayılar $-1, 0, 5, 6$: **4 tane**. Kontrol: $x = 0$ için $0 - 0 = 0$, gerçekten $-4 < 0 \le 6$.

**Kural.** $a < f(x) < b$ biçimindeki eşitsizlik, $f(x) > a$ ve $f(x) < b$ sistemidir. İki parçayı ayrı ayrı sıfıra göre düzenle, sonra kesişimi al. Çözüm kümesi çoğu zaman **iki ayrı aralıktan** oluşur; aradaki boşluğu atlama.

## Bölüm içeren sistem

**Örnek.** $\begin{cases} \dfrac{x - 3}{x + 1} \ge 0 \\ x^2 - 16 < 0 \end{cases}$ sisteminin çözüm kümesini bulalım.

| $x$ | $(-\infty, -4)$ | $(-4, -1)$ | $(-1, 3)$ | $(3, 4)$ | $(4, \infty)$ |
|---|---|---|---|---|---|
| $\dfrac{x - 3}{x + 1}$ | $+$ | $+$ | $-$ | $+$ | $+$ |
| $x^2 - 16$ | $+$ | $-$ | $-$ | $-$ | $+$ |

Birinci satır $+$ ya da $0$, ikinci satır $-$: $(-4, -1)$ ve $(3, 4)$. Uçlar: $-1$ paydayı sıfır yaptığı için **asla** dahil değil; $3$ payı sıfır yapar ve $\ge 0$ olduğu için dahil; $-4$ ve $4$ kesin eşitsizlik yüzünden hariç.

$$Ç = (-4, -1) \cup [3, 4)$$

## Kökü olmayan ifade: işareti sabit

**Örnek.** $\begin{cases} x^2 + x + 3 > 0 \\ x^2 - 9 \le 0 \end{cases}$

$x^2 + x + 3$ için $\Delta = 1 - 12 = -11 < 0$. Kökü yok, baş katsayı pozitif: ifade **her** $x$ için pozitiftir. Birinci eşitsizlik bütün gerçek sayılarda sağlanır, sisteme bir kısıt getirmez. Çözüm kümesi ikinciden gelir: $Ç = [-3, 3]$.

Eşitsizlik $x^2 + x + 3 < 0$ olsaydı hiçbir $x$ onu sağlamazdı; çözüm kümesi boş küme olurdu ve sistemin çözüm kümesi de $\varnothing$ olurdu.

**Kural.** $\Delta < 0$ ise ifadenin işareti baş katsayının işaretiyle aynıdır. Doğru yöndeki eşitsizlik $\mathbb{R}$'yi, ters yöndeki $\varnothing$'yi verir. Kesişimde $\mathbb{R}$ sonucu değiştirmez, $\varnothing$ sonucu boş yapar.

## Grafikten sistem okumak

**Örnek.** $f(x) = x^2 - 2x - 3$ ve $g(x) = -x^2 + 4$ fonksiyonlarının grafikleri aşağıdadır. $f(x) < 0$ ve $g(x) > 0$ koşullarını birlikte sağlayan $x$ değerlerini bulalım.

![Koordinat düzleminde iki parabol. Mavi y = f(x) kolları yukarı, x eksenini −1 ve 3'te kesiyor. Yeşil y = g(x) kolları aşağı, x eksenini −2 ve 2'de kesiyor. x ekseninde −1 ile 2 arası kırmızıyla taranmış, altında f < 0 ve g > 0 yazıyor.](gorsel/ayt-matematik/06-01-grafik.svg "Mavinin x ekseninin altında, yeşilin üstünde olduğu x değerlerine bak.")

- $f(x) < 0$: mavi grafik x ekseninin **altında**, yani $-1 < x < 3$.
- $g(x) > 0$: yeşil grafik x ekseninin **üstünde**, yani $-2 < x < 2$.

İkisi birlikte: $Ç = (-1, 2)$. İki grafiğin birbirini kestiği noktalar bu soruda önemli değildir; bakılan şey her grafiğin **x eksenine göre** konumudur.

**Kural.** Grafik verilen sistemde her fonksiyonun x eksenini kestiği yerleri oku, "eksenin üstü pozitif, altı negatif" kuralıyla her eşitsizliği ayrı çöz, sonra kesiştir.

## ÖSYM tuzakları

> **Kesişim yerine birleşim almak:** Sistem "ve" demektir. $x > 2$ ile $-2 \le x \le 7$ sisteminin çözümü $(2, 7]$'dir, $[-2, \infty)$ değil.

> **Uç noktayı tek satıra göre karara bağlamak:** Bir kök bir eşitsizlikte dahil, öbüründe hariç olabilir. Uç nokta ancak bütün eşitsizlikleri sağlıyorsa çözüme girer.

> **İki taraflı eşitsizlikte tek parçayı çözmek:** $-4 < x^2 - 5x \le 6$ için yalnız $x^2 - 5x - 6 \le 0$ çözülürse $[-1, 6]$ bulunur ve $8$ tam sayı sayılır; doğrusu $4$'tür.

> **Paydanın kökünü dahil etmek:** $\frac{x - 3}{x + 1} \ge 0$ satırında $-1$, $\ge$ işaretine rağmen çözüme girmez.

> **Grafikte kesişim noktasına bakmak:** $f(x) < 0$ ve $g(x) > 0$ sorusunda iki eğrinin kesiştiği nokta değil, her eğrinin x eksenini kestiği noktalar kullanılır. $f(x) < g(x)$ sorulsaydı eğrilerin kesişimine bakılırdı.

## Kendini dene

### Soru 1
$\begin{cases} x^2 - 9 < 0 \\ x + 1 \ge 0 \end{cases}$ sisteminin çözüm kümesi aşağıdakilerden hangisidir?

A) $(-3, -1]$
B) $[-1, 3)$
C) $(-1, 3)$
D) $[-1, 3]$
E) $(-3, 3)$

**Cevap:** B
**Çözüm:** $x^2 - 9 < 0$ ise $-3 < x < 3$; $x + 1 \ge 0$ ise $x \ge -1$. Kesişim $-1 \le x < 3$. $-1$ ikinci eşitsizlikte eşitlikle sağlandığı için dahil, $3$ birinci eşitsizlik kesin olduğu için hariçtir. E yalnızca birinci eşitsizliğin çözümüdür.

### Soru 2
$\begin{cases} x^2 - 2x - 8 \le 0 \\ x^2 - 1 > 0 \end{cases}$ sistemini sağlayan kaç tam sayı vardır?

A) $2$
B) $3$
C) $4$
D) $5$
E) $6$

**Cevap:** C
**Çözüm:** Birincisi $(x - 4)(x + 2) \le 0$, yani $[-2, 4]$. İkincisi $x < -1$ ya da $x > 1$. Kesişim $[-2, -1) \cup (1, 4]$; tam sayılar $-2, 2, 3, 4$. $-1$ ve $1$ ikinci eşitsizliği sağlamaz; onları sayan $6$ bulur. Sol parçayı ($-2$) unutan $3$ bulur.

### Soru 3
$\begin{cases} x^2 + 2x + 5 < 0 \\ x^2 - 4 \le 0 \end{cases}$ sisteminin çözüm kümesi aşağıdakilerden hangisidir?

A) $[-2, 2]$
B) $(-\infty, -2]$
C) $[2, \infty)$
D) $\mathbb{R}$
E) $\varnothing$

**Cevap:** E
**Çözüm:** $x^2 + 2x + 5$ için $\Delta = 4 - 20 = -16 < 0$ ve baş katsayı pozitif: ifade her zaman pozitiftir, negatif olamaz. Birinci eşitsizliğin çözüm kümesi boş olduğu için kesişim de boştur. A, birinci eşitsizliği "her zaman sağlanır" sanan birinin cevabıdır.

## Özet kartı

- Eşitsizlik sistemi "ve" demektir: çözüm kümesi, tek tek çözüm kümelerinin **kesişimi**.
- Bütün kökleri tek bir sayı doğrusuna diz, her eşitsizliği ayrı satırda işaretle (ortak işaret tablosu).
- Uç nokta ancak bütün eşitsizlikleri sağlıyorsa dahildir; paydanın kökü hiç dahil olmaz.
- $a < f(x) < b$ iki eşitsizliktir: $f(x) > a$ ve $f(x) < b$; sonuç çoğu zaman iki parçalı.
- $\Delta < 0$ olan ifadenin işareti sabittir: eşitsizlik ya $\mathbb{R}$ ya $\varnothing$ verir.
- Grafikte $f(x) > 0$ eksenin üstü, $f(x) < 0$ eksenin altıdır.

## Sonraki adım

Alıştırmaya geç (aşağıdaki düğme). Sonraki ders **Koşullu Olasılık**: cebirden olasılığa geçiyoruz. Bugün iki koşulu birlikte sağlayan değerleri, yani bir kesişimi aradın; koşullu olasılıkta da iki olayın kesişimi $A \cap B$ temel rol oynayacak.
