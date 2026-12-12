---
baslik: Gerçek Hayat Durumları ile İlgili Üstel ve Logaritmik Fonksiyon Problemleri
ders: ayt-matematik
sure: 25 dk
kaynak: MEBİ Konu Özeti 4aec44368d
guncelleme: 2026-12-12
---
# Gerçek Hayat Durumları ile İlgili Üstel ve Logaritmik Fonksiyon Problemleri

<div class="giris" dir="rtl" lang="ar">

**الدرس ده عن إيه؟** عن استخدام الدالة الأسية (üstel fonksiyon) واللوغاريتم (logaritma) في حاجات من الحياة: مستوى الصوت (ses düzeyi)، وقوة الزلزال، وعمر الحفرية (fosil)، والبكتيريا اللي بتتضاعف، والفايدة المركّبة (bileşik faiz).

- هتعرف تحسب مستوى الصوت بالديسيبل (desibel)، وإن كل ما شدة الصوت تزيد ١٠ مرات المستوى بيزيد ١٠ ديسيبل بس.
- هتستخدم مقياس ريختر (Richter ölçeği) وتفهم إن الزلزال اللي درجته أعلى بـ ١ سعته (genlik) أكبر ١٠ مرات.
- هتحسب عمر حفرية من الكربون ١٤ (karbon 14) اللي بيقل للنص كل ٥٧٣٠ سنة، وده اسمه عمر النصف (yarılanma süresi).

**ليه مهم؟** أسئلة AYT الجديدة بتديك قانون جاهز وموقف من الحياة، والمطلوب تعوّض صح وتستخدم خواص اللوغاريتم.

القانون بييجي جاهز في السؤال، وشغلك تطبّق اللي اتعلمته. يلا نبدأ.

</div>

**Bu dersin sonunda:** soruda verilen üstel ya da logaritmik bir modele değerleri doğru yerleştirip ses düzeyi, deprem büyüklüğü, fosil yaşı, bakteri sayısı ve bileşik faiz gibi büyüklükleri hesaplayabileceksin.

> **AYT'de yeri:** Soru, formülü kendisi verir: "Ses düzeyi $L = 10 \cdot \log\frac{I}{I_0}$ formülüyle hesaplanmaktadır. Buna göre…". Senden beklenen formülü ezberlemek değil, değerleri yerleştirmek, logaritma özelliklerini kullanmak ve iki durumu oranlamaktır. Çoğu soruda $\log 2 \approx 0{,}30$, $\log 3 \approx 0{,}48$ gibi yaklaşık değerler verilir.

## Önce hatırla

<details><summary>Üstel eşitsizliklerden: $\left(\frac{1}{2}\right)^{x} \le \frac{1}{16}$ eşitsizliğinin çözüm kümesi nedir?</summary>
$\frac{1}{16} = \left(\frac{1}{2}\right)^4$. Taban $\frac{1}{2}$, $0$ ile $1$ arasında olduğu için yön değişir: $x \ge 4$. Bu derste "miktar ne zaman şu değerin altına iner?" sorusu tam olarak bu eşitsizliktir.
</details>

<details><summary>Logaritma özelliklerinden: $\log 2 \approx 0{,}30$ ise $\log 200$ ve $\log 0{,}5$ yaklaşık kaçtır?</summary>
$\log$ yazıp taban yazılmadıysa taban $10$'dur. $\log 200 = \log 2 + \log 100 \approx 0{,}30 + 2 = 2{,}30$. $\log 0{,}5 = \log 1 - \log 2 \approx -0{,}30$. Çarpım toplama, bölüm çıkarmaya dönüşür; bu dersteki hesapların hepsi buna dayanır.
</details>

## Logaritma neden "ölçek" olur?

