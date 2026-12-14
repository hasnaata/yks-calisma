---
baslik: Newton'ın Hareket Yasaları
ders: tyt-fizik
sure: 25 dk
kaynak: MEBİ Konu Özeti b86f4f3d9e
guncelleme: 2026-12-13
---
# Newton'ın Hareket Yasaları

<div class="giris" dir="rtl" lang="ar">

**الدرس ده عن إيه؟** عن قوانين نيوتن التلاتة للحركة: ليه الجسم بيكمّل في حالته، والقوة بتعمل تسارع (ivme) قد إيه، وليه كل قوة ليها رد فعل.

- هتعرف القصور الذاتي (eylemsizlik) وليه الركاب بيتزقوا لقدّام لما الأتوبيس يفرمل فجأة.
- هتتعلم العلاقة بين القوة المحصلة (net kuvvet) والكتلة (kütle) والتسارع، وتقرا رسوماتها البيانية.
- هتفرّق بين الكتلة والوزن (ağırlık)، وبين قوتين متزنين وزوج الفعل ورد الفعل (etki-tepki).

**ليه مهم؟** ده قلب الديناميكا في TYT، وأشهر فخ فيه: إن الفعل ورد الفعل بيلغوا بعض، وده غلط.

الدرس ٢٥ دقيقة، ولو مسكت فكرة "القوة المحصلة بتعمل التسارع" هتلاقي كل الأسئلة سهلة.

</div>

**Bu dersin sonunda:** bir cisme etki eden net kuvvetten ivmesini hesaplayabilecek, kuvvet–ivme ve kuvvet–zaman grafiklerini yorumlayabilecek ve bir kuvvetin tepkisini doğru cisim üzerinde gösterebileceksin.

> **TYT'de yeri:** Her yıl en az bir soru gelir. Sık kalıplar: $F_{net} = m \cdot a$ ile ivme ya da kütle bulmak, kuvvet–ivme grafiğinin eğiminden kütle okumak, yan yana itilen iki cisim, Ay'da kütle ve ağırlık, "etki ve tepki kuvvetleri birbirini dengeler mi?" türü I-II-III yargıları.

## Önce hatırla

<details><summary>Geçen dersten: Bir kutuya sağa doğru 12 N, sola doğru 5 N'lik kuvvetler etki ediyor. Bileşke kuvvet nedir?</summary>
Zıt yönlü kuvvetlerde büyükten küçük çıkarılır: $R = 12 - 5 = 7$ N, büyük kuvvetin yönünde, yani <b>sağa 7 N</b>. Bu derste bu bileşkeye "net kuvvet" diyecek ve ivmeyi ondan hesaplayacaksın.
</details>

<details><summary>Geçen dersten: Düz yolda sabit hızla giden bir otobüse hiç kuvvet etki etmiyor mudur?</summary>
Etki eder: motorun itmesi, sürtünme, hava direnci, ağırlık, yolun tepkisi. Ama bunların <b>bileşkesi sıfırdır</b>; kuvvetler dengelenmiştir. Newton'ın I. yasası tam olarak bu durumu anlatır.
</details>

## Newton'ın I. yasası: eylemsizlik

Ayakta durduğun bir otobüs aniden fren yapıyor ve sen öne doğru savruluyorsun. Kimse seni öne itmedi. Otobüs yavaşladı ama senin vücudun **eski hızıyla gitmeye devam etmek** istedi. Otobüs aniden kalkınca da geriye doğru savrulursun: vücudun durmaya devam etmek ister. Hızla çekilen bir masa örtüsünün üstündeki tabakların yerinde kalması da aynı nedenle olur.

Cisimlerin mevcut hareket durumlarını koruma, yani hızlarındaki değişime karşı koyma eğilimine **eylemsizlik** denir. Eylemsizlik maddenin ortak bir özelliğidir.

**I. yasa (eylemsizlik yasası):** Bir cisme etki eden net kuvvet sıfırsa,

- duran cisim durmaya devam eder,
- hareket eden cisim aynı doğrultuda **sabit hızla** gitmeye devam eder.

$$\vec{F}_{net} = 0 \ \Rightarrow \ \vec{a} = 0 \ \Rightarrow \ \vec{v} = \text{sabit}$$

Boş bir alışveriş arabasını itip harekete geçirmek kolaydır; dolu bir arabayı harekete geçirmek de, gidiyorken durdurmak da zordur. Kütlesi büyük olan cismin eylemsizliği büyüktür.

