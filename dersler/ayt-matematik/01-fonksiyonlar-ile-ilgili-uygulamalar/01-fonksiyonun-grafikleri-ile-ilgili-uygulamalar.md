---
baslik: Fonksiyonun Grafikleri ile İlgili Uygulamalar
ders: ayt-matematik
sure: 25 dk
kaynak: MEBİ Konu Özeti 7987b08086
guncelleme: 2026-12-12
---
# Fonksiyonun Grafikleri ile İlgili Uygulamalar

<div class="giris" dir="rtl" lang="ar">

**الدرس ده عن إيه؟** عن الدالة الخطية (doğrusal fonksiyon) ورسمتها، وإزاي نستخدمها نوصف حاجات من الحياة زي المكسب والمصاريف والبنزين في العربية.

- هتعرف إن الميل (eğim) هو ظل الزاوية (tanjant) اللي الخط بيعملها مع محور x، وإمتى بيبقى موجب وإمتى سالب.
- هتتعلم تكتب معادلة الخط لو عندك نقطة عليه وميله.
- هتحوّل حكاية زي ورشة بتبيع منتجات لدالتين، وتلاقي نقطة التعادل (başabaş noktası) اللي بعدها يبدأ المكسب.

**ليه مهم؟** ده أول درس في AYT رياضيات، وأسئلة الرسم والمواقف اليومية بتعتمد عليه كتير.

ابدأ براحة، كل قاعدة قبلها مثال محلول خطوة بخطوة.

</div>

**Bu dersin sonunda:** bir doğrunun eğimini iki noktasından ya da x ekseniyle yaptığı açıdan bulup denklemini yazabilecek, gelir–gider, yakıt ve alış–satış gibi durumları doğrusal fonksiyonla modelleyip grafiğini yorumlayabileceksin.

> **AYT'de yeri:** "Eğim açısı $135^\circ$ olan ve $(2, 5)$ noktasından geçen doğru y eksenini nerede keser?", "Grafiği verilen doğrunun denklemi nedir?" gibi doğrudan sorular ile gelir–gider, iki tarife, depo ya da sıcaklık ölçeği gibi bir durumun grafikle verildiği yorum soruları gelir. Bu dersin araçları sonraki bütün fonksiyon konularında kullanılır.

## Önce hatırla

<details><summary>TYT'deki doğrusal fonksiyonlardan: Doğrusal $f$ için $f(1) = 4$ ve $f(3) = 10$ ise $f(x)$ nedir?</summary>
$x$, $2$ birim artınca $f(x)$, $6$ artıyor; bir birimde $3$ artış: $m = \frac{10 - 4}{3 - 1} = 3$. $f(x) = 3x + n$ ve $f(1) = 4$ ise $n = 1$. Sonuç $f(x) = 3x + 1$. Burada $3$ eğim, $1 = f(0)$ doğrunun y eksenini kestiği değerdir.
</details>

<details><summary>TYT'deki trigonometrik oranlardan: $\tan 30^\circ$, $\tan 45^\circ$ ve $\tan 60^\circ$ kaçtır?</summary>
Tanjant, dik üçgende **karşı dik kenarın komşu dik kenara oranıdır**. $\tan 30^\circ = \frac{\sqrt{3}}{3}$, $\tan 45^\circ = 1$, $\tan 60^\circ = \sqrt{3}$. Bu derste doğrunun eğimini bu değerlerle bulacaksın.
</details>

## Fonksiyon bir dönüştürücüdür

"$4 \cdot 7$ kaç?" diye sorulunca aklına hemen $28$ gelir: bir girdi alındı, öğrenilmiş bir kurala göre bir çıktı üretildi. Fonksiyon da böyle çalışır: **girdi** ($x$) bir **kurala** girer, bir **çıktı** ($y = f(x)$) çıkar.

İki değişken arasındaki ilişki **doğrusal** ise, yani $x$ her seferinde aynı miktar artarken $y$ de hep aynı miktar artıyor ya da azalıyorsa bu ilişki

$$y = ax + b \qquad (a, b \in \mathbb{R})$$

