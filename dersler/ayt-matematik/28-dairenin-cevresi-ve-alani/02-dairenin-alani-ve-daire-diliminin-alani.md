---
baslik: Dairenin Alanı ve Daire Diliminin Alanı
ders: ayt-matematik
sure: 25 dk
kaynak: MEBİ Konu Özeti 401520f923
guncelleme: 2026-12-12
---
# Dairenin Alanı ve Daire Diliminin Alanı

<div class="giris" dir="rtl" lang="ar">

**الدرس ده عن إيه؟** عن مساحة الدايرة (dairenin alanı) ومساحة القطاع الدايري (daire dilimi)، وإزاي نحسب مساحة أشكال مركّبة منهم.

- هتشوف ليه مساحة الدايرة بتساوي باي في مربع نصف القطر (yarıçap): بنقطّع الدايرة شرايح ونرصّها جنب بعض لحد ما تبقى شبه مستطيل.
- هتحسب مساحة القطاع من الزاوية المركزية (merkez açı)، أو من طول القوس (yay) ونصف القطر.
- هتحسب مساحة الحلقة (halka) بين دايرتين ليهم نفس المركز، ومساحة القطعة الدايرية (daire parçası) بين القوس والوتر (kiriş).

**ليه مهم؟** أسئلة المساحات المظللة، والرشاشات اللي بتلف، وحيوان مربوط بحبل، بتيجي كتير في هندسة AYT، وكلها مبنية على القوانين دي.

خد بالك من الفرق بين نصف القطر والقطر (çap)، والباقي هيمشي معاك بسهولة.

</div>

**Bu dersin sonunda:** bir dairenin ve daire diliminin alanını hesaplayabilecek, halka ve daire parçası gibi bölgelerin alanını bulabilecek ve boyalı alan sorularında şekli bilinen parçalara bölerek çözebileceksin.

> **AYT'de yeri:** "Yarıçapı ve merkez açısı verilen dilimin alanı kaçtır?", "boyalı bölgenin alanı kaç birimkaredir?" gibi şekilli sorular ile döner fıskiye, iple bağlı hayvan, silecek ya da pizza karşılaştırması gibi günlük durum soruları gelir. Çoğu soruda alan, büyük bir şekilden küçük şekiller çıkarılarak bulunur.

## Önce hatırla

<details><summary>Önceki dersten: Yarıçapı $8$ cm, merkez açısı $45^\circ$ olan daire diliminin çevresi kaç cm'dir?</summary>
Yay: $2\pi \cdot 8 \cdot \frac{45}{360} = 16\pi \cdot \frac{1}{8} = 2\pi$. Dilimin çevresi iki yarıçap ve yaydır: $8 + 8 + 2\pi = 16 + 2\pi$ cm.
</details>

<details><summary>Önceki dersten: Çapı $1$ birim olan bir tekerlek kaymadan bir tur dönünce kaç birim yol alır?</summary>
Bir turda çevresi kadar yol alır: $\pi \cdot 1 = \pi \approx 3{,}14$ birim. Bu derste dairenin alanını bulurken yine çevreyi, özellikle çevrenin yarısı olan $\pi r$'yi kullanacağız.
</details>

## Dairenin alanı neden $\pi r^2$?

**Örnek.** $r$ yarıçaplı bir daireyi pizza gibi eş dilimlere kesip dilimleri sırayla biri yukarı, biri aşağı bakacak biçimde yan yana dizelim.

![Üstte 8 eş dilime bölünmüş daire ve dilimlerin yan yana dizilmesiyle oluşan dalgalı paralelkenar. Altta 24 eş dilime bölünmüş daire ve dizilince neredeyse dikdörtgen olan şekil; uzun kenarı πr, kısa kenarı r ile işaretli.](gorsel/ayt-matematik/28-02-dilimleme.svg "Mavi dilimler dairenin üst yarısı, yeşiller alt yarısıdır. Dilim sayısı arttıkça kenarlardaki kıvrımlar azalır ve şekil kenarları πr ile r olan bir dikdörtgene yaklaşır.")

- **8 dilimde** şekil bir paralelkenara benzer; alt ve üst kenarlar dalgalıdır.
- **16, 24 dilimde** kıvrımlar azalır, yan kenarlar dikleşir.
- Dilim sayısı arttıkça şekil bir **dikdörtgene** yaklaşır.

Bu dikdörtgenin uzun kenarı, çevrenin yarısıdır (yayların yarısı üstte, yarısı altta): $\frac{2\pi r}{2} = \pi r$. Kısa kenarı, dilimin kenarı yani yarıçaptır: $r$.

**Kural.** O merkezli, $r$ yarıçaplı dairenin alanı:

$$\text{Alan} = \pi r \cdot r = \pi r^2$$

**Örnek.** Çevresi $12\pi$ cm olan dairenin alanı kaç cm²'dir?

