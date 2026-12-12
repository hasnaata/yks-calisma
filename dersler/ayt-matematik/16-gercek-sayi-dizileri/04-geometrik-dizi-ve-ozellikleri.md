---
baslik: Geometrik Dizi ve Özellikleri
ders: ayt-matematik
sure: 25 dk
kaynak: MEBİ Konu Özeti 96c2c89d1e
guncelleme: 2026-12-12
---
# Geometrik Dizi ve Özellikleri

<div class="giris" dir="rtl" lang="ar">

**الدرس ده عن إيه؟** عن المتتابعة الهندسية (geometrik dizi): متتابعة كل حدّ فيها بيساوي اللي قبله مضروب في نفس الرقم، والرقم ده اسمه النسبة المشتركة (ortak çarpan).

- هتتعلم الحدّ العام (genel terim) وتجيب بيه أي حدّ على طول.
- هتعرف تجيب النسبة المشتركة من حدّين، وليه ساعات يطلع لها قيمتين: موجبة وسالبة.
- هتشوف إن الحدود اللي على نفس البُعد من الأول والآخر حاصل ضربهم واحد، وإن الحدّ اللي في النص هو الوسط الهندسي (geometrik ortalama) للي حواليه.

**ليه مهم؟** المتتابعة الهندسية بتوصف أي حاجة بتتضاعف أو بتقل بنسبة ثابتة، زي البكتيريا اللي عددها بيتضاعف كل ساعة، وأسئلتها بتيجي في AYT.

كل قاعدة هنا ليها أخت في الدرس اللي فات، فهتلاقيها مألوفة.

</div>

**Bu dersin sonunda:** bir dizinin geometrik olup olmadığına karar verebilecek, ortak çarpanı ve istenen terimi verilen iki terimden bulabilecek, baştan ve sondan eşit uzaklıktaki terimlerin çarpımını ve geometrik ortalamayı soru çözmede kullanabileceksin.

> **AYT'de yeri:** "İki terimi verilen geometrik dizinin başka bir terimi kaçtır?", "Ardışık üç terimi $x$'e bağlı verilen dizide $x$ kaçtır?", "İki sayı arasına kaç terim yerleştirilmiştir?" gibi işlem soruları ile her adımda iki katına çıkan, yarıya inen ya da belli bir oranda küçülen durumların sorulduğu yorum soruları gelir. Bazı sorular aritmetik ve geometrik diziyi birlikte ister.

## Önce hatırla

<details><summary>Aritmetik diziden: Bir aritmetik dizide $a_2 = 7$ ve $a_6 = 19$ ise $a_{10}$ kaçtır?</summary>
$6$, $2$ ile $10$'un tam ortasıdır; ortadaki terim iki yanındakinin aritmetik ortalaması: $19 = \frac{7 + a_{10}}{2}$, $a_{10} = 31$. Kontrol: $d = \frac{19 - 7}{4} = 3$ ve $19 + 4 \cdot 3 = 31$.
</details>

<details><summary>Aritmetik diziden: $3$ ile $27$ arasına aritmetik dizi oluşturacak biçimde $5$ terim yerleştirilirse ortak fark kaç olur?</summary>
$5$ terimle $6$ aralık oluşur: $d = \frac{27 - 3}{6} = 4$. Dizi $3, 7, 11, 15, 19, 23, 27$. Bu derste aynı soruyu "fark" yerine "oran" ile soracağız.
</details>

## Geometrik dizi nedir?

**Örnek.** Bir bakteri kolonisinde her saat sonunda bakteri sayısı iki katına çıkıyor. Başlangıçta $3$ bin bakteri varsa saat saat sayılar (bin olarak):

$$3,\ 6,\ 12,\ 24,\ 48,\ \dots$$

Farklar $3, 6, 12, \dots$ değişiyor; dizi aritmetik değil. Ama ardışık terimlerin **oranı** hep aynı: $\frac{6}{3} = \frac{12}{6} = \frac{24}{12} = 2$.

**Tanım.** Her $n$ pozitif tam sayısı için $\frac{a_{n+1}}{a_n} = r$ olacak biçimde sabit bir $r$ gerçek sayısı varsa $(a_n)$ dizisine **geometrik dizi**, $r$'ye dizinin **ortak çarpanı** denir:

$$\frac{a_2}{a_1} = \frac{a_3}{a_2} = \dots = \frac{a_{n+1}}{a_n} = r$$

Oran yazabilmek için terimler $0$ olamaz; bu yüzden geometrik dizide $a_1 \neq 0$ ve $r \neq 0$'dır.

