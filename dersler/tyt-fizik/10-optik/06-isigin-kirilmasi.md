---
baslik: Işığın Kırılması
ders: tyt-fizik
sure: 20 dk
kaynak: "MEBİ Konu Özeti 70f4a49deb"
guncelleme: 2026-12-14
---
# Işığın Kırılması

<div class="giris" dir="rtl" lang="ar">

**الدرس ده عن إيه؟** عن انكسار الضوء (kırılma): ليه الضوء بيغيّر اتجاهه لما يعدّي من الهوا للمية أو للإزاز، وليه القلم في كوباية المية بيبان مكسور.

- هتعرف يعني إيه معامل الانكسار (kırılma indisi) وإزاي بيقولك سرعة الضوء في المادة.
- هتتعلم قانون سنل (Snell yasası) وتحسب بيه زاوية الانكسار (kırılma açısı) من زاوية السقوط (gelme açısı).
- هتعرف إمتى الشعاع يقرّب من العمود المقام (normal) وإمتى يبعد عنه، وإيه اللي بيتغيّر وإيه اللي ما بيتغيّرش: السرعة والطول الموجي (dalga boyu) بيتغيّروا، والتردد (frekans) ثابت.

**ليه مهم؟** في TYT بييجي سؤال بيقارن معاملات الانكسار من رسمة، أو سؤال حساب صغير بقانون سنل. الدرس ٢٠ دقيقة، وهتحتاجه على طول في الدرس اللي جاي عن الانعكاس الكلي (tam yansıma).

</div>

**Bu dersin sonunda:** bir ışının iki saydam ortam arasında nasıl kırıldığına bakarak ortamların kırılma indislerini ve ışığın süratlerini karşılaştırabilecek, Snell yasasıyla kırılma açısını hesaplayabileceksin.

> **TYT'de yeri:** Üç kalıp gelir: (1) şekildeki ışın yolundan ortamların kırılma indislerini ya da ışığın süratlerini sıralamak, (2) gelme ve kırılma açısı verilip Snell yasasıyla indis ya da açı bulmak, (3) ortam değiştiren ışığın sürati, dalga boyu ve frekansı üzerine I-II-III yargıları.

## Önce hatırla

<details><summary>Geçen dersten: Bir çukur aynanın merkezinin (M) dışında duran bir cismin görüntüsü nerede oluşur ve özellikleri nelerdir?</summary>
Görüntü aynanın önünde, <b>F ile M arasında</b> oluşur. Yansıyan ışınların kendileri kesiştiği için <b>gerçek</b> ve <b>ters</b>tir; aynaya cisimden yakın olduğu için <b>cisimden küçük</b>tür. Aynalarda ışık aynı ortamda kalıp geri döner; bugün ışık <b>başka bir ortama geçecek</b>.
</details>

<details><summary>Geçen dersten: Kavşak ve araç yan aynaları neden tümsek aynadır?</summary>
Tümsek ayna, cisim nerede olursa olsun <b>sanal, düz ve küçük</b> bir görüntü verir ve aynı boydaki düzlem aynaya göre <b>daha geniş bir alanı</b> gösterir. Yansımada açılar normale göre ölçülüyordu; kırılmada da gelme ve kırılma açısı <b>normalle</b> yapılan açılardır.
</details>

## 1. Işık neden yön değiştirir?

Bir bardak suya eğik bir kalem koy ve yandan bak. Kalem su yüzeyinde kırılmış gibi görünür. Kalem düzdür; değişen, kalemden gözüne gelen ışığın yoludur. Işık sudan havaya geçerken yön değiştirir; gözün ise ışığı hep düz bir çizgi boyunca geldi sanır.

![Su dolu cam bir bardağa eğik olarak konmuş kırmızı bir kurşun kalem. Kalemin su içindeki kısmı, su yüzeyinin hizasında yana kaymış ve kırık gibi görünüyor.](gorsel/tyt-fizik/10-06-bardakta-kalem.jpg "Kalem düz ama su yüzeyinde kırık görünür: kalemin sudaki kısmından gelen ışık, havaya çıkarken yön değiştirir. Görsel: Meganbeckett27, CC BY-SA 3.0.")

Işığın saydam bir ortamdan başka bir saydam ortama geçerken doğrultusunu değiştirmesine **kırılma** denir. Nedeni, ışığın her ortamda **farklı süratle** ilerlemesidir.

**Neden sürat değişince yön değişir?** Asfalttan kumsala eğik giren bir el arabası düşün. Önce bir tekerlek kuma girer ve yavaşlar; öbür tekerlek asfaltta hızlı gitmeye devam eder. Araba, yavaşlayan tekerleğin tarafına doğru döner. Işık da böyledir: eğik gelen bir ışık demetinin önce yeni ortama giren kenarı yavaşlar, demet döner.

