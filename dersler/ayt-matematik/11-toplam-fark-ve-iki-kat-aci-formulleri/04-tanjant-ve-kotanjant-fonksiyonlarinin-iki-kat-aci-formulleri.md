---
baslik: Tanjant ve Kotanjant Fonksiyonlarının İki Kat Açı Formülleri
ders: ayt-matematik
sure: 20 dk
kaynak: MEBİ Konu Özeti 38bd0182d3
guncelleme: 2026-12-12
---
# Tanjant ve Kotanjant Fonksiyonlarının İki Kat Açı Formülleri

<div class="giris" dir="rtl" lang="ar">

**الدرس ده عن إيه؟** عن ظل الزاوية المضاعفة: لو عارف tan α أو cot α، تحسب tan 2α و cot 2α من غير ما تعرف الزاوية نفسها.

- هتطلّع قانون ظل ضعف الزاوية (tanjant iki kat açı formülü) وقانون ظل تمام ضعف الزاوية (kotanjant iki kat açı formülü) من قوانين مجموع زاويتين.
- هتشوف ليه tan 2α مش بيساوي ضعف tan α، وإمتى tan 2α بيبقى مش معرّف (tanımsız).
- هتتعلم تمشي بالعكس: من tan 2α توصل لـ tan α، وتختار الإجابة الصح حسب الربع (bölge).

**ليه مهم؟** في AYT بييجي سؤال تحسب فيه قيمة مباشرة، أو تكتشف القانون جوه كسر، أو مثلث قائم فيه منصّف زاوية.

القانونين قصيرين، وكل واحد قبله مثال محلول. يلا بينا.

</div>

**Bu dersin sonunda:** $\tan\alpha$ ya da $\cot\alpha$ verildiğinde $\tan 2\alpha$ ve $\cot 2\alpha$ değerlerini hesaplayabilecek, bir ifadenin içindeki iki kat açı kalıbını tanıyıp sadeleştirebilecek ve $\tan 2\alpha$'dan $\tan\alpha$'ya geri dönebileceksin.

> **AYT'de yeri:** "$\tan\alpha = \frac{1}{3}$ ise $\tan 2\alpha$ kaçtır?" gibi doğrudan sorular, $\frac{2\tan 15^\circ}{1 - \tan^2 15^\circ}$ gibi kalıbı tanıma soruları ve bir dik üçgende açıortay ya da iki katı olan açılar verilip uzunluk istenen geometri sorusu gelir. Toplam–fark ve sinüs–kosinüs iki kat formülleriyle birlikte, trigonometri sorularının en çok kullanılan araçlarıdır.

## Önce hatırla

<details><summary>Geçen dersten: $\alpha$ dar açı ve $\sin\alpha = \frac{8}{17}$ ise $\sin 2\alpha$ ve $\cos 2\alpha$ kaçtır?</summary>
$\cos\alpha = \frac{15}{17}$. $\sin 2\alpha = 2\sin\alpha\cos\alpha = 2 \cdot \frac{8}{17} \cdot \frac{15}{17} = \frac{240}{289}$. $\cos 2\alpha = 1 - 2\sin^2\alpha = 1 - \frac{128}{289} = \frac{161}{289}$. Bu iki sonucu bölersen $\tan 2\alpha = \frac{240}{161}$ bulursun; bugün aynı sonuca doğrudan $\tan\alpha$'dan gideceğiz.
</details>

<details><summary>Geçen dersten: $\cos^2 15^\circ - \sin^2 15^\circ$ kaçtır?</summary>
Bu, $\cos 2\alpha = \cos^2\alpha - \sin^2\alpha$ kalıbıdır ($\alpha = 15^\circ$): $\cos 30^\circ = \frac{\sqrt{3}}{2}$.
</details>

## 1. Tanjantın iki kat açı formülü

**Örnek.** $\tan\alpha = \frac{1}{2}$ olsun. $\tan 2\alpha$ kaçtır?

İlk akla gelen "iki katı, $1$" cevabı yanlıştır. Tanjantın toplam formülünü kullanalım:

$$\tan(\alpha + \beta) = \frac{\tan\alpha + \tan\beta}{1 - \tan\alpha \cdot \tan\beta}$$

$\beta$ yerine $\alpha$ yazınca:

$$\tan 2\alpha = \tan(\alpha + \alpha) = \frac{\tan\alpha + \tan\alpha}{1 - \tan\alpha \cdot \tan\alpha} = \frac{2\tan\alpha}{1 - \tan^2\alpha}$$

Değeri yerine koy:

