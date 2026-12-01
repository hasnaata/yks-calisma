---
baslik: Kimyasal Tepkimelerde Hesaplamalar
ders: tyt-kimya
sure: 25 dk
kaynak: MEBİ Konu Özeti d7220bd898
guncelleme: 2026-12-01
---
# Kimyasal Tepkimelerde Hesaplamalar

<div class="giris" dir="rtl" lang="ar">

**الدرس ده عن إيه؟** عن إزاي تستخدم المعادلة الموزونة زي وصفة أكل: المعاملات (katsayılar) بتقولك هتحط كام مول من كل مادة، وتحسب منها هيطلع كام جرام أو كام لتر.

- هتتعلم طريقة ثابتة من أربع خطوات تحسب بيها كمية الناتج أو المادة المتفاعلة من المول.
- هتعرف يعني إيه المادة المحددة للتفاعل (sınırlayıcı bileşen) وإزاي تعرف المادة اللي هتفضل زيادة (artan madde).
- هتحسب نسبة المردود المئوية (yüzde verim)، وتعرف تحسب في المخاليط (karışımlar) وتلاقي صيغة مركب من نواتج احتراقه.

**ليه مهم؟** ده أكتر نوع حسابات بيتكرر في كيميا TYT، وغالبًا بييجي مع رسم بياني أو جدول أو صورة جزيئات.

الدرس ٢٥ دقيقة، ولو مسكت الخطوات الأربعة هتحل أي سؤال فيه بنفس الطريقة.

</div>

**Bu dersin sonunda:** Denkleşmiş bir tepkimede bir maddenin miktarından ötekilerin kütlesini, mol sayısını ya da gaz hacmini bulabilecek; artan madde, yüzde verim, karışım ve formül bulma sorularını aynı dört adımla çözebileceksin.

> **TYT'de yeri:** Genellikle 1 soru gelir; mol kavramıyla birleşir. Kalıplar: "en çok kaç gram ürün oluşur, hangi maddeden kaç gram artar", mol–zaman grafiği ya da tanecik resmi üzerine "I, II, III" yargıları, deney sonuçları tablosu, yüzde verim ve "karışımdaki maddenin kütlece yüzdesi kaçtır".

## Önce hatırla

<details><summary>Geçen dersten: $\text{CH}_4 + \text{O}_2 \rightarrow \text{CO}_2 + \text{H}_2\text{O}$ denklemini en küçük tam sayılarla denkleştir.</summary>
C dengeli (1 C). Solda 4 H var, sağa 2 H₂O yaz. Sağdaki O: $2 + 2 = 4$ atom, yani sola 2 O₂: $\text{CH}_4 + 2\text{O}_2 \rightarrow \text{CO}_2 + 2\text{H}_2\text{O}$. Bugün bu 1, 2, 1, 2 sayılarının <b>mol oranı</b> olduğunu ve hesapların hepsini bu orandan yaptığımızı göreceksin.
</details>

<details><summary>Geçen dersten: $\text{N}_2 + 3\text{H}_2 \rightarrow 2\text{NH}_3$ tepkimesinde toplam kütle ve toplam mol sayısı korunur mu?</summary>
Kütle <b>daima korunur</b> (atomların türü ve sayısı değişmez). Mol (molekül) sayısı ise <b>korunmayabilir</b>: burada $1 + 3 = 4$ mol giren, 2 mol ürün oluşur. Bu yüzden hesapta "girenlerin mol toplamı = ürünlerin mol toplamı" diye bir kural kullanılmaz; kütleler toplanır, moller toplanmaz.
</details>

## 1. Denklem bir tariftir: katsayılar mol oranıdır

Krep tarifinde "2 yumurta, 1 bardak süt → 8 krep" yazıyorsa 4 yumurtayla 2 bardak süt kullanıp 16 krep yaparsın. Tarifteki sayılar bir **oran** verir; miktar kaç katına çıkarsa hepsi o kadar katına çıkar. Denkleşmiş bir kimyasal denklem de böyledir.

