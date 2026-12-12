---
baslik: Aritmetik ve Geometrik Dizilerde Sonlu Toplamlar · Alıştırma
ders: ayt-matematik
soru: 12
guncelleme: 2026-12-12
---
# Alıştırma: Aritmetik ve Geometrik Dizilerde Sonlu Toplamlar

Sorular özgündür ve ÖSYM soru tarzında yazılmıştır. Derse bakmadan çöz.

## Isınma

### Soru 1 · Kolay
$$\sum_{k=1}^{4} (k^2 + 1)$$

toplamı kaçtır?

A) $30$
B) $31$
C) $34$
D) $35$
E) $104$

**Cevap:** C
**Çözüm:** Terimler $2, 5, 10, 17$; toplam $34$. Ya da $\sum k^2 + \sum 1 = 30 + 4 = 34$. $+1$'i unutan $30$, sabiti bir kez ekleyen $31$, indisi $0$'dan başlatan $35$ bulur.

### Soru 2 · Kolay
$4, 9, 14, \dots$ aritmetik dizisinin ilk 10 teriminin toplamı kaçtır?

A) $216$
B) $245$
C) $255$
D) $265$
E) $290$

**Cevap:** D
**Çözüm:** $d = 5$, $a_{10} = 4 + 9 \cdot 5 = 49$. $S_{10} = \frac{10}{2}(4 + 49) = 5 \cdot 53 = 265$. $216$ ilk 9 terimin toplamıdır; son terimi $4 + 10 \cdot 5 = 54$ alan $5 \cdot 58 = 290$ bulur.

### Soru 3 · Kolay
$2, 6, 18, \dots$ geometrik dizisinin ilk 5 teriminin toplamı kaçtır?

A) $162$
B) $242$
C) $243$
D) $484$
E) $728$

**Cevap:** B
**Çözüm:** $a_1 = 2$, $r = 3$: $S_5 = 2 \cdot \frac{3^5 - 1}{3 - 1} = 2 \cdot \frac{242}{2} = 242$. Kontrol: $2 + 6 + 18 + 54 + 162 = 242$. $162$ beşinci terim, $728$ ilk 6 terimin toplamıdır; $r - 1$'e bölmeyi unutan $484$ bulur.

## Orta

### Soru 4 · Orta
$$\sum_{k=1}^{20} (3k + 2)$$

toplamı kaçtır?

A) $610$
B) $630$
C) $632$
D) $650$
E) $670$

**Cevap:** E
**Çözüm:** $3\sum_{k=1}^{20} k + \sum_{k=1}^{20} 2 = 3 \cdot \frac{20 \cdot 21}{2} + 20 \cdot 2 = 630 + 40 = 670$. Sabiti bir kez ekleyen $632$, hiç eklemeyen $630$ bulur.

### Soru 5 · Orta
Bir $(a_n)$ dizisinin ilk $n$ teriminin toplamı her $n$ pozitif tam sayısı için

$$S_n = n^2 + 4n$$

olduğuna göre dizinin genel terimi aşağıdakilerden hangisidir?

A) $2n + 3$
B) $2n + 4$
C) $2n + 5$
D) $n + 4$
E) $3n + 2$

**Cevap:** A
**Çözüm:** $a_n = S_n - S_{n-1} = n^2 + 4n - (n-1)^2 - 4(n-1) = 2n - 1 + 4 = 2n + 3$. Kontrol: $a_1 = 5 = S_1$, $a_2 = 7 = S_2 - S_1 = 12 - 5$. $n + 4$, $S_n$'yi $n$'ye bölmektir (bu, terimlerin ortalamasıdır); $2n + 5$ ise $a_{n+1}$'dir.

### Soru 6 · Orta
$$5 + 8 + 11 + 14 + \dots$$

toplamında kaç terim toplanırsa sonuç $185$ olur?

A) $8$
B) $9$
C) $10$
D) $11$
E) $12$

**Cevap:** C
**Çözüm:** $a_1 = 5$, $d = 3$: $S_n = \frac{n}{2}\big(10 + 3(n-1)\big) = \frac{n(3n + 7)}{2}$. $n(3n + 7) = 370$ denklemini $n = 10$ sağlar: $10 \cdot 37 = 370$. Kontrol: $a_{10} = 32$, $\frac{10}{2}(5 + 32) = 185$. $S_9 = 144$ ve $S_{11} = 220$ olduğundan başka değer yoktur.

### Soru 7 · Orta
Gerçek terimli bir geometrik dizinin ilk 3 teriminin toplamı $21$, ilk 6 teriminin toplamı $189$'dur.

Buna göre dizinin 4. terimi kaçtır?

A) $12$
B) $21$
C) $24$
D) $27$
E) $48$

**Cevap:** C
**Çözüm:** $a_4 + a_5 + a_6 = r^3(a_1 + a_2 + a_3)$, yani $189 - 21 = 168 = 21 \cdot r^3$, $r^3 = 8$, $r = 2$. $a_1(1 + 2 + 4) = 21$ ise $a_1 = 3$ ve $a_4 = 3 \cdot 2^3 = 24$. $12$ üçüncü, $48$ beşinci terimdir.

## ÖSYM tarzı

