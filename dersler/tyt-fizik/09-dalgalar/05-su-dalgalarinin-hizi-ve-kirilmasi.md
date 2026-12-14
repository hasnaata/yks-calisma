---
baslik: Su Dalgalarının Hızı ve Kırılması
ders: tyt-fizik
sure: 20 dk
kaynak: "MEBİ Konu Özeti 17c2801927"
guncelleme: 2026-12-13
---
# Su Dalgalarının Hızı ve Kırılması

<div class="giris" dir="rtl" lang="ar">

**الدرس ده عن إيه؟** عن موجات المية في حوض الموجات (dalga leğeni): سرعتها بتتغير على حسب العمق (derinlik)، ولما تعدّي من حتة لحتة بتغيّر اتجاهها.

- هتعرف إن الموجة في المية العميقة (derin) أسرع وطولها الموجي (dalga boyu) أكبر من المية الضحلة (sığ)، والتردد (frekans) ثابت.
- هتتعلم إزاي الستروبوسكوب (stroboskop) بيخلّي الموجات تبان واقفة عشان نقيس طولها.
- هتفهم الانكسار (kırılma): إمتى الموجة تقرّب من العمود (normal) وإمتى تبعد عنه.

**ليه مهم؟** أسئلة TYT هنا بتيجي برسمة للحوض من فوق أو بجمل I و II و III، والغلط الأشهر إن الطلبة يفتكروا التردد بيتغير.

الدرس ٢٠ دقيقة، ولو مسكت فكرة "العميق أسرع" هتحل أغلب الأسئلة.

</div>

**Bu dersin sonunda:** su dalgalarının sığ ve derin bölgedeki hızını ve dalga boyunu karşılaştırabilecek, stroboskopla frekans hesaplayabilecek ve bir bölgeden ötekine geçen dalganın normale yaklaştığını mı yoksa normalden uzaklaştığını mı söyleyebileceksin.

> **TYT'de yeri:** İki kalıp gelir: (1) dalga leğeninin üstten görünümü verilir, dalga çizgileri arasındaki uzaklıklardan bölgelerin derinliği ya da hızları sıralanır; (2) sığdan derine ya da derinden sığa geçen dalga için hız, dalga boyu, frekans ve doğrultuyla ilgili "yargılarından hangileri doğrudur?" sorusu.

## Önce hatırla

<details><summary>Geçen dersten: Dalga leğeni üstten ışıklandırılınca alttaki kâğıtta aydınlık ve karanlık çizgiler görülür. Aydınlık çizgiler suyun hangi bölgelerine karşılık gelir? Ardışık iki aydınlık çizgi arasındaki uzaklık neyi verir?</summary>
Aydınlık çizgiler <b>dalga tepelerinin</b>, karanlık çizgiler <b>dalga çukurlarının</b> izdüşümüdür. Ardışık iki aydınlık (ya da iki karanlık) çizgi arasındaki uzaklık <b>dalga boyuna</b> (λ) eşittir. Bir aydınlık ile yanındaki karanlık çizgi arası ise yarım dalga boyudur. Bu derste dalga boyunu bu çizgilerden okuyacaksın.
</details>

<details><summary>Geçen dersten: Derinliği her yerde aynı olan bir leğende düz bir engelden yansıyan su dalgalarının hızı ve dalga boyu değişir mi?</summary>
<b>Değişmez.</b> Dalga yansıyınca aynı suda kalır; suyun derinliği ve kaynağın frekansı aynı olduğu için hızı, dalga boyu ve periyodu da aynı kalır. Değişen yalnızca ilerleme yönüdür (gelme açısı = yansıma açısı). Bugün derinlik değişince ne olduğunu göreceksin.
</details>

## 1. Su dalgasının hızı derinliğe bağlıdır

Bir dalga leğeninin bir yarısının tabanına cam levha koyduğunu düşün. Levhanın üstündeki su **sığ**, öbür yarıdaki su **derin** olur. Kaynak sabit frekansla çalışırken alttaki kâğıda bakarsın: sığ bölgede aydınlık çizgiler sık sık, derin bölgede seyrek dizilir.