Su dalgalarında da aynısı olur. Dalga leğeninde **derin** bölgeden **sığ** bölgeye eğik geçen bir su dalgası yavaşlar, dalga boyu kısalır ve doğrultusu değişir. Işık için karşılığı:

| Su dalgası | Işık |
|---|---|
| Derin bölge (dalga hızlı) | Az kırıcı ortam, örn. hava (ışık hızlı) |
| Sığ bölge (dalga yavaş) | Çok kırıcı ortam, örn. su, cam (ışık yavaş) |

![Üstte beyaz hava, altta açık mavi cam. Soldan sağa aşağı eğik inen bir ışın demetinin dalga cepheleri koyu sarı paralel çizgilerle gösterilmiş. Havada çizgiler aralıklı, camda daha sık ve daha az eğik. Kırmızı ok ışının yönünü gösteriyor; camda kesikli normal çizgisine daha yakın.](gorsel/tyt-fizik/10-06-dalga-cephesi.svg "Dalga cepheleri cama girince sıklaşır: ışık yavaşlar, dalga boyu kısalır. Cephenin önce cama giren ucu yavaşladığı için cephe döner ve ışın normale yaklaşır.")

Yüzeye **dik** gelen ışığın bütün cephesi yeni ortama aynı anda girer; hiçbir kenar önce yavaşlamaz. Bu yüzden dik gelen ışık **kırılmadan** geçer, ama sürati yine değişir.

> **Tuzak:** "Kırılmayan ışığın sürati değişmez" demek. Yüzeye dik gelen ışık yön değiştirmez, ama yeni ortamda sürati yine farklıdır.

## 2. Kırılma indisi

**Örnek 1.** Işığın boşluktaki sürati $3 \cdot 10^8$ m/s, bir cam bloğun içindeki ortalama sürati $2 \cdot 10^8$ m/s'dir. Camın kırılma indisi kaçtır? Kırılma indisi $\frac{4}{3}$ olan suda ışığın sürati kaçtır?

**Çözüm.**

1. Kırılma indisi, boşluktaki süratin ortamdaki sürate oranıdır: $n_{cam} = \frac{3 \cdot 10^8}{2 \cdot 10^8} = 1{,}5$.
2. Su için $v = \frac{c}{n} = \frac{3 \cdot 10^8}{4/3} = 2{,}25 \cdot 10^8$ m/s.
3. İndis büyüdükçe sürat küçülür: ışık camda sudakinden yavaştır.

$$n = \frac{c}{v}$$

Burada $c$ ışığın boşluktaki sürati ($3 \cdot 10^8$ m/s), $v$ ortamdaki ortalama sürati, $n$ ortamın **kırılma indisi** (kırıcılık indisi) dir. İki sürat oranı olduğu için $n$'nin **birimi yoktur**. Işık hiçbir maddede boşluktakinden hızlı gitmediğinden her madde için $n \geq 1$'dir. Havanın indisi $1$'e çok yakındır; sorularda $n_{hava} = 1$ alınır.

| Ortam | Kırılma indisi (yaklaşık) | Işığın sürati (m/s) |
|---|---|---|
| Boşluk, hava | $1$ | $3 \cdot 10^8$ |
| Su | $\frac{4}{3} \approx 1{,}33$ | $2{,}25 \cdot 10^8$ |
| Cam | $1{,}5$ | $2 \cdot 10^8$ |
| Elmas | $2{,}4$ | $1{,}25 \cdot 10^8$ |

İki ortamın süratleri, indislerin **ters** oranıdır: $\frac{v_1}{v_2} = \frac{n_2}{n_1}$.

**Mutlak ve bağıl indis.** Bir maddenin boşluğa (havaya) göre indisine o maddenin **mutlak kırılma indisi** denir; tablodaki değerler mutlak indistir. Işık havadan değil de başka bir ortamdan geliyorsa, ikinci ortamın birinci ortama göre **bağıl kırılma indisi** kullanılır: $n_{2,1} = \frac{n_2}{n_1}$. Örneğin sudan cama geçen ışık için camın suya göre bağıl indisi $\frac{1{,}5}{4/3} = \frac{9}{8}$'dir.

> **Tuzak:** "Çok yoğun ortam" sözünü özkütle sanmak. Optikte çok yoğun ortam, **kırılma indisi büyük** olan ortamdır. Zeytinyağı suda yüzer (özkütlesi sudan küçüktür) ama kırılma indisi yaklaşık $1{,}47$'dir, sudan büyüktür.

