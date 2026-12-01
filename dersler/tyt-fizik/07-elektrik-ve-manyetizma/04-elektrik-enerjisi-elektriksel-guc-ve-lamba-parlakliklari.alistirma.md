---
baslik: Elektrik Enerjisi, Elektriksel Güç ve Lamba Parlaklıkları · Alıştırma
ders: tyt-fizik
soru: 12
guncelleme: 2026-12-01
---
# Alıştırma: Elektrik Enerjisi, Elektriksel Güç ve Lamba Parlaklıkları

Sorular özgündür ve ÖSYM soru tarzında yazılmıştır. Derse bakmadan çöz. Üreteçlerin iç direnci önemsiz, bağlantı telleri dirençsiz, lamba dirençleri sabit kabul edilir. Parlaklığın güçle orantılı olduğunu, seride akımın, paralelde gerilimin ortak olduğunu unutma.

## Isınma

### Soru 1 · Kolay
220 V'luk prize takılan bir ütüden 5 A akım geçiyor.

Ütünün gücü kaç watt'tır?

A) 44
B) 225
C) 1100
D) 2200
E) 5500

**Cevap:** C
**Çözüm:** $P = V \cdot I = 220 \cdot 5 = 1100$ W. $44$ gerilimi akıma bölmektir ($\frac{220}{5}$), bu direnç değeridir (Ω). $225$ toplamaktır. $2200$ sonucu gereksiz yere 2 ile çarpmaktır. $5500$ ise $I^2 \cdot V$ yazmaktır; $I^2$ yalnızca dirençle çarpılır ($I^2 R$).

### Soru 2 · Kolay
Gücü 2 kW olan bir elektrikli fırın 3 saat çalıştırılıyor. Elektriğin 1 kWh'i 3 TL'dir.

Fırının harcadığı elektriğin bedeli kaç TL'dir?

A) 2
B) 6
C) 9
D) 18
E) 18000

**Cevap:** D
**Çözüm:** Enerji $E = P \cdot t = 2 \text{ kW} \cdot 3 \text{ h} = 6$ kWh. Bedel $6 \cdot 3 = 18$ TL. $6$ enerjiyi bulup fiyatla çarpmayı unutmaktır. $2$ enerjiyi fiyata bölmektir. $9$ gücü hesaba katmamaktır ($3 \cdot 3$). $18000$ gücü watt olarak almaktır (2000 W); fiyat kWh başına verildiği için güç kW olmalıdır.

### Soru 3 · Kolay
Evde kullanılan elektrikli araçlar elektrik enerjisini başka enerji türlerine dönüştürür.

Aşağıdaki eşleştirmelerden hangisi **yanlıştır**?

A) Elektrikli fırın: elektrik → ışık + ses
B) Ütü: elektrik → ısı
C) Elektrikli süpürge: elektrik → kinetik + ısı
D) Televizyon: elektrik → ışık + ses + ısı
E) Çamaşır makinesi: elektrik → kinetik + ısı

**Cevap:** A
**Çözüm:** Elektrikli fırının işi yemeği ısıtmaktır; elektrik enerjisini başlıca **ısıya** dönüştürür, "ışık + ses" eşleştirmesi yanlıştır. Ütü ısı üretir (B). Süpürgenin ve çamaşır makinesinin motoru hareket (kinetik) enerjisi üretir, motor da ısınır (C, E). Televizyon ekranıyla ışık, hoparlörüyle ses üretir ve ısınır (D).

## Orta

### Soru 4 · Orta
Dirençleri 2 Ω ve 6 Ω olan iki direnç seri bağlanarak 16 V'luk bir üretecin uçlarına bağlanıyor.

6 Ω'luk direncin gücü kaç watt'tır?

A) 8
B) 12
C) 24
D) 32
E) 96

**Cevap:** C
**Çözüm:** Eşdeğer direnç $2 + 6 = 8$ Ω, akım $I = \frac{16}{8} = 2$ A. Seride akım ortaktır: $P = I^2 R = 2^2 \cdot 6 = 24$ W. $8$, 2 Ω'luk direncin gücüdür ($4 \cdot 2$). $12$, 6 Ω'luk direncin gerilimidir (V), güç değil. $32$ devrenin toplam gücüdür ($16 \cdot 2$). $96$ üretecin gerilimini dirence ait sanıp $16 \cdot 6$ yapmaktır.

### Soru 5 · Orta
Dirençleri $R_K = 3$ Ω ve $R_L = 6$ Ω olan K ve L lambaları paralel bağlanarak 12 V'luk bir üretecin uçlarına bağlanıyor.

L lambasının gücünün K lambasının gücüne oranı $\frac{P_L}{P_K}$ kaçtır?

A) $\frac{1}{4}$
B) $\frac{1}{2}$
C) $1$
D) $2$
E) $4$

