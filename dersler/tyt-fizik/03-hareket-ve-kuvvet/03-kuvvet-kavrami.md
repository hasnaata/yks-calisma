---
baslik: Kuvvet Kavramı
ders: tyt-fizik
sure: 20 dk
kaynak: MEBİ Konu Özeti ae58af0a0c
guncelleme: 2026-12-13
---
# Kuvvet Kavramı

<div class="giris" dir="rtl" lang="ar">

**الدرس ده عن إيه؟** عن القوة (kuvvet): إيه هي، بنقيسها إزاي، وإيه أنواعها، وإزاي نجمع كذا قوة شغالين على نفس الجسم.

- هتعرف الفرق بين القوى اللي محتاجة تلامس (temas gerektiren) والقوى اللي مش محتاجة تلامس (temas gerektirmeyen)، والقوى الأساسية الأربعة في الطبيعة (temel kuvvetler).
- هتتعلم قوة الجاذبية (kütle çekim kuvveti) بتتغير إزاي لما الكتلة أو المسافة تتغير.
- هتحسب القوة المحصلة (bileşke kuvvet) وتفرّق بين القوى المتزنة (dengelenmiş) والقوى غير المتزنة (dengelenmemiş).

**ليه مهم؟** الدرس ده هو الأساس لقوانين نيوتن اللي جاية، وأسئلة TYT بتحب تسأل: الجسم ده واقف ولا ماشي بسرعة ثابتة ولا بيسرّع؟

الدرس ٢٠ دقيقة، ولو فهمت فكرة القوة المحصلة هتلاقي الباقي ماشي معاك.

</div>

**Bu dersin sonunda:** bir cisme etki eden aynı doğrultulu kuvvetlerin bileşkesini bulup cismin duracağını, sabit hızla gideceğini ya da hızlanıp yavaşlayacağını söyleyebilecek, kütle çekim kuvvetinin kütle ve uzaklıkla nasıl değiştiğini hesaplayabileceksin.

> **TYT'de yeri:** Dinamiğin girişidir. Sık gelen kalıplar: verilen kuvvetlerin temas gerektirip gerektirmediğinin sınıflandırılması, "kütleler ve uzaklık değişirse çekim kuvveti kaç katına çıkar?" oranı, bir kutuya etki eden kuvvetlerin bileşkesi ve "sabit hızla giden cisme net kuvvet etki eder mi?" türü I-II-III yargıları.

## Önce hatırla

<details><summary>Geçen dersten: Düz yolda giden bir aracın hızı 4 saniyede 2 m/s'den 14 m/s'ye çıkıyor. Aracın ortalama ivmesi kaç m/s²'dir?</summary>
$a = \frac{\Delta v}{\Delta t} = \frac{14 - 2}{4} = 3$ m/s². İvme, birim zamandaki <b>hız değişimidir</b>; hızın kendisi değildir.
</details>

<details><summary>Geçen dersten: İvmesi sıfır olan bir cisim için ne söyleyebilirsin?</summary>
Hızı değişmiyordur: cisim ya <b>duruyordur</b> ya da <b>sabit hızla</b> gidiyordur. Bu derste bu iki durumun ortak nedenini göreceksin: cisme etki eden net kuvvet sıfırdır.
</details>

## Kuvvet nedir?

Penaltıda duran topa vurursun, top harekete geçer. Kaleci topu yakalar, top durur. Topa yandan dokunan defans oyuncusu topun yönünü değiştirir. Elindeki hamuru sıkarsan biçimi değişir, kapının koluna bastırırsan kapı menteşesi etrafında döner. Bu olayların hepsinde bir **etki** vardır; bu etkiye **kuvvet** denir.

Kuvvet bir cisme şunları yaptırabilir:

