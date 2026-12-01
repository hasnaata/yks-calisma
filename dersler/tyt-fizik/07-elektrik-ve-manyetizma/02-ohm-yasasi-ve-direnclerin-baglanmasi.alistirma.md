---
baslik: Ohm Yasası ve Dirençlerin Bağlanması · Alıştırma
ders: tyt-fizik
soru: 12
guncelleme: 2026-12-01
---
# Alıştırma: Ohm Yasası ve Dirençlerin Bağlanması

Sorular özgündür ve ÖSYM soru tarzında yazılmıştır. Derse bakmadan çöz. Ampermetre ve voltmetreler ideal, bağlantı telleri dirençsiz kabul edilir. Seri devrede akımın, paralel devrede gerilimin aynı olduğunu ve paralel eşdeğer dirençte ters çevirmeyi unutma.

## Isınma

### Soru 1 · Kolay
Bir direncin uçları arasındaki potansiyel farkı 12 V iken direnç üzerinden 3 A akım geçiyor.

Direncin değeri kaç Ω'dur?

A) 0,25
B) 4
C) 9
D) 15
E) 36

**Cevap:** B
**Çözüm:** Ohm yasası: $R = \frac{V}{I} = \frac{12}{3} = 4$ Ω. $0{,}25$ akımı gerilime bölmektir ($\frac{3}{12}$). $36$ gerilim ile akımı çarpmaktır. $9$ ve $15$ fark ve toplamdır; Ohm yasasında böyle işlem yoktur.

### Soru 2 · Kolay
İdeal ampermetre ve ideal voltmetre için aşağıdakilerden hangisi doğrudur?

A) Ampermetre devreye seri bağlanır, iç direnci çok küçüktür.
B) Ampermetre devreye paralel bağlanır, iç direnci çok küçüktür.
C) Voltmetre devreye seri bağlanır, iç direnci çok büyüktür.
D) Voltmetre devreye paralel bağlanır, iç direnci çok küçüktür.
E) Ampermetre devreye seri bağlanır, iç direnci çok büyüktür.

**Cevap:** A
**Çözüm:** Ampermetre akımı ölçtüğü için akımın yolunun üzerine seri bağlanır; devrenin akımını değiştirmemesi için iç direnci çok küçüktür. Paralel bağlanırsa bağlandığı elemanı kısa devre eder (B). Voltmetre paralel bağlanır (C yanlış) ve üzerinden akım geçmemesi için iç direnci çok büyüktür (D yanlış). İç direnci büyük bir ampermetre devrenin akımını azaltır (E).

### Soru 3 · Kolay
10 Ω ve 15 Ω'luk iki direnç birbirine paralel bağlanıyor.

Eşdeğer direnç kaç Ω'dur?

A) 5
B) 6
C) 12,5
D) 25
E) 150

**Cevap:** B
**Çözüm:** İki direnç için çarpım bölü toplam: $R_{eş} = \frac{10 \cdot 15}{10 + 15} = \frac{150}{25} = 6$ Ω. Kontrol: $6$, en küçük direnç olan $10$'dan küçüktür. $25$ seri bağlamadır. $150$ yalnızca çarpımdır, toplama bölünmemiştir. $12{,}5$ ortalama, $5$ ise farktır; paralel eşdeğer direnç bunlarla bulunmaz.

## Orta

### Soru 4 · Orta
Şekildeki devrede $R_1 = 2$ Ω ve $R_2 = 4$ Ω'luk dirençler 12 V'luk bir üretece seri bağlanmıştır.

![R₁ = 2 Ω ve R₂ = 4 Ω dirençleri üst kolda yan yana seri bağlı; alt kolda 12 V'luk üreteç var.](gorsel/tyt-fizik/07-02-soru4.svg "İki direnç tek bir yol üzerinde.")

$R_2$ direncinin uçları arasındaki potansiyel farkı kaç volttur?

A) 2
B) 4
C) 6
D) 8
E) 12

**Cevap:** D
**Çözüm:** Seri bağlamada $R_{eş} = 2 + 4 = 6$ Ω, devrenin akımı $I = \frac{12}{6} = 2$ A ve bu akım iki dirençten de geçer. $V_2 = I \cdot R_2 = 2 \cdot 4 = 8$ V. $4$ V, $R_1$'in gerilimidir. $2$ akımın değeridir. $6$ gerilimi eşit paylaştırmak, $12$ ise seri dirençlerin her birine üretecin tüm gerilimini vermektir.

