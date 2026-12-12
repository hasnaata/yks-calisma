---
baslik: Dairenin Çevresi ile Daire Diliminin Çevresi
ders: ayt-matematik
sure: 20 dk
kaynak: MEBİ Konu Özeti 1c881ddefe
guncelleme: 2026-12-12
---
# Dairenin Çevresi ile Daire Diliminin Çevresi

<div class="giris" dir="rtl" lang="ar">

**الدرس ده عن إيه؟** عن محيط (çevre) الدايرة: إزاي تحسب طول الخط اللي حوالين الدايرة (daire)، وطول جزء منه اسمه القوس (yay)، ومحيط القطاع الدايري (daire dilimi).

- هتعرف إن العدد باي (pi sayısı) هو نسبة محيط أي دايرة لقطرها (çap)، وإن المحيط بيطلع من ضرب باي في القطر.
- هتتعلم تحسب طول القوس من الزاوية المركزية (merkez açı) ونصف القطر (yarıçap).
- هتحسب محيط القطاع: نصفين قطر زائد القوس، ومتنساش النصفين قطر.

**ليه مهم؟** أسئلة العجلة اللي بتلف، والساعة، والشبابيك اللي فوقها نص دايرة، كلها بتيجي من القوانين دي في AYT.

القوانين قليلة وسهلة، والمهم تركّز في التفاصيل الصغيرة. يلا بينا.

</div>

**Bu dersin sonunda:** bir dairenin çevresini, verilen merkez açının gördüğü yayın uzunluğunu ve bir daire diliminin çevresini hesaplayabilecek; tekerlek, saat ve pencere gibi durumlarda bu formülleri kullanabileceksin.

> **AYT'de yeri:** Geometri sorularında "yarıçapı ve merkez açısı verilen yayın uzunluğu kaç birimdir?", "daire diliminin çevresi kaçtır?" gibi doğrudan sorular ile tekerleğin aldığı yol, saat ibresinin ucunun çizdiği yay ya da kemerli pencere çerçevesi gibi günlük durum soruları gelir. Çoğu zaman "$\pi = 3$ alınız" denir.

## Önce hatırla

<details><summary>Çemberde teğet dersinden: Bir çembere dışındaki P noktasından çizilen iki teğet çembere A ve B noktalarında değiyor. $|PA| = 3x - 2$ ve $|PB| = x + 6$ ise $|PA|$ kaçtır?</summary>
Dışarıdaki bir noktadan çizilen teğet parçaları eşittir: $3x - 2 = x + 6$, $2x = 8$, $x = 4$. Buradan $|PA| = 3 \cdot 4 - 2 = 10$.
</details>

<details><summary>Sinüs teoreminden: ABC üçgeninde $|BC| = 10$ ve $m(\widehat{A}) = 30^\circ$ ise üçgenin çevrel çemberinin yarıçapı kaçtır?</summary>
$\frac{a}{\sin A} = 2R$ bağıntısından $2R = \frac{10}{\sin 30^\circ} = \frac{10}{1/2} = 20$, yani $R = 10$.
</details>

## Çember, daire ve daire dilimi

**Çember**, bir noktaya (merkeze) eşit uzaklıktaki noktalardan oluşan eğridir; yalnızca bir çizgidir. Çemberin kendisi ile iç bölgesinin birleşimine **daire** denir.

Bir dairede bir yay ile bu yayın uç noktalarını merkeze birleştiren iki yarıçapın sınırladığı bölgeye **daire dilimi** denir. Dilimin köşesindeki açı **merkez açıdır**.

![Üç şekil yan yana: yalnızca mavi çizgiden oluşan çember, içi boyalı daire ve dairenin iki yarıçapla ayrılmış boyalı bir parçası olan daire dilimi; dilimin O köşesinde α açısı işaretli.](gorsel/ayt-matematik/28-01-cember-daire-dilim.svg "Çember yalnızca çizgidir; daire içini de kapsar. Dilim, iki yarıçap ile bir yay arasında kalan bölgedir.")

