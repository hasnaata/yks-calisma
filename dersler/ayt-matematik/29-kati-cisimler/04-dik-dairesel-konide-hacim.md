---
baslik: Dik Dairesel Konide Hacim
ders: ayt-matematik
sure: 20 dk
kaynak: MEBİ Konu Özeti e5b2e1b21f
guncelleme: 2026-12-12
---
# Dik Dairesel Konide Hacim

<div class="giris" dir="rtl" lang="ar">

**الدرس ده عن إيه؟** عن حجم المخروط القائم الدائري (dik dairesel koni): المخروط بياخد كام من الأسطوانة (silindir) اللي ليها نفس القاعدة ونفس الارتفاع.

- هتعرف إن حجم المخروط تلت حجم الأسطوانة دي بالظبط: ٣ مخروطات مليانة مية بتملا أسطوانة واحدة.
- هتتعلم تجيب الارتفاع الأول من الراسم (ana doğru) أو من الفرد (açınım) وبعدين تحسب الحجم.
- هتشوف إن المية اللي مالية نص ارتفاع كباية على شكل مخروط حجمها تُمن الكباية بس، مش النص.

**ليه مهم؟** أسئلة الحجم ولف المثلث حوالين ضلع وملء الأواني بتيجي كتير في AYT.

الدرس قصير، والقاعدة واحدة بس: خد بالك من التلت.

</div>

**Bu dersin sonunda:** yarıçapı ve yüksekliği bilinen ya da ana doğru ve açınımdan bulunabilen bir koninin hacmini hesaplayabilecek, dönen dik üçgenin oluşturduğu konilerin hacimlerini karşılaştırabilecek ve koni biçimli bir kaptaki su hacmini benzerlikle bulabileceksin.

> **AYT'de yeri:** "Taban yarıçapı ve ana doğrusu verilen koninin hacmi kaçtır?", "Dik üçgen bir kenarı etrafında döndürülünce oluşan cismin hacmi kaçtır?" ve "Koni biçimli kaptaki su, silindir biçimli kaba boşaltılırsa su yüksekliği kaç olur?" kalıpları gelir. Çoğu soruda önce bir önceki dersteki $l^2 = r^2 + h^2$ ile yükseklik bulunur.

## Önce hatırla

<details><summary>Konide alandan: Ana doğrusu 17 cm, yüksekliği 15 cm olan koninin yanal alanı kaç cm²'dir?</summary>
$r^2 = 17^2 - 15^2 = 64$, $r = 8$. Yanal alan $\pi r l = \pi \cdot 8 \cdot 17 = 136\pi$ cm². Yanal alanda ana doğru kullanılır; bu derste hacimde ise yükseklik kullanılacak.
</details>

<details><summary>Konide açınımdan: Açınımındaki daire diliminin yarıçapı 9 cm, merkez açısı $240^\circ$ olan koninin taban yarıçapı kaç cm'dir?</summary>
$\frac{r}{l} = \frac{\alpha}{360^\circ}$: $\frac{r}{9} = \frac{240}{360} = \frac{2}{3}$, $r = 6$ cm. Dilimin yarıçapı ana doğrudur.
</details>

## Koninin hacmi

**Örnek.** Taban yarıçapı 6 cm, yüksekliği 5 cm olan silindir biçimli bir kap ile aynı taban ve yükseklikte koni biçimli bir kap var. Koni biçimli kap suyla doldurulup silindire boşaltılıyor. Silindir kaç seferde dolar?

![Solda yarıçapı r, yüksekliği h olan silindir; içinde aynı taban ve yükseklikte sarıya boyalı bir koni. Altında silindir: πr²h, koni: (1/3)·πr²h yazıyor. Sağda üç küçük koni artı işaretleriyle toplanmış: 3 koni dolusu su = 1 silindir dolusu.](gorsel/ayt-matematik/29-04-silindir-koni.svg "Koni, aynı taban ve yükseklikteki silindirin tam içine yerleşir ama onun yalnızca üçte birini doldurur.")

Deney yapılınca silindirin **üç** seferde dolduğu görülür. Silindirin hacmi $\pi \cdot 6^2 \cdot 5 = 180\pi$ cm³ olduğuna göre koninin hacmi

$$V = \frac{180\pi}{3} = 60\pi \text{ cm}^3.$$

**Kural.** Taban yarıçapı $r$, yüksekliği $h$ olan koninin hacmi

$$V = \frac{1}{3} \cdot \text{Taban alanı} \cdot \text{Yükseklik} = \frac{1}{3}\pi r^2 h.$$

Prizma ile piramit arasında hangi ilişki varsa silindir ile koni arasında da o vardır: tabanları ve yükseklikleri eşitse koninin hacmi silindirin hacminin $\frac{1}{3}$'üdür.

