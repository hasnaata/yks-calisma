---
baslik: Dizi Çeşitleri ve İndirgeme Bağıntısı
ders: ayt-matematik
sure: 20 dk
kaynak: MEBİ Konu Özeti 8308010d61
guncelleme: 2026-12-12
---
# Dizi Çeşitleri ve İndirgeme Bağıntısı

<div class="giris" dir="rtl" lang="ar">

**الدرس ده عن إيه؟** عن أنواع المتتابعات (dizi): المنتهية (sonlu dizi)، والثابتة (sabit dizi) اللي كل حدودها نفس الرقم، والمتساوية (eşit diziler)، والمتتابعة اللي كل حد فيها بيتحسب من الحدود اللي قبله.

- هتعرف إمتى المتتابعة اللي على شكل كسر تبقى ثابتة، وتطلّع المجهول من الشرط ده.
- هتتعلم العلاقة التكرارية (indirgeme bağıntısı): تمشي من الحد الأول لقدّام، أو ترجع من حد معروف لورا.
- هتشوف الأعداد المثلثية (üçgensel sayılar) والأعداد المربعة (kare sayılar)، وليه مجموع عددين مثلثيين ورا بعض بيطلع مربع.

**ليه مهم؟** أسئلة المتتابعة الثابتة والمتساوية والعلاقة التكرارية بتيجي في AYT، وبتتحل بخطوات قليلة لو فهمت الفكرة.

الدرس قصير ومليان أمثلة محلولة، خدها خطوة خطوة.

</div>

**Bu dersin sonunda:** bir dizinin sonlu, sabit ya da başka bir diziye eşit olup olmadığına karar verebilecek, indirgeme bağıntısıyla verilen dizinin istenen terimini ileri ya da geri giderek bulabileceksin.

> **AYT'de yeri:** "$\frac{(k - 1)n + 8}{3n + 4}$ sabit dizi olduğuna göre $k$ kaçtır?", "iki dizi eşit olduğuna göre $a + b$ kaçtır?", "$a_1 = 2$ ve $a_{n+1} = 3a_n - 1$ ise $a_4$ kaçtır?" gibi kısa sorular ile kendinden önceki terimlerle tanımlanan bir durumun (büyüme, dizilme, sayı örüntüsü) yorumlandığı sorular gelir.

## Önce hatırla

<details><summary>Dizi kavramından: $a_n = \dfrac{n^2 + 1}{n}$ dizisinin 3. terimi kaçtır?</summary>
Her $n$ yerine $3$ yaz: $a_3 = \dfrac{9 + 1}{3} = \dfrac{10}{3}$.
</details>

<details><summary>Dizi kavramından: $a_n = \sqrt{n - 2}$ bir dizinin genel terimi midir?</summary>
Hayır. $n = 1$'de $\sqrt{-1}$ tanımsızdır. Dizi, $n = 1, 2, 3, \dots$ değerlerinin **hepsinde** tanımlı olmalıdır.
</details>

## Sonlu ve sonsuz dizi

**Örnek.** Bir kulüp 6 haftalık bir koşu programı hazırlıyor: $n$. hafta $2n - 1$ km koşulacak. Program 6. haftada bittiği için dizi

$$(a_n) = (1,\ 3,\ 5,\ 7,\ 9,\ 11)$$

olur; 7. terim yoktur.

**Kural.** $r$ bir pozitif tam sayı ve $A = \{1, 2, 3, \dots, r\}$ olmak üzere $A \to \mathbb{R}$ tanımlanan dizilere **sonlu dizi** denir. Sonlu dizinin $r$ tane terimi vardır. Soruda "sonlu" denmediyse dizi **sonsuz** kabul edilir: tanım kümesi bütün $\mathbb{Z}^+$'dır.

Dizi her zaman **genel terimiyle** belirlidir. "$1, 3, 5, \dots$" yazmak tek başına bir dizi tanımlamaz; genel terim verilmelidir.

## Sabit dizi

