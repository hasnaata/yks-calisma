---
baslik: Hal Değişimi
ders: tyt-fizik
sure: 20 dk
kaynak: MEBİ Konu Özeti d02ca5378a
guncelleme: 2026-12-13
---
# Hal Değişimi

<div class="giris" dir="rtl" lang="ar">

**الدرس ده عن إيه؟** ليه التلج وهو بيسيح في الكوباية درجة حرارته بتفضل صفر، مع إنه بياخد حرارة طول الوقت.

- هتعرف أنواع تغيّر الحالة (hâl değişimi): الانصهار (erime) والتجمد (donma) والتبخر (buharlaşma) والتكثف (yoğuşma) والتسامي (süblimleşme).
- هتفهم مين بياخد حرارة ومين بيدّي حرارة، والفرق بين التبخر والغليان (kaynama).
- هتحسب الحرارة الكامنة (hâl değiştirme ısısı) وتقرا منحنى التسخين خطوة بخطوة.

**ليه مهم؟** الرسم البياني اللي فيه خطوط أفقية بييجي في TYT كتير، واللي يفهم معنى الخط الأفقي ده بيكسب السؤال.

الدرس ٢٠ دقيقة، وأغلب أمثلته من البيت والمطبخ والحياة اليومية، فهتفتكره بسهولة.

</div>

**Bu dersin sonunda:** bir hâl değişiminde maddenin ısı alıp almadığını söyleyebilecek, $Q = m \cdot L$ ile gereken ısıyı hesaplayabilecek ve bir sıcaklık–ısı grafiğinde maddenin her aralıkta hangi hâlde olduğunu okuyabileceksin.

> **TYT'de yeri:** Sık gelen kalıplar: (1) sıcaklık–ısı ya da sıcaklık–zaman grafiğinde yatay bölgeleri yorumlama (hangi hâller birlikte, hangi madde daha çok ısı ister), (2) "hâl değişimi sırasında sıcaklık, iç enerji, kinetik enerji" üzerine I-II-III yargıları, (3) buharlaşma–kaynama farkı ve günlük hayat olayları (terleme, düdüklü tencere, kırağı). Hesap genelde $Q = m \cdot L$ ile $Q = m \cdot c \cdot \Delta T$'nin toplamıdır.

## Önce hatırla

<details><summary>Geçen dersten: 500 g su 20 °C'den 60 °C'ye ısıtılıyor. Suya kaç kalori ısı verilmiştir? (c<sub>su</sub> = 1 cal/g·°C)</summary>
$\Delta T = 60 - 20 = 40$ °C. $Q = m \cdot c \cdot \Delta T = 500 \cdot 1 \cdot 40 = 20\,000$ cal. Unutma: bu formül yalnızca madde <b>hâl değiştirmezken</b> geçerlidir. Bugün sıcaklığın hiç değişmediği hâlde ısının harcandığı aralıkları göreceksin.
</details>

<details><summary>Geçen dersten: Kütleleri eşit su ve demire eşit ısı veriliyor. Hangisinin sıcaklığı daha çok artar, neden?</summary>
<b>Demirin.</b> Eşit kütle ve eşit ısıda öz ısısı küçük olan daha çok ısınır; demirin öz ısısı (0,107 cal/g·°C) suyunkinden (1 cal/g·°C) çok küçüktür. Öz ısı maddenin <b>hâline</b> de bağlıdır: buzun öz ısısı yaklaşık 0,5 cal/g·°C'dir. Bu bilgi bugün grafiklerin eğimini yorumlarken işine yarayacak.
</details>

## 1. Maddenin hâlleri ve hâl değişimleri

Sabah buzdolabından çıkardığın buz kalıbı öğlen su olur. Çaydanlıktaki su kaynar, buhar kapağa çarpınca damlacık olur. Kış sabahı arabanın camında beyaz buz kristalleri görürsün. Bunların hepsinde madde aynıdır (su); değişen yalnızca **hâli**dir.

Madde **katı, sıvı, gaz** ve **plazma** hâllerinde bulunabilir. Bir hâlden ötekine geçişe **hâl değişimi** denir. Hâl değişimi fiziksel bir olaydır: maddenin kimliği değişmez, buz da su da buhar da $H_2O$'dur.

