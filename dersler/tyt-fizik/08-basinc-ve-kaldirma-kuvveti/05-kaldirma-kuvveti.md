---
baslik: Kaldırma Kuvveti
ders: tyt-fizik
sure: 25 dk
kaynak: "MEBİ Konu Özeti f8a3d12691"
guncelleme: 2026-12-01
---
# Kaldırma Kuvveti

<div class="giris" dir="rtl" lang="ar">

**الدرس ده عن إيه؟** عن قوة الطفو (kaldırma kuvveti)، القوة اللي السايل بيزق بيها أي حاجة جواه لفوق، وعن مبدأ أرشميدس (Arşimet prensibi).

- هتفهم القوة دي جاية منين، وبتعتمد على إيه ومش بتعتمد على إيه.
- هتعرف إمتى الجسم يطفو (yüzme)، وإمتى يفضل معلّق (askıda kalma)، وإمتى يغرق (batma)، بمقارنة الكثافة (özkütle).
- هتحسب قوة الطفو من الميزان الزنبركي (dinamometre) ومن الميّه اللي بتفيض من الكوباية.

**ليه مهم؟** في TYT بييجي أسئلة عن أجسام في سايل: مين قوة الطفو عليه أكبر، أو مركب داخل من النيل للبحر.

الدرس ٢٥ دقيقة، وهتلاقي إن السفينة الحديد والبالونة الطايرة ماشيين بنفس الفكرة.

</div>

**Bu dersin sonunda:** Bir sıvıdaki cisme etki eden kaldırma kuvvetini hesaplayabilecek, cismin yüzeceğini, askıda kalacağını ya da batacağını özkütleleri karşılaştırarak söyleyebileceksin.

> **TYT'de yeri:** Üç kalıp gelir: (1) aynı sıvıdaki hacimleri ya da kütleleri eşit cisimlerin kaldırma kuvvetlerini sıralama, (2) dinamometre ve taşırma kabıyla kaldırma kuvveti, hacim ya da özkütle bulma, (3) bir gemi ya da cismin başka bir sıvıya geçince "kaldırma kuvveti ve batan hacim nasıl değişir?" diye soran I-II-III yargıları.

## Önce hatırla

<details><summary>Geçen dersten: Fırtınalı bir havada bir evin çatısı neden yerinden kalkabilir?</summary>
Çatının üstünden geçen hava hızlanır. Bernoulli ilkesine göre akışkanın hızının arttığı yerde basıncı azalır. Çatı altındaki durgun havanın basıncı daha büyük kalır ve bu basınç farkı çatıyı yukarı iter. Bugün de bir basınç farkının cismi yukarı ittiğini göreceksin; ama bu kez fark, sıvının derinliğinden gelecek.
</details>

<details><summary>Geçen dersten: Su, daralan bir borunun dar kısmından geçerken hızı ve boru çeperine yaptığı basınç nasıl değişir?</summary>
Dar kısımda suyun hızı <b>artar</b>, çepere yaptığı basınç <b>azalır</b>. Bu, akan akışkanlara özgüdür. Bugünkü dersteki sıvılar ise durgundur: durgun sıvıda basınç yalnızca derinlikle artar ($P = h \cdot d \cdot g$).
</details>

## 1. Kaldırma kuvveti nereden gelir?

Havuzda bir arkadaşını kucaklayıp kaldırmak karada kaldırmaktan çok kolaydır. Suya bastırdığın bir topu bıraktığında top fırlayıp yüzeye çıkar. Su, içindeki her cisme yukarı yönlü bir kuvvet uygular. Bu kuvvete **kaldırma kuvveti** denir ve $F_K$ ile gösterilir.

**Neden yukarı doğru?** Durgun sıvının basıncı derinlikle artar. Sıvıdaki bir cismin alt yüzü üst yüzünden daha derindedir; alttan gelen basınç kuvveti üstten gelenden büyüktür. Yan yüzlere gelen kuvvetler eşit ve zıt yönlüdür, birbirini götürür. Geriye yukarı yönlü bir fark kalır: işte kaldırma kuvveti budur.