doğrusal fonksiyonuyla ve onun grafiği olan **doğruyla** gösterilir. Bu derste önce doğrunun "dikliğini" (eğimini) ölçeceğiz, sonra denklemini yazıp günlük hayat durumlarında kullanacağız.

## Eğim ve eğim açısı

**Örnek.** $d$ doğrusu $A(1, 2)$ ve $B(4, 4)$ noktalarından geçiyor. Doğrunun ne kadar dik olduğunu bir sayıyla söyleyelim.

![Koordinat düzleminde yükselen d doğrusu, x eksenini −2'de kesiyor. Üzerinde A(1, 2) ve B(4, 4) noktaları. A'dan sağa 3 birimlik sarı kesikli çizgi (Δx = 3), oradan B'ye 2 birimlik sarı kesikli çizgi (Δy = 2). Doğrunun x ekseniyle yaptığı açı ve A noktasında yatayla yaptığı açı kırmızı yayla α olarak işaretli.](gorsel/ayt-matematik/01-01-egim-aci.svg "Sarı dik üçgendeki α, doğrunun x ekseniyle yaptığı α'ya eşittir. tan α = 2/3.")

$A$'dan $B$'ye giderken doğru sağa $\Delta x = 4 - 1 = 3$ birim ilerliyor, yukarı $\Delta y = 4 - 2 = 2$ birim çıkıyor. Sarı dik üçgende $\alpha$ açısının karşı dik kenarı $2$, komşu dik kenarı $3$:

$$\tan\alpha = \frac{\text{karşı}}{\text{komşu}} = \frac{2}{3}$$

Yatay kesikli çizgi x eksenine paralel olduğu için bu $\alpha$, doğrunun **x ekseniyle pozitif yönde** yaptığı açıya eşittir (yöndeş açılar). Bu açıya doğrunun **eğim açısı**, $\tan\alpha$ değerine **eğim** denir.

**Kural.** $(x_1, y_1)$ ve $(x_2, y_2)$ noktalarından geçen doğrunun eğimi:

$$m = \tan\alpha = \frac{y_2 - y_1}{x_2 - x_1}$$

$y = ax + b$ doğrusunun eğimi $x$'in katsayısıdır: $m = a$.

**Örnek 2.** $(0, 1)$ noktasından geçen ve x ekseniyle $60^\circ$ açı yapan doğrunun denklemi: $m = \tan 60^\circ = \sqrt{3}$, y eksenini $1$'de kestiği için $y = \sqrt{3}\,x + 1$.

### Eğimin işareti

![İki küçük koordinat düzlemi. Solda soldan sağa yükselen mavi doğru; x ekseniyle yaptığı α açısı dar, yanında α dar açı, m > 0 yazıyor. Sağda soldan sağa inen yeşil doğru; α açısı x ekseninin pozitif yönünden doğruya kadar ölçülmüş geniş açı, yanında α geniş açı, m < 0 yazıyor.](gorsel/ayt-matematik/01-01-egim-isaret.svg "Açı hep x ekseninin pozitif yönünden (sağ taraftan) başlayıp saat yönünün tersine ölçülür.")

| Doğrunun durumu | Eğim açısı $\alpha$ | Eğim $m$ |
|---|---|---|
| Soldan sağa yükseliyor | $0^\circ < \alpha < 90^\circ$ (dar) | $m > 0$ |
| Yatay ($y = b$, sabit fonksiyon) | $\alpha = 0^\circ$ | $m = 0$ |
| Soldan sağa iniyor | $90^\circ < \alpha < 180^\circ$ (geniş) | $m < 0$ |
| Dikey ($x = k$) | $\alpha = 90^\circ$ | tanımsız; bu doğru bir fonksiyon grafiği değildir |

Geniş açıda eğim, açının bütünlerinin ($180^\circ - \alpha$) tanjantının **negatifidir**: $m = -\tan(180^\circ - \alpha)$. Örneğin $\tan 135^\circ = -\tan 45^\circ = -1$.

| $\alpha$ | $30^\circ$ | $45^\circ$ | $60^\circ$ | $120^\circ$ | $135^\circ$ | $150^\circ$ |
|---|---|---|---|---|---|---|
| $m = \tan\alpha$ | $\frac{\sqrt{3}}{3}$ | $1$ | $\sqrt{3}$ | $-\sqrt{3}$ | $-1$ | $-\frac{\sqrt{3}}{3}$ |

> **Tuzak:** Açıyı doğrunun öbür tarafından ölçmek. İnen bir doğru x ekseniyle sağ tarafta $135^\circ$, sol tarafta $45^\circ$ yapar. Eğim açısı **x ekseninin pozitif yönünden** ölçülen $135^\circ$'dir; eğim $1$ değil $-1$'dir.

## Noktası ve eğimi bilinen doğrunun denklemi

**Örnek.** Eğimi $3$ olan ve $A(2, -1)$ noktasından geçen doğrunun denklemini bulalım.

Doğrunun üzerindeki herhangi bir noktaya $P(x, y)$ diyelim. $A$ ile $P$ arasındaki eğim de $3$ olmalı:

$$\frac{y - (-1)}{x - 2} = 3 \quad\Rightarrow\quad y + 1 = 3(x - 2) \quad\Rightarrow\quad y = 3x - 7$$

Kontrol: $x = 2$ için $y = 6 - 7 = -1$. Doğru.

**Kural.** $A(x_0, y_0)$ noktasından geçen, eğimi $m$ olan doğrunun denklemi:

$$y - y_0 = m\,(x - x_0)$$

İki noktası verilen doğruda önce $m$'yi bul, sonra noktalardan birini bu formüle yaz.

**Örnek 2 (açı ile).** $(-1, 4)$ noktasından geçen ve eğim açısı $135^\circ$ olan doğru: $m = \tan 135^\circ = -1$.

$$y - 4 = -1\,(x + 1) \quad\Rightarrow\quad y = -x + 3$$

Bu doğru y eksenini $3$'te keser.

**Örnek 3 (iki nokta ile).** $(-1, -3)$ ve $(3, 5)$ noktalarından geçen doğru: $m = \frac{5 - (-3)}{3 - (-1)} = \frac{8}{4} = 2$. $(-1, -3)$ noktasıyla:

$$y + 3 = 2(x + 1) \quad\Rightarrow\quad y = 2x - 1$$

Öbür noktayla kontrol: $2 \cdot 3 - 1 = 5$. Doğru.

> **Tuzak:** Formüle eksi işaretli koordinatı yazarken işareti kaybetmek. $x_0 = -1$ ise $x - x_0 = x - (-1) = x + 1$ olur, $x - 1$ değil.

## Doğrusal modeller: eğim ve başlangıç ne anlatır?

Bir durumu doğrusal fonksiyonla anlatırken iki sayının anlamını bil:

$$f(x) = \underbrace{m}_{\text{bir birimdeki değişim}} \cdot\, x + \underbrace{n}_{x = 0 \text{ iken değer}}$$

| Durum | $x$ | $f(x)$ | $n$ (başlangıç) | $m$ (eğim) |
|---|---|---|---|---|
| Gider | Üretilen ürün sayısı | Toplam gider | Sabit gider (kira, maaş) | Ürün başına maliyet |
| Gelir | Satılan ürün sayısı | Toplam gelir | $0$ | Satış fiyatı |
| Yakıt | Gidilen yol | Depodaki yakıt | Başlangıçtaki yakıt | Km başına harcama (negatif) |
| Doğru orantı | Miktar | Tutar | $0$ (grafik orijinden geçer) | Birim fiyat |

**Doğru orantı ve ters orantı.** $y$, $x$ ile doğru orantılıysa $y = kx$ yazılır: grafik orijinden geçen bir doğrudur ve eğim orantı sabiti $k$'dir. Hız sabitken alınan yol süreyle, birim fiyat sabitken tutar miktarla doğru orantılıdır; bu yüzden bu tür problemler doğrusal fonksiyonla çözülür. Ters orantıda ise ($x \cdot y = k$, örneğin sabit bir yolda hız ve süre) grafik doğru **değildir**.

### Gelir–gider ve başabaş noktası

**Örnek.** Bir atölyenin aylık sabit gideri $6000$ TL, bir ürünün malzeme maliyeti $40$ TL ve satış fiyatı $100$ TL'dir. Üretilen her ürün satılıyor.

$$G(x) = 100x \ (\text{gelir}), \qquad C(x) = 6000 + 40x \ (\text{gider}), \qquad K(x) = G(x) - C(x) = 60x - 6000 \ (\text{kâr})$$

![Koordinat düzleminde iki doğru. Mavi gelir doğrusu orijinden başlayıp (200, 20 000)'e çıkıyor. Kırmızı gider doğrusu (0, 6000)'den başlayıp (200, 14 000)'e çıkıyor. İki doğru (100, 10 000) noktasında kesişiyor, burası başabaş olarak işaretli. Kesişimden önceki aralık açık kırmızı (zarar), sonrası açık yeşil (kâr).](gorsel/ayt-matematik/01-01-gelir-gider.svg "Kesişimden önce gider doğrusu üstte (zarar), sonra gelir doğrusu üstte (kâr). İki doğru arasındaki dikey uzaklık kârın ya da zararın miktarıdır.")

- **Başabaş noktası** (ne kâr ne zarar): $G(x) = C(x)$, yani $100x = 6000 + 40x$, $x = 100$ ürün. O anda gelir de gider de $10\,000$ TL.
- $150$ ürün satılırsa kâr $K(150) = 9000 - 6000 = 3000$ TL.
- $4800$ TL kâr için $60x - 6000 = 4800$, $x = 180$ ürün.

Kârın eğimi $60$, yani her ürün kâra $100 - 40 = 60$ TL ekler. İlk $100$ ürün yalnızca sabit gideri karşılar.

### Grafikten model okumak: yakıt

**Örnek.** Bir aracın deposundaki yakıt miktarının gidilen yola göre değişimi aşağıdaki doğrusal grafikle verilmiştir.

![Koordinat düzleminde azalan bir doğru. y ekseninde 48'den başlıyor, (200, 32) noktasından geçiyor ve x eksenine 600'de değiyor; orası depo boş olarak işaretli. Yatay eksen yol (km), dikey eksen yakıt (L).](gorsel/ayt-matematik/01-01-yakit.svg "Başlangıç değeri y ekseninde, eğim iki nokta arasındaki değişimde okunur.")

- Başlangıç: $f(0) = 48$ L.
- Eğim: $m = \frac{32 - 48}{200 - 0} = -\frac{16}{200} = -0{,}08$ L/km. Yani araç her $100$ km'de $8$ L yakıt harcar.
- Kural: $f(x) = 48 - 0{,}08x$.
- Depoda $12$ L kalması için $48 - 0{,}08x = 12$, $0{,}08x = 36$, $x = 450$ km.

Kontrol: $f(600) = 48 - 48 = 0$; grafikteki "depo boş" noktası.

### Alış–satış

**Örnek.** Bir mağazada bir ürünün satış fiyatı, alış fiyatının doğrusal bir fonksiyonudur. Alış fiyatı $80$ TL olan ürün $120$ TL'ye, alış fiyatı $200$ TL olan ürün $270$ TL'ye satılıyor. Satıştan $60$ TL kâr edilen ürünün alış fiyatı kaç TL'dir?

$m = \frac{270 - 120}{200 - 80} = \frac{150}{120} = 1{,}25$. $(80, 120)$ noktasıyla: $S - 120 = 1{,}25(x - 80)$, yani $S(x) = 1{,}25x + 20$.

Kâr $= S(x) - x = 0{,}25x + 20$. $0{,}25x + 20 = 60$ ise $x = 160$ TL. Kontrol: $S(160) = 220$, kâr $220 - 160 = 60$ TL.

**Kural.** Modelleme sorusunda önce $x$'in ve $f(x)$'in neyi gösterdiğini yaz. Eğim "bir birim artışta ne kadar değişir?", başlangıç "$x = 0$ iken değer ne?" sorusunun cevabıdır. İki durum karşılaştırılıyorsa iki kuralı eşitle: eşitlik, iki grafiğin **kesişim noktasıdır**.

## ÖSYM tuzakları

> **Açıyı yanlış taraftan ölçmek:** Eğim açısı x ekseninin pozitif yönünden ölçülür. İnen doğruda açı geniştir ve eğim negatiftir; seçeneklerde hep işareti ters cevap bulunur.

> **Eğimi ters yazmak:** $m = \frac{\Delta y}{\Delta x}$. Paydaya $y$ farkını yazan eğimin tersini bulur.

> **Formülde işaret kaybı:** $y - y_0 = m(x - x_0)$ formülüne $(-1, 4)$ yazarken $x - (-1) = x + 1$ olur.

> **Sabit gideri unutmak:** Kâr $= $ gelir $-$ gider; ürün başına kâr çarpı ürün sayısı, sabit gider düşülmeden kâr değildir.

> **Ters orantıyı doğru sanmak:** $x \cdot y = k$ ilişkisinin grafiği doğru değildir; yalnızca $y = kx$ biçimindeki doğru orantının grafiği orijinden geçen doğrudur.

## Kendini dene

### Soru 1
$A(2, 1)$ ve $B(5, 4)$ noktalarından geçen doğrunun x ekseniyle pozitif yönde yaptığı açı kaç derecedir?

A) $30$
B) $45$
C) $60$
D) $120$
E) $135$