### Soru 5 · Orta
Şekildeki devrede 4 Ω ve 12 Ω'luk dirençler paralel bağlanmış, ana kola bir ampermetre yerleştirilmiştir. Üretecin gerilimi 12 V'tur.

![Üst kolda 4 Ω, orta kolda 12 Ω'luk direnç paralel bağlı. Sol kolda, üreteç ile kollara ayrılma noktası arasında A yazılı ampermetre var. Altta 12 V'luk üreteç.](gorsel/tyt-fizik/07-02-soru5.svg "Ampermetre kollara ayrılmadan önceki ana kol üzerinde.")

Ampermetre kaç amperi gösterir?

A) 0,75
B) 1
C) 1,5
D) 3
E) 4

**Cevap:** E
**Çözüm:** Paralel kollarda gerilim aynıdır: iki direncin de gerilimi 12 V. Kol akımları $\frac{12}{4} = 3$ A ve $\frac{12}{12} = 1$ A; ana kol akımı $3 + 1 = 4$ A. (Ya da $R_{eş} = \frac{4 \cdot 12}{16} = 3$ Ω, $I = \frac{12}{3} = 4$ A.) $0{,}75$ dirençleri seri sanıp $\frac{12}{16}$ hesaplamaktır. $3$ ve $1$ yalnızca bir kolun akımıdır. $1{,}5$ ise iki direncin ortalamasını (8 Ω) eşdeğer direnç saymaktır.

### Soru 6 · Orta
X ve Y iletkenlerinin uçları arasındaki potansiyel farkına bağlı olarak üzerlerinden geçen akımın grafiği şekildeki gibidir.

![Yatay eksen potansiyel farkı (0–7 V), dikey eksen akım (0–3 A). Kırmızı X doğrusu orijinden 6 V, 3 A noktasına; mavi Y doğrusu orijinden 6 V, 1 A noktasına gidiyor.](gorsel/tyt-fizik/07-02-soru6.svg "Eksenlere dikkat: akım dikey eksende.")

Buna göre X ve Y'nin dirençlerinin oranı $\frac{R_X}{R_Y}$ kaçtır?

A) $\frac{1}{9}$
B) $\frac{1}{6}$
C) $\frac{1}{3}$
D) 2
E) 3

**Cevap:** C
**Çözüm:** Grafikten aynı gerilimde (6 V) okunur: $R_X = \frac{6}{3} = 2$ Ω, $R_Y = \frac{6}{1} = 6$ Ω. $\frac{R_X}{R_Y} = \frac{2}{6} = \frac{1}{3}$. Akım dikey eksende olduğu için eğim $\frac{1}{R}$'dir; dik olan X'in direnci küçüktür. $3$, eğimi direnç sanmaktır. $2$ yalnızca $R_X$'in değeridir. $\frac{1}{6}$ ve $\frac{1}{9}$ ise $R_Y$'yi ters çevirmek ya da oranın karesini almaktır.

### Soru 7 · Orta
Şekildeki devrede $R_1 = 4$ Ω ve $R_2 = 2$ Ω'luk dirençler seri bağlıdır. K anahtarı $R_1$ direncinin iki ucuna bağlıdır ve şekilde açık durumdadır. Üretecin gerilimi 12 V'tur.

![Üst kolda R₁ = 4 Ω ve R₂ = 2 Ω seri bağlı. R₁'in iki ucu, üstünden geçen ve üzerinde açık K anahtarı bulunan bir telle birleştirilmiş. Sol kolda ampermetre, altta 12 V'luk üreteç var.](gorsel/tyt-fizik/07-02-soru7.svg "K anahtarı R₁'e paralel bir tel üzerinde.")

K anahtarı kapatılırsa ampermetre kaç amperi gösterir?

A) 0
B) 2
C) 3
D) 6
E) 9

