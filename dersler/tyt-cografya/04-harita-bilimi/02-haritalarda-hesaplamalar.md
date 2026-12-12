---
baslik: Haritalarda Hesaplamalar
ders: tyt-cografya
sure: 25 dk
kaynak: MEBİ Konu Özeti f4450a1d38
guncelleme: 2026-12-12
---
# Haritalarda Hesaplamalar

<div class="giris" dir="rtl" lang="ar">

**الدرس ده عن إيه؟** عن الحسابات على الخريطة باستخدام ölçek (مقياس الرسم): إزاي تحوّل من سنتيمتر على الورق لكيلومتر في الحقيقة، والعكس.

- هتعرف تحوّل kesir ölçek (المقياس الكسري) لـ çizgi ölçek (المقياس الخطي) والعكس.
- هتحسب gerçek uzunluk (الطول الحقيقي) و harita uzunluğu (الطول على الخريطة) و gerçek alan (المساحة الحقيقية) بقوانين بسيطة.
- هتحسب eğim (الانحدار) بين نقطتين بالنسبة المئوية.

**ليه مهم؟** في TYT بتيجي أسئلة حساب على الخرايط، وأغلب الأخطاء بتيجي من تحويل الوحدات مش من القانون نفسه.

امسك قلم وورقة واحسب الأمثلة معانا خطوة خطوة.

</div>

**Bu dersin sonunda:** ölçeği verilen bir haritada gerçek uzunluğu, harita uzunluğunu, gerçek alanı ve iki nokta arasındaki eğimi birim hatası yapmadan hesaplayabileceksin.

> **TYT'de yeri:** Kesir ölçek ile çizgi ölçek arasında çevirme, gerçek uzunluk ve ölçek bulma, ölçek değişince harita uzunluğunun ya da alanının kaç katına çıktığı ve iki nokta arasındaki yüzde eğim hesabı.

## Önce hatırla

<details><summary>Geçen dersten: 1/50.000 ve 1/500.000 ölçekli haritalardan hangisi büyük ölçeklidir?</summary>
1/50.000. Paydası küçük olan ölçek büyüktür: küçültme az, ayrıntı fazladır.
</details>

<details><summary>Geçen dersten: Bir haritanın ölçeği büyütülürse gerçek uzunluk ve gerçek alan değişir mi?</summary>
Değişmez. Yalnızca haritadaki uzunluk ve alan büyür. Bugünkü hesapların hepsi bu iki dünyayı (harita ve gerçek) ölçekle birbirine bağlar.
</details>

## Önce birimler

Ölçek **santimetre** ile çalışır: $\frac{1}{200.000}$, haritadaki 1 cm'nin gerçekte 200.000 cm olduğunu söyler. Bu yüzden her hesapta önce birimi cm'ye çevir.

| Çevirme | Kural |
|---|---|
| km → cm | $1 \text{ km} = 100.000 \text{ cm}$ (5 sıfır ekle) |
| km → m | $1 \text{ km} = 1.000 \text{ m}$ |
| km² → cm² | $1 \text{ km}^2 = 10.000.000.000 \text{ cm}^2$ (10 sıfır) |

Kısa yol: ölçeğin paydasından **5 sıfır silersen**, haritadaki 1 cm'nin gerçekte kaç km olduğunu bulursun. $\frac{1}{200.000}$ → 1 cm = 2 km; $\frac{1}{3.000.000}$ → 1 cm = 30 km.

## Ölçekleri çevirme

**Kesir ölçek** küçültme oranını kesirle verir ($\frac{1}{200.000}$). **Çizgi (grafik) ölçek** eşit aralıklara bölünmüş bir çizgidir; her aralığın gerçekte kaç km olduğu üstüne yazılır. Sıfırın solundaki bölüm, küçük uzunlukları ölçmek için ayrılmıştır.

![İki çizgi ölçek. Üstteki 1/200.000 ölçeğinden üretilmiş: her 1 cm'lik bölüm 2 km. Alttakinde her 2 cm'lik bölüm 10 km; kesir karşılığı soru işaretiyle bırakılmış.](gorsel/tyt-cografya/04-02-cizgi-olcek.svg "Üstteki kesirden çizgiye, alttaki çizgiden kesire çevirme örneği. Alttaki soru işaretinin yerine ne yazılır? Cevap aşağıda.")

**Kesirden çizgiye:** $\frac{1}{200.000}$ → 1 cm = 200.000 cm = 2 km. Çizgi 1 cm'lik bölümlere ayrılır ve bölümler 2'şer km artarak yazılır: 2, 0, 2, 4, 6, 8 km.

