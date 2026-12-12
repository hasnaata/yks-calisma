---
baslik: Doğru Denklemleri
ders: ayt-matematik
sure: 25 dk
kaynak: MEBİ Konu Özeti 749e28a668
guncelleme: 2026-12-12
---
# Doğru Denklemleri

<div class="giris" dir="rtl" lang="ar">

**الدرس ده عن إيه؟** عن معادلة الخط المستقيم (doğru denklemi): إزاي تكتبها من المعلومات اللي في السؤال.

- هتكتب المعادلة لو عندك الميل (eğim) ونقطة، أو لو عندك نقطتين.
- هتتعلم الصيغة اللي بتستخدم النقط اللي الخط بيقطع فيها المحاور (eksenler).
- هتعرف الخطوط الخاصة (özel doğrular): الخط الرأسي، والأفقي، والخط اللي بيعدّي بنقطة الأصل (orijin)، وإزاي تتأكد إن نقطة واقعة على الخط.

**ليه مهم؟** أغلب أسئلة الهندسة التحليلية في AYT بتبدأ إنك تكتب معادلة خط، وبعدها تحسب مساحة أو نقطة تقاطع.

خليك مع الأمثلة المحلولة خطوة بخطوة، وراجع الإشارات كويس.

</div>

**Bu dersin sonunda:** eğimi ve bir noktası, iki noktası ya da eksenleri kestiği noktaları verilen doğrunun denklemini yazabilecek, bir noktanın doğru üzerinde olup olmadığına karar verebileceksin.

> **AYT'de yeri:** "$A$ ve $B$ noktalarından geçen doğrunun denklemi nedir?", "eksenleri ... noktalarında kesen doğru", "$A(2, k)$ noktası doğru üzerinde ise $k$ kaçtır?" gibi doğrudan sorular ile doğru denklemi yazıp alan, kesim noktası ya da günlük hayat durumu (yay, taksi, depo) hesaplatan sorular gelir. Neredeyse her analitik geometri sorusunun bir adımı doğru denklemi yazmaktır.

## Önce hatırla

<details><summary>Doğrunun eğiminden: $2x - 5y + 1 = 0$ doğrusunun eğimi kaçtır?</summary>
$m = -\frac{a}{b} = -\frac{2}{-5} = \frac{2}{5}$. Kontrol: $5y = 2x + 1$, $y = \frac{2}{5}x + \frac{1}{5}$.
</details>

<details><summary>Doğrunun eğiminden: $A(2, 3)$ ve $B(6, k)$ noktalarından geçen doğrunun eğim açısı $45^\circ$ ise $k$ kaçtır?</summary>
$m = \tan 45^\circ = 1$. $\frac{k - 3}{6 - 2} = 1$ ise $k = 7$.
</details>

## Eğimi ve bir noktası bilinen doğru

**Örnek.** Eğimi $-2$ olan ve $A(3, 1)$ noktasından geçen doğrunun denklemini yazalım.

Doğrunun üzerinde herhangi bir nokta alalım: $P(x, y)$. $A$ ile $P$ arasındaki eğim de $-2$ olmalı:

$$\frac{y - 1}{x - 3} = -2 \quad\Rightarrow\quad y - 1 = -2(x - 3) \quad\Rightarrow\quad y = -2x + 7$$

Aynı doğru $2x + y - 7 = 0$ diye de yazılabilir. Kontrol: $x = 3$ için $y = -6 + 7 = 1$.

![Koordinat düzleminde yükselen d doğrusu. Üzerinde mavi A(x₁, y₁) ve kırmızı P(x, y) noktaları. A'dan sağa x − x₁, oradan P'ye y − y₁ uzunluğunda sarı kesikli kenarlı boyalı dik üçgen.](gorsel/ayt-matematik/22-05-nokta-egim.svg "P doğru üzerinde nerede olursa olsun, dikey kenarın yatay kenara oranı hep m'dir.")

**Kural.** Eğimi $m$ olan ve $A(x_1, y_1)$ noktasından geçen doğrunun denklemi:

$$y - y_1 = m(x - x_1)$$

**Örnek 2 (açı ile).** Eğim açısı $120^\circ$ olan ve $A(0, 4)$ noktasından geçen doğru: $m = \tan 120^\circ = -\sqrt{3}$.

$$y - 4 = -\sqrt{3}(x - 0) \quad\Rightarrow\quad y = -\sqrt{3}\,x + 4$$

> **Dikkat:** Noktanın koordinatı negatifse parantezi doğru aç. $A(-2, 5)$ için $x - x_1 = x - (-2) = x + 2$ olur.

## İki noktası bilinen doğru

**Örnek.** $A(-1, 5)$ ve $B(3, -3)$ noktalarından geçen doğrunun denklemi.

Önce eğim: $m = \frac{-3 - 5}{3 - (-1)} = \frac{-8}{4} = -2$. Sonra $A$ noktasıyla:

$$y - 5 = -2(x + 1) \quad\Rightarrow\quad y = -2x + 3$$

