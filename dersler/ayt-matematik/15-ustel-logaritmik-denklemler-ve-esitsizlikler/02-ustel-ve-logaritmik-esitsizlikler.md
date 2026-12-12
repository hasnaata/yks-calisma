---
baslik: Üstel ve Logaritmik Eşitsizlikler
ders: ayt-matematik
sure: 25 dk
kaynak: MEBİ Konu Özeti 77a76dbb17
guncelleme: 2026-12-12
---
# Üstel ve Logaritmik Eşitsizlikler

<div class="giris" dir="rtl" lang="ar">

**الدرس ده عن إيه؟** عن المتباينات الأسية (üstel eşitsizlikler) والمتباينات اللوغاريتمية (logaritmik eşitsizlikler): نفس فكرة المعادلات اللي فاتت، بس بدل علامة يساوي عندنا أكبر وأصغر.

- هتعرف إمتى علامة المتباينة تفضل زي ما هي وإمتى تتقلب: لو الأساس (taban) أكبر من ١ بتفضل، ولو بين صفر و١ بتتقلب.
- هتتعلم تكتب شرط التعريف (tanım şartı): اللي جوه اللوغاريتم لازم يكون موجب، وتقاطعه مع الحل في الآخر.
- هتحل متباينات محتاجة تغيير متغير (değişken değiştirme)، زي لما تحط t مكان أس من أسس ٢.

**ليه مهم؟** في AYT بييجي سؤال زي «كام عدد صحيح بيحقق المتباينة دي؟»، وأغلب الغلط بيبقى إن الطالب ينسى يقلب العلامة أو ينسى شرط التعريف.

خطوتين تفتكرهم بس: الأساس الأول، والشرط في الآخر. يلا بينا.

</div>

**Bu dersin sonunda:** tabanı aynı yapabildiğin üstel ve logaritmik eşitsizlikleri, tabana göre yönü doğru kurup tanım şartıyla kesiştirerek çözebileceksin.

> **AYT'de yeri:** "$\left(\frac{1}{2}\right)^{x-1} > 8$ eşitsizliğinin çözüm kümesi nedir?", "$\log_3(2x-1) \le 2$ eşitsizliğini sağlayan kaç tam sayı vardır?", "Karekök içinde logaritma bulunan bir fonksiyonun en geniş tanım kümesi nedir?" gibi sorular gelir. Çoğu sorunun cevabı tam sayı sayısı ya da toplamıdır; bu yüzden aralığın ucunun dahil olup olmadığı puan kazandırır.

## Önce hatırla

<details><summary>Üstel denklemlerden: $2^{x-1} = 32$ denkleminin çözümü nedir?</summary>
$32 = 2^5$ olduğundan iki taraf aynı tabanda: $2^{x-1} = 2^5$. Taban aynı ve $1$'den farklıysa üsler eşittir: $x - 1 = 5$, $x = 6$. Bu derste "$=$" yerine "$<$" ya da "$>$" gelecek; tek fark yönü korumak ya da çevirmek.
</details>

<details><summary>Logaritmik denklemlerden: $\log_x 9 = 2$ denkleminin çözüm kümesi nedir?</summary>
Tabanı karşıya at: $x^2 = 9$, yani $x = 3$ ya da $x = -3$. Taban pozitif ve $1$'den farklı olmalı: $x = -3$ atılır. Çözüm kümesi $\{3\}$. Şartı sona bırakıp kontrol etme alışkanlığı eşitsizliklerde daha da önemli.
</details>

## Yön neden değişir?

**Örnek.** $1 < 2$ olduğunu biliyoruz. Bu iki sayıyı önce $2$ tabanına, sonra $\frac{1}{2}$ tabanına üs olarak yazalım:

$$2^1 = 2 < 4 = 2^2 \qquad\qquad \left(\tfrac{1}{2}\right)^1 = \tfrac{1}{2} > \tfrac{1}{4} = \left(\tfrac{1}{2}\right)^2$$

Tabanı $2$ olan ifadede sıra korundu; tabanı $\frac{1}{2}$ olanda sıra **ters döndü**.

![Koordinat düzleminde iki eğri. Mavi y = 2 üzeri x soldan sağa yükseliyor, üzerinde (1, 2) ve (2, 4) noktaları var. Yeşil y = 1/2 üzeri x soldan sağa iniyor, üzerinde (−1, 2) ve (−2, 4) noktaları var. İki eğri (0, 1) noktasında kesişiyor.](gorsel/ayt-matematik/15-02-ustel-yon.svg "Mavi eğri artan: x büyüdükçe y büyür. Yeşil eğri azalan: x büyüdükçe y küçülür. Eşitsizliğin yönünü bu davranış belirler.")