| Eylemsizlik neye bağlıdır? | Neye bağlı değildir? |
|---|---|
| Cismin kütlesine: kütle büyüdükçe hareket durumunu değiştirmek zorlaşır. | Cismin hızına: duran ve hareket eden cisimlerin ikisinin de eylemsizliği vardır. |
| | Cismin bulunduğu yere: Ay'da ya da uzayda da eylemsizlik aynıdır, çünkü kütle değişmez. |

> **Tuzak:** "Hareket eden cisim, kuvvet bitince yavaşlayıp durur" yanlıştır. Günlük hayatta cisimler sürtünme ve hava direnci yüzünden durur. Net kuvvet gerçekten sıfırsa cisim **sonsuza kadar sabit hızla** gider.

## Newton'ın II. yasası: temel prensip

**Örnek 1.** Sürtünmesiz yatay bir yolda duran 2 kg'lık bir oyuncak arabayı 2 N, sonra 4 N, sonra 6 N'lik kuvvetle çekiyorsun. Arabanın ivmesini ölçüyorsun: 1, 2, 3 m/s².

| Net kuvvet (N) | 2 | 4 | 6 |
|---|---|---|---|
| İvme (m/s²) | 1 | 2 | 3 |
| Kuvvet / ivme (kg) | 2 | 2 | 2 |

Kuvvet 2 katına çıkınca ivme de 2 katına çıkıyor: ivme net kuvvetle **doğru orantılıdır**. Kuvvetin ivmeye oranı hep aynı çıkıyor ve bu sabit sayı arabanın **kütlesidir**.

**II. yasa:** Net kuvvet sıfırdan farklıysa cisim **net kuvvet yönünde** ivme kazanır.

$$\vec{F}_{net} = m \cdot \vec{a}$$

($\vec{F}_{net}$: net kuvvet, N; $m$: kütle, kg; $\vec{a}$: ivme, m/s²). Buradan $1 \ \text{N} = 1 \ \text{kg} \cdot \text{m/s}^2$ olur: 1 N, 1 kg'lık cisme 1 m/s² ivme kazandıran kuvvettir.

