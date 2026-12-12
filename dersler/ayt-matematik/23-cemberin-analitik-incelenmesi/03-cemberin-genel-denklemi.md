---
baslik: Çemberin Genel Denklemi
ders: ayt-matematik
sure: 20 dk
kaynak: MEBİ Konu Özeti dad82e7a7d
guncelleme: 2026-12-12
---
# Çemberin Genel Denklemi

<div class="giris" dir="rtl" lang="ar">

**الدرس ده عن إيه؟** عن المعادلة العامة للدايرة (çemberin genel denklemi)، يعني لما تفك الأقواس في المعادلة القياسية (standart denklem) وتنقل كل الحدود لناحية واحدة فتبقى مساوية للصفر.

- هتعرف تطلّع المركز (merkez) ونصف القطر (yarıçap) من المعادلة دي على طول.
- هتتعلم تحكم: المعادلة دي دايرة، ولا نقطة واحدة، ولا مالهاش أي نقطة خالص.
- هتعرف إمتى معادلة من الدرجة التانية ما تبقاش دايرة، زي لما يكون فيها حد فيه x و y مضروبين في بعض.

**ليه مهم؟** أسئلة كتير عن الدايرة في AYT بتجيلك بالشكل العام ده، وأول خطوة في الحل إنك تلاقي المركز ونصف القطر.

لو فهمت إزاي المعادلة اتكونت، القواعد هتطلع لوحدها من غير حفظ.

</div>

**Bu dersin sonunda:** $x^2 + y^2 + Dx + Ey + F = 0$ biçimindeki bir denklemin merkezini ve yarıçapını bulabilecek, denklemin çember, nokta ya da boş küme belirttiğine karar verebileceksin.

> **AYT'de yeri:** "Denklemi verilen çemberin merkezi ve yarıçapı nedir?", "Denklemin çember belirtmesi için $k$ hangi değerleri alabilir?", "Bu denklem bir çember belirttiğine göre $m + n$ kaçtır?" gibi doğrudan sorular gelir. Çemberle ilgili sonraki bütün sorular (doğru ile çember, teğet) bu adımla başlar.

## Önce hatırla

<details><summary>Özel çember denklemlerinden: Merkezi $M(-3, 4)$ olan ve y eksenine teğet olan çemberin denklemi nedir?</summary>
y eksenine teğet çemberde yarıçap merkezin apsisinin mutlak değeridir: $r = |-3| = 3$. Denklem $(x + 3)^2 + (y - 4)^2 = 9$.
</details>

<details><summary>Özel çember denklemlerinden: Merkezi III. bölgede olan, iki eksene de teğet ve yarıçapı $2$ olan çemberin denklemi nedir?</summary>
III. bölgede merkez $(-r, -r) = (-2, -2)$. Denklem $(x + 2)^2 + (y + 2)^2 = 4$.
</details>

## Parantezleri açınca ne olur?

**Örnek.** $(x - 2)^2 + (y + 3)^2 = 16$ denklemindeki parantezleri aç.

$$x^2 - 4x + 4 + y^2 + 6y + 9 = 16$$

Bütün terimleri sola topla:

$$x^2 + y^2 - 4x + 6y - 3 = 0$$

Bu biçimde merkez ve yarıçap artık gözle görünmüyor. Ama katsayılar onları saklıyor: $x$'in katsayısı $-4 = -2 \cdot 2$, $y$'nin katsayısı $6 = -2 \cdot (-3)$, sabit terim $-3 = 2^2 + (-3)^2 - 16$.

**Kural.** $M(a, b)$ merkezli, $r$ yarıçaplı çemberin denklemi açılırsa

$$x^2 + y^2 - 2ax - 2by + a^2 + b^2 - r^2 = 0$$

olur. $D = -2a$, $E = -2b$, $F = a^2 + b^2 - r^2$ denirse

$$x^2 + y^2 + Dx + Ey + F = 0$$

elde edilir. Buna çemberin **genel denklemi** denir. Bu denklemde $x^2$ ile $y^2$'nin katsayıları $1$'dir ve $xy$ terimi yoktur.

## Genel denklemden merkez ve yarıçap

**Örnek.** $x^2 + y^2 + 6x - 8y = 0$ çemberinin merkezini ve yarıçapını bul.

**Yol 1: Kareye tamamla.** $x$'li ve $y$'li terimleri ayrı grupla, her birini tam kareye tamamla:

$$(x^2 + 6x + 9) - 9 + (y^2 - 8y + 16) - 16 = 0$$

$$(x + 3)^2 + (y - 4)^2 = 25$$

Merkez $M(-3, 4)$, yarıçap $5$.

**Yol 2: Formül.** $D = 6$, $E = -8$, $F = 0$. $D = -2a$ olduğundan $a = -\frac{D}{2} = -3$; $E = -2b$ olduğundan $b = -\frac{E}{2} = 4$. $F = a^2 + b^2 - r^2$ eşitliğinden $r^2 = a^2 + b^2 - F$; bunu $D$ ve $E$ ile yazınca