![Solda bir N2 molekülü, artı, üç H2 molekülü, ok, iki NH3 molekülü. Altında dört satır: molekül 1, 3, 2 tane; mol 1, 3, 2; kütle 28 gram, 6 gram, 34 gram; normal koşulda hacim 22,4, 67,2 ve 44,8 litre. En altta kütle 28 artı 6 eşittir 34 gram korunur, mol 4'ten 2'ye iner korunmaz yazıyor.](gorsel/tyt-kimya/06-04-katsayi-tanecik.svg "Katsayılar molekül ve mol oranıdır; gazlarda aynı koşulda hacim oranıdır. Kütle oranı değildir: kütleyi mol kütlesiyle çarparak bulursun.")

$\text{N}_2 + 3\text{H}_2 \rightarrow 2\text{NH}_3$ denklemi şunu söyler: **1 mol** $\text{N}_2$, **3 mol** $\text{H}_2$ ile tepkimeye girer ve **2 mol** $\text{NH}_3$ oluşur. Katsayılar:

| Katsayılar neyi verir? | Bu tepkimede | Not |
|---|---|---|
| Molekül (tanecik) oranı | 1 : 3 : 2 | Her zaman |
| Mol oranı | 1 : 3 : 2 | Her zaman; hesabın temeli |
| Gaz hacim oranı | 1 : 3 : 2 | Yalnızca gazlar, aynı koşulda |
| Kütle oranı | **değil** (28 : 6 : 34) | Kütle = mol $\cdot$ $M_A$ |

Bu yüzden kimyasal hesabın ilk şartı denklemin **doğru yazılıp denkleştirilmesidir**. Sonrası orantıdır.

## 2. Sabit yöntem: dört adım

**Çözümlü örnek 1.** Kireç taşı ($\text{CaCO}_3$) ısıtılınca sönmemiş kireç ($\text{CaO}$) ve karbon dioksit oluşur. 50 g $\text{CaCO}_3$ tamamen ayrışırsa normal koşullarda (NK) kaç litre $\text{CO}_2$ çıkar? (C: 12, O: 16, Ca: 40)

1. **Denkleşmiş denklemi yaz:** $\text{CaCO}_3 \rightarrow \text{CaO} + \text{CO}_2$ (1 : 1 : 1).
2. **Verileni mole çevir:** $M_A = 40 + 12 + 3 \cdot 16 = 100$ g/mol; $n = \dfrac{50}{100} = 0{,}5$ mol $\text{CaCO}_3$.
3. **Katsayı oranıyla istenenin molünü bul:** 1 mol $\text{CaCO}_3$'ten 1 mol $\text{CO}_2$ çıkar, 0,5 molden 0,5 mol $\text{CO}_2$.
4. **İstenen birime çevir:** $V = 0{,}5 \cdot 22{,}4 = 11{,}2$ L. (Kütle sorulsaydı: $0{,}5 \cdot 44 = 22$ g.)

