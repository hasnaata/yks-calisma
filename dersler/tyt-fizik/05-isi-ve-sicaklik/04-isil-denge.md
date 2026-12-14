---
baslik: Isıl Denge
ders: tyt-fizik
sure: 20 dk
kaynak: "MEBİ Konu Özeti 775b6d9fc9"
guncelleme: 2026-12-13
---
# Isıl Denge

<div class="giris" dir="rtl" lang="ar">

**الدرس ده عن إيه؟** لما تحط معلقة ساقعة في كوباية شاي سخن، ليه في الآخر الاتنين بيبقوا بنفس الدرجة؟

- هتعرف يعني إيه الاتزان الحراري (ısıl denge) ودرجة حرارة الاتزان (denge sıcaklığı).
- هتتعلم إن الحرارة اللي الجسم السخن بيديها هي نفسها اللي الجسم الساقع بياخدها.
- هتعرف درجة الاتزان بتقرب من أنهي جسم، ودور السعة الحرارية (ısı sığası) في ده، وإيه اللي بيحصل لما ترمي تلج في المية.

**ليه مهم؟** أسئلة الخلط والاتزان بتيجي في TYT كتير، وأغلبها فهم مش حسابات طويلة.

الدرس ٢٠ دقيقة، ولو مسكت قاعدة واحدة هتحل معظم الأسئلة.

</div>

**Bu dersin sonunda:** iki cisim ısıl dengeye gelirken ısının hangi yönde aktığını söyleyebilecek, $Q_{alınan} = Q_{verilen}$ ile denge sıcaklığını bulabilecek ve denge sıcaklığının hangi cismin ilk sıcaklığına yakın olacağını tahmin edebileceksin.

> **TYT'de yeri:** Üç kalıp gelir: (1) sıcaklıkları farklı iki madde karıştırılınca denge sıcaklığını ya da bir kütleyi bulma, (2) sıcaklık–zaman grafiğinden ya da sayı doğrusundan ısı sığalarını karşılaştırma, (3) "ısı akışı, iç enerji, denge sıcaklığı" üzerine I-II-III yargıları. Buz–su karışımları da bu konunun içindedir.

## Önce hatırla

<details><summary>Geçen dersten: 0 °C'deki bir buz parçasına ısı verilmeye devam ediliyor. Buz erirken sıcaklığı nasıl değişir?</summary>
Değişmez. Saf bir madde hâl değiştirirken aldığı ısıyı tanecikler arasındaki bağları gevşetmek için kullanır; buz tamamen eriyene kadar buz–su karışımı <b>0 °C'de kalır</b>. Bugün bu bilgi, buzlu suyun denge sıcaklığını bulurken çok işine yarayacak.
</details>

<details><summary>Geçen dersten: 0 °C'deki 30 g buzu tamamen eritmek için kaç kalori gerekir? ($L_E = 80$ cal/g) Bu su yeniden donarken ne olur?</summary>
$Q = m \cdot L = 30 \cdot 80 = 2400$ cal. Erime ısısı donma ısısına eşittir ($L_E = L_D$), yani 30 g su 0 °C'de donarken çevresine yine <b>2400 cal verir</b>.
</details>

## 1. Sıcaktan soğuğa: ısıl denge

Kaynar çaya oda sıcaklığındaki bir kaşık koyarsın. Birkaç dakika sonra kaşığın sapı bile ılık olur, çay biraz soğur. Bir süre sonra kaşık ile çay **aynı sıcaklığa** gelir ve artık birinden ötekine ısı geçmez.

Sıcaklıkları farklı iki cisim birbirine dokununca (ısıl temas) ısı **sıcaklığı yüksek olandan düşük olana** akar. Sıcak cisim soğur, soğuk cisim ısınır; aradaki sıcaklık farkı küçülür. Sıcaklıklar eşitlenince ısı akışı durur. Bu duruma **ısıl denge**, o ortak sıcaklığa **denge sıcaklığı** ($T_d$) denir.

