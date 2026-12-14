---
baslik: Basınç Kavramı, Katılarda Basınç ve Basınç Kuvveti
ders: tyt-fizik
sure: 20 dk
kaynak: "MEBİ Konu Özeti 07bb4061a4"
guncelleme: 2026-12-13
---
# Basınç Kavramı, Katılarda Basınç ve Basınç Kuvveti

<div class="giris" dir="rtl" lang="ar">

**الدرس ده عن إيه؟** عن الضغط (basınç)، يعني القوة اللي بتنزل على كل متر مربع من السطح، وعن قوة الضغط (basınç kuvveti) اللي بتنزل على السطح كله.

- هتعرف ليه لما تقف على رجل واحدة بتغرز في التلج أكتر، مع إن وزنك ما اتغيّرش.
- هتفرّق بين الضغط وقوة الضغط، وتعرف كل واحد فيهم بيعتمد على إيه.
- هتتعلم تقارن ضغط الطوب والأجسام الصلبة (katılar) لما مساحة القاعدة أو الوزن يتغيّر.

**ليه مهم؟** في TYT بييجي سؤال فيه طوب متحط بأشكال مختلفة أو موقف من الحياة اليومية، والمطلوب مقارنة؛ ده فهم أكتر من حسابات.

الدرس ٢٠ دقيقة، وأمثلته من حاجات بتشوفها كل يوم: الجزمة في التلج والسكينة والمسمار.

</div>

**Bu dersin sonunda:** bir katının yatay zemine uyguladığı basınç kuvvetini ve basıncı hesaplayabilecek, ağırlık ya da taban alanı değiştiğinde hangisinin değişip hangisinin değişmediğini söyleyebileceksin.

> **TYT'de yeri:** Üç kalıp gelir: (1) aynı tuğlanın ya da üst üste konan tuğlaların farklı konumlardaki basınçlarını sıralama, (2) kar ayakkabısı, keskin bıçak, paletli araç gibi günlük durumlardan "basınç artar mı, azalır mı?" yorumu, (3) basınç ile basınç kuvvetini ayırt eden I-II-III yargıları.

## Önce hatırla

<details><summary>Geçen dersten: Düz bir telden geçen akım 2 katına çıkarılırsa telden aynı uzaklıktaki bir noktada manyetik alan şiddeti nasıl değişir?</summary>
Manyetik alan şiddeti akımla doğru orantılıdır; alan da <b>2 katına</b> çıkar. Bugün de bir büyüklüğün bir başkasıyla doğru ya da ters orantılı olmasını kullanacaksın.
</details>

<details><summary>Geçen dersten: Akım değişmeden tele olan uzaklık 2 katına çıkarsa manyetik alan şiddeti ne olur?</summary>
Alan, tele olan dik uzaklıkla ters orantılıdır; <b>yarıya</b> iner. Bugünkü derste de basınç, yüzey alanıyla ters orantılı olacak.
</details>

## 1. Basınç ve basınç kuvveti

Karlı bir günde iki ayağının üzerinde duruyorsun, kar biraz çöküyor. Bir ayağını kaldırınca ayağın kara daha çok batıyor. Ağırlığın değişmedi; değişen, ağırlığının dağıldığı alan.

