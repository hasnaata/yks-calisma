---
baslik: Verim ve Enerji Kaynakları
ders: tyt-fizik
sure: 20 dk
kaynak: MEBİ Konu Özeti 4acfd255ce
guncelleme: 2026-12-01
---
# Verim ve Enerji Kaynakları

<div class="giris" dir="rtl" lang="ar">

**الدرس ده عن إيه؟** عن الكفاءة (verim): قد إيه من الطاقة اللي بنديها للجهاز بيتحول فعلًا للشغل اللي إحنا عايزينه، وعن مصادر الطاقة (enerji kaynakları).

- هتعرف تحسب الكفاءة من الطاقة أو من القدرة (güç)، وليه عمرها ما توصل ١٠٠٪.
- هتفرّق بين المصادر المتجددة (yenilenebilir) والغير متجددة (yenilenemez).
- هتحفظ تحولات الطاقة في المحطات زي السد (hidroelektrik) وطاقة الرياح (rüzgâr enerjisi).

**ليه مهم؟** في TYT بييجي سؤال حساب كفاءة بسيط، وسؤال أحكام I-II-III عن مصادر الطاقة.

الدرس ٢٠ دقيقة، وأغلبه فهم مش حفظ، فركّز على "ليه".

</div>

**Bu dersin sonunda:** bir makinenin verimini enerji ya da güç değerlerinden hesaplayabilecek, enerji kaynaklarını yenilenebilir ve yenilenemez olarak ayırıp santrallerdeki enerji dönüşümlerini sırasıyla yazabileceksin.

> **TYT'de yeri:** Sık gelen kalıplar: verilen ve faydalı enerjiden (ya da güçten) yüzde verim hesabı, verimi bilinen makinenin harcadığı ya da boşa giden enerjiyi bulma, bir grafikten verim okuma, "verim %100 olabilir mi?" türü I-II-III yargıları, enerji kaynaklarını sınıflandırma, santrallerde enerji dönüşümünün sırası.

## Önce hatırla

<details><summary>Geçen dersten: Sürtünmesiz bir ortamda 2 kg kütleli bir taş 5 m yükseklikten serbest bırakılıyor. Taş yere çarpmadan hemen önce kinetik enerjisi kaç J'dür? ($g = 10$ m/s²)</summary>
Sürtünme yoksa mekanik enerji korunur. Başta yalnızca potansiyel enerji vardır: $E_p = m \cdot g \cdot h = 2 \cdot 10 \cdot 5 = 100$ J. Yere çarpmadan önce bu enerjinin tamamı kinetik enerjiye dönüşmüştür: $E_k = 100$ J.
</details>

<details><summary>Geçen dersten: Pürüzlü bir yolda itilip bırakılan kutu bir süre sonra duruyor. Kutunun kinetik enerjisi yok mu oldu?</summary>
Hayır. Sürtünme kuvveti kinetik enerjinin tamamını <b>ısı enerjisine</b> dönüştürdü: kutu ve yol biraz ısındı. Mekanik enerji korunmadı ama <b>toplam enerji korundu</b>. Bu derste bu "kaybolmuş gibi görünen" enerjinin adını koyacağız: istenmeyen enerji.
</details>

## Verim: enerjinin ne kadarı işe yarıyor?

**Örnek.** Bir su ısıtıcısı çalışırken prizden 200 kJ elektrik enerjisi çekiyor. Bu sürede suya geçen ısı 160 kJ'dür. Geri kalan 40 kJ ısıtıcının gövdesini ve çevresindeki havayı ısıtır.

Isıtıcı, aldığı her 100 J'ün 80 J'ünü istediğimiz işe (suyu ısıtmaya) harcıyor:

$$\text{Verim} = \frac{160}{200} \cdot 100 = \%80$$

Boşa giden 40 kJ yok olmadı; enerji korunur. Yalnızca **bizim istemediğimiz** bir biçime (çevreye yayılan ısıya) dönüştü.

**Kural:** Bir makineye verilen enerjinin ne kadarının istenen işe dönüştüğünü gösteren orana **verim** denir.

$$\text{Verim} = \frac{\text{Faydalı iş (alınan enerji)}}{\text{Harcanan enerji (verilen enerji)}} \cdot 100$$

