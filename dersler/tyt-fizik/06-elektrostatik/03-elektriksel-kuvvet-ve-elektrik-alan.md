---
baslik: Elektriksel Kuvvet ve Elektrik Alan
ders: tyt-fizik
sure: 20 dk
kaynak: "MEBİ Konu Özeti c65005211a"
guncelleme: 2026-12-13
---
# Elektriksel Kuvvet ve Elektrik Alan

<div class="giris" dir="rtl" lang="ar">

**الدرس ده عن إيه؟** الشحنات بتشدّ وبتزقّ بعض من غير ما تلمس. النهارده هنعرف القوة دي بتكبر وبتصغر إزاي.

- هتعرف قانون كولوم (Coulomb yasası): القوة بتزيد مع الشحنة وبتقل بسرعة لما المسافة تبعد.
- هتفهم المجال الكهربائي (elektrik alan) حوالين الشحنة، واتجاهه بيبقى رايح فين.
- هتتعلم تقرا خطوط المجال (elektrik alan çizgileri): بتطلع منين وبتدخل فين وليه عمرها ما تتقاطع.

**ليه مهم؟** أسئلة TYT هنا نِسَب ورسومات أكتر من حسابات طويلة، ولو فهمت الفكرة هتحلها بسرعة.

الدرس ٢٠ دقيقة، وكله مبني على اللي اتعلمته عن الشحنات قبل كده.

</div>

**Bu dersin sonunda:** iki yük arasındaki kuvvetin ve bir noktadaki elektrik alanın, yük ya da uzaklık değişince kaç katına çıktığını bulabilecek, elektrik alan çizgilerinden yüklerin işaretini ve büyüklüğünü okuyabileceksin.

> **TYT'de yeri:** Üç kalıp gelir: (1) "yük 2 katına, uzaklık yarıya inerse kuvvet ne olur?" gibi oran soruları, (2) bir noktadaki elektrik alanın yönü ve oraya konan yüke etkiyen kuvvet, (3) elektrik alan çizgisi şekli verilip yüklerin işareti ve büyüklüğü üzerine I-II-III yargıları.

## Önce hatırla

<details><summary>Geçen dersten: Pozitif yüklü küçük bir bilye, nötr ve içi boş bir metal kürenin iç yüzeyine dokundurulup çıkarılıyor. Bilyenin son yükü ne olur?</summary>
<b>Sıfır.</b> İç yüzeye dokunan cisim kürenin bir parçası gibi olur ve yükün tamamı kürenin dış yüzeyine geçer. Yük dış yüzeye kaçar, çünkü aynı cins yükler birbirini <b>iter</b>. Bugün bu itmenin büyüklüğünü ölçeceksin.
</details>

<details><summary>Geçen dersten: Negatif yüklü bir metal küre toprağa bağlanınca ne akar, hangi yöne?</summary>
Fazla <b>elektronlar küreden toprağa</b> gider ve küre nötr olur. Protonlar hiç hareket etmez. Elektronlar birbirini ittiği için birbirinden uzaklaşabildikleri en uzak yere, toprağa kaçarlar.
</details>

## 1. Coulomb yasası: yükler birbirine kuvvet uygular

Kazağına sürttüğün bir balonu duvara tuttuğunda balon duvara yapışır. Saçına sürttüğün iki balonu iplerinden yan yana sarkıtırsan birbirinden uzaklaşırlar. İki balon birbirine **dokunmadan** kuvvet uygular. Yüklü cisimler arasındaki bu kuvvete **elektriksel kuvvet** denir.

![Üç satırda yan yana ikişer yük. Üstte iki artı yük, ortada iki eksi yük: oklar dışarı doğru, iter. Altta artı ve eksi yük: oklar birbirine doğru, çeker. Her satırda iki ok aynı uzunlukta.](gorsel/tyt-fizik/06-03-kuvvet-yonleri.svg "Aynı işaretli yükler iter, zıt işaretli yükler çeker. İki cisme etki eden kuvvetler eşit büyüklükte ve zıt yönlüdür.")

- **Aynı işaretli** yükler birbirini **iter**, **zıt işaretli** yükler birbirini **çeker**.
- Kuvvet, iki yükü birleştiren doğru üzerindedir.
- İki cismin birbirine uyguladığı kuvvetler **etki–tepki** çiftidir: büyüklükleri **eşit**, yönleri **zıttır**, farklı cisimlere etki ederler. Yükü büyük olan cisim daha büyük kuvvet uygulamaz.
- Elektriksel kuvvet **temas gerektirmez**; kütle çekimi gibi uzaktan etki eder.