"Dairenin çevresi" dediğimizde dairenin sınırı olan çemberin uzunluğunu kastederiz.

## π sayısı

**Örnek.** Üç yuvarlak nesnenin çapını ve çevresini ölçelim (çevre bir şeritle ölçülmüş olsun):

| Nesne | Çap | Çevre | Çevre ÷ çap |
|---|---|---|---|
| Bardak ağzı | $8$ cm | $25{,}1$ cm | $\approx 3{,}14$ |
| Tabak | $24$ cm | $75{,}4$ cm | $\approx 3{,}14$ |
| Bisiklet tekerleği | $70$ cm | $219{,}9$ cm | $\approx 3{,}14$ |

Nesne büyüse de küçülse de çevrenin çapa oranı aynı kalıyor.

**Kural.** Her dairede çevre uzunluğunun çap uzunluğuna oranı sabittir. Bu sabit sayıya **$\pi$ (pi) sayısı** denir:

$$\pi = \frac{\text{Çevre}}{\text{Çap}} \approx 3{,}14$$

$\pi$ rasyonel olmayan bir sayıdır ($3{,}14159\ldots$, ondalıkları tekrar etmeden sürer). Hesapta soruda verilen yaklaşık değeri kullan: $\pi = 3$ ya da $\pi = 3{,}14$. Değer verilmemişse sonucu $\pi$'li bırak ($14\pi$ gibi).