**Cevap:** D
**Çözüm:** K kapanınca $R_1$'in iki ucu dirençsiz telle birleşir; $R_1$ kısa devre olur ve ondan akım geçmez. Devrede yalnızca $R_2$ kalır: $I = \frac{12}{2} = 6$ A. $2$ A, anahtar açıkkenki akımdır ($\frac{12}{6}$). $3$ A, kısa devre olan direnci $R_2$ sanmaktır. $9$ A, iki direnci paralel sanmaktır. $0$ ise kısa devrede ana kolun akımının kesildiğini sanmaktır; aslında ana kol akımı artar.

## ÖSYM tarzı

### Soru 8 · ÖSYM tarzı
Bir evde buzdolabı, çamaşır makinesi ve televizyon, şebekeye bağlı prizlere takılıdır. Evdeki prizler birbirine paralel bağlıdır.

Bu durumla ilgili,

I. Prizlere takılı cihazların her birinin uçları arasındaki potansiyel farkı aynıdır.
II. Televizyon bozulup çalışmaz hâle gelirse diğer cihazlar çalışmaya devam eder.
III. Prizlere yeni bir cihaz takıldığında şebekeden çekilen toplam akım azalır.

yargılarından hangileri doğrudur?

A) Yalnız I
B) Yalnız III
C) I ve II
D) I ve III
E) II ve III

**Cevap:** C
**Çözüm:** Paralel kolların uçları aynı iki noktaya bağlı olduğu için her cihaz şebekenin aynı gerilimini alır (I doğru). Paralel kollardan biri açılırsa diğer kolların gerilimi ve akımı değişmez; diğer cihazlar çalışır (II doğru). Yeni cihaz yeni bir paralel koldur: eşdeğer direnç azalır, ana koldan çekilen akım **artar** (III yanlış). III'ü içeren seçenekler paralel bağlamayı seri bağlama gibi düşünmekten gelir.

### Soru 9 · ÖSYM tarzı
Bir öğrenci sabit sıcaklıktaki bir telin uçlarına farklı sayıda pil bağlıyor. Her denemede telin uçları arasındaki potansiyel farkını ve telden geçen akımı ölçüp tabloya yazıyor.

| Potansiyel farkı (V) | 3 | 6 | 9 | 12 |
|---|---|---|---|---|
| Akım (A) | 0,5 | 1 | 1,5 | 2 |

Öğrenci bu ölçümlerden,

I. Telin direnci 6 Ω'dur.
II. Telin uçlarındaki potansiyel farkı arttıkça telin direnci artmıştır.
III. Tel 18 V'luk bir üretece bağlansaydı üzerinden 3 A akım geçerdi.

sonuçlarından hangilerini çıkarabilir?

A) Yalnız I
B) Yalnız III
C) I ve II
D) I ve III
E) II ve III

**Cevap:** D
**Çözüm:** Her ölçümde $\frac{V}{I} = \frac{3}{0{,}5} = \frac{6}{1} = \frac{9}{1{,}5} = \frac{12}{2} = 6$ Ω; direnç 6 Ω'dur (I doğru). Oran her denemede aynı olduğu için direnç değişmemiştir; artan akımdır (II yanlış). Direnç sabit olduğundan $I = \frac{18}{6} = 3$ A olur (III doğru). II, tabloda gerilimle birlikte büyüyen sayıları dirence bağlama hatasıdır.

### Soru 10 · ÖSYM tarzı
Bir öğrenci, direnci sabit bir L lambasını bir reostanın P ucuna ve S sürgüsüne bağlayarak şekildeki devreyi kuruyor. Devrede reostanın yalnızca P ile S arasındaki kısmı akım taşımaktadır. Öğrenci S sürgüsünü ok yönünde, Q ucuna doğru kaydırıyor.

![Solda L lambası, sağında P ve Q uçlu uzun bir reosta. Reostanın üstündeki S sürgüsü bir okla reostaya değiyor ve sürgüden çıkan tel üretecin diğer ucuna gidiyor. Sürgünün yanında sağa, Q'ya doğru mavi bir ok var. Altta üreteç.](gorsel/tyt-fizik/07-02-soru10.svg "Sürgü ok yönünde kaydırılıyor.")

Sürgü kaydırıldıktan sonra,

I. Devrenin eşdeğer direnci artar.
II. Lambadan geçen akım azalır.
III. Lambanın uçları arasındaki potansiyel farkı azalır.

yargılarından hangileri doğrudur?

A) Yalnız I
B) Yalnız II
C) I ve II
D) II ve III
E) I, II ve III

