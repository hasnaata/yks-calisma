---
baslik: Limitte Belirsizlik Durumları ve Uygulamaları
ders: ayt-matematik
sure: 25 dk
kaynak: MEBİ Konu Özeti fa08b557cd
guncelleme: 2026-12-12
---
# Limitte Belirsizlik Durumları ve Uygulamaları

<div class="giris" dir="rtl" lang="ar">

**الدرس ده عن إيه؟** عن الحالة اللي لما تعوّض فيها في النهاية (limit) يطلعلك صفر على صفر، ودي اسمها عدم التعيين (belirsizlik).

- هتعرف ليه صفر على صفر مش معناها إن النهاية مش موجودة، ولا إنها صفر.
- هتتعلم تحلل البسط والمقام لعوامل (çarpanlara ayırma) وتختصر العامل المشترك، أو تضرب في المرافق (eşlenik) لو فيه جذر.
- هتشوف بالرسم إن الدالة الكسرية (rasyonel fonksiyon) والدالة اللي بعد الاختصار شبه بعض بالظبط، إلا في نقطة واحدة بس.

**ليه مهم؟** أغلب أسئلة النهايات في AYT بتيجي صفر على صفر، وكمان أسئلة «لو النهاية موجودة، المجهول قيمته كام؟» مبنية على الدرس ده.

خطوة خطوة، وكل قاعدة قبلها مثال محلول.

</div>

**Bu dersin sonunda:** yerine yazınca $\frac{0}{0}$ çıkan bir limiti çarpanlara ayırarak ya da eşlenikle çarparak hesaplayabilecek ve "limit var olduğuna göre $a$ kaçtır?" sorusunu çözebileceksin.

> **AYT'de yeri:** Limit sorularının çoğu $\frac{0}{0}$ belirsizliğidir: "$\lim\limits_{x \to 3} \frac{x^2 - 9}{x^2 - 3x}$ kaçtır?", "limit bir gerçek sayı olduğuna göre $a + b$ kaçtır?" ya da grafiği bir noktası boş verilen fonksiyonun limiti. Türev konusunda da her türev tanımı bu belirsizliğe dayanır.

## Önce hatırla

<details><summary>Limit özelliklerinden: $\lim\limits_{x \to 2} (x^2 + 3x - 1)$ kaçtır?</summary>
Polinomun her noktadaki limiti, o noktadaki değeridir: $2^2 + 3 \cdot 2 - 1 = 9$.
</details>

<details><summary>Parçalı fonksiyonlardan: $f(x) = 2x + 1$ ($x < 1$ ise), $f(x) = x + 2$ ($x \ge 1$ ise). $\lim\limits_{x \to 1} f(x)$ var mıdır?</summary>
Soldan limit $2 \cdot 1 + 1 = 3$, sağdan limit $1 + 2 = 3$. İkisi eşit, limit vardır ve $3$'tür.
</details>

## Yerine yazınca $\frac{0}{0}$ çıkarsa

**Örnek.** $\lim\limits_{x \to 3} \dfrac{x^2 - 9}{x - 3}$ limitini bulalım.

$x = 3$ yazınca pay $9 - 9 = 0$, payda $3 - 3 = 0$ olur: $\frac{0}{0}$. Bu bir sayı değildir; fonksiyon $x = 3$'te tanımsızdır. Ama limit, $3$'teki değerle değil, $3$'e **yakın** değerlerle ilgilenir. Yakın değerleri deneyelim:

| $x$ | $2{,}9$ | $2{,}99$ | $3{,}01$ | $3{,}1$ |
|---|---|---|---|---|
| $\frac{x^2 - 9}{x - 3}$ | $5{,}9$ | $5{,}99$ | $6{,}01$ | $6{,}1$ |

Değerler $6$'ya yaklaşıyor. Bunu hesapla da görelim: $x \ne 3$ iken $x - 3 \ne 0$ olduğundan sadeleştirebiliriz.

$$\lim_{x \to 3} \frac{(x - 3)(x + 3)}{x - 3} = \lim_{x \to 3} (x + 3) = 6$$

**Kural.** $\lim\limits_{x \to a} f(x) = 0$ ve $\lim\limits_{x \to a} g(x) = 0$ ise $\lim\limits_{x \to a} \dfrac{f(x)}{g(x)}$ limitinde $\frac{0}{0}$ **belirsizliği** vardır.