**Örnek 1.** Kenarı 10 cm olan bir küp, üst yüzü 20 cm derinlikte olacak biçimde suda tutuluyor. Üst ve alt yüzlere suyun uyguladığı kuvvetleri ve kaldırma kuvvetini bul. ($d_{su} = 1000 \text{ kg/m}^3$, $g = 10 \text{ m/s}^2$)

**Çözüm.**

1. Bir yüzün alanı: $S = 0{,}1 \cdot 0{,}1 = 0{,}01 \text{ m}^2$.
2. Üst yüz (20 cm derinlik): $F_{üst} = h \cdot d \cdot g \cdot S = 0{,}2 \cdot 1000 \cdot 10 \cdot 0{,}01 = 20$ N, aşağı yönlü.
3. Alt yüz (30 cm derinlik): $F_{alt} = 0{,}3 \cdot 1000 \cdot 10 \cdot 0{,}01 = 30$ N, yukarı yönlü.
4. Yan yüzlerdeki kuvvetler birbirini götürür. Kaldırma kuvveti: $F_K = 30 - 20 = 10$ N, yukarı yönlü.

![Su dolu bir kap. Ortasında gri bir küp. Su yüzeyinden küpün üst yüzüne 20 cm, alt yüzüne 30 cm. Üst yüze aşağı yönlü kırmızı 20 N oku, alt yüze yukarı yönlü daha uzun yeşil 30 N oku, yan yüzlere eşit ve zıt yönlü gri oklar etki ediyor.](gorsel/tyt-fizik/08-05-basinc-farki.svg "Alt yüz daha derinde olduğu için alttan gelen ok daha uzundur. Yan oklar birbirini götürür; 30 − 20 = 10 N yukarı yönlü fark kalır.")

Küpü 50 cm daha derine indirsen iki yüze gelen kuvvetin ikisi de aynı miktarda artar; **fark yine 10 N** kalır. Bu yüzden tamamen batmış bir cismin kaldırma kuvveti derinliğe bağlı değildir. Aynı fark, kısa yoldan şöyle yazılır:

$$F_K = V_{batan} \cdot d_{sıvı} \cdot g$$

- $V_{batan}$: cismin sıvının içinde kalan hacmi (m³)
- $d_{sıvı}$: sıvının özkütlesi (kg/m³)
- $g$: yer çekimi ivmesi (m/s²); $F_K$ newton (N) çıkar.

Örnek 1'de: $V = 0{,}001 \text{ m}^3$, $F_K = 0{,}001 \cdot 1000 \cdot 10 = 10$ N. Aynı sonuç.

**Örnek 2.** Hacmi 400 cm³ olan bir taş suya tamamen batırılıyor. Kaldırma kuvveti kaç N'dir? Taş zeytinyağına ($d = 800 \text{ kg/m}^3$) batırılsaydı ne olurdu?

**Çözüm.**

1. Birimi çevir: $400 \text{ cm}^3 = 4 \cdot 10^{-4} \text{ m}^3$.
2. Suda: $F_K = 4 \cdot 10^{-4} \cdot 1000 \cdot 10 = 4$ N.
3. Zeytinyağında: $F_K = 4 \cdot 10^{-4} \cdot 800 \cdot 10 = 3{,}2$ N. Sıvının özkütlesi küçüldü, kaldırma kuvveti de küçüldü.
4. Taşın yalnızca yarısı suya batsaydı $V_{batan} = 200 \text{ cm}^3$ olurdu ve $F_K = 2$ N çıkardı.

| Kaldırma kuvveti neye bağlıdır? | Neye bağlı değildir? |
|---|---|
| Cismin sıvıya **batan** hacmine | Cismin kütlesine, ağırlığına, özkütlesine (batan hacim aynıysa) |
| Sıvının özkütlesine (sıvının cinsine) | Cismin biçimine ve hangi maddeden yapıldığına |
| Yer çekimi ivmesine | Tamamen batmış cismin bulunduğu derinliğe |
| | Kaptaki sıvının miktarına ve kabın biçimine |

> **Tuzak:** "Demir bilye, aynı hacimdeki tahta bilyeden ağır olduğu için ona daha büyük kaldırma kuvveti etki eder" demek. İkisi de tamamen batmışsa batan hacimleri eşittir; kaldırma kuvvetleri de **eşittir**. Kaldırma kuvveti cismin ağırlığına değil, batan hacmine bakar.

