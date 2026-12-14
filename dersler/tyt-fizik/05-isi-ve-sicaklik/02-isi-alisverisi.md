---
baslik: Isı Alışverişi
ders: tyt-fizik
sure: 20 dk
kaynak: MEBİ Konu Özeti b3a10a2273
guncelleme: 2026-12-13
---
# Isı Alışverişi

<div class="giris" dir="rtl" lang="ar">

**الدرس ده عن إيه؟** ليه الرملة على البحر بتولّع في الضهر والمية لسه ساقعة، مع إن الشمس واحدة.

- هتعرف الحرارة النوعية (öz ısı)، وإن كل مادة ليها قيمة خاصة بيها مش بتتغير بالكمية.
- هتفرّق بينها وبين السعة الحرارية (ısı sığası) اللي بتكبر لما الكتلة (kütle) تكبر.
- هتحسب كمية الحرارة (ısı miktarı) اللي جسم بياخدها، وتقرا رسم درجة الحرارة مع الحرارة.

**ليه مهم؟** أسئلة الرسم البياني والمقارنة من الدرس ده بتيجي في TYT كتير، وهو الأساس لدرس تغيّر الحالة (hâl değişimi) اللي جاي.

الدرس ٢٠ دقيقة؛ فكرة واحدة بس لو مسكتها هتحل بيها أسئلة كتير.

</div>

**Bu dersin sonunda:** bir maddenin aldığı ya da verdiği ısıyı $Q = m \cdot c \cdot \Delta T$ ile hesaplayabilecek, öz ısı ile ısı sığasını ayırt edebilecek ve sıcaklık–ısı grafiğinden maddeleri karşılaştırabileceksin.

> **TYT'de yeri:** Bu konudan genelde üç kalıp gelir: (1) "özdeş ısıtıcılarla eşit süre ısıtılan" iki maddenin sıcaklık değişimlerini oranlama, (2) sıcaklık–ısı ya da sıcaklık–zaman grafiğinden öz ısı ya da ısı sığası karşılaştırma, (3) "öz ısı / ısı sığası neye bağlıdır" yargıları. Hesap hafiftir; puan, öz ısı ile ısı sığasını karıştırınca kaybedilir.

## Önce hatırla

<details><summary>Geçen dersten: Isı ile sıcaklık arasındaki fark nedir? Isı hangi yönde akar?</summary>
<b>Sıcaklık</b>, taneciklerin ortalama kinetik enerjisinin ölçüsüdür ve termometreyle ölçülür. <b>Isı</b> ise sıcaklık farkı yüzünden aktarılan enerjidir; birimi joule (günlük hayatta kalori), sembolü $Q$'dur ve kalorimetre kabıyla ölçülür. Isı her zaman <b>sıcak cisimden soğuk cisme</b> akar. Bugün bu aktarılan ısının cismin sıcaklığını ne kadar değiştirdiğini hesaplayacaksın.
</details>

<details><summary>Geçen dersten: Bir suyun sıcaklığı 20 °C'den 30 °C'ye çıkıyor. Sıcaklık artışı kaç kelvindir?</summary>
$T_K = T_C + 273$ olduğundan 293 K'den 303 K'ye çıkar: artış <b>10 K</b>. Celsius ile Kelvin ölçeğinde bölmeler aynı büyüklüktedir, bu yüzden <b>sıcaklık farkı</b> ($\Delta T$) iki ölçekte de aynı sayıdır. Bugünkü formülde $\Delta T$'yi °C ya da K ile yazman sonucu değiştirmez.
</details>

## 1. Aynı güneş, farklı ısınma: öz ısı

Yaz öğlesinde kumsalda çıplak ayakla yürüyemezsin; kum yakar. Ama denize girince su serindir. İkisi de aynı güneşin altında saatlerdir ısınıyor. Demek ki aynı ısıyı alan iki madde aynı derecede ısınmıyor.

**Örnek 1.** $1$ kg suya ve $1$ kg demire ayrı ayrı $4186$ J ısı veriliyor. Su $1$ °C ısınıyor. Demirin $1$ kg'ının sıcaklığını $1$ °C artırmak için yalnızca $448$ J yeterli. Demir kaç °C ısınır?

**Çözüm.**

