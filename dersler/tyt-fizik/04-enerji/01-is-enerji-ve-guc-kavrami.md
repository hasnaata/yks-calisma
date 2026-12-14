---
baslik: İş, Enerji ve Güç Kavramı
ders: tyt-fizik
sure: 20 dk
kaynak: MEBİ Konu Özeti 6c7e8d8c4f
guncelleme: 2026-12-13
---
# İş, Enerji ve Güç Kavramı

<div class="giris" dir="rtl" lang="ar">

**الدرس ده عن إيه؟** عن الشغل (iş) والطاقة (enerji) والقدرة (güç) بالمعنى الفيزيائي، واللي مختلف عن معناهم في الكلام العادي.

- هتعرف إمتى القوة بتعمل شغل وإمتى ما بتعملش، وإمتى الشغل بيبقى موجب أو سالب.
- هتتعلم إن الشغل اللي بيتعمل على جسم بيساوي التغيّر في طاقته.
- هتفرّق بين الشغل والقدرة، وتقرا الرسم البياني بتاع القوة والمسافة والرسم البياني بتاع الشغل والزمن.

**ليه مهم؟** في TYT بييجي سؤال "القوة دي عملت شغل ولا لأ؟" كتير، وده أساس كل دروس الطاقة الجاية.

الدرس ٢٠ دقيقة، ولو فهمت إن القوة العمودية على الحركة ما بتعملش شغل هتحل أسئلة كتير من غير حساب.

</div>

**Bu dersin sonunda:** bir kuvvetin iş yapıp yapmadığını ve işin işaretini söyleyebilecek, işi $W = F \cdot \Delta x$ ve kuvvet–yol grafiğinin altındaki alanla, gücü $P = \frac{W}{\Delta t}$ ile hesaplayabileceksin.

> **TYT'de yeri:** Sık gelen kalıplar: "Aşağıdakilerin hangisinde fiziksel anlamda iş yapılır?", sürtünmeli yüzeyde kuvvetlerin yaptığı işlerin işaretleri (I-II-III), kuvvet–yol grafiğinden iş, iş–zaman grafiğinden güç karşılaştırması ve aynı işi farklı sürede yapan iki kişinin ya da makinenin güçleri.

## Önce hatırla

<details><summary>Geçen dersten: 5 kg kütleli bir kutu, sürtünme katsayısı $k = 0{,}2$ olan yatay zeminde yatay bir kuvvetle sabit hızla çekiliyor. Çekme kuvveti kaç N'dir? ($g = 10$ m/s²)</summary>
Sabit hızda net kuvvet sıfırdır; çekme kuvveti sürtünmeye eşittir: $F = F_s = k \cdot m \cdot g = 0{,}2 \cdot 5 \cdot 10 = 10$ N. Bu derste bu iki kuvvetin kutu üzerinde yaptığı işi hesaplayacaksın.
</details>

<details><summary>Geçen dersten: Yatay zeminde sağa doğru kayan bir kutuya etki eden kinetik sürtünme kuvvetinin yönü nedir?</summary>
Kayma yönüne zıttır, yani sola doğrudur. Bu derste yönün neden önemli olduğunu göreceksin: hareketin tersine etki eden kuvvetin yaptığı iş negatiftir.
</details>

## Fiziksel anlamda iş

Saatlerce masa başında soru çözdün; günlük dilde "çok iş yaptım" dersin. Fizikte ise bu sırada kitaba ya da masaya **hiç iş yapmamış** olabilirsin. Duvarı bütün gücünle iten ama yerinden oynatamayan biri de iş yapmaz. Ama yerdeki kitabı alıp rafa koyduğunda iş yaparsın: kitaba bir kuvvet uyguladın ve kitap **kuvvet doğrultusunda** yer değiştirdi.

Fizikte iş yapılması için iki şart birlikte gerekir:

1. Cisme bir **kuvvet** uygulanmalı.
2. Cisim, bu kuvvetin **doğrultusunda** yer değiştirmeli (kuvvetin yola paralel bir bileşeni olmalı).