Doğada bazı büyüklükler çok geniş bir aralıkta değişir. Kulağın duyabildiği en zayıf ses ile kulağa zarar vermeyen en güçlü ses arasındaki şiddet farkı $10^{12}$ kattır, yani bir trilyon kat. Bu sayıları doğrudan kullanmak zordur. Logaritma, "kaç kat?" sorusunu "kaç adım?" sorusuna çevirir: $10^{12}$ kat, $\log 10^{12} = 12$ adımdır.

Bu derste iki tür model göreceksin:

| Model | Biçim | Örnek |
|---|---|---|
| Logaritmik ölçek | $L = k \cdot \log(\text{oran})$ | ses düzeyi, deprem büyüklüğü |
| Üstel değişim | $N(t) = N_0 \cdot a^{t/T}$ | karbon 14, bakteri, bileşik faiz |

## Ses düzeyi (desibel)

Bir ses kaynağının **ses şiddeti** $I$ (W/m²) ile ölçülür. Kulağın duyabildiği en düşük şiddet $I_0 = 10^{-12}$ W/m², zarar görmeden duyabileceği en yüksek şiddet $1$ W/m²'dir. Bu yüzden karıncanın ayak sesi gibi çok zayıf sesler duyulmaz.

**Ses düzeyi** $L$, desibel (dB) cinsinden şöyle hesaplanır:

$$L = 10 \cdot \log\left(\frac{I}{I_0}\right), \qquad I_0 = 10^{-12} \text{ W/m}^2$$

**Örnek 1.** Şiddeti $I = 10^{-5}$ W/m² olan bir sesin düzeyi:

$$L = 10 \cdot \log\frac{10^{-5}}{10^{-12}} = 10 \cdot \log 10^{7} = 10 \cdot 7 = 70 \text{ dB}$$

**Örnek 2 (tersten).** Düzeyi $90$ dB olan sesin şiddeti: $90 = 10 \cdot \log\frac{I}{10^{-12}}$ ise $\log\frac{I}{10^{-12}} = 9$, yani $\frac{I}{10^{-12}} = 10^9$ ve $I = 10^{-3}$ W/m².

İşitme eşiğinde $L = 10 \log 1 = 0$ dB, zarar sınırında $L = 10 \log 10^{12} = 120$ dB olur.

![Yatay bir ölçek. Üst sırada ses şiddeti: 10 üzeri −12, 10 üzeri −9, 10 üzeri −6, 10 üzeri −3 ve 1 W/m². Alt sırada karşılık gelen ses düzeyi: 0, 30, 60, 90, 120 dB. Sol uç işitme eşiği, sağ uç zarar sınırı. Üstte her adımın üzerinde ×1000 yazan oklar var.](gorsel/ayt-matematik/15-03-desibel.svg "Şiddet her 1000 katına çıktığında düzey yalnızca 30 dB artar. Çarpma, desibelde toplamaya dönüşür.")

**Örnek 3 (iki sesi karşılaştırmak).** İki sesin düzey farkı, şiddet oranının logaritmasıdır:

$$L_2 - L_1 = 10 \log\frac{I_2}{I_0} - 10 \log\frac{I_1}{I_0} = 10 \cdot \log\frac{I_2}{I_1}$$

Şiddet $10$ katına çıkarsa düzey $10$ dB, $100$ katına çıkarsa $20$ dB artar. Şiddet $2$ katına çıkarsa artış $10 \log 2 \approx 3$ dB'dir.

> **Tuzak:** Ses şiddeti iki katına çıkınca düzeyin de iki katına (ör. $40$ dB'den $80$ dB'ye) çıktığını sanmak. $80$ dB, $40$ dB'lik sesin $10^4 = 10\,000$ katı şiddetindedir.

## Deprem büyüklüğü (Richter ölçeği)

**Genlik**, bir dalganın denge konumundan en çok ne kadar yükselip alçaldığıdır. Depremin enerjisi arttıkça dalgaların genliği de artar. Bir depremin büyüklüğü, merkez üssünden $100$ km uzaklıktaki bir sismografın kaydettiği **en büyük genliğe** göre hesaplanır.

