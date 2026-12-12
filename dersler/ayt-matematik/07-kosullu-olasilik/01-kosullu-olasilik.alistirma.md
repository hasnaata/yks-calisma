---
baslik: Koşullu Olasılık · Alıştırma
ders: ayt-matematik
soru: 12
guncelleme: 2026-12-12
---
# Alıştırma: Koşullu Olasılık

Sorular özgündür ve ÖSYM soru tarzında yazılmıştır. Derse bakmadan çöz.

## Isınma

### Soru 1 · Kolay
Bir zar atılıyor. Gelen sayının $4$'ten küçük olduğu bilindiğine göre çift sayı olma olasılığı kaçtır?

A) $\frac{1}{6}$
B) $\frac{1}{3}$
C) $\frac{1}{2}$
D) $\frac{2}{3}$
E) $\frac{5}{6}$

**Cevap:** B
**Çözüm:** Yeni örnek uzay $\{1, 2, 3\}$, içinde çift sayı yalnız $2$: $P = \frac{1}{3}$. $\frac{1}{6}$, $2$'yi bütün örnek uzaya bölmektir; $\frac{1}{2}$, koşulu kullanmadan çift gelme olasılığıdır.

### Soru 2 · Kolay
$A$ ve $B$ aynı örnek uzayda iki olaydır. $P(B) = 0{,}4$ ve $P(A \mid B) = 0{,}3$ olduğuna göre $P(A \cap B)$ kaçtır?

A) $0{,}12$
B) $0{,}3$
C) $0{,}4$
D) $0{,}7$
E) $0{,}75$

**Cevap:** A
**Çözüm:** Çarpma kuralı: $P(A \cap B) = P(B) \cdot P(A \mid B) = 0{,}4 \cdot 0{,}3 = 0{,}12$. $0{,}75$, çarpmak yerine bölen birinin cevabıdır ($0{,}3 \div 0{,}4$); $0{,}7$ ise iki olasılığı toplamaktır.

### Soru 3 · Kolay
Bir kurstaki 40 öğrencinin gruplara ve cinsiyete göre dağılımı tabloda verilmiştir.

| | Kız | Erkek |
|---|---|---|
| Sayısal grup | 10 | 14 |
| Eşit ağırlık grubu | 9 | 7 |

Rastgele seçilen öğrencinin eşit ağırlık grubunda olduğu bilindiğine göre kız olma olasılığı kaçtır?

A) $\frac{9}{40}$
B) $\frac{7}{16}$
C) $\frac{9}{19}$
D) $\frac{1}{2}$
E) $\frac{9}{16}$

**Cevap:** E
**Çözüm:** Eşit ağırlık grubunda $9 + 7 = 16$ öğrenci var; yeni örnek uzay budur. İçindeki kızlar 9: $P = \frac{9}{16}$. $\frac{9}{19}$, koşulu ters çevirip kızlar ($19$) içindeki eşit ağırlıkçıların oranını bulmaktır; $\frac{9}{40}$, bütün kursa bölmektir.

## Orta

### Soru 4 · Orta
İki zar birlikte atılıyor. Üst yüze gelen sayıların toplamının $7$ olduğu bilindiğine göre zarlardan birinin $2$ olma olasılığı kaçtır?

A) $\frac{1}{18}$
B) $\frac{1}{6}$
C) $\frac{1}{3}$
D) $\frac{1}{2}$
E) $\frac{2}{3}$

**Cevap:** C
**Çözüm:** Toplamı 7 olan sıralı ikililer $(1, 6), (2, 5), (3, 4), (4, 3), (5, 2), (6, 1)$: 6 tane. Bunlardan birinde 2 bulunanlar $(2, 5)$ ve $(5, 2)$: $P = \frac{2}{6} = \frac{1}{3}$. $(2, 5)$ ile $(5, 2)$'yi tek sayan $\frac{1}{6}$ bulur; $\frac{1}{18}$, $2$'yi $36$'ya bölmektir.

### Soru 5 · Orta
$A$ ve $B$ aynı örnek uzayda iki olaydır.

$$P(A) = 0{,}6, \qquad P(B \mid A) = 0{,}5, \qquad P(A \cup B) = 0{,}7$$

olduğuna göre $P(A \mid B)$ kaçtır?

