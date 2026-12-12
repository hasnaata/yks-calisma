---
baslik: Dik Dairesel Konide Uzunluk ve Alan
ders: ayt-matematik
sure: 25 dk
kaynak: MEBİ Konu Özeti 55cd5ffa7c
guncelleme: 2026-12-12
---
# Dik Dairesel Konide Uzunluk ve Alan

<div class="giris" dir="rtl" lang="ar">

**الدرس ده عن إيه؟** عن المخروط القائم الدائري (dik dairesel koni): شكله زي قمع الآيس كريم، ليه رأس (tepe noktası) وقاعدة دايرة.

- هتعرف عناصره: نصف القطر (yarıçap)، الارتفاع (yükseklik)، والراسم (ana doğru)، والعلاقة بينهم بفيثاغورس.
- هتفتح المخروط على الورق وتشوف إن سطحه الجانبي قطاع دايري (daire dilimi)، وتحسب زاويته.
- هتحسب المساحة الجانبية (yanal alan) والمساحة الكلية (yüzey alanı)، وأقصر طريق على سطح المخروط.

**ليه مهم؟** أسئلة المخروط بتيجي كتير في AYT: فرد المخروط، لف مثلث قائم حوالين ضلع، وحساب المساحة.

ركّز على الرسمة المفرودة، هي مفتاح الدرس كله.

</div>

**Bu dersin sonunda:** bir koninin yarıçapı, yüksekliği ve ana doğrusu arasındaki ilişkiyi kullanabilecek, açınımdaki daire diliminin merkez açısını bulabilecek ve koninin yanal alanını ve yüzey alanını hesaplayabileceksin.

> **AYT'de yeri:** "Açınımı merkez açısı $\alpha$ olan daire dilimi olan koninin taban yarıçapı kaçtır?", "Dik üçgen bir dik kenarı etrafında döndürülüyor; oluşan cismin yüzey alanı kaçtır?" ve "Karınca koninin yüzeyinde en kısa yoldan ilerliyor" kalıpları gelir. Hepsinin anahtarı açınımdır.

## Önce hatırla

<details><summary>Silindirde hacimden: Taban yarıçapı 3 cm, yüksekliği 4 cm olan dik dairesel silindirin hacmi kaç cm³'tür?</summary>
Hacim $=$ taban alanı $\cdot$ yükseklik $= \pi \cdot 3^2 \cdot 4 = 36\pi$ cm³. Bu derste silindirin yerine tabanı yine daire olan ama yukarıda tek bir noktada biten cisme geçiyoruz.
</details>

<details><summary>Dairede alandan: Yarıçapı 6 olan dairede merkez açısı $120^\circ$ olan dilimin yay uzunluğu ve alanı kaçtır?</summary>
Dilim, dairenin $\frac{120}{360} = \frac{1}{3}$'üdür. Yay $= \frac{1}{3} \cdot 2\pi \cdot 6 = 4\pi$, alan $= \frac{1}{3} \cdot \pi \cdot 6^2 = 12\pi$. Koninin yan yüzü açılınca tam böyle bir dilim çıkar.
</details>

## Koni nedir?

Uzayda kapalı bir $E$ eğrisi ve bu eğrinin düzleminin dışında bir $T$ noktası al. $T$'den geçip $E$'yi kesen bütün doğruların oluşturduğu yüzeye **konik yüzey** denir.

- $T$ noktası konik yüzeyin **tepe noktasıdır**.
- Konik yüzeyi oluşturan doğruların her biri bir **ana doğrudur**.
- Konik yüzeyin ve $E$ eğrisinin düzleminin sınırladığı cisme **koni** denir.

$E$ bir çember ise tabanı daire olur ve cisme **dairesel koni** denir. Taban merkezini tepe noktasına birleştiren doğru koninin **eksenidir**. Eksen taban düzlemine dikse koni **dik konidir**; tabanı daire olan dik koniye **dik dairesel koni** denir. Bu derste "koni" dendiğinde hep dik dairesel koni anlaşılır. Dondurma külahı, trafik konisi ve huni günlük hayattaki örneklerdir.

## Koninin elemanları

**Örnek.** Taban yarıçapı 6 cm, yüksekliği 8 cm olan bir koninin ana doğrusu kaç cm'dir?

