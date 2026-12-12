---
baslik: Üstel ve Logaritmik Denklemler
ders: ayt-matematik
sure: 25 dk
kaynak: MEBİ Konu Özeti 6403a59ffa
guncelleme: 2026-12-12
---
# Üstel ve Logaritmik Denklemler

<div class="giris" dir="rtl" lang="ar">

**الدرس ده عن إيه؟** عن المعادلات الأُسّية (üstel denklemler) اللي المجهول فيها بيبقى في الأس، والمعادلات اللوغاريتمية (logaritmik denklemler) اللي المجهول فيها جوه اللوغاريتم.

- هتعرف تحل معادلة أسية لما تخلّي الأساس (taban) واحد في الناحيتين، ولما ده ما ينفعش تاخد اللوغاريتم للطرفين.
- هتتعلم تحوّل المعادلة لمعادلة من الدرجة التانية باستخدام متغير جديد (değişken değiştirme).
- هتحل المعادلات اللوغاريتمية وتراجع الشروط (tanım koşulları): اللي جوه اللوغاريتم موجب، والأساس موجب ومش بيساوي ١.

**ليه مهم؟** الأسئلة دي بتيجي كل سنة تقريبًا في AYT، وأكتر غلطة فيها إن الطالب ينسى يراجع الشروط ويسيب جذر مرفوض.

كمان هتتعرف على Napier، العالِم اللي اخترع اللوغاريتم. يلا بينا.

</div>

**Bu dersin sonunda:** bilinmeyeni üste olan denklemleri tabanları eşitleyerek, logaritma alarak ya da değişken değiştirerek çözebilecek; logaritmik denklemlerde tanım koşullarını kontrol ederek doğru çözüm kümesini yazabileceksin.

> **AYT'de yeri:** "$4^{x+1} = 8^{x-1}$ denkleminin kökü kaçtır?", "$\log (x - 2) + \log (x - 3) = \log 2$ denkleminin çözüm kümesi nedir?", "$4^x - 6 \cdot 2^x + 8 = 0$ denkleminin kökleri toplamı kaçtır?" gibi sorular gelir. Seçeneklerde neredeyse her zaman tanım koşulunu sağlamayan kökü de içeren bir çeldirici bulunur.

## Önce hatırla

<details><summary>Logaritmanın özelliklerinden: $\log_2 24 - \log_2 3$ kaçtır?</summary>
Bölüm kuralıyla $\log_2 \frac{24}{3} = \log_2 8 = 3$.
</details>

<details><summary>Logaritmanın özelliklerinden: $\log_4 32$ kaçtır?</summary>
$\log_{2^2} 2^5 = \frac{5}{2}$. Tabandaki üs paydaya, içerideki üs paya gider. Kontrol: $4^{5/2} = 2^5 = 32$.
</details>

## Logaritmayı kim buldu?

Logaritmayı İskoç matematikçi **John Napier** (1550–1617) buldu. Napier, uzun çarpma ve bölme işlemlerini kolaylaştırmanın yolunu arıyordu. Önce üzerine rakamlar yazılmış küçük çubuklarla çarpma yapmayı sağlayan bir araç geliştirdi; bu araç **Napier'in kemikleri** diye bilinir.

![Ahşap bir çerçeve içinde yan yana dizilmiş uzun çubuklar. Her çubukta yukarıdan aşağı bir rakamın katları yazılı; kareler çapraz çizgilerle ikiye bölünmüş.](gorsel/ayt-matematik/15-01-napier-kemikleri.jpg "Napier'in kemikleri: her çubukta bir rakamın 1'den 9'a kadar katları yazılıdır. Çubuklar yan yana konunca çok basamaklı çarpım satırdan okunur. Görsel: The wub, CC BY-SA 4.0.")

1614'te yayımladığı kitapta aritmetik bir diziyi geometrik bir diziyle karşılaştırarak logaritma kavramını matematiğe kazandırdı. Fikir bugün de aynıdır: $2, 4, 8, 16$ (geometrik) sayılarının logaritmaları $1, 2, 3, 4$ (aritmetik) olur, yani **çarpma işlemi toplamaya dönüşür**. "Logaritma" adını da Napier koydu; ad, Yunanca "oran" anlamındaki *logos* ile "sayı" anlamındaki *arithmos* sözcüklerinden gelir.