![Net kuvvet-ivme grafiği. Mavi doğru 2 kg'lık cisim için 1, 2, 3 m/s² ivmelerde 2, 4, 6 N. Yeşil doğru 1 kg'lık cisim için 6 m/s²'de 6 N.](gorsel/tyt-fizik/03-04-kuvvet-ivme.svg "Kuvvet–ivme grafiğinde doğrunun eğimi kütleyi verir: mavi için 6 bölü 3 = 2 kg, yeşil için 6 bölü 6 = 1 kg. Daha dik doğru, daha büyük kütle.")

**Örnek 2.** 3 kg'lık bir sandığı yatay zeminde 10 N'lik kuvvetle itiyorsun; zemin sandığa harekete zıt yönde 4 N sürtünme kuvveti uyguluyor.

1. Net kuvvet: $F_{net} = 10 - 4 = 6$ N, itme yönünde.
2. İvme: $a = \frac{F_{net}}{m} = \frac{6}{3} = 2$ m/s².

**Örnek 3 (birlikte hareket eden cisimler).** Sürtünmesiz zeminde yan yana duran 1 kg'lık A ve 2 kg'lık B kutularını A'nın arkasından 9 N ile itiyorsun.

1. İki kutu birlikte hareket eder, aynı ivmeyi alır: $a = \frac{9}{1 + 2} = 3$ m/s².
2. B'yi hızlandıran tek kuvvet A'nın ona uyguladığı kuvvettir: $F_{AB} = m_B \cdot a = 2 \cdot 3 = 6$ N.

| İvme neye bağlıdır? | Neye bağlı değildir? |
|---|---|
| Net kuvvete (doğru orantılı) | Cismin o anki hızının büyüklüğüne |
| Kütleye (ters orantılı): aynı kuvvet, 2 kat kütleye yarı ivme verir | Cismin hareket yönüne: ivme her zaman **net kuvvetin** yönündedir |

> **Tuzak:** Formüle tek bir kuvveti koymak. $F = m \cdot a$'daki $F$, cisme etki eden **bütün kuvvetlerin bileşkesidir**. Örnek 2'de $a = \frac{10}{3}$ demek, sürtünmeyi unutmaktır.

## Grafiklerle II. yasa

Kütle sabitken $a = \frac{F_{net}}{m}$ olduğundan **kuvvet–zaman grafiği ile ivme–zaman grafiği aynı biçimdedir**; yalnızca düşey eksenin değerleri $m$ oranında farklıdır.

**Örnek 4.** Sürtünmesiz yatay zeminde duran 2 kg'lık bir cisme bir kez 4 N, bir kez 8 N'lik sabit kuvvet 3 s boyunca uygulanıyor.

- 4 N için: $a = \frac{4}{2} = 2$ m/s²; 3. saniyede hız $2 \cdot 3 = 6$ m/s.
- 8 N için: $a = \frac{8}{2} = 4$ m/s²; 3. saniyede hız $4 \cdot 3 = 12$ m/s.

![Üç küçük grafik. Net kuvvet-zaman: 4 N ve 8 N'de yatay doğrular. İvme-zaman: 2 ve 4 m/s²'de yatay doğrular. Hız-zaman: orijinden çıkıp 3. saniyede 6 ve 12 m/s'ye ulaşan doğrular.](gorsel/tyt-fizik/03-04-grafikler.svg "Mavi düz çizgi 4 N, kırmızı kesik çizgi 8 N içindir. Sabit net kuvvet sabit ivme verir; hız ise düzgün artar. Kuvvet 2 katına çıkınca ivme de, aynı sürede kazanılan hız da 2 katına çıkar.")

| Sabit net kuvvet altında | Grafiğin biçimi |
|---|---|
| Kuvvet–zaman | Yatay doğru |
| İvme–zaman | Yatay doğru (kuvvet–zaman ile aynı biçim) |
| Hız–zaman (durgun başlarsa) | Orijinden çıkan eğik doğru |

> **Tuzak:** Sabit kuvvet **sabit hız** vermez, **sabit ivme** verir. Kuvvet kalkınca ($F_{net} = 0$) cisim durmaz; o anki hızıyla sabit gitmeye devam eder.

## Ağırlık ve yer çekimi ivmesi

**Örnek 5.** 60 kg'lık bir astronot Dünya'da tartılıyor, sonra Ay'a gidiyor. Dünya'da $g = 10$ N/kg, Ay'da $g = 1{,}6$ N/kg alınıyor.

- Dünya'da ağırlığı: $G = m \cdot g = 60 \cdot 10 = 600$ N.
- Ay'da ağırlığı: $G = 60 \cdot 1{,}6 = 96$ N.
- Kütlesi iki yerde de **60 kg**'dır; madde miktarı değişmemiştir.

Bir gezegenin yüzeyindeki cisme uyguladığı kütle çekim kuvvetine **ağırlık** denir. Gezegenin birim kütleye uyguladığı çekim kuvvetine de o gezegenin **çekim ivmesi** denir; Dünya'da adı **yer çekimi ivmesidir**.

$$\vec{G} = m \cdot \vec{g}$$

($G$: ağırlık, N; $m$: kütle, kg; $g$: çekim ivmesi, N/kg ya da m/s²). Dünya'da $g$ ortalama 9,81 N/kg'dır; hesaplarda **10 N/kg** alınır. $g$ ekvatorda biraz küçük (yaklaşık 9,78 N/kg), kutuplarda biraz büyüktür (yaklaşık 9,83 N/kg).

| | Kütle | Ağırlık |
|---|---|---|
| Tanım | Madde miktarı | Gezegenin cisme uyguladığı çekim kuvveti |
| Büyüklük türü | Skaler | Vektörel (gezegenin merkezine doğru) |
| Birim | kg | N |
| Ölçüm aracı | Eşit kollu terazi | Dinamometre |
| Yer değişince | Değişmez | $g$ ile birlikte değişir |

> **Tuzak:** "Astronotun Ay'da kütlesi azalır" yanlıştır; azalan ağırlıktır. Ayrıca "60 kg ağırlığında" demek fizikte yanlıştır: kg kütlenin birimidir, ağırlık newtonla söylenir.

## Newton'ın III. yasası: etki–tepki

Kaykayın üstünde duvarı itiyorsun ve **sen** geriye doğru kayıyorsun. Duvarı ittiğin hâlde seni hareket ettiren kuvvet, duvarın sana uyguladığı kuvvettir. Kürek çeken biri de kürekle suyu geriye iter; su da küreği, dolayısıyla kayığı ileri iter.

![Nehirde dört kişinin kürek çektiği ince uzun bir yarış kayığı.](gorsel/tyt-fizik/03-04-kurek.jpg "Kürekler suyu geriye iter, su da kürekleri eşit büyüklükte bir kuvvetle ileri iter. Kayığı ileri götüren, suyun uyguladığı tepki kuvvetidir. Görsel: Malcolmxl5, CC0.")

**III. yasa:** A cismi B cismine bir kuvvet uygularsa B de A'ya **eşit büyüklükte, zıt yönde** bir kuvvet uygular.

$$\vec{F}_{AB} = -\vec{F}_{BA}, \qquad |\vec{F}_{AB}| = |\vec{F}_{BA}|$$

($\vec{F}_{AB}$: A'nın B'ye uyguladığı kuvvet, etki; $\vec{F}_{BA}$: B'nin A'ya uyguladığı kuvvet, tepki)

- Kuvvetler hep **çift** hâlinde ortaya çıkar; tek başına bir kuvvet olmaz.
- Etki ve tepki **farklı cisimlere** etki eder; bu yüzden birbirini **dengelemez**.
- Temas gerektiren kuvvetler de (itme, normal kuvvet), temas gerektirmeyenler de (kütle çekim, elektriksel, manyetik) etki–tepki çifti oluşturur. Dünya elmayı ne kadar çekiyorsa elma da Dünya'yı o kadar çeker.

**Masadaki kitap.** Kitaba iki kuvvet etki eder: Dünya'nın çektiği ağırlık $\vec{G}$ (aşağı) ve masanın ittiği **normal (dik) kuvvet** $\vec{N}$ (yukarı). Normal kuvvet, yüzeyin üzerindeki cisme yüzeye dik olarak uyguladığı temas kuvvetidir. Kitap durduğu için bu ikisi eşittir.

![Masanın üstünde kitap. Kitaptan yukarı mavi N, aşağı kırmızı G okları. Masadan aşağı mavi N' oku. Dünya yüzeyinden kitaba doğru yukarı kırmızı G' oku.](gorsel/tyt-fizik/03-04-etki-tepki.svg "Aynı renkli oklar etki–tepki çiftidir ve farklı cisimlere etki eder. Kitabın üstündeki N ile G ise aynı cisme etki eden iki farklı kuvvettir; çift değildir, birbirini dengeler.")

- $\vec{G}$'nin tepkisi $\vec{G}'$: kitabın **Dünya'yı** çektiği kuvvet.
- $\vec{N}$'nin tepkisi $\vec{N}'$: kitabın **masaya** uyguladığı kuvvet.

| | Etki–tepki çifti ($\vec{N}$ ile $\vec{N}'$) | Dengelenmiş iki kuvvet ($\vec{N}$ ile $\vec{G}$) |
|---|---|---|
| Büyüklük ve yön | Eşit, zıt | Eşit, zıt (cisim dengedeyse) |
| Hangi cisimlere etki eder? | **İki farklı** cisme | **Aynı** cisme |
| Birbirini dengeler mi? | Hayır | Evet |
| Her zaman eşit mi? | Her zaman | Yalnızca cisim dengedeyse |
| Türü | Hep aynı tür (ikisi de temas kuvveti) | Farklı tür olabilir (çekim ve temas) |

> **Tuzak:** "Atı arabayı ne kadar çekiyorsa araba da atı o kadar çeker; o hâlde hareket edemezler" yanlıştır. Bu iki kuvvet farklı cisimlere etki eder. Arabanın hareketine, yalnızca **arabaya** etki eden kuvvetlerin bileşkesi karar verir.

## ÖSYM tuzakları

> **Net kuvvet sıfırsa cisim durur sanmak.** I. yasaya göre cisim duruyor da olabilir, sabit hızla gidiyor da olabilir.

> **Formüle tek kuvveti koymak.** $F_{net} = m \cdot a$'da önce bütün kuvvetlerin bileşkesini bul; sürtünmeyi ve zıt yönlü kuvvetleri çıkar.

> **İvmeyi hareket yönünde sanmak.** İvme her zaman net kuvvet yönündedir. Fren yapan araçta hareket ileri, ivme geriye doğrudur.

> **Kütle ile ağırlığı karıştırmak.** Ay'da kütle aynıdır, ağırlık $g$ ile azalır. Kütle terazi ile, ağırlık dinamometre ile ölçülür.

> **Etki ile tepki birbirini dengeler sanmak.** Farklı cisimlere etki ettikleri için dengelemezler. Masadaki kitabın $\vec{G}$ ve $\vec{N}$ kuvvetleri ise etki–tepki çifti **değildir**.

> **Büyük cisim daha büyük kuvvet uygular sanmak.** Kamyon ile bisiklet çarpışınca birbirine eşit büyüklükte kuvvet uygular; bisikletin daha çok etkilenmesinin nedeni kütlesinin küçük, dolayısıyla ivmesinin büyük olmasıdır.

## Kendini dene

### Soru 1
Sürtünmesiz yatay bir yolda durgun hâlden harekete geçen bir cisme $30 \text{ N}$'lik sabit yatay kuvvet $3 \text{ s}$ boyunca uygulanıyor. Cisim $3 \text{ s}$ sonunda $15 \text{ m/s}$ hıza ulaşıyor.

Cismin kütlesi kaç kilogramdır?

A) 2
B) 6
C) 10
D) 30
E) 150

