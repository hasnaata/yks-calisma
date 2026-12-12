---
baslik: Limit Kavramı · Alıştırma
ders: ayt-matematik
soru: 12
guncelleme: 2026-12-12
---
# Alıştırma: Limit Kavramı

Sorular özgündür ve ÖSYM soru tarzında yazılmıştır. Derse bakmadan çöz.

## Isınma

### Soru 1 · Kolay
Aşağıdakilerden hangisi $x \to (-1)^+$ yaklaşımına uygun bir değerler dizisidir?

A) $-1{,}1;\ -1{,}01;\ -1{,}001; \dots$
B) $0{,}9;\ 0{,}99;\ 0{,}999; \dots$
C) $-0{,}9;\ -0{,}99;\ -0{,}999; \dots$
D) $1{,}1;\ 1{,}01;\ 1{,}001; \dots$
E) $-0{,}9;\ -0{,}99;\ -1; \dots$

**Cevap:** C
**Çözüm:** $x \to (-1)^+$, $-1$'den büyük değerlerle azalarak $-1$'e yaklaşmaktır: $-0{,}9 > -0{,}99 > -0{,}999 > -1$. A $-1$'e soldan yaklaşır; B ve D $1$'e yaklaşır. E'de $x$, $-1$ değerini alıyor; yaklaşmada $x$ bu değeri almaz.

### Soru 2 · Kolay
Bir $f$ fonksiyonunun $x = 1$ yakınındaki bazı değerleri tabloda verilmiştir.

| $x$ | $0{,}9$ | $0{,}99$ | $0{,}999$ | $1{,}001$ | $1{,}01$ | $1{,}1$ |
|---|---|---|---|---|---|---|
| $f(x)$ | $1{,}9$ | $1{,}99$ | $1{,}999$ | $5{,}003$ | $5{,}03$ | $5{,}3$ |

Değerler bu biçimde değişmeye devam ettiğine göre $\lim\limits_{x \to 1^-} f(x) + \lim\limits_{x \to 1^+} f(x)$ toplamı kaçtır?

A) $2$
B) $4$
C) $5$
D) $7$
E) $10$

**Cevap:** D
**Çözüm:** Soldan gelen değerler ($0{,}9;\ 0{,}99; \dots$) $2$'ye, sağdan gelen değerler ($1{,}1;\ 1{,}01; \dots$) $5$'e yaklaşıyor. Toplam $2 + 5 = 7$. İki tek yönlü limit farklı olduğu için $\lim\limits_{x \to 1} f(x)$ yoktur, ama soru onu sormuyor.

### Soru 3 · Kolay
Aşağıda $f$ fonksiyonunun grafiği verilmiştir.

![Koordinat düzleminde yükselen bir doğru, y eksenini 1'de kesiyor. Doğru üzerinde (2, 3) noktasında içi boş daire var; bu dairenin altında (2, 1) noktasında dolu bir nokta duruyor.](gorsel/ayt-matematik/17-01-soru3.svg "İçi boş daire ve dolu noktanın yüksekliklerine bak.")

Buna göre $\lim\limits_{x \to 2} f(x) + f(2)$ toplamı kaçtır?

A) $2$
B) $4$
C) $5$
D) $6$
E) $8$

**Cevap:** B
**Çözüm:** $x$ iki taraftan $2$'ye yaklaşırken doğru $3$ yüksekliğine gidiyor: limit $3$. Dolu nokta $f(2) = 1$'dir. Toplam $3 + 1 = 4$. Limit yerine de dolu noktayı okuyan $2$, fonksiyon değerini de $3$ sanan $6$ bulur.

## Orta

### Soru 4 · Orta
Aşağıda $f$ fonksiyonunun grafiği verilmiştir.

![Koordinat düzleminde iki doğru parçası. Soldaki parça azalarak (1, 2) noktasındaki içi boş daireye iniyor. Sağdaki parça (1, 4) noktasındaki dolu noktadan başlayıp yükseliyor.](gorsel/ayt-matematik/17-01-soru4.svg "Dolu nokta hangi parçada?")

Buna göre $\lim\limits_{x \to 1^-} f(x) + \lim\limits_{x \to 1^+} f(x) + f(1)$ toplamı kaçtır?

A) $6$
B) $7$
C) $8$
D) $9$
E) $10$

**Cevap:** E
**Çözüm:** Sol parça $2$'ye yaklaşıyor, sağ parça $4$'ten başlıyor: soldan limit $2$, sağdan limit $4$. Dolu nokta sağ parçada, $f(1) = 4$. Toplam $2 + 4 + 4 = 10$. $f(1)$'i içi boş daireden okuyan $8$, $f(1)$'i unutan $6$ bulur.

### Soru 5 · Orta
Bir $f$ fonksiyonu için

$$\lim_{x \to 2^-} f(x) = 3, \qquad \lim_{x \to 2^+} f(x) = 3$$

olduğu ve $f$'nin $x = 2$'de **tanımsız** olduğu biliniyor. Buna göre

