---
baslik: Dik Dairesel Silindirde Hacim
ders: ayt-matematik
sure: 20 dk
kaynak: MEBİ Konu Özeti 05bf0675d7
guncelleme: 2026-12-12
---
# Dik Dairesel Silindirde Hacim

<div class="giris" dir="rtl" lang="ar">

**الدرس ده عن إيه؟** عن حجم (hacim) الأسطوانة: هي بتساع قد إيه مية أو زيت أو أي حاجة.

- هتعرف القانون: الحجم = مساحة القاعدة (taban alanı) × الارتفاع (yükseklik)، يعني باي في مربع نص القطر في الارتفاع، من غير ما تحفظه حفظ.
- هتشوف ليه القانون صح: لما نقطّع الأسطوانة شرايح كتير ونرصّها، بتقرب لمتوازي مستطيلات (dikdörtgenler prizması).
- هتحل مسائل زي: المية بتعلى قد إيه لما نحط حجر في الإناء، ونحوّل للتر (litre).

**ليه مهم؟** أسئلة حجم الأسطوانة في AYT غالبًا مواقف من الحياة زي الخزانات والأنابيب والعلب، والقانون واحد بس.

ركّز في فكرة «القاعدة × الارتفاع» وهتلاقي كل المسائل سهلة.

</div>

**Bu dersin sonunda:** silindirin hacmini taban alanı ile yüksekliği çarparak bulabilecek, yarıçap ya da yükseklik değişince hacmin nasıl değiştiğini söyleyebilecek ve su seviyesi, aktarma, litre gibi durumlarda hacim hesabı yapabileceksin.

> **AYT'de yeri:** "Yarıçapı ve yüksekliği verilen silindirin hacmi kaçtır?", "Kaba batırılan cisim suyu kaç cm yükseltir?", "Bir kaptaki su öbür kaba boşaltılırsa su yüksekliği kaç olur?", "Dikdörtgen hangi kenarı etrafında döndürülürse hacim büyük olur?" kalıpları gelir. Çoğu soru günlük hayat durumu olarak sorulur.

## Önce hatırla

<details><summary>Önceki dersten: Taban yarıçapı 3 cm, yüksekliği 5 cm olan kapalı bir silindirin tüm yüzey alanı kaç cm²'dir?</summary>
Yanal alan $2\pi \cdot 3 \cdot 5 = 30\pi$, iki taban $2 \cdot 9\pi = 18\pi$; toplam $48\pi$ cm².
</details>

<details><summary>Önceki dersten: Kenarları 2 cm ve 6 cm olan bir dikdörtgen 6 cm'lik kenarı etrafında $360^\circ$ döndürülürse oluşan silindirin $r$ ve $h$ değerleri nedir?</summary>
Eksen üzerindeki kenar yüksekliktir: $h = 6$ cm. Ona dik kenar yarıçaptır: $r = 2$ cm.
</details>

## Hacim: taban alanı çarpı yükseklik

**Örnek.** Taban yarıçapı $3$ cm, yüksekliği $10$ cm olan bir silindir düşün. Onu, her biri $1$ cm kalınlığında ve tabana eş $10$ daire katmanının üst üste konmuşu gibi düşünebilirsin: her katmanın hacmi taban alanı kadar, yani $\pi \cdot 3^2 \cdot 1 = 9\pi$ cm³. On katman:

$$V = 9\pi \cdot 10 = 90\pi \text{ cm}^3$$

**Kural.** Taban yarıçapı $r$, yüksekliği $h$ olan dik dairesel silindirin hacmi:

$$V = \text{Taban alanı} \cdot \text{Yükseklik} = \pi r^2 h$$

Bu, dikdörtgenler prizmasındaki "taban alanı çarpı yükseklik" kuralının aynısıdır. Hacim birimi küptür: cm³, m³.

## Formül nereden geliyor?

Silindiri üstten bakınca pasta gibi **eş dilimlere** böl ve dilimleri sırayla bir ters, bir düz yan yana diz.

![Silindirin üstten görünüşü dilimlenmiş ve dizilmiş. Üst sırada 8 dilim, kenarları belirgin biçimde dalgalı. Alt sırada 16 dilim, dalgalar küçülmüş ve şekil dikdörtgene benzemiş. Alt sıranın eni yaklaşık πr (çevrenin yarısı), boyu r.](gorsel/ayt-matematik/29-02-dilimler.svg "Dilim sayısı arttıkça dalgalı kenarlar düzleşir; mavi yaylar çevrenin yarısını, yeşil yaylar öbür yarısını oluşturur.")

- $8$ dilimde kenarlar dalgalıdır. $16$ dilimde kıvrımlar azalır.
- Mavi dilimlerin yayları bir kenarı, yeşil dilimlerin yayları öbür kenarı oluşturur. Her biri taban çevresinin **yarısıdır**: $\pi r$. Bu yüzden yanal yüzey ikiye ayrılıp iki karşılıklı yüze gelir; her yüzün alanı yanal alanın yarısı, $\pi r h$ olur.
- Şeklin öbür boyutu dilimin kenarı, yani yarıçap $r$'dir.

