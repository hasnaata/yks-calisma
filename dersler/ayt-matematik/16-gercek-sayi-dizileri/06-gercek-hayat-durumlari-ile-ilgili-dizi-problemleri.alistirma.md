---
baslik: Gerçek Hayat Durumları ile İlgili Dizi Problemleri · Alıştırma
ders: ayt-matematik
soru: 12
guncelleme: 2026-12-12
---
# Alıştırma: Gerçek Hayat Durumları ile İlgili Dizi Problemleri

Sorular özgündür ve ÖSYM soru tarzında yazılmıştır. Derse bakmadan çöz.

## Isınma

### Soru 1 · Kolay
$1, 1, 2, 3, 5, 8, \dots$ Fibonacci dizisinin 9. ve 10. terimlerinin toplamı kaçtır?

A) $89$
B) $110$
C) $144$
D) $178$
E) $233$

**Cevap:** A
**Çözüm:** Terimler $1, 1, 2, 3, 5, 8, 13, 21, 34, 55$: $a_9 = 34$, $a_{10} = 55$, toplam $89$ (bu, $a_{11}$'dir). $144$ ve $233$ sonraki terimlerdir; $110$, $a_{10}$'u iki kez almaktır.

### Soru 2 · Kolay
Bir çalışanın aylık maaşı ilk yıl $30\,000$ TL'dir. Maaş her yıl bir önceki yılın maaşından $1500$ TL fazladır.

Buna göre çalışanın 8. yıldaki aylık maaşı kaç TL'dir?

A) $39\,000$
B) $40\,500$
C) $42\,000$
D) $43\,500$
E) $45\,000$

**Cevap:** B
**Çözüm:** Aritmetik dizi, $a_1 = 30\,000$, $d = 1500$: $a_8 = 30\,000 + 7 \cdot 1500 = 40\,500$. 1. yıldan 8. yıla 7 artış olur; 8 artış sayan $42\,000$ bulur.

### Soru 3 · Kolay
$50\,000$ TL'ye alınan bir cihazın değeri her yıl, o yılın başındaki değerinin %20'si kadar azalıyor.

Buna göre 3 yıl sonra cihazın değeri kaç TL olur?

A) $20\,000$
B) $20\,480$
C) $25\,600$
D) $32\,000$
E) $40\,000$

**Cevap:** C
**Çözüm:** %20 azalış $0{,}8$ ile çarpmaktır: $50\,000 \cdot 0{,}8^3 = 50\,000 \cdot 0{,}512 = 25\,600$. Her yıl ilk değerin %20'sini ($10\,000$ TL) düşen $20\,000$ bulur; $32\,000$ 2 yıl, $20\,480$ 4 yıl sonraki değerdir.

## Orta

### Soru 4 · Orta
27 m yükseklikten bırakılan bir top, yere her çarpışından sonra bir önceki düştüğü yüksekliğin $\frac{2}{3}$'ü kadar yükseliyor.

Top yere 3. kez çarptığı ana kadar toplam kaç metre yol almıştır?

A) $57$
B) $63$
C) $75$
D) $87$
E) $103$

**Cevap:** D
**Çözüm:** Yükseklikler $27, 18, 12$. Yol: ilk düşüş $27$, sonra $18$ çıkış ve $18$ iniş, $12$ çıkış ve $12$ iniş: $27 + 36 + 24 = 87$. Çıkışları saymayan $27 + 18 + 12 = 57$, 2. çarpmada duran $63$, 4. çarpmaya kadar sayan $103$ bulur.

### Soru 5 · Orta
Bir bahçeye sıra sıra fidan dikiliyor. İlk sıraya 12 fidan dikiliyor ve her sıraya bir öncekinden 2 fazla fidan dikiliyor. Toplam 390 fidan dikildiğine göre bahçede kaç sıra vardır?

A) $11$
B) $12$
C) $13$
D) $14$
E) $15$

**Cevap:** E
**Çözüm:** $S_n = \frac{n}{2}\big(24 + 2(n-1)\big) = n(n + 11) = 390$. $n = 15$ sağlar: $15 \cdot 26 = 390$. Kontrol: son sıra $12 + 14 \cdot 2 = 40$, $\frac{15}{2}(12 + 40) = 390$. $S_{14} = 350$ olduğundan 14 sıra yetmez.

### Soru 6 · Orta
$1, 1, 2, 3, 5, 8, \dots$ Fibonacci dizisinin ilk 10 teriminin toplamı kaçtır?

A) $88$
B) $89$
C) $143$
D) $144$
E) $232$

**Cevap:** C
**Çözüm:** İlk $n$ terimin toplamı $a_{n+2} - 1$'dir: $a_{12} - 1 = 144 - 1 = 143$. Kontrol: $1 + 1 + 2 + 3 + 5 + 8 + 13 + 21 + 34 + 55 = 143$. $1$'i çıkarmayı unutan $144$, $a_{11} - 1$ alan $88$ bulur.

### Soru 7 · Orta
Bir kültürde başlangıçta 400 bakteri vardır ve bakteri sayısı her 30 dakikada 2 katına çıkar.

