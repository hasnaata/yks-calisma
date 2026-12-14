---
baslik: Genleşme
ders: tyt-fizik
sure: 20 dk
kaynak: "MEBİ Konu Özeti c210ef1a97"
guncelleme: 2026-12-14
---
# Genleşme

<div class="giris" dir="rtl" lang="ar">

**الدرس ده عن إيه؟** ليه قضبان القطر بيسيبوا بينها مسافة صغيرة، وليه غطا البرطمان المعدن بيتفتح بسهولة لما تحطه تحت مية سخنة؟

- هتعرف يعني إيه التمدد (genleşme) والانكماش (büzülme)، وليه بيحصلوا.
- هتتعلم التمدد بيعتمد على إيه: نوع المادة ومعامل التمدد (genleşme katsayısı)، الطول أو الحجم الأولاني، وفرق درجة الحرارة.
- هتعرف التمدد الطولي والسطحي والحجمي (boyca, yüzeyce, hacimce genleşme)، والشريط المزدوج (bimetal)، وليه المية بتتصرف بشكل مختلف بين صفر و٤ درجات.

**ليه مهم؟** أسئلة التمدد في TYT أغلبها فهم وقراءة رسم، مش حسابات طويلة.

الدرس ٢٠ دقيقة، وهتلاقي الحاجات دي حواليك في كل حتة.

</div>

**Bu dersin sonunda:** bir cismin ısıtılınca ne kadar genleşeceğinin neye bağlı olduğunu söyleyebilecek, $\Delta L = L_0 \cdot \lambda \cdot \Delta T$ ile uzamayı hesaplayabilecek, bimetal şeridin hangi yöne büküleceğini ve suyun 0–4 °C arasındaki farklı davranışını açıklayabileceksin.

> **TYT'de yeri:** Üç kalıp gelir: (1) uzama–sıcaklık grafiğinden genleşme katsayılarını karşılaştırma, (2) perçinli iki metalin (bimetal) bükülme yönü ya da delikli levha, içi boş küre gibi "ne olur?" soruları, (3) ray, köprü, kavanoz kapağı, göl gibi günlük durumlar üzerine I-II-III yargıları.

## Önce hatırla

<details><summary>Geçen dersten: Ocaktaki tencerede alttaki su ısınınca neden yukarı çıkar? Bu ısı yayılma yolunun adı nedir?</summary>
Isınan suyun <b>özkütlesi azalır</b>, bu yüzden yükselir; soğuk ve özkütlesi büyük su aşağı iner. Bu yolun adı <b>konveksiyondur</b>. Isınan suyun özkütlesinin neden azaldığını bugün öğreneceksin: su ısınınca genleşir, kütlesi aynı kalırken hacmi büyür.
</details>

<details><summary>Geçen dersten: Metal bir çubuğun bir ucu ısıtılınca öbür ucu neden hemen ısınmaz?</summary>
Isı <b>iletim</b> yoluyla tanecikten taneciğe aktarılır: ısıtılan uçtaki tanecikler daha hızlı titreşir ve komşularına çarparak enerji verir. Bu aktarım zaman alır. Bugün aynı titreşimin tanecikleri birbirinden uzaklaştırdığını, yani çubuğu <b>uzattığını</b> göreceksin.
</details>

## 1. Neden genleşir?

Laboratuvarda bir metal küre, oda sıcaklığında bir halkanın içinden tam sığarak geçer. Küreyi alevde ısıtırsın: artık halkadan geçemez. Biraz soğumasını beklersin: yine geçer.

![Üç panel, üstten görünüş. Gri halka içinde mavi küre: oda sıcaklığında küre halkadan küçük, ısıtılınca kırmızı küre halkadan büyük, soğuyunca yine küçük.](gorsel/tyt-fizik/05-06-kure-halka.svg "Kürenin kütlesi hiç değişmedi; yalnızca ısınınca hacmi büyüdü. Fark görünsün diye büyüme abartılmıştır.")

Isınan maddenin tanecikleri daha fazla kinetik enerji kazanır, daha hızlı titreşir ve **birbirinden ortalama olarak uzaklaşır**. Tanecik sayısı ya da tanecikler büyümez; aralarındaki boşluk artar. Bu yüzden madde büyür: buna **genleşme** denir. Soğuyan maddede tanecikler birbirine yaklaşır, madde küçülür: buna **büzülme** denir.