![Bir müzede duran üç sismograf. Ortadaki aletin beyaz silindirik kâğıdı üzerinde dikey bir mavi şerit hâlinde yer sarsıntısı kaydı var.](gorsel/ayt-matematik/15-03-sismograf.jpg "Sismograf yer sarsıntısını kâğıda çizer. Çizginin ne kadar geniş salındığı, yani genlik, depremin büyüklüğünü hesaplamakta kullanılır. Görsel: Ken Lund, CC BY-SA 2.0.")

$d$ mikron cinsinden ölçülen en büyük genlik, $R$ depremin Richter ölçeğine göre büyüklüğü olmak üzere:

$$R = \log d \qquad\Longleftrightarrow\qquad d = 10^{R}$$

**Örnek 4.** En büyük genliği $10^{4}$ mikron olan depremin büyüklüğü $R = \log 10^4 = 4$'tür.

**Örnek 5.** Büyüklüğü $6$ olan bir depremin genliği, büyüklüğü $4$ olan depremin kaç katıdır?

$$\frac{d_1}{d_2} = \frac{10^6}{10^4} = 10^{2} = 100$$

Büyüklükteki her $1$ birimlik artış, genliğin $10$ katına çıkması demektir.

**Örnek 6 (yaklaşık değerle).** Genlik $2 \cdot 10^5$ mikron ve $\log 2 \approx 0{,}30$ ise $R = \log 2 + \log 10^5 \approx 0{,}30 + 5 = 5{,}3$.

> **Tuzak:** $6$ büyüklüğündeki depremi $3$ büyüklüğündekinin "iki katı" sanmak. Fark $3$ birim olduğu için genlik oranı $10^3 = 1000$'dir.

## Karbon 14 ile yaş bulma

Canlı yaşarken kemiklerinde **karbon 14** atomları bulunur. Canlı öldükten sonra bu atomlar düzenli olarak bozunur ve **karbon 12**'ye dönüşür. Bozunmayan karbon 14 atomlarının sayısı her $5730$ yılda **yarıya** iner; bu süreye **yarılanma süresi** denir. Fosildeki atom miktarları ölçülerek canlının yaklaşık kaç yıl önce öldüğü bulunur.

$x$ yıl sonra kalan karbon 14 miktarının başlangıçtaki miktara oranı $y$ olsun:

$$y = \left(\frac{1}{2}\right)^{\frac{x}{5730}}$$

