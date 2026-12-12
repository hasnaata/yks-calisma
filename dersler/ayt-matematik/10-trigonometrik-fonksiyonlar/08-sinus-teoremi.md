---
baslik: Sinüs Teoremi
ders: ayt-matematik
sure: 25 dk
kaynak: MEBİ Konu Özeti fb25bafc5d
guncelleme: 2026-12-12
---
# Sinüs Teoremi

<div class="giris" dir="rtl" lang="ar">

**الدرس ده عن إيه؟** عن نظرية الجيب (sinüs teoremi): في أي مثلث، طول كل ضلع على جيب (sinüs) الزاوية اللي قصاده بيدّي نفس الرقم.

- هتحسب ضلع مجهول لو عندك ضلع والزاوية اللي قصاده وزاوية تانية.
- هتلاقي زاوية من الجيب بتاعها، وتعرف إمتى يطلعلك مثلثين ممكنين.
- هتعرف تختار بين نظرية الجيب ونظرية جيب التمام (kosinüs teoremi) حسب المعطيات.

**ليه مهم؟** أسئلة المثلثات في AYT كتير منها بتدّيك زاويتين وضلع، أو نسبة بين الزوايا، والنظرية دي بتحلها في سطرين.

ركّز على فكرة "الضلع وزاويته اللي قصاده"، وكل حاجة هتمشي.

</div>

**Bu dersin sonunda:** bir kenarı ve karşısındaki açısı bilinen üçgende öbür kenarları ve açıları sinüs teoremiyle bulabilecek, iki çözümün mümkün olduğu durumu tanıyabilecek ve bir soruda sinüs mü kosinüs teoremi mi kullanacağına karar verebileceksin.

> **AYT'de yeri:** "İki açısı ve bir kenarı verilen üçgende istenen kenar kaçtır?", "Açıları belli bir oranda olan üçgenin kenarları hangi oranda?", "$\sin A : \sin B : \sin C$ verilen üçgenin en büyük açısı?" gibi sorular gelir. Uzaklık ve yükseklik ölçme problemleri de çoğunlukla bu teoremle çözülür.

## Önce hatırla

<details><summary>Kosinüs teoreminden: $|AB| = 3$, $|AC| = 8$ ve $m(\widehat{A}) = 60^\circ$ ise $|BC|$ kaçtır?</summary>
$|BC|^2 = 9 + 64 - 2 \cdot 3 \cdot 8 \cdot \frac{1}{2} = 73 - 24 = 49$, $|BC| = 7$. İki kenar ve **aradaki** açı verildiği için kosinüs teoremi kullanıldı.
</details>

<details><summary>Üç kenardan açıya: kenarları $4$, $5$ ve $6$ olan üçgende $6$ birimlik kenarın karşısındaki açının kosinüsü kaçtır?</summary>
$\cos\theta = \dfrac{16 + 25 - 36}{2 \cdot 4 \cdot 5} = \dfrac{5}{40} = \dfrac{1}{8}$. Pozitif çıktığı için bu açı (üçgenin en büyük açısı) dardır.
</details>

## Teorem

Kosinüs teoremi bir kenarı **aradaki** açıyla bağlıyordu. Sinüs teoremi ise her kenarı **karşısındaki** açıyla eşleştirir.

![ABC üçgeni. a kenarı (BC) ve A açısı mavi, b kenarı (AC) ve B açısı yeşil, c kenarı (AB) ve C açısı kırmızı.](gorsel/ayt-matematik/10-08-teorem.svg "Aynı renkteki kenar ve açı karşılıklıdır. Teorem bu üç çifti eşitler.")

**Kural (sinüs teoremi).** Her $ABC$ üçgeninde

$$\frac{a}{\sin A} = \frac{b}{\sin B} = \frac{c}{\sin C}$$

Yani **her kenarın, karşısındaki açının sinüsüne oranı aynıdır**. Bir kenarı ve karşısındaki açıyı biliyorsan bu ortak oranı bilirsin; öbür kenar–açı çiftlerinden biri yarım verildiyse eksik olanı bulursun.

### Neden doğru? (ispat)

$A$ köşesinden $[BC]$'ye $AH$ yüksekliğini çiz, $|AH| = h$ olsun.