I. $\lim\limits_{x \to 2} f(x) = 3$

II. $f(2) = 3$

III. $f$'nin grafiğinde $(2, 3)$ noktasında içi boş bir daire (delik) vardır.

ifadelerinden hangileri doğrudur?

A) Yalnız I
B) Yalnız II
C) I ve II
D) I ve III
E) II ve III

**Cevap:** D
**Çözüm:** Sağdan ve soldan limitler eşit, limit $3$'tür: I doğru. $f$, $2$'de tanımsız olduğu için $f(2)$ diye bir değer yoktur: II yanlış. Eğri iki taraftan $3$ yüksekliğine gidiyor ama $x = 2$'de fonksiyonun değeri yok; grafikte $(2, 3)$ noktasında içi boş daire (delik) kalır: III doğru.

### Soru 6 · Orta
Aşağıda $f$ fonksiyonunun grafiği verilmiştir.

![Koordinat düzleminde parçalı bir grafik. Soldaki doğru parçası (−1, 2) noktasındaki içi boş daireye yükseliyor. (−1, 1) dolu noktasından başlayan parça orijine iniyor, orada sivri bir köşe yapıp yükseliyor; (1, 1) noktasında içi boş daire var ve onun üstünde (1, 3) dolu noktası duruyor; parça (3, 3) içi boş dairesine kadar çıkıyor. (3, 1) dolu noktasından başlayan son parça azalıyor.](gorsel/ayt-matematik/17-01-soru6.svg "Her kopukluğun iki yanındaki yüksekliklere bak. Orijindeki köşe kopukluk mu?")

Buna göre $-3 < x < 4$ aralığındaki tam sayılardan kaç tanesinde $f$'nin limiti **yoktur**?

A) $1$
B) $2$
C) $3$
D) $4$
E) $5$

**Cevap:** B
**Çözüm:** $x = -1$'de soldan $2$, sağdan $1$; $x = 3$'te soldan $3$, sağdan $1$: bu iki noktada limit yoktur. $x = 1$'de iki taraf da $1$'e gidiyor, limit $1$'dir (dolu nokta yalnızca $f(1) = 3$). $x = 0$'daki köşe kopukluk değildir. Cevap $2$; deliği de sayan $3$ bulur.

### Soru 7 · Orta
Bir $f$ fonksiyonu için

$$\lim_{x \to 3^-} f(x) = 2a - 7, \qquad \lim_{x \to 3^+} f(x) = 11 - a$$

veriliyor. $\lim\limits_{x \to 3} f(x)$ var olduğuna göre bu limitin değeri kaçtır?

A) $5$
B) $6$
C) $8$
D) $11$
E) $12$

**Cevap:** A
**Çözüm:** Limitin var olması için iki tek yönlü limit eşit olmalı: $2a - 7 = 11 - a$, $3a = 18$, $a = 6$. Limit $2 \cdot 6 - 7 = 5$; kontrol: $11 - 6 = 5$. $6$, limiti değil $a$'yı verir.

## ÖSYM tarzı

### Soru 8 · ÖSYM tarzı
Bir otoparkta ücret şöyle hesaplanıyor: ilk 1 saat (1 saat dahil) için $20$ TL, ikinci saat için $15$ TL daha, sonraki her başlamış saat için $10$ TL daha. Otoparkta $t$ saat ($0 < t \le 3$) kalan aracın ödediği ücret $f(t)$ TL'dir. Örneğin $f(1) = 20$, $f(1{,}5) = 35$ olur.

Buna göre aşağıdakilerden hangisi **yanlıştır**?

A) $\lim\limits_{t \to 0{,}5} f(t) = 20$
B) $\lim\limits_{t \to 1^-} f(t) = 20$
C) $\lim\limits_{t \to 2} f(t) = 35$
D) $\lim\limits_{t \to 2^+} f(t) = 45$
E) $\lim\limits_{t \to 2{,}5} f(t) = 45$

**Cevap:** C
**Çözüm:** Ücret $0 < t \le 1$ için $20$, $1 < t \le 2$ için $35$, $2 < t \le 3$ için $45$ TL'dir. $t = 2$'de soldan limit $35$, sağdan limit $45$; farklı oldukları için $\lim\limits_{t \to 2} f(t)$ yoktur, C yanlıştır. $f(2) = 35$ olması limitin var olduğunu göstermez. Öbür seçeneklerdeki değerler doğrudur.

### Soru 9 · ÖSYM tarzı
Aşağıda $f$ fonksiyonunun grafiği verilmiştir.

![Koordinat düzleminde parçalı bir grafik. Soldaki doğru parçası (−2, 3) noktasındaki içi boş daireye yükseliyor; bu dairenin altında (−2, 1) dolu noktası duruyor. (−2, 3)'ten başlayan eğri azalarak (2, 1) dolu noktasına iniyor; x = 1'de eğride kopukluk yok. (2, 3) noktasındaki içi boş daireden başlayan son parça yükseliyor.](gorsel/ayt-matematik/17-01-soru9.svg "Üç noktaya bak: x = −2, x = 1 ve x = 2.")