![Yukarıdan aşağı dört kutu. Verilen maddenin miktarı: kütle, gaz hacmi ya da tanecik. Ok üzerinde mol kütlesine, 22,4'e ya da Avogadro sayısına böl, mole çevir. Verilen maddenin molü. Ok üzerinde katsayı oranıyla çarp, denkleşmiş denklem. İstenen maddenin molü. Ok üzerinde mol kütlesi, 22,4 ya da Avogadro sayısıyla çarp. İstenen miktar. Yanda köprü her zaman moldür yazıyor.](gorsel/tyt-kimya/06-04-yontem.svg "Gram ile gram, litre ile gram arasında doğrudan orantı kurma. Önce mole git, katsayıyla geç, sonra istenen birime dön. 22,4 yalnızca normal koşuldaki gazlar içindir.")

Kısaca, A verilip B isteniyorsa:

$$n_B = n_A \cdot \frac{\text{B'nin katsayısı}}{\text{A'nın katsayısı}}$$

Burada $n_A$ verilen maddenin, $n_B$ istenen maddenin mol sayısıdır. Mole çevirmek için önceki dersteki köprüyü kullanırsın: $n = \frac{m}{M_A} = \frac{V}{22{,}4} = \frac{N}{N_A}$ ($m$ gram, $V$ litre ve NK'daki gaz, $N$ tanecik sayısı).

**Çözümlü örnek 2.** $2\text{H}_2 + \text{O}_2 \rightarrow 2\text{H}_2\text{O}$ tepkimesinde 8 g $\text{H}_2$ yeterince oksijenle yanarsa kaç gram su oluşur? (H: 1, O: 16)

1. Denklem denk: 2 : 1 : 2.
2. $n_{\text{H}_2} = \dfrac{8}{2} = 4$ mol.
3. $n_{\text{H}_2\text{O}} = 4 \cdot \dfrac{2}{2} = 4$ mol.
4. $m = 4 \cdot 18 = 72$ g.

"Yeterince oksijen" ifadesi, oksijenin hesabı sınırlamadığını, hesabın $\text{H}_2$'ye göre yapılacağını söyler.

## 3. Artan madde ve sınırlayıcı bileşen

Tost yapıyorsun: bir tost için 2 dilim ekmek ve 1 dilim peynir gerekiyor. Elinde 10 dilim ekmek ve 3 dilim peynir var. Ekmek 5 tosta yeter ama peynir 3 tostta biter: **3 tost** yaparsın, 4 dilim ekmek artar. Tost sayısını, **önce biten** malzeme belirler.

Tepkimede tamamı harcanan ve ürün oluşumunu durduran maddeye **sınırlayıcı bileşen** denir. Öteki girenden bir kısmı **artar**. Bütün ürün hesapları sınırlayıcı bileşene göre yapılır.

![Solda başlangıç kabı: dört tane H2 ve üç tane O2 molekülü. Ok. Sağda son kap: dört tane H2O molekülü ve kalın çizgili, artan yazılı bir O2 molekülü. Altta 2 H2 artı O2 verir 2 H2O ve H2 tükendi, sınırlayıcı bileşen, O2 arttı yazıyor.](gorsel/tyt-kimya/06-04-sinirlayici.svg "4 H2 için 2 O2 yeter; 3 O2'den biri artar. Oluşan su, tükenen H2'ye göre bulunur.")

**Sınırlayıcıyı bulma kuralı:** Her girenin mol sayısını **kendi katsayısına böl**. Sonucu **küçük olan** sınırlayıcıdır.

**Çözümlü örnek 3.** 8 g $\text{H}_2$ ile 96 g $\text{O}_2$ kapalı kapta tam verimle tepkimeye giriyor: $2\text{H}_2 + \text{O}_2 \rightarrow 2\text{H}_2\text{O}$. En çok kaç gram su oluşur, hangi maddeden kaç gram artar? (H: 1, O: 16)

1. Mole çevir: $n_{\text{H}_2} = \frac{8}{2} = 4$ mol, $n_{\text{O}_2} = \frac{96}{32} = 3$ mol.
2. Katsayıya böl: $\text{H}_2$ için $\frac{4}{2} = 2$, $\text{O}_2$ için $\frac{3}{1} = 3$. Küçük olan $\text{H}_2$: **sınırlayıcı bileşen**.
3. 4 mol $\text{H}_2$, $4 \cdot \frac{1}{2} = 2$ mol $\text{O}_2$ harcar ve 4 mol $\text{H}_2\text{O}$ oluşturur: $4 \cdot 18 = 72$ g su.
4. Artan: $3 - 2 = 1$ mol $\text{O}_2$ $= 32$ g. Kontrol: $8 + 96 = 104 = 72 + 32$ ✔ (kütle korunur).

Aynı tepkimeyi bir **mol–zaman grafiğinde** de görebilirsin. ÖSYM bu grafiği sık kullanır:

![Mol sayısı–zaman grafiği. Mavi H2 doğrusu 4 molden t anında sıfıra iner. Kırmızı O2 doğrusu 3 molden 1 mole iner ve sonra yatay kalır. Yeşil kesikli H2O doğrusu sıfırdan 4 mole çıkar ve yatay kalır.](gorsel/tyt-kimya/06-04-mol-zaman.svg "Sıfıra inen çizgi sınırlayıcı bileşendir. Sıfırın üstünde yatay kalan giren artandır. Değişim miktarlarının oranı 4 : 2 : 4, yani katsayı oranı 2 : 1 : 2'dir.")

Grafikten oku: **değişim miktarları** (başlangıç − son) katsayılarla orantılıdır; başlangıç miktarları değil.

**Soru dili:**

| İfade | Anlamı |
|---|---|
| "yeterince", "yeteri kadar" | O madde hesabı sınırlamaz; hesabı miktarı verilen maddeye göre yap. |
| "artansız", "tam olarak harcanıyor" | Hiç artan yok; girenlerin hepsi katsayı oranında harcanır. |
| "aşırı miktarda", "fazlasıyla" | O madde artar; hesabı **öteki** maddeye göre yap. |
| İki girenin de miktarı verilmiş | Artan olabilir; önce sınırlayıcıyı bul. |

## 4. Karışımlarda hesap

İki durum vardır:

- **Eklenen madde karışımdaki yalnızca bir bileşenle tepkimeye giriyorsa** hesap o bileşen üzerinden yapılır; öteki bileşen hesaba girmez.
- **İkisiyle de tepkimeye giriyorsa** her biri için denklem yazılır, iki bilinmeyenli denklem kurulur.

**Çözümlü örnek 4.** 10 g magnezyum–bakır alaşımı yeterince hidroklorik asitle ($\text{HCl}$) etkileştiriliyor. Bakır bu asitle tepkimeye girmez; magnezyum $\text{Mg} + 2\text{HCl} \rightarrow \text{MgCl}_2 + \text{H}_2$ tepkimesini verir. NK'da 4,48 L $\text{H}_2$ toplanıyor. Alaşımın kütlece yüzde kaçı magnezyumdur? (Mg: 24)

1. $n_{\text{H}_2} = \frac{4{,}48}{22{,}4} = 0{,}2$ mol.
2. Mg ile $\text{H}_2$ 1 : 1; $n_{\text{Mg}} = 0{,}2$ mol, $m = 0{,}2 \cdot 24 = 4{,}8$ g.
3. Yüzde: $\frac{4{,}8}{10} \cdot 100 = \%48$ Mg (kalan %52 Cu).

**Çözümlü örnek 5 (iki bilinmeyen).** 0,5 mol $\text{CH}_4$ ve $\text{C}_3\text{H}_8$ karışımı tamamen yandığında 0,9 mol $\text{CO}_2$ oluşuyor. Karışımda kaç mol $\text{C}_3\text{H}_8$ vardır?

1. Her C atomu bir $\text{CO}_2$ olur: 1 mol $\text{CH}_4$ → 1 mol $\text{CO}_2$, 1 mol $\text{C}_3\text{H}_8$ → 3 mol $\text{CO}_2$.
2. $x$ mol $\text{CH}_4$, $y$ mol $\text{C}_3\text{H}_8$: $x + y = 0{,}5$ ve $x + 3y = 0{,}9$.
3. Taraf tarafa çıkar: $2y = 0{,}4$, $y = 0{,}2$ mol $\text{C}_3\text{H}_8$ ($x = 0{,}3$ mol $\text{CH}_4$).

## 5. Formül ve atom kütlesi bulma

Önce üç formül türünü ayır:

| Formül türü | Ne verir? | Örnek |
|---|---|---|
| Basit (kaba) formül | Atom türü ve **en küçük tam sayılı oran** | $\text{H}_2\text{O}_2$ için HO; $\text{C}_2\text{H}_4$ için $\text{CH}_2$ |
| Molekül formülü | Atom türü ve **gerçek sayı** | $\text{H}_2\text{O}_2$, $\text{C}_2\text{H}_4$ |
| Yapı formülü | Atom türü, sayısı ve **bağlar** | $\text{H}_2\text{C{=}CH}_2$ (iki C arasında çift bağ) |

$\text{X}_a\text{Y}_b$ formülündeki $a$ ve $b$, **1 mol bileşikteki** X ve Y atomlarının mol sayısıdır. Formül bulmanın yolu: 1 mol bileşiğin tepkimesinden ne oluştuğunu bul, atomları say.

**Çözümlü örnek 6.** 0,1 mol $\text{C}_x\text{H}_y$ tamamen yandığında 0,3 mol $\text{CO}_2$ ve 0,4 mol $\text{H}_2\text{O}$ oluşuyor. Molekül formülü nedir?

1. 1 mol bileşik için 10 ile çarp: 3 mol $\text{CO}_2$, 4 mol $\text{H}_2\text{O}$.
2. C atomları: 3 mol $\text{CO}_2$ → $x = 3$.
3. H atomları: her $\text{H}_2\text{O}$'da **2** H var, $4 \cdot 2 = 8$ → $y = 8$. Formül $\text{C}_3\text{H}_8$.

**Atom kütlesi bulma.** Aynı mantıkla: katsayılardan bilinmeyen maddenin mol sayısını bul, kütlesini bu sayıya böl.

**Çözümlü örnek 7.** $2\text{X} + \text{O}_2 \rightarrow 2\text{XO}$ tepkimesinde 4,8 g X, 3,2 g $\text{O}_2$ ile artansız tepkimeye giriyor. X'in atom kütlesi kaçtır? (O: 16)

1. $n_{\text{O}_2} = \frac{3{,}2}{32} = 0{,}1$ mol.
2. X : $\text{O}_2$ = 2 : 1 → $n_{\text{X}} = 0{,}2$ mol.
3. $M_A = \frac{4{,}8}{0{,}2} = 24$ g/mol.

## 6. Yüzde verim

Bir pastanenin tarifine göre 1 kg undan 40 kurabiye çıkması gerekir; ama bir kısmı kırılır, tepside kalır, sonunda 30 kurabiye satılır. Tarifin söylediği **teorik**, eline geçen **gerçek** miktardır.

- **Teorik (kuramsal) verim:** Sınırlayıcı bileşenin tamamı harcandığında denkleme göre oluşması gereken ürün miktarı.
- **Gerçek verim:** Deneyde gerçekten elde edilen ürün miktarı. Çoğunlukla teorik verimden azdır; eşitse tepkime **tam verimlidir**.

$$\%\,\text{verim} = \frac{\text{gerçek verim}}{\text{teorik verim}} \cdot 100$$

**Çözümlü örnek 8.** Çözümlü örnek 1'deki 50 g $\text{CaCO}_3$ ayrıştırıldığında 17,6 g $\text{CO}_2$ elde ediliyor. Tepkimenin yüzde verimi kaçtır?

1. Teorik verim (örnek 1'den): 0,5 mol $\text{CO}_2$ $= 0{,}5 \cdot 44 = 22$ g.
2. $\%\,\text{verim} = \dfrac{17{,}6}{22} \cdot 100 = \%80$.

Gerçek verimin düşük olmasının nedenleri: girenlerin saf olmaması, ürünün saflaştırma sırasında kaybı, tepkimenin tersinir olması, yan ürün oluşması, sıcaklık ve basınç gibi ortam şartları, kişisel hatalar ve cihaz hataları.

## ÖSYM tuzakları

> **Kütleleri katsayıyla orantılamak.** "2 mol $\text{H}_2$ ile 1 mol $\text{O}_2$" demek "2 g ile 1 g" demek değildir. Katsayılar **mol** oranıdır; kütleye geçmek için mol kütlesiyle çarp.

> **Artan madde varken hesabı fazla olan maddeye göre yapmak.** İki girenin miktarı verilmişse önce her birinin molünü katsayısına böl; küçük olan sınırlayıcıdır. Ürünü "toplam kütle" kadar sanmak da yanlıştır: artan madde ürüne dönüşmez.

> **Mol sayılarını korunuyor sanmak.** Kütle korunur, mol korunmayabilir. "Kaptaki toplam mol sayısı değişmez" yargısını her tepkimede katsayı toplamlarına bakarak denetle.

> **Grafikte başlangıç değerlerini katsayı sanmak.** Mol–zaman grafiğinde katsayı oranını **değişim miktarları** verir. Başlangıçta 4 ve 6 mol olması 2 : 3 katsayı demek değildir.

> **$\text{H}_2\text{O}$'daki 2 H'yi unutmak.** Yanma ürünlerinden formül bulurken H sayısı, su molünün **2 katıdır**. 0,4 mol su 0,8 mol H atomu demektir.

> **Yüzde verimde kesri ters kurmak.** Pay her zaman **gerçek** (deneyde elde edilen), payda **teorik** (hesaplanan) miktardır. Sonuç %100'ü geçiyorsa kesri ters kurmuşsundur.

## Kendini dene

### Soru 1
$\text{C}_3\text{H}_8 + 5\text{O}_2 \rightarrow 3\text{CO}_2 + 4\text{H}_2\text{O}$

4,4 g propan ($\text{C}_3\text{H}_8$) yeterince oksijenle tamamen yandığında kaç gram su oluşur? (H: 1, C: 12, O: 16)

A) 3,6
B) 7,2
C) 13,2
D) 14,4
E) 18