İndirgeme bağıntısıyla: $a_{n+1} = r \cdot a_n$. Her terim bir öncekinin $r$ katıdır.

![Üç küçük grafik yan yana. Solda r = 2 için 1, 2, 4, 8, 16 terimleri giderek dikleşen biçimde yükseliyor. Ortada r = 1/2 için 16, 8, 4, 2, 1 terimleri azalarak sıfıra yaklaşıyor. Sağda r = −2 için 1, −2, 4, −8, 16 terimleri bir eksenin üstünde, bir altında yer alıyor.](gorsel/ayt-matematik/16-04-buyume.svg "Aritmetik dizinin noktaları bir doğru üzerindeydi; geometrik dizinin noktaları doğru üzerinde değildir. r negatifse işaret her adımda değişir.")

| Ortak çarpan (pozitif $a_1$ için) | Dizinin durumu | Örnek |
|---|---|---|
| $r > 1$ | Terimler artar, giderek hızlanarak | $1, 2, 4, 8, \dots$ |
| $0 < r < 1$ | Terimler azalır, $0$'a yaklaşır | $16, 8, 4, 2, \dots$ |
| $r = 1$ | Sabit dizi | $5, 5, 5, \dots$ |
| $r < 0$ | Terimlerin işareti sırayla değişir | $1, -2, 4, -8, \dots$ |

Sıfırdan farklı bir sabit dizi hem aritmetik ($d = 0$) hem geometrik ($r = 1$) dizidir.

![Karar şeması: Dizinin ilk birkaç terimi verilince önce ardışık farklar sabit mi diye bakılır, evetse aritmetik dizi, ortak fark d. Hayırsa ardışık oranlar sabit mi diye bakılır, evetse geometrik dizi, ortak çarpan r; hayırsa ikisi de değil.](gorsel/ayt-matematik/16-04-karar.svg "Önce farka, sonra orana bak. Sıfırdan farklı sabit dizi iki soruya da evet cevabı verir.")

## Genel terim: $a_n = a_1 \cdot r^{\,n-1}$

**Örnek.** Bakteri örneğinde $8$. terim kaçtır?

İkinci terime $1$ kez, üçüncüye $2$ kez, ..., sekizinciye $7$ kez $2$ ile çarpılarak gelinir: $a_8 = 3 \cdot 2^7 = 3 \cdot 128 = 384$.

**Kural.**

$$\begin{aligned}
a_2 &= a_1 \cdot r \\
a_3 &= a_2 \cdot r = a_1 \cdot r^2 \\
a_4 &= a_3 \cdot r = a_1 \cdot r^3 \\
&\ \,\vdots \\
a_n &= a_1 \cdot \underbrace{r \cdot r \cdots r}_{(n - 1) \text{ tane}} = a_1 \cdot r^{\,n-1}
\end{aligned}$$

Aritmetik dizide ilk terime $n - 1$ tane $d$ **ekleniyordu**; geometrik dizide ilk terim $n - 1$ tane $r$ ile **çarpılır**.

**Örnek 2.** $5, 15, 45, \dots$ dizisinin kaçıncı terimi $1215$'tir?

$a_1 = 5$, $r = 3$: $5 \cdot 3^{\,n-1} = 1215$, $3^{\,n-1} = 243 = 3^5$, $n - 1 = 5$, $n = 6$. Kontrol: $5, 15, 45, 135, 405, 1215$.

**Örnek 3 (genel terimden).** $a_n = 7 \cdot 2^{\,n-1}$ ise $a_1 = 7$ ve $\frac{a_{n+1}}{a_n} = \frac{7 \cdot 2^{n}}{7 \cdot 2^{\,n-1}} = 2$, yani $r = 2$. Genel terim $a_1 \cdot r^{\,n-1}$ biçiminde yazılmamışsa ilk terimi $n = 1$ koyarak, ortak çarpanı oranı alarak bul.

## İki terimi bilinen dizi

**Örnek.** Bir geometrik dizide $a_3 = 12$ ve $a_6 = 96$ ise $a_8$ kaçtır?

$3$. terimden $6$. terime $6 - 3 = 3$ kez $r$ ile çarpılır:

$$a_6 = a_3 \cdot r^3 \quad\Rightarrow\quad 96 = 12 \cdot r^3 \quad\Rightarrow\quad r^3 = 8 \quad\Rightarrow\quad r = 2$$

$a_8 = a_6 \cdot r^2 = 96 \cdot 4 = 384$. Ayrıca $a_1 = \frac{a_3}{r^2} = 3$; dizi bakteri örneğindeki dizinin aynısıdır.

**Kural.** $1 \le k \le n$ için