![Azalan bir üstel eğri. y ekseninde 1'den başlıyor; x = 5730'da 1/2'ye, x = 11 460'ta 1/4'e, x = 17 190'da 1/8'e iniyor. Bu noktalar kesikli çizgilerle eksenlere bağlı. Yatay eksen yıl, dikey eksen kalan oran.](gorsel/ayt-matematik/15-03-karbon.svg "Eşit sürelerde eşit oranda azalır: her 5730 yılda kalan miktar yarıya iner. Eğri hiçbir zaman sıfıra değmez.")

**Yaşı bulmak.** Her iki yanın logaritmasını al:

$$\log y = \frac{x}{5730} \cdot \log\frac{1}{2} = -\frac{x}{5730} \cdot \log 2 \quad\Longrightarrow\quad x = -5730 \cdot \frac{\log y}{\log 2}$$

$y < 1$ olduğu için $\log y$ negatiftir; başlardaki eksi işareti sonucu pozitif yapar.

**Örnek 7.** Fosilde karbon 14'ün $\frac{1}{8}$'i kalmışsa $\frac{1}{8} = \left(\frac{1}{2}\right)^3$, yani üç yarılanma geçmiştir: $x = 3 \cdot 5730 = 17\,190$ yıl. Formülle: $x = -5730 \cdot \frac{-3\log 2}{\log 2} = 17\,190$.

**Örnek 8.** Karbon 14'ün onda biri kalmışsa ($y = 0{,}1$) ve $\log 2 \approx 0{,}30$ ise

$$x = -5730 \cdot \frac{\log 0{,}1}{\log 2} \approx -5730 \cdot \frac{-1}{0{,}30} = 19\,100 \text{ yıl}$$

## Katlanarak artış: bakteri ve bileşik faiz

Yarılanmanın tersi de olur: bir miktar her $T$ sürede **iki katına** çıkıyorsa

$$N(t) = N_0 \cdot 2^{\frac{t}{T}}$$

**Örnek 9.** $300$ bakteriyle başlayan bir kültürde bakteri sayısı her $20$ dakikada iki katına çıkıyor.

- $2$ saat ($120$ dakika) sonra: $\frac{120}{20} = 6$ katlanma, $300 \cdot 2^6 = 19\,200$ bakteri.
- Sayı ne zaman başlangıcın $3$ katı olur? $2^{\frac{t}{20}} = 3$ ise $\frac{t}{20} = \frac{\log 3}{\log 2} \approx \frac{0{,}48}{0{,}30} = 1{,}6$, yani $t \approx 32$ dakika.

**Bileşik faiz.** $P$ TL, yıllık $r$ oranıyla bileşik faize yatırılırsa her yıl faiz ana paraya eklenir ve bir sonraki yıl faiz bu toplam üzerinden hesaplanır. $n$ yıl sonra:

$$A = P \cdot (1 + r)^n$$

**Örnek 10.** $10\,000$ TL yıllık $\%20$ bileşik faizle yatırılıyor.

- $2$ yıl sonra: $10\,000 \cdot 1{,}2^2 = 14\,400$ TL. (Basit faizde $14\,000$ TL olurdu; fark, ilk yılın faizinin de faiz kazanmasıdır.)
- Para en az kaç yılda iki katına çıkar? $1{,}2^n \ge 2$, taban $1{,}2 > 1$ olduğundan logaritma alınca yön değişmez: $n \ge \frac{\log 2}{\log 1{,}2}$. $\log 1{,}2 = \log\frac{12}{10} = 2\log 2 + \log 3 - 1 \approx 0{,}08$, yani $n \ge \frac{0{,}30}{0{,}08} = 3{,}75$. Yıl tam sayı olduğundan en az $4$ yıl. Kontrol: $1{,}2^3 = 1{,}728 < 2$, $1{,}2^4 \approx 2{,}07 \ge 2$.

**Kural.** Gerçek hayat sorusunda şu sırayı izle:

1. Formülde her harfin neyi gösterdiğini ve birimini yaz.
2. Bilinenleri yerleştir; bilinmeyen üsteyse logaritma al, logaritmanın içindeyse üslü biçime çevir.
3. İki durum karşılaştırılıyorsa formülleri birbirinden çıkar ya da birbirine böl: ortak sabitler ($I_0$, $N_0$) sadeleşir.
4. "En az kaç yıl/saat" sorusunda sonucu yukarı yuvarla ve bir alttaki tam sayıyla kontrol et.

## ÖSYM tuzakları

> **Logaritmik ölçeği doğrusal sanmak:** $L$ ya da $R$ değerindeki **fark**, şiddette ya da genlikte **oran** demektir. $R$ $2$ artarsa genlik $2$ kat değil $100$ kat artar.

> **$I_0$'ı unutmak:** $L = 10 \log I$ yazan, $I = 10^{-5}$ için $-50$ bulur. Logaritmanın içinde şiddet değil, şiddetin $I_0$'a oranı vardır.

> **Yarılanma sayısını yanlış saymak:** Miktar $\frac{1}{64}$'e inmişse $64$ değil $6$ yarılanma geçmiştir ($2^6 = 64$).

> **Bileşik faizi basit faiz gibi hesaplamak:** $\%10$ faizle $2$ yıl sonra para $1{,}2$ katına değil $1{,}1^2 = 1{,}21$ katına çıkar.

> **"En az" sorusunda aşağı yuvarlamak:** $n \ge 3{,}75$ ise cevap $3$ değil $4$'tür; $3$ yılda hedefe ulaşılmaz.

## Kendini dene

### Soru 1
Bir ortamdaki sesin düzeyi $50$ dB'dir. Ses düzeyi $L = 10 \cdot \log\frac{I}{I_0}$ ve $I_0 = 10^{-12}$ W/m² olduğuna göre bu sesin şiddeti kaç W/m²'dir?

A) $10^{-7}$
B) $10^{-6}$
C) $10^{-5}$
D) $10^{-4}$
E) $10^{-3}$