| Kırılma indisi $n$ | |
|---|---|
| **Bağlıdır** | Maddenin cinsine |
| | Işığın rengine (çok az; prizma dersinde göreceksin) |
| **Bağlı değildir** | Gelme açısına |
| | Maddenin miktarına, kalınlığına, şekline |
| | Işığın şiddetine (parlaklığına) |

## 3. Kırılma kanunları ve Snell yasası

**Örnek 2.** Havadan kırılma indisi $\sqrt{3}$ olan bir cam yüzeye, normalle $60°$ açı yapacak şekilde bir ışık geliyor. Işık camda normalle kaç derecelik açı yapar? ($\sin 60° = \frac{\sqrt{3}}{2}$, $\sin 30° = \frac{1}{2}$)

**Çözüm.**

1. Açılar **normalden** ölçülür: gelme açısı $i = 60°$.
2. Snell yasası: $n_1 \cdot \sin i = n_2 \cdot \sin r$, yani $1 \cdot \frac{\sqrt{3}}{2} = \sqrt{3} \cdot \sin r$.
3. $\sin r = \frac{1}{2}$, buradan $r = 30°$.
4. $r < i$: ışık az kırıcı ortamdan çok kırıcı ortama geçtiği için **normale yaklaşmıştır**.

![Üstte hava, altta açık mavi cam, aralarında mavi yüzey çizgisi. Kesikli kırmızı normal çizgisi yüzeye dik. Soldan gelen koyu sarı ışın normalle 60 derece yapıyor; camda koyu sarı kırılan ışın normalle 30 derece yapıyor. Gri noktalı çizgi, ışın kırılmasaydı gideceği doğrultuyu gösteriyor.](gorsel/tyt-fizik/10-06-snell.svg "Gelme açısı i ve kırılma açısı r normalden ölçülür. Cama giren ışın normale yaklaşır: i = 60°, r = 30°, n₁ · sin i = n₂ · sin r.")

Bu örneğin arkasında üç kural vardır:

1. Gelen ışın, kırılan ışın ve yüzeyin normali **aynı düzlemdedir**.
2. Aynı iki ortam için $\frac{\sin i}{\sin r}$ oranı **sabittir**. Bu oran ikinci ortamın birinci ortama göre bağıl indisine eşittir. Kısa yazımı **Snell yasasıdır**:

$$n_1 \cdot \sin i = n_2 \cdot \sin r$$

Burada $n_1$ ışığın geldiği ortamın, $n_2$ geçtiği ortamın indisi; $i$ gelme açısı, $r$ kırılma açısıdır. İkisi de **normalle** yapılan açıdır.

3. Işık **tersinir** yol izler: camdan havaya $30°$ ile gelen ışık havaya $60°$ ile çıkar. Aynı yol iki yönde de kullanılabilir.

**Akıl kuralı:** Snell yasası, "$n \cdot \sin(\text{açı})$ her ortamda aynıdır" demektir. Bu yüzden indisi **büyük** olan ortamda ışığın normalle yaptığı açı **küçük** olur. Paralel yüzlü birkaç katmandan geçen ışında açıları karşılaştırmak, indisleri sıralamaya yeter.

> **Tuzak:** Açıyı yüzeyden ölçmek. Şekilde ışının **yüzeyle** yaptığı açı verildiyse önce $90°$'den çıkar: yüzeyle $30°$ yapan ışının gelme açısı $60°$'dir.

> **Tuzak:** Açıların kendisini oranlamak. $\frac{n_2}{n_1} = \frac{\sin i}{\sin r}$'dir, $\frac{i}{r}$ değildir. $60°$ ile gelip $30°$ ile kırılan ışında indis $2$ değil, $\sqrt{3}$'tür.

## 4. Normale yaklaşır mı, uzaklaşır mı?

![Yan yana üç küçük çizim; her birinde üstte n1, altta n2 ortamı ve kesikli normal. Birincide ışın yüzeye dik gelip düz devam ediyor. İkincide alt ortam mavi: ışın alt ortamda normale yaklaşıyor. Üçüncüde üst ortam mavi: ışın alt ortamda normalden uzaklaşıyor. Gri noktalı çizgiler ışının kırılmasaydı gideceği yolu gösteriyor.](gorsel/tyt-fizik/10-06-uc-durum.svg "Mavi renkli ortam, indisi büyük olandır. Dik gelen ışın kırılmaz; çok kırıcı ortama giren ışın normale yaklaşır, az kırıcı ortama çıkan ışın normalden uzaklaşır.")