- Genleşme katı, sıvı ve gazların hepsinde olur.
- Genleşen cismin **kütlesi değişmez**, hacmi artar; bu yüzden **özkütlesi azalır** ($d = \frac{m}{V}$). Sıcak hava balonu bu yüzden yükselir: içindeki ısınmış hava dışarıdaki havadan daha az yoğundur.
- Tanecikler arasındaki çekim ne kadar zayıfsa madde o kadar kolay genleşir. Bu yüzden aynı koşulda **gazlar sıvılardan, sıvılar katılardan daha çok** genleşir.

## 2. Genleşme neye bağlıdır?

Aynı boyda bir demir ve bir alüminyum çubuğu aynı miktarda ısıtırsan alüminyum daha çok uzar. 1 m ve 3 m'lik iki demir çubuğu aynı miktarda ısıtırsan 3 m'lik olan üç kat uzar. Bir çubuğu 10 °C yerine 20 °C ısıtırsan iki kat uzar.

Maddenin genleşmeye ne kadar yatkın olduğunu **genleşme katsayısı** gösterir. Boyca genleşme katsayısı ($\lambda$), 1 m'lik bir çubuğun sıcaklığı 1 °C değişince boyunun kaç metre değiştiğidir. Birimi 1/°C ya da 1/K'dir ve **maddeye özgüdür**.

| Madde | Boyca genleşme katsayısı $\lambda$ (1/°C) |
|---|---|
| Kauçuk | $80 \cdot 10^{-6}$ |
| Alüminyum | $24 \cdot 10^{-6}$ |
| Demir | $12 \cdot 10^{-6}$ |
| Tuğla | $10 \cdot 10^{-6}$ |
| Isıya dayanıklı (borosilikat) cam | $3 \cdot 10^{-6}$ |

| Genleşme miktarı neye bağlıdır? | Neye bağlı değildir? |
|---|---|
| Maddenin cinsine (genleşme katsayısına) | Isıtmanın ne kadar sürdüğüne, hangi ısıtıcıyla yapıldığına (yalnızca $\Delta T$ önemli) |
| İlk boya, ilk alana ya da ilk hacme | Isıtılmaya hangi sıcaklıktan başlandığına ($\Delta T$ aynıysa) |
| Sıcaklık değişimine ($\Delta T$) | İnce bir telin boyca uzamasında telin kalınlığına |

Genleşme katsayısı ile genleşme miktarı sık karıştırılır:

| | Genleşme katsayısı ($\lambda$) | Genleşme miktarı ($\Delta L$) |
|---|---|---|
| Ne anlatır? | Maddenin genleşmeye yatkınlığı | Cismin gerçekten ne kadar uzadığı |
| Neye bağlı? | Yalnızca maddenin cinsine | Cinse, ilk boya ve $\Delta T$'ye |
| Ayırt edici mi? | Katı ve sıvılar için evet | Hayır |

> **Tuzak:** "Daha çok uzayan çubuğun genleşme katsayısı daha büyüktür" yargısı, ilk boylar ve sıcaklık değişimleri eşit değilse yanlıştır. Uzun bir demir çubuk, kısa bir alüminyum çubuktan daha çok uzayabilir.

## 3. Katılarda boyca genleşme

**Örnek 1.** Demirden yapılmış 50 m'lik bir ray 0 °C'den 40 °C'ye ısınıyor. Ray kaç cm uzar? ($\lambda_{demir} = 1{,}2 \cdot 10^{-5}$ 1/°C)

**Çözüm.**

1. $\Delta T = 40 - 0 = 40$ °C.
2. $\Delta L = L_0 \cdot \lambda \cdot \Delta T = 50 \cdot 1{,}2 \cdot 10^{-5} \cdot 40 = 0{,}024$ m.
3. $0{,}024$ m $= 2{,}4$ cm. Raylar arasına bu yüzden boşluk bırakılır; boşluk olmasaydı raylar yazın birbirini iter ve eğrilirdi.

**Kural.** Kalınlığı boyuna göre çok küçük olan tel ve çubuklarda yalnızca boydaki değişime bakılır:

$$\Delta L = L_0 \cdot \lambda \cdot \Delta T$$

- $\Delta L$: boydaki değişim (m), $L_0$: ilk boy (m), $\lambda$: boyca genleşme katsayısı (1/°C), $\Delta T$: sıcaklık değişimi (°C ya da K; ikisinde de değişim aynıdır)
- Son boy: $L = L_0 + \Delta L$. Soğutmada $\Delta T$ eksidir, çubuk kısalır.