$$\tan 2\alpha = \frac{2 \cdot \frac{1}{2}}{1 - \frac{1}{4}} = \frac{1}{\frac{3}{4}} = \frac{4}{3}$$

![Birim çember ve x = 1 tanjant ekseni. α açısının mavi ışını ekseni 1/2 yüksekliğinde, 2α açısının yeşil ışını 4/3 yüksekliğinde kesiyor. Arada 1 yüksekliğinde içi boş kırmızı nokta, yanında 2·tan α = 1 yanlış yazıyor.](gorsel/ayt-matematik/11-04-tan-ekseni.svg "Açı iki katına çıkınca tanjant ekseni üzerindeki nokta iki kat yükselmez: 1 değil, 4/3 olur.")

**Kural.** Tanjantın iki kat açı formülü:

$$\tan 2\alpha = \frac{2\tan\alpha}{1 - \tan^2\alpha}$$

Formül, $\tan\alpha$ tanımlı ve $\tan^2\alpha \ne 1$ iken kullanılır. $\tan\alpha = \pm 1$ ise payda sıfır olur: o zaman $2\alpha$, $90^\circ$'nin tek katıdır ve $\tan 2\alpha$ **tanımsızdır** (örneğin $\alpha = 45^\circ$ için $\tan 90^\circ$).

Paydada iki kare farkı vardır; bu yüzden formül şöyle de yazılır:

$$\tan 2\alpha = \frac{2\tan\alpha}{(1 - \tan\alpha)(1 + \tan\alpha)}$$

## 2. $\tan\alpha$'dan $\sin 2\alpha$ ve $\cos 2\alpha$

**Örnek.** $\alpha$ dar açı ve $\tan\alpha = \frac{1}{2}$ iken $\sin 2\alpha$ ve $\cos 2\alpha$ kaçtır?

$\tan 2\alpha = \frac{4}{3}$ bulduk. $2\alpha$ dar açı (çünkü $\tan\alpha < 1$, yani $\alpha < 45^\circ$) olduğundan karşı dik kenarı $4$, komşu dik kenarı $3$ olan dik üçgen çizilir; hipotenüs $5$ olur. Buradan $\sin 2\alpha = \frac{4}{5}$ ve $\cos 2\alpha = \frac{3}{5}$.

Genel olarak $\tan\alpha = t$ ise $\tan 2\alpha = \frac{2t}{1 - t^2}$. Kenarları $2t$ ve $1 - t^2$ olan dik üçgenin hipotenüsü $\sqrt{4t^2 + (1 - t^2)^2} = \sqrt{(1 + t^2)^2} = 1 + t^2$'dir.

![Dik üçgen: yatay dik kenar 1 − t², dikey dik kenar 2t, hipotenüs 1 + t², sol alt köşedeki açı 2α. Altta: t = 1/2 için kenarlar 3/4, 1, 5/4, oran 3 : 4 : 5.](gorsel/ayt-matematik/11-04-ucgen.svg "Hipotenüs her zaman 1 + t² çıkar. t = 1/2 iken üçgen 3, 4, 5 üçgeniyle benzerdir.")

**Kural.** $\tan\alpha = t$ ise

$$\sin 2\alpha = \frac{2t}{1 + t^2}, \qquad \cos 2\alpha = \frac{1 - t^2}{1 + t^2}$$

Bu iki eşitlik $t$'nin her değeri için doğrudur (üçgen yalnızca akılda tutmaya yarar). Kontrol: $t = \frac{1}{2}$ için $\sin 2\alpha = \frac{1}{5/4} = \frac{4}{5}$, $\cos 2\alpha = \frac{3/4}{5/4} = \frac{3}{5}$. $t > 1$ ise $\cos 2\alpha$ negatif çıkar; işareti formül kendisi verir.

## 3. Kotanjantın iki kat açı formülü

**Örnek.** $\cot\alpha = 3$ ise $\cot 2\alpha$ kaçtır?

Kotanjantın toplam formülünde $\beta$ yerine $\alpha$ yaz:

$$\cot(\alpha + \beta) = \frac{\cot\alpha \cdot \cot\beta - 1}{\cot\alpha + \cot\beta} \;\Rightarrow\; \cot 2\alpha = \frac{\cot\alpha \cdot \cot\alpha - 1}{\cot\alpha + \cot\alpha} = \frac{\cot^2\alpha - 1}{2\cot\alpha}$$

$$\cot 2\alpha = \frac{9 - 1}{2 \cdot 3} = \frac{8}{6} = \frac{4}{3}$$