| | Az kırıcıdan çok kırıcıya ($n_1 < n_2$) | Çok kırıcıdan az kırıcıya ($n_1 > n_2$) |
|---|---|---|
| Örnek | Havadan suya, sudan cama | Sudan havaya, camdan suya |
| Işının yönü | Normale **yaklaşır** ($r < i$) | Normalden **uzaklaşır** ($r > i$) |
| Sürat | Azalır | Artar |
| Dalga boyu | Kısalır | Uzar |
| Frekans | Değişmez | Değişmez |
| Karşı ortama geçer mi? | **Her zaman** geçer | Gelme açısı büyükse geçemeyebilir (sonraki ders) |

Az kırıcıdan çok kırıcıya giden ışının bir kısmı yüzeyden yansısa da hiçbir zaman tamamı yansımaz; ışık her gelme açısında karşı ortama geçer. Ters yönde durum farklıdır; bunu "Tam Yansıma ve Sınır Açısı" dersinde göreceksin.

## 5. Ne değişir, ne değişmez?

**Örnek 3.** Havadaki dalga boyu $600$ nm olan bir ışık, kırılma indisi $1{,}5$ olan cama giriyor. Camdaki dalga boyu kaç nm olur? Frekansı değişir mi?

**Çözüm.**

1. Frekansı **kaynak** belirler: ışığı yayan lamba ya da lazer ne kadar sık titreşiyorsa ışık her ortamda o frekansla titreşir. Havadaki frekans $f = \frac{c}{\lambda} = \frac{3 \cdot 10^8}{600 \cdot 10^{-9}} = 5 \cdot 10^{14}$ Hz'dir; camda da aynıdır.
2. Dalga boyu $\lambda = \frac{v}{f}$'dir. Frekans sabit, sürat $1{,}5$ kat azalır; dalga boyu da $1{,}5$ kat kısalır: $\lambda_{cam} = \frac{600}{1{,}5} = 400$ nm.

$$\lambda = \frac{v}{f} \qquad \Rightarrow \qquad \frac{\lambda_1}{\lambda_2} = \frac{v_1}{v_2} = \frac{n_2}{n_1}$$

| Ortam değiştiren ışığın | Değişir mi? | Neden? |
|---|---|---|
| Sürati | Evet | Her maddenin indisi farklı: $v = \frac{c}{n}$ |
| Dalga boyu | Evet | Frekans sabit, sürat değişiyor: $\lambda = \frac{v}{f}$ |
| Doğrultusu | Eğik gelirse evet, dik gelirse hayır | Cephenin bir ucu önce yavaşlar |
| Frekansı | **Hayır** | Yalnızca kaynağa bağlıdır |
| Rengi | **Hayır** | Gördüğümüz renk frekansa bağlıdır; suya giren kırmızı ışık kırmızı kalır |

| Kırılma açısı $r$ | |
|---|---|
| **Bağlıdır** | Gelme açısına ($i$ büyürse $r$ de büyür) |
| | İki ortamın indislerine ($n_1$, $n_2$) |
| **Bağlı değildir** | Işığın şiddetine |
| | Ortamın kalınlığına (kalın ya da ince cam aynı açıyı verir) |

## ÖSYM tuzakları

> **Açıyı yüzeyden okumak.** Gelme ve kırılma açıları her zaman **normalle** yapılan açılardır. Şekildeki açı yüzeyle verilmişse $90°$'den çıkar.

> **Büyük açıyı büyük indis sanmak.** Işık hangi ortamda normalle **küçük** açı yapıyorsa o ortamın indisi **büyük**, ışığın sürati **küçüktür**.

> **Frekansı ya da rengi değiştirmek.** Ortam değiştiren ışığın sürati ve dalga boyu değişir; frekansı ve rengi değişmez.

> **Süratleri indisle doğru orantılı kurmak.** $\frac{v_1}{v_2} = \frac{n_2}{n_1}$: indis büyükse sürat küçüktür. Oranı ters çevirme.

> **Dik gelen ışıkta "hiçbir şey değişmez" demek.** Dik gelen ışık yön değiştirmez ama sürati ve dalga boyu yine değişir.

> **"Yoğun" sözünü özkütle sanmak.** Optikte çok yoğun ortam indisi büyük ortamdır; özkütlesi küçük bir sıvının indisi sudan büyük olabilir.

## Kendini dene

### Soru 1
Bir dalga leğeninde derin bölgeden sığ bölgeye eğik olarak geçen su dalgasının davranışı, ışığın aşağıdaki geçişlerinden hangisine benzer?