**Çizgiden kesire:** Alttaki ölçekte 2 cm = 10 km. O hâlde 1 cm = 5 km = 500.000 cm. Ölçek $\frac{1}{500.000}$ olur.

## Uzunluk hesapları

**Kuş uçuşu uzaklık**, yükselti ve çukurlar hesaba katılmadan iki nokta arasındaki düz çizgi uzaklığıdır. Haritada iki nokta arasına düz bir çizgi çekilir, bu çizginin uzunluğu bir kâğıt kenarına işaretlenir ve kâğıt çizgi ölçeğin 0 noktasından başlatılarak okunur.

![Adana ile Antakya arasında kesikli düz çizgi ve sol altta 0, 50 ve 100 km yazan çizgi ölçek.](gorsel/tyt-cografya/04-02-kus-ucusu.svg "Kesikli çizgi, çizgi ölçekteki 100 km'lik çubuktan biraz uzun: Adana ile Antakya arası kuş uçuşu yaklaşık 115 km. Karayolu körfezi dolandığı için daha uzundur.")

Karayolu ya da demiryolu dağları, körfezleri dolandığı için kuş uçuşu uzaklıktan **her zaman uzun ya da ona eşittir**.

Üç formül de tek bir ilişkiden çıkar: **gerçek uzunluk = harita uzunluğu × ölçeğin paydası**.

| Aranan | Formül | Dikkat |
|---|---|---|
| Gerçek uzunluk (GU) | $GU = HU \cdot ÖP$ | Sonucu km'ye çevir. |
| Harita uzunluğu (HU) | $HU = \dfrac{GU}{ÖP}$ | GU'yu önce cm'ye çevir. |
| Ölçek | $\dfrac{HU}{GU}$ | İkisi de cm olmalı. |

**Çözümlü örnek 1 (gerçek uzunluk):** 1/400.000 ölçekli haritada M ile N arası 20 cm.

$$GU = 20 \cdot 400.000 = 8.000.000 \text{ cm} = 80 \text{ km}$$

**Çözümlü örnek 2 (harita uzunluğu):** Aralarında 450 km bulunan iki kent 1/3.000.000 ölçekli haritada kaç cm gösterilir?

$$450 \text{ km} = 45.000.000 \text{ cm}, \quad HU = \frac{45.000.000}{3.000.000} = 15 \text{ cm}$$

**Çözümlü örnek 3 (ölçek):** Gerçekte 200 km olan bir akarsu haritada 40 cm.

$$200 \text{ km} = 20.000.000 \text{ cm}, \quad \text{Ölçek} = \frac{40}{20.000.000} = \frac{1}{500.000}$$

### Ölçek değişince harita uzunluğu

Gerçek uzunluk sabit olduğu için harita uzunluğu paydayla **ters orantılıdır**. Payda yarıya inerse (ölçek 2 kat büyürse) haritadaki uzunluk 2 katına çıkar.

**Çözümlü örnek 4:** 1/500.000 ölçekli haritada 6 cm olan yol, 1/250.000 ölçekli haritada kaç cm olur? Gerçek uzunluk $6 \cdot 5 = 30$ km; yeni haritada 1 cm = 2,5 km, yani $30 \div 2{,}5 = 12$ cm. Kısa yol: payda yarıya indi, uzunluk 2 katına çıktı.

## Alan hesabı

Alan iki boyutlu olduğu için ölçeğin paydasının **karesi** kullanılır:

$$\text{Gerçek alan} = \text{Harita alanı} \cdot (\text{ölçeğin paydası})^2$$

Bu hesapla bulunan alan, yer şekillerinin düz bir yüzeye **izdüşümüdür**; yamaçların eğimli yüzeyi hesaba katılmaz.

**Çözümlü örnek 5:** 1/600.000 ölçekli haritada 8 cm² olan göl.

$$8 \cdot (600.000)^2 = 8 \cdot 360.000.000.000 = 2.880.000.000.000 \text{ cm}^2 = 288 \text{ km}^2$$

Daha kısa yol: 1 cm = 6 km, yani 1 cm² = $6 \cdot 6 = 36$ km². $8 \cdot 36 = 288$ km².

![İki kare. 1/400.000 ölçekli haritada 1 cm kenarlı, 1/200.000 ölçekli haritada 2 cm kenarlı; ikisi de gerçekte 16 kilometrekarelik aynı alan.](gorsel/tyt-cografya/04-02-olcek-alan.svg "Ölçek 2 kat büyüdü: kenar 2 katına, harita alanı 4 katına çıktı. Gerçek alan değişmedi.")

Ölçek $n$ kat büyütülürse haritadaki uzunluk $n$ katına, haritadaki alan $n^2$ katına çıkar.

## Eğim hesabı