- Faydalı iş ve harcanan enerji **aynı birimle** yazılır (ikisi de J ya da ikisi de kJ); verimin birimi yoktur, yüzde ile söylenir.
- Harcanan enerji = Faydalı iş + İstenmeyen (kayıp) enerji.
- Gerçek makinelerde sürtünme hep vardır ve enerjinin bir kısmı hep ısıya, sese dönüşür. Bu yüzden **verim %100 olamaz**; %100'den büyük hiç olamaz (makine aldığından fazlasını veremez).

![Üç yatay çubuk. Her birine 100 J enerji veriliyor. Flamanlı ampulde 10 J ışık, 90 J istenmeyen enerji; benzinli arabada 25 J hareket, 75 J istenmeyen; elektrikli arabada 45 J hareket, 55 J istenmeyen.](gorsel/tyt-fizik/04-04-enerji-akisi.svg "Yeşil kısım işe yarayan enerji, kırmızı kısım çoğu ısı olan istenmeyen enerji. Yeşil kısmın uzunluğu doğrudan yüzde verimi verir.")

Günlük örnekler: flamanlı ampul elektrik enerjisinin yalnızca yaklaşık %10'unu ışığa çevirir, kalanını ısı olarak yayar (bu yüzden dokunulamayacak kadar ısınır). LED ampulün verimi çok daha yüksektir. Benzinli arabalarda verim yaklaşık %25, elektrikli arabalarda yaklaşık %45'tir.

| Verim neye bağlıdır? | Neye bağlı değildir? |
|---|---|
| Verilen enerjinin **ne kadarının** faydalı işe dönüştüğüne (oran) | Makineye verilen enerjinin **miktarına** tek başına |
| Sürtünme, ısınma, ses gibi kayıpların büyüklüğüne | Makinenin büyüklüğüne ya da gücüne tek başına |
| Makinenin yapısına, bakımına (yağlanmış dişli daha az kayıp verir) | Makinenin ne kadar süre çalıştığına |

> **Tuzak:** "Daha çok iş yapan makinenin verimi daha yüksektir." Yanlış. 600 J alıp 360 J iş yapan makinenin verimi %60; 300 J alıp 240 J iş yapanınki %80'dir. Az iş yapan daha verimli olabilir. Verim **oran**dır, miktar değildir.

### Güç ile verim

**Örnek.** Bir inşaat vincinin motoru 2000 W elektrik gücü çekiyor. Vinç 300 kg kütleli bir yükü 10 saniyede sabit hızla 4 m yukarı çıkarıyor. Vincin verimi yüzde kaçtır? ($g = 10$ m/s²)

1. Faydalı iş: yük sabit hızla kaldırıldığı için yapılan iş yükün kazandığı potansiyel enerjidir: $W = m \cdot g \cdot h = 300 \cdot 10 \cdot 4 = 12\,000$ J.
2. Harcanan enerji: $E = P \cdot t = 2000 \cdot 10 = 20\,000$ J.
3. Verim: $\frac{12\,000}{20\,000} \cdot 100 = \%60$.

Aynı sonucu güçlerle de bulursun: faydalı güç $\frac{12\,000}{10} = 1200$ W, harcanan güç 2000 W, oran yine %60.

**Kural:** Süre aynı olduğu için verim güçlerin oranıyla da hesaplanır:

$$\text{Verim} = \frac{P_{\text{faydalı}}}{P_{\text{harcanan}}} \cdot 100$$

($P$: güç, W; harcanan enerji $E = P \cdot t$, J)

> **Tuzak:** Vincin "gücü" verildiğinde bu çoğu zaman **harcadığı** (çektiği) güçtür. Kaldırma işini harcanan enerjiyle karıştırma: hangisi motora giren, hangisi yüke aktarılan, önce onu ayır.

### Art arda bağlı makineler

**Örnek.** Bir termik santral yakıttaki kimyasal enerjinin %40'ını elektriğe çeviriyor. Elektrik evlere taşınırken hatlarda %10'u ısıya dönüşüyor (hattın verimi %90). Yakıttaki her 100 J'ün kaçı evlere ulaşır?

