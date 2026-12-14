---
baslik: Üreteçler
ders: tyt-fizik
sure: 25 dk
kaynak: "MEBİ Konu Özeti bc1f79a6be"
guncelleme: 2026-12-13
---
# Üreteçler

<div class="giris" dir="rtl" lang="ar">

**الدرس ده عن إيه؟** عن المولّد الكهربي (üreteç) زي الحجارة (pil) وبطارية العربية (akü): مين اللي بيزق التيار في الدايرة وبيدّيله طاقة.

- هتعرف يعني إيه القوة الدافعة الكهربية (elektromotor kuvvet) وليه وحدتها الفولت، وإيه هي المقاومة الداخلية (iç direnç).
- هتفهم سعة الحجارة (kapasite) المكتوبة بالـ mAh، وتحسب الجهاز هيشتغل كام ساعة.
- هتقارن توصيل الحجارة على التوالي (seri) وعلى التوازي (paralel): أنهي بيخلي اللمبة أنور، وأنهي بيعيش أكتر.

**ليه مهم؟** سؤال "اللمبة أنور فين؟ والحجارة تخلص الأول فين؟" بييجي كتير في TYT، وحله فهم مش حسابات.

الدرس ٢٥ دقيقة، وكل أمثلته من حاجات في إيدك كل يوم: الريموت والكشاف وشاحن الموبايل.

</div>

**Bu dersin sonunda:** bir üretecin emk'sından birim yüke verilen enerjiyi bulabilecek, pil kapasitesinden çalışma süresini hesaplayabilecek ve seri ya da paralel bağlı özdeş pillerde lamba akımını, her pilden çekilen akımı ve pillerin tükenme sırasını söyleyebileceksin.

> **TYT'de yeri:** Üç kalıp gelir: (1) özdeş pillerle kurulmuş iki ya da üç devrede lambaların parlaklığını ve pillerin tükenme sürelerini karşılaştırma, (2) seri bağlı, içinde ters bağlı pil bulunan bir devrede akımın büyüklüğü ve yönü, (3) emk, kapasite (mAh) ve iç direnç üzerine I-II-III yargıları.

## Önce hatırla

<details><summary>Geçen dersten: 12 V'luk bir pilin uçlarına 4 Ω'luk bir direnç bağlanıyor. Dirençten geçen akım kaç amperdir?</summary>
Ohm yasasına göre $I = \frac{V}{R} = \frac{12}{4} = 3$ A. Bugün $V$'nin yerine pilin <b>emk</b>'sını ($\varepsilon$) koyacaksın: $I = \frac{\varepsilon}{R}$.
</details>

<details><summary>Geçen dersten: 3 Ω ve 6 Ω'luk iki direnç önce seri, sonra paralel bağlanıyor. Eşdeğer dirençler kaç Ω olur?</summary>
Seride dirençler toplanır: $3 + 6 = 9$ Ω. Paralelde $\frac{1}{R} = \frac{1}{3} + \frac{1}{6} = \frac{1}{2}$, yani $2$ Ω. Bugün <b>pilleri</b> seri ve paralel bağlayacaksın; bu kez değişen şey eşdeğer direnç değil, eşdeğer emk olacak.
</details>

## 1. Üreteç ne iş yapar?

Elinde bir el feneri var. Pili çıkarınca lamba yanmaz; tel, lamba, anahtar yerinde olsa bile. Geçen derslerden biliyorsun: telde akım olması için iki ucu arasında **potansiyel farkı** olmalıdır. Bu farkı sürekli koruyan devre elemanına **üreteç** denir. Pil, akü, dinamo ve güneş paneli birer üreteçtir.

Üreteç devrede bir **elektrik alan** oluşturur; bu alan telin serbest elektronlarını iter ve akım sürekli akar. Üreteç elektron üretmez, elektronlara **enerji** verir. Su devresindeki **pompa** gibi düşün: suyu yaratmaz, suyu yukarı çıkarıp tekrar akmasını sağlar.

**Örnek 1.** 1,5 V'luk bir kalem pil bir lambayı yakarken devreden 20 C yük geçiyor. Pil bu yüklere toplam kaç joule enerji verir?