![İki parçalı çizim. Üstte yandan görünüm: leğenin sol yarısında tabanda taralı bir levha var, su sığ; sağ yarıda su derin. Su yüzeyindeki dalgalar solda kısa, sağda iki kat uzun dalga boyuyla çizilmiş; lambda s ve lambda d okları gösterilmiş. Altta üstten görünüm: solda sık aralıklı, sağda iki kat seyrek dikey dalga çizgileri; sağdaki hız oku soldakinden uzun.](gorsel/tyt-fizik/09-05-sig-derin.svg "Aynı dalga sığ bölgede kısa adımlarla, derin bölgede uzun adımlarla ilerler. Çizgi sayısına değil, çizgiler arası uzaklığa bak.")

Neden böyle? Kaynak her saniye aynı sayıda dalga üretir; bu sayı frekanstır ve suyun derinliği onu değiştiremez. Derin suda dalga daha hızlı ilerlediği için bir periyotta daha uzun yol alır; bu yüzden tepeler birbirinden uzaklaşır.

**Örnek 1.** Frekansı 5 Hz olan bir kaynak, leğenin sığ bölgesinde dalga boyu 2 cm olan dalgalar üretiyor. Dalgalar derin bölgeye geçince ardışık iki aydınlık çizgi arası 3 cm oluyor. İki bölgedeki hızlar kaç cm/s'dir?

**Çözüm.**

1. Frekans kaynağa bağlıdır; iki bölgede de $f = 5$ Hz.
2. Sığ bölgede: $v_s = \lambda_s \cdot f = 2 \cdot 5 = 10$ cm/s.
3. Derin bölgede: $v_d = \lambda_d \cdot f = 3 \cdot 5 = 15$ cm/s.

$$v = \lambda \cdot f \qquad f_{\text{sığ}} = f_{\text{derin}} \quad \Rightarrow \quad \frac{v_s}{v_d} = \frac{\lambda_s}{\lambda_d}$$

- $v$: dalganın yayılma hızı (m/s), $\lambda$: dalga boyu (m), $f$: frekans (Hz)
- Frekans aynı kaldığı sürece **hız ile dalga boyu aynı oranda değişir**.

| | Sığ bölge | Derin bölge |
|---|---|---|
| Yayılma hızı | Küçük | **Büyük** |
| Dalga boyu (çizgiler arası) | Küçük (çizgiler sık) | **Büyük** (çizgiler seyrek) |
| Frekans, periyot | Aynı | Aynı |

$$v_{\text{derin}} > v_{\text{sığ}} \qquad \lambda_{\text{derin}} > \lambda_{\text{sığ}}$$

Leğenin tabanı düzgün eğimli olursa ve derinlik kaynaktan uzaklaştıkça **giderek artarsa**, dalgalar ilerledikçe hızları ve dalga boyları da giderek büyür. Derinlik giderek azalırsa ikisi de giderek küçülür. Frekans yine değişmez.

> **Tuzak:** "Sığ suda çizgiler sık, demek ki frekans büyük" demek. Çizgilerin sık olması **dalga boyunun küçük** olduğunu gösterir. Frekansı yalnızca kaynak belirler; dalga hangi bölgeye geçerse geçsin aynı kalır.

### Neye bağlıdır, neye bağlı değildir?

| Nicelik | Neye bağlıdır? | Neye bağlı değildir? |
|---|---|---|
| Yayılma hızı $v$ | Yalnızca **ortama** (suyun derinliğine) | Kaynağın frekansına, genliğe |
| Frekans $f$, periyot $T$ | Yalnızca **kaynağa** | Suyun derinliğine |
| Dalga boyu $\lambda$ | Hem ortama hem kaynağa ($\lambda = \frac{v}{f}$) | Genliğe |

**Örnek 2.** Derinliği her yerde aynı olan bir leğende kaynağın frekansı iki katına çıkarılıyor. Hız ve dalga boyu ne olur?

**Çözüm.** Derinlik değişmediği için hız **değişmez**. $\lambda = \frac{v}{f}$ olduğundan frekans iki katına çıkınca dalga boyu **yarıya iner**: çizgiler sıklaşır.

> **Tuzak:** "Kaynağı hızlı çalıştırırsam dalgalar da hızlanır" demek. Kaynağın frekansını artırmak dalgaları hızlandırmaz, yalnızca sıklaştırır. Hızı değiştirmek için suyun derinliğini değiştirmen gerekir.

## 2. Stroboskopla dalgaları durdurmak

Su dalgaları hızlı ilerlediği için çizgiler arasındaki uzaklığı gözle ölçmek zordur. Bunun için **stroboskop** kullanılır: üzerinde eşit aralıklı $n$ tane yarık bulunan, merkezi etrafında döndürülen bir disk.

