---
baslik: Bir Doğru ile Bir Çemberin Birbirine Göre Durumları
ders: ayt-matematik
sure: 25 dk
kaynak: MEBİ Konu Özeti b3729e929a
guncelleme: 2026-12-12
---
# Bir Doğru ile Bir Çemberin Birbirine Göre Durumları

<div class="giris" dir="rtl" lang="ar">

**الدرس ده عن إيه؟** عن خط مستقيم (doğru) ودايرة (çember) في المستوى: هل الخط بيقطع الدايرة في نقطتين، ولا بيلمسها في نقطة واحدة بس، ولا بعيد عنها خالص؟

- هتعرف تحكم بمقارنة بُعد المركز (merkez) عن الخط بنص القطر (yarıçap).
- هتتعلم الطريقة التانية: تعوّض معادلة الخط في معادلة الدايرة وتبص على المميّز (diskriminant).
- هتحسب طول الوتر (kiriş) اللي الخط بيعمله جوه الدايرة، وتلاقي نقطة التماس (teğet noktası).

**ليه مهم؟** أسئلة «الخط مماس (teğet) للدايرة، يبقى k كام؟» و«طول الوتر كام؟» بتتكرر في AYT.

كل اللي محتاجه معادلة الدايرة وقانون البُعد بين نقطة وخط، وإنت عارفهم خلاص.

</div>

**Bu dersin sonunda:** bir doğru ile bir çemberin kesişip kesişmediğine iki yolla (merkezin doğruya uzaklığı ve diskriminant) karar verebilecek, teğet olma koşulundan bilinmeyeni bulabilecek ve kesim noktalarını ya da kiriş uzunluğunu hesaplayabileceksin.

> **AYT'de yeri:** "Doğru çembere teğet olduğuna göre $k$ kaçtır?", "Doğrunun çemberden ayırdığı kirişin uzunluğu kaç birimdir?", "Doğru çemberi iki noktada kestiğine göre $n$'nin alabileceği tam sayı değerleri kaç tanedir?" ve "Çember üzerindeki bir noktanın doğruya en kısa uzaklığı kaçtır?" kalıpları gelir. Çember konusunun en sık sorulan bölümüdür.

## Önce hatırla

<details><summary>Çemberin genel denkleminden: $x^2 + y^2 - 4x + 6y - 12 = 0$ çemberinin merkezi ve yarıçapı nedir?</summary>
$D = -4$, $E = 6$, $F = -12$. Merkez $M\left(-\frac{D}{2}, -\frac{E}{2}\right) = (2, -3)$. Yarıçap $r = \frac{1}{2}\sqrt{D^2 + E^2 - 4F} = \frac{1}{2}\sqrt{16 + 36 + 48} = \frac{1}{2} \cdot 10 = 5$.
</details>

<details><summary>Doğrunun analitik incelenmesinden: $P(1, 2)$ noktasının $3x + 4y + 4 = 0$ doğrusuna uzaklığı kaç birimdir?</summary>
$P(x_0, y_0)$ noktasının $ax + by + c = 0$ doğrusuna uzaklığı $\frac{|ax_0 + by_0 + c|}{\sqrt{a^2 + b^2}}$ formülüyle bulunur: $\frac{|3 + 8 + 4|}{\sqrt{9 + 16}} = \frac{15}{5} = 3$. Bu derste bu formülü çemberin merkezi için kullanacaksın.
</details>

## Üç durum

Bir doğru ile bir çember düzlemde üç biçimde durabilir:

| Durum | Ortak nokta sayısı | Adı |
|---|---|---|
| Doğru çemberin dışından geçer | 0 | Kesmez |
| Doğru çembere bir noktada değer | 1 | Teğet (değme noktası: teğet noktası) |
| Doğru çemberin içinden geçer | 2 | Keser (çemberden bir **kiriş** ayırır) |

Hangi durumun olduğunu anlamanın iki yolu var: **merkezin doğruya uzaklığı** ve **ortak çözüm (diskriminant)**.

