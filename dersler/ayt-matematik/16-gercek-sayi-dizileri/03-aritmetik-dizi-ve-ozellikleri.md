---
baslik: Aritmetik Dizi ve Özellikleri
ders: ayt-matematik
sure: 25 dk
kaynak: MEBİ Konu Özeti 52a2b5cf8f
guncelleme: 2026-12-12
---
# Aritmetik Dizi ve Özellikleri

<div class="giris" dir="rtl" lang="ar">

**الدرس ده عن إيه؟** عن المتتابعة الحسابية (aritmetik dizi): متتابعة الفرق بين أي حدّين ورا بعض فيها ثابت، والفرق ده اسمه الفرق المشترك (ortak fark).

- هتتعلم الحدّ العام (genel terim) وإزاي تجيب أي حدّ من غير ما تكتب الحدود كلها.
- هتعرف تجيب الفرق المشترك من أي حدّين، وتحط حدود بين رقمين بحيث يعملوا متتابعة حسابية.
- هتشوف إن لو مجموع ترتيب حدّين زي مجموع ترتيب حدّين تانيين، يبقى مجموع الحدود نفسها متساوي.

**ليه مهم؟** أسئلة المتتابعات في AYT بتيجي كل سنة تقريبًا، وكتير منها بيتحل في سطرين لو عارف القواعد دي.

القواعد قليلة وسهلة، ركّز في الأمثلة المحلولة.

</div>

**Bu dersin sonunda:** bir dizinin aritmetik olup olmadığına karar verebilecek, verilen iki terimden ortak farkı ve istenen terimi bulabilecek, terim sıralarının toplamı eşit olan terimler arasındaki ilişkiyi soru çözmede kullanabileceksin.

> **AYT'de yeri:** "Dördüncü ve dokuzuncu terimi verilen dizinin yirminci terimi kaçtır?", "$a_3 + a_{11}$ biliniyorsa $a_7$ kaçtır?", "İki sayı arasına aritmetik dizi oluşturacak biçimde kaç terim yerleştirilmiştir?" gibi kısa işlem soruları ile her sıra, her hafta ya da her şekilde sabit miktar artan durumların sorulduğu yorum soruları gelir. Sonraki dersteki toplam formülü de bu dersin üzerine kurulur.

## Önce hatırla

<details><summary>İndirgeme bağıntısından: $a_1 = 2$ ve $a_{n+1} = a_n + 3$ olan dizinin beşinci terimi kaçtır?</summary>
Her terim bir öncekinin $3$ fazlası: $a_2 = 5$, $a_3 = 8$, $a_4 = 11$, $a_5 = 14$. Bu derste bu tür dizileri tek formülle yazacaksın; terimleri tek tek bulmaya gerek kalmayacak.
</details>

<details><summary>Genel terimden: Genel terimi $a_n = 2n + 5$ olan dizinin kaçıncı terimi $41$'dir?</summary>
$2n + 5 = 41$ ise $2n = 36$, $n = 18$. Dizinin $18$. terimi $41$'dir. $n$ pozitif tam sayı çıkmasaydı $41$ dizinin terimi olmazdı.
</details>

## Aritmetik dizi nedir?

**Örnek.** Bir salonun ilk sırasında $12$ koltuk var ve her sırada bir öncekinden $3$ koltuk fazla bulunuyor. Sıralardaki koltuk sayıları:

$$12,\ 15,\ 18,\ 21,\ 24,\ \dots$$

Ardışık iki terimin farkı hep aynı: $15 - 12 = 18 - 15 = 21 - 18 = 3$.

**Tanım.** Ardışık terimleri arasındaki fark sabit olan diziye **aritmetik dizi**, bu sabit farka dizinin **ortak farkı** denir ve $d$ ile gösterilir:

$$a_2 - a_1 = a_3 - a_2 = \dots = a_{n+1} - a_n = d$$

Aynı şeyi indirgeme bağıntısıyla da yazabilirsin: $a_{n+1} = a_n + d$. Yani her terim bir öncekine $d$ eklenerek bulunur.

| Ortak fark | Dizinin durumu | Örnek |
|---|---|---|
| $d > 0$ | Terimler artar | $3, 7, 11, 15, \dots$ ($d = 4$) |
| $d < 0$ | Terimler azalır | $20, 15, 10, 5, \dots$ ($d = -5$) |
| $d = 0$ | Sabit dizi | $6, 6, 6, \dots$ |