![Biri 8, biri 4 eşit aralıklı ince yarığı olan iki siyah dairesel disk. Sol diskin üstünde dönme yönünü gösteren bir ok var.](gorsel/tyt-fizik/09-05-stroboskop.svg "Disk dönerken dalgalara yalnızca yarıklardan bakarsın. Her bakışta dalgalar tam bir dalga boyu ilerlemişse hiç kıpırdamıyormuş gibi görünür.")

Disk dönerken dalgaları yalnızca bir yarık gözünün önünden geçtiği anlarda görürsün. Bir yarıktan bakıp bir sonraki yarıktan bakana kadar geçen sürede her dalga tepesi tam bir dalga boyu ilerlerse, yeni tepe eskisinin yerine gelmiş olur. Dalgalar **duruyormuş gibi** görünür ve dalga boyunu rahatça ölçersin.

**Örnek 3.** 4 yarıklı bir stroboskop saniyede 5 tur dönerken dalgalar duruyormuş gibi görünüyor (bu, dalgaları durduran en büyük dönme frekansıdır). Dalgaların frekansı kaç Hz'dir?

**Çözüm.** Disk bir turda 4 kez bakma fırsatı verir; saniyede 5 turda $4 \cdot 5 = 20$ bakış olur. Her bakış arasında bir dalga oluştuğuna göre $f_d = 20$ Hz.

$$f_d = n \cdot f_s$$

- $f_d$: dalganın frekansı (Hz), $f_s$: stroboskobun dönme frekansı (tur/s), $n$: yarık sayısı
- Bu bağıntı, dalgaları duruyormuş gibi gösteren **en büyük** dönme frekansı içindir. Disk bunun yarısı hızla dönerse her bakışta dalgalar $2\lambda$ ilerler; dalgalar yine duruyor görünür.

> **Tuzak:** "Yarık sayısı farklı stroboskop, farklı frekans ölçer" demek. Stroboskop dalgayı değiştirmez, yalnızca bakma aralığını ayarlar. 8 yarıklı stroboskop, 4 yarıklının yarısı hızla döndürülünce aynı dalgaları durdurur; ölçülen frekans ve dalga boyu **aynıdır**.

## 3. Kırılma: dalga neden döner?

Kol kola girmiş bir sıra öğrencinin çimden asfalta doğru **eğik** yürüdüğünü düşün. Sıranın asfalta önce basan ucu hızlanır, çimde kalan ucu hâlâ yavaştır. Hızlı uç öne geçtiği için sıra bir yandan döner. Sıranın tamamı asfalta geçince yine düz bir sıra olur, ama artık başka bir yöne yürür.

Su dalgasının bir çizgisi de sığdan derine eğik girerken aynısı olur: önce derine giren kısım hızlanıp öne geçer ve dalga doğrultu değiştirir. Ortam değiştiren dalganın doğrultusunu değiştirmesine **kırılma** denir. Kırılmada hız ve dalga boyu da değişir.

![İki panel. Solda sığ bölgeden derin bölgeye geçen dalga çizgileri: derin bölgede çizgiler daha seyrek, hız oku kesikli normal çizgisinden uzaklaşmış; gelme açısı i, kırılma açısı r'den küçük. Sağda derin bölgeden sığ bölgeye geçen dalga: sığ bölgede çizgiler sık, hız oku normale yaklaşmış; r, i'den küçük.](gorsel/tyt-fizik/09-05-kirilma.svg "Kırmızı ok dalganın ilerleme yönüdür. Hızın arttığı yerde ok normalden uzaklaşır, azaldığı yerde normale yaklaşır.")

- **Normal (N):** iki bölgeyi ayıran çizgiye dik çizilen doğru.
- **Gelme açısı (i):** gelen dalga çizgisinin ayrım çizgisiyle yaptığı açı. Bu açı, dalganın ilerleme yönünün (hız vektörünün) normalle yaptığı açıya eşittir.
- **Kırılma açısı (r):** kırılan dalga çizgisinin ayrım çizgisiyle yaptığı açı; ilerleme yönünün normalle yaptığı açıya eşittir.