![Uzama–sıcaklık değişimi grafiği. Üç doğru: Z en dik (3 m, λ küçük), X ortada (1 m, λ büyük), Y en yatık (1 m, λ küçük). ΔT = 100 °C'de uzamalar 3,6 mm, 2,4 mm ve 1,2 mm.](gorsel/tyt-fizik/05-06-boy-grafigi.svg "En dik doğru Z'nin, ama λ en büyük olan X. Eğim ilk boy ile λ'nın çarpımıdır; boylar eşitse eğimi büyük olanın λ'sı büyüktür.")

Grafikte doğrunun eğimi $\frac{\Delta L}{\Delta T} = L_0 \cdot \lambda$'dır. X ile Y'nin ilk boyları eşit (1 m) olduğu için eğimleri doğrudan $\lambda$'yı karşılaştırır: $\lambda_X > \lambda_Y$. Z ile Y aynı maddedendir; Z üç kat uzun olduğu için üç kat uzar.

> **Tuzak:** Grafikte en dik doğruya bakıp "genleşme katsayısı en büyük olan budur" demek. Önce ilk boyları kontrol et: $\lambda = \dfrac{\Delta L}{L_0 \cdot \Delta T}$.

## 4. Perçinli metaller: bimetal

Eşit boydaki K ve L şeritleri birbirine perçinlenir ve ısıtılır. $\lambda_K > \lambda_L$ olduğu için K daha çok uzamak ister, ama L'ye bağlıdır. Tek çıkış yolu bükülmektir: **uzun kalan K yayın dış tarafına** geçer.

![Üç durum. İlk sıcaklıkta düz şerit, üstte kırmızı K, altta mavi L. Isıtılınca şerit K dışta kalacak şekilde yay olur. Soğutulunca ters yöne bükülür, K içte kalır.](gorsel/tyt-fizik/05-06-bimetal.svg "Isıtınca katsayısı büyük olan metal dışta, soğutunca içte kalır. Şerit ilk sıcaklığına dönünce yeniden düzleşir.")

**Kural.**

- Isıtınca genleşme katsayısı **büyük** olan metal bükülmenin **dış** tarafında kalır.
- Soğutunca o metal daha çok kısalır, bükülmenin **iç** tarafına geçer; şerit ters yöne bükülür.
- Katsayılar eşitse şerit bükülmez, yalnızca uzar ya da kısalır.

Ütü, su ısıtıcısı ve kombi termostatlarında böyle bir şerit vardır: ısınınca bükülür, devredeki teması açar ve akımı keser; soğuyunca düzleşir, devre yeniden kapanır.

> **Tuzak:** "Dışta kalan metal daha çok genleşmiştir" yalnızca **ısıtmada** doğrudur. Soğutmada dışta kalan, katsayısı **küçük** olan metaldir.

## 5. Yüzeyce ve hacimce genleşme

Isıtılan ince bir levhada uzunluk ve genişlik aynı oranda büyür; levhanın biçimi korunur, yalnızca büyür. Levhada delik varsa **delik de büyür**: delik, o bölgeye aynı metalden bir parça yerleştirilmiş gibi genleşir.

![Ortasında dairesel delik olan kare levha. Gri kesikli çizgi ilk hâl, kırmızı çizgi ısıtılmış hâl. Hem kenarlar hem deliğin yarıçapı büyümüş.](gorsel/tyt-fizik/05-06-delikli-levha.svg "Isıtınca levhanın kenarları da deliğin yarıçapı r de büyür. Fark görünsün diye büyüme abartılmıştır.")

- Levhanın bütün uzunlukları (kenarlar, delik çapı, iki nokta arası uzaklık) aynı oranda değişir. Levhadan kesilip çıkarılmış bir dilimin **açısı değişmez**, yarıçapı ve alanı büyür.
- Katı levhada yüzey alanındaki değişim: $\Delta S = S_0 \cdot 2\lambda \cdot \Delta T$.
- Büyük cisimlerde üç boyut birden büyür: $\Delta V = V_0 \cdot \alpha \cdot \Delta T$. Katılar için hacimce genleşme katsayısı $\alpha \approx 3\lambda$'dır.

**Örnek 2.** Hacmi 1000 cm³ olan demir bir blok 50 °C ısıtılıyor. Hacmi kaç cm³ artar? ($\lambda_{demir} = 1{,}2 \cdot 10^{-5}$ 1/°C)

**Çözüm.** $\alpha = 3\lambda = 3{,}6 \cdot 10^{-5}$ 1/°C. $\Delta V = 1000 \cdot 3{,}6 \cdot 10^{-5} \cdot 50 = 1{,}8$ cm³.

Aynı maddeden yapılmış iki küre eşit miktarda ısıtılırsa **büyük** kürenin hacmi daha çok artar. Dış yarıçapları eşit, biri **içi boş**, biri **dolu** iki küre ise aynı miktarda genleşir: içteki boşluk da madde varmış gibi büyür.

> **Tuzak:** "Delik ısıtılınca küçülür, çünkü metal deliğe doğru genişler" demek. Yanlış: bütün uzunluklar büyür, delik de büyür. Kavanozun metal kapağını sıcak suya tutmak bu yüzden işe yarar: metal kapağın açıklığı camdan daha çok genişler.

## 6. Sıvılarda ve gazlarda genleşme

Ağzı tıpayla kapatılmış bir cam balonu sıvıyla doldurur, tıpadan ince (kılcal) bir cam boru geçirirsin. Balonu ısıtınca sıvı genleşir ve boruda yükselir. Sıvı termometreler bu ilkeyle çalışır.

- Sıvıların belli bir şekli olmadığı için yalnızca **hacimce** genleşmeleri incelenir. Her sıvının kendine özgü bir genleşme katsayısı vardır; katı ve sıvılarda bu katsayı **ayırt edicidir**.
- Isıtılan kap da genleşir. Borudaki yükseliş, sıvının gerçek genleşmesinden **kabın genleşmesi kadar azdır**. Sıvının katsayısı kabınkinden küçük olsaydı seviye düşerdi.
- Gazlar en çok genleşen maddelerdir. Sabit basınçta bütün gazların genleşme katsayıları hemen hemen eşittir; bu yüzden gazlar için genleşme katsayısı **ayırt edici değildir**.

## 7. Suyun farklı davranışı

Sıcak bir bardak suyu soğuttukça hacmi küçülür. Ama 4 °C'nin altına inince su **genleşmeye başlar**: 4 °C'den 0 °C'ye soğurken hacmi artar, özkütlesi azalır. Donarken de hacmi yaklaşık onda bir artar; kışın su boruları bu yüzden çatlar.

![İki grafik. Solda 1 g suyun hacmi sıcaklıkla önce azalıyor, +4 °C'de en küçük oluyor, sonra artıyor. Sağda özkütle +4 °C'de en büyük, iki yanda daha küçük.](gorsel/tyt-fizik/05-06-su-grafikleri.svg "Su +4 °C'de en küçük hacme ve en büyük özkütleye sahiptir. 0–4 °C arasında soğuyan su büzülmez, genleşir.")

| Sıcaklık aralığı | Soğutulunca hacim | Soğutulunca özkütle |
|---|---|---|
| +4 °C'nin üstünde | azalır | artar |
| +4 °C'den 0 °C'ye | **artar** | **azalır** |

Kışın bir gölün yüzeyindeki su soğuyup 4 °C'ye inince özkütlesi büyüdüğü için dibe çöker. 4 °C'nin altına inen su ise daha hafif olduğu için yüzeyde kalır ve orada donar. Buz su üstünde yüzer, alttaki suyu yalıtır. Göl **yüzeyden** donar, dipteki su 4 °C civarında kalır ve canlılar yaşamaya devam eder.

> **Tuzak:** "Bütün sıvılar soğuyunca büzülür" demek. Su 0–4 °C arasında bu kurala uymaz. Bir soruda su 4 °C'nin iki yanında soğutuluyorsa hacmin önce azalıp sonra arttığını unutma.

## ÖSYM tuzakları

> **Grafikte eğimi genleşme katsayısı sanmak.** $\Delta L$–$\Delta T$ grafiğinde eğim $L_0 \cdot \lambda$'dır. İlk boylar farklıysa en dik doğru en büyük $\lambda$'yı göstermez.

> **Genleşmede kütlenin değiştiğini sanmak.** Isınan cismin kütlesi aynı kalır, hacmi artar, özkütlesi azalır.

> **Deliğin küçüleceğini sanmak.** Isıtılan levhadaki delik, içi boş kürenin boşluğu, halkanın iç çapı: hepsi büyür. Kesilmiş dilimin açısı ise değişmez.

> **Bimetalde soğutmayı ısıtma gibi düşünmek.** Isıtınca katsayısı büyük olan dışta, soğutunca içte kalır.

> **Kabın genleşmesini unutmak.** Kılcal borudaki yükseliş, sıvının gerçek genleşmesinden azdır; kap da büyür.

> **Suyu sıradan sıvı sanmak.** 0–4 °C arasında soğuyan su genleşir; en büyük özkütle +4 °C'dedir.

## Kendini dene

### Soru 1
İlk yüzey alanı $500 \text{ cm}^2$ olan ince bir metal levhanın sıcaklığı $50 \text{ °C}$ artırılıyor. Metalin boyca genleşme katsayısı $\lambda = 2 \cdot 10^{-5} \text{ 1/°C}$ olduğuna göre levhanın yüzey alanı kaç $\text{cm}^2$ artar?

A) 0,1
B) 0,5
C) 1
D) 1,5
E) 10

