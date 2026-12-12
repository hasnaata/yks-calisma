---
baslik: Dik Dairesel Silindirde Uzunluk ve Alan
ders: ayt-matematik
sure: 25 dk
kaynak: MEBİ Konu Özeti 208eb80afd
guncelleme: 2026-12-12
---
# Dik Dairesel Silindirde Uzunluk ve Alan

<div class="giris" dir="rtl" lang="ar">

**الدرس ده عن إيه؟** عن الأسطوانة الدائرية القائمة (dik dairesel silindir)، الشكل اللي بتشوفه في علبة الكانز والبرطمان وعمود الإنارة.

- هتعرف عناصرها: القاعدتين (taban)، المحور (eksen)، الارتفاع (yükseklik) ونصف القطر (yarıçap).
- هتشوف إن المستطيل لما يلف ٣٦٠ درجة حوالين ضلع من أضلاعه بيعمل أسطوانة، وإن القطع بمستوى عمودي على القاعدة بيدّي مستطيل وبمستوى موازي ليها بيدّي دايرة.
- هتفرد الأسطوانة (açınım) وتحسب مساحة السطح الجانبي (yanal yüzey alanı) والمساحة الكلية (tüm yüzey alanı)، وكمان أقصر طريق على سطحها.

**ليه مهم؟** أسئلة المجسمات في AYT بتبدأ من هنا، والقوانين دي هتحتاجها في الحجم والمخروط بعد كده.

لو فهمت الفرد كويس، كل القوانين هتطلع لوحدها من غير حفظ.

</div>

**Bu dersin sonunda:** dik dairesel silindirin elemanlarını tanıyıp kesitlerini söyleyebilecek, açınımından yanal yüzey alanını ve tüm yüzey alanını hesaplayabileceksin.

> **AYT'de yeri:** Katı cisimler sorularında silindir sık gelir. Kalıplar: "Yarıçapı ve yüksekliği verilen silindirin yüzey alanı kaçtır?", "Dikdörtgen bir kenarı etrafında döndürülürse oluşan cismin alanı nedir?", "Dikdörtgen bir karton kıvrılıp silindir yapılıyor" ve "Yanal yüzeyde A'dan B'ye en kısa yol kaç birimdir?". Hepsi açınım fikrine dayanır.

## Önce hatırla

<details><summary>Dairenin alanından: Yarıçapı 6 cm olan bir dairenin alanı kaç cm²'dir?</summary>
Dairenin alanı $\pi r^2$: $\pi \cdot 6^2 = 36\pi$ cm². Çapı (12) formüle yazan $144\pi$ bulur; formüldeki $r$ her zaman yarıçaptır.
</details>

<details><summary>Dairenin çevresinden: Çevresi $10\pi$ cm olan bir dairenin alanı kaç cm²'dir?</summary>
Çevre $2\pi r = 10\pi$ ise $r = 5$ cm. Alan $\pi \cdot 5^2 = 25\pi$ cm². Bu derste taban çevresinden yarıçapa geçmeyi sık yapacaksın.
</details>

## Silindirik yüzey ve silindir

Uzayda bir düzlem, bu düzlemde kapalı bir $k$ eğrisi (örneğin bir çember) ve düzleme paralel **olmayan** bir $d$ doğrusu düşün. $k$ eğrisini kesen ve $d$'ye paralel olan bütün doğruların oluşturduğu yüzeye **silindirik yüzey** denir.

- $k$ eğrisi: silindirik yüzeyin **dayanak eğrisi**.
- $d$'ye paralel bu doğruların her biri: silindirik yüzeyin **ana doğrusu**.

Silindirik yüzey ile bu yüzeyi kesen **paralel iki düzlemin** sınırladığı cisme **silindir** denir. Düzlemlerle oluşan iki kesitin her biri silindirin **tabanıdır**.

- Ana doğrular tabana dikse silindir **dik silindirdir**.
- Tabanları daire olan dik silindire **dik dairesel silindir** denir.

Bundan sonra "silindir" dediğimizde dik dairesel silindiri kastediyoruz.

![Dik dairesel silindir. Üst taban açık mavi; iki tabanın merkezi O₁ ve O₂, bunları birleştiren mavi kesikli çizgi eksen. Üst tabanda merkezden kenara kırmızı r yarıçapı. Solda iki uçlu okla h yüksekliği. Ön yüzde tabanları birleştiren yeşil dikey çizgi ana doğru olarak işaretli.](gorsel/ayt-matematik/29-01-elemanlar.svg "Yeşil ana doğru ile eksen paraleldir ve ikisinin uzunluğu da h'dir.")