![Dik dairesel koni. Tepe noktası T, taban merkezi O, taban çemberi üzerinde A ve B noktaları. T'den O'ya inen kesikli mavi doğru parçası h, O'dan B'ye kırmızı doğru parçası r, T'den B'ye yeşil doğru parçası l ve ana doğru olarak işaretli. O'da dik açı işareti var.](gorsel/ayt-matematik/29-03-elemanlar.svg "TOB bir dik üçgendir: dik kenarlar h ve r, hipotenüs ana doğru l.")

Yükseklik $[TO]$ taban düzlemine diktir, yani $TOB$ üçgeninin $O$ açısı $90^\circ$'dir. Pisagor bağıntısından

$$l^2 = 6^2 + 8^2 = 100 \quad\Rightarrow\quad l = 10 \text{ cm}.$$

**Kural.** Tepe noktası $T$, taban merkezi $O$, taban çemberinde bir nokta $B$ olsun.

| Eleman | Gösterim | Ne? |
|---|---|---|
| Yükseklik | $h = \lvert TO \rvert$ | Tepeden tabana dik uzaklık |
| Taban yarıçapı | $r = \lvert OB \rvert$ | Taban dairesinin yarıçapı |
| Ana doğru | $l = \lvert TB \rvert$ | Tepeyi taban çemberine birleştiren doğru parçası |

$$l^2 = r^2 + h^2$$

Bütün ana doğrular eşit uzunluktadır ($\lvert TA \rvert = \lvert TB \rvert = l$). Bu yüzden koniyi eksenden geçen bir düzlemle kesersen **ikizkenar üçgen** elde edersin: tabanı $2r$, yüksekliği $h$, eş kenarları $l$. Buna **eksen kesiti** denir.

### Dönen dik üçgen

Aynı koniyi başka bir yolla da elde edebilirsin. Dik kenarları 6 ve 8 olan dik üçgeni, 8 birimlik dik kenarı etrafında $360^\circ$ döndür.

![Dik kenarları 6 ve 8 olan mavi dik üçgen, 8 birimlik dik kenarı dikey dönme ekseni üzerinde duruyor. Kırmızı ok 360 derece dönmeyi gösteriyor. Kesikli çizgilerle üçgenin taradığı koni çizilmiş. Etiketler: 6 = r, 8 = h, 10 = l.](gorsel/ayt-matematik/29-03-donel.svg "Eksen üzerindeki dik kenar yükseklik, öbür dik kenar yarıçap, hipotenüs ana doğru olur.")

**Kural.** Dik üçgen bir dik kenarı etrafında döndürülünce koni oluşur: **etrafında dönülen** dik kenar $h$, **öbür** dik kenar $r$, hipotenüs $l$ olur. Aynı üçgeni 6 birimlik kenarı etrafında döndürseydin $r = 8$, $h = 6$ olan başka bir koni elde ederdin. Üçgen **hipotenüsü** etrafında döndürülürse dik köşeden hipotenüse inen dikme yarıçap olur ve tabanları ortak iki koni oluşur; dik kenarlar bu iki koninin ana doğrularıdır.

## Koninin açınımı

**Örnek.** Taban yarıçapı 3, ana doğrusu 5 olan koni, bir ana doğrusu boyunca kesilip düzleme açılıyor. Yan yüz nasıl bir şekil olur?

![Üstte yarıçapı 5 olan mavi daire dilimi, merkezi T, merkez açısı 216 derece. Dilimin iki düz kenarı yeşil ve l = 5 diye işaretli. Yayın uzunluğu 2π çarpı 3 = 6π. Altta yarıçapı 3 olan yeşil taban dairesi.](gorsel/ayt-matematik/29-03-acinim.svg "Dilimin yarıçapı ana doğru l, yayı ise taban çemberinin çevresi 2πr kadardır.")

Ana doğrunun bir ucu hep $T$'de, öbür ucu taban çemberindedir. Açılınca bütün ana doğrular $T$ merkezli, $l = 5$ yarıçaplı bir yayın yarıçapları olur. Yanal yüz bir **daire dilimidir**:

- dilimin yarıçapı **ana doğru** $l = 5$,
- dilimin yayı, taban çemberine sarıldığı için **taban çevresi** $2\pi r = 6\pi$.

Merkez açısı $\alpha$ olsun. Yay, yarıçapı 5 olan tam çemberin ($10\pi$) $\frac{\alpha}{360^\circ}$'idir:

$$\frac{\alpha}{360^\circ} \cdot 2\pi \cdot 5 = 2\pi \cdot 3 \quad\Rightarrow\quad \frac{\alpha}{360^\circ} = \frac{3}{5} \quad\Rightarrow\quad \alpha = 216^\circ.$$

**Kural.** Açınımdaki dilimin merkez açısı $\alpha$ ise

$$\frac{r}{l} = \frac{\alpha}{360^\circ}.$$

$r < l$ olduğu için $\alpha$ her zaman $360^\circ$'den küçüktür. Özel bir durum: $\alpha = 180^\circ$ (yarım daire) ise $l = 2r$ olur. Bu koninin eksen kesitinin kenarları $l$, $l$ ve $2r = l$'dir, yani eksen kesiti **eşkenar üçgendir**.

## Yanal alan ve yüzey alanı

**Örnek.** Aynı koninin ($r = 3$, $l = 5$) yanal alanı ve yüzey alanı kaçtır?

Yanal yüz, yarıçapı 5 ve merkez açısı $216^\circ$ olan dilimdir:

$$\text{YA} = \frac{216}{360} \cdot \pi \cdot 5^2 = \frac{3}{5} \cdot 25\pi = 15\pi.$$

Dikkat: $15\pi = \pi \cdot 3 \cdot 5$, yani $\pi \cdot r \cdot l$. Bu bir rastlantı değil; $\frac{\alpha}{360^\circ}$ yerine $\frac{r}{l}$ yazınca $\frac{r}{l} \cdot \pi l^2 = \pi r l$ çıkar. Taban alanı $\pi \cdot 3^2 = 9\pi$, yüzey alanı $15\pi + 9\pi = 24\pi$.

**Kural.**

| Alan | Formül |
|---|---|
| Yanal alan (YA) | $\pi r l$ |
| Taban alanı (TA) | $\pi r^2$ |
| Yüzey alanı (A) | $\pi r l + \pi r^2 = \pi r (l + r)$ |

Formülde **yükseklik yok, ana doğru var.** Soruda $h$ verilmişse önce $l^2 = r^2 + h^2$ ile $l$'yi bul. Soru "tabanı olmayan" bir şey anlatıyorsa (külah, çadır, şapka) yalnızca yanal alan hesaplanır.

## Yüzeyde en kısa yol

**Örnek.** Taban yarıçapı 1, ana doğrusu 3 olan koninin taban çemberindeki $A$ noktasından bir karınca çıkıyor. Yanal yüzde ilerleyip koninin etrafını bir kez dolanarak yine $A$'ya dönüyor. Gidebileceği en kısa yol kaç birimdir?

Yüzeyde çizilen yol eğridir, ama koni açılınca düz bir çizgi olur. Açınımda $\frac{\alpha}{360^\circ} = \frac{1}{3}$, $\alpha = 120^\circ$. $A$ noktası dilimin iki kenarının ucuna ($A$ ve $A'$) ayrılır. En kısa yol $[AA']$ doğru parçasıdır.

![Solda tepe noktası T olan koni, ana doğrusu 3. Taban çemberindeki A noktasından çıkıp koninin etrafını dolanan ve A'ya dönen kırmızı bir yol. Sağda açınım: yarıçapı 3, merkez açısı 120 derece olan dilim; dilimin iki ucu A ve A' arasındaki kırmızı doğru parçası 3√3.](gorsel/ayt-matematik/29-03-en-kisa-yol.svg "Açınımda en kısa yol düz çizgidir. TAA' ikizkenar üçgen, tepe açısı 120°.")

$TAA'$ ikizkenar üçgeninde $\lvert TA \rvert = \lvert TA' \rvert = 3$, tepe açısı $120^\circ$. $T$'den inen yükseklik tepe açısını iki $60^\circ$'ye böler ve $[AA']$'yı ortalar: yarısı $3 \cdot \sin 60^\circ = \frac{3\sqrt{3}}{2}$. Yol $3\sqrt{3}$ birimdir.

**Kural.** Konide yüzeyde en kısa yol için koniyi aç; yol, açınımda iki noktayı birleştiren doğru parçasıdır.

## ÖSYM tuzakları

> **Yükseklik ile ana doğruyu karıştırmak:** Yanal alan $\pi r l$'dir, $\pi r h$ değil. Soru $h$ veriyorsa önce $l = \sqrt{r^2 + h^2}$ hesapla.

> **Oranı ters kurmak:** $\frac{\alpha}{360^\circ} = \frac{r}{l}$; küçük olan $r$ kesrin payındadır. $\frac{l}{r}$ yazan $360^\circ$'den büyük açı bulur, bu da imkânsızdır.

> **Dilimin yarıçapını $r$ sanmak:** Açınımdaki dilimin yarıçapı taban yarıçapı değil, ana doğrudur. Taban yarıçapı dilimin yayından ($2\pi r$) bulunur.

> **Yanal alanla yüzey alanını karıştırmak:** "Yüzey alanı" ya da "tüm alan" sorulduysa tabanı ($\pi r^2$) ekle; "yanal alan" sorulduysa ekleme.

> **Yanlış kenar etrafında döndürmek:** Dik üçgen hangi dik kenarı etrafında dönüyorsa o kenar yüksekliktir. Kenarları karıştıran, başka bir koninin alanını bulur.

## Kendini dene

### Soru 1
Taban yarıçapı 7 cm ve ana doğrusu 25 cm olan bir dik dairesel koninin yüksekliği kaç cm'dir?

A) 7
B) 18
C) 24
D) 25
E) 32