**Örnek.** $a_n = \dfrac{6n + 9}{2n + 3}$ dizisinin terimlerini yazalım: $a_1 = \frac{15}{5} = 3$, $a_2 = \frac{21}{7} = 3$, $a_3 = \frac{27}{9} = 3$.

Hepsi $3$. Nedeni: $6n + 9 = 3(2n + 3)$, yani pay her zaman paydanın 3 katıdır.

**Kural.** $c \in \mathbb{R}$ olmak üzere genel terimi $a_n = c$ olan $(a_n) = (c, c, c, \dots)$ dizisine **sabit dizi** denir.

$\dfrac{an + b}{cn + d}$ biçimindeki bir dizide ($c \ne 0$, $d \ne 0$) pay paydanın sabit bir katı olmalıdır:

$$\frac{an + b}{cn + d} \text{ sabit dizi} \iff \frac{a}{c} = \frac{b}{d}, \qquad \text{dizinin değeri } \frac{a}{c}$$

**Örnek 2.** $a_n = \dfrac{(k - 1)n + 8}{3n + 4}$ sabit dizi olduğuna göre $k$ kaçtır?

$\dfrac{k - 1}{3} = \dfrac{8}{4} = 2$ ise $k - 1 = 6$, $k = 7$. Dizi $(2, 2, 2, \dots)$ olur. Kontrol: $a_1 = \frac{6 + 8}{7} = 2$.

**Örnek 3.** $a_n = (k - 2)n + 5$ sabit dizi ise $n$'li terim yok olmalıdır: $k - 2 = 0$, $k = 2$ ve dizi $(5, 5, 5, \dots)$.

> **Tuzak:** "$\frac{a}{c} = \frac{b}{d}$" yazarken katsayıyı karıştırmak. $n$'nin katsayıları birbiriyle, sabit terimler birbiriyle oranlanır: $\frac{k - 1}{3}$ ile $\frac{8}{4}$; çapraz oran $\frac{k - 1}{4} = \frac{8}{3}$ yanlıştır.

## Eşit diziler

**Örnek.** $a_n = (a + 1)n + 4$ ve $b_n = 5n + b - 1$ dizileri eşit olduğuna göre $a$ ve $b$ kaçtır?

Her $n$ için $a_n = b_n$ olmalı. İki ifade her $n$'de aynı değeri veriyorsa katsayılar eşittir:

- $n$'nin katsayıları: $a + 1 = 5$, $a = 4$.
- Sabit terimler: $4 = b - 1$, $b = 5$.

**Kural.** Her $n \in \mathbb{Z}^+$ için $a_n = b_n$ oluyorsa $(a_n)$ ve $(b_n)$ dizilerine **eşit diziler** denir ve $(a_n) = (b_n)$ yazılır.

Birkaç terimin eşit olması yetmez. $a_n = n^2$ ve $b_n = 3n - 2$ dizilerinde $a_1 = b_1 = 1$ ve $a_2 = b_2 = 4$, ama $a_3 = 9$, $b_3 = 7$. Bu diziler eşit **değildir**.

## İndirgeme bağıntısı

Bazen genel terim yerine, bir terimin **kendinden önceki** terimlerden nasıl elde edileceği verilir.

**Örnek.** $a_1 = 2$ ve $a_{n+1} = 3a_n - 1$ olsun. $n = 1$ yazınca $a_2$, $n = 2$ yazınca $a_3$ bulunur.

![Aşağı doğru dört kutu: a1 = 2 verilmiş; 3 ile çarp, 1 çıkar; a2 = 3 · 2 − 1 = 5; a3 = 3 · 5 − 1 = 14; a4 = 3 · 14 − 1 = 41.](gorsel/ayt-matematik/16-02-indirgeme.svg "Her terim bir öncekinden aynı kuralla elde edilir. a4'ü bulmak için a2 ve a3'ten geçmek gerekir.")