| Eleman | Tanım |
|---|---|
| Taban | Birbirine eş, paralel iki daire; yarıçapı $r$ |
| Eksen | İki tabanın merkezinden ($O_1$, $O_2$) geçen doğru |
| Yükseklik $h$ | İki taban arasındaki uzaklık |
| Ana doğru parçası | Yanal yüzeyde iki tabanı birleştiren dik doğru parçası; uzunluğu $h$ |

Dik silindirde ana doğru parçasının uzunluğu yüksekliğe **eşittir**; çünkü ana doğrular tabana diktir.

## Dönel silindir: dikdörtgeni döndürmek

**Örnek.** Kenarları $3$ cm ve $5$ cm olan bir dikdörtgen, $5$ cm'lik kenarı etrafında $360^\circ$ döndürülüyor.

![Açık mavi dikdörtgen: dikey kenarı dönme ekseni üzerinde, eni 3 (r), boyu 5 (h). Eksenin tepesinde kırmızı 360° dönme oku. Dikdörtgenin dönerken taradığı silindir gri kesikli çizgiyle gösterilmiş.](gorsel/ayt-matematik/29-01-donel.svg "Eksen üzerindeki kenar silindirin yüksekliği, eksene dik kenar taban yarıçapı olur.")

Eksen üzerinde duran $5$ cm'lik kenar yerinde kalır: bu **yüksekliktir**, $h = 5$. Eksene dik olan $3$ cm'lik kenar dönerken bir daire tarar: bu **yarıçaptır**, $r = 3$. Karşı kenar ise yanal yüzeyi oluşturur.

Aynı dikdörtgen $3$ cm'lik kenarı etrafında döndürülseydi $h = 3$, $r = 5$ olan, daha basık bir silindir çıkardı.

**Kural.** Bir dikdörtgensel bölge bir kenarı etrafında $360^\circ$ döndürülünce dik dairesel silindir oluşur; bu yüzden dik dairesel silindire **dönel silindir** de denir. Dönme ekseni olan kenar $h$, ona dik kenar $r$ olur.

## Silindirin kesitleri

![İki silindir yan yana. Solda tabana dik ve eksenden geçen düzlemin oluşturduğu sarı dikdörtgen kesit, kenarları 2r ve h. Sağda tabana paralel düzlemin oluşturduğu yeşil daire kesit, yarıçapı r.](gorsel/ayt-matematik/29-01-kesitler.svg "Düzlem tabana dikse kesit dikdörtgen, tabana paralelse taban dairesine eş bir daire olur.")

**Örnek 1.** Yarıçapı $3$ cm, yüksekliği $8$ cm olan silindiri eksenden geçen ve tabana dik bir düzlemle kesersek kesit, kenarları $2r = 6$ ve $h = 8$ olan bir dikdörtgendir. Buna **eksen kesiti** denir.

Bu dikdörtgenin köşegeni, silindirin içine sığan en uzun doğru parçasıdır:

$$\sqrt{6^2 + 8^2} = \sqrt{100} = 10 \text{ cm}$$

Yani bu silindir biçimli kutuya $10$ cm'lik bir çubuk eğik olarak sığar, $11$ cm'lik sığmaz.

**Örnek 2.** Aynı silindiri tabana paralel bir düzlemle kesersek kesit, yarıçapı $3$ cm olan bir dairedir; alanı $9\pi$ cm². Düzlem hangi yükseklikten geçerse geçsin kesit taban dairesine eştir.

**Örnek 3.** Yarıçapı $5$ cm, yüksekliği $12$ cm olan bir silindir, tabana dik ve eksenden $3$ cm uzaklıktaki bir düzlemle kesiliyor. Kesit yine dikdörtgendir; bir kenarı $h = 12$, öbür kenarı taban dairesindeki bir **kiriştir**. Merkezden kirişe dik uzaklık $3$, yarıçap $5$ olduğundan kirişin yarısı $\sqrt{5^2 - 3^2} = 4$, kiriş $8$ cm. Kesit alanı $8 \cdot 12 = 96$ cm².

**Kural.**