**Çözüm.**

1. "1,5 V" demek, pilin devreden geçen **her 1 C yüke 1,5 J** enerji vermesi demektir.
2. $W = \varepsilon \cdot q = 1{,}5 \cdot 20 = 30$ J.

Birim yükün devreyi bir kez dolaşması için üretecin yaptığı işe **elektromotor kuvvet (emk)** denir:

$$\varepsilon = \frac{W}{q}$$

- $\varepsilon$ (epsilon): üretecin emk'sı, birimi **volt (V)**, $1 \text{ V} = 1 \text{ J/C}$
- $W$: üretecin yüklere verdiği enerji (yaptığı iş), birimi **joule (J)**
- $q$: devreden geçen yük, birimi **coulomb (C)**

Adında "kuvvet" geçse de emk bir **kuvvet değildir**; birimi newton değil, volttur.

![Dikdörtgen bir devre: altta uzun ince çizgisi solda olan bir pil, yanında kırmızı artı ve mavi eksi işareti, altında ε eşittir 1,5 V yazısı. Üstte bir lamba. Sol kenarda yukarı doğru kırmızı ok ve Akım yazısı, sağ kenarda yukarı doğru mavi ok ve Elektronlar yazısı; üstte kırmızı ok sağa, mavi ok sola gösteriyor.](gorsel/tyt-fizik/07-03-pil-devre.svg "Devre sembolünde uzun ince çizgi + kutup, kısa kalın çizgi − kutuptur. Dış devrede akım + kutuptan çıkar, elektronlar − kutuptan çıkar.")

**Kutuplar.** Pilin içinde kimyasal tepkimeler olur: bir kutuptaki madde elektron kazanır ve **− kutup** olur, öbür kutuptaki madde elektron kaybeder ve **+ kutup** olur. Bu yük ayrımı iki kutup arasında potansiyel farkı oluşturur.

| | Potansiyel | Dış devrede ne çıkar? |
|---|---|---|
| **+ kutup** | Yüksek | Akım (I) buradan çıkar |
| **− kutup** | Düşük | Elektronlar buradan çıkar |

Pilin emk'sı neye bağlıdır? Büyük boy bir pil ile küçük bir kalem pilin ikisi de 1,5 V'tur. Emk'yı pilin **büyüklüğü** değil, içindeki **maddelerin cinsi** belirler. Büyük pil daha çok madde taşıdığı için daha **uzun süre** dayanır.

| Pilin emk'sı neye bağlıdır? | Neye bağlı değildir? |
|---|---|
| Pilin içindeki maddelerin cinsine (kimyasal yapısına) | Pilin büyüklüğüne ya da kütlesine |
| Pillerin nasıl bağlandığına (seri bağlanınca eşdeğer emk artar) | Devreye bağlanan lambanın ya da direncin değerine |

> **Tuzak:** "Elektromotor kuvvet bir kuvvettir, birimi newtondur" demek. Emk, birim yüke verilen enerjidir; birimi **J/C = volt**.

## 2. Pil ve akü: enerji dönüşümü

Bir kalem pil ile telefonun bataryası arasındaki fark ne? İkisi de **kimyasal enerjiyi elektrik enerjisine** dönüştürür. Kalem pilde tepkimeye girecek madde bitince pil biter ve atılır. Akü ve şarj edilebilir pillerde ise pilin kutuplarına dışarıdan bir akım kaynağı (şarj cihazı) bağlanır; bu akım tepkimeleri **tersine** çevirir ve pil yeniden kullanılabilir hâle gelir.

| | Deşarj (kullanılırken) | Şarj (dolarken) |
|---|---|---|
| Enerji dönüşümü | Kimyasal → elektrik | Elektrik → kimyasal |
| Kimyasal tepkime | Kendi yönünde ilerler | Tersine döner |
| Örnek | Kumandadaki pil, çalışan telefon | Prizdeki şarj cihazına takılı telefon |

> **Tuzak:** "Pil içinde elektrik depolar" demek. Pil **kimyasal enerji** depolar; elektrik enerjisi kullanılırken üretilir.