![Çapı 1 birim olan bir tekerlek bir sayı doğrusu üzerinde kaymadan bir tur yuvarlanıyor. Başlangıçta yere değen kırmızı nokta, bir tur sonra 3'ün biraz sağına, π noktasına geliyor.](gorsel/ayt-matematik/28-01-pi-tekerlek.svg "Çapı 1 olan tekerlek bir turda tam çevresi kadar, yani π birim yol alır. Kırmızı nokta 3 ile 4 arasında, 3'e yakın bir yere düşer.")

## Dairenin çevresi

**Örnek.** Çapı $14$ cm olan yuvarlak bir tabağın kenarına süs şeridi yapıştırılacak. Kaç cm şerit gerekir? ($\pi = 3{,}14$)

Tanımdan Çevre $= \pi \cdot \text{çap} = 14\pi \approx 14 \cdot 3{,}14 = 43{,}96$ cm.

**Kural.** Çap yarıçapın iki katı ($d = 2r$) olduğundan $r$ yarıçaplı dairenin çevresi:

$$\text{Çevre} = 2\pi r = \pi d$$

**Örnek.** Yarıçapı $35$ cm olan bir tekerlek düz yolda kaymadan $100$ tur dönüyor. Tekerlek kaç metre yol alır? ($\pi = 3{,}14$)

Tekerlek kaymadan bir tur dönünce çevresi kadar yol alır (yukarıdaki şekil):

1. Bir tur: $2\pi \cdot 35 = 70\pi$ cm.
2. $100$ tur: $100 \cdot 70\pi = 7000\pi$ cm $= 70\pi$ m.
3. $70 \cdot 3{,}14 = 219{,}8$ m.

**Kural.** Tekerlek kaymadan $n$ tur dönerse aldığı yol $n \cdot 2\pi r$ olur. Birimi (cm, m) sona kadar takip et.

Çevre yarıçapla **doğru orantılıdır**: yarıçap $2$ katına çıkarsa çevre de $2$ katına çıkar.

## Yay uzunluğu

**Örnek.** Yarıçapı $12$ cm olan bir dairede $30^\circ$'lik merkez açının gördüğü yay kaç cm'dir?

Çemberin tamamı $360^\circ$'lik bir yaydır ve uzunluğu çevre kadardır: $2\pi \cdot 12 = 24\pi$ cm. $30^\circ$, tam turun $\frac{30}{360} = \frac{1}{12}$'sidir. Yay da çevrenin $\frac{1}{12}$'si olur:

$$|\overset{\frown}{AB}| = 24\pi \cdot \frac{1}{12} = 2\pi \text{ cm}$$

**Kural.** O merkezli, $r$ yarıçaplı dairede $m(\widehat{AOB}) = \alpha$ ise $AB$ yayının uzunluğu:

$$|\overset{\frown}{AB}| = 2\pi r \cdot \frac{\alpha}{360^\circ}$$

Yay uzunluğu merkez açıyla doğru orantılıdır: açı iki katına çıkarsa yay da iki katına çıkar.

**Örnek (ters soru).** Yarıçapı $8$ cm olan bir dairede uzunluğu $6\pi$ cm olan yayı gören merkez açı kaç derecedir?

Çevre $2\pi \cdot 8 = 16\pi$. Yay çevrenin $\frac{6\pi}{16\pi} = \frac{3}{8}$'i, öyleyse açı da $360^\circ$'nin $\frac{3}{8}$'i: $\alpha = 135^\circ$.

> **Radyanla bağlantı:** Yönlü açılar dersinde $1$ radyanı, yarıçap uzunluğundaki yayı gören merkez açı olarak tanımlamıştın. Merkez açı radyan cinsinden $\theta$ ise yay uzunluğu kısaca $r \cdot \theta$ olur. Örneğin $30^\circ = \frac{\pi}{6}$ radyan ve $12 \cdot \frac{\pi}{6} = 2\pi$: aynı sonuç.

## Daire diliminin çevresi

![O merkezli dairede AOB dilimi. OA ve OB yarıçapları mavi, A ile B arasındaki yay kırmızı; O köşesindeki açı α.](gorsel/ayt-matematik/28-01-yay-dilim.svg "Dilimin sınırı üç parçadır: iki mavi yarıçap ve kırmızı yay. Çevreyi bulurken üçünü de topla.")

**Örnek.** Yarıçapı $6$ cm, merkez açısı $120^\circ$ olan daire diliminin çevresi kaç cm'dir?

1. Yay: $2\pi \cdot 6 \cdot \frac{120}{360} = 12\pi \cdot \frac{1}{3} = 4\pi$ cm.
2. Dilimin sınırı: iki yarıçap ve yay. Çevre $= 6 + 6 + 4\pi = 12 + 4\pi$ cm.
3. $\pi = 3{,}14$ alınırsa $12 + 12{,}56 = 24{,}56$ cm.

**Kural.**

$$\text{Daire diliminin çevresi} = 2r + |\overset{\frown}{AB}|$$

Özel durum: $\alpha = 180^\circ$ ise dilim bir **yarım dairedir**; çevresi $2r + \pi r$, yani çap artı çevrenin yarısıdır.

![Karar şeması: Ne isteniyor? Bütün çevre ise 2πr; yalnızca yay ise 2πr çarpı α bölü 360; dilimin çevresi ise 2r artı yay.](gorsel/ayt-matematik/28-01-formul.svg "Önce sorunun neyi istediğine karar ver: bütün çember mi, yalnız yay mı, yoksa yarıçaplarla birlikte dilimin sınırı mı?")

## ÖSYM tuzakları

> **Çap ile yarıçapı karıştırmak:** Çapı $10$ olan dairenin çevresi $10\pi$'dir; $2\pi \cdot 10 = 20\pi$ değil. Formüle yazmadan önce verilenin çap mı yarıçap mı olduğuna bak.

> **Dilim çevresinde yarıçapları unutmak:** "Dilimin çevresi" sorulduğunda yalnızca yayı yazan öğrenci $4\pi$ bulur; doğrusu $2r + 4\pi$'dir. Soru yalnızca "yay uzunluğu" diyorsa yarıçaplar eklenmez.

> **Çevre açıyı merkez açı sanmak:** Formüldeki $\alpha$ **merkez açıdır**. Şekilde çemberin üzerindeki bir noktada çevre açı verilmişse, aynı yayı gören merkez açı onun **iki katıdır**. $35^\circ$'lik çevre açının gördüğü yay $70^\circ$'liktir.

> **Küçük yay ile büyük yayı karıştırmak:** Merkez açı $\alpha$ ise küçük yay $\alpha$'ya, büyük yay $360^\circ - \alpha$'ya karşılık gelir. Soru hangi yayı istiyor, oku.

> **Birim dönüşümü:** Tekerlek sorusunda yarıçap cm, yol m olarak sorulabilir. $1$ m $= 100$ cm; sonucu istenen birime çevir.

## Kendini dene

### Soru 1
Yarıçapı $10$ cm olan bir dairede $72^\circ$'lik merkez açının gördüğü yayın uzunluğu kaç cm'dir?

A) $2\pi$
B) $4\pi$
C) $5\pi$
D) $8\pi$
E) $20\pi$