Sabit dizi de bir aritmetik dizidir; ortak farkı $0$'dır.

### Genel terimi verilen dizi aritmetik mi?

**Örnek.** $a_n = 4n - 7$ dizisinde $a_{n+1} - a_n = \big(4(n + 1) - 7\big) - (4n - 7) = 4$. Fark $n$'ye bağlı değil, sabit: dizi aritmetiktir ve $d = 4$.

**Örnek 2.** $b_n = n^2$ dizisinin terimleri $1, 4, 9, 16, \dots$; farklar $3, 5, 7, \dots$ değişiyor. Bu dizi aritmetik **değildir**.

**Kural.** Genel terimi $a_n = pn + q$ biçiminde, yani $n$'ye göre birinci dereceden olan her dizi aritmetiktir ve ortak farkı $n$'nin katsayısı $p$'dir. Genel terimde $n^2$, $2^n$, $\frac{1}{n}$ gibi ifadeler varsa fark sabit olmaz.

## Genel terim: $a_n = a_1 + (n - 1)\,d$

**Örnek.** Salon örneğinde $20$. sırada kaç koltuk vardır?

Birinci sıradan $20$. sıraya giderken kaç kez $3$ ekleniyor? $2$. sıraya $1$ kez, $3$. sıraya $2$ kez, ..., $20$. sıraya $19$ kez. Öyleyse

$$a_{20} = 12 + 19 \cdot 3 = 69$$

**Kural.** Farkları alt alta yazıp toplarsan ara terimler sadeleşir:

$$\begin{aligned}
a_2 - a_1 &= d \\
a_3 - a_2 &= d \\
&\ \,\vdots \\
a_n - a_{n-1} &= d
\end{aligned}
\qquad \Rightarrow \qquad a_n - a_1 = \underbrace{d + d + \dots + d}_{(n - 1) \text{ tane}}$$

$$a_n = a_1 + (n - 1)\,d$$

Bu ifadeye dizinin **genel terimi** denir. $n$. terime gelmek için ilk terime $n$ değil $n - 1$ tane $d$ eklenir.

![Yatay eksende n = 1, 2, ..., 6, dikey eksende terim değeri olan koordinat düzlemi. 12, 15, 18, 21, 24, 27 terimleri mavi noktalarla işaretli ve hepsi kesikli bir doğrunun üzerinde. İki yerde sarı basamak çizili: sağa 1 birim, yukarı +3.](gorsel/ayt-matematik/16-03-grafik.svg "Aritmetik dizinin noktaları bir doğru üzerinde dizilir. n bir artınca terim d kadar artar: d, bu doğrunun eğimidir.")

Genel terimi açarsan $a_n = dn + (a_1 - d)$ olur: $n$'ye göre birinci dereceden bir ifade. Bu yüzden noktalar bir doğru üzerindedir ve doğrunun eğimi $d$'dir (Fonksiyonun Grafikleri dersindeki eğim). Salon örneğinde $a_n = 3n + 9$.

**Örnek 2.** $5, 9, 13, \dots$ dizisinin kaçıncı terimi $101$'dir?

$a_1 = 5$, $d = 4$: $5 + (n - 1) \cdot 4 = 101$, $(n - 1) \cdot 4 = 96$, $n - 1 = 24$, $n = 25$. Kontrol: $5 + 24 \cdot 4 = 101$.

## İki terimi bilinen dizi

**Örnek.** Bir aritmetik dizide $a_4 = 11$ ve $a_{10} = 29$ ise genel terim nedir?

$4$. terimden $10$. terime giderken $10 - 4 = 6$ kez $d$ eklenir:

$$a_{10} = a_4 + 6d \quad\Rightarrow\quad 29 = 11 + 6d \quad\Rightarrow\quad d = 3$$

$a_1 = a_4 - 3d = 11 - 9 = 2$, öyleyse $a_n = 2 + (n - 1) \cdot 3 = 3n - 1$. Kontrol: $a_{10} = 30 - 1 = 29$.

**Kural.** $k$. ve $p$. terimler biliniyorsa

$$d = \frac{a_p - a_k}{p - k} \qquad \text{ve} \qquad a_n = a_k + (n - k)\,d$$

Payda **terim değerlerinin** farkı değil, **sıra numaralarının** farkıdır. İkinci formül sayesinde $a_1$'i bulmadan istediğin terime doğrudan gidebilirsin: örnekte $a_{25} = a_{10} + 15 \cdot 3 = 74$.