**Kural.** Bir terimi, kendinden önceki bir ya da birkaç terim cinsinden tanımlanan diziye **indirgemeli dizi**, bu tanımlama bağıntısına **indirgeme bağıntısı** denir. Diziyi başlatmak için ilk terim (ya da ilk birkaç terim) verilmelidir.

**İki terimli bağıntı.** $a_1 = a_2 = 1$ ve $a_{n+2} = a_{n+1} + a_n$ ise her terim önceki ikisinin toplamıdır:

$$(1,\ 1,\ 2,\ 3,\ 5,\ 8,\ 13,\ \dots)$$

Bu diziye **Fibonacci dizisi** denir.

**Geri gitmek.** $a_{n+1} = 2a_n + 1$ ve $a_4 = 31$ ise $a_1$ kaçtır? Bağıntıyı ters çöz: $a_n = \dfrac{a_{n+1} - 1}{2}$.

$$a_3 = \frac{31 - 1}{2} = 15, \qquad a_2 = \frac{15 - 1}{2} = 7, \qquad a_1 = \frac{7 - 1}{2} = 3$$

Kontrol: $3 \to 7 \to 15 \to 31$.

**Farkları toplamak.** $a_1 = 1$ ve $a_{n+1} = a_n + n$ ise $a_{10}$ kaçtır? Her adımda $n$ ekleniyor:

$$a_{10} = a_1 + (1 + 2 + \dots + 9) = 1 + 45 = 46$$

Uzun zincirlerde terimleri tek tek yazmak yerine eklenenleri topla.

## Üçgensel ve kare sayılar

**Üçgensel sayılar.** $1$'den $n$'ye kadar ardışık sayma sayılarının toplamına **üçgensel sayı** denir: $1$, $1 + 2 = 3$, $1 + 2 + 3 = 6$, $1 + 2 + 3 + 4 = 10$, $15$, …

![Beş nokta üçgeni yan yana: 1, 3, 6, 10 ve 15 noktadan oluşuyor. İlki dışındaki her üçgende en alt satır yeşil, üstü mavi. Altlarında T1 = 1, T2 = 3, T3 = 6, T4 = 10, T5 = 15 yazıyor.](gorsel/ayt-matematik/16-02-ucgensel.svg "Yeşil satır her adımda eklenen noktalardır: n. üçgene n nokta eklenir.")

Şekildeki her üçgen bir öncekine bir satır eklenerek oluşur. Bu bir indirgeme bağıntısıdır:

$$T_1 = 1, \qquad T_{n+1} = T_n + (n + 1)$$

Genel terimi de bilinir: $T_n = \dfrac{n(n + 1)}{2}$. Örneğin $T_5 = \frac{5 \cdot 6}{2} = 15$.

**Kare sayılar.** Ardışık iki üçgensel sayının toplamı bir kare sayıdır: $1 + 3 = 4 = 2^2$, $3 + 6 = 9 = 3^2$, $6 + 10 = 16 = 4^2$.

![Dört kare nokta düzeni yan yana: 2'ye 2, 3'e 3, 4'e 4 ve 5'e 5. Her karede köşegen ve üstü mavi, köşegenin altı kahverengi. Altlarında 1 + 3 = 4, 3 + 6 = 9, 6 + 10 = 16, 10 + 15 = 25 yazıyor.](gorsel/ayt-matematik/16-02-kare.svg "Her kare, bir mavi ve bir kahverengi üçgene bölünür: mavi kısım T_n, kahverengi kısım bir önceki üçgensel sayı T_(n−1).")

$n > 1$ bir sayma sayısı olmak üzere:

$$T_{n-1} + T_n = \frac{(n - 1)n}{2} + \frac{n(n + 1)}{2} = \frac{n(n - 1 + n + 1)}{2} = \frac{n \cdot 2n}{2} = n^2$$

## ÖSYM tuzakları

> **Sabit dizide çapraz oran kurmak:** $\frac{an + b}{cn + d}$ için $\frac{a}{c} = \frac{b}{d}$ yazılır; $n$'li terimler birbiriyle, sabitler birbiriyle.