$$r = \frac{1}{2}\sqrt{D^2 + E^2 - 4F} = \frac{1}{2}\sqrt{36 + 64 - 0} = \frac{1}{2} \cdot 10 = 5$$

![Koordinat düzleminde M(−3, 4) merkezli, yarıçapı 5 olan mavi çember. Çember orijinden geçiyor; merkezden orijine kırmızı yarıçap çizili, yanında r = 5 yazıyor. Altta denklemi: x kare artı y kare artı 6x eksi 8y eşittir 0.](gorsel/ayt-matematik/23-03-genel.svg "Sabit terim F = 0 olduğu için orijin denklemi sağlar: çember orijinden geçer.")

Bu örnekte $F = 0$. $(0, 0)$ noktası denklemi sağladığı için çember **orijinden geçer**. Genel olarak $F = 0$ ise çember orijinden geçer.

**Kural.** $x^2 + y^2 + Dx + Ey + F = 0$ çemberinde

$$M\left(-\frac{D}{2},\ -\frac{E}{2}\right), \qquad r = \frac{1}{2}\sqrt{D^2 + E^2 - 4F}$$

Merkezi bulmak için $x$'in ve $y$'nin katsayısını $-2$'ye böl.

## Her denklem çember midir?

**Örnek.** $x^2 + y^2 - 2x + 4y + k = 0$ denklemini $k$'nin farklı değerleri için incele.

Kareye tamamla: $(x - 1)^2 + (y + 2)^2 = 5 - k$. Sol taraf, $(x, y)$ noktasının $(1, -2)$'ye uzaklığının karesidir; negatif olamaz.

| $k$ | Sağ taraf $5 - k$ | Denklemin belirttiği |
|---|---|---|
| $-4$ | $9$ | Çember, $r = 3$ |
| $1$ | $4$ | Çember, $r = 2$ |
| $5$ | $0$ | Yalnızca $(1, -2)$ noktası |
| $6$ | $-1$ | Hiçbir nokta (boş küme) |

![Merkezi (1, −2) olan iç içe üç çember: k = −4 için yarıçap 3 (mavi), k = 1 için yarıçap 2 (yeşil), k = 4 için yarıçap 1 (sarı). Merkezdeki kırmızı nokta k = 5 durumunu gösteriyor: tek nokta (1, −2). k = 6 için boş küme yazıyor.](gorsel/ayt-matematik/23-03-kosul.svg "Merkez sabit kalıyor; k büyüdükçe çember küçülüyor, k = 5'te bir noktaya iniyor, sonra hiç nokta kalmıyor.")

Formülle: $D^2 + E^2 - 4F = 4 + 16 - 4k = 20 - 4k$. Bu ifadenin işareti sağ tarafın işaretiyle aynıdır, çünkü $20 - 4k = 4(5 - k)$.

**Kural.** $x^2 + y^2 + Dx + Ey + F = 0$ denkleminde

- $D^2 + E^2 - 4F > 0$ ise denklem bir **çember** belirtir.
- $D^2 + E^2 - 4F = 0$ ise denklem yalnızca bir **nokta** belirtir: $\left(-\frac{D}{2}, -\frac{E}{2}\right)$.
- $D^2 + E^2 - 4F < 0$ ise denklem gerçek sayılarda **çember belirtmez** (çözüm kümesi boştur).

Örnekte çember için $20 - 4k > 0$, yani $k < 5$ olmalıdır.

## İkinci dereceden her denklem çember olamaz

**Örnek.** $(m - 2)x^2 + 4y^2 + (n + 1)xy - 8x + 16y + 4 = 0$ denklemi bir çember belirtiyor. $m$ ve $n$'yi, sonra çemberin merkezini ve yarıçapını bul.

- Çemberin denkleminde $xy$ terimi yoktur: $n + 1 = 0$, $n = -1$.
- $x^2$ ile $y^2$'nin katsayıları eşit olmalı: $m - 2 = 4$, $m = 6$.

Denklem $4x^2 + 4y^2 - 8x + 16y + 4 = 0$ olur. Katsayıları $1$ yapmak için $4$'e böl:

$$x^2 + y^2 - 2x + 4y + 1 = 0$$

Şimdi $D = -2$, $E = 4$, $F = 1$: merkez $(1, -2)$, $r = \frac{1}{2}\sqrt{4 + 16 - 4} = \frac{1}{2} \cdot 4 = 2$. $D^2 + E^2 - 4F = 16 > 0$ olduğundan gerçekten çemberdir.

**Kural.** $Ax^2 + By^2 + Cxy + Dx + Ey + F = 0$ denkleminin çember belirtmesi için

- $C = 0$ olmalı ($xy$ terimi yok),
- $A = B \neq 0$ olmalı ($x^2$ ve $y^2$ katsayıları eşit),
- denklem $A$'ya bölünüp genel çember denklemine getirildikten sonra $D^2 + E^2 - 4F > 0$ olmalı.