Kontrol: $\tan\alpha = \frac{1}{3}$, $\tan 2\alpha = \frac{2/3}{1 - 1/9} = \frac{2/3}{8/9} = \frac{3}{4}$ ve gerçekten $\cot 2\alpha = \frac{1}{\tan 2\alpha} = \frac{4}{3}$.

**Kural.** Kotanjantın iki kat açı formülü:

$$\cot 2\alpha = \frac{\cot^2\alpha - 1}{2\cot\alpha} = \frac{(\cot\alpha - 1)(\cot\alpha + 1)}{2\cot\alpha}$$

Formül, $\cot\alpha$ tanımlı ve sıfırdan farklıyken kullanılır. İki formül birbirinin tersidir: $\tan 2\alpha \cdot \cot 2\alpha = 1$. Kotanjant formülünde kesir "ters dönmüş" gibi görünse de **pay** $\cot^2\alpha - 1$'dir; tanjanttaki gibi $1 - \ldots$ değil.

![Akış şeması: tan toplam formülü ve cot toplam formülü, β yerine α yaz kutusuna gidiyor. Buradan tan 2α = 2tanα / (1 − tan²α) ve cot 2α = (cot²α − 1) / 2cotα kutuları çıkıyor; ikisi de kontrol: tan 2α · cot 2α = 1 kutusunda birleşiyor.](gorsel/ayt-matematik/11-04-yollar.svg "İki formül aynı yoldan gelir: toplam formülünde β yerine α yazılır. Sonucu birbirinin tersi olup olmadığına bakarak kontrol et.")

## 4. Formülleri sinüs ve kosinüsle doğrulama

Formüller, $\tan\alpha = \frac{\sin\alpha}{\cos\alpha}$ yazılarak da elde edilir. Pay ve paydayı $\cos^2\alpha$ ile çarp:

$$\frac{2\tan\alpha}{1 - \tan^2\alpha} = \frac{2 \cdot \frac{\sin\alpha}{\cos\alpha}}{1 - \frac{\sin^2\alpha}{\cos^2\alpha}} = \frac{2\sin\alpha\cos\alpha}{\cos^2\alpha - \sin^2\alpha} = \frac{\sin 2\alpha}{\cos 2\alpha} = \tan 2\alpha$$

Aynı işlem kotanjantta pay ve paydayı $\sin^2\alpha$ ile çarparak yapılır:

$$\frac{\cot^2\alpha - 1}{2\cot\alpha} = \frac{\cos^2\alpha - \sin^2\alpha}{2\sin\alpha\cos\alpha} = \frac{\cos 2\alpha}{\sin 2\alpha} = \cot 2\alpha$$

Bu doğrulama önemlidir: tanjant formülü, geçen dersteki $\sin 2\alpha$ ve $\cos 2\alpha$ formüllerinin oranından başka bir şey değildir.

## 5. Kalıbı tanı, geriye çöz

**Örnek 1 (kalıbı tanı).** $\dfrac{2\tan 22{,}5^\circ}{1 - \tan^2 22{,}5^\circ}$ kaçtır?

$\tan 22{,}5^\circ$'yi bilmene gerek yok. İfade $\alpha = 22{,}5^\circ$ için $\tan 2\alpha$ kalıbıdır: sonuç $\tan 45^\circ = 1$.

**Örnek 2 (geriye çöz).** $2\alpha$ dar açı ve $\tan 2\alpha = \frac{3}{4}$ ise $\tan\alpha$ kaçtır?

$\tan\alpha = t$ de: $\frac{2t}{1 - t^2} = \frac{3}{4}$. İçler dışlar çarpımı: $8t = 3 - 3t^2$, yani $3t^2 + 8t - 3 = 0$, $(3t - 1)(t + 3) = 0$. Kökler $t = \frac{1}{3}$ ve $t = -3$. $\alpha$ dar açı olduğundan ($0 < \alpha < 45^\circ$) $\tan\alpha > 0$: $\tan\alpha = \frac{1}{3}$.

**Kural.** $\tan 2\alpha$ verilip $\tan\alpha$ istenirse ikinci dereceden denklem çıkar ve **iki kök** bulunur. Hangisinin alınacağına $\alpha$'nın bölgesine bakarak karar verilir. Aynı yolla yarım açının tanjantı da bulunur: $\tan 30^\circ = \frac{\sqrt{3}}{3}$ ise $\tan 15^\circ = 2 - \sqrt{3}$ (pozitif kök).

## ÖSYM tuzakları

> **Tanjantı ikiyle çarpmak:** $\tan\alpha = \frac{1}{2}$ ise $\tan 2\alpha = 1$ değil, $\frac{4}{3}$'tür. Açı iki katına çıkınca tanjant iki katına çıkmaz.

