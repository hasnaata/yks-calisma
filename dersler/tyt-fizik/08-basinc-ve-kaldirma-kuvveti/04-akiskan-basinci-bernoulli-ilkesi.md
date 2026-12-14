---
baslik: Akışkan Basıncı (Bernoulli İlkesi)
ders: tyt-fizik
sure: 20 dk
kaynak: "MEBİ Konu Özeti 206d81ab26"
guncelleme: 2026-12-13
---
# Akışkan Basıncı (Bernoulli İlkesi)

<div class="giris" dir="rtl" lang="ar">

**الدرس ده عن إيه؟** عن الضغط اللي بيعمله الهوا أو الميّه وهما بيتحركوا، اسمه ضغط المائع (akışkan basıncı)، وعن مبدأ برنولي (Bernoulli ilkesi).

- هتعرف إن المائع لما سرعته تزيد، ضغطه على اللي حواليه بيقل، مش بيزيد زي ما ناس كتير فاكرة.
- هتفهم ليه سقف البيت ممكن يطير في العاصفة، وإزاي جناح الطيارة (uçak kanadı) بيرفعها.
- هتتعلم تقارن الضغط في ماسورة بتضيق وتوسع، وتقرا مستوى الميّه في أنبوبة على شكل U (U borusu).

**ليه مهم؟** في TYT السؤال هنا فهم مش حساب: موقف من الحياة اليومية وجمل I-II-III، والغلطة المشهورة إن "الأسرع يضغط أكتر".

الدرس ٢٠ دقيقة، ولو مسكت فكرة واحدة بس هتحل معظم الأسئلة.

</div>

**Bu dersin sonunda:** hareket eden bir akışkanın hangi bölgede daha hızlı aktığını belirleyip basınçları karşılaştırabilecek, çatı, uçak kanadı, şemsiye ve U borusu gibi olayları Bernoulli ilkesiyle açıklayabileceksin.

> **TYT'de yeri:** Üç kalıp gelir: (1) kesiti değişen bir boruda noktaların sürat ve basınçlarını sıralama, (2) akışkan geçen bir boruya bağlı U borusunda ya da dikey tüplerde sıvının hangi kolda yükseleceği, (3) günlük hayattan bir olayla ilgili I-II-III yargıları (çatı, kanat, şemsiye, perde, yan yana giden gemiler).

## Önce hatırla

