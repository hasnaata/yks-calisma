---
baslik: Belirli İntegral Kavramı
ders: ayt-matematik
sure: 25 dk
kaynak: MEBİ Konu Özeti 52ccdf8f12
guncelleme: 2026-12-12
---
# Belirli İntegral Kavramı

<div class="giris" dir="rtl" lang="ar">

**الدرس ده عن إيه؟** عن التكامل المحدود (belirli integral): إزاي تحسب قيمته بسرعة من غير ما تجمع مستطيلات، باستخدام الدالة الأصلية (ters türev).

- هتعرف يعني إيه الحد الأدنى (alt sınır) والحد الأعلى (üst sınır)، وليه الثابت c مش بيتكتب هنا.
- هتتعلم القاعدة الأساسية: تجيب الدالة الأصلية F، وتعوّض بالحد الأعلى وتطرح منها التعويض بالحد الأدنى.
- هتشوف بمثال شبه المنحرف (yamuk) إن النتيجة دي هي نفسها المساحة اللي تحت الخط، وهتستخدم كمان تغيير المتغير (değişken değiştirme) وتغيّر معاه الحدود.

**ليه مهم؟** في AYT كل سنة فيه سؤال على الأقل بيطلب قيمة تكامل محدود أو مجهول جوّه الحدود، والقاعدة دي هي اللي بتحله.

لو فاكر قواعد التكامل من الدروس اللي فاتت، الدرس ده هيبقى سهل عليك.

</div>

**Bu dersin sonunda:** bir fonksiyonun ters türevini bulup $\int_a^b f(x)\,dx = F(b) - F(a)$ kuralıyla belirli integrali hesaplayabilecek, sınırlarda bilinmeyen olan soruları çözebilecek ve değişken değiştirirken sınırları da dönüştürebileceksin.

> **AYT'de yeri:** Her yıl en az bir soru doğrudan belirli integral hesabıdır: "$\int_1^2 (6x - 1)\,dx$ kaçtır?", "$\int_0^k (2x + 1)\,dx = 12$ ise $k$ kaçtır?", "$g(x) = \int_1^x f(t)\,dt$ ise $g'(2)$ kaçtır?". Alan sorularının da son adımı bu hesaptır.

## Önce hatırla

<details><summary>Riemann toplamından: $f(x) = x^2$ için $[0, 2]$ aralığı 4 eşit parçaya bölünürse alt toplam ve üst toplam kaç olur?</summary>
$\Delta x = 0{,}5$ ve $f$ artandır. Alt toplam sol uçlarla: $0{,}5\,(0 + 0{,}25 + 1 + 2{,}25) = 1{,}75$. Üst toplam sağ uçlarla: $0{,}5\,(0{,}25 + 1 + 2{,}25 + 4) = 3{,}75$. Gerçek alan bu ikisinin arasındadır.
</details>

<details><summary>Riemann toplamından: $\displaystyle\lim_{n\to\infty}\sum_{k=1}^{n} \frac{3}{n}\cdot f\!\left(\frac{3k}{n}\right)$ hangi integraldir?</summary>
$\Delta x = \frac{3}{n}$, $c_k = 0 + k\cdot\frac{3}{n}$; aralık $[0, 3]$. Limit $\int_0^3 f(x)\,dx$'tir. $f(x) = 2x$ için bu limitin $9$ olduğunu Riemann toplamıyla bulmuştuk.
</details>

## Belirli integral ve sınırlar

Önceki derste $\int_a^b f(x)\,dx$ sayısını Riemann toplamının limiti olarak tanımladık.

$$\int_a^b f(x)\,dx$$

ifadesinde $a$'ya **alt sınır**, $b$'ye **üst sınır**, $f(x)$'e integrali alınan fonksiyon denir. Belirsiz integral bir fonksiyon ailesiydi ($F(x) + c$); belirli integral ise **bir sayıdır**. Bu yüzden içindeki değişkenin adı önemli değildir:

$$\int_1^2 x^2\,dx = \int_1^2 t^2\,dt$$

## Hesaplama kuralı: $F(b) - F(a)$

**Örnek.** Riemann toplamıyla uzun bir limit hesabından sonra $\int_0^3 2x\,dx = 9$ bulmuştuk. Şimdi ters türevi kullanalım. $2x$'in bir ters türevi $F(x) = x^2$:

$$F(3) - F(0) = 9 - 0 = 9$$

Aynı sonuç, iki satırda. $\int_0^2 x^2\,dx$ için $F(x) = \frac{x^3}{3}$: $F(2) - F(0) = \frac{8}{3}$. Bu da tablodaki alt ve üst toplamların sıkıştığı $\frac{8}{3}$ değeridir.

![İki grafik yan yana. Solda y = 2x doğrusunun altında 0 ile 3 arasında mavi boyalı üçgen, içinde 9 yazıyor; başlık Üçgen: 3 · 6 ÷ 2 = 9. Sağda y = x² eğrisinin altında 0 ile 2 arasında yeşil boyalı bölge, içinde 8/3 yazıyor.](gorsel/ayt-matematik/21-02-alan.svg "İki boyalı bölgenin alanı da F(b) − F(a) ile bulunur. Soldakini üçgen formülüyle kontrol edebilirsin.")

**Kural.** $f$, $[a, b]$ aralığında sürekli ve $F'(x) = f(x)$ ise

$$\int_a^b f(x)\,dx = \Big[F(x)\Big]_a^b = F(b) - F(a)$$

Köşeli parantez gösterimi "önce $F$'yi yaz, sonra sınırları yerine koy" demektir.

**Neden $c$ yok?** Ters türevi $F(x) + c$ diye yazsak bile:

$$\big(F(b) + c\big) - \big(F(a) + c\big) = F(b) - F(a)$$

Sabit sadeleşir. Belirli integralde $+\,c$ yazılmaz.

![Akış şeması: integral verildi, ters türev F bulunur; değişken değiştirildiyse sınırlar da yeni değişkene çevrilir; sonra F(b) ve F(a) hesaplanır; sonuç F(b) − F(a), c yazılmaz.](gorsel/ayt-matematik/21-02-adimlar.svg "Her belirli integral sorusunda bu sırayı izle. Sarı kutu yalnızca değişken değiştirirken gerekir.")

## Neden alanı veriyor? Yamuk örneği

**Örnek.** $f(x) = x + 1$ doğrusunun altında, $[1, 3]$ aralığında kalan bölge bir dik yamuktur. Paralel kenarlar $f(1) = 2$ ve $f(3) = 4$, yükseklik $3 - 1 = 2$:

$$A = \frac{2 + 4}{2} \cdot 2 = 6$$

Şimdi integralle: $F(x) = \frac{x^2}{2} + x$.

$$F(3) - F(1) = \left(\frac{9}{2} + 3\right) - \left(\frac{1}{2} + 1\right) = 7{,}5 - 1{,}5 = 6$$

![Koordinat düzleminde y = x + 1 doğrusu. x = 1 ile x = 3 arasında doğrunun altında sarı boyalı dik yamuk; sol kenarı f(1) = 2, sağ kenarı f(3) = 4, içinde A = 6 yazıyor.](gorsel/ayt-matematik/21-02-yamuk.svg "Yamuk formülü de integral de 6 verir.")

**Genel durum.** $f(x) = mx + n$ ve $[a, b]$ aralığında grafik x ekseninin üstünde olsun. Yamuğun alanı:

$$A = \frac{f(a) + f(b)}{2}\cdot(b - a) = \left(m\cdot\frac{a + b}{2} + n\right)(b - a)$$

Ters türev $F(x) = \frac{mx^2}{2} + nx + c$ ile:

$$F(b) - F(a) = \frac{m(b^2 - a^2)}{2} + n(b - a) = \left(m\cdot\frac{a + b}{2} + n\right)(b - a) = A$$

İki sonuç aynıdır. Sonuç: $f(x) \ge 0$ ise $[a, b]$ aralığında grafiğin altında kalan alan $F(b) - F(a)$'dır.

> **Not:** Grafik x ekseninin altındaysa $f(x) < 0$ olur ve integral **negatif** çıkar. Örneğin $\int_0^1 (x - 1)\,dx = -\frac{1}{2}$. Bu sayı bir alan değildir; alan hesabı dersinde mutlak değerle çalışacaksın.

## Çözümlü örnekler