- Bir yüzeyin **tamamına dik** etki eden kuvvete **basınç kuvveti** denir.
- Yüzeyin **birim alanına** (1 m²'sine) dik etki eden kuvvete **basınç** denir.

$$P = \frac{F}{S}$$

Burada $P$ basınç (pascal, Pa), $F$ yüzeye dik etki eden kuvvet (newton, N), $S$ yüzey alanıdır (m²). $1 \text{ Pa} = 1 \text{ N/m}^2$. Kuvvet nereden gelirse gelsin (ağırlık, elinle itme, bir başka cismin yükü) basınç bu formülle bulunur; kuvvetin yüzeye dik olmayan kısmı basınç oluşturmaz.

**Örnek 1.** Ağırlığı 600 N olan bir öğrencinin her ayakkabısının yere değen alanı 0,02 m²'dir. İki ayağı üzerinde ve tek ayağı üzerinde dururken yere uyguladığı basınç kaç Pa'dır?

**Çözüm.**

1. İki ayak: $S = 2 \cdot 0{,}02 = 0{,}04 \text{ m}^2$, $P = \dfrac{600}{0{,}04} = 15\,000$ Pa.
2. Tek ayak: $S = 0{,}02 \text{ m}^2$, $P = \dfrac{600}{0{,}02} = 30\,000$ Pa.
3. Basınç kuvveti iki durumda da **600 N**'dur; alan yarıya inince basınç **2 katına** çıkar.

![P ekseni kPa, S ekseni metrekare olan bir grafik. Mavi eğri, S arttıkça azalan bir hiperbol. S = 0,02 m² noktasında kırmızı nokta, basınç 30 kPa, yanında tek ayak yazıyor. S = 0,04 m² noktasında yeşil nokta, basınç 15 kPa, yanında iki ayak yazıyor. Sağ üstte F = 600 N.](gorsel/tyt-fizik/08-01-grafik.svg "Kuvvet sabitken alan 2 katına çıkınca basınç yarıya iner: basınç, yüzey alanıyla ters orantılıdır.")

İki kavramı karıştırmamak için yan yana koy:

| | Basınç | Basınç kuvveti |
|---|---|---|
| Simge ve birim | $P$, pascal (Pa) | $F$, newton (N) |
| Ne anlatır? | 1 m²'ye düşen dik kuvvet | Yüzeyin tamamına etki eden dik kuvvet |
| Büyüklük türü | Skaler | Vektörel (yüzeye dik) |
| Yatay zemindeki bir katı için | $\dfrac{G}{S}$ | Cismin ağırlığı $G$ |
| Taban alanı büyürse | Azalır | **Değişmez** |

> **Tuzak:** "Tek ayak üzerinde durunca yere daha büyük kuvvet uygularım" demek. Kuvvet (ağırlık) aynıdır; artan **basınçtır**.

## 2. Katılarda basınç: ağırlık aynı, alan farklı

Yatay zeminde duran ve üzerine başka bir kuvvet etki etmeyen bir katının zemine uyguladığı **basınç kuvveti ağırlığına eşittir**: $F = G$. Cismi hangi yüzeyinin üzerine koyarsan koy ağırlığı değişmez, bu yüzden basınç kuvveti de değişmez. Değişen, ağırlığın dağıldığı alandır.

**Örnek 2.** Ağırlığı 20 N olan bir tuğlanın boyutları 20 cm, 10 cm ve 5 cm'dir. Tuğla aşağıdaki üç konumda zemine konuyor.

![Yatay zeminde aynı tuğla üç konumda. I: yatık, ölçüler 20, 10, 5; taban alanı 200 cm kare. II: yan yüzeyi üzerinde, ölçüler 20, 10, 5; taban alanı 100 cm kare. III: dik, ölçüler 10, 20, 5; taban alanı 50 cm kare. Her tuğlanın zemine değen yüzü kesikli mavi çizgiyle gösterilmiş.](gorsel/tyt-fizik/08-01-tuglalar.svg "Ölçüler cm. Kesikli mavi çizgi zemine değen yüzeydir. Tuğla aynı, ağırlık aynı; yalnızca taban alanı değişiyor.")

**Çözüm.** Alanları m²'ye çevir: $1 \text{ cm}^2 = 10^{-4} \text{ m}^2$.

| Konum | Taban alanı | Basınç kuvveti | Basınç $P = \dfrac{G}{S}$ |
|---|---|---|---|
| I (yatık) | $200 \text{ cm}^2 = 0{,}02 \text{ m}^2$ | 20 N | 1000 Pa |
| II (yan) | $100 \text{ cm}^2 = 0{,}01 \text{ m}^2$ | 20 N | 2000 Pa |
| III (dik) | $50 \text{ cm}^2 = 0{,}005 \text{ m}^2$ | 20 N | 4000 Pa |

Sıralama: $P_{III} > P_{II} > P_I$; basınç kuvvetleri ise **eşittir**. Kuma konsalardı tuğla III konumunda en çok batardı.

Aynı fikir günlük hayatta her yerde karşına çıkar:

| Durum | Ne yapılıyor? | Sonuç |
|---|---|---|
| Kar ayakkabısı, paletli tank, kar ambulansı | Zemine değen alan büyütülüyor | Basınç **azalır**, kara ya da çamura batmaz |
| Ağır yük kamyonunda çok sayıda geniş teker | Alan büyütülüyor | Basınç azalır, yol ve zemin daha az zarar görür |
| Ördeğin perdeli ayağı | Alan büyük | Çamura tavuktan daha az batar |
| Bıçağı bilemek, iğnenin ve çivinin sivri ucu | Alan küçültülüyor | Aynı kuvvetle basınç **artar**, kolay keser, kolay batar |

![İki kar ayakkabısı: ahşap çerçeveli, ağ örgülü, uzun ve geniş birer taban. Üzerlerine deri birer bot bağlanmış; botun tabanı, ağ örgülü tabanın küçük bir kısmını kaplıyor.](gorsel/tyt-fizik/08-01-kar-ayakkabisi.jpg "Botun tabanını ağ örgülü yüzeyle karşılaştır: ağırlık aynı kalır, alan birkaç kat büyür, kara yapılan basınç o kadar küçülür. Görsel: Matt Boulton, CC BY-SA 2.0.")

**Çivi deneyi.** Bir çiviyi baş ve işaret parmağın arasında sıkıştır. Çivi dengede olduğuna göre iki parmağa **eşit büyüklükte** kuvvet uygular. Ama sivri ucun alanı çok küçük olduğu için o parmaktaki **basınç** çok daha büyüktür; acıyı orada hissedersin.

| Basınç neye bağlıdır? | Neye bağlı değildir? |
|---|---|
| Yüzeye dik etki eden kuvvete (doğru orantılı) | Cismin maddesine (kuvvet ve alan aynı kaldıkça) |
| Kuvvetin etki ettiği yüzey alanına (ters orantılı) | Zeminin sert ya da yumuşak olmasına (yumuşak zemin yalnızca etkiyi gösterir) |
| Katılarda ağırlığa, dolayısıyla yer çekimine: aynı cisim Ay'da daha az basınç yapar | Cismin zemine değmeyen kısımlarının şekline |

> **Tuzak:** "Ağırlığı eşit cisimlerin basınçları da eşittir" demek. Ağırlıkları eşit cisimlerin yatay zemine uyguladığı **basınç kuvvetleri** eşittir; basınçları ancak taban alanları da eşitse eşittir.

## 3. Ağırlık da alan da değişirse: oranlara bak

Üst üste ya da yan yana konan tuğlalarda hem ağırlık hem taban alanı değişir. O zaman her düzenek için **toplam ağırlık / zemine değen alan** oranını yaz.

**Örnek 3.** Her biri $G$ ağırlığında özdeş tuğlaların küçük yüzünün alanı $S$, büyük yüzününki $2S$'dir. Üç düzenek kuruluyor: (I) iki tuğla üst üste, dik ($S$ yüzleri üzerinde); (II) tek tuğla yatık; (III) iki tuğla yan yana yatık, üçüncüsü bunların üzerinde. Basınçları sırala.

**Çözüm.**

| Düzenek | Toplam ağırlık | Zemine değen alan | Basınç |
|---|---|---|---|
| I | $2G$ | $S$ | $\dfrac{2G}{S}$ |
| II | $G$ | $2S$ | $\dfrac{G}{2S}$ |
| III | $3G$ | $2S + 2S = 4S$ | $\dfrac{3G}{4S}$ |

Paydaları eşitle: $\dfrac{8G}{4S}$, $\dfrac{2G}{4S}$, $\dfrac{3G}{4S}$. Sıralama $P_I > P_{III} > P_{II}$. Basınç kuvvetleri ise $2G$, $G$, $3G$ olduğundan en büyük basınç kuvveti III'tedir: **en büyük kuvvet, en büyük basınç demek değildir.**

**Katılar kuvveti kendi doğrultusunda iletir.** Zemindeki K kutusunun üstüne L kutusunu hangi yüzü üzerinde koyarsan koy, L'nin ağırlığı K üzerinden zemine aynen aktarılır. Zemine değen yüzey hâlâ K'nin tabanıdır.

![Yatay zeminde üç özdeş K kutusu. Birincinin üstünde L kutusu yatık, ikincinin üstünde L dik, üçüncünün üstünde L yan yüzeyi üzerinde duruyor. Altlarında I, II, III yazıyor.](gorsel/tyt-fizik/08-01-iletim.svg "Üç durumda da zemine etki eden kuvvet G_K + G_L, zemine değen alan K'nin tabanıdır; zemindeki basınç her durumda aynıdır. Değişen, yalnızca L'nin K'ye yaptığı basınçtır.")

> **Tuzak:** Üstteki L kutusu dik konunca "zemine yapılan basınç artar" demek. Zemin yalnızca K'nin tabanına bakar; artan, L'nin **K'nin üst yüzüne** yaptığı basınçtır.

## 4. Düzgün prizmalarda basınç: yükseklik belirler

Kenarları zemine dik, türdeş (her yeri aynı maddeden) bir prizma ya da silindir düşün. Taban alanı $S$, yüksekliği $h$, maddesinin özkütlesi $d$ olsun. Ağırlığı $G = m \cdot g = d \cdot S \cdot h \cdot g$ olur. Bunu taban alanına böl:

$$P = \frac{G}{S} = d \cdot g \cdot h$$

Burada $d$ özkütle (kg/m³), $g$ yer çekimi ivmesi (m/s²), $h$ yüksekliktir (m). Taban alanı sadeleşip gitti: **aynı maddeden yapılmış düzgün prizmalarda basınç yalnızca yüksekliğe bağlıdır.**

![Aynı maddeden üç prizma önden görünüyor. K dar ve h yüksekliğinde, altında P yazıyor. L dar ve 2h yüksekliğinde, altında 2P. M çok geniş ve 2h yüksekliğinde, altında 2P.](gorsel/tyt-fizik/08-01-prizmalar.svg "L ile M'nin genişlikleri çok farklı ama yükseklikleri aynı; basınçları da aynıdır. K'nin yüksekliği yarısı kadar, basıncı da yarısıdır.")

**Örnek 4.** Özkütlesi $2500 \text{ kg/m}^3$ olan 40 cm yüksekliğinde türdeş bir beton blok yatay zeminde duruyor. Zemine yaptığı basınç kaç Pa'dır? ($g = 10 \text{ m/s}^2$) Blok düşey bir düzlemle iki parçaya kesilirse parçaların basıncı ne olur?

**Çözüm.**

1. $P = d \cdot g \cdot h = 2500 \cdot 10 \cdot 0{,}4 = 10\,000$ Pa.
2. Düşey kesimde parçaların yüksekliği değişmez; ağırlık ve alan aynı oranda küçülür. Her parçanın basıncı yine **10 000 Pa** olur.
3. Blok yatay bir düzlemle ortadan kesilip üst yarısı kaldırılsaydı yükseklik yarıya iner, basınç **5000 Pa** olurdu.

> **Tuzak:** Düşey kesilen bloğun her parçası için "ağırlık yarıya indi, basınç da yarıya iner" demek. Alan da yarıya indiği için basınç **değişmez**. $P = d \cdot g \cdot h$ yalnızca kenarları dik, türdeş cisimler için geçerlidir; koni, piramit gibi cisimlerde kullanma.

## ÖSYM tuzakları

> **Basınç ile basınç kuvvetini karıştırmak.** Yatay zemindeki katı için basınç kuvveti ağırlıktır ve taban alanına bağlı değildir. Taban alanı değişince yalnızca basınç değişir.

> **Büyük ağırlık, büyük basınç sanmak.** Ağırlık ve alan birlikte değişiyorsa her düzenek için $\dfrac{G_{toplam}}{S_{zemin}}$ oranını yazmadan sıralama yapma.

> **Birim dönüşümünü atlamak.** Pascal için alan m² olmalı: $1 \text{ cm}^2 = 10^{-4} \text{ m}^2$. 200 cm² alanı 0,2 m² ya da 0,002 m² yazmak en sık hatadır.

> **Üstteki cismin konumunun zemini etkilediğini sanmak.** Zemine yapılan basınç, zemine değen yüzeye ve toplam ağırlığa bağlıdır; üstteki cismin nasıl durduğuna bağlı değildir.

> **Düşey kesimde basıncın değiştiğini sanmak.** Türdeş, dik kenarlı cisimde basınç $d \cdot g \cdot h$'dir; yükseklik değişmedikçe basınç değişmez.

> **Kütleyi kuvvet yerine koymak.** 60 kg'lık bir öğrenci için $F = 60$ değil, $F = m \cdot g = 600$ N alınır.

## Kendini dene

### Soru 1
Bir çivi, baş parmak ile işaret parmağı arasında sıkıştırılarak dengede tutuluyor. Çivinin sivri ucu işaret parmağına, geniş başı baş parmağa değiyor.

Buna göre parmaklara etki eden basınç kuvvetleri ve basınçlar için ne söylenebilir?

A) Basınç kuvvetleri eşit; basınçlar da eşittir.
B) Basınç kuvvetleri eşit; işaret parmağındaki basınç daha büyüktür.
C) İşaret parmağındaki basınç kuvveti büyük; basınçlar eşittir.
D) İşaret parmağındaki basınç kuvveti de basınç da daha büyüktür.
E) Basınç kuvvetleri eşit; baş parmaktaki basınç daha büyüktür.