**Cevap:** C
**Çözüm:** $h^2 = l^2 - r^2 = 625 - 49 = 576$, $h = 24$. $18$ ve $32$ kenarları çıkarıp toplayanın, $25$ ana doğruyu yükseklik sananın cevabıdır.

### Soru 2
Bir koninin açınımında yanal yüz, yarıçapı 9 cm ve merkez açısı $120^\circ$ olan bir daire dilimidir.

Buna göre koninin yüzey alanı kaç cm²'dir?

A) $27\pi$
B) $36\pi$
C) $45\pi$
D) $54\pi$
E) $81\pi$

**Cevap:** B
**Çözüm:** $\frac{r}{9} = \frac{120}{360}$, $r = 3$. Yanal alan $\pi \cdot 3 \cdot 9 = 27\pi$, taban $9\pi$, toplam $36\pi$. $27\pi$ tabanı eklemeyi unutanın, $81\pi$ dilimi tam daire sananın cevabıdır.

### Soru 3
Dik kenarları 5 cm ve 12 cm olan bir dik üçgen önce 12 cm'lik, sonra 5 cm'lik dik kenarı etrafında $360^\circ$ döndürülüyor.

İkinci koninin yanal alanı, birinci koninin yanal alanının kaç katıdır?

A) $\frac{5}{12}$
B) $1$
C) $\frac{12}{5}$
D) $\frac{13}{5}$
E) $\frac{144}{25}$