| Kuvvetin etkisi | Örnek |
|---|---|
| Duran cismi harekete geçirmek | Duran topa vurmak |
| Hareketli cismi hızlandırmak, yavaşlatmak, durdurmak | Bisikleti pedallamak, fren yapmak |
| Hareketin doğrultusunu ya da yönünü değiştirmek | Topa yandan vurmak |
| Cismin şeklini değiştirmek | Hamuru sıkmak, yayı germek |
| Cismi döndürmek | Kapıyı açmak, vida sıkmak |

- Kuvvet **vektörel** bir büyüklüktür: büyüklüğü, doğrultusu, yönü ve uygulama noktası vardır. $\vec{F}$ ile gösterilir.
- SI birimi **newton (N)**'dur.
- Kuvvet **dinamometre** ile ölçülür. Dinamometrenin içinde bir yay vardır; yay ne kadar çok uzarsa kuvvet o kadar büyüktür.

> **Tuzak:** "10 N'lik kuvvet uygulandı" demek eksiktir; kuvvetin **yönü** söylenmeden etkisi bilinemez. Aynı 10 N, topu ileri de iter, durdurur da.

## Temas gerektiren ve gerektirmeyen kuvvetler

Bir mıknatıs, masadaki ataşı ona değmeden kendine çeker. Daldan kopan elma, kimse dokunmadan yere düşer. Oysa bir arabayı itmek için ona dokunman gerekir. Kuvvetler bu farka göre iki gruba ayrılır.

![Soldan sağa dallanan şema: KUVVET kutusundan Temas gerektiren ve Temas gerektirmeyen kutularına, onlardan da örnek kuvvetlere oklar.](gorsel/tyt-fizik/03-03-kuvvet-turleri.svg "Sarı dal: kuvvet ile cisim arasında dokunma vardır. Yeşil dal: kuvvet uzaktan da etki eder; bunlara alan kuvveti de denir.")

| Temas gerektiren kuvvetler | Temas gerektirmeyen kuvvetler |
|---|---|
| Kuvveti uygulayan ile cisim arasında fiziksel temas vardır. | Fiziksel temas gerekmez; kuvvet aradaki boşluktan etki eder. |
| İtme–çekme, kas kuvveti, sürtünme, hava direnci, akışkanların kaldırma kuvveti, rüzgâr ve buhar kuvveti | Kütle çekim, elektriksel, manyetik kuvvet, çekirdekteki nükleer kuvvetler |

> **Tuzak:** Rüzgâr ve hava direnci göze görünmediği için "temassız" sanılır. Oysa hava molekülleri cisme **çarparak** etki eder; bunlar temas gerektiren kuvvetlerdir. Kaldırma kuvveti de sıvının cisme değmesiyle oluşur.

## Doğadaki dört temel kuvvet

Sürtünme ya da kas kuvveti gibi günlük kuvvetlerin kökeninde, aslında atomlar arasındaki temassız etkiler vardır. Doğadaki bütün kuvvetler dört **temel kuvvete** dayanır. Dördü de temas gerektirmeyen (alan) kuvvetidir.

| Temel kuvvet | Ne yapar? | Menzil | Şiddet sırası |
|---|---|---|---|
| Güçlü nükleer kuvvet | Çekirdekteki proton ve nötronları bir arada tutar. | Çok kısa (çekirdek boyutu) | 1. (en güçlü) |
| Elektromanyetik kuvvet | Yüklü parçacıklar ve mıknatıslar arasında itme–çekme; atom ve molekülleri bir arada tutar. | Sonsuz (uzaklaştıkça azalır) | 2. |
| Zayıf nükleer kuvvet | Bazı çekirdekleri kararsız yapar; çekirdek bozunmasında etkilidir. | Çok kısa | 3. |
| Kütle çekim kuvveti | Kütleli cisimler arasında yalnızca çekme; gezegenleri Güneş'e, uyduları gezegenlere bağlar. | Sonsuz (uzaklaştıkça azalır) | 4. (en zayıf) |