![Yatay eksen küpün alt yüzünün su yüzeyinden derinliği, 0 ile 25 cm arası; düşey eksen kaldırma kuvveti, newton. Grafik 0'dan başlayıp 10 cm'de 10 N'ye kadar doğrusal artıyor, sonra 25 cm'ye kadar 10 N'de yatay kalıyor.](gorsel/tyt-fizik/08-05-derinlik-grafigi.svg "Kenarı 10 cm olan küp suya yavaş yavaş indiriliyor. Küp tamamen batana kadar batan hacim ve kaldırma kuvveti artar; tamamen battıktan sonra kuvvet sabit kalır.")

## 2. Arşimet prensibi: taşan sıvının ağırlığı

Ağzına kadar dolu bir bardağa bir buz küpü atınca bir miktar su taşar. Cisim, sıvının içinde kendi batan hacmi kadar yer kaplar; o kadar sıvıyı yerinden eder. **Arşimet prensibi:**

> Bir cisme etki eden kaldırma kuvveti, cismin yerini değiştirdiği sıvının ağırlığına eşittir.

$$F_K = G_{taşan}$$

Taşma seviyesine kadar dolu bir kapta (taşırma kabı) yerinden edilen sıvı dışarı akar; taşan sıvının hacmi $V_{batan}$'a, ağırlığı $F_K$'ye eşittir. Cisim ister yüzsün ister batsın, ister dik ister yatık dursun, bu hep geçerlidir.

**Örnek 3.** Bir taş dinamometreye asılınca havada 15 N gösteriyor. Taş, taşma seviyesine kadar su dolu bir kaba tamamen batırılınca dinamometre 10 N gösteriyor. ($g = 10 \text{ m/s}^2$, $d_{su} = 1 \text{ g/cm}^3$)

![İki düzenek. Solda tavana asılı dinamometre 15 N gösteriyor, altında havada asılı gri bir taş. Sağda aynı dinamometre 10 N gösteriyor; taş, ağzına kadar dolu bir su kabının içinde. Kabın yanındaki oluktan taşan su küçük bir kaba akıyor.](gorsel/tyt-fizik/08-05-dinamometre.svg "Taş suya batınca dinamometrenin gösterdiği değer azalır. Aradaki fark, kaldırma kuvvetidir ve taşan suyun ağırlığına eşittir.")

a) Kaldırma kuvveti kaç N'dir? b) Taşan su kaç cm³'tür? c) Taşın özkütlesi kaç g/cm³'tür?

**Çözüm.**

1. Su taşı 5 N'lik bir kuvvetle yukarı itiyor; dinamometreye o kadar az yük kalıyor: $F_K = 15 - 10 = 5$ N.
2. Taşan suyun ağırlığı da 5 N, kütlesi 0,5 kg = 500 g. Suyun özkütlesi 1 g/cm³ olduğundan hacmi **500 cm³**. Taş tamamen battığı için taşın hacmi de 500 cm³'tür.
3. Taşın kütlesi: $\frac{15}{10} = 1{,}5$ kg = 1500 g. Özkütlesi: $\frac{1500}{500} = 3$ g/cm³.

Dinamometrenin sıvı içinde gösterdiği değere **sıvı içindeki ağırlık** (görünür ağırlık) denir:

$$G_{sıvıda} = G - F_K$$

Taşın ağırlığı değişmez; sıvı onun bir kısmını taşır.

> **Tuzak:** "Suda taşın ağırlığı azalır" demek. Taşın kütlesi ve ağırlığı ($m \cdot g$) aynıdır. Azalan, dinamometrenin gösterdiği değerdir; çünkü yükün bir kısmını sıvı taşır.

## 3. Yüzme, askıda kalma, batma

Bir cismi sıvının içinde serbest bırakırsan ne olacağına iki kuvvet karar verir: aşağı yönlü ağırlığı $G$ ve yukarı yönlü kaldırma kuvveti $F_K$. Tamamen batmış hâlde $G = V \cdot d_{cisim} \cdot g$ ve $F_K = V \cdot d_{sıvı} \cdot g$ olduğu için karşılaştırma yalnızca **özkütlelere** kalır.