![İskoçya'daki bir binanın cephesinde, sivri kemerli bir niş içinde duran taş heykel. Sakallı, yakası fırfırlı, uzun pelerinli bir adam.](gorsel/ayt-matematik/15-01-napier.jpg "Edinburgh'daki İskoçya Ulusal Portre Galerisi'nin cephesinde John Napier heykeli. Görsel: Stephencdickson, CC BY-SA 4.0.")

## Üstel denklemler

Bilinmeyenin **üste** bulunduğu, tabanı $1$'den farklı pozitif bir gerçek sayı olan denklemlere **üstel denklem** denir: $a^{f(x)}$ biçiminde, $a \in \mathbb{R}^+ - \{1\}$. Üç temel yol vardır.

### 1. Tabanları eşitle

**Örnek.** $4^{x+1} = 8^{x-1}$ denklemini çözelim. İki taban da $2$'nin kuvveti:

$$2^{2(x+1)} = 2^{3(x-1)} \quad\Rightarrow\quad 2x + 2 = 3x - 3 \quad\Rightarrow\quad x = 5$$

Kontrol: $4^6 = 2^{12}$ ve $8^4 = 2^{12}$. Doğru.

**Kural.** $a \in \mathbb{R}^+ - \{1\}$ olmak üzere

$$a^{f(x)} = a^{g(x)} \iff f(x) = g(x)$$

Üstel fonksiyon birebir olduğu için tabanlar eşitse üsler de eşittir.

**Özel durumlar:**

- **Üsler eşit, tabanlar farklı:** $5^{x-1} = 3^{x-1}$ eşitliği ancak üs $0$ iken sağlanır (iki taraf da $1$ olur): $x - 1 = 0$, $x = 1$.
- **Aynı üslü çarpım:** $2^x \cdot 3^x = 36$ ise $(2 \cdot 3)^x = 6^x = 36$, $x = 2$.
- **Ortak çarpan:** $3^{x+2} - 3^x = 72$ ise $3^x(9 - 1) = 72$, $3^x = 9$, $x = 2$.

### 2. Tabanlar eşitlenemiyorsa logaritma al

**Örnek.** $3^x = 9$ ise $x = 2$. Peki $3^x = 10$? Hiçbir tam sayı bu eşitliği sağlamaz. İşte logaritma bu yüzden gerekir: tanımdan doğrudan $x = \log_3 10$ yazılır.

**Kural.** $a \in \mathbb{R}^+ - \{1\}$ ve $b > 0$ olmak üzere

$$a^{f(x)} = b \iff f(x) = \log_a b$$

$b \le 0$ ise denklemin çözümü yoktur, çünkü $a^{f(x)}$ her zaman pozitiftir. Örneğin $2^x = -4$ denkleminin çözüm kümesi boş kümedir.

**Örnek 2.** $2^x = 5$ ise $x = \log_2 5 \approx 2{,}32$. Grafikte bu sayı, $y = 2^x$ eğrisinin $y = 5$ doğrusunu kestiği noktanın apsisidir.

![Koordinat düzleminde artan y = 2 üzeri x eğrisi ve yatay y = 5 doğrusu. Kesişim noktasından x eksenine kesikli bir dikme inmiş; ayağı yaklaşık 2,32'de, yeşil nokta ile x = log₂ 5 olarak işaretli.](gorsel/ayt-matematik/15-01-kesisim.svg "Kök 2 ile 3 arasında: 2² = 4 < 5 < 8 = 2³. Tam değeri log₂ 5'tir.")

**Örnek 3.** $e^{2x} = 7$ ise $2x = \ln 7$, yani $x = \dfrac{\ln 7}{2}$.

### 3. Değişken değiştir

**Örnek.** $4^x - 6 \cdot 2^x + 8 = 0$ denklemini çözelim. $4^x = (2^x)^2$ olduğundan $2^x = t$ dersek

$$t^2 - 6t + 8 = 0 \quad\Rightarrow\quad (t - 2)(t - 4) = 0 \quad\Rightarrow\quad t = 2 \ \text{ya da}\ t = 4$$

$2^x = 2$ ise $x = 1$; $2^x = 4$ ise $x = 2$. Çözüm kümesi $\{1, 2\}$.

**Kural.** Denklemde $a^x$ ve $a^{2x}$ birlikte geçiyorsa $a^x = t$ yaz, ikinci dereceden denklemi çöz, sonra geri dön. **$t > 0$ olmalıdır.**

**Örnek 2.** $9^x - 2 \cdot 3^x - 3 = 0$. $3^x = t$ için $t^2 - 2t - 3 = 0$, $t = 3$ ya da $t = -1$. $3^x = -1$ olamaz; yalnızca $3^x = 3$, $x = 1$. Çözüm kümesi $\{1\}$.

## Logaritmik denklemler

İçinde bilinmeyenin logaritması bulunan denklemlere **logaritmik denklem** denir. Burada iki koşul hiç unutulmaz:

1. Logaritması alınan ifade **pozitif** olmalı.
2. Taban $x$'e bağlıysa taban **pozitif ve $1$'den farklı** olmalı.

**Kural.** $a \in \mathbb{R}^+ - \{1\}$ ve $b \in \mathbb{R}$ olmak üzere

| Denklem | Koşul | Dönüşüm |
|---|---|---|
| $\log_a f(x) = b$ | $f(x) > 0$ | $f(x) = a^b$ |
| $\log_{f(x)} g(x) = b$ | $f(x) > 0$, $f(x) \neq 1$, $g(x) > 0$ | $g(x) = f(x)^b$ |
| $\log_a f(x) = \log_a g(x)$ | $f(x) > 0$, $g(x) > 0$ | $f(x) = g(x)$ |

**Örnek 1.** $\log_2 (3x - 1) = 3$ ise $3x - 1 = 2^3 = 8$, $x = 3$. Koşul: $3 \cdot 3 - 1 = 8 > 0$. Çözüm kümesi $\{3\}$.

**Örnek 2 (kök atılır).** $\log (x - 2) + \log (x - 3) = \log 2$ denklemini çözelim. Çarpım kuralıyla sol taraf tek logaritma olur:

$$\log \big((x - 2)(x - 3)\big) = \log 2 \quad\Rightarrow\quad x^2 - 5x + 6 = 2 \quad\Rightarrow\quad x^2 - 5x + 4 = 0$$

Kökler $x = 1$ ve $x = 4$. Koşulları **ilk denklemde** kontrol et: $x = 1$ için $x - 2 = -1 < 0$, $\log (-1)$ tanımsız; $x = 1$ atılır. $x = 4$ için $x - 2 = 2$, $x - 3 = 1$, ikisi de pozitif. Çözüm kümesi $\{4\}$.

**Örnek 3 (taban $x$'e bağlı).** $\log_{x-1} (x + 5) = 2$ ise $(x - 1)^2 = x + 5$, yani $x^2 - 3x - 4 = 0$; kökler $x = 4$ ve $x = -1$.

- $x = 4$: taban $3$ (pozitif, $1$'den farklı), içerik $9 > 0$. Uygun.
- $x = -1$: taban $-2 < 0$. Atılır.

Çözüm kümesi $\{4\}$.

**Örnek 4 (değişken değiştir).** $(\log_2 x)^2 - \log_2 x - 2 = 0$. $\log_2 x = t$ için $t^2 - t - 2 = 0$, $t = 2$ ya da $t = -1$; yani $x = 4$ ya da $x = \frac{1}{2}$. Burada $t$ negatif olabilir: logaritmanın değeri her gerçek sayı olabilir, yalnızca $x > 0$ olmalı. İki kök de alınır.

### Çözüm adımları

$\log_{g(x)} f(x) = b$ biçimindeki bir denklem için sıra şudur:

![Akış şeması: 1. logaritmayı yalnız bırak; 2. üstel biçime çevir, g(x) üzeri b eşittir f(x); 3. denklemi çöz; 4. f(x) sıfırdan büyük mü, taban pozitif ve 1'den farklı mı? Evetse kök çözüm kümesine alınır, hayırsa atılır.](gorsel/ayt-matematik/15-01-adimlar.svg "Son adımı atlama: bulduğun her kökü ilk denklemdeki koşullarla kontrol et.")

1. Logaritmalı ifadeyi yalnız bırak (gerekirse özelliklerle tek logaritmaya indir).
2. Tabanı karşıya üs olarak atıp üstel denkleme çevir.
3. Denklemi çöz.
4. Her kök için logaritması alınan ifadenin pozitif, tabanın pozitif ve $1$'den farklı olduğunu kontrol et.

## ÖSYM tuzakları

> **Kök kontrolünü atlamak:** $\log (x - 2) + \log (x - 3) = \log 2$ denkleminden çıkan $x = 1$ ikinci dereceden denklemi sağlar ama ilk denklemi sağlamaz. Seçeneklerde $\{1, 4\}$ hep bulunur.

> **Koşulu sadeleşmiş denklemde aramak:** $\log (x - 2) + \log (x - 3)$ ifadesini $\log (x^2 - 5x + 6)$ yaptıktan sonra $x = 1$ için $x^2 - 5x + 6 = 2 > 0$ olur. Kontrol **ilk** denklemdeki her logaritmada yapılır.

> **Tabanı kontrol etmemek:** Taban $x$'e bağlıysa negatif ya da $1$ yapan kökler atılır. Taban $1$ olursa $\log_1$ tanımsızdır.

> **$t = a^x$ yazıp negatif kökü almak:** $a^x$ her zaman pozitiftir; $t \le 0$ çıkan kökün karşılığı yoktur.

> **Farklı tabanlı eşit kuvvetlerde kökü kaçırmak:** $5^{x-1} = 3^{x-1}$ eşitliğinde "tabanlar farklı, çözüm yok" deme; üs $0$ iken iki taraf da $1$'dir.

## Kendini dene

### Soru 1
$9^{x-1} = 27^{x-3}$ denklemini sağlayan $x$ değeri kaçtır?

A) $3$
B) $5$
C) $7$
D) $9$
E) $11$