Nedeni grafiktedir: $a > 1$ iken $y = a^x$ **artandır**, $0 < a < 1$ iken **azalandır**. Artan fonksiyon sırayı korur, azalan fonksiyon sırayı tersine çevirir. Logaritma fonksiyonu da aynı biçimde davranır.

![Koordinat düzleminde iki eğri, ikisi de yalnızca x > 0 bölgesinde. Mavi y = log tabanı 2 x yükseliyor, (4, 2)'den geçiyor. Yeşil y = log tabanı 1/2 x iniyor, (4, −2)'den geçiyor. İkisi de (1, 0) noktasından geçiyor.](gorsel/ayt-matematik/15-02-log-yon.svg "İki eğri de y ekseninin sağında kalır: logaritmanın içi pozitif olmak zorunda. Taban 1'den büyükse eğri yükselir, 0 ile 1 arasındaysa iner.")

| Taban | Fonksiyon | Üsler ya da logaritmanın içleri karşılaştırılırken |
|---|---|---|
| $a > 1$ | artan | eşitsizlik **yön değiştirmez** |
| $0 < a < 1$ | azalan | eşitsizlik **yön değiştirir** |

## Üstel eşitsizlikler

Tabanı $1$'den farklı pozitif bir sayı olan ve üssünde bilinmeyen bulunan eşitsizliklere **üstel eşitsizlik** denir. Bir yanda üslü ifade, öbür yanda bir sayı ya da yine üslü bir ifade olabilir.

**Örnek 1.** $2^{x+1} > 16$

$16 = 2^4$ yaz: $2^{x+1} > 2^4$. Taban $2 > 1$, yön değişmez: $x + 1 > 4$, yani $x > 3$.

**Örnek 2.** $\left(\frac{1}{3}\right)^{2x-1} \le \frac{1}{27}$

$\frac{1}{27} = \left(\frac{1}{3}\right)^3$ yaz. Taban $\frac{1}{3}$, $0$ ile $1$ arasında: yön değişir.

$$2x - 1 \ge 3 \quad\Rightarrow\quad x \ge 2$$

Kontrol: $x = 3$ için $\left(\frac{1}{3}\right)^5 = \frac{1}{243} \le \frac{1}{27}$. Doğru.

**Kural.** $a > 0$ ve $a \ne 1$ olmak üzere $a^{f(x)} \ge a^{g(x)}$ ise

- $a > 1$ için $f(x) \ge g(x)$,
- $0 < a < 1$ için $f(x) \le g(x)$.

### Önce aynı tabana getir

**Örnek 3.** $4^x < 8$: iki yanı $2$ tabanında yaz. $2^{2x} < 2^3$, taban $2$: $2x < 3$, $x < \frac{3}{2}$.

**Örnek 4.** $0{,}25^{x} \ge 2^{x-6}$: $0{,}25 = \frac{1}{4} = 2^{-2}$, yani $2^{-2x} \ge 2^{x-6}$. Taban $2$: $-2x \ge x - 6$, $-3x \ge -6$, $x \le 2$.

Burada son adımda $-3$'e bölerken yön değişti; bu, cebirdeki bilinen kuraldır, tabanla ilgisi yoktur. Tabanı $1$'den büyük tek tabana ($2$) çevirdiğin için taban yüzünden yön değişmedi. İfadeyi $\frac{1}{2}$ tabanına çevirseydin taban yüzünden yön değişirdi ve aynı sonuca ulaşırdın.

Tabanlar aynı yapılamıyorsa logaritma alınır: $3^x > 7$ ise taban $3 > 1$ olduğundan $x > \log_3 7$.

### Üslü ifade hep pozitiftir

$a^{f(x)} > 0$ her $x$ için doğrudur. Bu yüzden:

- $3^x > -1$ eşitsizliğini **her** gerçek sayı sağlar: çözüm kümesi $\mathbb{R}$.
- $5^x \le 0$ eşitsizliğini hiçbir gerçek sayı sağlamaz: çözüm kümesi $\varnothing$.

### Değişken değiştirme

**Örnek 5.** $4^x - 3 \cdot 2^x - 4 < 0$

$4^x = (2^x)^2$. $t = 2^x$ dersen $t > 0$ olur ve eşitsizlik ikinci dereceden olur:

$$t^2 - 3t - 4 < 0 \quad\Rightarrow\quad (t - 4)(t + 1) < 0 \quad\Rightarrow\quad -1 < t < 4$$

$t > 0$ şartıyla $0 < t < 4$, yani $2^x < 2^2$, $x < 2$. Çözüm kümesi $(-\infty, 2)$. Buradaki "$-1 < t$" bilgisi zaten her $x$ için sağlanır; sonucu yalnızca $t < 4$ belirler.

