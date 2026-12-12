---
baslik: Gerçek Hayat Durumları ile İlgili Üstel ve Logaritmik Fonksiyon Problemleri · Alıştırma
ders: ayt-matematik
soru: 12
guncelleme: 2026-12-12
---
# Alıştırma: Gerçek Hayat Durumları ile İlgili Üstel ve Logaritmik Fonksiyon Problemleri

Sorular özgündür ve ÖSYM soru tarzında yazılmıştır. Derse bakmadan çöz.

## Isınma

### Soru 1 · Kolay
Ses düzeyi $L = 10 \cdot \log\frac{I}{I_0}$ (dB) formülüyle hesaplanmaktadır. Burada $I$ sesin şiddeti, $I_0 = 10^{-12}$ W/m²'dir.

Buna göre şiddeti $10^{-4}$ W/m² olan bir sesin düzeyi kaç dB'dir?

A) $40$
B) $60$
C) $80$
D) $100$
E) $120$

**Cevap:** C
**Çözüm:** $\frac{10^{-4}}{10^{-12}} = 10^{8}$, $L = 10 \cdot 8 = 80$ dB. $40$, $I_0$'ı unutup yalnızca $\log 10^{-4}$'ün işaretsiz değerini $10$ ile çarpan birinin cevabıdır; $120$ dB, şiddeti $1$ W/m² olan sesin düzeyidir.

### Soru 2 · Kolay
Bir depremin Richter ölçeğine göre büyüklüğü $R$, ölçülen en büyük genlik $d$ (mikron) olmak üzere $R = \log d$ formülüyle hesaplanmaktadır.

Buna göre büyüklüğü $5$ olan bir depremde ölçülen en büyük genlik kaç mikrondur?

A) $5$
B) $50$
C) $500$
D) $10\,000$
E) $100\,000$

**Cevap:** E
**Çözüm:** $\log d = 5$ ise $d = 10^5 = 100\,000$ mikron. $50$, $10 \cdot 5$ işlemiyle üssü çarpana çeviren; $10\,000$, üssü bir eksik alan birinin cevabıdır.

### Soru 3 · Kolay
$200$ bakteriyle başlayan bir kültürde bakteri sayısı her $30$ dakikada iki katına çıkmaktadır.

Buna göre bakteri sayısı kaç saat sonra $12\,800$ olur?

A) $3$
B) $4$
C) $6$
D) $12$
E) $32$

**Cevap:** A
**Çözüm:** $\frac{12\,800}{200} = 64 = 2^6$: altı katlanma gerekir. Her katlanma $30$ dakika, toplam $180$ dakika, yani $3$ saat. $6$, katlanma sayısını saat sanan birinin cevabıdır; $32$, $64$'ü $2$'ye bölüp katlanma sayısı sanandan gelir.

## Orta

### Soru 4 · Orta
Bir A cihazının çıkardığı sesin düzeyi $35$ dB, bir B cihazınınki $85$ dB'dir. Ses düzeyi $L = 10 \cdot \log\frac{I}{I_0}$ formülüyle hesaplanmaktadır.

Buna göre B cihazının ses şiddeti, A cihazınınkinin kaç katıdır?

A) $5$
B) $50$
C) $10\,000$
D) $100\,000$
E) $1\,000\,000$

**Cevap:** D
**Çözüm:** $85 - 35 = 10 \log\frac{I_B}{I_A}$, yani $\log\frac{I_B}{I_A} = 5$ ve $\frac{I_B}{I_A} = 10^5 = 100\,000$. $50$, düzey farkını şiddet oranı sanan; $5$, farkı $10$'a bölüp orada duran birinin cevabıdır.

### Soru 5 · Orta
Bir odadaki tek hoparlörün oluşturduğu ses düzeyi $40$ dB'dir. Odaya aynı şiddette ses veren ikinci bir hoparlör eklenince toplam ses şiddeti iki katına çıkıyor.

Ses düzeyi $L = 10 \cdot \log\frac{I}{I_0}$ ve $\log 2 \approx 0{,}30$ olduğuna göre iki hoparlör birlikte çalışırken ses düzeyi yaklaşık kaç dB olur?

A) $40$
B) $43$
C) $46$
D) $60$
E) $80$

**Cevap:** B
**Çözüm:** $L' = 10 \log\frac{2I}{I_0} = 10 \log 2 + 10 \log\frac{I}{I_0} \approx 3 + 40 = 43$ dB. $80$, şiddet iki katına çıkınca düzeyin de iki katına çıktığını sanan birinin cevabıdır; $46$, $\log 2$'yi iki kez ekleyenden gelir.

### Soru 6 · Orta
$20\,000$ TL, yıllık $\%10$ bileşik faizle bir bankaya yatırılıyor. Her yılın sonunda faiz ana paraya ekleniyor ve para hiç çekilmiyor.

Buna göre $3$ yılın sonunda hesapta kaç TL olur?

A) $22\,000$
B) $24\,200$
C) $26\,000$
D) $26\,200$
E) $26\,620$

**Cevap:** E
**Çözüm:** $A = 20\,000 \cdot 1{,}1^3 = 20\,000 \cdot 1{,}331 = 26\,620$ TL. $26\,000$, her yıl yalnızca ilk paranın faizini ($2000$ TL) ekleyen basit faiz hesabıdır; $24\,200$, iki yıl sonraki tutardır.

### Soru 7 · Orta
Bir depremde, merkez üssünden $100$ km uzaklıktaki sismografta ölçülen en büyük genlik $3 \cdot 10^4$ mikrondur.

$R = \log d$ ve $\log 3 \approx 0{,}48$ olduğuna göre bu depremin Richter ölçeğine göre büyüklüğü yaklaşık kaçtır?