## Sıra numaralarının toplamı eşitse terimlerin toplamı da eşittir

**Örnek.** $2, 5, 8, 11, 14, 17$ sonlu aritmetik dizisinde baştan ve sondan eşit uzaklıktaki terimleri topla.

![Yan yana altı kutu: 2, 5, 8, 11, 14, 17; altlarında a1'den a6'ya kadar adlar. Mavi çizgi 2 ile 17'yi, yeşil çizgi 5 ile 14'ü, kırmızı çizgi 8 ile 11'i birleştiriyor; her çizginin üstünde toplam 19 yazıyor.](gorsel/ayt-matematik/16-03-esler.svg "Aynı renkli kutuların sıra numaralarının toplamı hep 7, terimlerin toplamı hep 19.")

$a_1 + a_6 = 2 + 17 = 19$, $a_2 + a_5 = 5 + 14 = 19$, $a_3 + a_4 = 8 + 11 = 19$. Hepsi aynı.

Nedeni: $a_x + a_y = a_1 + (x - 1)d + a_1 + (y - 1)d = 2a_1 + (x + y - 2)\,d$. Bu toplam yalnızca $x + y$'ye bağlıdır.

**Kural.** Bir aritmetik dizide $x, y, z, t$ pozitif tam sayılar olmak üzere

$$x + y = z + t \quad\Rightarrow\quad a_x + a_y = a_z + a_t$$

Sonlu bir dizide bu, **baştan ve sondan eşit uzaklıktaki terimlerin toplamının eşit** olması demektir: $a_1 + a_n = a_2 + a_{n-1} = a_3 + a_{n-2} = \dots$

**Örnek 2.** Bir aritmetik dizide $a_3 + a_{15} = 40$ ise $a_7 + a_{11}$ ve $a_9$ kaçtır?

$3 + 15 = 7 + 11 = 18$, öyleyse $a_7 + a_{11} = 40$. Ayrıca $9 + 9 = 18$ olduğundan $a_9 + a_9 = 40$, yani $a_9 = 20$.

### Ortadaki terim: aritmetik ortalama

Son örnekteki fikir bir kurala dönüşür: iki terimin tam ortasındaki terim, bu iki terimin **aritmetik ortalamasıdır**.

$$a_n = \frac{a_{n-k} + a_{n+k}}{2}$$

**Örnek.** $a_5 = 13$ ve $a_{11} = 25$ ise $8$, $5$ ile $11$'in tam ortası olduğundan $a_8 = \frac{13 + 25}{2} = 19$.

**Örnek 2.** $x - 1$, $2x$, $x + 7$ bir aritmetik dizinin ardışık üç terimi ise ortadaki terim öbür ikisinin ortalamasıdır:

$$2x = \frac{(x - 1) + (x + 7)}{2} \quad\Rightarrow\quad 4x = 2x + 6 \quad\Rightarrow\quad x = 3$$

Terimler $2, 6, 10$; ortak fark $4$. Kontrol: farklar eşit.

## İki sayı arasına terim yerleştirmek

**Örnek.** $4$ ile $24$ arasına, $4$ ile $24$ dahil bütün sayılar bir aritmetik dizi oluşturacak biçimde $4$ terim yerleştir.

$4$ yeni terimle birlikte dizide $6$ terim olur; $6$ terim arasında $5$ eşit aralık vardır. Toplam artış $24 - 4 = 20$, her aralık $\frac{20}{5} = 4$:

$$4,\ \underline{8},\ \underline{12},\ \underline{16},\ \underline{20},\ 24$$

![Sayı doğrusunda 4 ve 24 mavi, 8, 12, 16 ve 20 yeşil noktayla işaretli. Ardışık noktalar arasında üstlerinde +4 yazan beş sarı yay var. Altta 4 yeni terim, 5 eşit aralık yazıyor.](gorsel/ayt-matematik/16-03-yerlestirme.svg "Yerleştirilen terim sayısından bir fazla aralık oluşur.")

**Kural.** $a$ ile $b$ arasına aritmetik dizi oluşturacak biçimde $p$ tane terim yerleştirilirse

$$d = \frac{b - a}{p + 1}$$

Bu kural, "iki terim arasındaki ortak fark" kuralının özel hâlidir: $a$ birinci, $b$ ise $(p + 2)$. terimdir ve $(p + 2) - 1 = p + 1$.

## ÖSYM tuzakları

> **$n$ tane $d$ eklemek:** $a_n = a_1 + (n - 1)d$. $a_{20}$ için ilk terime $19$ tane $d$ eklenir; $20 \cdot d$ ekleyen bir sonraki terimi bulur ve bu cevap seçeneklerde hazır bekler.

> **Aralık sayısını yanlış saymak:** İki sayı arasına $p$ terim yerleştirilince $p + 1$ aralık oluşur. $d = \frac{b - a}{p}$ yazan yanlış ortak fark bulur.

> **Sıra numaralarını toplamak yerine terimleri birleştirmek:** $a_3 + a_5 = a_8$ **değildir**. Doğrusu $3 + 5 = 4 + 4$ olduğundan $a_3 + a_5 = 2a_4$'tür. Kural ancak iki tarafta da ikişer terim olduğunda geçerlidir.

> **Sabit diziyi unutmak:** $d = 0$ olabilir; $7, 7, 7, \dots$ bir aritmetik dizidir. Genel terimde $n^2$'li bir ifade varsa, onun katsayısı $0$ olmadıkça dizi aritmetik değildir.

> **"Ardışık üç terim" sorusunda yanlış terimi ortalama yapmak:** Ortalama alınan terim **ortadakidir**: $a$, $b$, $c$ ardışıksa $2b = a + c$.

## Kendini dene

### Soru 1
İlk terimi $7$ ve ortak farkı $-2$ olan aritmetik dizinin $15$. terimi kaçtır?

A) $-23$
B) $-21$
C) $-19$
D) $21$
E) $35$