**Cevap:** C
**Çözüm:** $3^{2(x-1)} = 3^{3(x-3)}$, yani $2x - 2 = 3x - 9$, $x = 7$. Kontrol: iki taraf da $3^{12}$. Tabanları eşitlemeden üsleri eşitleyen ($x - 1 = x - 3$) çözüm bulamaz; $2$ ve $3$ üslerini ters koyan ($3(x - 1) = 2(x - 3)$) $x = -3$ bulur.

### Soru 2
$\log_3 (x + 1) + \log_3 (x - 1) = 1$ denkleminin çözüm kümesi aşağıdakilerden hangisidir?

A) $\{-2\}$
B) $\{2\}$
C) $\{-2, 2\}$
D) $\{4\}$
E) $\varnothing$

**Cevap:** B
**Çözüm:** Çarpım kuralıyla $\log_3 (x^2 - 1) = 1$, $x^2 - 1 = 3$, $x = \pm 2$. $x = -2$ için $x + 1 = -1 < 0$, atılır. $x = 2$ için $3 > 0$ ve $1 > 0$; çözüm kümesi $\{2\}$. Kök kontrolünü atlayan C'yi işaretler.

### Soru 3
$2^x = 3$ olduğuna göre $4^{x+1}$ kaçtır?

A) $12$
B) $18$
C) $27$
D) $36$
E) $48$