## Yol 1: Merkezin doğruya uzaklığı

**Örnek.** $(x - 2)^2 + (y - 1)^2 = 25$ çemberinin merkezi $M(2, 1)$, yarıçapı $r = 5$'tir. Birbirine paralel üç doğru alalım ve $M$'nin her birine uzaklığını bulalım:

- $d_1\colon 3x + 4y + 5 = 0$ için $\dfrac{|3 \cdot 2 + 4 \cdot 1 + 5|}{\sqrt{3^2 + 4^2}} = \dfrac{15}{5} = 3$. $3 < 5$, doğru çemberi **iki noktada keser**.
- $d_2\colon 3x + 4y - 35 = 0$ için $\dfrac{|6 + 4 - 35|}{5} = \dfrac{25}{5} = 5$. Uzaklık yarıçapa eşit, doğru çembere **teğettir**.
- $d_3\colon 3x + 4y + 20 = 0$ için $\dfrac{|6 + 4 + 20|}{5} = \dfrac{30}{5} = 6$. $6 > 5$, doğru çemberi **kesmez**.

![Merkezi M olan, yarıçapı 5 birim bir çember ve ona paralel üç doğru. Mavi d1 çemberin içinden geçiyor, M'ye uzaklığı 3. Yeşil d2 çembere tek noktada değiyor, uzaklığı 5. Kırmızı d3 çemberin dışında kalıyor, uzaklığı 6. M'den doğrulara inen dikmenin ayakları H1, H2, H3 ile gösterilmiş.](gorsel/ayt-matematik/23-04-uc-durum.svg "Kesikli çizgi M'den doğrulara inen dikmedir. Dikmenin boyunu yarıçapla (5) karşılaştır: küçükse keser, eşitse teğet, büyükse kesmez.")

**Kural.** Merkezi $M$, yarıçapı $r$ olan çember ile $d$ doğrusu verilsin. $H$, $M$'den $d$'ye inen dikmenin ayağı olmak üzere:

| $\lvert MH \rvert$ ile $r$ | Durum |
|---|---|
| $\lvert MH \rvert > r$ | Doğru çemberi kesmez. |
| $\lvert MH \rvert = r$ | Doğru çembere teğettir; teğet noktası $H$'dir. |
| $\lvert MH \rvert < r$ | Doğru çemberi iki noktada keser. |

$|MH|$, "noktanın doğruya uzaklığı" formülüyle hesaplanır. Doğru $y = mx + n$ biçiminde verildiyse önce $mx - y + n = 0$ biçimine getir.

Teğet durumunda $MH$ yarıçapı teğet doğrusuna **diktir**. Çember üzerindeki bir noktadan çizilen teğeti yazarken bu özellik kullanılır: teğet, o noktadan geçen ve o noktadaki yarıçapa dik olan doğrudur.

### Teğet olma koşulundan bilinmeyen bulma

**Örnek.** $3x + 4y + k = 0$ doğrusu $(x - 2)^2 + (y - 1)^2 = 25$ çemberine teğet ise $k$ kaçtır?

$$\frac{|6 + 4 + k|}{5} = 5 \quad\Rightarrow\quad |10 + k| = 25 \quad\Rightarrow\quad k = 15 \ \text{ ya da } \ k = -35$$

İki cevap çıkması doğaldır: belli bir eğimdeki teğetlerden biri çemberin bir yanında, öbürü karşı yanındadır. $k = -35$ yukarıdaki $d_2$ doğrusudur.

> **Tuzak:** Mutlak değerli denklemin iki çözümü vardır. $|10 + k| = 25$ denkleminden yalnızca $k = 15$'i alan, öbür teğeti kaybeder. Soru "değerlerin toplamı" diye sorarsa ikisi de gerekir.

### Kiriş uzunluğu

Doğru çemberi $A$ ve $B$ noktalarında kesiyorsa $[AB]$ bir kiriştir. Merkezden kirişe inen dikme kirişi **iki eş parçaya** böler.