A) $1{,}92$
B) $3{,}48$
C) $4{,}48$
D) $5{,}48$
E) $12$

**Cevap:** C
**Çözüm:** $\log(3 \cdot 10^4) = \log 3 + \log 10^4 \approx 0{,}48 + 4 = 4{,}48$. $1{,}92$, çarpımın logaritmasını $4 \cdot \log 3$ sanan; $12$, $3$ ile $4$'ü çarpan birinin cevabıdır.

## ÖSYM tarzı

### Soru 8 · ÖSYM tarzı
Bir kazıda iki fosil bulunuyor. A fosilinde, canlının öldüğü andaki karbon 14 miktarının $\frac{1}{4}$'ü, B fosilinde ise $\frac{1}{32}$'si kalmıştır. Karbon 14'ün yarılanma süresi $5730$ yıldır.

Buna göre B fosilindeki canlı, A fosilindeki canlıdan yaklaşık kaç yıl önce ölmüştür?

A) $17\,190$
B) $22\,920$
C) $28\,650$
D) $45\,840$
E) $91\,680$

**Cevap:** A
**Çözüm:** A için $\frac{1}{4} = \left(\frac{1}{2}\right)^2$, $2$ yarılanma ($11\,460$ yıl); B için $\frac{1}{32} = \left(\frac{1}{2}\right)^5$, $5$ yarılanma ($28\,650$ yıl). Fark $3 \cdot 5730 = 17\,190$ yıl. $28\,650$, B'nin yaşını farkla karıştıran; $45\,840$, oranların bölümünü ($8$) yarılanma sayısı sanan birinin cevabıdır.

### Soru 9 · ÖSYM tarzı
Bir fosilde kalan karbon 14 miktarının, canlının öldüğü andaki miktara oranı $y$ olmak üzere canlının kaç yıl önce öldüğü

$$x = -5730 \cdot \frac{\log y}{\log 2}$$

formülüyle hesaplanmaktadır.

Karbon 14'ün $\%20$'si kalmış bir fosil için $\log 2 \approx 0{,}30$ alınırsa canlı yaklaşık kaç yıl önce ölmüştür?

A) $1719$
B) $4011$
C) $8595$
D) $13\,370$
E) $17\,190$

**Cevap:** D
**Çözüm:** $\log 0{,}2 = \log 2 - \log 10 \approx 0{,}30 - 1 = -0{,}70$. $x \approx -5730 \cdot \frac{-0{,}70}{0{,}30} = 13\,370$ yıl. $4011 = 5730 \cdot 0{,}70$, $\log 2$'ye bölmeyi unutanın cevabıdır; $1719 = 5730 \cdot 0{,}30$ ise $\log 0{,}2$ yerine $\log 2$ kullanıp bölmeyi de unutandan gelir.

### Soru 10 · ÖSYM tarzı
Bir konser salonunda tek bir hoparlör çalıştığında ses düzeyi $70$ dB ölçülüyor. Aynı şiddette ses veren hoparlörler birlikte çalıştığında toplam ses şiddeti hoparlör sayısıyla doğru orantılı artıyor.

Ses düzeyi $L = 10 \cdot \log\frac{I}{I_0}$ olduğuna göre ses düzeyinin $90$ dB olması için kaç hoparlör birlikte çalışmalıdır?

A) $20$
B) $100$
C) $200$
D) $1000$
E) $2000$

**Cevap:** B
**Çözüm:** $90 - 70 = 20 = 10 \log n$ ise $\log n = 2$, $n = 100$ hoparlör. $20$, düzey farkını hoparlör sayısı sanan; $1000$, $20$ dB'yi $3$ adım sayan birinin cevabıdır.

### Soru 11 · ÖSYM tarzı
Bir yatırımcı parasını yıllık $\%25$ bileşik faizle yatırıyor; her yılın sonunda faiz ana paraya ekleniyor.

$\log 2 \approx 0{,}30$ ve $\log 3 \approx 0{,}48$ olduğuna göre yatırımcının parası en az kaç yıl sonra ilk tutarın $3$ katına ulaşır ya da onu geçer?

A) $1$
B) $2$
C) $3$
D) $4$
E) $5$

**Cevap:** E
**Çözüm:** $1{,}25^n \ge 3$, taban $1{,}25 > 1$: $n \ge \frac{\log 3}{\log 1{,}25}$. $\log 1{,}25 = \log\frac{10}{8} = 1 - 3\log 2 \approx 0{,}10$, yani $n \ge \frac{0{,}48}{0{,}10} = 4{,}8$; en az $5$ yıl. Kontrol: $1{,}25^4 \approx 2{,}44 < 3$, $1{,}25^5 \approx 3{,}05 \ge 3$. $4$, $4{,}8$'i aşağı yuvarlayanın cevabıdır.

### Soru 12 · ÖSYM tarzı
Aynı sismografta kaydedilen iki depremden birincisinin büyüklüğü $5{,}3$'tür. İkinci depremde ölçülen en büyük genlik, birincidekinin $4$ katıdır.

$R = \log d$ ve $\log 2 \approx 0{,}30$ olduğuna göre ikinci depremin büyüklüğü yaklaşık kaçtır?

A) $5{,}4$
B) $5{,}6$
C) $5{,}9$
D) $6{,}5$
E) $9{,}3$

**Cevap:** C
**Çözüm:** $R_2 = \log(4d_1) = \log 4 + \log d_1 \approx 0{,}60 + 5{,}3 = 5{,}9$. $5{,}6$, $\log 4$ yerine $\log 2$ ekleyen; $9{,}3$, genlik oranını ($4$) doğrudan büyüklüğe ekleyen birinin cevabıdır.