**Cevap:** C
**Çözüm:** İki konide de ana doğru hipotenüstür: $l = 13$. Birincide $r = 5$, yanal alan $\pi \cdot 5 \cdot 13 = 65\pi$; ikincide $r = 12$, yanal alan $\pi \cdot 12 \cdot 13 = 156\pi$. Oran $\frac{156}{65} = \frac{12}{5}$. $1$, aynı üçgenden aynı koni çıkar sananın; $\frac{5}{12}$, oranı ters kuranın; $\frac{144}{25}$, yanal alanı yarıçapın karesiyle orantılı sananın cevabıdır.

## Özet kartı

- Koni: tepe $T$, taban merkezi $O$; $h = \lvert TO \rvert$, $r$ taban yarıçapı, $l$ ana doğru.
- $l^2 = r^2 + h^2$; eksen kesiti kenarları $l$, $l$, $2r$ olan ikizkenar üçgendir.
- Açınım: yarıçapı $l$, yayı $2\pi r$ olan daire dilimi; $\frac{r}{l} = \frac{\alpha}{360^\circ}$.
- Yanal alan $\pi r l$, yüzey alanı $\pi r l + \pi r^2$.
- Dik üçgen bir dik kenarı etrafında dönerse koni oluşur; o kenar $h$, öbürü $r$ olur.
- Yüzeyde en kısa yol: koniyi aç, iki noktayı doğru parçasıyla birleştir.

## Sonraki adım

Alıştırmaya geç (aşağıdaki düğme). Sonraki ders **Dik Dairesel Konide Hacim**; orada $r$, $h$ ve $l$ arasındaki bu ilişkiyi koninin hacmini bulmak için kullanacaksın.