![Sıvı dolu üç kap. Birincisinde sarı bir kutu yüzeyde yarısı batık yüzüyor; yukarı yönlü yeşil F_K ve aşağı yönlü kırmızı G okları eşit uzunlukta. İkincisinde yeşil kutu sıvının ortasında askıda; iki ok yine eşit. Üçüncüsünde gri kutu tabanda; G oku F_K okundan uzun, yanında tabanın uyguladığı sarı N oku var.](gorsel/tyt-fizik/08-05-denge.svg "Yüzen ve askıda kalan cisimde F_K = G'dir. Batan cisimde F_K, G'den küçüktür; aradaki farkı kabın tabanı (N) karşılar.")

| Durum | Özkütle | Kuvvetler | Batan hacim |
|---|---|---|---|
| **Yüzme** | $d_{cisim} < d_{sıvı}$ | $F_K = G$ | Hacminin bir kısmı |
| **Askıda kalma** | $d_{cisim} = d_{sıvı}$ | $F_K = G$ | Hacminin tamamı; bırakıldığı yerde kalır |
| **Batma** | $d_{cisim} > d_{sıvı}$ | $F_K + N = G$ | Hacminin tamamı; tabana oturur |

**Yüzen cisim ne kadar batar?** Yüzen cisimde $F_K = G$ yazılır: $V_{batan} \cdot d_{sıvı} \cdot g = V \cdot d_{cisim} \cdot g$. Buradan:

$$\frac{V_{batan}}{V} = \frac{d_{cisim}}{d_{sıvı}}$$

**Örnek 4.** Özkütlesi 0,6 g/cm³ olan bir tahta blok suda yüzüyor. Hacminin ne kadarı suya batar? Aynı blok özkütlesi 1,2 g/cm³ olan tuzlu suya konursa ne olur?

**Çözüm.**

1. Suda: $\frac{V_{batan}}{V} = \frac{0{,}6}{1} = 0{,}6$; hacminin **%60'ı** batar.
2. Tuzlu suda: $\frac{0{,}6}{1{,}2} = 0{,}5$; hacminin **yarısı** batar.
3. İki durumda da blok yüzüyor, yani iki sıvıdaki kaldırma kuvveti de bloğun ağırlığına eşittir: **kaldırma kuvveti değişmedi**. Değişen batan hacimdir. Özkütlesi büyük sıvı, aynı kuvveti daha az batan hacimle sağlar.

Buz ($0{,}9$ g/cm³) suda yüzerken hacminin %90'ı suyun altındadır; buzdağının "görünen kısmı" bu yüzden küçüktür.

**Örnek 5.** Kütlesi 2 kg, hacmi 1000 cm³ olan bir taş su dolu kabın tabanında duruyor. Taban taşa kaç N'lik tepki kuvveti uygular? ($g = 10 \text{ m/s}^2$)

**Çözüm.**

1. Ağırlık: $G = 2 \cdot 10 = 20$ N.
2. Kaldırma kuvveti: $F_K = 0{,}001 \cdot 1000 \cdot 10 = 10$ N.
3. Taş dengede: $F_K + N = G$, $N = 20 - 10 = 10$ N.

Sık karıştırılan iki karşılaştırma var. Aynı sıvıdaki cisimler için:

| | Hacimleri eşitse | Kütleleri eşitse |
|---|---|---|
| Yüzen | En **küçük** $F_K$ (az kısmı batık) | $F_K = G$ |
| Askıda | $F_K$ büyük (tamamı batık) | $F_K = G$ |
| Batan | Askıdakiyle **eşit** $F_K$ (tamamı batık) | En **küçük** $F_K$ ($F_K < G$) |
| Ne karşılaştırılır? | Batan hacimler | Ağırlık ile $F_K$ |

> **Tuzak:** "Batan cisim battığına göre ona kaldırma kuvveti etki etmez" ya da "yüzen cisme en büyük kaldırma kuvveti etki eder" demek. Batan cisme de kaldırma kuvveti etki eder, yalnızca ağırlığından küçüktür. Hacimleri eşitse yüzen cismin batan hacmi en küçük olduğu için kaldırma kuvveti de en küçüktür.

## 4. Gazlarda kaldırma kuvveti ve günlük hayat