![İki panel. Solda ısıca yalıtılmış kapta yan yana sıcak cisim T1 ve soğuk cisim T2, üstte sıcaktan soğuğa ısı oku. Sağda iki cisim de Td sıcaklığında, ısı akışı yok.](gorsel/tyt-fizik/05-04-yalitilmis-kap.svg "Isı yalnızca sıcaklık farkı varken akar. Dengede iki cisim aynı Td sıcaklığındadır ve ısı akışı durur.")

- Isı **veren** cismin iç enerjisi azalır, ısı **alan** cismin iç enerjisi artar.
- Isıca yalıtılmış ortamda cisimler birbirine dokunmasa bile ısı alışverişi olur (ışıma yoluyla); yine dengeye gelirler, yalnızca daha yavaş.
- Sıcaklıkları **eşit** cisimler dokunsa bile aralarında net ısı akışı olmaz.
- Termometre de bu ilkeyle çalışır: ölçtüğü maddeyle ısıl dengeye gelir, sonra kendi sıcaklığını gösterir.

**Neden sıcaklık, iç enerji değil?** Isının yönünü taneciklerin **ortalama** kinetik enerjisi (sıcaklık) belirler, toplam enerji (iç enerji) değil. Bir göldeki suyun iç enerjisi bir bardak sıcak çayınkinden çok büyüktür; yine de çayı göle dökersen ısı çaydan göle akar.

| Isı akışının yönü neye bağlıdır? | Neye bağlı değildir? |
|---|---|
| Yalnızca sıcaklık farkına: sıcaktan soğuğa | Kütleye, hacme, cismin büyüklüğüne |
| | İç enerjiye (toplam enerji) |
| | Öz ısıya ya da ısı sığasına |
| | Maddenin hâline (katı, sıvı) |

> **Tuzak:** "Kütlesi büyük olan cisim küçük olana ısı verir" ya da "iç enerjisi büyük olan ısı verir" seçenekleri yanlıştır. Isı her zaman **sıcaklığı yüksek** olandan akar.

## 2. Alınan ısı = verilen ısı

Isıca yalıtılmış bir kapta enerji dışarı kaçmaz. Sıcak cismin kaybettiği her joule soğuk cisme geçer. Bu yüzden:

$$Q_{alınan} = Q_{verilen}$$

**Örnek 1.** Yalıtılmış bir kapta 80 °C'deki 200 g su ile 20 °C'deki 300 g su karıştırılıyor. Denge sıcaklığı kaç °C'dir? ($c_{su} = 1$ cal/g·°C)

**Çözüm.**

1. Sıcak su ısı verir: $Q_{verilen} = 200 \cdot 1 \cdot (80 - T_d)$.
2. Soğuk su ısı alır: $Q_{alınan} = 300 \cdot 1 \cdot (T_d - 20)$.
3. Eşitle: $200 \cdot (80 - T_d) = 300 \cdot (T_d - 20)$, yani $16000 - 200\,T_d = 300\,T_d - 6000$.
4. $500\,T_d = 22000$, buradan $T_d = 44$ °C.
5. Kontrol: sıcak su $200 \cdot 36 = 7200$ cal verir, soğuk su $300 \cdot 24 = 7200$ cal alır. Eşit.