| Durum | Kuvvet var mı? | Kuvvet doğrultusunda yer değiştirme var mı? | Fiziksel anlamda iş |
|---|---|---|---|
| Duvarı itmek, duvar kıpırdamıyor | Var | Yok | Yapılmaz |
| Halteri başının üstünde sabit tutmak | Var | Yok | Yapılmaz |
| Sandığı iterek yerde kaydırmak | Var | Var | Yapılır |
| Kitabı yerden rafa kaldırmak | Var | Var | Yapılır |
| Sürtünmesiz buzda sabit hızla kayan disk | Yatayda yok | Var | Yapılmaz |

**Örnek.** Bir sandık yatay 20 N'lik kuvvetle, kuvvet yönünde 5 m itiliyor. Kuvvetin yaptığı iş: $W = 20 \cdot 5 = 100$ J.

**Kural:**

$$W = F \cdot \Delta x$$

($W$: iş, joule (J); $F$: kuvvet, N; $\Delta x$: kuvvet doğrultusundaki yer değiştirme, m). $1 \text{ J} = 1 \text{ N} \cdot \text{m}$'dir. İş **skaler** bir büyüklüktür: yönü yoktur ama işareti (+ ya da −) olabilir.

> **Tuzak:** "Çok yoruldum, öyleyse iş yaptım." Yorulmak fiziksel iş ölçütü değildir. Ağır bir çantayı yerinden kıpırdatmadan tutan kişi yorulur ama çantaya iş yapmaz.

## İşin işareti: pozitif, negatif, sıfır

Bir kutu sağa doğru hareket ederken ona üç farklı kuvvet etki etsin:

![Sağa hareket eden kutu. Sağa doğru F1 oku iş büyüktür sıfır, sola doğru F2 oku iş küçüktür sıfır, yukarı doğru F3 oku iş eşittir sıfır olarak etiketli.](gorsel/tyt-fizik/04-01-is-isaretleri.svg "Kuvvetin hareketle aynı yönde, zıt yönde ya da dik olmasına bak: işin işaretini bu belirler.")

| Kuvvetin hareketle ilişkisi | İş | Örnek |
|---|---|---|
| Hareket yönünde ($F_1$) | Pozitif: $W_1 = F_1 \cdot \Delta x$ | Sandığı iten kişinin kuvveti |
| Hareket yönüne zıt ($F_2$) | Negatif: $W_2 = -F_2 \cdot \Delta x$ | Kayan cisme etki eden sürtünme |
| Hareket doğrultusuna dik ($F_3$) | Sıfır: $W_3 = 0$ | Yatay yolda ağırlık ve tepki kuvveti |

**Net iş**, cisme etki eden bütün kuvvetlerin işlerinin toplamıdır; net kuvvetle de bulunur:

$$W_{net} = F_{net} \cdot \Delta x = W_1 + W_2 + W_3$$

**Örnek.** 2 kg kütleli bir kutu, $k = 0{,}2$ olan yatay zeminde yatay 10 N'lik kuvvetle 4 m çekiliyor ($g = 10$ m/s²).

1. Çekme kuvvetinin işi: $W_F = 10 \cdot 4 = 40$ J.
2. Sürtünme kuvveti: $F_s = 0{,}2 \cdot 2 \cdot 10 = 4$ N. İşi: $W_s = -4 \cdot 4 = -16$ J.
3. Ağırlık ve tepki kuvveti harekete diktir: işleri sıfırdır.
4. Net iş: $W_{net} = 40 - 16 = 24$ J. Aynı sonuç: $F_{net} \cdot \Delta x = (10 - 4) \cdot 4 = 24$ J.

Sürtünmenin yaptığı negatif iş boşa gitmez; o kadar enerji **ısıya** dönüşür. Kutuyu uzun süre çektiğinde zeminin ve kutunun alt yüzünün ısınmasının sebebi budur.

> **Tuzak:** Elinde çantayla yatay yolda sabit hızla yürüyorsun. Çantayı tutan kuvvetin yönü yukarı, çantanın hareketi yataydır; kuvvet harekete dik olduğu için çantaya **iş yapmazsın**. Çantayı yerden kaldırırken ya da merdiven çıkarken ise iş yaparsın.