Santralden $100 \cdot 0{,}40 = 40$ J çıkar; hattan $40 \cdot 0{,}90 = 36$ J geçer. Toplam verim %36'dır.

**Kural:** Enerji art arda birkaç makineden geçiyorsa toplam verim, verimlerin (ondalık olarak) **çarpımıdır**: $0{,}40 \cdot 0{,}90 = 0{,}36$. Toplam verim, zincirdeki en düşük verimden bile küçüktür. Verimler toplanmaz, ortalaması da alınmaz.

| Kavram | Ne söyler? | Örnek |
|---|---|---|
| **Enerjinin korunumu** | Toplam enerji hiçbir zaman yok olmaz, yoktan da var olmaz | Isıtıcıya giren 200 kJ = 160 kJ (su) + 40 kJ (çevre) |
| **Verim** | Bu enerjinin ne kadarının **istenen** biçime geçtiği | 160 kJ / 200 kJ = %80 |

İki fikir çelişmez: enerji %100 korunur, ama işimize yarayan kısmı %100'den azdır.

## Enerji verimliliği ve enerji tasarrufu

Bu iki terim sık karıştırılır.

| | **Enerji verimliliği** | **Enerji tasarrufu** |
|---|---|---|
| Ne demek? | Üretimi ve konforu **azaltmadan** daha az enerji harcamak | Gereksiz kullanımı **azaltmak** |
| Nasıl? | Isı yalıtımı, ısıcam pencere, verimi yüksek beyaz eşya, LED lamba, sensörlü musluk, geri dönüşüm | Boş odada ışığı kapatmak, cihazı beklemede bırakmamak |
| Ortak amaç | Daha az kaynak tüketmek, daha az atık ve kirlilik | |

Evlerde elektrik faturasının en büyük payı buzdolabı ve aydınlatmaya aittir. Bu yüzden verimi yüksek bir buzdolabı ve LED lambalar, tasarrufa en çok katkı yapan değişikliklerdir.

## Enerji kaynakları

Bir kaynağı "yenilenebilir" yapan şey, kullandığımız hızda doğada **yeniden oluşabilmesidir**. Kömürün, petrolün oluşması milyonlarca yıl sürer; biz onu birkaç yüz yılda tüketiyoruz. Güneş ise her gün yeniden doğar, rüzgâr yeniden eser.

![Kavram haritası. Enerji kaynakları ikiye ayrılır. Yenilenemez: fosil yakıtlar ve nükleer enerji. Yenilenebilir: güneş, rüzgâr, hidroelektrik; jeotermal, dalga, gelgit; biyokütle, hidrojen.](gorsel/tyt-fizik/04-04-kaynaklar.svg "Kırmızılar bir kez kullanılınca biter; yeşiller doğada sürekli yenilenir. Nükleer enerji fosil yakıt değildir ama yenilenemez gruptadır.")

### Yenilenemez kaynaklar

- **Fosil yakıtlar (kömür, petrol, doğal gaz):** Milyonlarca yılda oluşur, bir kez yakılınca biter. Santral kurmak görece ucuzdur ve yakıta erişmek kolaydır; fakat yanarken hava kirliliğine ve sera gazına yol açar, insan sağlığına zarar verir. Termik santralde dönüşüm: kimyasal enerji → ısı → buharın kinetik enerjisi → türbinin kinetik enerjisi → elektrik.
- **Nükleer enerji:** Uranyum gibi büyük çekirdeklerin parçalanması (fisyon) ya da küçük çekirdeklerin birleşmesi (füzyon) ile açığa çıkan çok büyük enerjidir. Kurulumu pahalı ve zordur; önlem alınmazsa radyoaktif atık ve kaza riski çevreye zarar verir. Nükleer santralde dönüşüm:

$$\text{Nükleer} \rightarrow \text{Isı} \rightarrow \text{Buharın kinetik} \rightarrow \text{Türbinin kinetik} \rightarrow \text{Elektrik}$$

### Yenilenebilir kaynaklar

**Örnek (hidroelektrik).** Bir barajda her saniye 2000 kg su, şekildeki gibi 30 m aşağıdaki türbinlere iniyor. Santral her saniye 480 kJ elektrik enerjisi üretiyor. Santralin verimi nedir? ($g = 10$ m/s²)