1. Demirin her $1$ °C'lik artışı $448$ J ister.
2. $4186$ J ile: $\Delta T = \dfrac{4186}{448} \approx 9{,}3$ °C.
3. Aynı kütle, aynı ısı: demir suyun yaklaşık **9 katı** ısınır.

Bir maddenin **1 g'ının sıcaklığını 1 °C** (ya da 1 kg'ının 1 K) değiştirmek için gereken ısıya **öz ısı** (özgül ısı, ısınma ısısı) denir. Sembolü $c$'dir. Birimi SI'da **J/(kg·K)**, günlük hayatta **cal/(g·°C)**.

![Yatay çubuk grafik: öz ısı, cal/g·°C. Su 1,00; alüminyum 0,215; demir 0,107; bakır 0,092; gümüş 0,056; cıva 0,033; altın 0,031.](gorsel/tyt-fizik/05-02-oz-isi.svg "Suyun öz ısısı metallerinkinden çok büyüktür. Su 1 cal/g·°C, yani 4186 J/(kg·K) ile ölçü değeridir.")

| Madde | Öz ısı (J/(kg·K)) | Öz ısı (cal/(g·°C)) |
|---|---|---|
| Su | 4186 | 1,00 |
| Alüminyum | 900 | 0,215 |
| Demir | 448 | 0,107 |
| Bakır | 387 | 0,092 |
| Altın | 129 | 0,031 |

**Neden?** Öz ısı, madde **1 gramına** göre tanımlanır. Bir demir çubuğu ikiye kessen her parçanın 1 gramı yine 0,107 cal ile 1 °C ısınır. Bu yüzden öz ısı madde miktarına bağlı değildir ve **ayırt edici bir özelliktir**.