Fransız bilim insanı Charles Coulomb 1785'te bu kuvvetin büyüklüğünü ölçtü ve şu kuralı buldu:

$$F = k \cdot \frac{q_1 \cdot q_2}{d^2}$$

| Sembol | Anlamı | SI birimi |
|---|---|---|
| $F$ | Elektriksel kuvvetin büyüklüğü | newton (N) |
| $q_1$, $q_2$ | Cisimlerin yük miktarları | coulomb (C) |
| $d$ | Yüklerin merkezleri arasındaki uzaklık | metre (m) |
| $k$ | Coulomb sabiti, $k \approx 9 \cdot 10^{9}$ | $\text{N} \cdot \text{m}^2/\text{C}^2$ |

Formülde yüklerin büyüklüğü kullanılır; itme mi çekme mi olduğunu işaretlere bakarak ayrıca söylersin.

**Örnek 1.** $q_1 = 2 \cdot 10^{-6}$ C ve $q_2 = 4 \cdot 10^{-6}$ C yüklü iki küçük küre arasındaki uzaklık $30$ cm'dir. Kürelerin birbirine uyguladığı kuvvet kaç newtondur?

**Çözüm.**

1. Uzaklığı metreye çevir: $d = 0{,}3$ m, $d^2 = 0{,}09$ m².
2. $F = 9 \cdot 10^{9} \cdot \frac{2 \cdot 10^{-6} \cdot 4 \cdot 10^{-6}}{0{,}09} = 9 \cdot 10^{9} \cdot \frac{8 \cdot 10^{-12}}{9 \cdot 10^{-2}} = 0{,}8$ N.
3. İki yük de pozitif, kuvvet **itme** kuvvetidir. Her iki küreye de $0{,}8$ N etki eder.

**Uzaklığın karesi.** TYT'de çoğu soru sayı değil **oran** sorar. Uzaklık 2 katına çıkınca kuvvet $2^2 = 4$'te birine, 3 katına çıkınca $3^2 = 9$'da birine düşer.