Kontrol için **öbür noktayı** yerine koy: $B$ için $-2 \cdot 3 + 3 = -3$. Doğru.

**Kural.** $A(x_1, y_1)$ ve $B(x_2, y_2)$ noktalarından geçen doğrunun denklemi:

$$\frac{y - y_1}{x - x_1} = \frac{y_2 - y_1}{x_2 - x_1}$$

Sağ taraf, $AB$'nin eğimidir; yani bu formül "önce eğimi bul, sonra noktası ve eğimi bilinen doğruyu yaz" demektir.

![Karar şeması: Ne biliniyor? Eğim ve bir nokta biliniyorsa doğrudan y − y₁ = m(x − x₁). İki nokta biliniyorsa önce eğimi bul, m = Δy / Δx, sonra aynı formül. Eksenleri kestiği noktalar biliniyorsa x/a + y/b = 1.](gorsel/ayt-matematik/22-05-hangi.svg "Üç yol var; ikisi aynı formülde buluşur.")

## Eksenleri kestiği noktaları bilinen doğru

**Örnek.** Bir doğru x eksenini $(6, 0)$, y eksenini $(0, -4)$ noktasında kesiyor.

$$\frac{x}{6} + \frac{y}{-4} = 1$$

İki tarafı $12$ ile çarpalım: $2x - 3y = 12$. Kontrol: $(6, 0)$ için $12 - 0 = 12$; $(0, -4)$ için $0 + 12 = 12$.

![Koordinat düzleminde yükselen mavi doğru. x eksenini (6, 0), y eksenini (0, −4) noktasında kesiyor. Üstte x/6 + y/(−4) = 1 yazıyor.](gorsel/ayt-matematik/22-05-eksen-kesen.svg "x'in altına x eksenini kestiği değeri, y'nin altına y eksenini kestiği değeri işaretiyle yaz.")

**Kural.** Eksenleri $(a, 0)$ ve $(0, b)$ noktalarında kesen doğrunun denklemi ($a \ne 0$, $b \ne 0$):

$$\frac{x}{a} + \frac{y}{b} = 1$$

**Ters yönde kullanım.** $3x + 5y = 15$ doğrusunun eksenleri nerede kestiğini bulmak için iki tarafı $15$'e böl: $\frac{x}{5} + \frac{y}{3} = 1$. Doğru x eksenini $(5, 0)$, y eksenini $(0, 3)$ noktasında keser. Eksenlerle oluşturduğu dik üçgenin alanı $\frac{5 \cdot 3}{2} = 7{,}5$ birimkaredir.

> **Dikkat:** Sağ taraf $1$ olmadan bu biçim kullanılmaz. $\frac{x}{5} + \frac{y}{3} = 2$ yazılırsa doğru eksenleri $5$ ve $3$'te kesmez; önce iki tarafı $2$'ye bölmek gerekir.

## Özel doğrular

**Örnek.** $A(-4, 7)$ noktasından geçen

- x eksenine paralel (yatay) doğru üzerindeki her noktanın ordinatı $7$'dir: $y = 7$.
- y eksenine paralel (dikey) doğru üzerindeki her noktanın apsisi $-4$'tür: $x = -4$.

![Üç küçük koordinat düzlemi. Birincide x eksenini a noktasında dik kesen kırmızı dikey doğru, başlığı x = a. İkincide y eksenini b noktasında dik kesen sarı yatay doğru, başlığı y = b. Üçüncüde orijinden geçen mavi eğik doğru, başlığı y = mx.](gorsel/ayt-matematik/22-05-ozel.svg "Dikey doğruda x sabit, yatay doğruda y sabittir. Orijinden geçen doğrunun denkleminde sabit terim yoktur.")

| Doğru | Denklemi | Eğimi |
|---|---|---|
| x eksenini $(a, 0)$'da dik kesen (y eksenine paralel) | $x = a$ | tanımsız |
| y eksenini $(0, b)$'de dik kesen (x eksenine paralel) | $y = b$ | $0$ |
| Orijinden geçen, eğimi $m$ olan | $y = mx$ | $m$ |
| x ekseninin kendisi | $y = 0$ | $0$ |
| y ekseninin kendisi | $x = 0$ | tanımsız |
| Birinci ve üçüncü bölgenin açıortayı | $y = x$ | $1$ |
| İkinci ve dördüncü bölgenin açıortayı | $y = -x$ | $-1$ |

$y = mx$ doğrusu orijinden geçer, çünkü $x = 0$ için $y = 0$ olur. Tersine, $y = mx + n$ doğrusunda $n \ne 0$ ise doğru orijinden geçmez.

## Nokta doğru üzerinde mi?

**Örnek 1.** $A(2, k)$ noktası $3x - 2y + 4 = 0$ doğrusu üzerindeyse $k$ kaçtır?

Doğru üzerindeki nokta denklemi **sağlar**: $3 \cdot 2 - 2k + 4 = 0$, $10 = 2k$, $k = 5$.

