---
baslik: Özel Çember Denklemleri
ders: ayt-matematik
sure: 20 dk
kaynak: MEBİ Konu Özeti 49b97ed900
guncelleme: 2026-12-12
---
# Özel Çember Denklemleri

<div class="giris" dir="rtl" lang="ar">

**الدرس ده عن إيه؟** عن معادلة الدايرة (çember denklemi) لما مركزها يكون في مكان خاص: على نقطة الأصل (orijin)، أو على محور x، أو على محور y، أو لما الدايرة تلمس محور (eksene teğet).

- هتعرف إن المعادلة بتبقى أقصر في كل حالة، لإن إحداثي من إحداثيات المركز بيبقى صفر.
- هتتعلم إن الدايرة اللي بتلمس محور نصف قطرها (yarıçap) بيساوي بُعد المركز عن المحور ده.
- هتكتب معادلة الدايرة اللي بتلمس المحورين الاتنين في كل ربع من الأربع مناطق (bölge).

**ليه مهم؟** أسئلة AYT بتديك شرط زي «بتلمس المحورين» أو «مركزها على محور x»، والشرط ده هو مفتاح الحل.

الحالات كلها طالعة من نفس المعادلة اللي اتعلمتها، فمش هتحفظ حاجة جديدة كتير.

</div>

**Bu dersin sonunda:** merkezi bir eksen üzerinde olan ya da eksenlere teğet olan çemberin denklemini, verilen koşulu bilinmeyenlerden birini yok etmek için kullanarak yazabileceksin.

> **AYT'de yeri:** "Merkezi x ekseni üzerinde olan ve iki noktadan geçen çemberin yarıçapı kaçtır?", "Eksenlere teğet olan ve bir doğru üzerinde merkezli çemberin denklemi hangisidir?" gibi sorular gelir. Koşulu ($b = 0$, $r = |a|$, $r = |a| = |b|$) denkleme doğru yerleştirmek soruyu çözer.

## Önce hatırla

<details><summary>Çemberin standart denkleminden: Merkezi $M(2, -1)$ ve yarıçapı $3$ birim olan çemberin denklemi nedir?</summary>
Standart denklem $(x - a)^2 + (y - b)^2 = r^2$. $a = 2$, $b = -1$, $r = 3$ yazılırsa $(x - 2)^2 + (y + 1)^2 = 9$. Dikkat: $b = -1$ olduğu için parantezde $y - (-1) = y + 1$ olur.
</details>

<details><summary>Çemberin standart denkleminden: $(x + 3)^2 + (y - 4)^2 = 25$ çemberi orijinden geçer mi?</summary>
$O(0, 0)$ noktasını yerine koy: $(0 + 3)^2 + (0 - 4)^2 = 9 + 16 = 25$. Denklem sağlanıyor, çember orijinden geçer. Bu, merkezin orijine uzaklığının ($5$) yarıçapa eşit olması demektir.
</details>

## Hepsi aynı denklemden

Bütün çemberler için tek bir denklem var:

$$(x - a)^2 + (y - b)^2 = r^2 \qquad M(a, b) \text{ merkez},\ r \text{ yarıçap}$$

Bu derste soru sana merkez ya da yarıçap hakkında bir **koşul** verecek. Koşul, bilinmeyenlerden birini sıfır yapar ya da ikisini birbirine bağlar. Böylece bilinmeyen sayısı azalır ve denklem kısalır.

![Koordinat düzleminde üç çember. Mavi çemberin merkezi orijinde, denklemi x kare artı y kare eşittir 4. Yeşil çemberin merkezi M(5, 0), denklemi x eksi 5 parantez kare artı y kare eşittir 2,25. Kırmızı çemberin merkezi M(0, 5), denklemi x kare artı y eksi 5 parantez kare eşittir 2,25.](gorsel/ayt-matematik/23-02-eksen-merkez.svg "Merkezin hangi koordinatı sıfırsa denklemde o değişkenin parantezi sadeleşir.")

## Merkezi orijinde olan çember

**Örnek.** Merkezi orijinde olan bir çember $P(-5, 12)$ noktasından geçiyor. Denklemini yaz.

Merkez $O(0, 0)$, yani $a = 0$, $b = 0$. Yarıçap, merkezin $P$'ye uzaklığıdır:

$$r = \sqrt{(-5)^2 + 12^2} = \sqrt{25 + 144} = \sqrt{169} = 13$$

Denklem $x^2 + y^2 = 169$.

**Kural.** Merkezi orijinde, yarıçapı $r$ olan çember:

$$x^2 + y^2 = r^2$$

Bir noktanın bu çember üzerinde olup olmadığını anlamak için koordinatlarının karelerini topla; toplam $r^2$ ise nokta çemberin üzerindedir.

## Merkezi x ekseni üzerinde olan çember

**Örnek.** Merkezi x ekseni üzerinde olan bir çember $A(1, 3)$ ve $B(5, 1)$ noktalarından geçiyor. Çemberin denklemini bul.

Merkez x ekseninde ise ordinatı sıfırdır: $M(a, 0)$. $A$ ve $B$ çember üzerinde olduğundan ikisi de merkeze eşit uzaklıktadır, $|MA| = |MB|$:

$$(1 - a)^2 + 3^2 = (5 - a)^2 + 1^2$$

$$1 - 2a + a^2 + 9 = 25 - 10a + a^2 + 1$$

$a^2$ terimleri sadeleşir: $10 - 2a = 26 - 10a$, buradan $8a = 16$, $a = 2$.

$r^2 = (1 - 2)^2 + 3^2 = 1 + 9 = 10$. Kontrol: $(5 - 2)^2 + 1^2 = 10$. Denklem $(x - 2)^2 + y^2 = 10$.

**Kural.** Merkezi x ekseni üzerinde olan çemberde merkez $M(a, 0)$ olur:

$$(x - a)^2 + y^2 = r^2$$

## Merkezi y ekseni üzerinde olan çember

**Örnek.** Merkezi y ekseni üzerinde olan bir çember $(4, 0)$ ve $(0, 8)$ noktalarından geçiyor. Denklemini bul.

Merkez $M(0, b)$. İki noktanın merkeze uzaklıkları eşit:

$$(4 - 0)^2 + (0 - b)^2 = (0 - 0)^2 + (8 - b)^2$$

$$16 + b^2 = 64 - 16b + b^2 \ \Rightarrow\ 16b = 48 \ \Rightarrow\ b = 3$$

$r^2 = 16 + 9 = 25$. Denklem $x^2 + (y - 3)^2 = 25$.

**Kural.** Merkezi y ekseni üzerinde olan çemberde merkez $M(0, b)$ olur:

$$x^2 + (y - b)^2 = r^2$$

| Koşul | Merkez | Denklem |
|---|---|---|
| Merkez orijinde | $M(0, 0)$ | $x^2 + y^2 = r^2$ |
| Merkez x ekseninde | $M(a, 0)$ | $(x - a)^2 + y^2 = r^2$ |
| Merkez y ekseninde | $M(0, b)$ | $x^2 + (y - b)^2 = r^2$ |

## Eksenlerden birine teğet olan çember

Çember bir doğruya **teğet** ise doğruya tek bir noktada değer. Teğet noktası ile merkezi birleştiren yarıçap, doğruya diktir. Bu yüzden yarıçap, **merkezin o doğruya uzaklığına** eşittir.

**Örnek.** Merkezi $M(-3, 2)$ olan ve y eksenine teğet olan çemberin denklemini yaz.

$M$'nin y eksenine uzaklığı, apsisinin mutlak değeridir: $|-3| = 3$. Yani $r = 3$ ve denklem

$$(x + 3)^2 + (y - 2)^2 = 9$$

Teğet noktası, merkezden y eksenine inilen dikmenin ayağıdır: $(0, 2)$.

**Örnek.** Merkezi $M(4, -3)$ olan ve x eksenine teğet olan çemberin denklemini yaz.

$M$'nin x eksenine uzaklığı, ordinatının mutlak değeridir: $|-3| = 3$. Denklem $(x - 4)^2 + (y + 3)^2 = 9$, teğet noktası $(4, 0)$.

![Koordinat düzleminde iki çember. Mavi çemberin merkezi M(−3, 2), y eksenine (0, 2) noktasında teğet; merkezden teğet noktasına kırmızı yarıçap, yanında r = |a| = 3 yazıyor. Yeşil çemberin merkezi M(4, −3), x eksenine (4, 0) noktasında teğet; kırmızı yarıçapın yanında r = |b| = 3 yazıyor.](gorsel/ayt-matematik/23-02-teget.svg "Teğet yarıçap eksene diktir: y eksenine teğette yatay, x eksenine teğette dikey. Uzunluğu merkezin o eksene uzaklığıdır.")