## Eğik kuvvet: yalnızca yola paralel bileşen iş yapar

Bir kızağı ipten çektiğinde ip genellikle yatayla bir açı yapar. Kuvvetin bir kısmı kızağı ileri götürür, bir kısmı yukarı doğru kaldırmaya çalışır. Kızak yukarı kalkmadığı için düşey bileşen iş yapmaz.

![Yatayla 37 derece açı yapan 50 N'lik kuvvet, yatayda 40 N ve düşeyde 30 N'lik iki bileşene ayrılmış. Yatay bileşen iş yapar, düşey bileşen iş yapmaz.](gorsel/tyt-fizik/04-01-egik-kuvvet.svg "Okların uzunluğu ölçeklidir. Kızak yatay gittiği için işi yalnızca yeşil bileşen yapar.")

**Örnek.** 50 N'lik kuvvet yatayla 37° açı yapıyor ve kızak yatayda 10 m yol alıyor ($\cos 37° = 0{,}8$). Yatay bileşen $50 \cdot 0{,}8 = 40$ N'dir. İş: $W = 40 \cdot 10 = 400$ J; 500 J değil.

> **Tuzak:** Eğik kuvvette kuvvetin tamamını yolla çarpmak. Önce kuvvetin yola paralel bileşenini bul, sonra yolla çarp.

## Kuvvet–yol grafiğinde iş

Kuvvet sabit değilse iş, kuvvet–yol grafiğinin altında kalan **alanla** bulunur. Kuvvet sabitken bu alan bir dikdörtgendir ve $F \cdot \Delta x$'e eşittir; değişken kuvvette de aynı fikir geçerlidir.

![Kuvvet–yol grafiği. Kuvvet 0 ile 4 metre arasında 10 N sabit, sonra 6 metrede sıfıra iniyor. Dikdörtgen bölge 40 J, üçgen bölge 10 J.](gorsel/tyt-fizik/04-01-kuvvet-yol.svg "Grafiğin altındaki alanı parçalara ayır: dikdörtgen 10 · 4 = 40 J, üçgen (2 · 10) / 2 = 10 J.")

**Örnek.** Grafikteki kuvvetin 0–6 m arasında yaptığı iş: dikdörtgen $10 \cdot 4 = 40$ J, üçgen $\frac{2 \cdot 10}{2} = 10$ J, toplam **50 J**.

Kuvvet negatif bölgeye geçerse (hareket yönüne zıt etki ederse) yatay eksenin altında kalan alan **negatif iş** olarak çıkarılır.

> **Tuzak:** Üçgen bölgenin alanını $\frac{1}{2}$ ile çarpmayı unutmak ya da en büyük kuvveti bütün yolla çarpmak ($10 \cdot 6 = 60$ J).

## İş ile enerji arasındaki ilişki

Yerdeki kitabı rafa kaldırdığında kitaba iş yaptın; karşılığında kitap enerji kazandı. Durgun bir arabayı ittiğinde ona iş yaparsın ve araba hareket enerjisi kazanır. Sen ise kahvaltıda aldığın besinlerin enerjisinden harcarsın. Bu yüzden **enerji**, en genel anlamıyla **iş yapabilme yeteneğidir**. Enerjinin birimi de işinkiyle aynıdır: joule.

**İş–enerji teoremi:** Bir cisim üzerine yapılan iş, cismin enerjisindeki değişime eşittir.

$$W = \Delta E = E_{son} - E_{ilk}$$

- Cisme pozitif iş yapılırsa enerjisi **artar** (iten kişi sandığa enerji aktarır).
- Negatif iş yapılırsa enerjisi **azalır** (sürtünme kayan cismin enerjisini ısıya dönüştürür).
- Net iş sıfırsa (sabit hızla çekilen kutu gibi) cismin hareket enerjisi değişmez.

| | İş | Enerji |
|---|---|---|
| Ne anlatır? | Kuvvetin enerji aktarması, bir **süreç** | Cismin iş yapabilme yeteneği, bir **durum** |
| Birimi | Joule (J) | Joule (J) |
| Büyüklük türü | Skaler | Skaler |
| İlişki | $W = \Delta E$ | Enerji değişimi yapılan işe eşit |