**Cevap:** B
**Çözüm:** Paralelde gerilim ortaktır (12 V). $P = \frac{V^2}{R}$: $P_K = \frac{144}{3} = 48$ W, $P_L = \frac{144}{6} = 24$ W, oran $\frac{24}{48} = \frac{1}{2}$. $2$ cevabı $P = I^2 R$ ile "büyük direnç büyük güç" diye düşünmektir; bu yalnızca seride geçerlidir. $\frac{1}{4}$ ve $4$ dirençlerin oranının karesini almaktır.

### Soru 6 · Orta
Özdeş K, L, M, N lambaları ve iç direnci önemsiz bir üreteçle şekildeki devre kuruluyor.

![Altta V gerilimli üreteç. Sol kenarda, üreteç ile sol düğüm noktası arasında K lambası var. Düğümden sonra iki kol: üst kolda tek başına L lambası, orta kolda seri bağlı M ve N lambaları. Kollar sağdaki düğümde birleşip üretecin öbür ucuna dönüyor.](gorsel/tyt-fizik/07-04-soru6.svg "K ana kolda; L bir kolda tek, M ve N öbür kolda seri.")

Lambaların parlaklıkları arasındaki ilişki nedir?

A) $K = L > M = N$
B) $L > K > M = N$
C) $K > L = M = N$
D) $M = N > L > K$
E) $K > L > M = N$

**Cevap:** E
**Çözüm:** Lambalar özdeş olduğu için akımlarını karşılaştırmak yeter. Ana kol akımı $I$ K'dan geçer. Düğümde akım iki kola ayrılır: L kolunun direnci $R$, M-N kolununki $2R$'dir. Paralelde akım dirençle ters orantılı paylaşılır: L'den $\frac{2I}{3}$, M ve N'den $\frac{I}{3}$ geçer. Sıralama $K > L > M = N$. A, L'yi ana kolda sanır. C, kollara ayrılan akımı eşit paylaştırır. D, "seri bağlı lambalar daha parlaktır" diye ezber kurar.

### Soru 7 · Orta
Bir elektrikli ısıtıcının direnç teli kısaltılarak direnci yarıya indiriliyor. Isıtıcı yine aynı prize (sabit gerilime) takılıyor.

Isıtıcının gücü ilk gücünün kaç katı olur?

A) $\frac{1}{4}$
B) $\frac{1}{2}$
C) $1$
D) $2$
E) $4$

**Cevap:** D
**Çözüm:** Prizin gerilimi değişmez; bu yüzden $P = \frac{V^2}{R}$ kullanılır. $R$ yarıya inince $P$ 2 katına çıkar. $\frac{1}{2}$ cevabı $P = I^2 R$ formülünde akımı sabit sanmaktır; oysa direnç azalınca akım artar. $4$, gerilim 2 katına çıktığında olan değişimle karıştırmaktır.

## ÖSYM tarzı

### Soru 8 · ÖSYM tarzı
K lambasının etiketinde "220 V – 60 W", L lambasının etiketinde "220 V – 100 W" yazıyor. Lambaların dirençleri sabittir.

Buna göre,

I. K lambasının direnci L lambasınınkinden büyüktür.
II. İki lamba seri bağlanıp 220 V'luk gerilime bağlanırsa L lambası daha parlak yanar.
III. İki lamba paralel bağlanıp 220 V'luk gerilime bağlanırsa L lambası daha parlak yanar.

yargılarından hangileri doğrudur?

A) Yalnız I
B) Yalnız II
C) I ve II
D) I ve III
E) I, II ve III

**Cevap:** D
**Çözüm:** Etiket gücü 220 V'taki güçtür; $R = \frac{V^2}{P}$ olduğundan aynı gerilimde gücü küçük olanın direnci büyüktür: $R_K \approx 807$ Ω, $R_L = 484$ Ω (I doğru). Seride akım ortaktır, $P = I^2 R$: direnci büyük K daha parlak yanar (II yanlış). Paralelde her ikisi 220 V alır ve etiket güçleriyle yanar; L (100 W) daha parlaktır (III doğru). II'yi doğru sanan, etiketteki gücün her bağlantıda geçerli olduğunu düşünür.

### Soru 9 · ÖSYM tarzı
Aynı prize (aynı gerilime) ayrı ayrı takılan X ve Y ısıtıcılarının harcadığı elektrik enerjisinin zamanla değişimi grafikteki gibidir.

![Yatay eksen zaman (0–30 s), dikey eksen enerji (0–60 kJ). Kırmızı X doğrusu orijinden 20 s, 60 kJ noktasına; mavi Y doğrusu orijinden 30 s, 30 kJ noktasına gidiyor. Bu noktalardan eksenlere kesikli çizgiler var.](gorsel/tyt-fizik/07-04-soru9.svg "Doğrunun eğimi, birim zamanda harcanan enerjidir.")

Buna göre ısıtıcıların dirençlerinin oranı $\frac{R_X}{R_Y}$ kaçtır?

A) $\frac{1}{9}$
B) $\frac{1}{3}$
C) $1$
D) $3$
E) $9$