Bakteri sayısı kaç saat sonra $25\,600$ olur?

A) $2{,}5$
B) $3$
C) $3{,}5$
D) $6$
E) $7$

**Cevap:** B
**Çözüm:** $25\,600 \div 400 = 64 = 2^6$, yani 6 kez katlanma. Her katlanma 30 dakika: $6 \cdot 30 = 180$ dakika $= 3$ saat. $6$, katlanma sayısını saat sanmaktır; $25\,600$'ü 7. terim sayıp $7$ katlanma alan $3{,}5$ bulur.

## ÖSYM tarzı

### Soru 8 · ÖSYM tarzı
Bir $(a_n)$ dizisinde her terim, kendinden önceki iki terimin toplamıdır: $n > 2$ için $a_n = a_{n-1} + a_{n-2}$.

$a_1 = 3$ ve $a_5 = 24$ olduğuna göre $a_7$ kaçtır?

A) $24$
B) $39$
C) $48$
D) $57$
E) $63$

**Cevap:** E
**Çözüm:** $a_2 = x$ olsun: $a_3 = 3 + x$, $a_4 = 3 + 2x$, $a_5 = 6 + 3x = 24$, $x = 6$. Dizi $3, 6, 9, 15, 24, 39, 63$; $a_7 = 63$. $39$ altıncı terimdir; $48$, $24$'ü iki katına çıkarıp diziyi geometrik sanmaktır.

### Soru 9 · ÖSYM tarzı
Bir merdiven, her adımda 1 ya da 2 basamak atlanarak çıkılıyor. $n$ basamaklı bir merdivenin kaç farklı biçimde çıkılabileceği $w(n)$ ile gösteriliyor; $w(1) = 1$ ve $w(2) = 2$'dir.

Son adım 1 basamaksa geriye $n - 1$, 2 basamaksa $n - 2$ basamaklık bir merdiven kalır. Bu yüzden $n > 2$ için

$$w(n) = w(n-1) + w(n-2)$$

olur. Buna göre 8 basamaklı bir merdiven kaç farklı biçimde çıkılabilir?

A) $13$
B) $21$
C) $28$
D) $34$
E) $55$

**Cevap:** D
**Çözüm:** $w(1), w(2), \dots$ sırayla $1, 2, 3, 5, 8, 13, 21, 34$; $w(8) = 34$. Diziyi $1, 1, 2, \dots$ diye Fibonacci'den başlatan $21$, bir adım fazla ilerleyen $55$ bulur.

### Soru 10 · ÖSYM tarzı
Bir işletme, bir öğrenciye aylık burs için iki ödeme planı sunuyor:

- **1. plan:** 1. ay $1000$ TL, sonraki her ay bir önceki aydan $200$ TL fazla.
- **2. plan:** 1. ay $100$ TL, sonraki her ay bir önceki ayın 2 katı.

Toplam alınan para bakımından 2. plan, 1. planı ilk kez kaçıncı ayın sonunda geçer?

A) $6$
B) $7$
C) $8$
D) $9$
E) $10$

**Cevap:** B
**Çözüm:** 1. planda $S_n = \frac{n}{2}\big(2000 + 200(n-1)\big)$, 2. planda $S_n = 100(2^n - 1)$. 6. ayın sonunda 1. plan: $9000$, 2. plan: $6300$; 7. ayın sonunda 1. plan: $11\,200$, 2. plan: $12\,700$. İlk kez 7. ayda geçer. Toplamları değil aylık tutarları karşılaştıran (6. ayda 1. plan: $2000$, 2. plan: $3200$) $6$ bulur.

### Soru 11 · ÖSYM tarzı
Bir markette konserve kutuları üçgen biçiminde yığılıyor: en üst sırada 1 kutu var ve aşağı doğru her sırada bir üsttekinden 1 fazla kutu bulunuyor. Yığında toplam 120 kutu var.

Buna göre yığın kaç sıradır?

A) $15$
B) $16$
C) $17$
D) $20$
E) $24$

**Cevap:** A
**Çözüm:** $n$ sırada $1 + 2 + \dots + n = \frac{n(n+1)}{2} = 120$, yani $n(n+1) = 240$, $n = 15$ ($15 \cdot 16 = 240$). Formülü $\frac{n(n-1)}{2}$ diye yazan $16$ bulur.

### Soru 12 · ÖSYM tarzı
Bir aracın değeri her yıl, o yılın başındaki değerinin %20'si kadar azalıyor.

Aracın değeri ilk kez, ilk değerinin yarısından daha aza kaçıncı yılın sonunda düşer?

A) $2$
B) $3$
C) $4$
D) $5$
E) $6$

**Cevap:** C
**Çözüm:** $n$ yıl sonra değer, ilk değerin $0{,}8^n$ katıdır. $0{,}8^3 = 0{,}512 > 0{,}5$, $0{,}8^4 = 0{,}4096 < 0{,}5$; ilk kez 4. yılın sonunda düşer. Her yıl ilk değerin %20'si düşüyormuş gibi hesaplayan ($3 \cdot 20 = 60$) $3$ bulur.