![Yatay eksende uzaklık d, 2d, 3d; düşey eksende kuvvet. Eğri hızla azalıyor: d'de F, 2d'de F bölü 4, 3d'de F bölü 9 noktaları işaretli.](gorsel/tyt-fizik/06-03-ters-kare.svg "Uzaklık 2 katına çıkınca kuvvet yarıya değil, dörtte birine iner. Eğri doğru değildir.")

**Örnek 2.** Aralarında $d$ uzaklığı bulunan iki yük birbirine $F$ büyüklüğünde kuvvet uyguluyor. Yüklerden biri 3 katına çıkarılıp uzaklık $2d$ yapılırsa kuvvet ne olur?

**Çözüm.** Pay 3 katına çıkar, payda $2^2 = 4$ katına çıkar: $F' = F \cdot \frac{3}{4} = \frac{3F}{4}$.

| Elektriksel kuvvet neye bağlıdır? | Neye bağlı değildir? |
|---|---|
| Yüklerin büyüklüğüne (çarpımla doğru orantılı) | Cisimlerin kütlesine |
| Aradaki uzaklığa (karesiyle ters orantılı) | Hangi cismin yükünün büyük olduğuna (iki cisme etki eden kuvvet eşittir) |
| Ortama (formüldeki $k$ havadaki değerdir) | Cisimlerin iletken ya da yalıtkan olmasına |

> **Tuzak:** "+4q yüklü cisim, +q yüklü cisme daha büyük kuvvet uygular" demek. Kuvvetler etki–tepki çiftidir, ikisine de **aynı** büyüklükte kuvvet etki eder.

> **Tuzak:** Uzaklık 2 katına çıkınca kuvveti yarıya indirmek. Uzaklığın **karesi** paydadadır: kuvvet $\frac{F}{4}$ olur.

## 2. Elektrik alan

Dünya'nın çevresinde bir **çekim alanı** vardır: bu bölgeye giren her kütleye Dünya'ya doğru bir kuvvet etki eder. Yüklü bir cismin çevresinde de benzer bir bölge oluşur. Bu bölgeye giren yüklü cisimlere itme ya da çekme kuvveti etki eder. Yüklü cismin çevresinde kuvvet uyguladığı bu bölgeye **elektrik alan** denir.

Bir noktadaki alanı ölçmek için oraya çok küçük, **pozitif** bir **deneme yükü** ($+q_0$) koyarsın ve ona etki eden kuvvete bakarsın. **Elektrik alan, birim pozitif yük başına düşen kuvvettir:**

$$E = \frac{F}{q_0}$$

Kuvvet Coulomb yasasından gelir: $F = k \cdot \frac{q \cdot q_0}{d^2}$. Bunu $q_0$'a bölünce deneme yükü sadeleşir:

$$E = k \cdot \frac{q}{d^2}$$

Burada $q$ alanı oluşturan yük, $d$ bu yükten noktaya olan uzaklıktır. Elektrik alanın birimi **N/C** (newton bölü coulomb), sembolü $\vec{E}$'dir. Elektrik alan **vektörel** bir büyüklüktür: büyüklüğü ve yönü vardır.

**Yönü.** Alanın yönü, o noktaya konan **pozitif** deneme yüküne etki eden kuvvetin yönüdür.

- **Pozitif** yükün alanı yükten **dışarı** doğrudur (+q₀ itilir).
- **Negatif** yükün alanı yüke **doğrudur** (+q₀ çekilir).

![Üstte +q yükü; d uzaklıktaki noktada sağa doğru E oku, 2d uzaklıktaki noktada dört kat kısa E bölü 4 oku, yükten dışarı. Altta −q yükü; aynı noktalarda oklar yüke doğru.](gorsel/tyt-fizik/06-03-alan-yonu.svg "Uzaklık 2 katına çıkınca alan dörtte birine iner. Alan pozitif yükten dışarı, negatif yüke doğrudur.")

**Örnek 3.** $q = 4 \cdot 10^{-6}$ C yüklü bir küreden $0{,}2$ m uzaktaki P noktasında elektrik alan kaç N/C'dir? P noktasına $q_0 = 2 \cdot 10^{-6}$ C yük konursa ona kaç N kuvvet etki eder?

**Çözüm.**

1. $E = 9 \cdot 10^{9} \cdot \frac{4 \cdot 10^{-6}}{0{,}04} = 9 \cdot 10^{5}$ N/C, yönü küreden dışarı.
2. $F = q_0 \cdot E = 2 \cdot 10^{-6} \cdot 9 \cdot 10^{5} = 1{,}8$ N.
3. P'ye aynı büyüklükte **negatif** yük konsaydı kuvvet yine $1{,}8$ N olurdu, ama yönü alana **zıt**, yani küreye doğru olurdu.

| Kavram | Elektriksel kuvvet ($F$) | Elektrik alan ($E$) |
|---|---|---|
| Ne anlatır? | İki yükün birbirine uyguladığı itme ya da çekme | Bir noktanın, oraya konacak yüke ne kadar kuvvet uygulatacağı |
| Formül | $F = k \cdot \frac{q_1 \cdot q_2}{d^2}$ | $E = k \cdot \frac{q}{d^2}$ |
| Birim | N | N/C |
| Kaç yük gerekir? | İki yük | Tek yük yeter; noktada yük olması gerekmez |
| Vektörel mi? | Evet | Evet |

| Bir noktadaki elektrik alan neye bağlıdır? | Neye bağlı değildir? |
|---|---|
| Alanı oluşturan yükün büyüklüğüne ve işaretine | O noktaya konan deneme yükünün büyüklüğüne ve işaretine |
| Yükten olan uzaklığa (karesiyle ters orantılı) | Noktada yük olup olmamasına |

**Kütle çekim alanı ile karşılaştır.** Kütle çekim alanında kuvvet her zaman **çekme**dir ve kuvvet hissetmek için **kütle** gerekir. Elektrik alanda kuvvet **itme ya da çekme** olabilir ve kuvvet hissetmek için **yük** gerekir. Nötr bir cisme bir yükün elektrik alanı kuvvet uygulamaz.

**Birden fazla yük.** Bir noktada iki yükün alanı varsa, alanlar vektör olarak toplanır. Aralarında $2d$ uzaklık bulunan iki $+q$ yükünün tam ortasında, iki alan eşit büyüklükte ve zıt yönlüdür: **net alan sıfırdır**. $+q$ ile $-q$ yükünün tam ortasında ise iki alan da $-q$'ya doğrudur ve toplanır: net alan $2 \cdot k \cdot \frac{q}{d^2}$ olur.

> **Tuzak:** "P noktasına daha büyük bir yük konursa P'deki alan büyür" demek. Büyük yüke daha büyük **kuvvet** etki eder, ama $E = \frac{F}{q_0}$ oranı değişmez. Alan, yalnızca alanı **oluşturan** yüke ve uzaklığa bağlıdır.

> **Tuzak:** Negatif yüke etki eden kuvveti alan yönünde sanmak. Pozitif yüke etki eden kuvvet alan **yönünde**, negatif yüke etki eden kuvvet alana **zıt** yöndedir.

## 3. Elektrik alan çizgileri

Alanı görmek mümkün değildir. Bu yüzden fizikçiler onu çizgilerle **modeller**. Bu çizgiler gerçekte yoktur, ama alanın yönünü ve şiddetini bir bakışta gösterir. Çizginin her noktadaki yönü, o noktadaki alanın yönüdür.

![Solda ortada pozitif yük, sekiz düz çizgi oklarıyla yükten dışarı doğru. Sağda negatif yük, sekiz düz çizgi oklarıyla yüke doğru.](gorsel/tyt-fizik/06-03-alan-cizgileri.svg "Pozitif yükte çizgiler yükten çıkar ve sonsuza gider. Negatif yükte çizgiler sonsuzdan gelip yükte biter.")

Çizgi modelinin kuralları:

1. Çizgiler **pozitif yükten çıkar**, **negatif yükte biter**. Yalnız bir yük varsa çizgilerin öbür ucu sonsuzdadır.
2. Çizgilerin **sık** olduğu yerde alan **büyük**, seyrek olduğu yerde küçüktür. Yükün yakınında çizgiler sıktır.
3. Bir yükten çıkan ya da ona giren çizgi **sayısı**, yük miktarıyla **doğru orantılıdır**: $2q$'dan, $q$'dan çıkanın 2 katı çizgi çıkar.
4. Çizgiler yüklerin dışında **hiçbir noktada kesişmez**. Kesişseydi o noktada alanın iki ayrı yönü olurdu; bu mümkün değildir.
5. Çizgiler, çıktıkları ya da girdikleri yüklü iletkenin yüzeyine **diktir**.

![Solda eşit büyüklükte +q ve −q: bütün çizgiler +q'dan çıkıp eğrilerek −q'ya giriyor. Sağda +2q ve −q: +2q'dan iki kat çizgi çıkıyor; yarısı −q'ya giriyor, kalanı sonsuza gidiyor.](gorsel/tyt-fizik/06-03-yuk-ciftleri.svg "Zıt yüklerde çizgiler pozitiften negatife gider. +2q'dan çıkan çizgilerin yalnız yarısı −q'ya ulaşır; çizgi sayısı yükle orantılıdır.")

Yük çiftlerinin çizgilerini okumak:

| Yük çifti | Çizgiler | Arada ne olur? |
|---|---|---|
| İki pozitif yük | İkisinden de **dışarı** yayılır, birbirinden uzaklaşır | Aralarında alanın sıfır olduğu bir nokta vardır; yükler birbirini iter |
| İki negatif yük | Dışarıdan gelip ikisine de **girer** | Aralarında alanın sıfır olduğu bir nokta vardır; yükler birbirini iter |
| Pozitif ve negatif | Pozitiften çıkıp negatife **girer** | Aradaki çizgiler sıktır; yükler birbirini çeker |

**Şekilden yük okumak.** Bir soruda çizgi şekli verildiğinde sırayla bak: (1) Oklar yükten çıkıyorsa yük pozitif, giriyorsa negatiftir. (2) Hangi yüke daha çok çizgi bağlıysa onun yük miktarı büyüktür. (3) İşaretler zıtsa yükler çeker, aynıysa iter.

> **Tuzak:** Elektrik alan çizgilerini cismin izlediği **yol** sanmak. Çizgi yalnızca alanın yönünü gösterir; serbest bırakılan bir yük her zaman çizgi üzerinde hareket etmek zorunda değildir.

## ÖSYM tuzakları

> **Büyük yük, büyük kuvvet sanmak.** İki yükün birbirine uyguladığı kuvvetler eşit büyüklükte ve zıt yönlüdür; yük miktarları farklı olsa da.

> **Karenin unutulması.** Uzaklık 2 katına çıkınca kuvvet de alan da 4'te birine iner, yarıya değil.

> **Alanı deneme yüküne bağlamak.** Bir noktadaki elektrik alan, oraya konan yüke bağlı değildir; yalnızca alanı oluşturan yüke ve uzaklığa bağlıdır.

> **Negatif yükte yön.** Negatif yüke etki eden kuvvet alan yönünde değil, alana zıt yöndedir.

> **Dokunmadan sonra kuvvet.** Kürelere dokunma yaptırılıp eski yerlerine konursa önce yeni yükleri bul (geçen ders), sonra Coulomb yasasını uygula. İşaret değişirse çekme itmeye dönebilir.

> **Çizgilerin kesişmesi.** Elektrik alan çizgileri hiçbir zaman kesişmez; çizgi sayısı yükle orantılıdır.

## Kendini dene

### Soru 1
Aralarında $d$ uzaklığı bulunan iki noktasal yük birbirine $F$ büyüklüğünde kuvvet uyguluyor. Yüklerden biri 2 katına çıkarılıp yükler arasındaki uzaklık $\frac{d}{2}$ yapılıyor.

Yeni kuvvetin büyüklüğü kaç $F$ olur?

A) $1$
B) $2$
C) $4$
D) $8$
E) $16$