![ABC üçgeninde A'dan BC'ye kırmızı kesikli AH yüksekliği, uzunluğu h. Sol taraftaki ABH dik üçgeni sarı; B açısı işaretli.](gorsel/ayt-matematik/10-08-ispat.svg "Sarı ABH dik üçgeninde h, B açısının karşısındaki dik kenardır: sin B = h / c.")

1. $ABH$ dik üçgeninde $\sin B = \dfrac{h}{c}$, yani $h = c\sin B$.
2. Alan: $A(ABC) = \dfrac{a \cdot h}{2} = \dfrac{a\,c\sin B}{2}$.
3. Öbür köşelerden yükseklik çizilirse aynı yolla $A(ABC) = \dfrac{a\,b\sin C}{2} = \dfrac{b\,c\sin A}{2}$ bulunur.
4. Üç ifade aynı alana eşit. Hepsini $\dfrac{a\,b\,c}{2}$'ye böl: $\dfrac{\sin B}{b} = \dfrac{\sin C}{c} = \dfrac{\sin A}{a}$.
5. Kesirleri ters çevir: $\dfrac{a}{\sin A} = \dfrac{b}{\sin B} = \dfrac{c}{\sin C}$.

## Bir kenar bulmak

**Örnek 1.** $ABC$ üçgeninde $m(\widehat{A}) = 120^\circ$, $m(\widehat{B}) = 30^\circ$ ve $|BC| = 6\sqrt{3}$ ise $|AC|$ kaçtır?

1. $|BC| = a$, karşısında $A = 120^\circ$: tam bir çift. Aranan $|AC| = b$, karşısında $B = 30^\circ$.
2. $\dfrac{6\sqrt{3}}{\sin 120^\circ} = \dfrac{b}{\sin 30^\circ}$. $\sin 120^\circ = \sin 60^\circ = \dfrac{\sqrt{3}}{2}$ olduğundan sol taraf $\dfrac{6\sqrt{3}}{\sqrt{3}/2} = 12$.
3. $b = 12 \cdot \sin 30^\circ = 12 \cdot \dfrac{1}{2} = 6$.

Kontrol: $30^\circ < 120^\circ$ ve $6 < 6\sqrt{3}$. Küçük açının karşısında küçük kenar var.

İki açı verilmişse üçüncü açı her zaman $180^\circ$'den çıkarılarak bulunur. Bu yüzden "iki açı ve herhangi bir kenar" verilen her soru sinüs teoremiyle çözülür.

## Kenarlar sinüslerle orantılıdır

Teoremdeki ortak orana $k$ dersen $a = k\sin A$, $b = k\sin B$, $c = k\sin C$ olur:

$$a : b : c = \sin A : \sin B : \sin C$$

**Örnek 2.** Açıları $1 : 1 : 4$ oranında olan üçgenin kenarları hangi oranda?

1. $x + x + 4x = 180^\circ$, $x = 30^\circ$: açılar $30^\circ$, $30^\circ$, $120^\circ$.
2. $a : b : c = \sin 30^\circ : \sin 30^\circ : \sin 120^\circ = \frac{1}{2} : \frac{1}{2} : \frac{\sqrt{3}}{2} = 1 : 1 : \sqrt{3}$.

**Kural.** Kenarlar **açılarla değil, açıların sinüsleriyle** orantılıdır. Ama sıralama korunur: bir üçgende **büyük açının karşısında büyük kenar** bulunur.

> **Tuzak:** Açılar $1 : 1 : 4$ diye kenarları da $1 : 1 : 4$ sanmak. Böyle bir üçgen olamaz bile ($1 + 1 < 4$).

## Bir açı bulmak

**Örnek 3.** $ABC$ üçgeninde $|BC| = 6$, $|AC| = 2\sqrt{3}$ ve $m(\widehat{A}) = 60^\circ$ ise $m(\widehat{B})$ kaçtır?

1. $\dfrac{6}{\sin 60^\circ} = \dfrac{2\sqrt{3}}{\sin B}$, buradan $\sin B = \dfrac{2\sqrt{3} \cdot \frac{\sqrt{3}}{2}}{6} = \dfrac{3}{6} = \dfrac{1}{2}$.
2. $\sin B = \frac{1}{2}$ olan iki açı var: $30^\circ$ ve $150^\circ$ (çünkü $\sin(180^\circ - \theta) = \sin\theta$).
3. $150^\circ + 60^\circ > 180^\circ$, olamaz. Ayrıca $b < a$ olduğu için $B < A$ olmalı. $m(\widehat{B}) = 30^\circ$.