**Örnek.** Yukarıdaki $d_1\colon 3x + 4y + 5 = 0$ doğrusunun $(x - 2)^2 + (y - 1)^2 = 25$ çemberinden ayırdığı kirişin uzunluğunu bulalım.

![Koordinat düzleminde M(2, 1) merkezli, 5 yarıçaplı çember ve onu A ile B noktalarında kesen d doğrusu. M'den d'ye inen dikme MH sarı, uzunluğu 3. MB yarıçapı yeşil, uzunluğu 5. HB parçası kırmızı, uzunluğu 4. H noktasında dik açı işareti var.](gorsel/ayt-matematik/23-04-kiris.svg "MHB dik üçgeninde hipotenüs yarıçaptır. Pisagor bağıntısı HB = 4 verir, kiriş bunun iki katıdır.")

$|MH| = 3$ ve $|MB| = r = 5$. $MHB$ dik üçgeninde

$$|HB| = \sqrt{5^2 - 3^2} = \sqrt{16} = 4, \qquad |AB| = 2 \cdot 4 = 8$$

Kontrol: Kesim noktaları $A(-3, 1)$ ve $B(3{,}4;\ -3{,}8)$'dir. $|AB| = \sqrt{6{,}4^2 + 4{,}8^2} = \sqrt{64} = 8$.

**Kural.** Merkezin doğruya uzaklığı $d$, yarıçap $r$ ise ($d < r$) kiriş uzunluğu

$$|AB| = 2\sqrt{r^2 - d^2}$$

## Yol 2: Ortak çözüm ve diskriminant

**Örnek.** $x^2 + y^2 - 2x + 4y - 4 = 0$ çemberi ile $y = x$ doğrusunun ortak noktalarını bulalım.

Ortak noktalar iki denklemi birlikte sağlar. Çember denkleminde $y$ yerine $x$ yaz:

$$x^2 + x^2 - 2x + 4x - 4 = 0 \quad\Rightarrow\quad 2x^2 + 2x - 4 = 0 \quad\Rightarrow\quad x^2 + x - 2 = 0$$

$\Delta = 1^2 - 4 \cdot 1 \cdot (-2) = 9 > 0$; iki farklı kök var: $(x + 2)(x - 1) = 0$, $x = 1$ ya da $x = -2$. Kökler kesim noktalarının **apsisleridir**; ordinatları doğrudan bul: $y = x$. Kesim noktaları $(1, 1)$ ve $(-2, -2)$.

![Koordinat düzleminde M(1, −2) merkezli, 3 yarıçaplı çember ve y = x doğrusu. Doğru çemberi (1, 1) ve (−2, −2) noktalarında kesiyor; bu noktalardan x eksenine kırmızı noktalı dikmeler iniyor, eksende 1 ve −2 işaretli.](gorsel/ayt-matematik/23-04-ortak-cozum.svg "Kırmızı noktalı çizgiler, ikinci dereceden denklemin kökleri olan 1 ve −2'nin kesim noktalarının apsisleri olduğunu gösterir.")

**Kural.** $x^2 + y^2 + Dx + Ey + F = 0$ çemberi ile $y = mx + n$ doğrusu için çember denkleminde $y$ yerine $mx + n$ yazılır ve $ax^2 + bx + c = 0$ denklemi elde edilir. $\Delta = b^2 - 4ac$ olmak üzere:

| $\Delta$ | Denklemin kökleri | Durum |
|---|---|---|
| $\Delta < 0$ | Gerçek kök yok | Doğru çemberi kesmez. |
| $\Delta = 0$ | Çift katlı kök | Doğru çembere teğettir; kök teğet noktasının apsisidir. |
| $\Delta > 0$ | İki farklı kök | Doğru çemberi iki noktada keser; kökler kesim noktalarının apsisleridir. |

### Teğet noktası

**Örnek.** $x^2 + y^2 = 8$ çemberi ile $y = -x + 4$ doğrusu:

$$x^2 + (4 - x)^2 = 8 \;\Rightarrow\; 2x^2 - 8x + 8 = 0 \;\Rightarrow\; x^2 - 4x + 4 = 0 \;\Rightarrow\; (x - 2)^2 = 0$$

$\Delta = 16 - 16 = 0$, çift katlı kök $x = 2$. Doğru çembere teğettir, teğet noktası $(2,\ -2 + 4) = (2, 2)$.

### Parametreli soru: iki yol aynı sonucu verir

**Örnek.** $y = x + n$ doğrusu $x^2 + y^2 = 8$ çemberine teğet ise $n$ kaçtır?

- **Diskriminant ile:** $x^2 + (x + n)^2 = 8 \Rightarrow 2x^2 + 2nx + n^2 - 8 = 0$. $\Delta = 4n^2 - 8(n^2 - 8) = 64 - 4n^2 = 0$, $n = 4$ ya da $n = -4$.
- **Uzaklık ile:** Merkez $(0, 0)$, $r = \sqrt{8} = 2\sqrt{2}$. Doğru $x - y + n = 0$: $\dfrac{|n|}{\sqrt{2}} = 2\sqrt{2}$, $|n| = 4$.

Önceki örnekteki $y = -x + 4$ doğrusu da bu çembere teğetti; $y = x + 4$ ise başka bir teğettir.

![Karar şeması: Soru ne istiyor? Kesim ya da teğet noktası isteniyorsa y'yi çember denklemine yaz, Δ'ya bak, kökler apsistir. Durum, parametre ya da kiriş uzunluğu isteniyorsa merkez M ve yarıçap r'yi bul, M'nin uzaklığını r ile kıyasla.](gorsel/ayt-matematik/23-04-yontem.svg "Nokta isteniyorsa ortak çözüm, yalnızca durum ya da uzunluk isteniyorsa merkez–uzaklık yolu daha kısadır.")

## Çember üzerindeki noktanın doğruya uzaklığı

**Örnek.** $(x - 2)^2 + (y - 1)^2 = 25$ çemberi üzerindeki noktaların $d_3\colon 3x + 4y + 20 = 0$ doğrusuna uzaklığı en az ve en çok kaçtır?

Merkezin $d_3$'e uzaklığı $6$, yarıçap $5$. Doğruya en yakın nokta, merkezden doğruya inen dikme üzerinde, doğru tarafındaki noktadır: $6 - 5 = 1$. En uzak nokta aynı dikmenin öbür ucundadır: $6 + 5 = 11$.

**Kural.** Doğru çemberi kesmiyorsa ($d > r$) çember üzerindeki bir noktanın doğruya en kısa uzaklığı $d - r$, en uzun uzaklığı $d + r$'dir.

## ÖSYM tuzakları

> **Çemberi standart biçime getirmeden merkezi okumak:** $(x + 3)^2 + (y - 1)^2 = 4$ çemberinin merkezi $(-3, 1)$'dir, $(3, -1)$ değil. Genel denklemde merkez $\left(-\frac{D}{2}, -\frac{E}{2}\right)$'dir.

> **Uzaklığı $r^2$ ile karşılaştırmak:** $x^2 + y^2 = 9$ çemberinde $r = 3$'tür. Uzaklık $r$ ile karşılaştırılır, $9$ ile değil.

> **Mutlak değerin ikinci kökünü atmak:** Teğet koşulu $|\ldots| = r\sqrt{a^2 + b^2}$ biçiminde iki çözüm verir.

> **Yarım kirişi kiriş sanmak:** $\sqrt{r^2 - d^2}$ kirişin yarısıdır; kiriş $2\sqrt{r^2 - d^2}$'dir.

> **Eşitliği yanlış yere koymak:** Teğet doğrunun çemberle bir ortak noktası vardır. Bu yüzden "ortak noktası olmasın" koşulu $d > r$ (eşitlik yok), "en az bir ortak noktası olsun" koşulu $d \le r$ (eşitlik var) biçiminde yazılır.

## Kendini dene