- $f(a) = 0$ ve $g(a) = 0$ olduğundan pay da payda da $(x - a)$ çarpanını içerir.
- Pay ve payda çarpanlarına ayrılır, ortak $(x - a)$ çarpanı sadeleştirilir, sonra yeniden $x = a$ yazılır.
- $\frac{0}{0}$ "limit yok" ya da "limit $0$" demek **değildir**; yalnızca "henüz bilinmiyor" demektir.

![Karar şeması: x = a yerine yaz. Sonuç bir sayıysa limit bu sayı. Sonuç 0/0 ise belirsizlik var; polinomsa çarpanlara ayır, köklüyse eşlenikle çarp; (x − a) çarpanını sadeleştir ve yeniden x = a yaz.](gorsel/ayt-matematik/17-03-adimlar.svg "Her limit sorusunda önce yerine yaz. Yalnızca 0/0 çıkarsa sadeleştirme yoluna gir.")

### Çarpanlara ayırma örnekleri

Kullanacağın özdeşlikler: $a^2 - b^2 = (a - b)(a + b)$, $a^3 - b^3 = (a - b)(a^2 + ab + b^2)$, $a^3 + b^3 = (a + b)(a^2 - ab + b^2)$ ve $x^2 + bx + c$ üç terimlilerinin ayrılışı.

**Örnek 1.** $\lim\limits_{x \to 1} \dfrac{x^2 + 2x - 3}{x^2 - 1}$: yerine yazınca $\frac{0}{0}$.

$$\lim_{x \to 1} \frac{(x - 1)(x + 3)}{(x - 1)(x + 1)} = \lim_{x \to 1} \frac{x + 3}{x + 1} = \frac{4}{2} = 2$$

**Örnek 2.** $\lim\limits_{x \to -2} \dfrac{x^3 + 8}{x^2 + x - 2}$: pay $-8 + 8 = 0$, payda $4 - 2 - 2 = 0$.

$$\lim_{x \to -2} \frac{(x + 2)(x^2 - 2x + 4)}{(x + 2)(x - 1)} = \frac{4 + 4 + 4}{-2 - 1} = \frac{12}{-3} = -4$$

**Örnek 3.** $\lim\limits_{x \to 2} \dfrac{x^3 - 4x^2 + x + 6}{x - 2}$: pay $8 - 16 + 2 + 6 = 0$. Pay, $(x - 2)$ çarpanını içerir; bölme yaparsan $x^3 - 4x^2 + x + 6 = (x - 2)(x^2 - 2x - 3)$ bulursun.

$$\lim_{x \to 2} (x^2 - 2x - 3) = 4 - 4 - 3 = -3$$

## Rasyonel fonksiyon ile sadeleşmiş hâlinin grafiği

Örnek 3'teki fonksiyonlara bakalım: $f(x) = \dfrac{x^3 - 4x^2 + x + 6}{x - 2}$ ve sadeleşmiş hâli $g(x) = x^2 - 2x - 3$.

![Yan yana iki parabol grafiği. Solda kırmızı f grafiği x eksenini −1 ve 3'te, y eksenini −3'te kesiyor, tepe noktası (1, −4); (2, −3) noktasında içi boş bir daire var ve f(2) tanımsız yazıyor. Sağda mavi g grafiği aynı eğri, ama (2, −3) noktası dolu ve g(2) = −3 yazıyor.](gorsel/ayt-matematik/17-03-delik.svg "İki grafik tek noktada ayrılır: x = 2'de f'de boşluk, g'de dolu nokta. Limit ikisinde de −3.")

- İki fonksiyon, $x = 2$ dışındaki her noktada aynı değeri verir; grafikleri bu nokta dışında özdeştir.
- $x = 2$, pay ve paydadaki ortak çarpanı sıfır yapan ve belirsizliğe neden olan noktadır. Bu noktaya **kritik nokta** denir.
- Kritik nokta $f$'de tanımsızdır (grafikte boş nokta), $g$'de tanımlıdır: $g(2) = -3$.
- Limit, noktanın **civarındaki** davranışa bakar, noktadaki değere bakmaz. Bu yüzden $\lim\limits_{x \to 2} f(x) = \lim\limits_{x \to 2} g(x) = -3$ olur. Sadeleştirmenin limit hesabını değiştirmemesinin sebebi budur.

## Köklü ifadelerde eşlenikle çarpma

**Örnek.** $\lim\limits_{x \to 4} \dfrac{\sqrt{x} - 2}{x - 4}$: yerine yazınca $\frac{2 - 2}{0} = \frac{0}{0}$.