Kaldırma kuvveti yalnızca sıvılarda değil, **gazlarda** da vardır: hava da bir akışkandır ve içindeki her cismi yerini değiştirdiği havanın ağırlığı kadar yukarı iter. Hava çok hafif olduğu için bu kuvvet çoğu cisim için önemsizdir; ama özkütlesi havadan küçük cisimler havada yükselir.

- **Helyum balonu** yükselir: balonun ortalama özkütlesi havanınkinden küçüktür, kaldırma kuvveti ağırlığından büyüktür. Ağızla şişirilen balon ise yere düşer.
- **Sıcak hava balonu:** ısıtılan hava genleşir ve seyrekleşir. Balonun ortalama özkütlesi dışarıdaki soğuk havanınkinden küçük olunca balon yükselir.

![Kapadokya'nın peri bacaları üzerinde, sarı, kırmızı ve gri şeritli bir sıcak hava balonu; altında yolcu sepeti asılı.](gorsel/tyt-fizik/08-05-sicak-hava-balonu.jpg "Balonun içindeki hava ısıtılınca seyrekleşir; balon, yerini değiştirdiği soğuk havanın ağırlığı kendi ağırlığını geçince yükselir. Görsel: Bernard Gagnon, CC BY-SA 3.0.")

- **Çelik gemi** yüzer: gövdenin içi büyük ölçüde havayla doludur. Geminin ortalama özkütlesi (toplam kütle bölü toplam hacim) suyunkinden küçüktür. Aynı çelik dolu bir blok olsaydı batardı.
- **Gemi nehirden denize geçince** kaldırma kuvveti yine ağırlığına eşittir, değişmez. Deniz suyu daha yoğun olduğu için gemi **daha az batar**.
- **Denizaltı** tanklarına su alınca ağırlığı artar ve dalar; tanklardaki su basınçlı havayla dışarı atılınca ağırlığı azalır ve yükselir. Tamamen batmış denizaltının kaldırma kuvveti değişmez; değişen ağırlıktır.
- **Can yeleği** ve balıkların **yüzme kesesi** de vücudun ortalama özkütlesini ayarlar.

Uçak kanadını yukarı iten kuvvet ise geçen dersteki gibi akan havanın oluşturduğu basınç farkıdır (Bernoulli). Her iki durumda da cismi yukarı iten, alt ve üst yüzleri arasındaki basınç farkıdır.

> **Tuzak:** "Gemi demirden olduğu için suyun kaldırma kuvveti onu taşıyamaz" demek. Yüzmeye karar veren maddenin özkütlesi değil, cismin **ortalama** özkütlesidir.

## ÖSYM tuzakları

> **Kaldırma kuvvetini cismin ağırlığına bağlamak.** Tamamen batmış eşit hacimli cisimlere, ağırlıkları farklı olsa da eşit kaldırma kuvveti etki eder. $F_K = V_{batan} \cdot d_{sıvı} \cdot g$.

> **Yüzen cisme her zaman en büyük kuvvetin etki ettiğini sanmak.** Hacimler eşitse yüzen cismin $F_K$'si en küçüktür. Kütleler eşitse yüzen ve askıdakinin $F_K$'si eşittir, batanınki en küçüktür.

> **Derinlik arttıkça kaldırma kuvvetinin arttığını sanmak.** Basınç artar ama alt ve üst yüzdeki artış aynıdır; tamamen batmış cisimde $F_K$ değişmez.

> **Sıvı değişince yüzen cismin $F_K$'sinin değiştiğini sanmak.** Cisim iki sıvıda da yüzüyorsa $F_K = G$ sabittir; değişen batan hacimdir.

> **Görünür ağırlığı gerçek ağırlık sanmak.** Dinamometrenin sıvıdaki değeri $G - F_K$'dir; cismin ağırlığı değişmez.

## Kendini dene

### Soru 1
Özkütlesi 0,9 g/cm³ olan bir buz kalıbı, özkütlesi 1 g/cm³ olan suda yüzmektedir.

Buz kalıbının hacminin yüzde kaçı su yüzeyinin **üstündedir**?

A) 10
B) 20
C) 50
D) 80
E) 90

**Cevap:** A
**Çözüm:** Yüzen cisimde $\frac{V_{batan}}{V} = \frac{d_{cisim}}{d_{sıvı}} = \frac{0{,}9}{1} = 0{,}9$. Hacmin %90'ı suyun altında, %10'u üstündedir. E, batan kısmı yanıtlar; soru dışarıda kalan kısmı soruyor. C, yüzen cismin hep yarısının battığını sanır.