Sıralamayı akılda tutmak için: **Güçlü → Elektromanyetik → Zayıf → Kütle çekim**.

> **Tuzak:** Kütle çekim kuvveti en zayıf temel kuvvettir ama menzili **sonsuzdur**; bu yüzden gezegen ve yıldız ölçeğinde baskındır. "En zayıf" ile "en kısa menzilli" aynı şey değildir: menzili en kısa olanlar iki nükleer kuvvettir.

## Kütle çekim kuvveti

**Örnek.** Sınıfta 1 m arayla duran 60 kg ve 50 kg kütleli iki öğrenci birbirini ne kadar kuvvetle çeker?

$$F = G \cdot \frac{m_A \cdot m_B}{d^2} = 6{,}67 \cdot 10^{-11} \cdot \frac{60 \cdot 50}{1^2} \approx 2 \cdot 10^{-7} \ \text{N}$$

Bu kuvvet bir tüyün ağırlığından bile çok küçüktür; bu yüzden insanlar birbirine doğru çekildiğini hissetmez. Dünya ise kütlesi çok büyük olduğu için 60 kg'lık öğrenciyi yaklaşık 600 N ile çeker. Bu kuvvete öğrencinin **ağırlığı** denir.

**Kural (Newton'ın kütle çekim yasası):** iki cisim arasındaki çekim kuvveti kütlelerin çarpımıyla **doğru**, merkezleri arasındaki uzaklığın **karesiyle ters** orantılıdır.

$$F = G \cdot \frac{m_A \cdot m_B}{d^2}$$

($F$: çekim kuvveti, N; $m_A$, $m_B$: kütleler, kg; $d$: merkezler arası uzaklık, m; $G = 6{,}67 \cdot 10^{-11} \ \text{N} \cdot \text{m}^2/\text{kg}^2$: evrensel çekim sabiti)

![Solda küçük mavi A küresi, sağda büyük sarı B küresi. Merkezlerinden birbirine doğru eşit uzunlukta iki kırmızı F oku; altlarında merkezler arası d uzaklığı.](gorsel/tyt-fizik/03-03-kutle-cekim.svg "İki ok aynı uzunluktadır: B daha büyük olsa da A'nın B'ye ve B'nin A'ya uyguladığı kuvvetler eşit büyüklükte ve zıt yönlüdür.")

**İki cisim birbirini eşit kuvvetle çeker.** $\vec{F}_{AB} = -\vec{F}_{BA}$, yani $|\vec{F}_{AB}| = |\vec{F}_{BA}| = F$. Dünya elmayı ne kadar kuvvetle çekiyorsa elma da Dünya'yı o kadar kuvvetle çeker. Elmanın düşüp Dünya'nın kıpırdamamış gibi görünmesinin nedeni kuvvetlerin farklı olması değil, Dünya'nın kütlesinin çok büyük olmasıdır.

**Uzaklığın etkisi.** Kütleler aynı kalırken uzaklık 2 katına çıkarsa kuvvet $2^2 = 4$'te birine, 3 katına çıkarsa $3^2 = 9$'da birine iner.

![Çubuk grafik: uzaklık d iken 36 N, 2d iken 9 N, 3d iken 4 N çekim kuvveti.](gorsel/tyt-fizik/03-03-uzaklik.svg "Uzaklık 2 katına çıkınca kuvvet yarıya değil, dörtte birine iner. Kuvvet uzaklığın karesiyle ters orantılıdır.")

**Oran örneği.** A ve B arasındaki çekim kuvveti $F$ olsun. A'nın kütlesi 2 katına, aralarındaki uzaklık da 2 katına çıkarılıyor.

$$F' = G \cdot \frac{(2m_A) \cdot m_B}{(2d)^2} = \frac{2}{4} \cdot G \cdot \frac{m_A m_B}{d^2} = \frac{F}{2}$$

| Kütle çekim kuvveti neye bağlıdır? | Neye bağlı değildir? |
|---|---|
| İki cismin kütlesine (çarpımlarına) | Cisimler arasındaki ortama (hava, boşluk, su) |
| Merkezleri arasındaki uzaklığa (karesiyle ters) | Hangi cismin daha büyük olduğuna: iki cisme etki eden kuvvetler hep eşittir |

**Kütle ile ağırlık.** Ağırlık, bir gezegenin cisme uyguladığı kütle çekim kuvvetidir.

| | Kütle | Ağırlık |
|---|---|---|
| Tanım | Cismin madde miktarı | Gezegenin cisme uyguladığı çekim kuvveti |
| Büyüklük türü | Skaler | Vektörel (gezegenin merkezine doğru) |
| Birim | kg | N |
| Ölçüm aracı | Eşit kollu terazi | Dinamometre |
| Yer değişince | Değişmez | Değişir (Ay'da daha küçüktür) |

> **Tuzak:** "Uzaklık 2 katına çıktı, kuvvet yarıya indi" demek en sık yapılan hatadır. Uzaklığın **karesi** paydadadır: kuvvet 4'te birine iner.

## Bileşke kuvvet (net kuvvet)

Bir kutuyu iki arkadaşınla aynı yöne itiyorsun: biriniz 3 N, öteki 5 N uyguluyor. Kutu, tek bir kişinin 8 N ile ittiği gibi hareket eder. Bir cisme etki eden kuvvetlerin hepsinin yaptığı işi **tek başına yapabilen** kuvvete **bileşke kuvvet** ya da **net kuvvet** denir. $\vec{R}$ ya da $\vec{F}_{net}$ ile gösterilir.

![Üstte bir kutuya aynı yönde 3 N ve 5 N'lik oklar, bileşke 8 N. Altta kutuya sağa 8 N, sola 3 N'lik oklar, bileşke sağa 5 N.](gorsel/tyt-fizik/03-03-bileske.svg "Ok uzunlukları kuvvetlerle orantılıdır. Aynı yönde kuvvetler toplanır; zıt yönde büyükten küçük çıkarılır ve bileşke büyük kuvvetin yönünü alır.")

| Kuvvetler | Bileşkenin büyüklüğü | Bileşkenin yönü |
|---|---|---|
| Aynı doğrultulu, aynı yönlü | $R = F_1 + F_2$ | Kuvvetlerle aynı yön |
| Aynı doğrultulu, zıt yönlü ($F_1 > F_2$) | $R = F_1 - F_2$ | Büyük kuvvetin yönü |

Üç ya da daha fazla kuvvet aynı doğrultudaysa bir yönü (+), öbür yönü (−) seç ve topla. Örneğin sağa 6 N ve 3 N, sola 10 N ise $R = 6 + 3 - 10 = -1$, yani bileşke **sola 1 N**'dur.

İki kuvvetin bileşkesi, kuvvetler arasındaki açıya göre en çok $F_1 + F_2$ (aynı yön), en az $F_1 - F_2$ (zıt yön, $F_1 \geq F_2$) olabilir.

> **Tuzak:** Zıt yönlü kuvvetlerde büyüklükleri toplamak (8 + 3 = 11) ya da yönü yazmayı unutmak. Bileşke bir vektördür; cevap "5 N" değil, "**büyük kuvvet yönünde** 5 N"dur.

## Bileşke kuvvet cismi nasıl hareket ettirir?

Geçen derste ivmeyi, hızın değişmesi olarak gördün. Hızı değiştiren şey **net kuvvettir**.

| Cismin durumu | Net kuvvet | Ne olur? |
|---|---|---|
| Duruyor | Sıfır | Durmaya devam eder. |
| Duruyor | Sıfırdan farklı | Net kuvvet **yönünde** harekete başlar. |
| Hareketli | Sıfır | O andaki hızıyla, aynı doğrultuda **sabit hızla** gider. |
| Hareketli | Hareketle aynı yönde | Hızlanır. |
| Hareketli | Harekete zıt yönde | Yavaşlar (bir süre sonra durabilir ve geri dönebilir). |

> **Tuzak:** Hareketli bir cisim, net kuvvet ona zıt yönde etki etmeye başladığı **anda** geri dönmez. Önce yavaşlar; hız sıfır olana kadar ilk yönünde gitmeye devam eder.

## Dengelenmiş ve dengelenmemiş kuvvetler

Masadaki kitaba Dünya aşağı doğru çekim kuvveti uygular, masa da kitabı yukarı doğru iter. İki kuvvet eşit ve zıt olduğu için kitap kıpırdamaz. Düz yolda sabit hızla giden bir otobüste motorun ileri iten etkisi, sürtünme ve hava direncini tam karşılar; otobüsün hızı değişmez.

- Net kuvvet **sıfırsa** cisim **dengelenmiş kuvvetlerin** etkisindedir: duruyorsa durur, hareketliyse sabit hızla gider. İvmesi sıfırdır.
- Net kuvvet **sıfırdan farklıysa** cisim **dengelenmemiş kuvvetlerin** etkisindedir: hızı ya da hareket yönü değişir. İvmesi vardır.

| | Dengelenmiş kuvvetler | Dengelenmemiş kuvvetler |
|---|---|---|
| Net kuvvet | $\vec{F}_{net} = 0$ | $\vec{F}_{net} \neq 0$ |
| Hareket | Durur ya da sabit hızla gider | Hızlanır, yavaşlar ya da yön değiştirir |
| İvme | Sıfır | Sıfırdan farklı |
| Örnek | Masadaki kitap, dalda asılı meyve, sabit hızla giden araç | Kalkışa geçen araç, daldan kopup düşen meyve, fren yapan bisiklet |

> **Tuzak:** "Sabit hızla giden araca kuvvet etki etmiyordur" yanlıştır. Araca birçok kuvvet etki eder; bunların **bileşkesi** sıfırdır. "Kuvvet yok" ile "net kuvvet sıfır" farklı şeylerdir.

## ÖSYM tuzakları

> **Rüzgâr, hava direnci, kaldırma kuvveti temas gerektirir.** Görünmemeleri temassız oldukları anlamına gelmez. Temassız olanlar: kütle çekim, elektriksel, manyetik ve nükleer kuvvetler.

> **Uzaklığın karesi.** Kütle çekiminde uzaklık 2 katına çıkınca kuvvet 4'te birine, 3 katına çıkınca 9'da birine iner; yarıya ya da üçte birine değil.

> **Büyük cisim daha çok çekmez.** Dünya ile Ay, Dünya ile elma birbirini eşit büyüklükte, zıt yönlü kuvvetlerle çeker. Kütle farkı yalnızca hareketlerin farklı görünmesini açıklar.

> **Net kuvvet sıfır, cisim duruyor demek değildir.** Net kuvveti sıfır olan cisim sabit hızla da gidiyor olabilir.

> **Hareket yönü ile net kuvvet yönü aynı olmak zorunda değildir.** Fren yapan araçta hareket ileri, net kuvvet geriye doğrudur. Duran cisim ise her zaman net kuvvet yönünde harekete başlar.

## Kendini dene

### Soru 1
Kuvvet kavramıyla ilgili aşağıdaki ifadelerden hangisi **yanlıştır**?

A) Uygulandığı cismin şeklini değiştirebilir.
B) Bir cismi sabit bir eksen etrafında döndürebilir.
C) Yönü olmayan, skaler bir fiziksel büyüklüktür.
D) Büyüklüğü yaylı bir dinamometre ile ölçülür.
E) Hareketli cismin hareket yönünü değiştirebilir.