Payı çarpanlara ayıramıyoruz; kök var. Pay ve paydayı payın **eşleniği** $\sqrt{x} + 2$ ile çarpalım. $(\sqrt{x} - 2)(\sqrt{x} + 2) = x - 4$ olur:

$$\lim_{x \to 4} \frac{x - 4}{(x - 4)(\sqrt{x} + 2)} = \lim_{x \to 4} \frac{1}{\sqrt{x} + 2} = \frac{1}{4}$$

**Örnek 2.** $\lim\limits_{x \to 1} \dfrac{\sqrt{x + 3} - 2}{x - 1}$: eşlenik $\sqrt{x + 3} + 2$.

$$\lim_{x \to 1} \frac{(x + 3) - 4}{(x - 1)(\sqrt{x + 3} + 2)} = \lim_{x \to 1} \frac{1}{\sqrt{x + 3} + 2} = \frac{1}{2 + 2} = \frac{1}{4}$$

**Kural.** $\sqrt{A} - B$ biçimindeki ifadenin eşleniği $\sqrt{A} + B$'dir; çarpım $A - B^2$ olur ve kök kaybolur. Pay ile birlikte paydayı da aynı ifadeyle çarpmayı unutma.

## Payda sıfır, pay sıfır değilse

**Örnek.** $\lim\limits_{x \to 1} \dfrac{x + 2}{x - 1}$: yerine yazınca $\frac{3}{0}$.

Bu belirsizlik değildir. $x$, $1$'e sağdan yaklaşınca payda çok küçük pozitif olur ve kesir büyük pozitif değerler alır; soldan yaklaşınca büyük negatif değerler alır. Kesir hiçbir gerçek sayıya yaklaşmaz: **limit yoktur**. Sadeleştirecek ortak çarpan da yoktur, çünkü pay $x = 1$'de sıfır değildir.

## Limit var ise parametre bulma

**Örnek.** $\lim\limits_{x \to 2} \dfrac{x^2 + ax - 6}{x - 2} = L$ ve $L$ bir gerçek sayı olduğuna göre $a$ ve $L$ kaçtır?

Payda $x = 2$'de sıfırdır. Pay sıfır olmasaydı yukarıdaki gibi $\frac{\text{sayı}}{0}$ çıkar, limit olmazdı. Demek ki pay da sıfırdır:

$$4 + 2a - 6 = 0 \quad\Rightarrow\quad a = 1$$

Pay $x^2 + x - 6 = (x - 2)(x + 3)$ olur, $L = \lim\limits_{x \to 2} (x + 3) = 5$.

**Kural.** $\lim\limits_{x \to a} \dfrac{f(x)}{g(x)}$ bir gerçek sayı ve $g(a) = 0$ ise $f(a) = 0$ olmalıdır. Bu eşitlik bilinmeyen için bir denklem verir.

## L'Hospital kuralı

![Fransız matematikçi Guillaume de l'Hôpital'in, uzun kıvırcık peruklu ve dönemin giysileriyle yapılmış eski bir gravür portresi.](gorsel/ayt-matematik/17-03-lhopital.jpg "Guillaume de l'Hôpital (1661–1704). Diferansiyel hesap üzerine ilk ders kitabını yazdı.")

Fransız matematikçi **Guillaume de l'Hôpital** (1661–1704), 1696'da yayımlanan ve diferansiyel hesap üzerine yazılmış ilk ders kitabı sayılan eserinde, bugün kendi adıyla anılan kuralı açıkladı: limitte $\frac{0}{0}$ ya da $\frac{\infty}{\infty}$ belirsizliği varsa pay ve paydanın **türevleri ayrı ayrı** alınır ve limit yeniden hesaplanır; belirsizlik sürerse işlem tekrarlanır.

Kuralı aslında hocası **Johann Bernoulli** bulmuştu. Kuralın ispatı ve örnekleri, Bernoulli'nin 1694'te l'Hôpital'e yazdığı bir mektupta yer alır. Yine de kural kaynaklarda **L'Hospital kuralı** adıyla anılır.

Türevi bir sonraki ünitede öğreneceksin; bu kuralı ancak ondan sonra kullanabilirsin. Bu derste $\frac{0}{0}$ belirsizliğini çarpanlara ayırma ve eşlenikle gideriyoruz; bu yöntemler türev bilmeden de her zaman işe yarar.

## ÖSYM tuzakları

> **$\frac{0}{0}$'ı $0$ ya da "limit yok" sanmak:** $\frac{0}{0}$ bir sonuç değil, "sadeleştir" uyarısıdır. Seçeneklerde $0$ hemen her zaman çeldiricidir.