**Örnek 4 (iki üçgen).** $m(\widehat{A}) = 30^\circ$, $|AC| = 5\sqrt{2}$ ve $|BC| = 5$ ise $m(\widehat{B})$ ne olabilir?

$\sin B = \dfrac{5\sqrt{2} \cdot \frac{1}{2}}{5} = \dfrac{\sqrt{2}}{2}$, yani $B = 45^\circ$ ya da $B = 135^\circ$. İkisinde de açı toplamı $180^\circ$'yi aşmıyor ($30 + 135 = 165$). Bu kez **iki üçgen** de vardır.

![A köşesinden sağa çıkan ışın, A'daki açı 30°. AC = 5√2. C'den 5 birim uzaklıktaki noktalar ışını iki yerde keser: B₁ noktasında açı 135° (sarı üçgen), B₂ noktasında açı 45° (yeşil üçgen).](gorsel/ayt-matematik/10-08-iki-ucgen.svg "C merkezli, 5 yarıçaplı yay ışını iki noktada keser. İki üçgen de verilen bilgileri sağlar.")

**Kural.** Sinüs teoremiyle açı bulunca $\theta$ ve $180^\circ - \theta$ adaylarının ikisini de dene. Açı toplamı $180^\circ$'yi aşan aday atılır. Bilinen açının karşısındaki kenar **büyükse** ($a \ge b$) aranan açı küçüktür, tek çözüm kalır; **küçükse** iki çözüm çıkabilir.

## Çevrel çember: ortak oran $2R$

Ortak oranın bir anlamı da var: üçgenin üç köşesinden geçen çembere **çevrel çember** denir, yarıçapı $R$ ise

$$\frac{a}{\sin A} = \frac{b}{\sin B} = \frac{c}{\sin C} = 2R$$

Neden: $B$'den geçen çapı çiz, öbür ucu $D$ olsun. $D$ ile $A$ aynı $BC$ yayını gören çevre açılar olduğu için $m(\widehat{BDC}) = m(\widehat{A})$; çapı gören $\widehat{BCD}$ açısı da $90^\circ$'dir. $BCD$ dik üçgeninde $\sin A = \dfrac{a}{2R}$. ($A$ geniş açıysa $D$ yayın öbür yanına düşer ve $m(\widehat{BDC}) = 180^\circ - m(\widehat{A})$ olur; iki açının sinüsü eşit olduğu için sonuç değişmez.)

**Örnek 5.** $|BC| = 6$ ve $m(\widehat{A}) = 30^\circ$ ise çevrel çemberin yarıçapı: $2R = \dfrac{6}{1/2} = 12$, $R = 6$.

## Hangi teorem?

![Karar şeması: Üçgende ne verilmiş? Bir kenar ve karşı açısı varsa sinüs teoremi. Yoksa, iki kenar ve aradaki açı ya da üç kenar verilmişse kosinüs teoremi.](gorsel/ayt-matematik/10-08-karar.svg "Önce kenar ve karşı açı çifti ara. İki açı verilmişse üçüncüsünü bulunca çift hep ortaya çıkar.")

| Verilenler | Kullan |
|---|---|
| İki açı ve bir kenar | Sinüs teoremi (önce üçüncü açı) |
| İki kenar ve birinin karşısındaki açı | Sinüs teoremi (iki çözüm olabilir) |
| İki kenar ve aradaki açı | Kosinüs teoremi |
| Üç kenar | Kosinüs teoremi |

## ÖSYM tuzakları

> **Kenarı yanlış açıyla eşlemek:** $a$ her zaman $A$ açısıyla, yani **karşısındaki** açıyla eşleşir. Kenarın uçlarındaki açılar teoremde onunla aynı kesre girmez.

> **Oranı ters kurmak:** $\dfrac{a}{\sin A} = \dfrac{b}{\sin B}$ ise $b = a \cdot \dfrac{\sin B}{\sin A}$. Sinüsleri yer değiştiren yanlış kenarı bulur; büyük açıya büyük kenar düşüyor mu diye kontrol et.