![Yukarıdan aşağıya katı, sıvı, gaz ve plazma kutuları. Aşağı inen kırmızı oklar: erime, buharlaşma, iyonlaşma. Yukarı çıkan mavi oklar: donma, yoğuşma, deiyonizasyon. Sağ kenarda katıdan gaza kesikli kırmızı ok, süblimleşme; sol kenarda gazdan katıya kesikli mavi ok, kırağılaşma.](gorsel/tyt-fizik/05-03-hal-semasi.svg "Aşağı inmek, yani taneciklerin daha serbest hâle geçmesi ısı ister (kırmızı). Yukarı çıkan her ok ısı verir (mavi).")

| Isı **alan** hâl değişimleri | Örnek | Isı **veren** hâl değişimleri | Örnek |
|---|---|---|---|
| Erime (katı → sıvı) | Buzun suya dönmesi | Donma (sıvı → katı) | Buzlukta suyun buz olması |
| Buharlaşma (sıvı → gaz) | Islak çamaşırın kuruması | Yoğuşma (gaz → sıvı) | Tencere kapağındaki damlalar |
| Süblimleşme (katı → gaz) | Naftalinin, kuru buzun ($CO_2$) küçülmesi | Kırağılaşma (gaz → katı) | Soğuk gecede yapraklarda kırağı |
| İyonlaşma (gaz → plazma) | Şimşek, kutup ışıkları | Deiyonizasyon (plazma → gaz) | Şimşekten sonra havanın normale dönmesi |

**Neden?** Katıda tanecikler birbirine sıkı bağlıdır, yalnızca yerinde titreşir. Sıvıda bağlar gevşer, tanecikler birbirinin üstünden kayar. Gazda tanecikler neredeyse bağımsızdır. Taneciği daha serbest bir hâle geçirmek bağları gevşetmeyi, yani **enerji vermeyi** gerektirir. Ters yönde aynı enerji çevreye geri verilir.

**Plazma**, gaz taneciklerinin çok yüksek enerjiyle elektronlarını kaybedip iyonlara ayrıldığı hâldir. Güneş ve yıldızlar, şimşek, kutup ışıkları ve floresan lamba içindeki gaz plazma örnekleridir.

![Bir yaprağın üstünü tamamen kaplamış beyaz, tüylü buz kristalleri; arka plan bulanık mavi.](gorsel/tyt-fizik/05-03-kiragi.jpg "Kırağı: havadaki su buharı soğuk yaprağa değince sıvı olmadan doğrudan buz kristaline dönüşür (kırağılaşma). Görsel: W.carter, CC BY-SA 4.0.")

Günlük hayattan iki kullanım:

- **Terleme serinletir.** Ter buharlaşırken gereken ısıyı derimizden alır.
- **Don gecesinde meyve ağaçlarına su püskürtülür.** Su donarken çevresine ısı verir; tomurcuk, üzerindeki su tamamen donana kadar 0 °C'nin altına inmez.

> **Tuzak:** "Donma soğuk bir olaydır, ısı alır" diye düşünme. Donan madde ısı **verir**; buzluk bu ısıyı sudan çektiği için su donar. Aynı şekilde yoğuşma ısı verir: 100 °C'lik buhar cilde değip yoğuşurken çok ısı bıraktığı için buhar yanığı, kaynar su yanığından daha tehlikelidir.

## 2. Isı alıyor ama ısınmıyor

**Örnek 1.** Bir tencereye buz parçaları ve biraz su koyup ocağa alıyorsun, içine termometre daldırıyorsun. Ocak sürekli ısı veriyor. Buz erirken termometre ne gösterir?

**Çözüm.**

1. Karışımda buz olduğu sürece termometre **0 °C**'de kalır.
2. Verilen ısı buz taneciklerini hızlandırmaya değil, aralarındaki bağları gevşetmeye harcanır.
3. Son buz parçası da eriyince sıcaklık yeniden artmaya başlar.

**Kural:** Saf bir madde hâl değiştirirken, madde **tamamen** hâl değiştirene kadar **sıcaklığı sabit kalır**.

- Sıcaklık sabit olduğu için taneciklerin **ortalama kinetik enerjisi** değişmez.
- Verilen ısı taneciklerin **potansiyel enerjisini** (bağ enerjisini) artırır. Bu yüzden **iç enerji artar.**
- Saf bir maddenin erime sıcaklığı donma sıcaklığına, kaynama sıcaklığı yoğuşma sıcaklığına **eşittir**. Su deniz seviyesinde 0 °C'de hem erir hem donar, 100 °C'de hem kaynar hem yoğuşur.
- Aynı koşullarda farklı saf maddelerin hâl değişim sıcaklıkları farklıdır. Bu yüzden erime ve kaynama sıcaklığı **ayırt edici özelliktir**.