**Cevap:** D
**Çözüm:** Yük 2 katına çıkınca kuvvet 2 katına çıkar. Uzaklık yarıya inince payda $\left(\frac{1}{2}\right)^2 = \frac{1}{4}$ katına iner, kuvvet 4 katına çıkar. Toplam: $2 \cdot 4 = 8F$. B, yalnızca yükün etkisini almaktır. C, ya yalnızca uzaklığın etkisini almak ya da uzaklığın karesini unutup $2 \cdot 2$ hesaplamaktır. E, yükün etkisini de kare almaktır.

### Soru 2
Havada bulunan $q_1 = +4 \cdot 10^{-6}\text{ C}$ ve $q_2 = -8 \cdot 10^{-6}\text{ C}$ yüklü iki noktasal cisim arasındaki uzaklık $40\text{ cm}$'dir.

Cisimlerin birbirine uyguladığı elektriksel kuvvetin büyüklüğü kaç newtondur? ($k = 9 \cdot 10^{9}\text{ N}\cdot\text{m}^2/\text{C}^2$)

A) 0,72
B) 1,8
C) 7,2
D) 18
E) 180

**Cevap:** B
**Çözüm:** Uzaklığı metreye çevirelim: $d = 40\text{ cm} = 0{,}4\text{ m}$ ve $d^2 = 0{,}16\text{ m}^2$. Coulomb yasasından $F = k \cdot \frac{|q_1| \cdot |q_2|}{d^2} = 9 \cdot 10^9 \cdot \frac{4 \cdot 10^{-6} \cdot 8 \cdot 10^{-6}}{0{,}16} = \frac{0{,}288}{0{,}16} = 1{,}8\text{ N}$ bulunur. $0{,}72$, uzaklığın karesini almadan $0{,}4$'e bölmek; $7{,}2$, $0{,}4^2$ yerine $0{,}04$ almak; $18$ ve $180$ ise üs hesabında basamak kaymaktır.