| Öz ısı neye bağlıdır? | Öz ısı neye bağlı değildir? |
|---|---|
| Maddenin cinsine (su 1, demir 0,107) | Kütleye, hacme (madde miktarına) |
| Maddenin hâline (su 1, buz yaklaşık 0,5 cal/g·°C) | Verilen ya da alınan ısıya |
| | Sıcaklık değişimine (TYT'de sabit kabul edilir) |

**Kural:** Eşit kütleli maddelere eşit ısı verilirse **öz ısısı küçük olan daha çok ısınır**. Öz ısısı büyük olan madde hem **geç ısınır hem geç soğur**.

- Kum hızla ısınır (öz ısısı küçük), deniz suyu yavaş ısınır (öz ısısı büyük).
- Elektrikli yağlı radyatörlerde su yerine yağ konur: yağın öz ısısı suyunkinden küçüktür, radyatör daha çabuk ısınır.
- Otomobil motorunu soğutmak için su kullanılır: su çok ısı alırken sıcaklığı az artar.

> **Tuzak:** "Öz ısısı büyük olan madde daha çok ısınır" yanlıştır, tam tersi. Öz ısı, "1 °C için ne kadar ısı istiyor?" sorusunun cevabıdır; büyükse madde ısınmaya **direnir**.

## 2. Bir bardak çay, bir demlik çay: ısı sığası

Aynı ocakta bir bardak suyu kaynatmak bir dakika sürer, bir tencere su ise çok uzun sürer. Madde aynı (su), öz ısı aynı; değişen **kütle**. Cismin tamamının sıcaklığını 1 °C değiştirmek için gereken ısıya **ısı sığası** (ısı kapasitesi) denir.

**Örnek 2.** 200 g su ile 500 g bakırın ($c = 0{,}092$ cal/g·°C) ısı sığalarını karşılaştır.

**Çözüm.**

1. Su: $C = m \cdot c = 200 \cdot 1 = 200$ cal/°C.
2. Bakır: $C = 500 \cdot 0{,}092 = 46$ cal/°C.
3. Bakır daha ağır olduğu hâlde suyun ısı sığası 4 kattan fazla büyüktür: 1 °C ısıtmak için su 200 cal, bakır yalnızca 46 cal ister.

**Kural:**

$$C = m \cdot c$$

- $C$: ısı sığası (J/K ya da cal/°C)
- $m$: kütle (kg ya da g)
- $c$: öz ısı (J/(kg·K) ya da cal/(g·°C))

Isı sığası kütleye bağlı olduğundan **ayırt edici değildir**. Aynı maddeden iki cisimden kütlesi büyük olanın ısı sığası büyüktür.

| | Öz ısı ($c$) | Isı sığası ($C$) |
|---|---|---|
| Ne anlatır? | 1 g'ı 1 °C değiştiren ısı | Cismin tamamını 1 °C değiştiren ısı |
| Birim | J/(kg·K), cal/(g·°C) | J/K, cal/°C |
| Kütleye bağlı mı? | Hayır | **Evet** ($C = m \cdot c$) |
| Ayırt edici mi? | **Evet** | Hayır |
| Cisim ikiye kesilince | Değişmez | Yarıya iner |

Denizlerin ısı sığası çok büyüktür (hem öz ısı büyük hem kütle dev). Bu yüzden deniz gündüz geç ısınır, gece geç soğur; kıyı şehirlerinde iklim daha ılımandır, gece ile gündüz arasındaki sıcaklık farkı azdır.

> **Tuzak:** "Isı sığası büyük olan cismin sıcaklığı yüksektir" diye düşünme. Isı sığası sıcaklık değil, "1 °C için gereken ısı"dır. Büyük bir buz kalıbının ısı sığası büyüktür ama sıcaklığı 0 °C ya da daha düşüktür.

## 3. Ne kadar ısı gerekir? $Q = m \cdot c \cdot \Delta T$

**Örnek 3.** Çaydanlıktaki 2 kg su 20 °C'den 70 °C'ye ısıtılıyor. Suya kaç joule ısı verilmiştir? ($c_{su} = 4186$ J/(kg·K))

**Çözüm.**

1. Sıcaklık değişimi: $\Delta T = 70 - 20 = 50$ °C, yani 50 K.
2. 1 kg suyu 1 K ısıtmak 4186 J ister. 2 kg'ı 50 K ısıtmak bunun $2 \cdot 50 = 100$ katıdır.
3. $Q = m \cdot c \cdot \Delta T = 2 \cdot 4186 \cdot 50 = 418\,600$ J.
4. Kaloriyle: $Q = 2000 \text{ g} \cdot 1 \cdot 50 = 100\,000$ cal $= 100$ kcal.

**Kural:**

$$Q = m \cdot c \cdot \Delta T = C \cdot \Delta T$$

- $Q$: alınan ya da verilen ısı (J ya da cal)
- $m$: kütle, $c$: öz ısı, $C = m \cdot c$: ısı sığası
- $\Delta T = T_{son} - T_{ilk}$: sıcaklık değişimi (°C ya da K; ikisinde de aynı sayı)

Sıcaklık artıyorsa madde ısı **almıştır**, azalıyorsa ısı **vermiştir**. Formül, madde **hâl değiştirmediği sürece** geçerlidir (hâl değişimi gelecek dersin konusu).

Formülü sıcaklık değişimi için çözersen:

$$\Delta T = \frac{Q}{m \cdot c} = \frac{Q}{C}$$

| Sıcaklık değişimi ($\Delta T$) ... | |
|---|---|
| Verilen ısıyla ($Q$) | **doğru orantılı**: ısı iki katına çıkarsa $\Delta T$ iki katına çıkar |
| Kütleyle ($m$) | **ters orantılı**: kütle iki katına çıkarsa $\Delta T$ yarıya iner |
| Öz ısıyla ($c$) | **ters orantılı** |
| İlk sıcaklıkla | **bağlı değil**: 10 °C'den de 50 °C'den de başlasa aynı ısı aynı $\Delta T$'yi verir |

**Özdeş ısıtıcı kuralı.** Özdeş ısıtıcılar (ısı kaybı yoksa) **eşit sürede eşit ısı** verir. TYT soruları bunu çok kullanır.

**Örnek 4.** X'in kütlesi $2m$, öz ısısı $c$; Y'nin kütlesi $m$, öz ısısı $4c$. İkisi özdeş ısıtıcılarla eşit süre ısıtılıyor (hâl değişimi yok, ısı kaybı yok). $\dfrac{\Delta T_X}{\Delta T_Y}$ kaçtır?

**Çözüm.**

1. Eşit süre, özdeş ısıtıcı: $Q_X = Q_Y = Q$.
2. $\Delta T_X = \dfrac{Q}{2m \cdot c}$, $\quad \Delta T_Y = \dfrac{Q}{m \cdot 4c}$.
3. $\dfrac{\Delta T_X}{\Delta T_Y} = \dfrac{m \cdot 4c}{2m \cdot c} = 2$. X'in ısı sığası ($2mc$) Y'ninkinin ($4mc$) yarısı olduğu için iki kat ısınır.

> **Tuzak:** $\Delta T$ yerine son sıcaklığı yazmak. "20 °C'den 70 °C'ye" ise $\Delta T = 50$'dir, 70 değil.

## 4. Grafik okuma

**Örnek 5.** Kütleleri 20'şer gram olan K ve L maddelerinin sıcaklık–verilen ısı grafiği aşağıdadır. Öz ısılarını bul.

![Sıcaklık–verilen ısı grafiği. K ve L 20 °C'den başlıyor. 400 cal verilince K 60 °C'ye, L 40 °C'ye çıkıyor. Yanda K için 40 °C, L için 20 °C'lik sıcaklık artışı okları.](gorsel/tyt-fizik/05-02-sicaklik-isi.svg "Aynı 400 cal ile K 40 °C, L 20 °C ısınıyor. Dik olan doğru, ısı sığası küçük olan maddedir.")

**Çözüm.**

1. K: $\Delta T = 60 - 20 = 40$ °C. $c_K = \dfrac{Q}{m \cdot \Delta T} = \dfrac{400}{20 \cdot 40} = 0{,}5$ cal/g·°C.
2. L: $\Delta T = 40 - 20 = 20$ °C. $c_L = \dfrac{400}{20 \cdot 20} = 1$ cal/g·°C.
3. Kütleler eşit; dik olan K'nin öz ısısı küçüktür.

**Kural:** Sıcaklık–ısı grafiğinde eğim $\dfrac{\Delta T}{Q} = \dfrac{1}{m \cdot c} = \dfrac{1}{C}$'dir. **Dik doğru, küçük ısı sığası** demektir. Isı sığası–kütle grafiğinde ise eğim $\dfrac{C}{m} = c$, yani **öz ısıdır**.

![Üç küçük grafik. Birincide sıcaklık değişimi, verilen ısıyla orijinden doğrusal artıyor. İkincide öz ısı, verilen ısı artarken yatay kalıyor. Üçüncüde ısı sığası, kütleyle orijinden doğrusal artıyor; eğimi öz ısı.](gorsel/tyt-fizik/05-02-grafikler.svg "Hâl değişimi yoksa: ΔT ısıyla doğru orantılı, öz ısı ısıdan bağımsız, ısı sığası kütleyle doğru orantılıdır.")

> **Tuzak:** Grafikte yukarıda duran doğru "daha çok ısınan" değildir. Hangi madde daha çok ısınıyor sorusunun cevabı **dikliktir** (eğim), doğrunun nerede başladığı değil. Sıcaklık–zaman grafiğinde de özdeş ısıtıcı varsa aynı kural geçerlidir.

## ÖSYM tuzakları

> **Öz ısı ile ısı sığasını karıştırmak.** Kütle artınca öz ısı **değişmez**, ısı sığası artar. "Kütle iki katına çıkarsa öz ısı iki katına çıkar" seçeneği hep hazırdır.

> **Öz ısının yönünü ters kurmak.** Eşit kütle ve eşit ısıda **öz ısısı küçük olan** daha çok ısınır. Kum çabuk ısınır, deniz yavaş.

> **Son sıcaklığı $\Delta T$ sanmak.** $Q = m \cdot c \cdot \Delta T$'de sıcaklık **farkı** kullanılır. °C'den K'ye geçerken fark değişmez; 273 eklenmez.

> **Özdeş ısıtıcıda ısıyı farklı sanmak.** Eşit süre çalışan özdeş ısıtıcılar eşit ısı verir; kabın içindeki madde ya da kütle ne olursa olsun.

> **Grafikte yüksekliğe bakmak.** Sıcaklık–ısı grafiğinde karşılaştırma eğimle yapılır: dik doğru = küçük $m \cdot c$.

> **Hâl değişimini unutmak.** Madde erirken ya da kaynarken ısı alır ama sıcaklığı değişmez; o aralıkta $Q = m \cdot c \cdot \Delta T$ kullanılmaz.

## Kendini dene

### Soru 1
Kütlesi 250 g olan alüminyum bir tencere 20 °C'den 60 °C'ye ısıtılıyor. Alüminyumun öz ısısı $0{,}2$ cal/g·°C olduğuna göre tencereye verilen ısı kaç kaloridir? (Isı kaybı yoktur.)

A) 50
B) 1000
C) 2000
D) 3000
E) 10000