1. $2\pi r = 12\pi$ ise $r = 6$.
2. Alan $= \pi \cdot 6^2 = 36\pi$ cm².

Alan yarıçapın **karesiyle** orantılıdır: yarıçap $2$ katına çıkarsa alan $2^2 = 4$ katına, yarıçap $3$ katına çıkarsa alan $9$ katına çıkar. Çevre ise yalnızca $2$ ya da $3$ katına çıkar.

## Daire diliminin alanı

**Örnek.** Yarıçapı $6$ cm olan bir dairede merkez açısı $40^\circ$ olan dilimin alanı kaç cm²'dir?

Bütün dairenin alanı $36\pi$. $40^\circ$, tam turun $\frac{40}{360} = \frac{1}{9}$'udur; dilim de alanın $\frac{1}{9}$'udur: $36\pi \cdot \frac{1}{9} = 4\pi$ cm².

**Kural.** O merkezli, $r$ yarıçaplı dairede merkez açısı $\alpha$ olan dilimin alanı:

$$\text{Alan} = \pi r^2 \cdot \frac{\alpha}{360^\circ}$$

Bu, çevredeki yay formülüyle aynı fikirdir: bütünün $\frac{\alpha}{360^\circ}$'lik payı.

**Yaydan alan.** Aynı dilimin yayı $2\pi \cdot 6 \cdot \frac{40}{360} = \frac{4\pi}{3}$ cm'dir. Yay formülünü alan formülüyle karşılaştırırsan

$$\pi r^2 \cdot \frac{\alpha}{360^\circ} = \frac{r}{2} \cdot \left(2\pi r \cdot \frac{\alpha}{360^\circ}\right) \quad\Rightarrow\quad \text{Alan} = \frac{r \cdot |\overset{\frown}{AB}|}{2}$$

bulursun. Kontrol: $\frac{6 \cdot \frac{4\pi}{3}}{2} = 4\pi$. Yay ve yarıçap verilip açı verilmemişse bu formül işini kısaltır. (Dilimleme fikriyle aynıdır: dilim, tabanı yay ve yüksekliği $r$ olan bir üçgene benzer.)

## Halka ve daire parçası

![Üç şekil yan yana: mavi boyalı daire dilimi ve α açısı; iki eş merkezli çember arasındaki yeşil halka, küçük yarıçap r, büyük yarıçap R; çeyrek dairede kiriş ile yay arasında kalan sarı daire parçası.](gorsel/ayt-matematik/28-02-bolgeler.svg "Halka büyük daireden küçük daire çıkarılınca, daire parçası dilimden üçgen çıkarılınca kalan bölgedir.")

**Örnek (halka).** Aynı merkezli, yarıçapları $5$ cm ve $3$ cm olan iki daire arasındaki bölgenin alanı:

$$\pi \cdot 5^2 - \pi \cdot 3^2 = 25\pi - 9\pi = 16\pi \text{ cm}^2$$

**Kural.** Yarıçapları $R$ ve $r$ olan eş merkezli daireler arasındaki **halkanın** alanı $\pi(R^2 - r^2)$'dir. Dikkat: $\pi(R - r)^2$ değildir; $\pi(5 - 3)^2 = 4\pi$ yanlış sonuçtur.

**Örnek (daire parçası).** Yarıçapı $6$ cm olan dairede $m(\widehat{AOB}) = 60^\circ$ ise AB kirişi ile küçük AB yayı arasındaki bölgenin alanı kaç cm²'dir?

1. Dilim: $36\pi \cdot \frac{60}{360} = 6\pi$.
2. AOB üçgeninde $|OA| = |OB| = 6$ ve aradaki açı $60^\circ$: üçgen eşkenardır, alanı $\frac{\sqrt{3}}{4} \cdot 6^2 = 9\sqrt{3}$.
3. Daire parçası $=$ dilim $-$ üçgen $= 6\pi - 9\sqrt{3}$ cm².

**Kural.** Yay ile kirişin sınırladığı **daire parçasının** alanı, dilimin alanından AOB üçgeninin alanı çıkarılarak bulunur. Üçgen alanı için $\frac{1}{2} \cdot r \cdot r \cdot \sin\alpha$ kullanılabilir; $\alpha = 90^\circ$ ise bu $\frac{r^2}{2}$ olur.

## Boyalı alan soruları

**Örnek.** Kenarı $4$ cm olan bir karenin içine, karenin dört kenarına teğet bir daire çiziliyor. Karenin içinde kalıp dairenin dışında kalan bölgenin alanı kaç cm²'dir? ($\pi = 3$)

1. Daire kenarlara teğet olduğundan çapı karenin kenarına eşittir: $r = 2$.
2. Kare $4^2 = 16$, daire $\pi \cdot 2^2 = 4\pi = 12$.
3. Boyalı alan $= 16 - 12 = 4$ cm².