A) Sudan havaya
B) Camdan havaya
C) Havadan suya
D) Camdan suya
E) Elmastan cama

**Cevap:** C
**Çözüm:** Sığ bölgeye geçen su dalgası yavaşlar ve dalga boyu kısalır. Işıkta bunun karşılığı, ışığın yavaşladığı geçiştir: az kırıcı ortamdan çok kırıcı ortama. Seçeneklerde yalnızca havadan suya geçişte indis büyür ($1 \to \frac{4}{3}$). A, B, D ve E'de ışık indisi daha küçük ortama geçer ve hızlanır; bu, sığdan derine geçen su dalgasına benzer.

### Soru 2
Işık, mutlak kırılma indisi $1{,}6$ olan X ortamından mutlak kırılma indisi $2{,}0$ olan Y ortamına geçiyor.

Buna göre Y ortamının X ortamına göre bağıl kırılma indisi kaçtır?

A) $0{,}8$
B) $1{,}25$
C) $2{,}0$
D) $3{,}2$
E) $3{,}6$

**Cevap:** B
**Çözüm:** İkinci ortamın birinci ortama göre bağıl kırılma indisi $n_{Y,X} = \frac{n_Y}{n_X}$'dir. Buradan $n_{Y,X} = \frac{2{,}0}{1{,}6} = 1{,}25$ bulunur. A, oranı ters kurarak $\frac{n_X}{n_Y} = 0{,}8$ yazar. C, yalnızca Y'nin mutlak indisini alır; D indisleri çarpar ($3{,}2$), E ise toplar ($3{,}6$).

### Soru 3
Işığın kırılması ve kırılma indisiyle ilgili,

I. Bir maddenin kırılma indisi, üzerine gönderilen ışığın gelme açısına ve ışığın şiddetine bağlı değildir.
II. Özkütlesi sudan küçük olan bir saydam sıvının kırılma indisi de mutlaka sudan küçüktür.
III. Işık kırılmada tersinir yol izler; bir ortamdan öbürüne hangi yolu izleyerek geçmişse ters yönde de aynı yolu izler.

yargılarından hangileri doğrudur?

A) Yalnız I
B) Yalnız II
C) I ve II
D) I ve III
E) I, II ve III

**Cevap:** D
**Çözüm:** Kırılma indisi maddenin cinsine ve ışığın rengine bağlıdır; gelme açısına ya da ışığın şiddetine bağlı değildir (I doğru). Optikte "çok yoğun ortam" özkütlesi değil kırılma indisi büyük ortam demektir; örneğin zeytinyağı suda yüzmesine karşın kırılma indisi sudan büyüktür (II yanlış). Kırılmada ışık tersinir yol izler; ikinci ortamdan aynı açıyla geri gönderilen ışın birinci ortama eski geliş doğrultusundan çıkar (III doğru). C ve E, optik yoğunluğu özkütleyle karıştırır; A ise ışığın tersinirliğini gözden kaçırır.

## Özet kartı

- **Kırılma:** ışığın bir saydam ortamdan diğerine geçerken sürati değiştiği için doğrultusunu değiştirmesi. Yüzeye dik gelen ışık kırılmaz, ama sürati değişir.
- **Kırılma indisi:** $n = \frac{c}{v}$, birimsiz, $n \geq 1$; $n_{hava} = 1$, $n_{su} = \frac{4}{3}$, $n_{cam} = 1{,}5$. İndis büyükse sürat küçük: $\frac{v_1}{v_2} = \frac{n_2}{n_1}$.
- **Snell yasası:** $n_1 \cdot \sin i = n_2 \cdot \sin r$; açılar **normalden** ölçülür. İndisi büyük ortamda açı küçüktür.
- Az kırıcıdan çok kırıcıya: normale **yaklaşır**, sürat ve dalga boyu azalır, ışık her zaman karşıya geçer. Tersi: normalden **uzaklaşır**.
- Ortam değişince **frekans ve renk değişmez**; sürat ve dalga boyu değişir.
- Işık **tersinir** yol izler; gelen ışın, kırılan ışın ve normal aynı düzlemdedir.

## Sonraki adım

Alıştırmaya geç (aşağıdaki düğme). 12 soruda kırılma indisini süratten bulmayı, Snell yasasıyla açı hesaplamayı, katmanlı ortamlarda indis sıralamayı ve bir deney grafiğinden süratleri karşılaştırmayı çalışacaksın. Her soruda önce açıların normalden ölçüldüğünden emin ol. Sonraki derste, çok kırıcı ortamdan çıkan ışığın neden bazen hiç dışarı çıkamadığını (tam yansıma) göreceksin.