**Cevap:** D
**Çözüm:** $x$'i bulmaya gerek yok: $4^{x+1} = 4 \cdot 4^x = 4 \cdot (2^x)^2 = 4 \cdot 9 = 36$. $4^x$'i $2^x$ sanan $4 \cdot 3 = 12$, $4^{x+1}$'i $2^{2x+1}$ yazan $2 \cdot 9 = 18$ bulur.

## Özet kartı

- Üstel denklem: tabanları eşitle, $a^{f(x)} = a^{g(x)} \iff f(x) = g(x)$.
- Eşitlenemiyorsa logaritma al: $a^{f(x)} = b \iff f(x) = \log_a b$ ($b > 0$).
- $a^x$ ve $a^{2x}$ birlikteyse $a^x = t$ yaz; $t > 0$.
- $\log_a f(x) = b \iff f(x) = a^b$; $\log_{f(x)} g(x) = b \Rightarrow g(x) = f(x)^b$.
- Logaritmanın içi pozitif; taban pozitif ve $1$'den farklı.
- Her kökü **ilk** denklemdeki koşullarla kontrol et; sağlamayanı at.

## Sonraki adım

Alıştırmaya geç (aşağıdaki düğme). Sonraki ders **Üstel ve Logaritmik Eşitsizlikler**: aynı yöntemler eşitsizliklere uygulanacak; tek fark, taban $0$ ile $1$ arasındaysa eşitsizlik yön değiştirir.