| Hâl değişim sıcaklığı neye bağlıdır? | Neye bağlı değildir? |
|---|---|
| Maddenin cinsine (su 100 °C, alkol yaklaşık 78 °C'de kaynar) | Maddenin kütlesine |
| Dış basınca: basınç artınca kaynama sıcaklığı **yükselir** | Verilen ısıya, ısıtıcının gücüne |
| Saflığa: suya tuz katılırsa donma sıcaklığı **düşer**, kaynama sıcaklığı **yükselir** | Isıtma süresine |

- **Düdüklü tencere** içindeki basıncı artırır; su 100 °C'nin üstünde kaynar, yemek çabuk pişer.
- **Yüksek dağda** açık hava basıncı düşüktür; su 100 °C'den düşük sıcaklıkta kaynar, yemek geç pişer.
- **Kışın yollara tuz** dökülür: tuzlu su 0 °C'nin altında donar, yolda buz tutmaz.
- Çoğu madde için basınç artınca erime sıcaklığı da yükselir. Buz bunun istisnasıdır: buz eriyince hacmi küçüldüğü için basınç artınca buzun erime sıcaklığı **düşer**.

> **Tuzak:** "Ocağı açarsam kaynayan su 100 °C'nin üstüne çıkar" yanlıştır. Isıtıcıyı güçlendirmek suyu **daha çabuk** buharlaştırır, kaynama sıcaklığını değiştirmez. Kaynama sıcaklığını değiştiren, **basınç** ve **saflıktır**.

## 3. Ne kadar ısı gerekir? $Q = m \cdot L$

**Örnek 2.** 0 °C'deki 200 g buzun tamamını 0 °C'de suya dönüştürmek için kaç kalori gerekir? (Buzun erime ısısı 80 cal/g)

**Çözüm.**

1. Her 1 g buz, erimek için 80 cal ister.
2. 200 g buz bunun 200 katını ister: $Q = 200 \cdot 80 = 16\,000$ cal.
3. Sıcaklık değişmediği için burada $\Delta T$ yoktur; $Q = m \cdot c \cdot \Delta T$ kullanılmaz.

Hâl değişim sıcaklığındaki saf bir maddenin **1 gramının** hâl değiştirmesi için gereken ısıya **hâl değiştirme ısısı** denir. Sembolü $L$'dir.

$$Q = m \cdot L$$

- $Q$: hâl değişimi için alınan ya da verilen ısı (J ya da cal)
- $m$: hâl değiştiren kütle (kg ya da g)
- $L$: hâl değiştirme ısısı (SI'da J/kg; yaygın olarak cal/g)

| Ad | Sembol | Su için değer | Eşit olduğu ısı |
|---|---|---|---|
| Erime ısısı | $L_E$ | 80 cal/g (yaklaşık 334 000 J/kg) | Donma ısısı: $L_E = L_D$ |
| Buharlaşma ısısı | $L_B$ | 540 cal/g (yaklaşık 2 260 000 J/kg) | Yoğuşma ısısı: $L_B = L_Y$ |

1 g buzu eritmek için aldığın 80 cal'i, o 1 g su donarken geri verir. Buharlaşma ve yoğuşmada da aynı şey 540 cal ile olur.

**Örnek 3.** 100 °C'deki 10 g suyu tamamen buhar yapmak için gereken ısıyı, aynı suyu 0 °C'den 100 °C'ye ısıtmak için gereken ısıyla karşılaştır. ($L_B = 540$ cal/g, $c_{su} = 1$ cal/g·°C)

**Çözüm.**

1. Buharlaştırma: $Q = m \cdot L_B = 10 \cdot 540 = 5400$ cal.
2. Isıtma: $Q = m \cdot c \cdot \Delta T = 10 \cdot 1 \cdot 100 = 1000$ cal.
3. Buharlaştırmak, 0 °C'den kaynamaya getirmekten **5,4 kat** fazla ısı ister. Çaydanlığın kaynaması kısa, suyun tamamen bitmesi çok uzun sürer.

| $L$ (hâl değiştirme ısısı) neye bağlıdır? | Neye bağlı değildir? |
|---|---|
| Maddenin cinsine (ayırt edicidir) | Kütleye |
| Hâl değişiminin türüne ($L_B$ ile $L_E$ farklı) | Verilen ısıya |

Gereken toplam ısı $Q$ ise kütleye **bağlıdır**: kütle iki katına çıkarsa $Q$ iki katına çıkar, $L$ değişmez.

> **Tuzak:** $L$ ile $Q$'yu karıştırma. "Buzun kütlesi artarsa erime ısısı artar" yanlıştır; artan, eritmek için gereken **toplam ısı** $Q$'dur. $L$, öz ısı gibi 1 grama göre tanımlanır.

## 4. Isınma eğrisini okumak

−20 °C'deki buzu ocağa koyup buhar olana kadar ısıttığını düşün. Sıcaklığı verilen ısıya göre çizersen beş bölüm görürsün: eğik, yatay, eğik, yatay, eğik.

![Sıcaklık–verilen ısı grafiği. Buz eğik çizgiyle 0 °C'ye çıkıyor, 0 °C'de yatay buz + su bölümü, sonra su eğik çizgiyle 100 °C'ye çıkıyor, 100 °C'de uzun yatay su + buhar bölümü, sonra buhar eğik çizgiyle yükseliyor. Kırılma noktaları Q1'den Q5'e kadar işaretli.](gorsel/tyt-fizik/05-03-isinma-egrisi.svg "Yatay bölümler hâl değişimidir; iki hâl birlikte bulunur. Kaynama bölümü erime bölümünden uzundur, çünkü 540 cal/g, 80 cal/g'dan büyüktür.")

| Aralık | Ne var? | Sıcaklık | Kullanılan bağıntı |
|---|---|---|---|
| $0$ – $Q_1$ | Yalnız buz | Artar | $Q_1 = m \cdot c_{buz} \cdot \Delta T_1$ |
| $Q_1$ – $Q_2$ | Buz + su (erime) | 0 °C'de sabit | $Q_2 - Q_1 = m \cdot L_E$ |
| $Q_2$ – $Q_3$ | Yalnız su | Artar | $Q_3 - Q_2 = m \cdot c_{su} \cdot \Delta T_2$ |
| $Q_3$ – $Q_4$ | Su + buhar (kaynama) | 100 °C'de sabit | $Q_4 - Q_3 = m \cdot L_B$ |
| $Q_4$ – $Q_5$ | Yalnız buhar | Artar | $Q_5 - Q_4 = m \cdot c_{buhar} \cdot \Delta T_3$ |

Grafikten okunacak üç şey:

- **Yatay bölümün yüksekliği** hâl değişim sıcaklığıdır (erime ya da kaynama noktası).
- **Yatay bölümün uzunluğu** $m \cdot L$'dir. Kütleler eşitse uzun olan, hâl değiştirme ısısı büyük olandır.
- **Eğik bölümün dikliği** $\dfrac{1}{m \cdot c}$'dir. Buzun öz ısısı (0,5) suyunkinin (1) yarısı olduğundan buz bölümü su bölümünden **iki kat diktir**.

**Örnek 4.** −20 °C'deki 50 g buz, 40 °C'lik su oluncaya kadar ısıtılıyor. Gereken toplam ısı kaç kaloridir? ($c_{buz} = 0{,}5$ cal/g·°C, $L_E = 80$ cal/g, $c_{su} = 1$ cal/g·°C)

**Çözüm.** Her bölümü ayrı hesapla, sonra topla.

1. Buzu −20 °C'den 0 °C'ye ısıtmak: $50 \cdot 0{,}5 \cdot 20 = 500$ cal.
2. 0 °C'de eritmek: $50 \cdot 80 = 4000$ cal.
3. Suyu 0 °C'den 40 °C'ye ısıtmak: $50 \cdot 1 \cdot 40 = 2000$ cal.
4. Toplam: $500 + 4000 + 2000 = 6500$ cal.

![Ölçekli sıcaklık–verilen ısı grafiği. −20 °C'den 500 cal'de 0 °C'ye çıkan kısa eğik çizgi; 500 cal'den 4500 cal'e kadar 0 °C'de yatay çizgi; 4500 cal'den 6500 cal'de 40 °C'ye çıkan eğik çizgi. Üstte 500, 4000 cal (erime) ve 2000 cal aralık okları.](gorsel/tyt-fizik/05-03-ornek-grafik.svg "Isının en büyük kısmı (4000 cal) sıcaklığı hiç değiştirmeyen erime bölümüne gider.")

> **Dikkat:** Hâl değiştiren saf maddenin sıcaklığı değişmediği için **hâl değiştirmemiş kısmının** özkütlesi de değişmez. Erimekte olan bir buz parçasının kalan buzunun özkütlesi, erime boyunca aynıdır.

> **Tuzak:** Bölümleri atlamak. "−20 °C'deki buzu eritmek" için önce buzu 0 °C'ye getirmen gerekir; yalnızca $m \cdot L_E$ yazan öğrenci ilk bölümü unutur. Buz bölümünde $c_{su}$ değil $c_{buz}$ kullanılır.

## 5. Buharlaşma ile kaynama aynı şey değil

Islak çamaşır balkonda 25 °C'de kurur; su 100 °C'ye hiç çıkmadan buhar olmuştur. Bu **buharlaşmadır**. Çaydanlıkta ise 100 °C'de suyun her yerinden kabarcıklar yükselir. Bu **kaynamadır**. İkisi de sıvıdan gaza geçiştir ve ikisi de ısı alır, ama farklı koşullarda olur.

| | Buharlaşma | Kaynama |
|---|---|---|
| Hangi sıcaklıkta? | **Her sıcaklıkta** | Yalnızca kaynama sıcaklığında |
| Sıvının neresinde? | Yalnızca **yüzeyinde** | Sıvının **her yerinde** (kabarcıklar) |
| Başlama koşulu | Yüzeydeki hızlı tanecikler kaçar | Sıvının buhar basıncı **dış basınca eşit** olur |
| Sırasında sıcaklık | Dışarıdan ısı verilmezse sıvı **soğur** | Sabit kalır |

**Buharlaşma hızını artıranlar:** sıcaklığın artması, açık yüzeyin genişlemesi (çamaşırı sermek), rüzgâr, havanın kuru olması, dış basıncın azalması. Kolonya ve alkol sudan çabuk buharlaşır; buharlaşma maddenin cinsine de bağlıdır.

**Neden buharlaşma serinletir?** Yüzeyden kaçan tanecikler en hızlı olanlardır. Geride kalanların ortalama kinetik enerjisi azalır, yani sıvı soğur. Toprak testideki su, gözeneklerden sızıp buharlaştığı için serin kalır.

> **Tuzak:** "Su ancak 100 °C'de buhar olur" yanlıştır. 100 °C, deniz seviyesinde suyun **kaynama** sıcaklığıdır. Buharlaşma her sıcaklıkta olur; buz bile 0 °C'nin altında yüzeyinden yavaşça süblimleşir.

## ÖSYM tuzakları

> **Sıcaklık sabit, öyleyse enerji de sabit.** Yanlış. Hâl değişimi sırasında madde ısı alır (ya da verir); ortalama kinetik enerji sabittir ama **iç enerji** değişir.

> **Donma ve yoğuşmayı "ısı alan" sanmak.** Taneciklerin bağlandığı her geçiş (donma, yoğuşma, kırağılaşma, deiyonizasyon) çevreye ısı **verir**.

> **Isıtıcıyı güçlendirince kaynama sıcaklığının yükseleceğini sanmak.** Güçlü ısıtıcı yalnızca süreyi kısaltır. Kaynama sıcaklığını dış basınç ve saflık değiştirir.

> **$L$'nin kütleye bağlı olduğunu sanmak.** $L$ ayırt edicidir, kütleyle değişmez. Kütleyle değişen toplam ısı $Q = m \cdot L$'dir.

> **Grafikte yatay bölümde $Q = m \cdot c \cdot \Delta T$ kullanmak.** Yatay bölümde $\Delta T = 0$'dır; ısı $m \cdot L$ ile bulunur. Eğik bölümde ise hâline uygun öz ısı kullanılır.

> **Eşit kütleli iki maddenin grafiğinde yatay bölümleri karşılaştırırken yüksekliğe bakmak.** Yükseklik hâl değişim sıcaklığını, **uzunluk** hâl değiştirme ısısını verir.

## Kendini dene

### Soru 1
Aşağıdaki olaylardan hangisi süblimleşmeye örnektir?

A) Kış sabahı otomobil camında buz kristallerinin oluşması
B) Dolaptaki naftalin topaklarının zamanla küçülmesi
C) Soğuk su şişesinin dış yüzeyinde su damlalarının oluşması
D) Bardaktaki buz küplerinin suya dönüşmesi
E) Açıkta bırakılan kolonyanın azalması