![Baraj kesiti. Baraj gölünün yüzeyi türbinden 30 m yüksekte. Su, baraj gövdesinin içinden geçen eğik bir boruyla aşağıdaki türbine iniyor.](gorsel/tyt-fizik/04-04-baraj.svg "Su yüzeyi ile türbin arasındaki 30 m'lik yükseklik farkı, suyun potansiyel enerjisini belirler.")

Her saniye suyun kaybettiği potansiyel enerji: $E_p = m \cdot g \cdot h = 2000 \cdot 10 \cdot 30 = 600\,000$ J $= 600$ kJ. Verim: $\frac{480}{600} \cdot 100 = \%80$.

Su, potansiyel enerjisini önce kendi kinetik enerjisine, sonra türbinin dönme enerjisine verir; türbine bağlı jeneratör de elektrik üretir.

| Kaynak | Santraldeki enerji dönüşümü | Bilmen gereken |
|---|---|---|
| **Hidroelektrik** | Suyun potansiyel → suyun kinetik → türbinin kinetik → elektrik | Yatırımı pahalı, çevreye zararı az |
| **Güneş** | Işık → elektrik (güneş paneli) | Güneşteki enerji, hidrojen çekirdeklerinin birleşmesiyle (füzyon) oluşur; mevsime, bölgeye ve saate göre değişir |
| **Rüzgâr** | Rüzgârın kinetik → türbinin kinetik → elektrik | Yatırımı pahalı; çevreye başlıca olumsuz etkisi gürültüdür; bölgeye göre değişir |
| **Jeotermal** | Yer altındaki sıcak su ve buharın ısısı → kinetik → elektrik | Hava durumundan bağımsız, sürekli; yalnızca belirli bölgelerde |
| **Dalga** | Dalgaların kinetik → türbinin kinetik → elektrik | Yatırımı pahalı; kıyıya, deniz trafiğine zarar verebilir |
| **Gelgit** | Suyun yükselip alçalması → türbinin kinetik → elektrik | Gelgiti Ay'ın çekim kuvveti oluşturur |
| **Biyokütle** | Bitki ve hayvan atıklarındaki kimyasal enerji → yakıt | Biyodizel (yağlı tohumlardan), biyoetanol (şekerli bitkilerin fermantasyonundan), biyogaz (hayvan atıklarından, çoğu metan) |
| **Hidrojen** | Yakıtın kimyasal enerjisi → hareket ya da elektrik | Sudan elektrolizle elde edilir; yanınca kirletmez |

![Yeşil bir tarlada sıra sıra rüzgâr türbinleri; önde gökyüzüne doğru uzanan yüksek gerilim hatları ve demir direkler.](gorsel/tyt-fizik/04-04-ruzgar-santrali.jpg "Rüzgâr türbinleri rüzgârın kinetik enerjisini elektriğe çevirir; elektrik bu hatlarla taşınırken bir kısmı ısıya dönüşür. Görsel: Diliff, CC BY-SA 3.0.")

Yenilenebilir kaynakların ortak üstünlüğü tükenmemeleri ve çevreyi az kirletmeleridir. Ortak zayıflıkları çoğunun **bölgeye ve hava koşullarına** bağlı olması ve kurulumlarının pahalı olabilmesidir.

## ÖSYM tuzakları

> **"Kayıp enerji yok olur."** Yanlış. Enerji korunur; "kayıp" denen kısım ısı, ses gibi istenmeyen biçimlere dönüşür.

> **"Sürtünme çok azaltılırsa verim %100 olur."** Yanlış. Kayıplar azalır, verim artar ama gerçek bir makinede hiçbir zaman %100 olmaz.

> **Verimi yüksek makine daha çok iş yapar mı?** Tek başına söylenemez; verilen enerjiye de bakmak gerekir. Verim bir orandır.

> **Art arda makinelerde verimleri toplamak ya da ortalamasını almak.** Toplam verim çarpımdır: %50 ve %80 verimli iki makine art arda %40 verim verir.