**Cevap:** B
**Çözüm:** $a_{15} = 7 + 14 \cdot (-2) = 7 - 28 = -21$. $15$ tane $d$ ekleyen $-23$ bulur; ortak farkın işaretini pozitif alan $7 + 28 = 35$ bulur.

### Soru 2
Bir aritmetik dizide $a_2 + a_{12} = 30$ ve $a_5 = 8$ olduğuna göre $a_9$ kaçtır?

A) $11$
B) $15$
C) $18$
D) $22$
E) $30$

**Cevap:** D
**Çözüm:** $2 + 12 = 5 + 9 = 14$ olduğundan $a_5 + a_9 = a_2 + a_{12} = 30$; $a_9 = 30 - 8 = 22$. $15$, toplamı ikiye bölüp $a_7$'yi bulan birinin cevabıdır; $a_7$ sorulmuyor.

### Soru 3
$3$ ile $31$ arasına, bütün sayılar bir aritmetik dizi oluşturacak biçimde $6$ terim yerleştiriliyor.

Yerleştirilen terimlerin küçükten büyüğe **beşincisi** kaçtır?

A) $15$
B) $19$
C) $23$
D) $25$
E) $27$

**Cevap:** C
**Çözüm:** $8$ terim, $7$ aralık: $d = \frac{31 - 3}{7} = 4$. Yerleştirilenler $7, 11, 15, 19, 23, 27$; beşincisi $23$. $19$, $3$'ü de sayıp dizinin beşinci terimini alan birinin cevabıdır; $27$ yerleştirilenlerin sonuncusudur.

## Özet kartı

- Aritmetik dizi: ardışık terimlerin farkı sabit, $a_{n+1} - a_n = d$. $d = 0$ ise sabit dizi.
- Genel terim: $a_n = a_1 + (n - 1)\,d$; $a_n = pn + q$ biçimindeki her dizi aritmetiktir ve $d = p$.
- İki terimden: $d = \frac{a_p - a_k}{p - k}$, $a_n = a_k + (n - k)\,d$.
- $x + y = z + t$ ise $a_x + a_y = a_z + a_t$; baştan ve sondan eşit uzaklıktaki terimlerin toplamı eşittir.
- Ortadaki terim, iki yanındaki eşit uzaklıktaki terimlerin aritmetik ortalamasıdır: $2b = a + c$.
- $a$ ile $b$ arasına $p$ terim: $d = \frac{b - a}{p + 1}$.

## Sonraki adım

Alıştırmaya geç (aşağıdaki düğme). Sonraki ders **Geometrik Dizi ve Özellikleri**: bu kez ardışık terimlerin farkı değil **oranı** sabit olacak. Bu dersteki her kuralın (genel terim, eşit uzaklıktaki terimler, araya terim yerleştirme) geometrik dizide bir karşılığı olduğunu göreceksin.