> **Arşimet (MÖ 287 – MÖ 212)** antik dünyanın en büyük bilim insanlarından biridir. Suyun kaldırma kuvvetini açıklamış, kürenin yüzey alanının $4\pi r^2$ ve hacminin $\frac{4}{3}\pi r^3$ olduğunu kanıtlamış, $\pi$ sayısının $3\frac{10}{71}$ ile $3\frac{1}{7}$ arasında olduğunu göstermiştir. Küreyi sonraki derste göreceksin.

## Önce yüksekliği bul

**Örnek.** Bir koninin açınımı, yarıçapı 10 cm ve merkez açısı $288^\circ$ olan daire dilimidir. Koninin hacmi kaç cm³'tür?

Hacim formülünde ana doğru değil **yükseklik** var. Önce $r$, sonra $h$ bulunur:

1. $\frac{r}{10} = \frac{288}{360} = \frac{4}{5}$, $r = 8$.
2. $h = \sqrt{l^2 - r^2} = \sqrt{100 - 64} = 6$.
3. $V = \frac{1}{3} \cdot \pi \cdot 8^2 \cdot 6 = 128\pi$ cm³.

**Kural.** Soruda $l$ ya da açınım verildiyse sıra hep aynıdır: açınımdan $r$, Pisagor'dan $h$, sonra $V = \frac{1}{3}\pi r^2 h$.

## Dönen dik üçgenin hacmi

**Örnek.** Dik kenarları 3 cm ve 6 cm olan bir dik üçgen önce 6 cm'lik kenarı, sonra 3 cm'lik kenarı etrafında döndürülüyor. Hangi koninin hacmi daha büyüktür?

![Solda 6'lık dik kenarı etrafında dönen üçgenin oluşturduğu ince uzun koni: r = 3, h = 6, V = 18π. Sağda 3'lük dik kenarı etrafında dönen üçgenin oluşturduğu basık geniş koni: r = 6, h = 3, V = 36π.](gorsel/ayt-matematik/29-04-donel.svg "Aynı üçgen, iki farklı koni. Yarıçap karesiyle girdiği için basık koninin hacmi daha büyük.")

- 6'lık kenar etrafında: $h = 6$, $r = 3$, $V_1 = \frac{1}{3}\pi \cdot 9 \cdot 6 = 18\pi$.
- 3'lük kenar etrafında: $h = 3$, $r = 6$, $V_2 = \frac{1}{3}\pi \cdot 36 \cdot 3 = 36\pi$.

Basık koni iki kat büyüktür; çünkü yarıçap formüle **karesiyle**, yükseklik ise birinci kuvvetiyle girer.

**Kural.** Dik kenarları $a$ ve $b$ olan dik üçgen $a$ kenarı etrafında dönerse $V_a = \frac{1}{3}\pi b^2 a$, $b$ kenarı etrafında dönerse $V_b = \frac{1}{3}\pi a^2 b$ olur. Oranları $\frac{V_a}{V_b} = \frac{b}{a}$'dır: **kısa** kenar etrafında dönünce hacim daha büyüktür. Bir üçgen eksen üzerindeki bir kenarı etrafında dönerse karşı köşeden bu kenara inen dikme ortak taban yarıçapı olur; cismin hacmi, tabanları ortak iki koninin hacimleri toplamıdır.

## Benzer koniler: koni biçimli kaptaki su

**Örnek.** Tepesi aşağıda duran koni biçimli bir kap tamamen dolunca 240 mL su alıyor. Kaba, su yüksekliği kabın yüksekliğinin yarısı olacak kadar su konuluyor. Kapta kaç mL su vardır?

![Tepesi aşağıda koni biçimli kap; ağız yarıçapı r, yüksekliği h. Kabın alt kısmında mavi su, su yüksekliği h/2, su yüzeyinin yarıçapı r/2.](gorsel/ayt-matematik/29-04-benzer.svg "Su da bir konidir ve kapla benzerdir. Yükseklik yarıya inince yarıçap da yarıya iner.")

Su, kabın tepe noktasından başlayan küçük bir konidir. Küçük koni büyük koniyle benzerdir: yüksekliği $\frac{h}{2}$ ise yarıçapı da $\frac{r}{2}$'dir.

$$V_{\text{su}} = \frac{1}{3}\pi \left(\frac{r}{2}\right)^2 \frac{h}{2} = \frac{1}{8} \cdot \frac{1}{3}\pi r^2 h = \frac{240}{8} = 30 \text{ mL}.$$

Yüksekliğin yarısı dolmuş ama hacmin yalnızca sekizde biri dolmuştur. Boş kalan üst kısım (tabanları paralel iki daire olan bu parçaya **kesik koni** denir) $240 - 30 = 210$ mL'dir.

**Kural.** Bir koni tabanına paralel bir düzlemle kesilince tepe tarafında büyük koniye benzer bir koni kalır. Benzerlik oranı $k$ ise (küçük yükseklik / büyük yükseklik):