**Cevap:** C
**Çözüm:** $\Delta T = 60 - 20 = 40$ °C. $Q = m \cdot c \cdot \Delta T = 250 \cdot 0{,}2 \cdot 40 = 2000$ cal. $3000$, $\Delta T$ yerine son sıcaklığı (60) yazmaktır; $1000$, ilk sıcaklığı (20) yazmaktır; $10000$ öz ısıyı unutmaktır; $50$ ise yalnızca ısı sığasıdır ($250 \cdot 0{,}2$).

### Soru 2
Öz ısı ve ısı sığasının günlük hayattaki uygulamalarıyla ilgili,

I. Elektrikli radyatörlerin çabuk ısınması için içlerine su yerine öz ısısı sudan daha büyük bir sıvı konur.
II. Otomobil motorlarını soğutmada su kullanılması, suyun çok ısı almasına karşın sıcaklığının az artmasıyla ilgilidir.
III. Kıyı şehirlerinde denizin ısı sığası çok büyük olduğundan gece ile gündüz arasındaki sıcaklık farkı kara içlerine göre daha azdır.

yargılarından hangileri doğrudur?

A) Yalnız I
B) Yalnız II
C) I ve II
D) II ve III
E) I, II ve III

**Cevap:** D
**Çözüm:** Çabuk ısınmak için öz ısısı **küçük** sıvı gerekir; elektrikli radyatörlerde öz ısısı sudan küçük olan yağ kullanılır (I yanlış). Suyun öz ısısı büyük olduğu için motordan çok ısı aldığında bile sıcaklığı fazla yükselmez (II doğru). Denizlerin hem öz ısısı hem de kütlesi çok büyük olduğundan ısı sığası büyüktür; deniz geç ısınıp geç soğuduğu için kıyılarda gece–gündüz sıcaklık farkı az olur (III doğru). I'i doğru sayanlar, öz ısısı büyük olan maddenin daha çabuk ısındığını sanır.