> **Paydadaki sırayı karıştırmak:** Payda $1 - \tan^2\alpha$'dır, $\tan^2\alpha - 1$ değil. Ters yazan, doğru cevabın negatifini bulur ($\frac{4}{3}$ yerine $-\frac{4}{3}$).

> **İki formülü karıştırmak:** $\frac{2\cot\alpha}{\cot^2\alpha - 1}$ ifadesi $\cot 2\alpha$ değil, $\tan 2\alpha$'dır. $\cot 2\alpha$'nın payında $\cot^2\alpha - 1$ bulunur.

> **Tanımsız durumu görmemek:** $\tan\alpha = 1$ ya da $-1$ ise $\tan 2\alpha$ tanımsızdır; formülde payda sıfır olur.

> **Geriye çözerken iki kökü de yazmak:** $\tan 2\alpha$'dan $\tan\alpha$'ya giderken bulunan iki kökten yalnızca biri soruda verilen bölgeye uyar.

## Kendini dene

### Soru 1
$\tan\alpha = 3$ olduğuna göre $\tan 2\alpha$ kaçtır?

A) $-\frac{4}{3}$
B) $-\frac{3}{4}$
C) $\frac{3}{4}$
D) $\frac{4}{3}$
E) $6$

**Cevap:** B
**Çözüm:** $\tan 2\alpha = \frac{2 \cdot 3}{1 - 9} = \frac{6}{-8} = -\frac{3}{4}$. Paydayı $9 - 1$ yazan $\frac{3}{4}$, tanjantı ikiyle çarpan $6$ bulur. $-\frac{4}{3}$, $\cot 2\alpha$'dır.

### Soru 2
$\dfrac{\cot^2 15^\circ - 1}{\cot 15^\circ}$ ifadesinin değeri kaçtır?

A) $\frac{\sqrt{3}}{3}$
B) $\frac{\sqrt{3}}{2}$
C) $\sqrt{3}$
D) $2\sqrt{3}$
E) $4\sqrt{3}$

**Cevap:** D
**Çözüm:** $\cot 2\alpha = \frac{\cot^2\alpha - 1}{2\cot\alpha}$ olduğundan verilen ifade $2\cot 2\alpha$'dır. $\alpha = 15^\circ$ için $2\cot 30^\circ = 2\sqrt{3}$. Paydadaki $2$'nin eksik olduğunu görmeyen $\sqrt{3}$ bulur.

### Soru 3
$\frac{\pi}{4} < \alpha < \frac{\pi}{2}$ ve $\tan 2\alpha = -\frac{4}{3}$ olduğuna göre $\tan\alpha$ kaçtır?

A) $-2$
B) $-\frac{1}{2}$
C) $\frac{1}{2}$
D) $\frac{3}{2}$
E) $2$

**Cevap:** E
**Çözüm:** $\frac{2t}{1 - t^2} = -\frac{4}{3}$ ise $6t = -4 + 4t^2$, yani $2t^2 - 3t - 2 = 0$, $(2t + 1)(t - 2) = 0$. Kökler $2$ ve $-\frac{1}{2}$. $\alpha$, $45^\circ$ ile $90^\circ$ arasında olduğundan $\tan\alpha > 1$: cevap $2$.

## Özet kartı

- $\tan 2\alpha = \frac{2\tan\alpha}{1 - \tan^2\alpha}$; $\tan\alpha = \pm 1$ ise $\tan 2\alpha$ tanımsız.
- $\cot 2\alpha = \frac{\cot^2\alpha - 1}{2\cot\alpha}$; iki formül birbirinin tersidir.
- İkisi de toplam formülünde $\beta$ yerine $\alpha$ yazılarak çıkar.
- $\tan\alpha = t$ ise $\sin 2\alpha = \frac{2t}{1 + t^2}$, $\cos 2\alpha = \frac{1 - t^2}{1 + t^2}$.
- Kalıbı tanı: $\frac{2\tan x}{1 - \tan^2 x}$ gördüğünde $\tan 2x$ yaz.
- Geriye çözerken iki kök çıkar; bölgeye uyanı seç.

## Sonraki adım

Alıştırmaya geç (aşağıdaki düğme). Sonraki ders **$\sin x = a$, $\cos x = a$, $\tan x = a$ ve $\cot x = a$ Denklemlerinin Çözüm Kümesi**: bugüne kadar açıdan değere gittin; şimdi değerden açıya, yani trigonometrik denklemlere geçeceksin.