$$a_n = a_k \cdot r^{\,n-k} \qquad\text{ve}\qquad r^{\,n-k} = \frac{a_n}{a_k}$$

Üs, **sıra numaralarının farkıdır**.

**Dikkat: üs çift ise iki ortak çarpan çıkabilir.** $a_1 = 3$ ve $a_3 = 27$ ise $r^2 = 9$, yani $r = 3$ **ya da** $r = -3$. İki dizi de koşulu sağlar:

$$3,\ 9,\ 27,\ 81,\ \dots \qquad\qquad 3,\ -9,\ 27,\ -81,\ \dots$$

Soru "pozitif terimli" demiyorsa iki durumu da düşün. Üs tek ise ($r^3 = 8$ gibi) tek bir gerçek kök vardır.

## Baştan ve sondan eşit uzaklıktaki terimlerin çarpımı

**Örnek.** $1, 2, 4, 8, 16, 32$ sonlu geometrik dizisinde baştan ve sondan eşit uzaklıktaki terimleri çarp.

![Yan yana altı kutu: 1, 2, 4, 8, 16, 32; altlarında a1'den a6'ya kadar adlar. Mavi çizgi 1 ile 32'yi, yeşil çizgi 2 ile 16'yı, kırmızı çizgi 4 ile 8'i birleştiriyor; her çizginin üstünde çarpım 32 yazıyor.](gorsel/ayt-matematik/16-04-esler.svg "Aritmetik dizide eşit uzaklıktaki terimlerin toplamı eşitti; geometrik dizide çarpımı eşittir.")

$1 \cdot 32 = 2 \cdot 16 = 4 \cdot 8 = 32$.

Nedeni: $a_x \cdot a_y = a_1 r^{\,x-1} \cdot a_1 r^{\,y-1} = a_1^2 \cdot r^{\,x+y-2}$; çarpım yalnızca $x + y$'ye bağlıdır.

**Kural.** Bir geometrik dizide $x, y, z, t$ pozitif tam sayılar olmak üzere

$$x + y = z + t \quad\Rightarrow\quad a_x \cdot a_y = a_z \cdot a_t$$

Sonlu dizide: $a_1 \cdot a_n = a_2 \cdot a_{n-1} = a_3 \cdot a_{n-2} = \dots$

### Ortadaki terim: geometrik ortalama

$x = y$ özel durumunda, iki terimin tam ortasındaki terimin **karesi** bu iki terimin çarpımına eşittir:

$$a_n^2 = a_{n-k} \cdot a_{n+k}$$

Özellikle $a$, $b$, $c$ ardışık üç terimse $b^2 = a \cdot c$ olur. Terimler pozitifse $b = \sqrt{a \cdot c}$; buna $a$ ile $c$'nin **geometrik ortalaması** denir. Her terim, kendinden önceki ve sonraki terimin geometrik ortasıdır.

**Örnek.** $2$, $x$, $18$ bir geometrik dizinin ardışık üç terimi ise $x^2 = 2 \cdot 18 = 36$, $x = 6$ ya da $x = -6$. İki dizi de geçerlidir: $2, 6, 18$ ($r = 3$) ve $2, -6, 18$ ($r = -3$). Terimler pozitif verilmişse yalnızca $x = 6$.

**Örnek 2.** $x - 1$, $x + 1$, $x + 7$ bu sırayla bir geometrik dizinin ardışık üç terimi ise

$$(x + 1)^2 = (x - 1)(x + 7) \quad\Rightarrow\quad x^2 + 2x + 1 = x^2 + 6x - 7 \quad\Rightarrow\quad x = 2$$

Terimler $1, 3, 9$; ortak çarpan $3$.

**Örnek 3.** Bir geometrik dizide $a_4 \cdot a_{10} = 81$ ise $4 + 10 = 7 + 7$ olduğundan $a_7^2 = 81$, $a_7 = 9$ ya da $a_7 = -9$.

## İki sayı arasına terim yerleştirmek

**Örnek.** $2$ ile $486$ arasına, bütün sayılar bir geometrik dizi oluşturacak biçimde $4$ terim yerleştir.

Dizide $6$ terim olur; $2$ birinci, $486$ altıncı terimdir. Birinciden altıncıya $5$ kez $r$ ile çarpılır:

$$2 \cdot r^5 = 486 \quad\Rightarrow\quad r^5 = 243 \quad\Rightarrow\quad r = 3$$

$$2,\ \underline{6},\ \underline{18},\ \underline{54},\ \underline{162},\ 486$$

**Kural.** $b$ ile $c$ arasına $k$ tane terim yerleştirilerek $k + 2$ terimli bir geometrik dizi oluşturulursa

$$r^{\,k+1} = \frac{c}{b}$$

Aritmetik dizideki gibi $k$ terim $k + 1$ adım demektir; bu kez adımlar çarpımla atılır. $k + 1$ çift ise burada da $r$ için pozitif ve negatif iki değer çıkabilir.

## ÖSYM tuzakları

> **$r^n$ yazmak:** $a_n = a_1 \cdot r^{\,n-1}$. $a_5$ için ilk terim $4$ kez $r$ ile çarpılır; $r^5$ kullanan bir sonraki terimi bulur.

> **Negatif ortak çarpanı unutmak:** $r^2 = 9$, $r^4 = 16$ gibi çift üslü eşitliklerde $r$'nin negatif değeri de vardır. Soru pozitif terim demiyorsa iki durumu da kontrol et; bazen istenen terim iki durumda da aynı çıkar.

> **Geometrik ortalamayı aritmetik ortalamayla karıştırmak:** $3$, $x$, $12$ geometrik dizide $x = \frac{3 + 12}{2}$ **değildir**; $x^2 = 3 \cdot 12 = 36$'dır.

> **Toplamı çarpım sanmak:** Geometrik dizide eşit uzaklıktaki terimlerin **çarpımı** eşittir; $a_2 + a_8 = a_4 + a_6$ genellikle doğru değildir.

> **Kat ile adımı karıştırmak:** "Her katlamada iki katına çıkar" denen durumda başlangıç $0$. adımdır; $n$ adımdan sonra değer başlangıcın $2^n$ katıdır. Dizinin ilk terimini hangi ana koyduğuna dikkat et.

## Kendini dene

### Soru 1
$2, 6, 18, \dots$ geometrik dizisinin kaçıncı terimi $1458$'dir?

A) $4$
B) $5$
C) $6$
D) $7$
E) $8$