| Ne? | Oran |
|---|---|
| Yükseklik, yarıçap, ana doğru | $k$ |
| Alanlar | $k^2$ |
| Hacim | $k^3$ |

Kesik koninin hacmi $=$ büyük koninin hacmi $-$ küçük koninin hacmi.

## ÖSYM tuzakları

> **$\frac{1}{3}$'ü unutmak:** $\pi r^2 h$ silindirin hacmidir. Seçeneklerde doğru cevabın 3 katı hep bulunur.

> **Ana doğruyu yükseklik yerine koymak:** Hacimde $h$ kullanılır. Soru $l$ verdiyse önce $h = \sqrt{l^2 - r^2}$ bul.

> **Yarıçapın karesini almamak:** $V = \frac{1}{3}\pi r^2 h$; yarıçapı 2 katına çıkan koninin hacmi 4 katına çıkar, 2 katına değil.

> **Su yüksekliğini hacimle orantılı sanmak:** Koni biçimli kapta yüksekliğin yarısına kadar su varsa kap yarı dolu değildir; tepesi aşağıdaysa su hacmi $\left(\frac{1}{2}\right)^3 = \frac{1}{8}$'idir.

> **Döndürmede kenarları karıştırmak:** Etrafında dönülen kenar yüksekliktir. $a$ ve $b$ yer değiştirince hacim değişir.

## Kendini dene

### Soru 1
Bir koninin taban yarıçapı 2 katına çıkarılıyor, yüksekliği ise yarıya indiriliyor.

Yeni koninin hacmi, ilk koninin hacminin kaç katıdır?

A) $\frac{1}{2}$
B) $1$
C) $2$
D) $4$
E) $8$

**Cevap:** C
**Çözüm:** $V = \frac{1}{3}\pi r^2 h$ olduğundan yeni hacim $\frac{1}{3}\pi (2r)^2 \cdot \frac{h}{2} = 2 \cdot \frac{1}{3}\pi r^2 h$, yani 2 katıdır. $1$, yarıçapın karesini almayıp $2 \cdot \frac{1}{2}$ yapanın; $4$, yükseklikteki değişikliği unutanın; $8$, benzer konilerdeki $k^3$ kuralını burada kullananın cevabıdır.

### Soru 2
Taban yarıçapı 9 cm olan bir koninin yanal alanı $135\pi$ cm²'dir.

Bu koninin hacmi kaç cm³'tür?

A) $135\pi$
B) $324\pi$
C) $405\pi$
D) $432\pi$
E) $972\pi$

**Cevap:** B
**Çözüm:** $\pi \cdot 9 \cdot l = 135\pi$, $l = 15$; $h = \sqrt{225 - 81} = 12$. $V = \frac{1}{3}\pi \cdot 81 \cdot 12 = 324\pi$. $405\pi$, yükseklik yerine ana doğruyu (15) koyanın; $432\pi$, $r$ ile $h$'yi karıştıranın; $972\pi$, $\frac{1}{3}$'ü unutanın cevabıdır.

### Soru 3
Tabanı masada, tepesi yukarıda duran koni biçimli kapalı bir kabın hacmi 270 mL'dir. Kapta, su yüksekliği kabın yüksekliğinin $\frac{1}{3}$'ü olacak kadar su vardır.

Kaptaki su kaç mL'dir?

A) $10$
B) $80$
C) $90$
D) $190$
E) $260$

**Cevap:** D
**Çözüm:** Suyun üstündeki boş kısım, tepe tarafında kalan ve oranı $\frac{2}{3}$ olan benzer bir konidir: hacmi $270 \cdot \frac{8}{27} = 80$ mL. Su, kalan kesik konidir: $270 - 80 = 190$ mL. $80$, boş kısmı su sananın; $90$, hacmi yükseklikle orantılı sananın; $10$, kabı tepesi aşağıda sananın cevabıdır.

## Özet kartı

- $V_{\text{koni}} = \frac{1}{3}\pi r^2 h$: aynı taban ve yükseklikteki silindirin üçte biri.
- Hacimde yükseklik kullanılır; $l$ verildiyse $h = \sqrt{l^2 - r^2}$.
- Açınımdan hacme: $\frac{r}{l} = \frac{\alpha}{360^\circ}$ ile $r$, Pisagor ile $h$, sonra $V$.
- Dik üçgen $a$ kenarı etrafında dönerse $V = \frac{1}{3}\pi b^2 a$; kısa kenar etrafında dönen koni daha büyüktür.
- Benzer konilerde uzunluk oranı $k$ ise hacim oranı $k^3$.
- Kesik koni hacmi $=$ büyük koni $-$ küçük koni.

## Sonraki adım

Alıştırmaya geç (aşağıdaki düğme). Sonraki ders **Kürede Uzunluk, Alan ve Hacim**; orada Arşimet'in küre formüllerini göreceksin ve silindir ile koniyle karşılaştıracaksın.