**Cevap:** B
**Çözüm:** Çivi dengede olduğuna göre iki parmağın çiviye, dolayısıyla çivinin iki parmağa uyguladığı kuvvetler eşit büyüklüktedir. Sivri ucun alanı çok küçüktür; $P = \frac{F}{S}$ olduğundan işaret parmağındaki basınç daha büyüktür. A, alan farkını görmez. C ve D, kuvvetin de sivri uçta büyüdüğünü sanır. E, basıncın alanla doğru orantılı olduğunu sanmaktır.

### Soru 2
Ağırlığı $15\text{ N}$ olan bir kitap, $0{,}05\text{ m}^2$ alanlı kapağı düşey bir duvara değecek biçimde, duvara dik yatay $40\text{ N}$'lik bir kuvvetle bastırılarak hareketsiz tutuluyor.

Kitabın düşey duvara uyguladığı basınç kaç Pa'dır?

A) 2
B) 300
C) 500
D) 800
E) 1100

**Cevap:** D
**Çözüm:** Basıncı yalnızca yüzeye **dik** etki eden kuvvet oluşturur. Kitabın $15\text{ N}$'lik ağırlığı düşey duvara paralel olduğundan duvara basınç oluşturmaz; duvara dik kuvvet yalnızca $40\text{ N}$'dir. $P = \frac{40}{0{,}05} = 800\text{ Pa}$ bulunur. $1100$ ve $500$ ağırlığı yatay kuvvete eklemek ya da çıkarmak, $300$ yalnızca ağırlığı kullanmak, $2$ ise kuvveti alana bölmek yerine çarpmaktır.