**Cevap:** B
**Çözüm:** $m = \frac{4 - 1}{5 - 2} = 1$ ve $\tan 45^\circ = 1$, açı $45^\circ$. Doğru soldan sağa yükseldiği için açı dar olmalıdır; $135^\circ$ eğimi $-1$ olan doğrunun açısıdır.

### Soru 2
Eğim açısı $135^\circ$ olan ve $(2, 5)$ noktasından geçen doğru y eksenini hangi noktada keser?

A) $(0, -3)$
B) $(0, 3)$
C) $(0, 5)$
D) $(0, 7)$
E) $(0, 9)$

**Cevap:** D
**Çözüm:** $m = \tan 135^\circ = -1$. $y - 5 = -1(x - 2)$, yani $y = -x + 7$; $x = 0$ için $y = 7$. Eğimi $1$ alan $y = x + 3$ yazar ve $(0, 3)$ bulur.

### Soru 3
Bir kafenin aylık sabit gideri $9000$ TL'dir. Bir fincan kahvenin maliyeti $15$ TL, satış fiyatı $60$ TL'dir. Kafenin zarar etmemesi için ayda en az kaç fincan kahve satılmalıdır?

A) $100$
B) $150$
C) $200$
D) $250$
E) $600$

**Cevap:** C
**Çözüm:** Gelir $60x$, gider $9000 + 15x$. Başabaş: $60x = 9000 + 15x$, $45x = 9000$, $x = 200$. $150$, sabit gideri satış fiyatına bölerek ($9000 \div 60$), $600$ maliyete bölerek bulunur; ikisi de ürün başına kârı ($45$ TL) kullanmaz.

## Özet kartı

- Doğrusal ilişki: $y = ax + b$; grafiği doğru, eğimi $a$, y eksenini kestiği değer $b$.
- Eğim: $m = \tan\alpha = \frac{y_2 - y_1}{x_2 - x_1}$; $\alpha$ x ekseninin pozitif yönünden ölçülür.
- Dar açı $m > 0$, geniş açı $m < 0$, yatay doğru $m = 0$, dikey doğrunun eğimi yoktur.
- Noktası ve eğimi bilinen doğru: $y - y_0 = m(x - x_0)$.
- Modelde eğim "birim başına değişim", başlangıç "$x = 0$ iken değer"dir; doğru orantı orijinden geçer.
- Başabaş: gelir $=$ gider; iki durumun eşitliği iki doğrunun kesişim noktasıdır.

## Sonraki adım

Alıştırmaya geç (aşağıdaki düğme). Sonraki ders **Fonksiyon Grafiğinin Eksenleri Kestiği Noktalar, Fonksiyonun Pozitif ve Negatif Olduğu Aralıklar**: bugün yakıt grafiğinde bulduğun "depo boş" noktası, aslında grafiğin x eksenini kestiği noktaydı. Bunu her fonksiyon için yapmayı öğreneceksin.