**Cevap:** B
**Çözüm:** Eğim gücü verir: $P_X = \frac{60\,000}{20} = 3000$ W, $P_Y = \frac{30\,000}{30} = 1000$ W. Gerilim aynı olduğu için $P = \frac{V^2}{R}$, yani $R$ güçle ters orantılıdır: $\frac{R_X}{R_Y} = \frac{P_Y}{P_X} = \frac{1}{3}$. $3$ cevabı "gücü büyük olanın direnci de büyüktür" diye düşünmektir. $\frac{1}{9}$ ve $9$ oranın karesini almaktır. $1$, aynı prize takılan ısıtıcıların dirençlerini de eşit sanmaktır.

### Soru 10 · ÖSYM tarzı
Bir evde kullanılan dört elektrikli aracın gücü ve günlük kullanım süresi tablodaki gibidir.

| Araç | Güç (kW) | Günlük süre (saat) |
|---|---|---|
| Su ısıtıcısı | 2 | 0,25 |
| Buzdolabı | 0,15 | 24 |
| Televizyon | 0,1 | 5 |
| Çamaşır makinesi | 0,8 | 1,5 |

Buna göre,

I. Günlük en çok elektrik enerjisini buzdolabı harcar.
II. Su ısıtıcısının ve televizyonun günlük harcadığı enerjiler eşittir.
III. Gücü en büyük olan araç, günlük en çok enerjiyi harcayan araçtır.

yargılarından hangileri doğrudur?

A) Yalnız I
B) Yalnız II
C) I ve II
D) I ve III
E) I, II ve III

**Cevap:** C
**Çözüm:** $E = P \cdot t$: su ısıtıcısı $2 \cdot 0{,}25 = 0{,}5$ kWh, buzdolabı $0{,}15 \cdot 24 = 3{,}6$ kWh, televizyon $0{,}1 \cdot 5 = 0{,}5$ kWh, çamaşır makinesi $0{,}8 \cdot 1{,}5 = 1{,}2$ kWh. En çok buzdolabı harcar (I doğru); su ısıtıcısı ile televizyon eşittir (II doğru). Gücü en büyük olan su ısıtıcısıdır ama günlük enerjisi en küçüklerdendir (III yanlış). Harcanan enerji yalnızca güce değil, süreye de bağlıdır.

### Soru 11 · ÖSYM tarzı
Özdeş K, L, M lambaları, bir S anahtarı ve iç direnci önemsiz bir üreteçle şekildeki devre kuruluyor. S anahtarı başlangıçta açıktır.

![Altta V gerilimli üreteç. Sol kenarda, üreteç ile sol düğüm noktası arasında K lambası var. Düğümden sonra iki kol: üst kolda L lambası, orta kolda M lambası ve ona seri bağlı açık S anahtarı. Kollar sağdaki düğümde birleşiyor.](gorsel/tyt-fizik/07-04-soru11.svg "S açıkken M kolundan akım geçmez.")

S anahtarı kapatılırsa K ve L lambalarının parlaklıkları nasıl değişir?

A) K artar, L azalır.
B) K artar, L değişmez.
C) K değişmez, L azalır.
D) K azalır, L artar.
E) K değişmez, L değişmez.

**Cevap:** A
**Çözüm:** S açıkken K ve L seri bağlıdır; her biri $\frac{V}{2}$ alır. S kapanınca L ile M paralel olur, bu kısmın direnci $\frac{R}{2}$'ye iner. Eşdeğer direnç $R + \frac{R}{2} = \frac{3R}{2}$ olur; ana kol akımı artar. K'nın gerilimi $\frac{2V}{3}$'e çıkar, parlaklığı **artar**. Paralel kısma kalan gerilim $\frac{V}{3}$'e iner; L'nin parlaklığı **azalır**. B, L'nin üretece doğrudan bağlı olduğunu sanır; oysa önünde seri K lambası vardır. C ve E, ana kol akımının değiştiğini görmez.

### Soru 12 · ÖSYM tarzı
Bir apartman dairesinde elektrik güvenliği üzerine şu bilgiler veriliyor:

I. Sigorta, devreden geçen akım belli bir değeri aşınca devreyi keserek tesisatı korur.
II. Topraklama hattı, cihazın metal gövdesine kaçan akımı toprağa ileterek çarpılma riskini azaltır.
III. Aynı prize çok sayıda yüksek güçlü cihaz bağlamak, hattan geçen akımı artırarak kabloların aşırı ısınmasına yol açabilir.

yargılarından hangileri doğrudur?

A) Yalnız I
B) Yalnız II
C) I ve II
D) II ve III
E) I, II ve III

**Cevap:** E
**Çözüm:** Sigorta aşırı akımda (aşırı yüklenme, kısa devre) devreyi keser (I doğru). Topraklama, kaçak akıma insan vücudundan daha kolay bir yol açar ve akımı toprağa iletir (II doğru). Aynı gerilimde her yeni cihaz hattan ek akım çeker; toplam akım büyüdükçe kablodaki ısı ($I^2 R t$) artar ve yangın riski doğar (III doğru). III'ü yanlış sayan, paralel bağlı cihazların akımlarının hatta toplandığını gözden kaçırır.