A) $0{,}3$
B) $0{,}5$
C) $0{,}6$
D) $0{,}75$
E) $0{,}8$

**Cevap:** D
**Çözüm:** $P(A \cap B) = P(A) \cdot P(B \mid A) = 0{,}6 \cdot 0{,}5 = 0{,}3$. $P(B) = P(A \cup B) - P(A) + P(A \cap B) = 0{,}7 - 0{,}6 + 0{,}3 = 0{,}4$. $P(A \mid B) = \frac{0{,}3}{0{,}4} = 0{,}75$. $0{,}5$, verilen $P(B \mid A)$'yı aynen yazmaktır; $0{,}3$, kesişimde durmaktır; $0{,}6$, koşulu kullanmadan $P(A)$'yı yazmaktır.

### Soru 6 · Orta
Bir torbada 3 kırmızı ve 5 beyaz bilye vardır. Torbadan art arda, geri atılmadan iki bilye çekiliyor.

Birinci bilyenin kırmızı, ikinci bilyenin beyaz olma olasılığı kaçtır?

A) $\frac{15}{64}$
B) $\frac{15}{56}$
C) $\frac{3}{8}$
D) $\frac{15}{28}$
E) $\frac{5}{8}$

**Cevap:** B
**Çözüm:** $P(\text{1. kırmızı}) = \frac{3}{8}$. Kırmızı çekildikten sonra torbada 7 bilye, 5'i beyaz: $P(\text{2. beyaz} \mid \text{1. kırmızı}) = \frac{5}{7}$. Çarpma kuralıyla $\frac{3}{8} \cdot \frac{5}{7} = \frac{15}{56}$. $\frac{15}{64}$, torbayı güncellemeyip iadeli çekiliş gibi hesaplamaktır; $\frac{15}{28}$, sırayı gözetmeden "biri kırmızı, biri beyaz" olasılığını bulmaktır, oysa soru önce kırmızı sonra beyaz istiyor.

### Soru 7 · Orta
$A$ ve $B$ aynı örnek uzayda iki olaydır. $P(B) = 0{,}6$ ve $P(A \cap B) = 0{,}15$ olduğuna göre $P(A' \mid B)$ kaçtır?

A) $0{,}25$
B) $0{,}4$
C) $0{,}45$
D) $0{,}75$
E) $0{,}85$

**Cevap:** D
**Çözüm:** $P(A \mid B) = \frac{0{,}15}{0{,}6} = 0{,}25$. $B$ bilindiğinde $A$ ya gerçekleşir ya gerçekleşmez: $P(A' \mid B) = 1 - 0{,}25 = 0{,}75$. $0{,}25$, tümleyeni almayı unutmaktır; $0{,}85$, $1 - 0{,}15$ işlemiyle koşulu hiç kullanmamaktır.

## ÖSYM tarzı

### Soru 8 · ÖSYM tarzı
Bir okulda öğrencilerin $\%60$'ı okula servisle gelmektedir. Servisle gelen öğrencilerin $\%25$'i 9. sınıf öğrencisidir.

Bu okuldan rastgele seçilen bir öğrencinin servisle gelen bir 9. sınıf öğrencisi olma olasılığı kaçtır?

A) $0{,}15$
B) $0{,}25$
C) $0{,}35$
D) $0{,}4$
E) $0{,}85$

**Cevap:** A
**Çözüm:** $S$: servisle gelme, $D$: 9. sınıf olma. Verilenler $P(S) = 0{,}6$ ve $P(D \mid S) = 0{,}25$. İstenen $P(S \cap D) = 0{,}6 \cdot 0{,}25 = 0{,}15$. $0{,}25$, koşullu olasılığı istenen olasılık sanmaktır; $0{,}35$ ve $0{,}85$, yüzdeleri çıkarıp toplamaktır.

### Soru 9 · ÖSYM tarzı
Bir sınıftaki 40 öğrencinin basketbol ve voleybol oynama durumu aşağıdaki şemada gösterilmiştir. Şemadaki sayılar o bölgedeki öğrenci sayısıdır.

![Dikdörtgen içinde kesişen iki çember: Basketbol ve Voleybol. Yalnız basketbol bölgesinde 12, kesişimde 8, yalnız voleybol bölgesinde 10, çemberlerin dışında 10 yazıyor.](gorsel/ayt-matematik/07-01-soru9.svg "Hangi çemberin yeni örnek uzay olduğuna karar ver.")