<details><summary>Geçen dersten: Bir dağcı deniz seviyesinden zirveye tırmanıyor. Açık hava basıncı ve suyun kaynama sıcaklığı nasıl değişir?</summary>
Yükseldikçe üstte kalan hava azalır, açık hava basıncı <b>azalır</b>. Basınç azalınca suyun kaynama sıcaklığı da <b>düşer</b> (100 °C'nin altında kaynar). Bugün basıncın hava hareket edince de azaldığını göreceksin.
</details>

<details><summary>Geçen dersten: Açık uçlu bir manometrede cıva, gaz tarafındaki kolda öbür koldan 6 cm aşağıdadır. Açık hava basıncı 74 cm-Hg ise gazın basıncı kaçtır?</summary>
Cıvayı gaz tarafında aşağı itmiş olan gazın basıncı büyüktür: $P_{gaz} = P_0 + 6 = 74 + 6 = 80$ cm-Hg. Sıvının <b>basıncın küçük olduğu kola doğru yükseldiğini</b> bugün U borusu deneyinde yine kullanacaksın.
</details>

## 1. Hareket eden hava da basınç yapar

İki kâğıt yaprağını yüzüne paralel, aralarında birkaç santimetre boşluk kalacak şekilde tut ve aralarına hızlıca üfle. Çoğu kişi kâğıtların açılacağını bekler; oysa kâğıtlar **birbirine yaklaşır**. Aradaki hava hızla akarken kâğıtlara daha az basınç yapar, dış taraftaki durgun hava ise kâğıtları içeri iter.

Sıvılar ve gazlar akabildikleri için ikisine birden **akışkan** denir. Hareket hâlindeki bir akışkanın çevresindeki yüzeylere yaptığı basınca **akışkan basıncı** denir.

Durgun sıvıda basıncı $P = h \cdot d \cdot g$ ile bulmuştun. Akan bir akışkanda bu bağıntı tek başına yetmez: aynı derinlikteki iki noktanın basıncı, akışkanın oradaki süratine göre farklı olabilir.

> **Tuzak:** "Üflenen hava kâğıtları iter, kâğıtlar açılır" demek. Hava kâğıtların yüzeyine **paralel** akar, onları itmez; hızlı akan havanın yan yüzeylere basıncı **azalır**.

## 2. Boru daralınca akış hızlanır

Bahçe hortumunun ucunu parmağınla kısınca su daha hızlı çıkar ve daha uzağa gider. Hortumdan her saniye geçen su miktarı aynıdır; dar yerden aynı miktarın geçebilmesi için suyun **daha hızlı** akması gerekir.

Akışkan sıkıştırılamıyorsa her kesitten birim zamanda geçen hacim eşittir:

$$S_1 \cdot v_1 = S_2 \cdot v_2$$

- $S$: borunun kesit alanı (m²), $v$: akışkanın o kesitteki sürati (m/s)
- Kesit kaç kat küçülürse sürat o kat artar.

**Örnek 1.** Kesit alanı 6 cm² olan bir hortumda su 2 m/s süratle akıyor. Hortumun ucuna kesit alanı 2 cm² olan bir başlık takılıyor. Başlıktan çıkan suyun sürati kaç m/s olur?

**Çözüm.**

1. Kesit oranı: $\frac{6}{2} = 3$; kesit 3 kat küçülmüştür.
2. $6 \cdot 2 = 2 \cdot v_2 \Rightarrow v_2 = 6$ m/s.

> **Tuzak:** Geniş borudan "daha çok su geçtiği için" suyun orada daha hızlı aktığını sanmak. Her kesitten **aynı miktar** geçer; geniş yerde akış **yavaş**, dar yerde **hızlıdır**.

## 3. Bernoulli ilkesi: hız artınca basınç azalır

Yer altındaki yatay bir su kanalında iki noktada ölçüm yapıldığını düşün. Geniş bölümde su 2 m/s ile akıyor ve çeperlere 120 kPa basınç yapıyor. Kesit alanı üçte birine inen dar bölümde su 6 m/s ile akıyor; burada ölçülen basınç yalnızca 104 kPa. **Su hızlanmış, basıncı düşmüştür.**

**Bernoulli ilkesi:** Düzenli akan bir akışkanın **sürati arttığı yerde çevresine yaptığı basınç azalır**, sürati azaldığı yerde basıncı artar.

Bunu görmenin kolay yolu, yatay boruya üstü açık dikey tüpler takmaktır. Tüpteki su, o noktadaki basınç ne kadar büyükse o kadar yükselir.

![Soldan sağa su akan yatay boru: geniş K bölümü, dar L bölümü, yine geniş M bölümü. Her bölümün üstünde açık dikey bir tüp var. K ve M tüplerinde su aynı yüksekliğe çıkmış, dar L bölümündeki tüpte su çok daha alçakta. Borunun içindeki kırmızı oklar geniş bölümlerde kısa, dar bölümde uzun.](gorsel/tyt-fizik/08-04-boru-tupler.svg "Dar bölümde akış hızlı, basınç küçük: L tüpündeki su en alçakta. Geniş K ve M bölümlerinde sürat eşit olduğu için tüplerdeki su da eşit yüksekliktedir.")

Neden böyle olur? Su geniş bölümden dar bölüme girerken **hızlanır**. Bir cismi hızlandırmak için onu arkadan daha büyük bir kuvvetle itmek gerekir. Suyu dar bölüme doğru iten şey arkadaki **büyük basınçtır**; yani hızlanan suyun önündeki basınç, arkasındakinden küçük olmak zorundadır.

| Akışkan basıncı neye bağlıdır? | Neye bağlı değildir? |
|---|---|
| Akışkanın o noktadaki süratine (sürat büyükse basınç küçük) | Akış yönüne (soldan sağa ya da sağdan sola akması sonucu değiştirmez) |
| Borunun kesit alanına (sürat üzerinden: dar kesit → küçük basınç) | Borunun hangi ucundan üflendiğine |

Bu ilke, akışın **düzenli** (girdapsız, çalkantısız) olduğu durumlar için geçerlidir. TYT sorularında akış her zaman düzenli kabul edilir.

> **Tuzak:** "Hızlı akan su çeperlere daha sert çarpar, basıncı büyüktür" demek. Hızlı akış **önüne çıkan** bir engele (akışa dik bir yüzeye) büyük kuvvet uygular, ama akışa **paralel** yüzeylere (boru çeperine, çatıya, kanada) yaptığı basınç **küçüktür**. Sorular hep paralel yüzeyi sorar.

## 4. U borusu deneyi ve sıvının çekilmesi

Bir ucu geniş, öbür ucu dar bir hava borusunun altına su dolu bir U borusu bağlanmış olsun. Hava durgunken iki koldaki su aynı seviyededir. Boruya üflendiğinde hava dar bölümde daha hızlı akar; orada basınç düşer. Geniş bölümün altındaki kolda suya etki eden basınç daha büyük olduğu için su **dar bölümün altındaki kolda yükselir**, öbür kolda alçalır.

![İki panel. Solda hava durgun: üstte solu geniş, sağı dar bir boru; altında su dolu U borusu, X kolu geniş bölüme, Y kolu dar bölüme bağlı; iki koldaki su seviyesi eşit. Sağda hava üfleniyor: geniş bölümde kısa, dar bölümde uzun kırmızı ok; Y kolunda su yükselmiş, X kolunda alçalmış.](gorsel/tyt-fizik/08-04-u-borusu.svg "Sıvı her zaman basıncın küçük olduğu kola doğru yükselir. Burada küçük basınç, havanın hızlı aktığı dar bölümün altındadır.")

Geçen dersteki manometre kuralı burada da geçerlidir: **sıvı, basıncın küçük olduğu tarafa doğru yükselir.**

Aynı düşünce, tarlada sulama suyuna sıvı gübre karıştırmak için kullanılır. Su borusunun **daraldığı** yere, gübre deposundan gelen ince bir boru bağlanır. Dar kesitte hızlanan suyun basıncı düşer; depodaki gübre bu düşük basınçlı bölgeye doğru çekilir ve suya karışır. Parfüm ve böcek ilacı püskürteçleri de borunun ağzından hızlı hava geçirerek sıvıyı yukarı çeker.

> **Tuzak:** Sıvının, havanın **yavaş** aktığı (geniş) bölümün altındaki kolda yükseleceğini sanmak. Yükselme, basıncın **küçük** olduğu, yani akışın **hızlı** olduğu taraftadır.

## 5. Günlük hayatta Bernoulli ilkesi

### Fırtınada uçan çatılar

Fırtınada rüzgâr çatının üzerinden çok hızlı geçer. Çatının üstündeki dış basınç ($P_{dış}$) azalır. Çatı arasında kalan hava durgun olduğu için onun basıncı ($P_{iç}$) daha büyüktür. Bu fark çatıyı aşağıdan yukarı iter; çatı yeterince sağlam bağlanmamışsa yerinden kalkar.

![Bir evin kesiti. Üçgen çatının üzerinden mavi rüzgâr çizgileri tepeye doğru kabararak geçiyor. Çatının içinde yukarı doğru büyük yeşil P iç oku, çatının dış yüzeyinde aşağı doğru küçük kırmızı P dış oku var. Altta: P iç büyüktür P dış, çatı yukarı itilir.](gorsel/tyt-fizik/08-04-cati.svg "Çatıyı yukarı kaldıran rüzgârın itmesi değil, iç ve dış basınç arasındaki farktır.")

### Uçak kanadı

Uçak kanadının kesiti, üst yüzeyi daha kavisli olacak biçimde yapılır. Uçak ilerlerken hava kanadın **üst yüzeyinde daha hızlı**, alt yüzeyinde daha yavaş akar. Üst yüzeydeki basınç küçük, alt yüzeydeki basınç büyük olur. Bu basınç farkı kanadı yukarı doğru iter ve tonlarca ağırlıktaki uçağın havada kalmasını sağlar. Uçak ne kadar hızlı giderse basınç farkı o kadar büyür; bu yüzden uçak kalkış için pistte belirli bir sürate ulaşmak zorundadır.

![Uçak kanadının yandan kesiti. Kanadın üstünden geçen mavi akım çizgileri kanadın üzerinde kabarıyor ve birbirine yaklaşıyor; alttan geçen çizgiler neredeyse düz. Kanattan yukarı doğru yeşil kaldırma etkisi oku. Üstte: Üstte hızlı hava, basınç düşük. Altta: Altta yavaş hava, basınç yüksek.](gorsel/tyt-fizik/08-04-kanat.svg "Kanadı yukarı iten, alt yüzeydeki büyük basınç ile üst yüzeydeki küçük basınç arasındaki farktır.")

### Diğer örnekler

| Olay | Hava nerede hızlı? | Basınç nerede büyük? | Sonuç |
|---|---|---|---|
| Rüzgârda şemsiye | Şemsiyenin üst yüzeyinde | Alt yüzeyinde | Şemsiye ters döner (uçları yukarı kalkar) |
| Açık pencere önünden esen rüzgâr | Dışarıda | İçeride (durgun hava) | Perde dışarı savrulur, kapılar sertçe kapanır |
| Peronda hızla geçen tren | Trenle yolcu arasında | Yolcunun arkasında | Yolcu trene doğru itilir; bu yüzden güvenlik çizgisi vardır |
| Yan yana paralel giden iki gemi | Gemilerin arasında | Gemilerin dış yanlarında | Gemiler birbirine doğru itilir |
| İki kâğıt arasına üflemek | Kâğıtların arasında | Kâğıtların dış yüzlerinde | Kâğıtlar birbirine yaklaşır |

Bütün satırlarda aynı adımları izle: **1)** akışkanın nerede daha hızlı aktığını bul, **2)** orada basınç küçüktür, **3)** cisim büyük basınçtan küçük basınca doğru itilir.