### Soru 3
Yatay zeminde en büyük yüzeyi üzerinde duran bir tuğla, en küçük yüzeyi üzerine dik konuyor.

Bu değişiklikle ilgili,

I. Tuğlanın zemine uyguladığı basınç kuvveti değişmez.
II. Tuğlanın zemine uyguladığı basınç artar.
III. Tuğlanın ağırlığı artar.

yargılarından hangileri doğrudur?

A) Yalnız I
B) Yalnız II
C) I ve II
D) I ve III
E) II ve III

**Cevap:** C
**Çözüm:** Yatay zeminde basınç kuvveti ağırlığa eşittir ve ağırlık, cisim nasıl konursa konsun değişmez (I doğru, III yanlış). Alan küçüldüğü için $P = \frac{G}{S}$ büyür (II doğru). A ve B doğru yargılardan birini atlar. III'ü içeren seçenekler, dik konan tuğlanın "daha ağır bastığını" ağırlığın arttığı biçiminde yorumlar.

## Özet kartı

- **Basınç** birim alana düşen dik kuvvettir: $P = \frac{F}{S}$, birimi pascal ($1 \text{ Pa} = 1 \text{ N/m}^2$). **Basınç kuvveti** yüzeyin tamamına etki eden dik kuvvettir (N).
- Basınç kuvvetle doğru, yüzey alanıyla **ters** orantılıdır.
- Yatay zemindeki katının basınç kuvveti **ağırlığına eşittir**; cismi başka yüzeyine çevirmek basınç kuvvetini değiştirmez, basıncı değiştirir.
- Ağırlık ve alan birlikte değişiyorsa her düzenekte $\frac{G_{toplam}}{S_{zemin}}$ oranını karşılaştır.
- Katılar kuvveti kendi doğrultusunda iletir: üstteki cismin konumu zemindeki basıncı değiştirmez.
- Türdeş, dik kenarlı cisimlerde $P = d \cdot g \cdot h$: basınç yalnızca yüksekliğe bağlıdır; düşey kesim basıncı değiştirmez.

## Sonraki adım

Alıştırmaya geç (aşağıdaki düğme). 12 soruda birim dönüşümlü basınç hesabını, tuğla düzeneklerinde basınç sıralamasını, günlük hayattaki basınç örneklerini ve prizmalarda yüksekliğin rolünü çalışacaksın. Bir sonraki derste **durgun sıvılarda basıncı** göreceksin: sıvılarda da $d \cdot g \cdot h$ ifadesi karşına çıkacak, ama bu kez kabın biçimi ne olursa olsun.