> **Tuzak:** $t = 2^x$ dedikten sonra $t$ için bulduğun aralığı $x$'e geri çevirmeyi unutmak. Soru $x$'i soruyor; $0 < t < 4$ cevap değil, ara adımdır.

## Logaritmik eşitsizlikler

Tabanı $1$'den farklı pozitif sayı, içi bilinmeyene bağlı pozitif bir ifade olan logaritmaların eşitsizliğine **logaritmik eşitsizlik** denir. Bir yanda logaritma, öbür yanda bir sayı ya da yine logaritma olabilir.

Burada iş iki parçadır: logaritmayı kaldırırken yönü tabana göre kurmak **ve** logaritmanın tanım şartını yazmak.

**Kural.** $a > 0$, $a \ne 1$ olmak üzere $\log_a f(x) \le \log_a g(x)$ ise

- $a > 1$ için $f(x) \le g(x)$ (logaritma artan, yön değişmez),
- $0 < a < 1$ için $f(x) \ge g(x)$ (logaritma azalan, yön değişir),
- her durumda $f(x) > 0$ ve $g(x) > 0$ olmalıdır.

![Akış şeması: eşitsizliği gör, tanım şartlarını yaz, iki yanı aynı tabana getir. Taban 1'den büyükse yön aynı kalır, 0 ile 1 arasındaysa yön değişir. Sonra şartlarla kesiştir ve çözüm kümesini yaz.](gorsel/ayt-matematik/15-02-adimlar.svg "Şartı ilk adımda yaz, son adımda kullan. Arada yalnızca taban karar verir.")

**Örnek 6.** $\log_2(x - 1) < 3$

1. Şart: $x - 1 > 0$, yani $x > 1$.
2. $3 = \log_2 8$ yaz: $\log_2(x - 1) < \log_2 8$.
3. Taban $2 > 1$, yön aynı: $x - 1 < 8$, $x < 9$.
4. Kesişim: $1 < x < 9$. Bu aralıkta $2, 3, \dots, 8$ olmak üzere $7$ tam sayı var.

**Örnek 7.** $\log_{\frac{1}{2}}(2x - 4) \ge -2$

1. Şart: $2x - 4 > 0$, yani $x > 2$.
2. $-2 = \log_{\frac{1}{2}} 4$, çünkü $\left(\frac{1}{2}\right)^{-2} = 4$.
3. Taban $\frac{1}{2}$, yön değişir: $2x - 4 \le 4$, $x \le 4$.
4. Kesişim: $2 < x \le 4$.

![Üç sayı doğrusu alt alta. Birincide tanım şartı x > 2: 2'de içi boş nokta, sağa doğru mavi çizgi. İkincide eşitsizlik x ≤ 4: 4'te içi dolu nokta, sola doğru yeşil çizgi. Üçüncüde çözüm 2 < x ≤ 4: 2'de içi boş, 4'te içi dolu nokta, arası kırmızı.](gorsel/ayt-matematik/15-02-kesisim.svg "Çözüm, iki koşulun ortak bölgesidir. 2 dahil değil (logaritmanın içi 0 olamaz), 4 dahil (eşitlik izinli).")

Şartı yazmasaydın $x \le 4$ der, örneğin $x = 0$'ı çözüm sanardın. Oysa $x = 0$ için logaritmanın içi $-4$ olur ve ifade tanımsızdır.

**Örnek 8 (iki yanı logaritma).** $\log_3(x + 5) > \log_3(2x - 1)$

- Şartlar: $x + 5 > 0 \Rightarrow x > -5$ ve $2x - 1 > 0 \Rightarrow x > \frac{1}{2}$. İkisi birlikte: $x > \frac{1}{2}$.
- Taban $3 > 1$: $x + 5 > 2x - 1$, $x < 6$.
- Çözüm: $\frac{1}{2} < x < 6$.

**Örnek 9 (önce özellik kullan).** $\log_2 x + \log_2(x - 2) < 3$

- Şartlar: $x > 0$ ve $x > 2$, yani $x > 2$.
- Toplamı tek logaritmaya çevir: $\log_2\big(x(x - 2)\big) < \log_2 8$.
- Taban $2$: $x^2 - 2x < 8$, $x^2 - 2x - 8 < 0$, $(x - 4)(x + 2) < 0$, yani $-2 < x < 4$.
- Şartla kesişim: $2 < x < 4$.

> **Tuzak:** Şartı, toplamı tek logaritmaya çevirdikten **sonra** yazmak. $\log_2\big(x(x - 2)\big)$ ifadesi $x < 0$ için de tanımlıdır; ama soruda yazan $\log_2 x$ değil. Şartı her zaman sorudaki ilk hâline bakarak yaz.

## ÖSYM tuzakları

> **Taban 1'den küçükken yönü çevirmemek:** $\left(\frac{1}{2}\right)^{x} > \frac{1}{8}$ eşitsizliğinden $x > 3$ değil $x < 3$ çıkar. Seçeneklerde ters yönlü cevap mutlaka bulunur.

> **Logaritmanın tanım şartını unutmak:** $\log_{\frac{1}{3}} x > -1$ eşitsizliğinden yalnızca $x < 3$ yazan, negatif sayıları da çözüm sanır. Doğrusu $0 < x < 3$.

> **Uç noktaları karıştırmak:** Şarttan gelen uç ($f(x) > 0$) hep **hariçtir**; eşitsizlik "$\le$" ise öbür uç **dahildir**. Tam sayı sayarken bu fark bir eksik ya da bir fazla cevaba götürür.

> **Negatif sayıya bölerken yönü unutmak:** Tabanla ilgili yön kuralından sonra doğrusal eşitsizliği çözerken $-3x \ge -6$ gibi bir adımda yön yine değişir.

> **Üslü ifadenin işaretini unutmak:** $2^x$ hiçbir zaman $0$ ya da negatif olmaz. $t = 2^x$ dönüşümünde $t > 0$ şartı çözümün bir parçasıdır.

## Kendini dene

### Soru 1
$\left(\frac{1}{5}\right)^{x-3} > 25$ eşitsizliğinin çözüm kümesi aşağıdakilerden hangisidir?

A) $x < 1$
B) $x > 1$
C) $x < 5$
D) $x > 5$
E) $x < -1$