### Durgun sıvı basıncı ile akışkan basıncını karıştırma

| | Durgun sıvı basıncı | Akışkan basıncı |
|---|---|---|
| Nereden gelir? | Üstteki sıvının ağırlığından | Akışkanın hareketinden (sürat farkından) |
| Neye bağlıdır? | Derinliğe ve özkütleye ($h \cdot d \cdot g$) | Akışkanın o noktadaki süratine |
| Aynı derinlikte iki nokta | Basınçlar eşittir | Sürat farklıysa basınçlar farklıdır |
| Örnek | Barajın dibindeki su basıncı | Daralan borudaki su, kanadın üstündeki hava |

## ÖSYM tuzakları

> **"Hızlı akışkanın basıncı büyüktür" demek.** Akışa paralel yüzeylerde tam tersi doğrudur: sürat büyükse basınç **küçüktür**.

> **Geniş borudan daha çok akışkan geçtiğini sanmak.** Her kesitten birim zamanda aynı hacim geçer. Geniş kesitte sürat küçük, basınç büyük; dar kesitte sürat büyük, basınç küçüktür.

> **U borusunda yanlış kolu seçmek.** Sıvı, üstündeki akışın **hızlı** olduğu (basıncın küçük olduğu) kolda yükselir.

> **Çatının ya da perdenin, rüzgârın itmesiyle hareket ettiğini söylemek.** Rüzgâr yüzeye paralel eser; hareketin nedeni iki yüz arasındaki **basınç farkıdır**. Bu yüzden perde içeri değil **dışarı**, çatı aşağı değil **yukarı** hareket eder.

