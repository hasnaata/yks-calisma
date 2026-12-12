---
baslik: Sinüs ve Kosinüs Fonksiyonlarının İki Kat Açı Formülleri
ders: ayt-matematik
sure: 25 dk
kaynak: MEBİ Konu Özeti 9412aa2b48
guncelleme: 2026-12-12
---
# Sinüs ve Kosinüs Fonksiyonlarının İki Kat Açı Formülleri

<div class="giris" dir="rtl" lang="ar">

**الدرس ده عن إيه؟** عن جيب (sinüs) وجيب تمام (kosinüs) ضعف الزاوية، يعني تحسب جيب وجيب تمام الزاوية المضاعفة لو عارف جيب وجيب تمام الزاوية نفسها.

- هتعرف إن قانون ضعف الزاوية (iki kat açı formülü) بيطلع على طول من قانون المجموع (toplam formülü) لما تحط الزاويتين زي بعض.
- هتتعلم تلات أشكال لجيب تمام الزاوية المضاعفة، وتختار منهم اللي يناسب المعطيات.
- هتستخدم مربع مجموع الجيب وجيب التمام علشان تلاقي جيب الزاوية المضاعفة، وتبسّط كسور بالتحليل (çarpanlara ayırma).

**ليه مهم؟** القوانين دي من أكتر حاجات بتتكرر في أسئلة المثلثات في AYT، خصوصًا في التبسيط وحساب القيم.

ركّز في الأمثلة المحلولة، وهتلاقي القوانين بقت سهلة.

</div>

**Bu dersin sonunda:** $\sin 2\alpha$ ve $\cos 2\alpha$ değerlerini $\sin\alpha$ ya da $\cos\alpha$'dan doğru işaretle hesaplayabilecek, $\cos 2\alpha$'nın üç biçiminden uygun olanı seçebilecek ve bu formüllerle ifadeleri sadeleştirebileceksin.

> **AYT'de yeri:** "$\sin\alpha = \frac{3}{5}$ ve $\alpha$ 2. bölgede ise $\sin 2\alpha$ kaçtır?", "$\sin x + \cos x = \frac{1}{3}$ ise $\sin 2x$ kaçtır?", "$\sin 15^\circ\cos 15^\circ$ kaçtır?" gibi değer soruları ve $\frac{\sin 2x}{1 + \cos 2x}$ türünden sadeleştirmeler gelir. Bir üçgende bir açının ötekinin iki katı olduğu geometri soruları da bu formüllerle çözülür.

## Önce hatırla

<details><summary>Geçen dersten: $\tan\alpha = \frac{1}{2}$ ise $\tan(45^\circ + \alpha)$ kaçtır?</summary>
$\tan(45^\circ + \alpha) = \frac{1 + \frac{1}{2}}{1 - 1\cdot\frac{1}{2}} = \frac{\frac{3}{2}}{\frac{1}{2}} = 3$. Pay artı, payda eksi.
</details>

<details><summary>Önceki dersten: $\cos(\alpha + \beta)$ formülünde ortadaki işaret nedir?</summary>
Eksidir: $\cos(\alpha + \beta) = \cos\alpha\cos\beta - \sin\alpha\sin\beta$. Kosinüste toplam formülü eksi, fark formülü artı işaretlidir; sinüste işaret açılar arasındaki işaretle aynıdır.
</details>

## 1. Sinüs iki kat açı formülü

Sinüs toplam formülünde iki açıyı eşit al, yani $\beta$ yerine $\alpha$ yaz:

$$\sin(\alpha + \alpha) = \sin\alpha\cos\alpha + \cos\alpha\sin\alpha = 2\sin\alpha\cos\alpha$$

**Örnek.** $\sin\alpha = \frac{3}{5}$ ve $\frac{\pi}{2} < \alpha < \pi$ ise $\sin 2\alpha$ kaçtır?

1. Dik üçgen $3$, $4$, $5$: $|\cos\alpha| = \frac{4}{5}$. $\alpha$ 2. bölgede, kosinüs negatif: $\cos\alpha = -\frac{4}{5}$.
2. $\sin 2\alpha = 2\cdot\frac{3}{5}\cdot\left(-\frac{4}{5}\right) = -\frac{24}{25}$.

Kontrol: $\alpha$ 2. bölgedeyse $2\alpha$, $\pi$ ile $2\pi$ arasındadır; orada sinüs negatiftir. Tutuyor.

**Kural (sinüs iki kat açı).**

$$\sin 2\alpha = 2\sin\alpha\cos\alpha$$

Formül her açı için geçerlidir; "iki katı" ilişkisi neyse odur. Örneğin $\sin\alpha = 2\sin\frac{\alpha}{2}\cos\frac{\alpha}{2}$ ve $\sin 4x = 2\sin 2x\cos 2x$.