![Karar şeması: Ax kare artı By kare artı Cxy artı Dx artı Ey artı F eşittir 0. C = 0 ve A = B ≠ 0 mı? Hayırsa çember değil. Evetse her terimi A'ya böl, sonra D kare artı E kare eksi 4F işaretine bak: pozitifse çember, sıfırsa tek nokta, negatifse boş küme.](gorsel/ayt-matematik/23-03-karar.svg "Önce biçimi denetle, sonra böl, en son D² + E² − 4F işaretine bak. Bölmeden işaret hesaplama.")

## ÖSYM tuzakları

> **Merkezde işareti unutmak:** $x^2 + y^2 - 8x + 2y = 0$ çemberinin merkezi $(4, -1)$'dir, $(-8, 2)$ ya da $(-4, 1)$ değil. Katsayıyı $-2$'ye bölmek gerekir.

> **Bölmeden formül kullanmak:** $2x^2 + 2y^2 - 8x + 4y - 8 = 0$ denkleminde $D = -8$ değildir. Önce $2$'ye böl: $x^2 + y^2 - 4x + 2y - 4 = 0$; şimdi $D = -4$, $E = 2$, $F = -4$, $r = 3$.

> **Yarıçapta $\frac{1}{2}$'yi unutmak:** $r = \frac{1}{2}\sqrt{D^2 + E^2 - 4F}$. Kökün önündeki $\frac{1}{2}$ unutulursa yarıçap iki katı bulunur.

> **Nokta ile çemberi karıştırmak:** "Çember belirtmesi için" denince eşitsizlik **kesin** olur ($> 0$). $D^2 + E^2 - 4F = 0$ durumunda denklem bir noktadır, çember değildir.

> **$F$'yi yarıçap sanmak:** $x^2 + y^2 + Dx + Ey + F = 0$ biçiminde sağ taraf $r^2$ değildir. $F = a^2 + b^2 - r^2$ olduğundan yarıçap formülle ya da kareye tamamlayarak bulunur.

## Kendini dene

### Soru 1
$x^2 + y^2 - 10x + 4y + k = 0$ çemberinin yarıçapı $6$ birim olduğuna göre $k$ kaçtır?

A) $-11$
B) $-7$
C) $-1$
D) $7$
E) $11$

**Cevap:** B
**Çözüm:** Merkez $(5, -2)$ ve $r^2 = a^2 + b^2 - F = 25 + 4 - k = 29 - k$. $29 - k = 36$ ise $k = -7$. Sağ tarafı doğrudan $r^2$ sanıp $25 + 4 + k = 36$ yazan $7$ bulur.

### Soru 2
$(a - 1)x^2 + 3y^2 + (b - 2)xy + 6x - 12y = 0$ denklemi bir çember belirttiğine göre $a + b$ toplamı kaçtır?

A) $3$
B) $4$
C) $5$
D) $6$
E) $8$

**Cevap:** D
**Çözüm:** $xy$ terimi olmamalı: $b - 2 = 0$, $b = 2$. $x^2$ ve $y^2$ katsayıları eşit olmalı: $a - 1 = 3$, $a = 4$. Toplam $6$. Bölünce $x^2 + y^2 + 2x - 4y = 0$ çıkar ve $D^2 + E^2 - 4F = 20 > 0$, gerçekten çemberdir. $a - 1 = 3$ yerine $a = 3$ yazan C'yi seçer.

### Soru 3
Merkezi $M(2, -1)$ olan ve orijinden geçen çemberin denklemi $x^2 + y^2 + Dx + Ey + F = 0$ biçiminde yazılıyor. $D + E + F$ toplamı kaçtır?

A) $-6$
B) $-2$
C) $0$
D) $2$
E) $6$

**Cevap:** B
**Çözüm:** Orijinden geçtiği için $F = 0$. $D = -2a = -4$, $E = -2b = 2$. Toplam $-4 + 2 + 0 = -2$. İşaretleri ters alan ($D = 4$, $E = -2$) $4 - 2 + 0 = 2$ bulur; D seçeneği budur.

## Özet kartı

- Genel denklem: $x^2 + y^2 + Dx + Ey + F = 0$, burada $D = -2a$, $E = -2b$, $F = a^2 + b^2 - r^2$.
- Merkez $\left(-\frac{D}{2}, -\frac{E}{2}\right)$, yarıçap $\frac{1}{2}\sqrt{D^2 + E^2 - 4F}$.
- $D^2 + E^2 - 4F$: pozitifse çember, sıfırsa nokta, negatifse boş küme.
- $F = 0$ ise çember orijinden geçer.
- $Ax^2 + By^2 + Cxy + \dots$ çemberse $C = 0$ ve $A = B \neq 0$; formülden önce $A$'ya böl.
- Kareye tamamlamak, formülü unuttuğunda her zaman çalışır.

## Sonraki adım

Alıştırmaya geç (aşağıdaki düğme). Sonraki ders **Bir Doğru ile Bir Çemberin Birbirine Göre Durumları**: doğrunun denklemini çemberin genel denklemine yerleştirip doğrunun çemberi kesip kesmediğine karar vereceksin. Merkezi ve yarıçapı hızlı bulmak orada ilk adımdır.