> **Tuzak:** "Cisim üzerinde iş yapıldıysa cismin enerjisi mutlaka artmıştır." Sürtünme kuvvetinin yaptığı iş negatiftir; kayan cismin hareket enerjisi azalır.

## Güç

İki öğrenci aynı ağırlıktaki kutuları aynı rafa kaldırıyor. Biri 2 saniyede, diğeri 4 saniyede. İkisinin yaptığı iş **aynıdır** (aynı kuvvet, aynı yükseklik). Fark, işi ne kadar hızlı yaptıklarındadır. Fizikte "güçlü olmak", aynı işi daha kısa sürede yapabilmektir.

**Güç**, birim zamanda yapılan iş ya da aktarılan enerjidir:

$$P = \frac{W}{\Delta t} = \frac{\Delta E}{\Delta t}$$

($P$: güç, watt (W); $W$: iş, J; $\Delta t$: süre, s). $1 \text{ W} = 1 \text{ J/s}$, $1 \text{ kW} = 1000$ W. Güç de skaler bir büyüklüktür.

**Örnek.** Bir motor 400 J'lük işi 10 s'de yapıyor: $P = \frac{400}{10} = 40$ W. Başka bir motor aynı işi 20 s'de yapıyor: $P = \frac{400}{20} = 20$ W.

![İş–zaman grafiği. K doğrusu 10 saniyede 400 J'ye, L doğrusu 20 saniyede 400 J'ye ulaşıyor.](gorsel/tyt-fizik/04-01-guc-grafigi.svg "Aynı 400 J'lük işi K 10 s'de, L 20 s'de yapıyor. Doğru ne kadar dikse güç o kadar büyüktür: eğim gücü verir.")

İş–zaman grafiğinde doğrunun **eğimi gücü** verir. Grafikte K'nin eğimi daha büyüktür; K'nin gücü L'ninkinin 2 katıdır.

Cisim kuvvet yönünde hareket ediyorsa $\frac{\Delta x}{\Delta t}$ ortalama hızdır; güç kuvvet ve hızla da yazılabilir:

$$P = \frac{F \cdot \Delta x}{\Delta t} = F \cdot v_{ort}$$

**Örnek.** Bir araç, toplam 1500 N'lik dirence karşı yatay yolda sabit 20 m/s hızla gidiyor. Sabit hızda motorun ileri itme kuvveti dirence eşittir: $P = 1500 \cdot 20 = 30\,000$ W = 30 kW.

| | İş ($W$) | Güç ($P$) |
|---|---|---|
| Ne anlatır? | Ne kadar enerji aktarıldığı | Enerjinin ne kadar **hızlı** aktarıldığı |
| Birimi | Joule (J) | Watt (W) = J/s |
| Süreye bağlı mı? | Hayır | Evet: süre kısalırsa güç artar |
| Aynı kutu, aynı raf, farklı süre | Aynı | Kısa sürede kaldıranın gücü büyük |

> **Tuzak:** Elektrik faturasındaki **kilowattsaat (kWh)** bir güç birimi değil, **enerji** birimidir: 1 kW güçle 1 saat boyunca aktarılan enerjidir. Watt güç, kilowattsaat enerji birimidir.

## ÖSYM tuzakları

> **Harekete dik kuvvet iş yapmaz.** Yatay yolda taşınan çantayı tutan kuvvet, yatay yolda kayan cismin ağırlığı ve tepki kuvveti iş yapmaz.

> **Hareket yoksa iş yoktur.** Duvarı itmek, halteri havada tutmak, çantayı beklerken taşımak: kuvvet büyük olsa da yer değiştirme olmadığı için iş sıfırdır.

> **Sürtünmenin işi negatiftir.** Bu iş kadar enerji ısıya dönüşür; cismin hareket enerjisi azalır.

> **İş süreye bağlı değildir, güç bağlıdır.** Aynı yükü aynı yüksekliğe yavaş çıkaran da hızlı çıkaran da aynı işi yapar; hızlı olanın gücü büyüktür.

> **Grafik okurken:** kuvvet–yol grafiğinde **alan** işi, iş–zaman grafiğinde **eğim** gücü verir.