**Cevap:** C
**Çözüm:** Yüzeyce genleşmede katsayı $2\lambda$ alınır: $\Delta S = S_0 \cdot 2\lambda \cdot \Delta T = 500 \cdot 2 \cdot 2 \cdot 10^{-5} \cdot 50 = 1 \text{ cm}^2$. $0{,}5$, yüzeyce genleşme için $2\lambda$ yerine boyca katsayı $\lambda$'yı kullanmak; $1{,}5$, hacimce genleşmedeki $3\lambda$'yı kullanmak; $0{,}1$ ve $10$ ise üs hesabında bir basamak kaymaktır.

### Soru 2
Katı, sıvı ve gaz maddelerin genleşmesiyle ilgili,

I. Aynı koşullarda sıcaklıkları eşit miktarda artırıldığında gazlar sıvılardan, sıvılar da katılardan daha çok genleşir.
II. Genleşme katsayısı katı ve sıvılar için ayırt edici bir özellikken sabit basınçtaki gazlar için ayırt edici değildir.
III. Sıcak hava balonunun içindeki hava ısıtıldığında genleşir; özkütlesi dışarıdaki havanınkinden küçük olduğu için balon yükselir.

yargılarından hangileri doğrudur?

A) Yalnız I
B) Yalnız II
C) I ve III
D) II ve III
E) I, II ve III