**Cevap:** B
**Çözüm:** Cismin ivmesi $a = \frac{\Delta v}{\Delta t} = \frac{15 - 0}{3} = 5 \text{ m/s}^2$'dir. $F_{net} = m \cdot a$ bağıntısından $m = \frac{30}{5} = 6 \text{ kg}$ bulunur. 2, kuvveti ivme yerine son hıza bölmek ($\frac{30}{15}$); 10, kuvveti süreye bölmek ($\frac{30}{3}$); 150 ise kuvvet ile ivmeyi çarpmaktır.

### Soru 2
Kütlesi sabit olan bir cisme etki eden net kuvvet ile cismin ivmesi arasındaki ilişkiyle ilgili,

I. Cismin ivmesi her zaman cisme etki eden net kuvvetle aynı yöndedir.
II. Cisme etki eden sıfırdan farklı sabit bir net kuvvet, cismin sabit hızla hareket etmesini sağlar.
III. Cismin net kuvvet–zaman grafiği ile ivme–zaman grafiği aynı biçimdedir.

yargılarından hangileri doğrudur?

A) Yalnız I
B) Yalnız II
C) I ve II
D) I ve III
E) I, II ve III

**Cevap:** D
**Çözüm:** $\vec{F}_{net} = m \cdot \vec{a}$ bağıntısına göre kütle pozitif olduğundan ivme her zaman net kuvvetle aynı yöndedir (I doğru). Kütle sabitken her anda $a = \frac{F_{net}}{m}$ olduğu için iki grafiğin biçimi aynıdır, yalnızca düşey ölçek $m$ oranında değişir (III doğru). Sıfırdan farklı sabit net kuvvet sabit hız değil, sabit **ivme** verir (II yanlış); bu yüzden C ve E yanlıştır.