Eğim, iki nokta arasındaki yükselti farkının yatay uzaklığa oranıdır:

$$\text{Eğim} = \frac{\text{yükselti farkı (m)}}{\text{yatay uzaklık (m)}} \cdot 100 \quad (\text{yüzde, } \%)$$

100 yerine 1.000 ile çarpılırsa eğim **binde** (‰) olarak bulunur.

![K noktası 300 metrede, L noktası 700 metrede; aralarında yatay uzaklık 5 km yani 5.000 m, yükselti farkı 400 m. Eğim yüzde 8.](gorsel/tyt-cografya/04-02-egim.svg "Yükselti farkı ve yatay uzaklık aynı birimde (metre) olmalı. Düşey yön abartıldı; gerçekte yüzde 8 hafif bir yokuştur.")

**Çözümlü örnek 6:** Topoğrafya haritasında K ile L arası yükselti farkı 400 m, gerçek uzaklık 5 km.

$$5 \text{ km} = 5.000 \text{ m}, \quad \text{Eğim} = \frac{400}{5.000} \cdot 100 = \%8$$

Gerçek uzaklık verilmemişse önce harita uzunluğu ve ölçekten bulunur, sonra metreye çevrilir.

## ÖSYM tuzakları

> En sık hata **birim** hatasıdır: km'yi cm'ye çevirmeden ölçeğin paydasına bölmek. Bölmeden önce iki değer de cm olmalı.

> **Alanda paydanın karesi** alınır. 1/300.000 ölçekli haritada 1 cm = 3 km'dir, ama 1 cm² gerçekte 3 değil $3 \cdot 3 =$ **9** km²'dir.

> Ölçek 3 kat büyütülünce harita alanı **3 değil 9** katına çıkar; gerçek alan hiç değişmez.

> Eğim hesabında yatay uzaklık **metreye** çevrilir. 400 m ÷ 5 km işlemi %80 gibi yanlış bir sonuç verir.

> Kuş uçuşu uzaklık karayolu uzaklığından **uzun olamaz**.

## Kendini dene

### Soru 1
1/250.000 ölçekli bir haritada iki köy arasındaki uzaklık 12 cm olarak ölçülmüştür.

Bu iki köy arasındaki kuş uçuşu uzaklık gerçekte kaç km'dir?

A) 3
B) 12
C) 25
D) 30
E) 300

**Cevap:** D
**Çözüm:** $12 \cdot 250.000 = 3.000.000$ cm = 30 km. Kısa yolla 1 cm = 2,5 km, $12 \cdot 2{,}5 = 30$ km. 300, cm'yi km'ye çevirirken bir sıfır eksik silmekten gelir.

### Soru 2
1/500.000 ölçekli bir haritada 6 cm² yer kaplayan bir ormanın gerçek alanı kaç km²'dir?

A) 15
B) 30
C) 150
D) 300
E) 1.500

**Cevap:** C
**Çözüm:** 1 cm = 5 km, yani 1 cm² = 25 km². $6 \cdot 25 = 150$ km². 30, paydanın karesini almayı unutmaktan gelir ($6 \cdot 5$).

### Soru 3
Yatay uzaklıkları 3 km olan iki nokta arasında 240 m yükselti farkı vardır.

Bu iki nokta arasındaki eğim yüzde kaçtır?

A) %0,8
B) %2,4
C) %4
D) %8
E) %80

**Cevap:** D
**Çözüm:** 3 km = 3.000 m. $\frac{240}{3.000} \cdot 100 = \%8$. %80, uzaklığı metreye çevirmeden 240 ÷ 3 işlemini yapmaktan gelir.

## Özet kartı

- Önce birim: 1 km = 100.000 cm = 1.000 m. Paydadan 5 sıfır sil: 1 cm'nin kaç km olduğu çıkar.
- GU = HU × ÖP; HU = GU ÷ ÖP; Ölçek = HU ÷ GU (hepsi cm ile).
- Gerçek alan = harita alanı × (payda)². 1 cm = $a$ km ise 1 cm² = $a^2$ km².
- Ölçek $n$ kat büyürse harita uzunluğu $n$, harita alanı $n^2$ katına çıkar; gerçek değerler sabit.
- Eğim = yükselti farkı ÷ yatay uzaklık × 100 (ikisi de metre); × 1.000 ile binde.
- Kuş uçuşu uzaklık ≤ yol uzaklığı.

## Sonraki adım

Alıştırmaya geç (aşağıdaki düğme). Sonra "Önce birimler" tablosunu ezberden yaz ve her formülle birer örnek kendin kur. Sonraki derste dağları, vadileri ve ovaları haritada **izohipslerle** göstermeyi ve izohips haritasından eğim okumayı öğreneceğiz.