**Örnek 2.** $\sin 15^\circ\cdot\cos 15^\circ$ kaçtır?

Çarpım formülün yarısıdır: $\sin 15^\circ\cos 15^\circ = \frac{1}{2}\cdot 2\sin 15^\circ\cos 15^\circ = \frac{1}{2}\sin 30^\circ = \frac{1}{4}$.

### Neden doğru? Bir alan hesabı

![Bacakları 1 birim olan ikizkenar OAB üçgeni, tepe açısı O'da. O'dan tabana inen kırmızı kesikli yükseklik OH, tepe açısını iki eşit α açısına bölüyor. Yüksekliğin uzunluğu cos α, tabanın iki yarısı sin α olarak yazılı.](gorsel/ayt-matematik/11-03-ikizkenar.svg "Tepe açısı 2α. Alanı iki yoldan yaz: iki kenar ve aradaki açıyla, ya da taban çarpı yükseklik bölü 2 ile.")

Bacakları $1$ olan ikizkenar üçgende tepe açısı $2\alpha$ olsun. Yükseklik açıyı ikiye böler; her yarıda hipotenüs $1$ olduğu için yarım taban $\sin\alpha$, yükseklik $\cos\alpha$'dır.

- İki kenar ve aradaki açıyla alan: $\frac{1}{2}\cdot 1\cdot 1\cdot\sin 2\alpha$.
- Taban ve yükseklikle alan: $\frac{1}{2}\cdot 2\sin\alpha\cdot\cos\alpha = \sin\alpha\cos\alpha$.

İkisi aynı alan: $\frac{1}{2}\sin 2\alpha = \sin\alpha\cos\alpha$, yani $\sin 2\alpha = 2\sin\alpha\cos\alpha$.

> **Tuzak:** $\sin 2x = 2\sin x$ **değildir**. Aşağıdaki grafikte $y = \sin 2x$ en çok $1$'e çıkar, $y = 2\sin x$ ise $2$'ye. $x = \frac{\pi}{4}$ iken $\sin\frac{\pi}{2} = 1$, ama $2\sin\frac{\pi}{4} = \sqrt{2}$.