**Örnek 2.** $ax + 3y - 6 = 0$ doğrusu $(3, -1)$ noktasından geçiyorsa: $3a - 3 - 6 = 0$, $a = 3$. Doğru $3x + 3y - 6 = 0$, yani $x + y = 2$ olur.

**Kural.** $A(x_1, y_1)$ noktası $ax + by + c = 0$ doğrusunun üzerindeyse $a x_1 + b y_1 + c = 0$ olur. Eşitlik sağlanmıyorsa nokta doğrunun üzerinde değildir.

## ÖSYM tuzakları

> **Parantezde işaret kaybı:** $A(-1, 2)$ ve $m = 3$ için $y - 2 = 3(x + 1)$ yazılır. $3(x - 1)$ yazan $y = 3x - 1$ bulur; doğru cevap $y = 3x + 5$'tir.

> **Kontrolü aynı noktayla yapmak:** İki noktalı soruda denklemi bir noktayla kurduysan **öbür noktayla** kontrol et. Aynı noktayla yapılan kontrol, eğim hatasını yakalamaz.

> **Eksen kesimlerinde işareti atlamak:** y eksenini $-4$'te kesen doğru için $\frac{y}{-4}$ yazılır. $\frac{y}{4}$ yazan, x eksenine göre simetrik olan başka bir doğruyu bulur.

> **$x = a$ ile $y = b$'yi karıştırmak:** "x eksenine paralel" doğruda $y$ sabittir ($y = b$). Paralel olduğu eksenin harfini denkleme yazmak yaygın bir hatadır.

> **Sağ taraf 1 değilken eksen kesimlerini okumak:** $2x + 3y = 12$ doğrusu eksenleri $2$ ve $3$'te değil, $6$ ve $4$'te keser ($\frac{x}{6} + \frac{y}{4} = 1$).

## Kendini dene

### Soru 1
Eğim açısı $45^\circ$ olan ve $A(3, -1)$ noktasından geçen doğrunun denklemi aşağıdakilerden hangisidir?

A) $y = x - 4$
B) $y = x + 2$
C) $y = x + 4$
D) $y = -x + 2$
E) $y = -x - 4$

**Cevap:** A
**Çözüm:** $m = \tan 45^\circ = 1$. $y - (-1) = 1(x - 3)$, yani $y = x - 4$. Kontrol: $3 - 4 = -1$. $y = x + 2$, $(x - 3)$ yerine $(x + 3)$ yazanın; $y = -x + 2$, eğimi $-1$ alanın cevabıdır.

### Soru 2
$A(1, 3)$ ve $B(3, 7)$ noktalarından geçen doğru aşağıdaki noktalardan hangisinden de geçer?

A) $(-1, 1)$
B) $(0, 2)$
C) $(2, 6)$
D) $(4, 9)$
E) $(5, 12)$

**Cevap:** D
**Çözüm:** $m = \frac{7 - 3}{3 - 1} = 2$; $y - 3 = 2(x - 1)$, yani $y = 2x + 1$. $(4, 9)$ için $2 \cdot 4 + 1 = 9$, sağlar. Öbür noktalarda $2x + 1$ değeri sırasıyla $-1$, $1$, $5$, $11$ olur; hiçbiri verilen ordinata eşit değildir.

### Soru 3
Eğimi $-\frac{1}{2}$ olan ve x eksenini $4$ noktasında kesen doğru y eksenini hangi ordinatta keser?

A) $-4$
B) $-2$
C) $2$
D) $4$
E) $8$

**Cevap:** C
**Çözüm:** Doğru $(4, 0)$ noktasından geçer: $y - 0 = -\frac{1}{2}(x - 4)$, yani $y = -\frac{1}{2}x + 2$; $x = 0$ için $y = 2$. $-2$, $(x - 4)$ yerine $(x + 4)$ yazanın; $8$, eğimi $-2$ alanın cevabıdır.

## Özet kartı

- Eğim ve nokta: $y - y_1 = m(x - x_1)$.
- İki nokta: önce $m = \frac{y_2 - y_1}{x_2 - x_1}$, sonra aynı formül; öbür noktayla kontrol et.
- Eksenleri $(a, 0)$ ve $(0, b)$'de kesen doğru: $\frac{x}{a} + \frac{y}{b} = 1$ (sağ taraf $1$ olmalı).
- $x = a$ dikey (y eksenine paralel), $y = b$ yatay (x eksenine paralel).
- Orijinden geçen doğru $y = mx$; açıortaylar $y = x$ ve $y = -x$.
- Doğru üzerindeki nokta denklemi sağlar: koordinatları yerine koy.

## Sonraki adım

Alıştırmaya geç (aşağıdaki düğme). Sonraki ders **Doğrunun Grafiği, Doğruların Birbirlerine Göre Durumları**: denklemi verilen doğruyu eksenleri kestiği iki noktadan çizecek, iki doğrunun paralel, çakışık ya da kesişen olduğuna eğimlerine bakarak karar vereceksin.