| Kesen düzlem | Kesit | Boyutlar |
|---|---|---|
| Tabana dik, eksenden geçen | Dikdörtgen (eksen kesiti) | $2r$ ve $h$ |
| Tabana dik, eksenden $d$ uzakta | Dikdörtgen | $2\sqrt{r^2 - d^2}$ ve $h$ |
| Tabana paralel | Daire | yarıçap $r$ |

## Açınım: yanal yüzey alanı ve tüm yüzey alanı

Bir konserve kutusunun etiketini dikey bir çizgi boyunca kesip açtığını düşün: etiket bir **dikdörtgen** olur. Silindirin açınımı, bu dikdörtgen ile iki eş taban dairesinden oluşur.

![Silindirin açınımı. Ortada açık mavi dikdörtgen, eni 2πr (taban çevresi), boyu h; içinde yanal yüz, alanı 2πr · h yazıyor. Dikdörtgenin üst ve alt kenarına değen, yarıçapı r olan iki yeşil daire.](gorsel/ayt-matematik/29-01-acinim.svg "Dikdörtgenin bir kenarı yüksekliğe, ona dik kenar taban çevresine eşittir: kenar, tabanın etrafına sarılır.")

**Örnek.** Yarıçapı $4$ cm, yüksekliği $10$ cm olan silindirin alanlarını bulalım.

- Açınımdaki dikdörtgenin kenarları: taban çevresi $2\pi \cdot 4 = 8\pi$ ve yükseklik $10$.
- Yanal yüzey alanı: $8\pi \cdot 10 = 80\pi$ cm².
- Bir taban alanı: $\pi \cdot 4^2 = 16\pi$ cm²; iki taban $32\pi$ cm².
- Tüm yüzey alanı: $80\pi + 32\pi = 112\pi$ cm².

**Kural.** Yarıçapı $r$, yüksekliği $h$ olan silindirde:

| Ad | Formül |
|---|---|
| Taban alanı (TA) | $\pi r^2$ |
| Yanal yüzey alanı (YA) | taban çevresi $\cdot$ yükseklik $= 2\pi r h$ |
| Tüm yüzey alanı (SA) | $\text{YA} + 2\,\text{TA} = 2\pi r h + 2\pi r^2$ |

Tüm yüzey alanı $2\pi r(h + r)$ diye de yazılabilir. Eksen kesitinin alanı $2rh$ olduğundan yanal yüzey alanı, eksen kesitinin alanının $\pi$ katıdır.

**Örnek 2 (açınımdan silindire).** Kenarları $12\pi$ cm ve $7$ cm olan bir dikdörtgen karton, $12\pi$ cm'lik kenarı tabanın çevresi olacak biçimde kıvrılıp yanal yüz yapılıyor. $2\pi r = 12\pi$ ise $r = 6$ cm, $h = 7$ cm. İki tabanı kapatmak için $2 \cdot 36\pi = 72\pi$ cm² daha karton gerekir.

## Yanal yüzeyde en kısa yol

**Örnek.** Taban çevresi $24$ cm, yüksekliği $5$ cm olan bir silindirin alt tabanında $A$ noktası, üst tabanında $A$'nın tam karşısında (çapın öbür ucunun üstünde) $B$ noktası var. Bir karınca yanal yüzey üzerinden $A$'dan $B$'ye gidecek. En kısa yol kaç cm'dir?

![Solda silindir: alt tabanın önünde A, üst tabanın arkasında B; aralarında yanal yüzeyi saran kırmızı yol. Sağda yanal yüzün yarısının açınımı: eni 12 (çevrenin yarısı), boyu 5 olan dikdörtgen; A sol alt, B sağ üst köşede, aralarındaki kırmızı köşegen 13.](gorsel/ayt-matematik/29-01-en-kisa-yol.svg "Yüzey açılınca eğri yol bir doğru parçasına döner; düzlemde en kısa yol doğru parçasıdır.")

Yanal yüzeyi açınca $A$ ile $B$ arasında yatayda çevrenin **yarısı** ($12$ cm), dikeyde yükseklik ($5$ cm) kalır. En kısa yol bu dik üçgenin hipotenüsüdür:

$$\sqrt{12^2 + 5^2} = \sqrt{169} = 13 \text{ cm}$$

**Kural.** Yanal yüzeydeki en kısa yol için yüzeyi aç ve iki nokta arasındaki doğru parçasını Pisagor ile bul. Yatay uzaklık, iki noktanın arasındaki **yayın** uzunluğudur (tam karşı noktalar için çevrenin yarısı).

## ÖSYM tuzakları