Bu sınıftan rastgele seçilen bir öğrencinin voleybol oynadığı bilindiğine göre basketbol da oynama olasılığı kaçtır?

A) $\frac{1}{5}$
B) $\frac{2}{5}$
C) $\frac{4}{9}$
D) $\frac{1}{2}$
E) $\frac{2}{3}$

**Cevap:** C
**Çözüm:** Voleybol oynayanlar $10 + 8 = 18$; yeni örnek uzay budur. Bunlardan basketbol da oynayan 8: $P = \frac{8}{18} = \frac{4}{9}$. $\frac{2}{5}$, koşulu ters çevirip basketbolcular ($20$) içindeki voleybolcuların oranını bulmaktır; $\frac{1}{5}$, $8$'i bütün sınıfa bölmektir.

### Soru 10 · ÖSYM tarzı
Bir fabrikadaki ürünlerin $\%70$'i A makinesinde, $\%30$'u B makinesinde üretilmektedir. A makinesinin ürettiklerinin $\%2$'si, B makinesinin ürettiklerinin $\%5$'i kusurludur.

Bu fabrikanın ürünlerinden rastgele seçilen birinin kusurlu olduğu bilindiğine göre B makinesinde üretilmiş olma olasılığı kaçtır?

A) $\frac{3}{200}$
B) $\frac{3}{10}$
C) $\frac{14}{29}$
D) $\frac{1}{2}$
E) $\frac{15}{29}$

**Cevap:** E
**Çözüm:** 1000 ürün düşün: A'da 700 ürün, $\%2$'si 14 kusurlu; B'de 300 ürün, $\%5$'i 15 kusurlu. Kusurlu ürünler $14 + 15 = 29$; yeni örnek uzay budur ve 15'i B'nin: $P = \frac{15}{29}$. $\frac{3}{10}$, kusurlu bilgisini kullanmadan B'nin payını yazmaktır; $\frac{14}{29}$, A'nın payıdır; $\frac{3}{200}$, "hem B'de üretilmiş hem kusurlu" olasılığıdır.

### Soru 11 · ÖSYM tarzı
Bir kutuda 1'den 20'ye kadar numaralandırılmış 20 kart vardır. Kutudan rastgele bir kart çekiliyor.

Çekilen kartın numarasının asal sayı **olmadığı** bilindiğine göre tek sayı olma olasılığı kaçtır?

A) $\frac{1}{6}$
B) $\frac{2}{11}$
C) $\frac{1}{4}$
D) $\frac{1}{3}$
E) $\frac{3}{8}$

**Cevap:** C
**Çözüm:** 1–20 arasındaki asal sayılar $2, 3, 5, 7, 11, 13, 17, 19$: 8 tane; asal olmayanlar $20 - 8 = 12$. Bunlardan tek olanlar $1, 9, 15$: $P = \frac{3}{12} = \frac{1}{4}$. $1$'i asal sayan biri asal olmayanları 11, tekleri 2 bulur ve $\frac{2}{11}$ yazar; $1$ asal değildir.

### Soru 12 · ÖSYM tarzı
Bir torbada 2 kırmızı ve 3 mavi bilye vardır. Torbadan aynı anda iki bilye çekiliyor.

Çekilen bilyelerden en az birinin kırmızı olduğu bilindiğine göre ikisinin de kırmızı olma olasılığı kaçtır?

A) $\frac{1}{10}$
B) $\frac{1}{7}$
C) $\frac{1}{5}$
D) $\frac{1}{4}$
E) $\frac{2}{5}$

**Cevap:** B
**Çözüm:** 5 bilyeden ikili seçim $\binom{5}{2} = 10$. İkisi de mavi $\binom{3}{2} = 3$, yani en az biri kırmızı olan seçimler $10 - 3 = 7$; yeni örnek uzay budur. İkisi de kırmızı yalnız 1 seçim: $P = \frac{1}{7}$. $\frac{1}{10}$, koşulu kullanmamaktır; $\frac{1}{4}$, "birinci bilye kırmızı" bilgisi verilmiş gibi düşünüp kalan 4 bilyeden kırmızıyı seçmektir.