**Cevap:** C
**Çözüm:** Kuvvet; büyüklüğü, doğrultusu, yönü ve uygulama noktası olan **vektörel** bir büyüklüktür, skaler değildir. Bir cismin şeklini değiştirmek (A), cismi döndürmek (B) ve hareket doğrultusunu değiştirmek (E) kuvvetin etkileri arasındadır; büyüklüğü de dinamometre ile ölçülür (D).

### Soru 2
Büyüklükleri $5 \text{ N}$ ve $12 \text{ N}$ olan iki kuvvet bir cisme aynı anda etki etmektedir.

Kuvvetler arasındaki açı değiştirilebildiğine göre, bu iki kuvvetin bileşkesinin büyüklüğü aşağıdakilerden hangisi **olamaz**?

A) 6
B) 7
C) 12
D) 13
E) 17

**Cevap:** A
**Çözüm:** İki kuvvetin bileşkesi en az zıt yönlü olduklarında $12 - 5 = 7 \text{ N}$, en çok aynı yönlü olduklarında $12 + 5 = 17 \text{ N}$ olabilir. Dolayısıyla $7 \text{ N}$ ile $17 \text{ N}$ arasındaki bütün değerler (7, 12, 13 ve 17 N) elde edilebilir, ancak $6 \text{ N}$ elde edilemez. B ya da E'yi seçen, sınır değerlerin ulaşılamaz olduğunu sanır.