> **Sabit dizinin değerini $k$ ile karıştırmak:** Örnek 2'de $k = 7$, dizinin terimleri ise $2$'dir. Soru hangisini istiyor, oku.

> **Birkaç terime bakıp "eşit" demek:** Eşit dizilerde **her** $n$ için eşitlik gerekir; katsayıları karşılaştır.

> **İndirgemede adım atlamak:** $a_{n+1} = 3a_n - 1$ ile $a_4$, doğrudan $a_1$'den hesaplanamaz; $a_2$ ve $a_3$ sırayla bulunur.

> **Geri giderken bağıntıyı yanlış çevirmek:** $a_{n+1} = 2a_n + 1$ ise $a_n = \frac{a_{n+1} - 1}{2}$ olur; $2a_{n+1} + 1$ ileri gitmektir.

## Kendini dene

### Soru 1
$a_n = \dfrac{an + 3}{2n + 1}$ dizisi sabit dizi olduğuna göre $a_5$ kaçtır?

A) $\frac{3}{2}$
B) $2$
C) $3$
D) $6$
E) $\frac{33}{5}$

**Cevap:** C
**Çözüm:** $\frac{a}{2} = \frac{3}{1}$ ise $a = 6$ ve dizi $\frac{6n + 3}{2n + 1} = 3$. Sabit dizide her terim, $a_5$ de, $3$'tür. $6$, bulunan $a$ katsayısıdır; terim değildir. $\frac{33}{5}$, paydayı $n$ alıp $a_5$'i hesaplamaktır.

### Soru 2
$a_1 = 1$, $a_2 = 3$ ve her $n$ pozitif tam sayısı için $a_{n+2} = a_{n+1} - a_n$ olduğuna göre $a_{20}$ kaçtır?

A) $-3$
B) $-2$
C) $-1$
D) $2$
E) $3$

**Cevap:** E
**Çözüm:** Terimler $1, 3, 2, -1, -3, -2, 1, 3, \dots$; $a_7 = a_1$ ve $a_8 = a_2$ olduğundan aynı 6 sayı tekrar eder. $20 = 6 \cdot 3 + 2$ olduğundan $a_{20} = a_2 = 3$. Kalanı $2$ bulup 2. terim yerine 3. terimi ($2$) alan D'ye düşer.

### Soru 3
$1, 3, 6, 10, \dots$ biçiminde devam eden üçgensel sayılar dizisinin 20. terimi kaçtır?

A) 190
B) 200
C) 210
D) 220
E) 400

**Cevap:** C
**Çözüm:** $T_n = \frac{n(n + 1)}{2}$ ise $T_{20} = \frac{20 \cdot 21}{2} = 210$. $190 = T_{19}$; $400 = 20^2$ kare sayıdır.

## Özet kartı

- Sonlu dizi: tanım kümesi $\{1, 2, \dots, r\}$; belirtilmedikçe dizi sonsuzdur.
- Sabit dizi: $a_n = c$. $\frac{an + b}{cn + d}$ sabit $\iff \frac{a}{c} = \frac{b}{d}$, değeri $\frac{a}{c}$.
- Eşit diziler: her $n$ için $a_n = b_n$; katsayıları eşitle.
- İndirgeme bağıntısı: terim, öncekilerle tanımlanır; ilk terim(ler) verilir, sırayla ileri ya da geri git.
- Üçgensel sayı $T_n = \frac{n(n + 1)}{2}$, $T_{n+1} = T_n + (n + 1)$.
- Ardışık iki üçgensel sayının toplamı kare sayıdır: $T_{n-1} + T_n = n^2$.

## Sonraki adım

Alıştırmaya geç (aşağıdaki düğme). Sonraki ders **Aritmetik Dizi ve Özellikleri**: ardışık terimleri arasındaki farkın hep aynı olduğu diziler. Bugünkü koşu programı dizisi $(1, 3, 5, \dots)$ böyle bir diziydi.