**Cevap:** E
**Çözüm:** Tanecikler arası çekim zayıfladıkça madde daha kolay genleşir; bu nedenle gaz > sıvı > katı sırası geçerlidir (I doğru). Sabit basınçta bütün gazların genleşme katsayıları neredeyse aynı olduğu için bu katsayı gazlarda ayırt edici değildir (II doğru). Balonun içindeki hava ısınınca genleşir ve özkütlesi dış havanınkinden küçük olur; balon bu yüzden yükselir (III doğru). C'yi seçen, gazlarda da genleşme katsayısının ayırt edici olduğunu sanmıştır.

### Soru 3
Kışın hava sıcaklığı uzun süre 0 °C'nin altında kalan bir bölgedeki gölle ilgili,

I. Yüzeyde soğuyup 4 °C'ye inen su, özkütlesi arttığı için dibe çöker.
II. Göl dipten yüzeye doğru donar.
III. Yüzey donduğunda dipteki suyun sıcaklığı 4 °C civarındadır.

yargılarından hangileri doğrudur?

A) Yalnız I
B) Yalnız II
C) I ve II
D) I ve III
E) II ve III

**Cevap:** D
**Çözüm:** Su +4 °C'de en büyük özkütleye sahiptir. Bu sıcaklığa inen yüzey suyu dibe çöker (I doğru); 4 °C'nin altına inen su daha az yoğun olduğu için yüzeyde kalır ve göl **yüzeyden** donar (II yanlış). Buz altındaki suyu yalıtır, dipte 4 °C civarında su kalır (III doğru). II'yi içeren seçenekler, suyun da öteki sıvılar gibi soğudukça hep yoğunlaştığını sanmaktan gelir.

## Özet kartı

- Isınan maddenin tanecikleri birbirinden uzaklaşır, madde genleşir; kütle değişmez, özkütle azalır. Soğuyunca büzülür.
- Genleşme miktarı maddenin cinsine ($\lambda$), ilk boyuta ve $\Delta T$'ye bağlıdır: $\Delta L = L_0 \cdot \lambda \cdot \Delta T$. Gazlar > sıvılar > katılar.
- $\Delta L$–$\Delta T$ grafiğinde eğim $L_0 \cdot \lambda$'dır; $\lambda$'yı karşılaştırmak için ilk boylara bak.
- Bimetal: ısıtınca katsayısı büyük olan dışta, soğutunca içte kalır.
- Isıtılan levhadaki delik ve içi boş kürenin boşluğu da büyür; dilim açısı değişmez. Kılcal borudaki yükseliş kabın genleşmesi kadar azdır.
- Su 0–4 °C arasında soğurken genleşir; en büyük özkütle +4 °C'dedir, göller yüzeyden donar.

## Sonraki adım

Alıştırmaya geç (aşağıdaki düğme). Isı ve sıcaklık ünitesi bu dersle bitiyor. Sonraki ünite: **Elektrostatik**, ilk ders **Elektrik Yüklerinin Özellikleri ve Elektrikle Yüklenme Çeşitleri**. Orada tanecikler arasındaki etkileşimin bir başka yüzüyle, elektrik yükleriyle tanışacaksın.