## 3. Pil kapasitesi (mAh)

Telefonunun kutusunda "3000 mAh" yazıyor. Bu sayı, pilin ne kadar süre akım verebileceğini anlatır.

**Örnek 2.** 3000 mAh kapasiteli bir pil, sürekli 600 mA akım çeken bir cihazı kaç saat çalıştırır?

**Çözüm.** $t = \dfrac{3000 \text{ mAh}}{600 \text{ mA}} = 5$ saat.

$$t = \frac{\text{Kapasite}}{I}$$

- Kapasite: pilin verebileceği toplam yük, genellikle **miliamper·saat (mAh)**
- $I$: cihazın çektiği akım (mA)
- $t$: çalışma süresi (saat)

Aynı pilden iki kat akım çekersen pil yarı sürede biter. Çalışma süresi çekilen akımla **ters orantılıdır**.

![Yatay eksende çekilen akım (mA), düşey eksende çalışma süresi (saat) olan bir grafik; mavi eğri aşağı doğru kıvrılarak iniyor. Üç kırmızı nokta: 300 mA'da 10 saat, 600 mA'da 5 saat, 1500 mA'da 2 saat. Köşede Kapasite: 3000 mAh yazıyor.](gorsel/tyt-fizik/07-03-kapasite.svg "Akım 2 katına çıkınca süre yarıya iner: çalışma süresi çekilen akımla ters orantılıdır.")

> **Tuzak:** Kapasiteyi akımla **çarpmak** ya da akımı kapasiteye bölmek. Süre = kapasite ÷ akım. Birimlerin uyduğuna bak: mAh ÷ mA = saat.

## 4. İç direnç ve ideal üreteç

Bir pilin uçlarına bir voltmetre bağla. Devre açıkken (anahtar açık) voltmetre pilin emk'sını, örneğin 9 V'u gösterir. Anahtarı kapatıp devreden akım geçirince voltmetre biraz daha küçük bir değer, örneğin 8 V gösterir. Bu 1 V nereye gitti?

Akım pilin **içinden** de geçer. Pilin içindeki maddeler de akıma karşı koyar; buna **iç direnç** ($r$) denir. İç dirençte harcanan enerji ısıya dönüşür: uzun süre çalışan pilin **ısınmasının** sebebi budur.

**Örnek 3.** Emk'sı 9 V, iç direnci 1 Ω olan bir pil 8 Ω'luk bir dirence bağlanıyor. Devreden geçen akım ve pilin uçları arasındaki gerilim nedir?

**Çözüm.**

1. Akım hem dış dirençten hem iç dirençten geçer: $I = \dfrac{\varepsilon}{R + r} = \dfrac{9}{8 + 1} = 1$ A.
2. İç dirençte $I \cdot r = 1 \cdot 1 = 1$ V kaybolur; pilin uçlarındaki gerilim $V = \varepsilon - I \cdot r = 9 - 1 = 8$ V.

| Durum | Voltmetrenin gösterdiği |
|---|---|
| Anahtar açık, akım yok | $\varepsilon$ (emk) |
| Anahtar kapalı, akım var, iç direnç var | $\varepsilon$'dan küçük ($\varepsilon - I \cdot r$) |
| İç direnci önemsiz (ideal) üreteç | Her durumda $\varepsilon$ |

Sorularda aksi söylenmedikçe iç direnç **önemsenmez** ($r = 0$). Böyle üretece **ideal üreteç** denir. Bu dersin geri kalanında piller idealdir.

## 5. Pillerin seri bağlanması

Uzaktan kumanda 3 V ile çalışıyor ama elinde 1,5 V'luk piller var. Kumandanın pil yuvasına iki pili **art arda**, birinin + ucu öbürünün − ucuna değecek biçimde takarsın. Bu **seri bağlamadır**. Her pil yüklere 1,5 J/C enerji verir; yük iki pilden de geçtiği için toplam 3 J/C alır.

**Örnek 4.** 1,5 V'luk iki özdeş pil aynı yönde seri bağlanıp 6 Ω'luk bir lambaya bağlanıyor. Lambadan geçen akım kaç amperdir?

**Çözüm.**

1. Eşdeğer emk: $\varepsilon_{eş} = 1{,}5 + 1{,}5 = 3$ V.
2. $I = \dfrac{\varepsilon_{eş}}{R} = \dfrac{3}{6} = 0{,}5$ A. Tek pille akım $\frac{1{,}5}{6} = 0{,}25$ A olurdu; lamba artık daha parlak yanar.

![İki devre alt alta. Üstteki a devresinde üç pil art arda ve hepsinin artı kutbu solda; altında εeş eşittir ε1 artı ε2 artı ε3. Alttaki b devresinde üçüncü pilin kutupları ters, artısı sağda; altında εeş eşittir ε1 artı ε2 eksi ε3. Her devrenin üstünde R lambası, sol kenarında yukarı doğru I oku var.](gorsel/tyt-fizik/07-03-seri.svg "Aynı yönlü seri pillerin emk'ları toplanır; ters bağlı pilin emk'sı çıkarılır. b devresindeki ok, ε1 + ε2 > ε3 olduğu durum içindir.")

Seri bağlı pillerin hepsinden **aynı akım** geçer; bu akım lambadan geçen akıma eşittir.

$$\varepsilon_{eş} = \varepsilon_1 + \varepsilon_2 + \varepsilon_3 \qquad I = \frac{\varepsilon_{eş}}{R}$$

**Ters bağlı pil.** Pillerden biri yuvaya ters takılırsa o pil akımı öbür yöne itmeye çalışır; onun emk'sı toplamdan **çıkarılır**. Akım, emk'ları toplamı büyük olan tarafın yönünde akar.

**Örnek 5.** 9 V ve 3 V'luk iki pil aynı yönde, 6 V'luk bir pil ise bunlara ters yönde seri bağlanmış; dış dirençler toplamı 3 Ω. Akım kaç amperdir ve hangi pillerin yönündedir?

**Çözüm.**

1. Aynı yöndekiler: $9 + 3 = 12$ V. Ters olan: 6 V. $12 > 6$ olduğu için akım 9 V ve 3 V'luk pillerin yönündedir.
2. $\varepsilon_{eş} = 12 - 6 = 6$ V, $I = \dfrac{6}{3} = 2$ A.

**Seri bağlamanın sonuçları:**

- Pil sayısı arttıkça eşdeğer emk ve lambanın akımı artar, lamba **daha parlak** yanar.
- Her pilden çekilen akım da arttığı için piller **daha çabuk tükenir**.
- Pillerden biri bozulur ya da çıkarılırsa devre kopar, **lamba söner** (eski tip yılbaşı ışıkları gibi).

> **Tuzak:** Ters bağlı pilin emk'sını da toplamak. Ters pilin emk'sı **çıkarılır**; büyük taraf akımın yönünü belirler.

## 6. Pillerin paralel bağlanması

Şimdi özdeş pillerin **aynı kutuplarını** birbirine bağla: bütün + uçlar bir noktada, bütün − uçlar başka bir noktada. Bu **paralel bağlamadır**. Paralel kolların uçları arasındaki potansiyel farkı eşittir; yani eşdeğer emk **tek bir pilin emk'sı** kadar kalır. Pil sayısı artınca gerilim artmaz.

**Örnek 6.** 1,5 V'luk üç özdeş pil paralel bağlanıp 3 Ω'luk bir lambaya bağlanıyor. Lambadan ve her bir pilden geçen akım kaç amperdir?

**Çözüm.**

1. $\varepsilon_{eş} = 1{,}5$ V (tek pilinki kadar).
2. Ana kol (lamba) akımı: $I = \dfrac{1{,}5}{3} = 0{,}5$ A.
3. Özdeş piller bu akımı eşit paylaşır: her pilden $\dfrac{0{,}5}{3} = \dfrac{1}{6}$ A çekilir.

![Üstte R lambası olan bir devre; altında üç özdeş pil yan yana kollarda paralel bağlı, her pilin artı kutbu solda. Üst telde sağa doğru I oku, her pil kolunda sola doğru I bölü 3 oku var.](gorsel/tyt-fizik/07-03-paralel.svg "Paralel özdeş piller ana kol akımını eşit paylaşır: her pilden I/3 çekilir, lambanın akımı ise tek pildekiyle aynıdır.")

$$\varepsilon_{eş} = \varepsilon \qquad I = \frac{\varepsilon}{R} \qquad I_1 = I_2 = I_3 = \frac{I}{3}$$

**Paralel bağlamanın sonuçları:**

- Lambanın akımı ve parlaklığı **tek pille aynıdır**; pil eklemek parlaklığı değiştirmez.
- Her pilden çekilen akım azaldığı için piller **daha uzun süre** dayanır.
- Pillerden biri bozulur ya da çıkarılırsa lamba **yanmaya devam eder**.

> **Tuzak:** "Paralel bağlı pil sayısı artınca lamba daha parlak yanar" demek. İdeal özdeş pillerde lambanın akımı **değişmez**; değişen, her pilden çekilen akım ve pillerin ömrüdür.

## 7. Seri mi paralel mi? Karşılaştırma

Bir pilin tükenme süresi, ondan çekilen akımla **ters orantılıdır**. Seride her pilden büyük akım çekilir, piller çabuk biter; paralelde her pilden küçük akım çekilir, piller geç biter. Aşağıdaki tablo $n$ tane özdeş ideal pil ve direnci $R$ olan bir lamba içindir.

| | Seri bağlı $n$ pil | Paralel bağlı $n$ pil |
|---|---|---|
| Eşdeğer emk | $n \cdot \varepsilon$ | $\varepsilon$ |
| Lambanın akımı | $\frac{n \cdot \varepsilon}{R}$ (artar) | $\frac{\varepsilon}{R}$ (değişmez) |
| Her pilden çekilen akım | Lambanınkine eşit | Lambanınkinin $\frac{1}{n}$'i |
| Lambanın parlaklığı | Artar | Tek pille aynı |
| Pillerin tükenme süresi | Kısalır | Uzar |
| Bir pil çıkarılırsa | Lamba söner | Lamba yanmaya devam eder |
| Ne zaman seçilir? | Daha **yüksek gerilim** gerekince | Daha **uzun süre** gerekince |

Bir devrede hem seri hem paralel kısım varsa her pilden geçen akıma ayrı ayrı bak: **en büyük akımın geçtiği pil en önce tükenir.**

## ÖSYM tuzakları

> **Emk'yı kuvvet sanmak.** Elektromotor kuvvet, birim yüke verilen enerjidir: $\varepsilon = \frac{W}{q}$, birimi J/C yani volt.

> **Pilin büyüklüğü emk'yı belirler sanmak.** Emk pilin kimyasal yapısına bağlıdır; büyük pil aynı gerilimde daha uzun süre dayanır.

> **Ters bağlı pili toplamak.** Seride ters pilin emk'sı çıkarılır; akım, toplamı büyük olan tarafın yönündedir.

> **Paralel pil eklemek lambayı parlatır sanmak.** Paralel özdeş pillerde eşdeğer emk tek pilinkidir; lamba aynı parlaklıkta yanar, piller daha uzun dayanır.

> **Tükenme süresini ters kurmak.** Bir pilden ne kadar çok akım çekilirse o kadar **çabuk** biter. Seri bağlı ve tek başına kalan piller önce tükenir.

> **Kapasite hesabında çarpmak.** Çalışma süresi = kapasite (mAh) ÷ akım (mA).

## Kendini dene

### Soru 1
Üreteçler ve elektromotor kuvvet (emk) ile ilgili,

I. Elektromotor kuvvet bir kuvvet değildir; birimi volt olup birim yüke verilen enerjiyi gösterir.
II. Aynı maddelerden yapılmış büyük bir pilin emk'sı, küçük bir kalem pilinkinden büyüktür.
III. Şarj edilebilir bir pil prize takılıp doldurulurken elektrik enerjisi kimyasal enerjiye dönüştürülür.

yargılarından hangileri doğrudur?

A) Yalnız I
B) Yalnız II
C) I ve III
D) II ve III
E) I, II ve III