![Koordinat düzleminde 0 ile 2π arası iki eğri: mavi düz çizgi y eşittir sin 2x, iki tam dalga yapıyor ve en çok 1'e çıkıyor; kırmızı kesikli çizgi y eşittir 2 sin x, bir dalga yapıyor ve en çok 2'ye çıkıyor. x eşittir π bölü 4'te mavi nokta 1'de, kırmızı nokta yaklaşık 1,41'de.](gorsel/ayt-matematik/11-03-sin2x.svg "Açıyı ikiye katlamak değeri ikiye katlamaz. Noktalar x = π/4'teki farkı gösteriyor.")

## 2. Kosinüs iki kat açı formülleri

Kosinüs toplam formülünde $\beta$ yerine $\alpha$ yaz:

$$\cos(\alpha + \alpha) = \cos\alpha\cos\alpha - \sin\alpha\sin\alpha = \cos^2\alpha - \sin^2\alpha$$

$\sin^2\alpha + \cos^2\alpha = 1$ eşitliğinden $\cos^2\alpha = 1 - \sin^2\alpha$ ve $\sin^2\alpha = 1 - \cos^2\alpha$ yazılır. Bunları yerine koyunca iki biçim daha çıkar:

$$\cos 2\alpha = (1 - \sin^2\alpha) - \sin^2\alpha = 1 - 2\sin^2\alpha$$

$$\cos 2\alpha = \cos^2\alpha - (1 - \cos^2\alpha) = 2\cos^2\alpha - 1$$

**Örnek.** $\sin\alpha = \frac{3}{5}$ ve $\frac{\pi}{2} < \alpha < \pi$ ise $\cos 2\alpha$ kaçtır?

Yalnız sinüs yeter, işarete bile gerek yok: $\cos 2\alpha = 1 - 2\cdot\frac{9}{25} = \frac{7}{25}$.

Kontrol (öbür biçimle): $\cos^2\alpha - \sin^2\alpha = \frac{16}{25} - \frac{9}{25} = \frac{7}{25}$. Tutuyor.

**Kural (kosinüs iki kat açı).**

| Biçim | Ne zaman kullanılır? |
|---|---|
| $\cos 2\alpha = \cos^2\alpha - \sin^2\alpha$ | İkisi de biliniyorsa, iki kare farkı gerekiyorsa |
| $\cos 2\alpha = 1 - 2\sin^2\alpha$ | Yalnız $\sin\alpha$ biliniyorsa |
| $\cos 2\alpha = 2\cos^2\alpha - 1$ | Yalnız $\cos\alpha$ biliniyorsa |

![Karar şeması: cos 2α isteniyor; ne verildi? Yalnız sin α verildiyse 1 eksi 2 sin kare α; yalnız cos α verildiyse 2 cos kare α eksi 1; ikisi de verildiyse cos kare α eksi sin kare α.](gorsel/ayt-matematik/11-03-secim.svg "Verilene göre biçim seç; kareler olduğu için α'nın bölgesine gerek kalmaz.")

Son iki biçimde kare alındığı için $\cos 2\alpha$ bulunurken $\alpha$'nın bölgesine bakmak gerekmez. $\sin 2\alpha$ için ise hem sinüs hem kosinüs, işaretleriyle birlikte gerekir.

**Örnek 2 (yarım açı).** Formül her "iki katı" ilişkisinde çalışır. $\alpha$ yerine $\frac{x}{2}$ yazarsan:

$$\cos x = 1 - 2\sin^2\frac{x}{2} \quad\Rightarrow\quad 1 - \cos x = 2\sin^2\frac{x}{2}, \qquad 1 + \cos x = 2\cos^2\frac{x}{2}$$

**Örnek 3 (sadeleştirme).** $\dfrac{\sin 2x}{1 + \cos 2x}$ ifadesini sadeleştirelim.

Paydada $1 + \cos 2x$ var; $\cos 2x = 2\cos^2 x - 1$ seçilirse $1$'ler gider:

$$\frac{2\sin x\cos x}{1 + 2\cos^2 x - 1} = \frac{2\sin x\cos x}{2\cos^2 x} = \frac{\sin x}{\cos x} = \tan x$$

**Kural.** Paydada $1 + \cos 2x$ varsa $2\cos^2 x - 1$; $1 - \cos 2x$ varsa $1 - 2\sin^2 x$ biçimini seç. Amaç $1$'leri yok etmektir.

## 3. $(\sin\alpha \pm \cos\alpha)^2$ ve $\sin 2\alpha$

**Örnek.** $\sin x + \cos x = \frac{1}{3}$ ise $\sin 2x$ kaçtır?

İki tarafın karesini al:

$$\sin^2 x + 2\sin x\cos x + \cos^2 x = \frac{1}{9} \quad\Rightarrow\quad 1 + \sin 2x = \frac{1}{9} \quad\Rightarrow\quad \sin 2x = -\frac{8}{9}$$

**Kural.**

$$(\sin\alpha + \cos\alpha)^2 = 1 + \sin 2\alpha, \qquad (\sin\alpha - \cos\alpha)^2 = 1 - \sin 2\alpha$$

Toplam ya da fark verilip $\sin 2\alpha$ (ya da $\sin\alpha\cos\alpha$) istendiğinde kare alırsın. Tersine, $\sin 2\alpha$ verilince $\sin\alpha \pm \cos\alpha$'nın karesini bulursun; karekök alırken işareti açının bölgesinden seç.

## 4. İki kare farkı ile çarpanlara ayırma

$\cos 2\alpha$'nın üç biçimi de iki kare farkıdır:

$$\cos 2\alpha = \cos^2\alpha - \sin^2\alpha = (\cos\alpha - \sin\alpha)(\cos\alpha + \sin\alpha)$$

$$\cos 2\alpha = 1 - 2\sin^2\alpha = \left(1 - \sqrt{2}\sin\alpha\right)\left(1 + \sqrt{2}\sin\alpha\right)$$

$$\cos 2\alpha = 2\cos^2\alpha - 1 = \left(\sqrt{2}\cos\alpha - 1\right)\left(\sqrt{2}\cos\alpha + 1\right)$$

İkinci ve üçüncü satırda $2\sin^2\alpha = \left(\sqrt{2}\sin\alpha\right)^2$ olduğuna dikkat et; $\sqrt{2}$ unutulursa açılım yanlış olur.

**Örnek.** $\dfrac{\cos 2x}{\cos x + \sin x}$ ifadesinin $x = \frac{\pi}{3}$ için değeri nedir?

Önce sadeleştir: $\frac{(\cos x - \sin x)(\cos x + \sin x)}{\cos x + \sin x} = \cos x - \sin x$. $x = \frac{\pi}{3}$ için $\frac{1}{2} - \frac{\sqrt{3}}{2} = \frac{1 - \sqrt{3}}{2}$.

Kontrol: $\cos\frac{2\pi}{3} = -\frac{1}{2}$; $\frac{-1/2}{(1 + \sqrt{3})/2} = \frac{-1}{1 + \sqrt{3}} = \frac{1 - \sqrt{3}}{2}$. Tutuyor.

## ÖSYM tuzakları

> **$\sin 2\alpha = 2\sin\alpha$ sanmak:** Açı iki katına çıkınca değer iki katına çıkmaz. $\sin 2\alpha = 2\sin\alpha\cos\alpha$; seçeneklerde hep $2\sin\alpha$ değeri bulunur.

> **$\sin 2\alpha$'da işareti unutmak:** $\alpha$ 2. ya da 4. bölgedeyse $\sin\alpha$ ile $\cos\alpha$ zıt işaretlidir ve $\sin 2\alpha$ negatif çıkar.

> **Yanlış $\cos 2\alpha$ biçimi:** Yalnız $\cos\alpha$ verilmişken $1 - 2\sin^2\alpha$ seçen önce sinüsü bulmak zorunda kalır ve işlem uzar. Verilene göre biçim seç.

> **$(\sin x + \cos x)^2$'yi $1$ sanmak:** $\sin^2 x + \cos^2 x = 1$'dir; toplamın karesinde bir de $2\sin x\cos x = \sin 2x$ terimi vardır.

> **$\sqrt{2}$'yi unutmak:** $1 - 2\sin^2\alpha = \left(1 - \sqrt{2}\sin\alpha\right)\left(1 + \sqrt{2}\sin\alpha\right)$; $(1 - 2\sin\alpha)(1 + 2\sin\alpha)$ değil.

## Kendini dene

### Soru 1
$\cos\alpha = \frac{1}{4}$ olduğuna göre $\cos 2\alpha$ kaçtır?

A) $-\frac{7}{8}$
B) $-\frac{1}{2}$
C) $\frac{1}{8}$
D) $\frac{1}{2}$
E) $\frac{7}{8}$