### Soru 3
Elektrik alan çizgileriyle ilgili,

I. Pozitif yükten çıkar, negatif yükte biter.
II. Çizgilerin sık olduğu bölgede elektrik alan daha büyüktür.
III. İki yük arasında iki çizgi bir noktada kesişebilir.

yargılarından hangileri doğrudur?

A) Yalnız I
B) Yalnız II
C) I ve II
D) I ve III
E) I, II ve III

**Cevap:** C
**Çözüm:** I ve II çizgi modelinin temel kurallarıdır. III yanlıştır: iki çizgi kesişseydi o noktada alanın iki farklı yönü olurdu; bir noktada alanın tek yönü vardır. III'ü içeren seçenekler bu kuralı unutmaktır.

## Özet kartı

- Aynı işaretli yükler **iter**, zıt işaretliler **çeker**; iki cisme etki eden kuvvetler **eşit büyüklükte, zıt yönlüdür** (etki–tepki).
- **Coulomb yasası:** $F = k \cdot \frac{q_1 \cdot q_2}{d^2}$, $k \approx 9 \cdot 10^{9}$ N·m²/C². Uzaklık 2 katı → kuvvet $\frac{1}{4}$.
- **Elektrik alan:** birim pozitif yük başına kuvvet, $E = \frac{F}{q_0} = k \cdot \frac{q}{d^2}$, birimi N/C, vektörel.
- Alan pozitif yükten **dışarı**, negatif yüke **doğru**. Pozitif yüke kuvvet alan yönünde, negatif yüke alana zıt.
- Bir noktadaki alan, oraya konan yüke **bağlı değildir**; alanı oluşturan yüke ve uzaklığa bağlıdır.
- **Alan çizgileri:** +'dan çıkar, −'de biter; sık yerde alan büyük; sayısı yükle orantılı; asla kesişmez; iletken yüzeye diktir.

## Sonraki adım

Alıştırmaya geç (aşağıdaki düğme). 12 soruda oran ile kuvvet bulmayı, dokunma sonrası kuvveti, bir doğru üzerindeki yüklerde net kuvveti, grafikten alan okumayı ve alan çizgisi şekillerini yorumlamayı çalışacaksın. Böylece Elektrostatik ünitesi tamamlanır; sıradaki ünite yüklerin hareketiyle oluşan **elektrik akımıdır**.