> **Durgun sıvı bağıntısıyla akan sıvıda basınç karşılaştırmak.** Yatay bir boruda bütün noktalar aynı derinlikte olsa bile basınçlar süratlere göre farklıdır.

## Kendini dene

### Soru 1
Bir parfüm püskürtecinde pompaya basıldığında yatay bir borudan gönderilen hava, şişedeki sıvıya daldırılmış dikey borunun üst ağzından hızla geçer. Bunun sonucunda şişedeki parfüm dikey borudan yukarı yükselir ve havaya karışarak püskürür.

Bu olayda parfümün dikey boruda yukarı yükselmesinin nedeni aşağıdakilerden hangisidir?

A) Hızlı havanın dikey borunun ağzında oluşturduğu yüksek basınç sıvıyı yukarı doğru çeker.
B) Pompadan çıkan hava şişenin içine dolarak parfümü doğrudan üst ağızdan dışarı doğru üfler.
C) Üst ağızda hızlanan havanın basıncı düşer; şişedeki büyük basınç sıvıyı yukarı iter.
D) Hızlı hava akışı parfümün özkütlesini küçülterek sıvının boruda kendiliğinden yükselmesini sağlar.
E) Dikey boru ince olduğu için hava akışı olmasa bile şişedeki sıvı kendiliğinden dışarı fışkırır.

**Cevap:** C
**Çözüm:** Bernoulli ilkesine göre dikey borunun üst ağzından hızla geçen havanın basıncı düşer. Şişenin içindeki parfümün üst yüzeyine etki eden hava basıncı daha büyük olduğundan sıvı, büyük basınçtan küçük basınca doğru yani yukarı itilir. A, hızlı havanın basıncının büyük olduğu yanılgısıdır; B ve D ise olayın mekanizmasını yanlış açıklar.