**Cevap:** C
**Çözüm:** Adında "kuvvet" geçse de emk birim yüke verilen enerjidir ve birimi volttur (I doğru). Şarj sırasında dış kaynaktan gelen akım kimyasal tepkimeleri tersine çevirir ve elektrik enerjisi kimyasal enerji olarak depolanır (III doğru). Pilin emk'sı büyüklüğüne değil içindeki maddelerin cinsine bağlıdır; büyük pil yalnızca daha uzun süre dayanır (II yanlış). E'yi seçen, büyük pilin daha yüksek gerilim verdiğini sanmıştır.

### Soru 2
Bir lambaya özdeş ve ideal piller paralel bağlanmıştır. Paralel bağlı pil sayısı artırılıyor.

Buna göre,

I. Lambanın parlaklığı artar.
II. Her bir pilden çekilen akım azalır.
III. Pillerin tükenme süresi uzar.

yargılarından hangileri doğrudur?

A) Yalnız I
B) Yalnız II
C) I ve III
D) II ve III
E) I, II ve III

**Cevap:** D
**Çözüm:** Paralel özdeş pillerde eşdeğer emk tek pilinkine eşittir; lambanın akımı $\frac{\varepsilon}{R}$ değişmez, parlaklık da değişmez (I yanlış). Bu akım daha çok pile paylaştırıldığı için her pilden çekilen akım azalır (II doğru) ve piller daha geç tükenir (III doğru). I'i içeren seçenekler paralel bağlamayı seriyle karıştırır.