Dilim sayısı arttıkça cisim, boyutları $\pi r$, $r$ ve $h$ olan bir **dikdörtgenler prizmasına** benzer.

![Solda üst tabanı 8 dilime bölünmüş silindir, yarıçapı r, yüksekliği h. Ok ile sağa: önden görünen yüzü πr ve h, derinliği r olan dikdörtgenler prizması.](gorsel/ayt-matematik/29-02-prizma.svg "Dilimler değişmediği için hacim de değişmez: prizmanın hacmi silindirin hacmine eşittir.")

$$V = \pi r \cdot r \cdot h = \pi r^2 h$$

## Yarıçap ve yükseklik değişirse

**Örnek.** Hacmi $V$ olan bir silindirin yarıçapı $2$ katına çıkarılırsa yeni hacim $\pi (2r)^2 h = 4\pi r^2 h = 4V$ olur. Yalnızca yüksekliği $2$ katına çıkarılırsa $\pi r^2 (2h) = 2V$ olur.

| Değişiklik | Yeni hacim |
|---|---|
| $r$, $k$ katına | $k^2 \cdot V$ |
| $h$, $k$ katına | $k \cdot V$ |
| $r$ ve $h$, $k$ katına | $k^3 \cdot V$ |

**Kural.** Hacimde yarıçap **karesiyle**, yükseklik birinci kuvvetiyle etkilidir. Bu yüzden yarıçaptaki değişim hacmi çok daha fazla etkiler.

**Örnek 2 (döndürme).** Kenarları $3$ cm ve $5$ cm olan dikdörtgeni iki ayrı biçimde döndürelim.

![İki silindir yan yana, ölçekli. Solda 5'lik kenar etrafında dönmüş, r = 3, h = 5, V = 45π. Sağda 3'lük kenar etrafında dönmüş, r = 5, h = 3, V = 75π; daha basık ve geniş.](gorsel/ayt-matematik/29-02-dondurme.svg "Aynı dikdörtgen; ama yarıçap kare olarak girdiği için uzun kenarın yarıçap olduğu silindir daha büyük hacimlidir.")

- $5$ cm'lik kenar etrafında: $r = 3$, $h = 5$, $V = \pi \cdot 9 \cdot 5 = 45\pi$ cm³.
- $3$ cm'lik kenar etrafında: $r = 5$, $h = 3$, $V = \pi \cdot 25 \cdot 3 = 75\pi$ cm³.

Kenarları $a$ ve $b$ olan dikdörtgende iki hacmin oranı $\frac{\pi b^2 a}{\pi a^2 b} = \frac{b}{a}$, yani kenarların oranıdır.

## Günlük hayatta hacim

### Litre

$1 \text{ dm}^3 = 1 \text{ L}$, $1 \text{ m}^3 = 1000 \text{ L}$, $1 \text{ L} = 1000 \text{ cm}^3$.

**Örnek.** Taban yarıçapı $1$ m, yüksekliği $2$ m olan silindir biçimli bir depo kaç litre su alır? ($\pi = 3$)

$V = 3 \cdot 1^2 \cdot 2 = 6$ m³ $= 6000$ L.

### Su seviyesi ve batırılan cisim

**Örnek.** İç yarıçapı $5$ cm olan silindir biçimli bir kapta $6$ cm yüksekliğinde su var. Kaba bir taş atılıyor; taş tamamen suya batıyor ve su $8$ cm'ye çıkıyor.

![İki silindir kap. Solda su yüksekliği 6 cm, kabın yarıçapı r = 5. Sağda kabın dibinde gri bir taş, su yüksekliği 8 cm.](gorsel/ayt-matematik/29-02-su-seviyesi.svg "Taşın hacmi, suyun yükseldiği 2 cm'lik silindir katmanının hacmine eşittir.")

Su yükselmesi $2$ cm. Taşın hacmi, yüksekliği $2$ cm olan su katmanının hacmidir:

$$V_{\text{taş}} = \pi \cdot 5^2 \cdot 2 = 50\pi \text{ cm}^3$$

**Kural.** Batırılan cismin hacmi $=$ kabın taban alanı $\cdot$ su yükselmesi. Su yükselmesi $=$ cismin hacmi $\div$ kabın taban alanı.

### Bir kaptan öbürüne aktarma

**Örnek.** Yarıçapı $4$ cm olan silindir kapta $9$ cm yüksekliğinde su var. Su, yarıçapı $6$ cm olan silindir kaba boşaltılıyor. Yeni su yüksekliği $x$ olsun. Suyun hacmi değişmez:

$$\pi \cdot 4^2 \cdot 9 = \pi \cdot 6^2 \cdot x \quad\Rightarrow\quad 144 = 36x \quad\Rightarrow\quad x = 4 \text{ cm}$$

Yarıçap $\frac{3}{2}$ katına çıktı, taban alanı $\frac{9}{4}$ katına çıktı; yükseklik $\frac{4}{9}$ katına indi.