### Soru 2
Taşma seviyesine kadar su dolu bir kaba bırakılan bir cisim batarak kabın tabanına oturuyor.

Bu cisimle ilgili,

I. Cisme etki eden kaldırma kuvveti cismin ağırlığından küçüktür.
II. Kaptan taşan suyun ağırlığı, cisme etki eden kaldırma kuvvetine eşittir.
III. Cismin özkütlesi suyun özkütlesinden küçüktür.

yargılarından hangileri doğrudur?

A) Yalnız I
B) Yalnız II
C) I ve II
D) I ve III
E) I, II ve III

**Cevap:** C
**Çözüm:** Batan cisimde $F_K + N = G$, yani $F_K < G$ (I doğru). Arşimet prensibi her cisim için geçerlidir: kaldırma kuvveti taşan sıvının ağırlığına eşittir (II doğru). Cisim battığına göre özkütlesi suyunkinden **büyüktür** (III yanlış). A, Arşimet prensibinin yalnızca yüzen cisimlere uyduğunu sanır; D ve E, batma koşulunu ters kurar.

### Soru 3
Bir cisim dinamometreye asılınca havada 10 N, suya tamamen batırılınca 7 N gösteriyor. Aynı cisim X sıvısına tamamen batırılınca dinamometre 7,6 N gösteriyor.

Suyun özkütlesi 1 g/cm³ olduğuna göre X sıvısının özkütlesi kaç g/cm³'tür?

A) 0,6
B) 0,7
C) 0,76
D) 0,8
E) 1,25

**Cevap:** D
**Çözüm:** Suda $F_K = 10 - 7 = 3$ N, X'te $F_K = 10 - 7{,}6 = 2{,}4$ N. Batan hacim ve $g$ aynı olduğundan kaldırma kuvveti sıvının özkütlesiyle orantılıdır: $d_X = 1 \cdot \frac{2{,}4}{3} = 0{,}8$ g/cm³. C, dinamometre değerlerini doğrudan oranlar ($\frac{7{,}6}{10}$); B, sudaki okumayı özkütle sanır ($\frac{7}{10}$). E, oranı ters kurar ($\frac{3}{2{,}4} = 1{,}25$); kaldırma kuvveti X'te azaldığına göre X sıvısı sudan seyrektir. A, iki okuma arasındaki farkı ($7{,}6 - 7$) özkütle sanır.

## Özet kartı

- Kaldırma kuvveti, sıvının alttan ve üstten uyguladığı basınç kuvvetleri arasındaki farktır: $F_K = V_{batan} \cdot d_{sıvı} \cdot g$.
- Batan hacme, sıvının özkütlesine ve $g$'ye bağlıdır; cismin ağırlığına, biçimine ve tamamen batmışsa derinliğe bağlı değildir.
- **Arşimet:** $F_K$, yeri değiştirilen (taşan) sıvının ağırlığına eşittir. Dinamometrede $G_{sıvıda} = G - F_K$.
- $d_{cisim} < d_{sıvı}$ yüzer, $=$ askıda kalır, $>$ batar. Yüzen ve askıdakinde $F_K = G$; batanda $F_K + N = G$.
- Yüzen cisimde $\frac{V_{batan}}{V} = \frac{d_{cisim}}{d_{sıvı}}$. Yoğun sıvıda cisim daha az batar, $F_K$ yine $G$'ye eşittir.
- Gazlar da kaldırma kuvveti uygular: helyum ve sıcak hava balonu, ortalama özkütlesi havadan küçük olduğu için yükselir.

## Sonraki adım

Alıştırmaya geç (aşağıdaki düğme). 12 soruda kaldırma kuvvetini hesaplamayı, dinamometre ve taşırma kabı deneyini, eşit hacimli ve eşit kütleli cisimleri karşılaştırmayı ve nehirden denize geçen gemi gibi günlük durumları çalışacaksın. Bu ders "Basınç ve Kaldırma Kuvveti" ünitesinin son dersidir. Bir sonraki ünitede **dalgaları** göreceksin: önce dalgalarda temel kavramlar.