**Kural.** $M(a, b)$ merkezli çember için:

| Koşul | Yarıçap | Denklem |
|---|---|---|
| y eksenine teğet | $r = \lvert a \rvert$ | $(x - a)^2 + (y - b)^2 = a^2$ |
| x eksenine teğet | $r = \lvert b \rvert$ | $(x - a)^2 + (y - b)^2 = b^2$ |

$r^2 = |a|^2 = a^2$ olduğundan denklemde mutlak değer gerekmez.

**Örnek.** Merkezi y ekseni üzerinde olan ve x eksenine teğet olan bir çember $(4, 4)$ noktasından geçiyorsa yarıçapı kaçtır?

İki koşulu birlikte kullan. Merkez y ekseninde: $M(0, b)$. x eksenine teğet: $r = |b|$. Denklem $x^2 + (y - b)^2 = b^2$. $(4, 4)$ yerine yazılırsa $16 + 16 - 8b + b^2 = b^2$, yani $8b = 32$, $b = 4$. Yarıçap $4$. Bu çember x eksenine orijinde teğettir.

## Her iki eksene de teğet olan çember

Çember iki eksene de teğet ise merkezin iki eksene uzaklığı da yarıçapa eşittir: $r = |a| = |b|$. Merkez, eksenlerden eşit uzaklıktaki noktalardadır; hangi bölgede olduğu işaretleri belirler.

![Koordinat düzleminde yarıçapı aynı, dört çember; her biri iki eksene de teğet. I. bölgedeki merkez M(r, r), II. bölgedeki M(−r, r), III. bölgedeki M(−r, −r), IV. bölgedeki M(r, −r). Merkezlerden eksenlere kesikli dikmeler çizili.](gorsel/ayt-matematik/23-02-iki-eksen.svg "Dört çemberde de yarıçap aynı. Değişen yalnızca merkezin koordinatlarının işaretidir.")

| Merkezin bölgesi | Merkez | Denklem |
|---|---|---|
| I. bölge | $M(r, r)$ | $(x - r)^2 + (y - r)^2 = r^2$ |
| II. bölge | $M(-r, r)$ | $(x + r)^2 + (y - r)^2 = r^2$ |
| III. bölge | $M(-r, -r)$ | $(x + r)^2 + (y + r)^2 = r^2$ |
| IV. bölge | $M(r, -r)$ | $(x - r)^2 + (y + r)^2 = r^2$ |

**Örnek.** Merkezi II. bölgede olan, iki eksene de teğet ve yarıçapı $3$ birim olan çemberin denklemi: merkez $M(-3, 3)$, denklem $(x + 3)^2 + (y - 3)^2 = 9$.

**Örnek.** Merkezi I. bölgede olan ve iki eksene de teğet olan bir çember $(1, 2)$ noktasından geçiyor. Yarıçapı kaç olabilir?

Denklem $(x - r)^2 + (y - r)^2 = r^2$. Noktayı yerine yaz:

$$(1 - r)^2 + (2 - r)^2 = r^2$$

$$1 - 2r + r^2 + 4 - 4r + r^2 = r^2 \ \Rightarrow\ r^2 - 6r + 5 = 0$$

$(r - 1)(r - 5) = 0$, yani $r = 1$ ya da $r = 5$. Kontrol: $r = 5$ için $(1 - 5)^2 + (2 - 5)^2 = 16 + 9 = 25$. **İki çember** bu koşulu sağlar: biri küçük, biri büyük.

## ÖSYM tuzakları

> **Yarıçapı merkezin koordinatıyla aynı sanmak:** Merkez $M(-4, 1)$ ve çember y eksenine teğet ise $r = |-4| = 4$ olur, $-4$ değil. Uzaklık her zaman pozitiftir.

> **Eksenleri karıştırmak:** y eksenine teğet çemberde yarıçap merkezin **apsisi**nden ($|a|$), x eksenine teğet çemberde **ordinatı**ndan ($|b|$) gelir. "y eksenine teğet, o hâlde $r = |b|$" yanlıştır.