**Cevap:** A
**Çözüm:** $25 = \left(\frac{1}{5}\right)^{-2}$. Taban $\frac{1}{5}$ olduğu için yön değişir: $x - 3 < -2$, $x < 1$. Kontrol: $x = 0$ için $5^3 = 125 > 25$. Yönü çevirmeyen $x > 1$, $25 = \left(\frac{1}{5}\right)^{2}$ sanan $x < 5$ bulur.

### Soru 2
$\log_5(2x - 1) \le \log_5(x + 3)$ eşitsizliğini sağlayan kaç tane $x$ tam sayısı vardır?

A) $3$
B) $4$
C) $5$
D) $6$
E) $7$

**Cevap:** B
**Çözüm:** Şartlar $x > \frac{1}{2}$ ve $x > -3$, birlikte $x > \frac{1}{2}$. Taban $5 > 1$: $2x - 1 \le x + 3$, $x \le 4$. Çözüm $\frac{1}{2} < x \le 4$: tam sayılar $1, 2, 3, 4$. $5$, $x = 0$'ı da sayan; $3$, $4$'ü dahil etmeyen birinin cevabıdır.

### Soru 3
$\log_{0{,}2} x > \log_{0{,}2}(6 - x)$ eşitsizliğinin çözüm kümesi aşağıdakilerden hangisidir?

A) $(-\infty, 3)$
B) $(0, 6)$
C) $(0, 3)$
D) $(3, 6)$
E) $(3, \infty)$

**Cevap:** C
**Çözüm:** Şartlar $x > 0$ ve $6 - x > 0$, yani $0 < x < 6$. Taban $0{,}2 < 1$, yön değişir: $x < 6 - x$, $x < 3$. Kesişim $(0, 3)$. Yönü çevirmeyen $(3, 6)$, şartı unutan $(-\infty, 3)$ bulur.

## Özet kartı

- Taban $a > 1$: fonksiyon artan, üsler ya da logaritmanın içleri karşılaştırılırken **yön aynı kalır**.
- Taban $0 < a < 1$: fonksiyon azalan, **yön değişir**.
- Önce iki yanı aynı tabana getir; sayıyı da o tabanda yaz ($3 = \log_2 8$, $\frac{1}{27} = \left(\frac{1}{3}\right)^3$).
- Logaritmanın içi pozitif olmalı: şartı en başta yaz, sonucu onunla kesiştir. Şarttan gelen uç hep hariçtir.
- $a^{f(x)} > 0$ her zaman doğrudur; $t = a^x$ dönüşümünde $t > 0$ şartını kullan, sonra $x$'e dön.
- Tam sayı sayarken uçların dahil olup olmadığına bak.

## Sonraki adım

Alıştırmaya geç (aşağıdaki düğme). Sonraki ders **Gerçek Hayat Durumları ile İlgili Üstel ve Logaritmik Fonksiyon Problemleri**: ses düzeyi, deprem büyüklüğü ve fosil yaşı gibi durumlarda bu dersteki denklem ve eşitsizlikleri kullanacaksın.