### Soru 8 · ÖSYM tarzı
Bir saat kulesi her saat başında, saat kaç ise o kadar kez çalar. Kule 12 saatlik düzende çalışır: örneğin saat 15.00'te 3 kez, 12.00'de 12 kez çalar. Buçuklarda çalmaz.

Bu kule aynı gün saat 07.30 ile 18.30 arasında toplam kaç kez çalar?

A) $71$
B) $78$
C) $89$
D) $121$
E) $143$

**Cevap:** A
**Çözüm:** Çalan saatler 08.00'den 18.00'e kadar. 08.00–12.00 arası $8 + 9 + 10 + 11 + 12 = 50$; 13.00–18.00 arası 12 saatlik düzende $1, 2, \dots, 6$: $\frac{6 \cdot 7}{2} = 21$. Toplam $71$. Saatleri 24 saatlik düzende toplayan $8 + 9 + \dots + 18 = 143$, 07.00'yi de katan $78$ bulur.

### Soru 9 · ÖSYM tarzı
Bir bilgi yarışmasında yarışmacı 1. turu bilirse 1 puan alır. Sonraki her turda bilinen soru, bir önceki turun puanının 2 katı puan değerindedir.

Bütün turları bilen bir yarışmacının toplam puanı ilk kez hangi turun sonunda $1000$'i geçer?

A) $7$
B) $8$
C) $9$
D) $10$
E) $11$

**Cevap:** D
**Çözüm:** Tur puanları $1, 2, 4, \dots$; $n$ turdaki toplam $S_n = \frac{2^n - 1}{2 - 1} = 2^n - 1$. $S_9 = 511$, $S_{10} = 1023 > 1000$. Toplamı değil yalnızca o turun puanını ($2^{n-1}$) $1000$ ile karşılaştıran $2^{10} = 1024$ için $n = 11$ bulur.

### Soru 10 · ÖSYM tarzı
Kibrit çöpleriyle yan yana kareler dizilerek aşağıdaki şekiller oluşturuluyor. 1. şekilde 4, 2. şekilde 7, 3. şekilde 10 çöp vardır; her şekil bir öncekine bir kare eklenerek elde edilir.

![Kibrit çöplerinden yapılmış üç şekil yan yana. 1. şekil tek kare, 2. şekil yan yana iki kare, 3. şekil yan yana üç kare. Bitişik kareler ortadaki çöpü paylaşıyor.](gorsel/ayt-matematik/16-05-soru10.svg "Her yeni kare için kaç çöp eklendiğine bak.")

İlk 10 şeklin her biri ayrı çöplerle yapılırsa toplam kaç çöp gerekir?

A) $144$
B) $155$
C) $160$
D) $165$
E) $175$

**Cevap:** E
**Çözüm:** Her yeni kare 3 çöp ekler: $n$. şekilde $3n + 1$ çöp vardır. $\sum_{k=1}^{10}(3k + 1) = 3 \cdot 55 + 10 = 175$. Kontrol: ilk terim $4$, son terim $31$, $\frac{10}{2}(4 + 31) = 175$. $+1$'leri unutan $165$, ilk terimi unutup $\frac{10 \cdot 31}{2}$ yapan $155$, ilk 9 şekli sayan $144$ bulur.

### Soru 11 · ÖSYM tarzı
Bir duyuru zincirinde 1. gün 1 kişi duyuruyu öğreniyor. Sonraki her gün, duyuruyu ilk kez öğrenen kişi sayısı bir önceki günün 3 katıdır.

Duyuruyu öğrenen toplam kişi sayısı kaçıncı günün sonunda $364$ olur?

A) $5$
B) $6$
C) $7$
D) $8$
E) $9$

**Cevap:** B
**Çözüm:** Her gün yeni öğrenenler $1, 3, 9, \dots$; $n$ günde toplam $\frac{3^n - 1}{3 - 1} = 364$, yani $3^n = 729$, $n = 6$. Kontrol: $1 + 3 + 9 + 27 + 81 + 243 = 364$. O günkü yeni kişi sayısını $3^{n-1} = 729$ diye kuran $n = 7$ bulur.

### Soru 12 · ÖSYM tarzı
Bir öğrenci kumbarasına her hafta para atıyor. Her hafta attığı miktar, bir önceki hafta attığından sabit bir miktar fazladır. İlk 5 haftada toplam $400$ TL, ilk 10 haftada toplam $1550$ TL biriktiriyor.

Buna göre öğrenci 20. hafta kumbarasına kaç TL atar?

A) $560$
B) $590$
C) $620$
D) $650$
E) $680$

**Cevap:** B
**Çözüm:** $S_5 = \frac{5}{2}(2a_1 + 4d) = 5(a_1 + 2d) = 400$, yani $a_1 + 2d = 80$. $S_{10} = 5(2a_1 + 9d) = 1550$, yani $2a_1 + 9d = 310$. İlk denklemin 2 katı $2a_1 + 4d = 160$; çıkarınca $5d = 150$, $d = 30$ ve $a_1 = 20$. $a_{20} = 20 + 19 \cdot 30 = 590$. $560$ 19. haftanın, $620$ 21. haftanın miktarıdır.