> **"Merkezi eksen üzerinde" ile "eksene teğet"i karıştırmak:** Merkez x ekseni üzerindeyse $b = 0$ olur; x eksenine teğetse $r = |b|$ olur. İlkinde çember x eksenini iki noktada keser, ikincisinde ona tek noktada değer.

> **Bölgeye göre işaretleri ters yazmak:** II. bölgede merkez $(-r, r)$, denklem $(x + r)^2 + (y - r)^2 = r^2$. Merkezin apsisi negatif olduğu için parantezde artı işareti çıkar.

> **İkinci çözümü atmak:** İki eksene teğet ve bir noktadan geçen çemberde $r$ için ikinci dereceden bir denklem çıkar; çoğu zaman iki pozitif kök ve iki çember vardır.

## Kendini dene

### Soru 1
Merkezi orijinde olan bir çember $(6, -8)$ noktasından geçiyor. Bu çemberin y eksenini kestiği noktalardan biri aşağıdakilerden hangisidir?

A) $(0, -14)$
B) $(0, -10)$
C) $(0, -8)$
D) $(0, -6)$
E) $(0, -2)$

**Cevap:** B
**Çözüm:** $r^2 = 36 + 64 = 100$, denklem $x^2 + y^2 = 100$. $x = 0$ için $y = \pm 10$; noktalardan biri $(0, -10)$. $(0, -8)$ verilen noktanın ordinatıdır; $-14$ ve $-2$, koordinatları toplayıp çıkararak bulunur.

### Soru 2
Merkezi $M(-2, 5)$ olan ve x eksenine teğet olan çemberin denklemi aşağıdakilerden hangisidir?

A) $(x - 2)^2 + (y + 5)^2 = 25$
B) $(x + 2)^2 + (y - 5)^2 = 4$
C) $(x + 2)^2 + (y - 5)^2 = 25$
D) $(x - 2)^2 + (y + 5)^2 = 4$
E) $(x + 2)^2 + (y - 5)^2 = 29$

**Cevap:** C
**Çözüm:** x eksenine teğet çemberde $r = |b| = 5$, $r^2 = 25$. Merkez $(-2, 5)$ olduğundan parantezler $(x + 2)$ ve $(y - 5)$. B, y eksenine teğet çemberin yarıçapını ($|a| = 2$) almaktır; E'deki $29$, merkezin orijine uzaklığının karesidir.

### Soru 3
Merkezi IV. bölgede olan ve iki eksene de teğet olan bir çemberin merkezi $y = -2x + 3$ doğrusu üzerindedir. Bu çemberin denklemi aşağıdakilerden hangisidir?

A) $(x - 1)^2 + (y - 1)^2 = 1$
B) $(x - 1)^2 + (y + 1)^2 = 1$
C) $(x + 3)^2 + (y - 3)^2 = 9$
D) $(x - 3)^2 + (y + 3)^2 = 9$
E) $(x - 3)^2 + (y + 3)^2 = 3$

**Cevap:** D
**Çözüm:** IV. bölgede merkez $M(r, -r)$. Doğruya yaz: $-r = -2r + 3$, $r = 3$; merkez $(3, -3)$. A, merkezi I. bölgede olan çemberdir ($r = -2r + 3$ ile $r = 1$); $(1, -1)$ ise doğru üzerinde değildir. E, sağ tarafa $r^2$ yerine $r$ yazmaktır.

## Özet kartı

- Merkez orijinde: $x^2 + y^2 = r^2$.
- Merkez x ekseninde $M(a, 0)$: $(x - a)^2 + y^2 = r^2$; merkez y ekseninde $M(0, b)$: $x^2 + (y - b)^2 = r^2$.
- Teğet olunan eksene merkezin uzaklığı yarıçaptır.
- y eksenine teğet: $r = |a|$; x eksenine teğet: $r = |b|$.
- İki eksene teğet: $r = |a| = |b|$, işaretleri merkezin bölgesi belirler.
- Bir noktadan geçme koşulu, noktayı denkleme yazmaktır; kökleri kontrol et.

## Sonraki adım

Alıştırmaya geç (aşağıdaki düğme). Sonraki ders **Çemberin Genel Denklemi**: bu derste yazdığın parantezli denklemleri açınca $x^2 + y^2 + Dx + Ey + F = 0$ biçimi çıkar. Merkezi ve yarıçapı bu biçimden geri bulmayı öğreneceksin.