**Cevap:** B
**Çözüm:** Naftalin katıdan doğrudan gaza geçer; bu süblimleşmedir. A, gazdan doğrudan katıya geçiştir (kırağılaşma). C, havadaki su buharının soğuk yüzeyde sıvıya dönmesidir (yoğuşma). D erime, E buharlaşmadır.

### Soru 2
Kaynama sıcaklığındaki 50 g suyun tamamını aynı sıcaklıkta buhar hâline getirmek için kaç kalori ısı gerekir? ($L_B = 540$ cal/g, $c_{su} = 1$ cal/g·°C, $L_E = 80$ cal/g)

A) 4000
B) 5000
C) 22 000
D) 27 000
E) 54 000

**Cevap:** D
**Çözüm:** Su zaten kaynama sıcaklığında olduğu için yalnızca hâl değişimi vardır: $Q = m \cdot L_B = 50 \cdot 540 = 27\,000$ cal. A, erime ısısını kullanmaktır ($50 \cdot 80$). B, suyu 0 °C'den 100 °C'ye ısıtma ısısıdır ($50 \cdot 1 \cdot 100$), burada gerekmez. C, iki ısıyı çıkarmaktır. E, 100 g için hesaplamaktır.

### Soru 3
Balkona asılan ıslak çamaşırların kuruması ve buharlaşma olayıyla ilgili,