> **Nükleer enerjiyi fosil yakıt sanmak** ya da **jeotermal enerjiyi hava durumuna bağlı sanmak.** Nükleer yenilenemez ama fosil değildir; jeotermal yer altının ısısını kullanır, güneşe ve rüzgâra bağlı değildir.

> **Hidroelektrik santralde dönüşümü kinetikten başlatmak.** İlk enerji, yüksekte duran suyun **potansiyel** enerjisidir.

## Kendini dene

### Soru 1
Gücü 2000 W olan bir elektrikli ısıtıcı 100 saniye çalıştırılıyor. Bu sürede ısıtıcıdaki suya 150 kJ ısı geçiyor.

Isıtıcının verimi yüzde kaçtır?

A) 25
B) 50
C) 75
D) 80
E) 133

**Cevap:** C
**Çözüm:** Harcanan enerji $E = P \cdot t = 2000 \cdot 100 = 200\,000$ J $= 200$ kJ. Verim $= \frac{150}{200} \cdot 100 = \%75$. A, boşa giden kısmın oranıdır ($\frac{50}{200}$); E, oranı ters kurmaktır ($\frac{200}{150}$); verim %100'ü geçemeyeceği için E zaten olamaz.

### Soru 2
I. Kömür
II. Jeotermal enerji
III. Uranyum (nükleer enerji)

kaynaklarından hangileri yenilenebilir enerji kaynağıdır?

A) Yalnız I
B) Yalnız II
C) I ve II
D) II ve III
E) I, II ve III

**Cevap:** B
**Çözüm:** Jeotermal enerji yer altındaki ısıdan gelir ve sürekli yenilenir (II). Kömür fosil yakıttır, oluşması milyonlarca yıl sürer (I yenilenemez). Uranyum bir kez kullanılınca biten nükleer yakıttır (III yenilenemez). D'yi seçen, "fosil değil" ile "yenilenebilir"i karıştırmıştır.

### Soru 3
Verimi %50 olan K makinesine ve verimi %80 olan L makinesine eşit miktarda enerji veriliyor.

Buna göre,

I. L, K'den daha fazla faydalı iş yapar.
II. K'de istenmeyen enerjiye dönüşen miktar L'dekinden fazladır.
III. İkisi eşit faydalı iş yapacak olsaydı K'ye daha az enerji vermek gerekirdi.

yargılarından hangileri doğrudur?

A) Yalnız I
B) Yalnız II
C) I ve II
D) I ve III
E) II ve III

**Cevap:** C
**Çözüm:** İkisine de 100 J verildiğini düşün: K 50 J iş yapar, 50 J boşa gider; L 80 J iş yapar, 20 J boşa gider. I ve II doğrudur. Eşit iş, örneğin 40 J için K'ye 80 J, L'ye 50 J vermek gerekir; verimi düşük olan K'ye **daha fazla** enerji gerekir (III yanlış).

## Özet kartı

- Verim $= \frac{\text{faydalı iş}}{\text{harcanan enerji}} \cdot 100$; aynı birimler, sonuç yüzde. Güçlerle de yazılır: $\frac{P_{\text{faydalı}}}{P_{\text{harcanan}}} \cdot 100$.
- Harcanan = faydalı + istenmeyen. Enerji korunur; istenmeyen kısım çoğunlukla ısıya dönüşür.
- Sürtünme yüzünden verim **hiçbir zaman %100 olamaz**. Verim bir orandır; çok iş yapan makine verimli olmak zorunda değildir.
- Art arda makinelerde toplam verim, verimlerin **çarpımıdır**.
- Yenilenemez: fosil yakıtlar (kömür, petrol, doğal gaz) ve nükleer. Yenilenebilir: güneş, rüzgâr, hidroelektrik, jeotermal, dalga, gelgit, biyokütle, hidrojen.
- Hidroelektrik: potansiyel → kinetik → türbin → elektrik. Nükleer: nükleer → ısı → buhar → türbin → elektrik.

## Sonraki adım

Alıştırmaya geç (aşağıdaki düğme). Sonraki ünite: **Isı ve Sıcaklık**. Bu derste "istenmeyen enerji" diye geçtiğimiz ısının ne olduğunu ve sıcaklıktan farkını orada göreceksin.