**Cevap:** B
**Çözüm:** $M_A = 3 \cdot 12 + 8 = 44$ g/mol, $n = \frac{4{,}4}{44} = 0{,}1$ mol propan. Su : propan = 4 : 1 → 0,4 mol su, $0{,}4 \cdot 18 = 7{,}2$ g. 13,2, oluşan $\text{CO}_2$'nin kütlesidir ($0{,}3 \cdot 44$). 3,6, suyun katsayısını 2 sanmaktır (0,2 mol); 14,4, H atomlarının molünü (0,8) su molü sanmaktır; 18 ise 1 mol suyun kütlesidir.

### Soru 2
$2\text{H}_2 + \text{O}_2 \rightarrow 2\text{H}_2\text{O}$

6 g $\text{H}_2$ ile 32 g $\text{O}_2$ kapalı bir kapta tam verimle tepkimeye giriyor. Buna göre,

I. Sınırlayıcı bileşen $\text{O}_2$'dir.
II. 36 g su oluşur.
III. 4 g $\text{H}_2$ artar.

yargılarından hangileri doğrudur? (H: 1, O: 16)

A) Yalnız I
B) Yalnız II
C) I ve II
D) I ve III
E) I, II ve III

**Cevap:** C
**Çözüm:** $n_{\text{H}_2} = 3$ mol, $n_{\text{O}_2} = 1$ mol. Katsayıya bölünce $\text{H}_2$ için 1,5, $\text{O}_2$ için 1; küçük olan $\text{O}_2$ sınırlayıcıdır (I doğru). 1 mol $\text{O}_2$, 2 mol $\text{H}_2$ harcar ve 2 mol su ($36$ g) oluşturur (II doğru). Artan $\text{H}_2$: $3 - 2 = 1$ mol $= 2$ g; 4 g değil (III yanlış). Kontrol: $6 + 32 = 38 = 36 + 2$.