![Sıcaklık–zaman grafiği. Kırmızı eğri 80 °C'den, mavi eğri 20 °C'den başlıyor; ikisi de zamanla 44 °C'deki yeşil kesikli çizgiye yaklaşıyor.](gorsel/tyt-fizik/05-04-denge-grafigi.svg "Sıcak suyun sıcaklığı 36 °C düşer, soğuk suyunki 24 °C artar. İkisi de 44 °C'de buluşur ve orada kalır.")

**Kural:** Hâl değişimi yoksa

$$m_1 \cdot c_1 \cdot (T_1 - T_d) = m_2 \cdot c_2 \cdot (T_d - T_2)$$

- $T_1$: sıcak cismin ilk sıcaklığı, $T_2$: soğuk cismin ilk sıcaklığı, $T_d$: denge sıcaklığı
- $m$: kütle, $c$: öz ısı, $m \cdot c = C$: ısı sığası

Hızlı yol: denge sıcaklığı, ilk sıcaklıkların ısı sığalarıyla ağırlıklı ortalamasıdır.

$$T_d = \frac{C_1 \cdot T_1 + C_2 \cdot T_2}{C_1 + C_2}$$

Örnek 1'de: $T_d = \dfrac{200 \cdot 80 + 300 \cdot 20}{500} = 44$ °C.

> **Tuzak:** Alınan ve verilen **ısılar** eşittir, **sıcaklık değişimleri** eşit değildir. Örnek 1'de sıcak su 36 °C, soğuk su 24 °C değişti. Sıcaklık değişimleri ancak ısı sığaları eşitse eşittir.

## 3. Denge sıcaklığı nerede olur?

**Örnek 2.** X cisminin kütlesi $m$, öz ısısı $3c$, sıcaklığı 60 °C; Y cisminin kütlesi $2m$, öz ısısı $c$, sıcaklığı 10 °C. Yalıtılmış ortamda temas ettiriliyorlar (hâl değişimi yok). Denge sıcaklığı kaç °C'dir?

**Çözüm.**

1. Isı sığaları: $C_X = m \cdot 3c = 3mc$, $\quad C_Y = 2m \cdot c = 2mc$. X'in ısı sığası büyük.
2. $T_d = \dfrac{3mc \cdot 60 + 2mc \cdot 10}{3mc + 2mc} = \dfrac{180 + 20}{5} = 40$ °C.
3. İlk sıcaklıkların ortalaması 35 °C'dir; denge sıcaklığı 40 °C, yani **X'e daha yakındır**.
4. X 20 °C soğudu, Y 30 °C ısındı. Oran $\dfrac{20}{30} = \dfrac{2}{3}$, ısı sığaları oranının ($\frac{3}{2}$) tersidir.

![Sayı doğrusu: TY = 10, ortalama 35, Td = 40, TX = 60. Altta Y için 30 °C artış, X için 20 °C azalış okları.](gorsel/tyt-fizik/05-04-sayi-dogrusu.svg "Denge sıcaklığı ortalamada değil, ısı sığası büyük olan X tarafında. Isı sığası büyük olan daha az değişir.")

**Kural:** Hâl değişimi yoksa

- Denge sıcaklığı **iki ilk sıcaklığın arasındadır**: $T_2 < T_d < T_1$.
- Isı sığaları eşitse $T_d$ tam ortadadır: $T_d = \dfrac{T_1 + T_2}{2}$.
- Isı sığası **büyük** olan cismin sıcaklığı **az** değişir; $T_d$ onun ilk sıcaklığına yakındır.
- Sıcaklık değişimleri ısı sığalarıyla ters orantılıdır: $\dfrac{\Delta T_1}{\Delta T_2} = \dfrac{C_2}{C_1}$.

Bir bardak sıcak çayı soğuk bir göle dökersen gölün sıcaklığı neredeyse hiç değişmez: gölün ısı sığası dev gibidir, denge sıcaklığı gölün sıcaklığına çok yakın olur.

| Denge sıcaklığı neye bağlıdır? | Neye bağlı değildir? |
|---|---|
| İlk sıcaklıklara | Temas yüzeyinin büyüklüğüne (yalnızca dengeye varma **süresini** değiştirir) |
| Kütlelere ve öz ısılara (yani ısı sığalarına) | Hangi cismin hangisine eklendiğine, karıştırma sırasına |
| Hâl değişimi olup olmadığına | Cisimlerin şekline |

> **Tuzak:** Isı sığası **büyük** olanın sıcaklığı **çok** değişir sanmak. Tam tersi: ısı sığası büyük olan cisim aynı ısıyla az değişir, denge sıcaklığını kendi tarafına çeker.

## 4. Hâl değişimi varsa: buzlu su

Yazın bir bardak suya buz atarsın. Buz erimeye devam ettiği sürece su 0 °C'nin altına inmez, buz da 0 °C'nin üstüne çıkmaz. Bardakta buz kaldıkça karışım **0 °C'dedir**.

**Örnek 3.** Yalıtılmış kapta 0 °C'deki 100 g buz, 20 °C'deki 200 g suya atılıyor. Denge sıcaklığı kaç °C'dir, kapta ne kadar buz kalır? ($c_{su} = 1$ cal/g·°C, $L_E = 80$ cal/g)

**Çözüm.**

1. Su en fazla 0 °C'ye kadar soğuyabilir: verebileceği ısı $200 \cdot 1 \cdot 20 = 4000$ cal.
2. Buzun tamamını eritmek için gereken ısı: $100 \cdot 80 = 8000$ cal.
3. $4000 < 8000$: suyun ısısı buzun tamamına yetmez. Eriyen buz: $\dfrac{4000}{80} = 50$ g.
4. Kapta 50 g buz ve $200 + 50 = 250$ g su kalır. Buz ve su birlikte olduğu için $T_d = 0$ °C.

![Sıcaklık–zaman grafiği. Su eğrisi 20 °C'den 0 °C'ye iniyor ve orada düz kalıyor. Buz çizgisi baştan sona 0 °C'de düz.](gorsel/tyt-fizik/05-04-buz-su.svg "Buzun sıcaklığı hiç değişmedi: denge sıcaklığı buzun ilk sıcaklığına eşit. Su ısı verdi, buz bu ısıyla kısmen eridi.")

Bu örnekte denge sıcaklığı buzun ilk sıcaklığına (0 °C) **eşit** çıktı. Yani hâl değişimi varsa $T_2 < T_d < T_1$ kuralı bozulabilir: $T_d$, hâl değiştiren maddenin ilk sıcaklığına eşit olabilir.

Su çok daha fazla ya da daha sıcak olsaydı buz tamamen erir, sonra eriyen su da ısınırdı. Örneğin 0 °C'deki 50 g buz 60 °C'deki 200 g suya atılırsa: buzun erimesi $50 \cdot 80 = 4000$ cal ister, su bunu verebilir. Sonra $4000 + 50 \cdot T_d = 200 \cdot (60 - T_d)$ denkleminden $T_d = 32$ °C çıkar.

**Adımlar:** önce "sıcak madde hâl değişim sıcaklığına inene kadar ne kadar ısı verebilir?" diye hesapla; bunu "hâl değişimi için gereken ısı" ile karşılaştır. Yetmiyorsa denge hâl değişim sıcaklığında kurulur.

Dondurma da böyledir: oda havasından ısı alıp erir, bu sırada çevresi biraz soğur. Erime bitip sıcaklık farkı kalmayınca ısı alışverişi durur.

> **Tuzak:** Buzlu suda denge sıcaklığını doğrudan ortalama ya da $Q_{alınan} = Q_{verilen}$ ile 0 °C'nin altında veya üstünde bulmak. Önce buzun tamamının eriyip erimediğini kontrol et.

## ÖSYM tuzakları

> **Isının yönünü kütleye ya da iç enerjiye bağlamak.** Isı yalnızca sıcaklığı yüksek olandan düşük olana akar; büyük, ağır ya da iç enerjisi fazla olan cisim de ısı alabilir.

> **Isılar eşit diye sıcaklık değişimlerini eşit sanmak.** $Q_{alınan} = Q_{verilen}$'dir ama $\Delta T$ ısı sığasıyla ters orantılıdır.

> **Denge sıcaklığını her zaman ortalama sanmak.** Ortalama yalnızca ısı sığaları eşitse doğrudur; $T_d$ ısı sığası büyük olanın tarafına kayar.

> **Eşit sıcaklıkta da ısı akar sanmak.** 0 °C'deki buz 0 °C'deki suya atılırsa ısı alışverişi olmaz; buz erimez, su donmaz.

> **Hâl değişimini unutmak.** Buz ya da kaynayan sıvı varsa $T_d$ ilk sıcaklıklardan birine eşit olabilir. Önce hâl değişimi için ısının yetip yetmediğine bak.

> **Temas yüzeyi ve süreyi denge sıcaklığıyla karıştırmak.** Yüzey büyürse dengeye daha **çabuk** varılır; denge sıcaklığı değişmez.

## Kendini dene

### Soru 1
Isıca yalıtılmış bir kapta $0\text{ °C}$'deki $20\text{ g}$ buz, $50\text{ °C}$'deki $80\text{ g}$ suya atılıyor. Isıl denge kurulduğunda karışımın denge sıcaklığı kaç °C olur? ($c_{su} = 1\text{ cal/g}\cdot\text{°C}$, $L_E = 80\text{ cal/g}$)

A) 0
B) 24
C) 25
D) 30
E) 40