> **Tüm alana tek taban eklemek:** Kapalı silindirde iki taban vardır: $\text{SA} = 2\pi r h + 2\pi r^2$. Yalnızca soru "üstü açık" (bardak, kova) ya da "alt yüzü yere oturan" diyorsa bir taban çıkar.

> **Çapı yarıçap sanmak:** Soru çapı ya da eksen kesitinin enini veriyorsa önce ikiye böl. Eksen kesitinin kenarları $2r$ ve $h$'dir.

> **Döndürmede $r$ ile $h$'yi karıştırmak:** Eksen üzerindeki kenar yükseklik olur. Kenarları $a$ ve $b$ olan dikdörtgende iki döndürmenin yanal alanları eşittir ($2\pi ab$), ama tüm yüzey alanları farklıdır.

> **Açınımda yanlış kenarı çevre almak:** Dikdörtgenin hangi kenarı tabanın etrafına sarılıyorsa o kenar $2\pi r$'dir. Öbür kenar yüksekliktir.

> **En kısa yolda tam çevreyi almak:** Tam karşı noktalar arasında yatay uzaklık çevrenin yarısıdır, tamamı değil.

## Kendini dene

### Soru 1
Taban yarıçapı $2$ cm, yüksekliği $7$ cm olan kapalı bir silindirin tüm yüzey alanı kaç cm²'dir?

A) $32\pi$
B) $36\pi$
C) $40\pi$
D) $44\pi$
E) $56\pi$

**Cevap:** B
**Çözüm:** Yanal alan $2\pi \cdot 2 \cdot 7 = 28\pi$, iki taban $2 \cdot 4\pi = 8\pi$; toplam $36\pi$. Tek taban ekleyen $32\pi$, yanal alanı $2\pi r h$ yerine $4\pi r h$ alan $56\pi$ bulur.

### Soru 2
Kenarları $4$ cm ve $6$ cm olan bir dikdörtgen, $4$ cm'lik kenarı etrafında $360^\circ$ döndürülüyor. Oluşan silindirin tüm yüzey alanı kaç cm²'dir?

A) $48\pi$
B) $80\pi$
C) $96\pi$
D) $120\pi$
E) $144\pi$

**Cevap:** D
**Çözüm:** Eksen üzerindeki kenar yüksekliktir: $h = 4$, $r = 6$. Alan $2\pi \cdot 6 \cdot 4 + 2\pi \cdot 36 = 48\pi + 72\pi = 120\pi$. $r$ ile $h$'yi karıştıran $48\pi + 32\pi = 80\pi$, yalnızca yanal alanı alan $48\pi$ bulur.

### Soru 3
Bir silindirin yanal yüzeyinin açınımı bir karedir. Buna göre silindirin taban yarıçapının yüksekliğine oranı $\frac{r}{h}$ kaçtır?

A) $\frac{1}{4\pi}$
B) $\frac{1}{2\pi}$
C) $\frac{1}{\pi}$
D) $\frac{\pi}{2}$
E) $2\pi$

**Cevap:** B
**Çözüm:** Açınımdaki dikdörtgenin kenarları $2\pi r$ ve $h$; kare ise $2\pi r = h$, yani $\frac{r}{h} = \frac{1}{2\pi}$. Çevreyi $\pi r$ alan $\frac{1}{\pi}$, oranı ters kuran $2\pi$ bulur.

## Özet kartı

- Dik dairesel silindir: iki eş, paralel taban dairesi; eksen tabanların merkezlerinden geçer; ana doğru parçası $= h$.
- Dikdörtgen bir kenarı etrafında $360^\circ$ dönünce silindir olur: eksendeki kenar $h$, öbürü $r$.
- Tabana dik kesit dikdörtgen (eksen kesiti $2r \times h$), tabana paralel kesit yarıçapı $r$ olan dairedir.
- Açınım: kenarları $2\pi r$ ve $h$ olan dikdörtgen + iki daire.
- $\text{YA} = 2\pi r h$, $\text{TA} = \pi r^2$, $\text{SA} = 2\pi r h + 2\pi r^2$.
- Yanal yüzeyde en kısa yol: yüzeyi aç, Pisagor uygula.

## Sonraki adım

Alıştırmaya geç (aşağıdaki düğme). Sonraki ders **Dik Dairesel Silindirde Hacim**: taban alanı $\pi r^2$'yi yükseklikle çarparak silindirin ne kadar su alacağını bulacaksın.