### Soru 3
16 g metan ($\text{CH}_4$) yakıldığında 33 g $\text{CO}_2$ elde ediliyor.

$\text{CH}_4 + 2\text{O}_2 \rightarrow \text{CO}_2 + 2\text{H}_2\text{O}$ tepkimesinin yüzde verimi kaçtır? (H: 1, C: 12, O: 16)

A) 25
B) 50
C) 60
D) 75
E) 80

**Cevap:** D
**Çözüm:** $n_{\text{CH}_4} = \frac{16}{16} = 1$ mol → teorik olarak 1 mol $\text{CO}_2$ $= 44$ g. $\%\,\text{verim} = \frac{33}{44} \cdot 100 = 75$. 25, kayıp yüzdesidir ($100 - 75$). Kesri ters kurmak %100'ün üstünde bir sonuç verir, bu da verimin anlamına aykırıdır.

## Özet kartı

- Denkleşmiş denklemde katsayılar **mol** (ve tanecik) oranıdır; gazlarda aynı koşulda hacim oranıdır; kütle oranı değildir.
- Dört adım: denkleştir → verileni mole çevir → katsayı oranıyla istenenin molünü bul → istenen birime çevir.
- İki girenin miktarı verilmişse: mol ÷ katsayı; küçük olan **sınırlayıcı bileşendir**, hesap ona göre yapılır, öteki artar.
- Karışımda yalnızca tepkimeye giren bileşen üzerinden hesap yap; ikisi de giriyorsa iki bilinmeyenli denklem kur.
- Formül bulma: 1 mol bileşik için atomları say; H sayısı su molünün 2 katıdır.
- $\%\,\text{verim} = \frac{\text{gerçek}}{\text{teorik}} \cdot 100$; gerçek verim çoğunlukla teorikten azdır.

## Sonraki adım

Alıştırmaya geç (aşağıdaki düğme). Her soruda önce "denklem denk mi, iki girenin de miktarı verilmiş mi?" diye sor; sonra dört adımı uygula. Bu dersle kimyanın temel kanunları ve hesaplamalar konusu biter; sıradaki konu **Karışımlar**; orada çözeltilerde mol hesabı derişim olarak karşına çıkacak.