### Soru 3
Kütleleri eşit X ve Y sıvıları özdeş ısıtıcılarla eşit süre ısıtılıyor. Bu sürede X'in sıcaklığı 30 °C, Y'ninki 10 °C artıyor. Hâl değişimi ve ısı kaybı olmadığına göre öz ısılar oranı $\dfrac{c_X}{c_Y}$ kaçtır?

A) $\dfrac{1}{9}$
B) $\dfrac{1}{3}$
C) $1$
D) $3$
E) $9$

**Cevap:** B
**Çözüm:** Özdeş ısıtıcılar eşit sürede eşit ısı verir: $m \cdot c_X \cdot 30 = m \cdot c_Y \cdot 10$, buradan $\dfrac{c_X}{c_Y} = \dfrac{10}{30} = \dfrac{1}{3}$. Çok ısınan X'in öz ısısı küçüktür. $3$'ü seçen, öz ısı ile sıcaklık artışını doğru orantılı sanmıştır.

## Özet kartı

- Öz ısı $c$: 1 g'ı 1 °C değiştiren ısı; ayırt edici; kütleye ve verilen ısıya bağlı değil, maddenin cinsine ve hâline bağlı. Su: 1 cal/g·°C = 4186 J/(kg·K).
- Isı sığası $C = m \cdot c$: cismin tamamını 1 °C değiştiren ısı; kütleye bağlı, ayırt edici değil.
- $Q = m \cdot c \cdot \Delta T = C \cdot \Delta T$; $\Delta T$ sıcaklık farkıdır (°C ve K'de aynı sayı). Hâl değişimi yokken geçerlidir.
- Eşit kütle, eşit ısı: öz ısısı küçük olan çok ısınır. Öz ısısı büyük olan geç ısınır, geç soğur.
- Özdeş ısıtıcılar eşit sürede eşit ısı verir.
- Sıcaklık–ısı grafiğinde eğim $\frac{1}{C}$ (dik = küçük ısı sığası); ısı sığası–kütle grafiğinde eğim $c$.

## Sonraki adım

Alıştırmaya geç (aşağıdaki düğme). Sonraki ders: **Hal Değişimi**. Orada maddenin ısı aldığı hâlde sıcaklığının değişmediği aralıkları ve bu aralıklarda harcanan ısıyı (erime ve buharlaşma ısısı) göreceksin.