Buna göre

I. $\lim\limits_{x \to -2} f(x) = 3$

II. $\lim\limits_{x \to 1} f(x) = f(1)$

III. $\lim\limits_{x \to 2} f(x)$ yoktur.

ifadelerinden hangileri doğrudur?

A) Yalnız I
B) Yalnız III
C) I ve II
D) II ve III
E) I, II ve III

**Cevap:** E
**Çözüm:** $x = -2$'de eğri iki taraftan $3$'e gidiyor; $f(-2) = 1$ olması limiti değiştirmez: I doğru. $x = 1$'de kopukluk yok, kritik nokta değil; limit $f(1)$'e eşittir: II doğru. $x = 2$'de soldan $1$, sağdan $3$: limit yok, III doğru.

### Soru 10 · ÖSYM tarzı
Aşağıda $f$ fonksiyonunun grafiği verilmiştir.

![Koordinat düzleminde üç parçalı bir grafik. İlk parça yükselerek (1, 4) noktasındaki içi boş daireye gidiyor. İkinci parça (1, 3) dolu noktasından başlayıp azalarak (3, 2) noktasındaki içi boş daireye iniyor. Üçüncü parça (3, 4) dolu noktasından başlayıp (4, 5) noktasından geçerek yükseliyor.](gorsel/ayt-matematik/17-01-soru10.svg "Önce a'yı bul, sonra grafikte x = a noktasına git.")

$$\lim_{x \to 1^+} f(x) = a \quad \text{ve} \quad \lim_{x \to a^-} f(x) = b$$

olduğuna göre $a + b$ toplamı kaçtır?

A) $5$
B) $6$
C) $7$
D) $8$
E) $9$

**Cevap:** A
**Çözüm:** $x$, $1$'e sağdan yaklaşırken ikinci parça $3$'e gidiyor: $a = 3$. Şimdi $x \to 3^-$: ikinci parça $2$'ye iniyor, $b = 2$. Toplam $5$. $b$'yi sağdan ya da $f(3)$'ten okuyan $b = 4$ ile $7$; $a$'yı soldan okuyan $a = 4$, $b = 5$ ile $9$ bulur.

### Soru 11 · ÖSYM tarzı
Bir $f$ fonksiyonunun $x = a$ noktasındaki **sıçraması**

$$S(a) = \lim_{x \to a^+} f(x) - \lim_{x \to a^-} f(x)$$

olarak tanımlanıyor. Aşağıda $f$ fonksiyonunun grafiği verilmiştir.

![Koordinat düzleminde üç parçalı bir grafik. İlk parça azalarak (−1, 1) noktasındaki içi boş daireye iniyor. İkinci parça (−1, 3) dolu noktasından başlayıp yükselerek (2, 4) noktasındaki içi boş daireye çıkıyor. Üçüncü parça (2, 1) dolu noktasından başlayıp yükseliyor.](gorsel/ayt-matematik/17-01-soru11.svg "Tanımdaki sırayı koru: önce sağdan limit, sonra soldan limit.")

Buna göre $S(-1) + S(2)$ kaçtır?

A) $-5$
B) $-3$
C) $-1$
D) $1$
E) $5$

**Cevap:** C
**Çözüm:** $x = -1$'de sağdan $3$, soldan $1$: $S(-1) = 3 - 1 = 2$. $x = 2$'de sağdan $1$, soldan $4$: $S(2) = 1 - 4 = -3$. Toplam $2 + (-3) = -1$. Farkları ters alan $1$, sıçramaların büyüklüklerini toplayan $5$ bulur.

### Soru 12 · ÖSYM tarzı
Bir $f$ fonksiyonunun bazı noktalardaki soldan limitleri, sağdan limitleri ve değerleri tabloda verilmiştir.

| $a$ | $-2$ | $-1$ | $1$ | $3$ | $4$ |
|---|---|---|---|---|---|
| $\lim\limits_{x \to a^-} f(x)$ | $4$ | $0$ | $2$ | $5$ | $-3$ |
| $\lim\limits_{x \to a^+} f(x)$ | $4$ | $0$ | $2$ | $1$ | $-3$ |
| $f(a)$ | $1$ | tanımsız | $2$ | $1$ | $-3$ |

Buna göre tablodaki $a$ değerlerinden $\lim\limits_{x \to a} f(x) = f(a)$ eşitliğini sağlayanların toplamı kaçtır?

A) $1$
B) $2$
C) $3$
D) $4$
E) $5$

**Cevap:** E
**Çözüm:** $a = 1$ ve $a = 4$'te limit vardır ve fonksiyon değerine eşittir. $a = -2$'de limit $4$, $f(-2) = 1$; $a = -1$'de limit $0$ ama $f$ tanımsız; $a = 3$'te limit yoktur (sağdan limitin $f(3)$'e eşit olması yetmez). Toplam $1 + 4 = 5$. Limiti var olan bütün noktaları toplayan $2$ bulur.