### Soru 1
$4x + 3y + k = 0$ doğrusu $x^2 + y^2 - 6x + 2y + 1 = 0$ çemberine teğettir.

Buna göre $k$'nin alabileceği değerlerin toplamı kaçtır?

A) $-24$
B) $-18$
C) $-9$
D) $6$
E) $18$

**Cevap:** B
**Çözüm:** Merkez $(3, -1)$, $r = \frac{1}{2}\sqrt{36 + 4 - 4} = 3$. Teğet koşulu $\frac{|12 - 3 + k|}{5} = 3$, yani $|9 + k| = 15$: $k = 6$ ya da $k = -24$. Toplam $-18$. Yalnızca bir kökü alan $6$ ya da $-24$ işaretler.

### Soru 2
$y = 2x + n$ doğrusu ile $x^2 + y^2 = 5$ çemberinin hiç ortak noktası yoktur.

Buna göre $n$'nin alabileceği en küçük pozitif tam sayı değeri kaçtır?

A) 3
B) 4
C) 5
D) 6
E) 7

**Cevap:** D
**Çözüm:** $x^2 + (2x + n)^2 = 5 \Rightarrow 5x^2 + 4nx + n^2 - 5 = 0$. Ortak nokta olmaması için $\Delta = 16n^2 - 20(n^2 - 5) = 100 - 4n^2 < 0$, yani $n^2 > 25$. Pozitif tam sayılarda $n \ge 6$. $n = 5$'te $\Delta = 0$, doğru teğettir ve bir ortak noktası vardır.

### Soru 3
$x - y + 1 = 0$ doğrusu $x^2 + y^2 = 25$ çemberini $A$ ve $B$ noktalarında kesmektedir.

Buna göre $[AB]$ kirişinin orta noktası aşağıdakilerden hangisidir?

A) $\left(\frac{1}{2}, -\frac{1}{2}\right)$
B) $(-1, 0)$
C) $\left(-\frac{1}{2}, \frac{1}{2}\right)$
D) $(0, 1)$
E) $(-1, 1)$

**Cevap:** C
**Çözüm:** Merkezden kirişe inen dikme kirişi iki eş parçaya böler; orta nokta, $O(0, 0)$'dan doğruya inen dikmenin ayağıdır. Doğrunun eğimi $1$, dikmenin eğimi $-1$: $y = -x$. Bunu doğruda yerine yazınca $2x + 1 = 0$, $x = -\frac{1}{2}$, $y = \frac{1}{2}$. Kontrol: kesim noktaları $(3, 4)$ ve $(-4, -3)$, orta noktaları $\left(-\frac{1}{2}, \frac{1}{2}\right)$. $(-1, 1)$ koordinatları toplayıp ikiye bölmeyi unutmaktır; $\left(\frac{1}{2}, -\frac{1}{2}\right)$ işaret hatasıdır.

## Özet kartı

- Merkezin doğruya uzaklığı $d$: $d > r$ kesmez, $d = r$ teğet, $d < r$ iki noktada keser.
- Ortak çözümde $\Delta < 0$ kesmez, $\Delta = 0$ teğet, $\Delta > 0$ keser; kökler kesim noktalarının apsisleridir.
- Teğet koşulundan bilinmeyen: $\frac{|ax_0 + by_0 + c|}{\sqrt{a^2 + b^2}} = r$; genelde iki çözüm vardır.
- Teğet noktasında yarıçap teğete diktir.
- Kiriş uzunluğu $2\sqrt{r^2 - d^2}$.
- Çember üzerindeki noktanın doğruya en kısa uzaklığı $d - r$, en uzun uzaklığı $d + r$ ($d > r$ iken).

## Sonraki adım

Alıştırmaya geç (aşağıdaki düğme). Sonraki ders **Öteleme Dönüşümü**: bir noktayı, doğruyu ya da çemberi düzlemde kaydırmayı öğreneceksin. Ötelenen bir çemberin yeni konumda bir doğruya teğet olup olmadığını bu dersteki uzaklık yoluyla bulacaksın.