### Soru 3
Bir cisme etki eden net kuvvet 2 katına çıkarılıyor, cismin kütlesi de yarıya indiriliyor.

Cismin ivmesi ilk durumdakinin kaç katı olur?

A) $\frac{1}{4}$
B) $\frac{1}{2}$
C) $1$
D) $2$
E) $4$

**Cevap:** E
**Çözüm:** $a = \frac{F_{net}}{m}$. Pay 2 katına çıkar, payda yarıya iner: $a' = \frac{2F}{m/2} = 4 \cdot \frac{F}{m} = 4a$. C, kuvvet ile kütlenin etkilerinin birbirini götürdüğünü sanmaktır; ivme kütleyle **ters** orantılıdır. D, yalnızca kuvvetin değişimine bakmaktır.

## Özet kartı

- I. yasa (eylemsizlik): net kuvvet sıfırsa duran durur, hareketli sabit hızla gider. Eylemsizlik kütleye bağlıdır.
- II. yasa: $\vec{F}_{net} = m \cdot \vec{a}$; ivme net kuvvetle doğru, kütleyle ters orantılı ve net kuvvet yönündedir. 1 N = 1 kg·m/s².
- Kuvvet–ivme grafiğinin eğimi kütleyi verir; kütle sabitken kuvvet–zaman ve ivme–zaman grafikleri aynı biçimdedir.
- Ağırlık $\vec{G} = m \cdot \vec{g}$; Dünya'da $g \approx 10$ N/kg. Kütle her yerde aynı, ağırlık $g$ ile değişir.
- III. yasa: $\vec{F}_{AB} = -\vec{F}_{BA}$; etki ve tepki eşit, zıt ve **farklı cisimlerdedir**, birbirini dengelemez.
- Masadaki kitapta $\vec{G}$ ile $\vec{N}$ dengelenmiş kuvvetlerdir, etki–tepki çifti değildir.

## Sonraki adım

Alıştırmaya geç (aşağıdaki düğme). Sonraki derste hareketi zorlaştıran kuvvete, **sürtünme kuvvetine** geçeceksin; bu dersteki $F_{net} = m \cdot a$ bağıntısını orada sürtünmeyle birlikte kullanacaksın.