### Soru 2
Bir bölümü geniş, öbür bölümü dar olan yatay bir borudan su düzenli olarak akmaktadır.

Bu akışla ilgili,

I. Geniş bölümden birim zamanda geçen su hacmi, dar bölümden geçenden büyüktür.
II. Geniş ve dar bölümlerdeki su basınçları, noktalar aynı derinlikte olsa bile birbirinden farklıdır.
III. Boruda akan suyun basıncı yalnızca $P = h \cdot d \cdot g$ bağıntısıyla belirlenir.

yargılarından hangileri doğrudur?

A) Yalnız I
B) Yalnız II
C) Yalnız III
D) I ve II
E) II ve III

**Cevap:** B
**Çözüm:** Sıkıştırılamayan bir akışkanda her kesitten birim zamanda geçen hacim eşittir ($S_1 \cdot v_1 = S_2 \cdot v_2$), bu yüzden I yanlıştır. Aynı derinlikte basınçların eşit olması ve $P = h \cdot d \cdot g$ bağıntısının tek başına yetmesi durgun sıvılar için geçerlidir; akan sıvıda sürat farklı olduğundan basınçlar da farklıdır (II doğru, III yanlış). I'i içeren seçenekler geniş borudan daha çok su geçtiği tuzağından, III'ü içerenler ise durgun sıvı kuralını akan sıvıya uygulamaktan gelir.

### Soru 3
Rüzgârlı bir havada açık tutulan bir şemsiye, rüzgâr şemsiyenin üstünden yatay olarak eserken ters dönüyor ve uçları yukarı kalkıyor.

Buna göre,

I. Şemsiyenin üst yüzeyi boyunca akan havanın sürati, alt yüzeyindekinden büyüktür.
II. Şemsiyenin alt yüzeyine etki eden hava basıncı, üst yüzeyine etki edenden büyüktür.
III. Şemsiyeyi ters çeviren, rüzgârın şemsiyenin üst yüzeyine yaptığı basıncın artmasıdır.

yargılarından hangileri doğrudur?

A) Yalnız I
B) Yalnız III
C) I ve II
D) II ve III
E) I, II ve III

**Cevap:** C
**Çözüm:** Hava şemsiyenin kubbeli üst yüzeyinde hızlı akar (I doğru); bu yüzden üstteki basınç küçük, alttaki basınç büyüktür (II doğru). Şemsiyeyi ters çeviren, aşağıdan yukarı doğru olan bu basınç farkıdır. Üstteki basınç artmamış, tersine **azalmıştır** (III yanlış). III'ü içeren seçenekler, "hızlı hava daha çok basınç yapar" yanılgısından gelir.

## Özet kartı

- **Akışkan basıncı:** hareket eden sıvı ya da gazın çevresine yaptığı basınç; durgun sıvı bağıntısı ($h \cdot d \cdot g$) onu tek başına açıklamaz.
- **Süreklilik:** $S_1 \cdot v_1 = S_2 \cdot v_2$; dar kesitte akış hızlı, geniş kesitte yavaştır.
- **Bernoulli ilkesi:** düzenli akışta sürat arttığı yerde basınç **azalır**.
- **U borusu ve dikey tüpler:** sıvı, akışın hızlı, basıncın küçük olduğu tarafta yükselir; gübre ve parfüm bu yolla çekilir.
- **Günlük hayat:** çatı yukarı kalkar, kanat uçağı kaldırır, şemsiye ters döner, perde dışarı savrulur, yan yana giden gemiler birbirine yaklaşır.
- **Çözüm adımı:** hızlı bölgeyi bul → orada basınç küçük → cisim büyük basınçtan küçük basınca doğru itilir.

## Sonraki adım

Alıştırmaya geç (aşağıdaki düğme). 12 soruda kesiti değişen borularda sürat ve basınç sıralamayı, U borusu ve dikey tüp okumayı, sulama borusuna gübre bağlamayı ve günlük hayattan olayları I-II-III yargılarıyla yorumlamayı çalışacaksın. Bir sonraki derste **kaldırma kuvvetini** göreceksin: suya batan bir cisme sıvının neden yukarı doğru kuvvet uyguladığını öğreneceksin.