### Soru 3
Kütle çekim kuvvetiyle ilgili,

I. İki cisim arasındaki kütle çekim kuvveti, aralarındaki ortam boşluk da olsa su da olsa aynı kalır.
II. Kütle çekim kuvveti, temas gerektiren bir kuvvet olduğu için uzay boşluğunda etki etmez.
III. Bir cismin Dünya yüzeyindeki ağırlığı, Dünya'nın o cisme uyguladığı kütle çekim kuvvetidir.

yargılarından hangileri doğrudur?

A) Yalnız I
B) Yalnız II
C) I ve II
D) I ve III
E) II ve III

**Cevap:** D
**Çözüm:** Kütle çekim kuvveti iki cisim arasındaki ortama bağlı değildir (I doğru) ve bir cismin ağırlığı, bulunduğu gezegenin ona uyguladığı kütle çekim kuvvetidir (III doğru). Kütle çekim kuvveti temas gerektirmeyen bir alan kuvvetidir, bu yüzden uzay boşluğunda da etki eder (II yanlış). C ve E, çekim kuvvetinin iletilmesi için arada madde gerektiğini sanır.

## Özet kartı

- Kuvvet; cismi harekete geçiren, hızını ya da yönünü değiştiren, şeklini bozan, döndüren etkidir. Vektöreldir, birimi N, ölçüm aracı dinamometre.
- Temas gerektiren: itme–çekme, kas, sürtünme, hava direnci, kaldırma, rüzgâr. Temas gerektirmeyen: kütle çekim, elektriksel, manyetik, nükleer.
- Temel kuvvetler, güçlüden zayıfa: güçlü nükleer, elektromanyetik, zayıf nükleer, kütle çekim. Nükleer kuvvetlerin menzili çok kısa, diğer ikisininki sonsuzdur.
- $F = G \cdot \frac{m_A m_B}{d^2}$: kütlelerle doğru, uzaklığın karesiyle ters orantılı; iki cisim birbirini eşit ve zıt kuvvetle çeker.
- Aynı yönde kuvvetler toplanır; zıt yönde çıkarılır ve bileşke büyük kuvvetin yönündedir.
- Net kuvvet sıfır → dengelenmiş: durur ya da sabit hızla gider. Net kuvvet sıfır değil → dengelenmemiş: hız ya da yön değişir.

## Sonraki adım

Alıştırmaya geç (aşağıdaki düğme). Sonraki ders: **Newton'ın Hareket Yasaları**. Orada bu dersteki "net kuvvet hızı değiştirir" fikri, net kuvvet ile ivme arasındaki bağıntıya dönüşecek.