### Taban daire değilse de aynı kural

"Taban alanı çarpı yükseklik" kuralı silindirin parçaları için de geçerlidir.

- **Yarım silindir** (eksenden geçen düzlemle ikiye bölünmüş): taban yarım daire. $r = 4$, $h = 10$ ise $V = \frac{\pi \cdot 16}{2} \cdot 10 = 80\pi$.
- **Boru** (dış yarıçap $R$, iç yarıçap $r$): taban halka, alanı $\pi R^2 - \pi r^2$. $R = 3$, $r = 2$, $h = 50$ cm ise malzemenin hacmi $\pi (9 - 4) \cdot 50 = 250\pi$ cm³.

## ÖSYM tuzakları

> **Yarıçapın karesini almamak:** $V = \pi r^2 h$; $\pi r h$ hacim değildir. Yarıçap $2$ katına çıkınca hacim $4$ katına çıkar, $2$ katına değil.

> **Çapı yarıçap sanmak:** Soru çapı ya da eksen kesitinin enini veriyorsa önce ikiye böl; yoksa hacim $4$ katı çıkar.

> **Birim karışıklığı:** $1 \text{ L} = 1 \text{ dm}^3 = 1000 \text{ cm}^3$. cm ile hesap yapıp litreye çevirirken $1000$'e böl.

> **Batırılan cisimde cismin boyutlarını kullanmak:** Su yükselmesini kabın taban alanıyla hesapla; cismin taban alanıyla değil.

> **Döndürmede "uzun kenar yükseklik olursa hacim büyük olur" sanmak:** Tam tersi. Yarıçap kare olarak girdiği için kısa kenar etrafında döndürünce hacim daha büyük olur.

## Kendini dene

### Soru 1
Taban yarıçapı $3$ cm, yüksekliği $7$ cm olan bir silindirin hacmi kaç cm³'tür?

A) $21\pi$
B) $42\pi$
C) $63\pi$
D) $147\pi$
E) $252\pi$

**Cevap:** C
**Çözüm:** $V = \pi \cdot 3^2 \cdot 7 = 63\pi$. $r$ ile $h$'yi karıştıran $\pi \cdot 49 \cdot 3 = 147\pi$, yanal alanı hesaplayan $42\pi$, yarıçapın karesini almayan $21\pi$, çapı ($6$) yarıçap alan $252\pi$ bulur.

### Soru 2
Bir silindirin yanal yüzey alanı $60\pi$ cm², hacmi $150\pi$ cm³'tür. Bu silindirin taban yarıçapı kaç cm'dir?

A) $2$
B) $3$
C) $4$
D) $5$
E) $6$

**Cevap:** D
**Çözüm:** $\frac{V}{\text{YA}} = \frac{\pi r^2 h}{2\pi r h} = \frac{r}{2}$. $\frac{150\pi}{60\pi} = \frac{5}{2}$ ise $r = 5$. Kontrol: $2\pi \cdot 5 \cdot h = 60\pi$ ise $h = 6$ ve $\pi \cdot 25 \cdot 6 = 150\pi$. $6$ yüksekliktir.

### Soru 3
Taban yarıçapı $6$ cm, yüksekliği $10$ cm olan bir silindir, eksenden geçen ve tabana dik bir düzlemle iki eş parçaya ayrılıyor. Parçalardan birinin hacmi kaç cm³'tür?

A) $60\pi$
B) $90\pi$
C) $180\pi$
D) $360\pi$
E) $720\pi$

**Cevap:** C
**Çözüm:** Parça bir yarım silindirdir; tabanı yarım daire: $\frac{\pi \cdot 6^2}{2} = 18\pi$. Hacim $18\pi \cdot 10 = 180\pi$. İkiye bölmeyi unutan $360\pi$, yarıçapı yarıya indiren $\pi \cdot 3^2 \cdot 10 = 90\pi$, çapı ($12$) yarıçap alan $720\pi$, hacim yerine yanal alanın yarısını ($\pi r h$) alan $60\pi$ bulur.

## Özet kartı

- $V = \text{Taban alanı} \cdot h = \pi r^2 h$.
- Formülün kaynağı: dilimler dizilince boyutları $\pi r$, $r$, $h$ olan prizmaya yaklaşır.
- $r$, $k$ katına çıkarsa hacim $k^2$, $h$ $k$ katına çıkarsa hacim $k$ katına çıkar.
- $1 \text{ L} = 1 \text{ dm}^3 = 1000 \text{ cm}^3$; $1 \text{ m}^3 = 1000 \text{ L}$.
- Batırılan cismin hacmi $=$ kabın taban alanı $\cdot$ su yükselmesi; aktarmada suyun hacmi korunur.
- Yarım silindir, boru gibi parçalarda da hacim $=$ taban alanı $\cdot$ yükseklik.

## Sonraki adım

Alıştırmaya geç (aşağıdaki düğme). Sonraki ders **Dik Dairesel Konide Uzunluk ve Alan**: silindirde dikdörtgen olan açınım, konide bir daire dilimine dönüşecek.