| Geçiş | Hız | Dalga boyu | Açılar | İlerleme yönü |
|---|---|---|---|---|
| Sığ → derin | Artar | Artar | $r > i$ | Normalden **uzaklaşır** |
| Derin → sığ | Azalır | Azalır | $r < i$ | Normale **yaklaşır** |
| Sınıra dik geliş ($i = 0$) | Değişir | Değişir | — | **Değişmez** (kırılma olmaz) |

İki bölgedeki hız farkı ne kadar büyükse dalga o kadar çok döner. Derinlikler eşitse hız da eşittir; dalga hiç dönmeden geçer.

> **Tuzak:** "Dalga sınıra dik gelince hiçbir şey değişmez" demek. Dik gelişte doğrultu değişmez, kırılma gözlenmez; ama dalga başka derinlikteki suya geçtiği için **hızı ve dalga boyu yine değişir**. Bölüm 1'deki leğen tam olarak bu durumdur.

### Günlük hayatta: dalgalar neden kıyıya paralel gelir?

![Yüksekten çekilmiş bir koy fotoğrafı. Açık denizden gelen dalgaların beyaz köpüklü çizgileri, kumsala yaklaştıkça kıyının kavisine uyarak ona paralel hâle gelmiş.](gorsel/tyt-fizik/09-05-kiyi.jpg "Açıkta farklı yönlerden gelen dalgalar, kumsala yaklaştıkça kıyı çizgisine uyacak şekilde bükülür. Görsel: Eric Jones, CC BY-SA 2.0.")

Açık denizde dalgalar kıyıya eğik gelebilir. Kıyıya yaklaştıkça su sığlaşır; dalga çizgisinin kıyıya yakın ucu önce yavaşlar, uzaktaki ucu hâlâ hızlıdır. Bu yüzden dalga, ilerleme yönü normale yaklaşacak şekilde döner ve çizgileri kıyıya giderek paralel olur. Bu sırada dalgalar yavaşladığı için dalga boyları da kısalır; frekansları ise değişmez.

## ÖSYM tuzakları

> **Frekansın derinlikle değiştiğini sanmak.** Frekans ve periyot yalnızca kaynağa bağlıdır. Derinlik değişince değişen hız ve dalga boyudur; ikisi aynı oranda değişir.

> **"Çizgiler sık" ile "dalga hızlı"yı karıştırmak.** Sık çizgi küçük dalga boyu demektir; frekans aynıyken bu, küçük hız ve **sığ** su demektir. Seyrek çizgiler derin bölgeyi gösterir.

> **Aydınlık ile karanlık çizgi arasını dalga boyu almak.** Bir aydınlık çizgi ile yanındaki karanlık çizgi arası $\frac{\lambda}{2}$'dir. Dalga boyu, ardışık iki aydınlık (ya da iki karanlık) çizgi arasıdır.

> **Kaynağın frekansını artırınca hızın arttığını sanmak.** Aynı derinlikte frekans artarsa hız değişmez, dalga boyu küçülür.

> **Yarık sayısının ölçümü değiştirdiğini sanmak.** $f_d = n \cdot f_s$ bağıntısında yarık sayısı artınca dönme frekansı azalır; ölçülen dalga frekansı aynı kalır.

> **Dik gelişte "hiçbir şey değişmez" demek.** Dik gelen dalga doğrultu değiştirmez ama hızı ve dalga boyu değişir. Sığdan derine geçişte $r > i$, derinden sığa geçişte $r < i$ olur.

## Kendini dene

### Soru 1
Bir öğrenci, derinliği her yerde aynı olan dalga leğenindeki periyodik su dalgalarına 6 yarıklı bir stroboskopla bakıyor. Stroboskop saniyede 4 tur dönerken dalgaları duruyormuş gibi gösteren en büyük dönme frekansına ulaşıyor.

Buna göre,

I. Stroboskop saniyede 2 tur hızla döndürülürse her iki bakış arasında dalgalar iki dalga boyu ilerler ve yine duruyormuş gibi görünür.
II. Aynı dalgalara yarık sayısı daha fazla olan bir stroboskopla bakıldığında dalgaların ölçülen frekansı daha büyük çıkar.
III. Kaynağın frekansı değiştirilmeden leğendeki suyun derinliği artırılırsa dalgaları duruyormuş gibi gösteren en büyük dönme frekansı artar.

yargılarından hangileri doğrudur?

A) Yalnız I
B) Yalnız II
C) I ve II
D) I ve III
E) II ve III