## Kendini dene

### Soru 1
Bir çocuk, karlı yatay yolda kızağını yatayla 37° açı yapan bir iple 50 N'lik kuvvetle çekiyor ve kızak 10 m yol alıyor. ($\cos 37° = 0{,}8$, $\sin 37° = 0{,}6$)

Çocuğun uyguladığı kuvvetin kızak üzerinde yaptığı iş kaç J'dür?

A) 30
B) 300
C) 400
D) 500
E) 800

**Cevap:** C
**Çözüm:** Kızak yatay gittiği için işi yalnızca kuvvetin yatay bileşeni yapar: $50 \cdot 0{,}8 = 40$ N, $W = 40 \cdot 10 = 400$ J. D, kuvvetin tamamını yolla çarpmaktır; B, düşey bileşeni ($50 \cdot 0{,}6 = 30$ N) kullanmaktır; A, düşey bileşeni iş sanmaktır.

### Soru 2
Bir yolcu, elindeki valizi yere değdirmeden tutarak havalimanının yatay koridorunda sabit hızla yürüyor.

Buna göre,

I. Yolcu valizi tutarken valize bir kuvvet uygular.
II. Yolcunun valizi tutmak için uyguladığı kuvvet valize iş yapar.
III. Valizin ağırlığının yaptığı iş sıfırdır.

yargılarından hangileri doğrudur?

A) Yalnız I
B) Yalnız II
C) I ve II
D) I ve III
E) II ve III

**Cevap:** D
**Çözüm:** Valizin düşmemesi için yolcu yukarı doğru, ağırlığa eşit bir kuvvet uygular (I doğru). Bu kuvvet düşeydir, valizin hareketi yataydır; kuvvet harekete dik olduğu için iş yapmaz (II yanlış). Ağırlık da harekete diktir; işi sıfırdır (III doğru). C, "kuvvet uygulanıyorsa iş yapılır" yanılgısıdır.

### Soru 3
Gücü $1{,}5 \text{ kW}$ olan bir elektrikli su ısıtıcısı $2 \text{ dakika}$ boyunca çalıştırılıyor.

Bu sürede su ısıtıcısının harcadığı elektrik enerjisi kaç kilojoule (kJ)'dür?

A) 0,75
B) 3
C) 90
D) 180
E) 180 000

**Cevap:** D
**Çözüm:** $1{,}5 \text{ kW} = 1500 \text{ W}$ ve $2 \text{ dakika} = 120 \text{ s}$'dir. Harcanan enerji $\Delta E = P \cdot \Delta t = 1500 \cdot 120 = 180\,000 \text{ J} = 180 \text{ kJ}$ olur. $3$, dakikayı saniyeye çevirmemek; $90$, yalnızca $1 \text{ dakika}$ için hesap yapmak; $180\,000$ ise sonucu kilojoule yerine joule cinsinden bırakmaktır.

## Özet kartı

- İş için kuvvet ve kuvvet doğrultusunda yer değiştirme birlikte gerekir: $W = F \cdot \Delta x$, birimi joule, skaler.
- Hareket yönündeki kuvvetin işi pozitif, zıt yöndekinin negatif, dik olanın sıfırdır. Eğik kuvvette yalnızca yola paralel bileşen iş yapar.
- Sürtünmenin işi negatiftir; o kadar enerji ısıya dönüşür. $W_{net} = F_{net} \cdot \Delta x$.
- Kuvvet–yol grafiğinin altındaki alan işi verir.
- Enerji iş yapabilme yeteneğidir; iş–enerji teoremi: $W = \Delta E$.
- Güç birim zamanda yapılan iştir: $P = \frac{W}{\Delta t} = F \cdot v_{ort}$, birimi watt. İş–zaman grafiğinin eğimi gücü verir; kWh enerji birimidir.

## Sonraki adım

Alıştırmaya geç (aşağıdaki düğme). Sonraki derste **enerjinin türleri** var: hareket enerjisi ve potansiyel enerji. Bu derste "cisim enerji kazanır" dediğimiz her durumun hangi enerji türüne karşılık geldiğini orada göreceksin.