![Karar şeması: Boyalı alan nedir? Bilinen parçalara böl. Parçalar yan yana ise alanları topla; bir parça ötekinin içindeyse büyükten küçüğü çıkar.](gorsel/ayt-matematik/28-02-boyali-alan.svg "Boyalı bölgeyi daire, dilim, üçgen, kare gibi formülünü bildiğin parçalarla anlat; sonra topla ya da çıkar.")

## ÖSYM tuzakları

> **Çapı yarıçap yerine koymak:** Çapı $18$ olan dairenin alanı $\pi \cdot 9^2 = 81\pi$'dir; $324\pi$ değil. Kare alınacak sayı **yarıçaptır**.

> **Alan oranını doğrusal sanmak:** Yarıçap $\%10$ artarsa alan $\%10$ değil, $1{,}1^2 = 1{,}21$ katına çıkar, yani $\%21$ artar. Çapı $2$ katı olan dairenin alanı $4$ katıdır.

> **Halkada farkın karesini almak:** $\pi(R^2 - r^2) \neq \pi(R - r)^2$. Önce karelerini al, sonra çıkar.

> **Daire parçasında üçgeni unutmak:** Kiriş ile yay arasındaki bölge, dilimin tamamı değildir. Dilimden üçgeni çıkar.

> **Alan ile çevreyi karıştırmak:** Alan birimkare (cm², m²) ile, çevre birim (cm, m) ile ölçülür. Soru "kaç metre çit" diyorsa çevre, "kaç metrekare çim" diyorsa alan ister.

## Kendini dene

### Soru 1
Çevresi $16\pi$ cm olan bir dairenin alanı kaç cm²'dir?

A) $8\pi$
B) $16\pi$
C) $32\pi$
D) $64\pi$
E) $256\pi$

**Cevap:** D
**Çözüm:** $2\pi r = 16\pi$ ise $r = 8$, alan $\pi \cdot 8^2 = 64\pi$. $256\pi$, $16$'yı yarıçap sanmaktır ($16$ çaptır); $16\pi$ ise alanı çevreyle aynı sanmaktır.

### Soru 2
Yarıçapı $8$ cm olan bir daire diliminin yay uzunluğu $5\pi$ cm'dir. Bu dilimin alanı kaç cm²'dir?

A) $10\pi$
B) $20\pi$
C) $40\pi$
D) $64\pi$
E) $80\pi$

**Cevap:** B
**Çözüm:** Alan $= \frac{r \cdot \text{yay}}{2} = \frac{8 \cdot 5\pi}{2} = 20\pi$. Kontrol: çevre $16\pi$, yay bunun $\frac{5}{16}$'sı; alan $64\pi \cdot \frac{5}{16} = 20\pi$. $40\pi$, $2$'ye bölmeyi unutmaktır; $64\pi$ bütün dairedir.

### Soru 3
Aynı merkezli iki çemberden büyüğünün $8$ cm uzunluğundaki bir kirişi küçük çembere teğettir. İki çember arasındaki halkanın alanı kaç cm²'dir?

A) $4\pi$
B) $8\pi$
C) $16\pi$
D) $32\pi$
E) $64\pi$

**Cevap:** C
**Çözüm:** Çemberde teğet dersinden: merkezden teğet noktasına çizilen yarıçap ($r$) kirişe diktir ve kirişi ikiye böler. Oluşan dik üçgende $R^2 = r^2 + 4^2$, yani $R^2 - r^2 = 16$. Halka $\pi(R^2 - r^2) = 16\pi$; yarıçapları ayrı ayrı bilmek gerekmez. $64\pi$, kirişin tamamını ($8$) dik kenar almaktır.

## Özet kartı

- Daire dilimlenip dizilince kenarları $\pi r$ ve $r$ olan dikdörtgene yaklaşır: Alan $= \pi r^2$.
- Dilim: $\pi r^2 \cdot \frac{\alpha}{360^\circ}$; yay biliniyorsa $\frac{r \cdot \text{yay}}{2}$.
- Yarıçap $k$ katına çıkarsa alan $k^2$ katına çıkar.
- Halka: $\pi(R^2 - r^2)$.
- Daire parçası $=$ dilim $-$ üçgen ($\frac{1}{2} r^2 \sin\alpha$).
- Boyalı alan: bilinen parçalara böl; yan yanaysa topla, iç içeyse çıkar.

## Sonraki adım

Alıştırmaya geç (aşağıdaki düğme). Sonraki ders **Dik Dairesel Silindirde Uzunluk ve Alan**: silindirin tabanları birer daire, yan yüzü açılınca bir dikdörtgendir. Bu dersteki $\pi r^2$ ile önceki dersteki $2\pi r$ orada birlikte kullanılacak.