**Polinom.** $\int_1^2 (3x^2 - 2x + 1)\,dx$:

$$\Big[x^3 - x^2 + x\Big]_1^2 = (8 - 4 + 2) - (1 - 1 + 1) = 6 - 1 = 5$$

**Kök.** $\int_1^4 \sqrt{x}\,dx$: $\sqrt{x} = x^{1/2}$, ters türevi $\frac{2}{3}x^{3/2}$.

$$\frac{2}{3}\left(4^{3/2} - 1^{3/2}\right) = \frac{2}{3}(8 - 1) = \frac{14}{3}$$

**Üstel, logaritmik, trigonometrik.**

| İntegral | Ters türev | Hesap | Sonuç |
|---|---|---|---|
| $\int_0^1 e^x\,dx$ | $e^x$ | $e^1 - e^0$ | $e - 1$ |
| $\int_1^e \frac{1}{x}\,dx$ | $\ln x$ | $\ln e - \ln 1$ | $1$ |
| $\int_0^{\pi/2} \cos x\,dx$ | $\sin x$ | $\sin\frac{\pi}{2} - \sin 0$ | $1$ |

$e^0 = 1$ ve $\ln 1 = 0$ değerlerine dikkat: alt sınır $0$ diye $F(0)$'ı sıfır sanma.

## Sınırda bilinmeyen

**Örnek.** $k > 0$ ve $\int_0^k (2x + 1)\,dx = 12$ ise $k$ kaçtır?

$$\Big[x^2 + x\Big]_0^k = k^2 + k = 12 \quad\Rightarrow\quad k^2 + k - 12 = 0 \quad\Rightarrow\quad (k + 4)(k - 3) = 0$$

$k > 0$ olduğundan $k = 3$. Kontrol: $9 + 3 = 12$.

**Kural.** Sınırda bilinmeyen varsa integrali yine $F(b) - F(a)$ ile hesapla; çıkan denklemi çöz ve soruda verilen koşulla ($k > 0$ gibi) uygun kökü seç.

## Değişken değiştirme ile belirli integral

**Örnek.** $\int_0^1 2x\,(x^2 + 1)^3\,dx$.

$u = x^2 + 1$ dersek $du = 2x\,dx$. Sınırları da $u$'ya çevir: $x = 0$ iken $u = 1$, $x = 1$ iken $u = 2$.

$$\int_0^1 2x\,(x^2 + 1)^3\,dx = \int_1^2 u^3\,du = \Big[\frac{u^4}{4}\Big]_1^2 = \frac{16 - 1}{4} = \frac{15}{4}$$

**Kural.** Değişken değiştirince iki yol var: ya sınırları yeni değişkene çevirirsin (yukarıdaki gibi), ya da $u$ yerine yeniden $x^2 + 1$ yazıp eski sınırları kullanırsın. İkisini karıştırma: $u$ ile çalışırken eski sınırları ($0$ ve $1$) kullanan $\frac{1}{4}$ bulur ve yanılır.

## Üst sınır değişken olursa

**Örnek.** $g(x) = \int_1^x (t^2 + 1)\,dt$ olsun. $t^2 + 1$'in ters türevi $F(t) = \frac{t^3}{3} + t$:

$$g(x) = F(x) - F(1) = \frac{x^3}{3} + x - \frac{4}{3}$$

Türevini alırsan $g'(x) = x^2 + 1$ olur: integralin içindeki fonksiyon, $t$ yerine $x$ yazılmış hâliyle geri geldi. Ayrıca $g(1) = 0$'dır (alt ve üst sınır aynı).

**Kural.** $f$ sürekli ve $a$ sabit ise

$$g(x) = \int_a^x f(t)\,dt \quad\Rightarrow\quad g'(x) = f(x)$$

Sebebi: $g(x) = F(x) - F(a)$ ve $F(a)$ bir sabittir; türevi $F'(x) = f(x)$'tir.

## Değişim hızının integrali

$f$ bir büyüklüğün değişim hızıysa (hız, debi, üretim hızı), $\int_a^b f(x)\,dx$ o büyüklüğün $a$ ile $b$ arasındaki **toplam değişimidir**. Riemann dersindeki hız tablosunda yolu dikdörtgenlerle tahmin etmiştik; hız bir kural olarak verilirse yol tam olarak hesaplanır.