**Cevap:** A
**Çözüm:** $\log\frac{I}{10^{-12}} = 5$, yani $I = 10^{5} \cdot 10^{-12} = 10^{-7}$ W/m². Öbür seçenekler sırasıyla $60$, $70$, $80$ ve $90$ dB'lik seslerin şiddetleridir: düzey $10$ dB arttıkça şiddet $10$ katına çıkar.

### Soru 2
Richter ölçeğine göre büyüklüğü $7{,}5$ olan bir depremde ölçülen en büyük genlik, büyüklüğü $3{,}5$ olan bir depreminkinin kaç katıdır? ($R = \log d$)

A) $4$
B) $40$
C) $1000$
D) $10\,000$
E) $100\,000$

**Cevap:** D
**Çözüm:** $\frac{d_1}{d_2} = \frac{10^{7{,}5}}{10^{3{,}5}} = 10^{4} = 10\,000$. $4$, büyüklük farkını oran sanan; $40$, farkı $10$ ile çarpan birinin cevabıdır. $1000$ ve $100\,000$, üssü bir eksik ya da bir fazla yazanın cevabıdır.

### Soru 3
Bir fosilde, canlının öldüğü andaki karbon 14 miktarının $\frac{1}{16}$'sı kalmıştır. Karbon 14'ün yarılanma süresi $5730$ yıl olduğuna göre canlı yaklaşık kaç yıl önce ölmüştür?

A) $11\,460$
B) $17\,190$
C) $22\,920$
D) $28\,650$
E) $91\,680$

**Cevap:** C
**Çözüm:** $\frac{1}{16} = \left(\frac{1}{2}\right)^4$: dört yarılanma, $4 \cdot 5730 = 22\,920$ yıl. $91\,680 = 16 \cdot 5730$, yarılanma sayısı yerine paydayı kullananın; $17\,190$, bir yarılanmayı eksik sayanın cevabıdır.

## Özet kartı

- Ses düzeyi: $L = 10 \log\frac{I}{I_0}$, $I_0 = 10^{-12}$ W/m²; $0$ dB işitme eşiği, $120$ dB zarar sınırı. Şiddet $10$ katına çıkınca düzey $10$ dB artar.
- Deprem: $R = \log d$, $d = 10^R$ (mikron). Büyüklük $1$ artınca genlik $10$ katına çıkar.
- Karbon 14: $y = \left(\frac{1}{2}\right)^{x/5730}$, yaş $x = -5730 \cdot \frac{\log y}{\log 2}$.
- Katlanma: $N(t) = N_0 \cdot 2^{t/T}$; bileşik faiz: $A = P(1 + r)^n$.
- İki durumu karşılaştırırken formülleri çıkar ya da böl; sabitler sadeleşir.
- "En az kaç" sorusunda sonucu yukarı yuvarla ve kontrol et.

## Sonraki adım

Alıştırmaya geç (aşağıdaki düğme). Sonraki ders **Dizi Kavramı ve Dizinin Terimleri**: bakterinin her $20$ dakikadaki sayısını alt alta yazdığında ($300, 600, 1200, \dots$) bir dizi elde edersin. Yeni ünitede bu tür sayı sıralarını inceleyeceksin.