**Cevap:** B
**Çözüm:** $2\pi \cdot 10 \cdot \frac{72}{360} = 20\pi \cdot \frac{1}{5} = 4\pi$. $2\pi$, formülde $2$ çarpanını unutmakla ($\pi r$); $8\pi$, yarıçap yerine çapı ($20$) kullanmakla; $20\pi$ ise bütün çevreyi yazmakla bulunur.

### Soru 2
Yarıçapı $15$ cm ve merkez açısı $48^\circ$ olan daire diliminin çevresi kaç cm'dir?

A) $4\pi$
B) $15 + 4\pi$
C) $30 + 2\pi$
D) $30 + 4\pi$
E) $60 + 4\pi$

**Cevap:** D
**Çözüm:** Yay $2\pi \cdot 15 \cdot \frac{48}{360} = 30\pi \cdot \frac{2}{15} = 4\pi$. Çevre iki yarıçap ve yaydır: $15 + 15 + 4\pi = 30 + 4\pi$. $4\pi$ yalnızca yaydır; $15 + 4\pi$ bir yarıçapı unutmak, $30 + 2\pi$ yayı $2$ çarpanı olmadan ($\pi r \cdot \frac{\alpha}{360}$) hesaplamaktır.

### Soru 3
Çapı $20$ cm olan bir yarım dairenin çevresi kaç cm'dir? ($\pi = 3$ alınız.)

A) $30$
B) $40$
C) $50$
D) $60$
E) $80$

**Cevap:** C
**Çözüm:** Yarıçap $10$. Yarım çember $\pi r = 3 \cdot 10 = 30$, ona çap eklenir: $30 + 20 = 50$. $30$ yalnızca eğri kısımdır; $80$, eğri kısmı bütün çember ($60$) sanmaktır.

## Özet kartı

- Daire = çember + iç bölge; $\pi = \frac{\text{Çevre}}{\text{Çap}} \approx 3{,}14$.
- Çevre $= 2\pi r = \pi d$; kaymadan $n$ tur dönen tekerlek $n \cdot 2\pi r$ yol alır.
- Yay: $|\overset{\frown}{AB}| = 2\pi r \cdot \frac{\alpha}{360^\circ}$; $\alpha$ merkez açıdır (radyanla: $r\theta$).
- Çevre açı verilirse merkez açı onun iki katıdır.
- Dilimin çevresi $= 2r + $ yay; yarım dairenin çevresi $= 2r + \pi r$.
- Büyük yay $360^\circ - \alpha$'ya karşılık gelir.

## Sonraki adım

Alıştırmaya geç (aşağıdaki düğme). Sonraki ders **Dairenin Alanı ve Daire Diliminin Alanı**: aynı $\frac{\alpha}{360^\circ}$ oranı bu kez alana uygulanacak; daireyi dilimlere bölüp yan yana dizerek $\pi r^2$ formülünün nereden geldiğini göreceksin.