**Cevap:** B
**Çözüm:** Buzun tamamını eritmek $20 \cdot 80 = 1600\text{ cal}$ ister; su $0\text{ °C}$'ye inene kadar $80 \cdot 1 \cdot 50 = 4000\text{ cal}$ verebileceğinden buzun tamamı erir ve denge sıcaklığı $0\text{ °C}$'nin üstünde olur. $Q_{alınan} = Q_{verilen}$ eşitliğinden $1600 + 20 \cdot 1 \cdot T_d = 80 \cdot 1 \cdot (50 - T_d) \Rightarrow 100\,T_d = 2400 \Rightarrow T_d = 24\text{ °C}$ bulunur. $40$, erime ısısını hesaba katmamak; $30$, eriyen buzdan oluşan $20\text{ g}$ suyun ısınmasını unutmak; $25$ ise ilk sıcaklıkların ortalamasını almaktır.

### Soru 2
Isıca yalıtılmış bir ortamda 40 °C'deki büyük bir demir blok ile 40 °C'deki küçük bir bakır blok birbirine temas ettiriliyor. Buna göre,

I. Bloklar arasında net ısı alışverişi olmaz.
II. Demir bloğun iç enerjisi büyük olduğu için ısı demirden bakıra akar.
III. Blokların sıcaklıkları değişmez.