> **Kenarları açılarla orantılı sanmak:** $a : b : c = \sin A : \sin B : \sin C$, açıların kendisiyle değil.

> **İkinci açıyı unutmak:** $\sin B = \frac{1}{2}$ ise $B = 30^\circ$ ya da $150^\circ$. Açı toplamını kontrol etmeden birini atma ya da ikisini de kabul etme.

> **$2R$ ile $R$'yi karıştırmak:** Ortak oran çapa ($2R$) eşittir; yarıçap için ikiye böl.

## Kendini dene

### Soru 1
$ABC$ üçgeninde $m(\widehat{A}) = 45^\circ$, $m(\widehat{B}) = 75^\circ$ ve $|BC| = 6\sqrt{2}$ olduğuna göre $|AB|$ kaçtır?

A) $4\sqrt{3}$
B) $6\sqrt{2}$
C) $6\sqrt{3}$
D) $12$
E) $12\sqrt{2}$

**Cevap:** C
**Çözüm:** $m(\widehat{C}) = 180^\circ - 45^\circ - 75^\circ = 60^\circ$; $|AB| = c$, $C$'nin karşısında. $\dfrac{6\sqrt{2}}{\sin 45^\circ} = \dfrac{c}{\sin 60^\circ}$: $\dfrac{6\sqrt{2}}{\sqrt{2}/2} = 12$, $c = 12 \cdot \dfrac{\sqrt{3}}{2} = 6\sqrt{3}$. Oranı ters kuran $4\sqrt{3}$ bulur; ama $60^\circ > 45^\circ$ olduğu için $c > 6\sqrt{2}$ olmalıdır.

### Soru 2
$ABC$ üçgeninde $m(\widehat{A}) = 50^\circ$ ve $m(\widehat{B}) = 60^\circ$'dir. $a = |BC|$, $b = |AC|$, $c = |AB|$ olduğuna göre aşağıdaki sıralamalardan hangisi doğrudur?

A) $a < b < c$
B) $a < c < b$
C) $b < a < c$
D) $c < b < a$
E) $c < a < b$

**Cevap:** A
**Çözüm:** $m(\widehat{C}) = 180^\circ - 110^\circ = 70^\circ$. Açılar $A < B < C$, kenarlar da karşılarındaki açılarla aynı sırada: $a < b < c$. D, sıralamayı ters çeviren cevaptır; büyük açının karşısında büyük kenar bulunur.

### Soru 3
$ABC$ üçgeninde $\sin A : \sin B : \sin C = 2 : 3 : 4$ ve üçgenin çevresi $27$ birimdir. Buna göre en uzun kenar kaç birimdir?

A) $4$
B) $8$
C) $9$
D) $12$
E) $16$

**Cevap:** D
**Çözüm:** Kenarlar sinüslerle orantılı: $a = 2k$, $b = 3k$, $c = 4k$. $9k = 27$, $k = 3$; kenarlar $6$, $9$, $12$. En uzun kenar $12$. $9$ ortanca kenardır; $4$ ise oranın kendisidir.

## Özet kartı

- $\dfrac{a}{\sin A} = \dfrac{b}{\sin B} = \dfrac{c}{\sin C} = 2R$; her kenar **karşısındaki** açıyla eşleşir.
- Bir kenar–karşı açı çifti biliniyorsa sinüs teoremi; iki kenar ve aradaki açı ya da üç kenar varsa kosinüs teoremi.
- $a : b : c = \sin A : \sin B : \sin C$; büyük açının karşısında büyük kenar.
- $\sin\theta$'dan açı bulurken $\theta$ ve $180^\circ - \theta$'yı dene; açı toplamı $180^\circ$'yi aşan atılır.
- İspat alandan gelir: $A(ABC) = \frac{1}{2}bc\sin A = \frac{1}{2}ac\sin B = \frac{1}{2}ab\sin C$.

## Sonraki adım

Alıştırmaya geç (aşağıdaki düğme). Sonraki ders **Periyot ve Periyodik Fonksiyon**: üçgenlerden çıkıp sinüs ve kosinüsü fonksiyon olarak ele alacaksın; değerlerinin neden belli aralıklarla tekrar ettiğini göreceksin.