I. Çamaşırların genişçe serilmesi, açık yüzey alanını büyüttüğü için buharlaşmayı hızlandırır.
II. Havanın rüzgârlı ve kuru olması çamaşırların daha kısa sürede kurumasını sağlar.
III. Buharlaşma sırasında sıvıdan ayrılan tanecikler en yavaş olanlar olduğundan kalan sıvının sıcaklığı artar.

yargılarından hangileri doğrudur?

A) Yalnız I
B) Yalnız II
C) I ve II
D) II ve III
E) I, II ve III

**Cevap:** C
**Çözüm:** Buharlaşma yalnızca yüzeyde gerçekleştiği için açık yüzeyin genişlemesi buharlaşma hızını artırır (I doğru). Rüzgâr ve kuru hava da yüzeyden ayrılan buharı uzaklaştırarak kurumayı hızlandırır (II doğru). Buharlaşırken sıvıdan ayrılanlar en **hızlı** taneciklerdir; geride kalanların ortalama kinetik enerjisi azaldığı için sıvı soğur, sıcaklığı artmaz (III yanlış). E'yi seçen, buharlaşmanın serinletici etkisini ters yorumlamıştır.

## Özet kartı

- Isı **alan** hâl değişimleri: erime, buharlaşma, süblimleşme, iyonlaşma. Isı **veren**: donma, yoğuşma, kırağılaşma, deiyonizasyon.
- Saf madde hâl değiştirirken sıcaklık ve ortalama kinetik enerji sabit kalır; iç enerji (potansiyel enerji) değişir.
- Erime sıcaklığı = donma sıcaklığı, kaynama sıcaklığı = yoğuşma sıcaklığı; ayırt edicidir. Basınç ve saflıkla değişir, kütle ve ısıtıcı gücüyle değişmez.
- $Q = m \cdot L$. Su için $L_E = L_D = 80$ cal/g, $L_B = L_Y = 540$ cal/g. $L$ kütleye bağlı değildir.
- Isınma eğrisinde yatay bölüm = iki hâl birlikte; yükseklik hâl değişim sıcaklığı, uzunluk $m \cdot L$; eğik bölümün dikliği $\frac{1}{m \cdot c}$.
- Buharlaşma her sıcaklıkta ve yüzeyde olur, soğutur; kaynama belirli sıcaklıkta ve her yerde olur, sıcaklık sabittir.

## Sonraki adım

Alıştırmaya geç (aşağıdaki düğme). Sonraki ders: **Isıl Denge**. Sıcak ve soğuk maddeleri karıştırdığında ortak son sıcaklığı bulacaksın; karışımda buz varsa bugünkü $Q = m \cdot L$ orada yeniden işine yarayacak.