### Soru 3
Emk'sı $15\text{ V}$ ve iç direnci $2\ \Omega$ olan bir üreteç, $3\ \Omega$'luk bir dirence bağlanıyor.

Devreden akım geçerken üretecin uçları arasındaki gerilim kaç volttur?

A) 3
B) 6
C) 9
D) 15
E) 21

**Cevap:** C
**Çözüm:** Akım hem dış dirençten hem iç dirençten geçer: $I = \frac{\varepsilon}{R + r} = \frac{15}{3 + 2} = 3\text{ A}$. İç dirençte $I \cdot r = 3 \cdot 2 = 6\text{ V}$ kaybolduğundan üretecin uçları arasındaki gerilim $V = \varepsilon - I \cdot r = 15 - 6 = 9\text{ V}$ olur. $3$ akım şiddetini, $6$ iç dirençte kaybolan gerilimi, $15$ iç direnci yok saymayı, $21$ ise $I \cdot r$'yi çıkarmak yerine toplamayı verir.

## Özet kartı

- **Üreteç** devrede potansiyel farkını korur, yüklere enerji verir; elektron üretmez. Pil ve akü kimyasal enerjiyi elektrik enerjisine dönüştürür.
- **Emk:** $\varepsilon = \frac{W}{q}$, birimi volt (J/C). Pilin maddelerine bağlıdır, büyüklüğüne bağlı değildir.
- **Kapasite (mAh):** çalışma süresi = kapasite ÷ akım. Çok akım çekilen pil çabuk biter.
- **İç direnç:** akım varken pilin uçlarındaki gerilim emk'dan küçüktür, pil ısınır. İdeal üreteçte $r = 0$.
- **Seri:** emk'lar toplanır (ters pil çıkarılır), lamba parlar, piller çabuk biter, bir pil çıkarsa lamba söner.
- **Paralel (özdeş):** emk tek pilinki kadar, lamba aynı parlaklıkta, her pilden $\frac{I}{n}$ çekilir, piller uzun dayanır.

## Sonraki adım

Alıştırmaya geç (aşağıdaki düğme). 12 soruda emk ve enerji hesabını, kapasiteden çalışma süresini, ters bağlı pilli seri devreleri, paralel pillerde akım paylaşımını ve hangi pilin önce tükeneceğini çalışacaksın. Bir sonraki derste elektrik enerjisinin lambada ve ısıtıcıda nasıl harcandığını, yani **elektrik enerjisi, elektriksel güç ve lamba parlaklıklarını** göreceksin; bugün "daha parlak" dediğin şeyi orada sayıyla karşılaştıracaksın.