**Cevap:** A
**Çözüm:** Stroboskop en büyük dönme frekansının yarısı hızla (2 tur/s) döndürülünce iki yarık arasındaki süre iki katına çıkar; bu sürede dalgalar $2\lambda$ ilerleyerek yine yeni bir tepe eskisinin yerine gelir ve duruyormuş gibi görünür (I doğru). Stroboskop dalganın frekansını değiştirmez; yarık sayısı artınca yalnızca gereken dönme frekansı azalır, ölçülen dalga frekansı aynı kalır (II yanlış). Su derinleşince hız ve dalga boyu artar ancak kaynak değişmediğinden dalga frekansı $f_d$ ve dolayısıyla $f_s = \frac{f_d}{n}$ değişmez (III yanlış). III'ü seçenler hız artışının frekansı artırdığı yanılgısına düşer.

### Soru 2
Frekansı 5 Hz olan bir kaynak, leğenin sığ bölgesinde dalga boyu 2 cm olan dalgalar üretiyor. Dalgalar derin bölgeye geçince hızları 15 cm/s oluyor.

Buna göre dalgaların derin bölgedeki dalga boyu kaç cm'dir?

A) 2
B) 3
C) 7,5
D) 10
E) 75

**Cevap:** B
**Çözüm:** Frekans derin bölgede de 5 Hz'dir. $\lambda_d = \frac{v_d}{f} = \frac{15}{5} = 3$ cm. A, dalga boyunun değişmediğini sanmaktır. C, hızı sığ bölgedeki dalga boyuna bölmektir ($\frac{15}{2}$). D, sığ bölgedeki hızdır ($2 \cdot 5$). E, hız ile frekansı çarpmaktır.

### Soru 3
Doğrusal bir su dalgası, derin bölgeden sığ bölgeye geçiyor. Dalga çizgileri ile iki bölgeyi ayıran çizgi arasındaki açı (gelme açısı) 40°'dir.

Buna göre kırılma açısı (r) ve dalganın ilerleme yönü için aşağıdakilerden hangisi doğrudur?

A) r = 40°'dir; ilerleme yönü değişmez.
B) r, 40°'den küçüktür; ilerleme yönü normale yaklaşır.
C) r, 40°'den küçüktür; ilerleme yönü normalden uzaklaşır.
D) r, 40°'den büyüktür; ilerleme yönü normalden uzaklaşır.
E) r, 40°'den büyüktür; ilerleme yönü normale yaklaşır.

**Cevap:** B
**Çözüm:** Derinden sığa geçen dalga yavaşlar; önce sığa giren kısım geride kalır ve dalga normale yaklaşacak şekilde döner, yani $r < i$. D, sığdan derine geçişin sonucudur. A, dalga eşit derinlikte kalsaydı ya da sınıra dik gelseydi doğru olurdu. C ve E, açı ile yönü birbirine uymayan karışık durumlardır: açı küçülürse yön normale yaklaşır.

## Özet kartı

- Su dalgalarının hızı yalnızca **derinliğe** bağlıdır: $v_{\text{derin}} > v_{\text{sığ}}$, $\lambda_{\text{derin}} > \lambda_{\text{sığ}}$.
- Frekans ve periyot yalnızca **kaynağa** bağlıdır; dalga başka bölgeye geçince değişmez. $v = \lambda \cdot f$, $\frac{v_s}{v_d} = \frac{\lambda_s}{\lambda_d}$.
- Aynı derinlikte frekans artarsa hız değişmez, dalga boyu küçülür.
- Stroboskop: $f_d = n \cdot f_s$; yarık sayısı ölçülen frekansı ve dalga boyunu değiştirmez.
- **Kırılma:** sığ → derin geçişte $r > i$ (normalden uzaklaşır), derin → sığ geçişte $r < i$ (normale yaklaşır).
- Sınıra dik gelen dalga kırılmaz, ama hızı ve dalga boyu yine değişir.

## Sonraki adım

Alıştırmaya geç (aşağıdaki düğme). 12 soruda leğenin üstten görünümünden derinlikleri sıralayacak, stroboskopla frekans bulacak ve kırılan dalgalarla ilgili yargıları değerlendireceksin. Bir sonraki derste **ses dalgalarını** göreceksin: sesin nasıl oluştuğunu, hangi ortamlarda ne hızla yayıldığını ve sesin özelliklerini öğreneceksin.