yargılarından hangileri doğrudur?

A) Yalnız I
B) Yalnız II
C) I ve III
D) II ve III
E) I, II ve III

**Cevap:** C
**Çözüm:** Isı akışı için sıcaklık farkı gerekir; iki blok da 40 °C olduğundan zaten ısıl dengededirler (I doğru) ve sıcaklıkları değişmez (III doğru). II yanlıştır: ısının yönünü iç enerji değil sıcaklık belirler. II'yi içeren seçenekler bu tuzağa düşer.

### Soru 3
Isıca yalıtılmış bir kapta 0 °C'deki 100 g buz, 20 °C'deki 100 g suya atılıyor. Denge sıcaklığı kaç °C olur? ($c_{su} = 1$ cal/g·°C, $L_E = 80$ cal/g)

A) 0
B) 5
C) 10
D) 15
E) 20

**Cevap:** A
**Çözüm:** Su 0 °C'ye inerken en fazla $100 \cdot 1 \cdot 20 = 2000$ cal verebilir. Buzun tamamını eritmek $100 \cdot 80 = 8000$ cal ister. Isı yetmez; yalnızca $\frac{2000}{80} = 25$ g buz erir ve buz–su karışımı 0 °C'de dengeye gelir. $10$, hâl değişimini unutup ortalama almaktır.

## Özet kartı

- Isı yalnızca sıcaklık farkı varken, **sıcaktan soğuğa** akar; sıcaklıklar eşitlenince durur. Bu ortak sıcaklık denge sıcaklığıdır ($T_d$).
- Isı veren cismin iç enerjisi azalır, alanınki artar. Isının yönü kütleye ya da iç enerjiye bağlı değildir.
- Yalıtılmış ortamda $Q_{alınan} = Q_{verilen}$; hâl değişimi yoksa $T_d = \dfrac{C_1 T_1 + C_2 T_2}{C_1 + C_2}$.
- Hâl değişimi yoksa $T_d$ iki ilk sıcaklık arasındadır; ısı sığası büyük olanın sıcaklığına yakındır. Isı sığaları eşitse tam ortadadır.
- Sıcaklık değişimleri ısı sığalarıyla ters orantılıdır; ısılar eşittir, $\Delta T$'ler eşit değildir.
- Buz eriyorsa ya da sıvı kaynıyorsa $T_d$ hâl değişim sıcaklığında kalabilir; önce ısının yetip yetmediğini hesapla.

## Sonraki adım

Alıştırmaya geç (aşağıdaki düğme). Sonraki ders: **Enerji İletim Yolları**. Bu derste ısının sıcaktan soğuğa aktığını gördün; orada bu aktarımın iletim, konveksiyon ve ışıma yollarıyla nasıl olduğunu öğreneceksin.