> **$\frac{\text{sayı}}{0}$ ile $\frac{0}{0}$'ı karıştırmak:** Yalnızca pay ve payda birlikte sıfırsa sadeleştirme yapılır. $\frac{3}{0}$ çıkıyorsa gerçek sayı olan bir limit yoktur.

> **Sadeleştirip yerine yazmayı unutmak:** $\frac{(x-1)(x+3)}{(x-1)(x+1)}$ sadeleşince $\frac{x+3}{x+1}$ kalır; cevap $\frac{4}{2} = 2$'dir, $\frac{x+3}{x+1}$ değil.

> **Eşlenikte paydayı unutmak:** $\sqrt{x} - 2$'yi $\sqrt{x} + 2$ ile çarparken payda da aynı ifadeyle çarpılır; sonuçtaki $\frac{1}{\sqrt{x} + 2}$'deki $\sqrt{x} + 2$ oradan gelir.

> **Parametre sorusunda koşulu kurmamak:** Limit bir gerçek sayıysa ve payda sıfırsa pay da sıfırdır. Bu adım atlanırsa $a$ bulunamaz.

## Kendini dene

### Soru 1
$\lim\limits_{x \to 4} \dfrac{x^2 - 16}{x^2 - 4x}$ limitinin değeri kaçtır?

A) $0$
B) $1$
C) $2$
D) $4$
E) $8$

**Cevap:** C
**Çözüm:** Yerine yazınca $\frac{0}{0}$. $\frac{(x - 4)(x + 4)}{x(x - 4)} = \frac{x + 4}{x}$, $x = 4$ için $\frac{8}{4} = 2$. $8$, yalnızca payı sadeleştirip paydadaki $x$'i unutmaktır; $0$, $\frac{0}{0}$'ı sıfır sanmaktır.

### Soru 2
$\lim\limits_{x \to 1} \dfrac{\sqrt{x + 8} - 3}{x - 1}$ limitinin değeri kaçtır?

A) $\frac{1}{9}$
B) $\frac{1}{6}$
C) $\frac{1}{3}$
D) $3$
E) $6$

**Cevap:** B
**Çözüm:** Eşlenik $\sqrt{x + 8} + 3$ ile çarpınca pay $x + 8 - 9 = x - 1$ olur. Sadeleşince $\frac{1}{\sqrt{x + 8} + 3} = \frac{1}{3 + 3} = \frac{1}{6}$. $6$, kesri ters çevirmektir; $\frac{1}{3}$, eşleniği $\sqrt{x+8}$ diye alıp $3$'ü unutmaktır.

### Soru 3
$\lim\limits_{x \to -3} \dfrac{x^2 + ax - 3}{x + 3}$ limiti bir gerçek sayı olduğuna göre bu limitin değeri kaçtır?

A) $-4$
B) $-2$
C) $0$
D) $2$
E) $4$

**Cevap:** A
**Çözüm:** Payda $x = -3$'te sıfır; limit var olduğundan pay da sıfır: $9 - 3a - 3 = 0$, $a = 2$. $x^2 + 2x - 3 = (x + 3)(x - 1)$, limit $-3 - 1 = -4$. $2$, $a$'nın kendisidir; limit sorulmuştur.

## Özet kartı

- Önce yerine yaz: sayı çıkarsa limit odur; $\frac{0}{0}$ çıkarsa belirsizlik vardır.
- $\frac{0}{0}$'da pay ve payda $(x - a)$ çarpanını içerir: çarpanlara ayır, sadeleştir, yeniden yerine yaz.
- Köklü ifadede pay ve paydayı eşlenikle çarp: $(\sqrt{A} - B)(\sqrt{A} + B) = A - B^2$.
- Rasyonel fonksiyon ile sadeleşmiş hâli yalnızca kritik noktada ayrılır; limitleri aynıdır.
- $\frac{\text{sayı} \ne 0}{0}$ belirsizlik değildir; gerçek sayı olan limit yoktur.
- Limit var ve payda $a$'da sıfırsa pay da $a$'da sıfırdır.

## Sonraki adım

Alıştırmaya geç (aşağıdaki düğme). Sonraki ders **Süreklilik**: bugün gördüğün "boş noktalı" grafik, sürekli olmayan bir fonksiyonun ilk örneği. Limitin fonksiyonun değerine ne zaman eşit olduğunu orada inceleyeceksin.