**Cevap:** E
**Çözüm:** Sürgü Q'ya doğru kayınca reostanın akım taşıyan P–S kısmı uzar; direnç boyla doğru orantılı olduğu için reostanın direnci ve devrenin eşdeğer direnci artar (I doğru). Üretecin gerilimi aynıyken $I = \frac{V}{R_{eş}}$ küçülür (II doğru). Lambanın direnci sabit olduğundan $V_L = I \cdot R_L$ de küçülür (III doğru). III'ü dışarıda bırakan seçenekler, seri devrede gerilimin dirençlere paylaşıldığını unutmaktır: reostanın payı artınca lambanınki azalır.

### Soru 11 · ÖSYM tarzı
Şekildeki devrede 3 Ω ve 6 Ω'luk dirençler 18 V'luk bir üretece paralel bağlanmıştır. Voltmetre 3 Ω'luk direncin uçlarına, ampermetre 6 Ω'luk direncin bulunduğu kola bağlanmıştır.

![Üst kolda 3 Ω'luk direnç ve onun iki ucuna üstten bağlı V yazılı voltmetre var. Alt kolda 6 Ω'luk direnç ve ona seri bağlı A yazılı ampermetre var. İki kol sol ve sağdaki düğüm noktalarında birleşiyor; en altta 18 V'luk üreteç.](gorsel/tyt-fizik/07-02-soru11.svg "Ampermetre yalnızca bir kolun üzerinde.")

Ampermetrenin ve voltmetrenin gösterdiği değerler aşağıdakilerden hangisidir?

A) Ampermetre 2 A, voltmetre 6 V
B) Ampermetre 2 A, voltmetre 18 V
C) Ampermetre 3 A, voltmetre 18 V
D) Ampermetre 6 A, voltmetre 18 V
E) Ampermetre 9 A, voltmetre 18 V

**Cevap:** C
**Çözüm:** Dirençler paralel olduğu için her birinin gerilimi üretecinkine eşittir: voltmetre 18 V gösterir. Ampermetre yalnızca 6 Ω'luk kolun akımını ölçer: $\frac{18}{6} = 3$ A. D'deki 6 A, 3 Ω'luk kolun akımıdır. E'deki 9 A ana kol akımıdır ($6 + 3$); ampermetre ana kolda değildir. A ve B dirençleri seri sanmaktır: $\frac{18}{9} = 2$ A ve 3 Ω'luk direncin payı $2 \cdot 3 = 6$ V.

### Soru 12 · ÖSYM tarzı
Bir uzatma kablosunun prizleri birbirine paralel bağlıdır ve kablo 220 V'luk şebekeye takılıdır. Kablonun sigortası, kablodan geçen toplam akım 10 A'i **aşınca** devreyi kesiyor. Cihazların dirençleri sabit kabul ediliyor:

| Cihaz | K | L | M | N |
|---|---|---|---|---|
| Direnç (Ω) | 44 | 55 | 110 | 40 |

Aşağıdaki cihaz çiftlerinden hangisi uzatma kablosuna aynı anda takılıp çalıştırılırsa sigorta devreyi keser?

A) K ve N
B) K ve L
C) L ve M
D) L ve N
E) M ve N

**Cevap:** A
**Çözüm:** Paralel bağlı her cihaz 220 V alır. Akımlar: $I_K = \frac{220}{44} = 5$ A, $I_L = \frac{220}{55} = 4$ A, $I_M = \frac{220}{110} = 2$ A, $I_N = \frac{220}{40} = 5{,}5$ A. Kablodan geçen akım kol akımlarının toplamıdır: K ve N için $5 + 5{,}5 = 10{,}5$ A, 10 A'i aşar. Diğerleri: K ve L $9$ A, L ve M $6$ A, L ve N $9{,}5$ A, M ve N $7{,}5$ A; hiçbiri 10 A'i aşmaz. Dirençleri toplayıp seri devre gibi hesaplayan öğrenci her çiftte 10 A'den çok daha küçük bir akım bulur ve yanılır.