**Cevap:** A
**Çözüm:** Yalnız kosinüs verildiği için $\cos 2\alpha = 2\cos^2\alpha - 1 = \frac{2}{16} - 1 = -\frac{7}{8}$. E işareti kaybetmektir; C, $-1$'i unutmaktır; B, kareyi unutup $2\cos\alpha - 1$ yazmaktır; D, $\cos 2\alpha = 2\cos\alpha$ sanmaktır.

### Soru 2
$\sin 22{,}5^\circ\cdot\cos 22{,}5^\circ$ çarpımı kaçtır?

A) $\frac{1}{4}$
B) $\frac{\sqrt{2}}{4}$
C) $\frac{1}{2}$
D) $\frac{\sqrt{2}}{2}$
E) $\sqrt{2}$

**Cevap:** B
**Çözüm:** $\sin 22{,}5^\circ\cos 22{,}5^\circ = \frac{1}{2}\sin 45^\circ = \frac{1}{2}\cdot\frac{\sqrt{2}}{2} = \frac{\sqrt{2}}{4}$. D, $\frac{1}{2}$ katsayısını unutup çarpımı $\sin 45^\circ$ sanmaktır; E, $2\sin 45^\circ$'dir.

### Soru 3
$\sin x - \cos x = \frac{1}{2}$ olduğuna göre $\sin 2x$ kaçtır?

A) $-\frac{3}{4}$
B) $-\frac{1}{4}$
C) $\frac{1}{4}$
D) $\frac{1}{2}$
E) $\frac{3}{4}$

**Cevap:** E
**Çözüm:** Kare alınca $1 - \sin 2x = \frac{1}{4}$, yani $\sin 2x = \frac{3}{4}$. A, farkın karesini $1 + \sin 2x$ diye açmaktır; C, yalnızca karenin değeridir.

## Özet kartı

- $\sin 2\alpha = 2\sin\alpha\cos\alpha$; işaret için iki oranın işaretine bak.
- $\cos 2\alpha = \cos^2\alpha - \sin^2\alpha = 1 - 2\sin^2\alpha = 2\cos^2\alpha - 1$.
- Yalnız sinüs verilmişse $1 - 2\sin^2\alpha$, yalnız kosinüs verilmişse $2\cos^2\alpha - 1$.
- $1 + \cos 2x = 2\cos^2 x$, $1 - \cos 2x = 2\sin^2 x$: paydadaki $1$'leri böyle yok et.
- $(\sin\alpha \pm \cos\alpha)^2 = 1 \pm \sin 2\alpha$.
- $\cos 2\alpha = (\cos\alpha - \sin\alpha)(\cos\alpha + \sin\alpha)$; öbür biçimlerde $\sqrt{2}$ çıkar.

## Sonraki adım

Alıştırmaya geç (aşağıdaki düğme). Sonraki ders **Tanjant ve Kotanjant Fonksiyonlarının İki Kat Açı Formülleri**: geçen dersin tanjant toplam formülünde yine $\beta$ yerine $\alpha$ yazacak ve $\tan 2\alpha$ ile $\cot 2\alpha$ formüllerini elde edeceksin.