**Cevap:** D
**Çözüm:** $2 \cdot 3^{\,n-1} = 1458$, $3^{\,n-1} = 729 = 3^6$, $n - 1 = 6$, $n = 7$. Üssü $n$ sanan $3^n = 729$ yazıp $6$ bulur.

### Soru 2
Genel terimi $a_n = 3 \cdot 2^{\,n+1}$ olan geometrik dizinin ilk terimi kaçtır?

A) $3$
B) $6$
C) $12$
D) $24$
E) $48$

**Cevap:** C
**Çözüm:** $n = 1$ için $a_1 = 3 \cdot 2^{2} = 12$. Genel terimdeki katsayıyı ilk terim sanan $3$ bulur; $24$ ise ikinci terimdir. Ortak çarpan $\frac{a_{n+1}}{a_n} = 2$'dir.

### Soru 3
Pozitif terimli bir geometrik dizide $a_3 = 4$ ve $a_9 = 36$ olduğuna göre $a_6$ kaçtır?

A) $12$
B) $16$
C) $18$
D) $20$
E) $24$

**Cevap:** A
**Çözüm:** $6$, $3$ ile $9$'un tam ortasıdır: $a_6^2 = a_3 \cdot a_9 = 144$; terimler pozitif olduğundan $a_6 = 12$. $20$, iki terimin aritmetik ortalamasını alan birinin cevabıdır.

## Özet kartı

- Geometrik dizi: ardışık terimlerin oranı sabit, $\frac{a_{n+1}}{a_n} = r$; terimler ve $r$ sıfırdan farklıdır.
- Genel terim: $a_n = a_1 \cdot r^{\,n-1}$; iki terimden: $a_n = a_k \cdot r^{\,n-k}$.
- Üs çiftse ($r^2$, $r^4$) $r$ için pozitif ve negatif iki değer düşün.
- $x + y = z + t$ ise $a_x \cdot a_y = a_z \cdot a_t$; baştan ve sondan eşit uzaklıktaki terimlerin çarpımı eşittir.
- Ardışık $a$, $b$, $c$ için $b^2 = a \cdot c$; pozitif terimlerde $b$, geometrik ortalamadır.
- $b$ ile $c$ arasına $k$ terim: $r^{\,k+1} = \frac{c}{b}$.

## Sonraki adım

Alıştırmaya geç (aşağıdaki düğme). Sonraki ders **Aritmetik ve Geometrik Dizilerde Sonlu Toplamlar**: bu iki dersteki dizilerin ilk $n$ teriminin toplamını, terimleri tek tek toplamadan bulmayı öğreneceksin. Aritmetik dizide "baştan ve sondan eşit uzaklıktaki terimlerin toplamı eşittir" kuralı orada formüle dönüşecek.