**Örnek.** Bir aracın hızı $v(t) = 4t + 1$ m/s ise ilk 2 saniyede aldığı yol:

$$\int_0^2 (4t + 1)\,dt = \Big[2t^2 + t\Big]_0^2 = 8 + 2 = 10 \text{ m}$$

## ÖSYM tuzakları

> **Sırayı ters çevirmek:** Sonuç $F(b) - F(a)$'dır; üst sınır önce yazılır. $F(a) - F(b)$ hesaplayan, cevabın işaretçe tersini bulur ve o seçenek hep vardır.

> **Alt sınırı atlamak:** Alt sınır $1$ ise $F(1)$ genellikle sıfır değildir. $\int_1^2 (6x - 1)\,dx$'te yalnızca $F(2) = 10$ yazan, $F(1) = 2$'yi çıkarmayı unutur; doğru cevap $8$'dir.

> **Negatif alt sınırda işaret:** $\int_{-1}^{2} 3x^2\,dx = 2^3 - (-1)^3 = 8 + 1 = 9$. $(-1)^3 = -1$ çıkarılınca toplanır.

> **$e^0$ ve $\cos 0$:** İkisi de $1$'dir, $0$ değil. $\int_0^\pi \sin x\,dx = -\cos\pi + \cos 0 = 2$.

> **Değişken değiştirip sınırları unutmak:** $u$ ile hesap yapıyorsan sınırlar da $u$ değerleri olmalı.

> **Sonuca $+\,c$ eklemek:** Belirli integral bir sayıdır; sabit sadeleşmiştir.

## Kendini dene

### Soru 1
$$\int_{-1}^{2} 3x^2\,dx$$

integralinin değeri kaçtır?

A) $3$
B) $7$
C) $8$
D) $9$
E) $12$

**Cevap:** D
**Çözüm:** Ters türev $x^3$: $2^3 - (-1)^3 = 8 + 1 = 9$. $(-1)^3$'ü çıkarırken işareti kaçıran $7$, alt sınırı hiç hesaba katmayan $8$ bulur.

### Soru 2
$$\int_0^{\ln 2} e^x\,dx$$

integralinin değeri kaçtır?

A) $0$
B) $\ln 2$
C) $1$
D) $2$
E) $e$

**Cevap:** C
**Çözüm:** Ters türev $e^x$: $e^{\ln 2} - e^0 = 2 - 1 = 1$. $e^0$'ı $0$ sanan $2$ bulur.

### Soru 3
$m > 0$ olmak üzere

$$\int_0^m (x + 2)\,dx = 6$$

olduğuna göre $m$ kaçtır?

A) $1$
B) $2$
C) $3$
D) $4$
E) $6$

**Cevap:** B
**Çözüm:** $\Big[\frac{x^2}{2} + 2x\Big]_0^m = \frac{m^2}{2} + 2m = 6$, yani $m^2 + 4m - 12 = 0$, $(m + 6)(m - 2) = 0$. $m > 0$ olduğundan $m = 2$. Kontrol: $2 + 4 = 6$.

## Özet kartı

- $\int_a^b f(x)\,dx$ bir sayıdır; $a$ alt sınır, $b$ üst sınır.
- $F' = f$ ise $\int_a^b f(x)\,dx = F(b) - F(a)$; $+\,c$ yazılmaz.
- $f(x) \ge 0$ ise sonuç grafiğin altındaki alandır (yamukla kontrol edilebilir); $f < 0$ ise integral negatif çıkar.
- Sınırda bilinmeyen: integrali hesapla, denklemi çöz, koşula uyan kökü seç.
- Değişken değiştirirken sınırları da yeni değişkene çevir.
- $g(x) = \int_a^x f(t)\,dt$ ise $g'(x) = f(x)$ ve $g(a) = 0$.

## Sonraki adım

Alıştırmaya geç (aşağıdaki düğme). Sonraki ders **Belirli İntegralin Özellikleri**: sınırlar yer değiştirince ne olur, integral bir ara noktadan nasıl bölünür, parçalı fonksiyonun integrali nasıl alınır? Hepsi bugünkü $F(b) - F(a)$ kuralından çıkar.
