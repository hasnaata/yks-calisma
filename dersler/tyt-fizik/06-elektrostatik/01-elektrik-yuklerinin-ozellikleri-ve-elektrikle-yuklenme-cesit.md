---
baslik: Elektrik Yüklerinin Özellikleri ve Elektrikle Yüklenme Çeşitleri
ders: tyt-fizik
sure: 25 dk
kaynak: "MEBİ Konu Özeti 6f9c188977"
guncelleme: 2026-12-13
---
# Elektrik Yüklerinin Özellikleri ve Elektrikle Yüklenme Çeşitleri

<div class="giris" dir="rtl" lang="ar">

**الدرس ده عن إيه؟** ليه البالونة بتلزق في الحيطة بعد ما تحكها في شعرك، وليه المشط بيشد حتت الورق الصغيرة؟

- هتعرف الشحنة الكهربية (elektrik yükü) وإن اللي بيتنقل دايمًا هو الإلكترونات (elektron) مش البروتونات.
- هتتعلم التلات طرق للشحن: بالدلك (sürtünme)، باللمس (dokunma)، وبالتأثير (etki).
- هتعرف الكشاف الكهربي (elektroskop) بيشتغل إزاي، وورقه بيفتح ويقفل ليه.

**ليه مهم؟** أسئلة الكهربية الساكنة في TYT فهم أكتر من حسابات، وأغلبها عن طرق الشحن والكشاف.

الدرس ٢٥ دقيقة، ركّز فيه وهتلاقيه سهل.

</div>

**Bu dersin sonunda:** bir cismin nasıl ve hangi işaretle yüklendiğini elektron alışverişiyle açıklayabilecek, dokunan iletken kürelerin son yüklerini hesaplayabilecek ve elektroskop yapraklarının neden açılıp kapandığını söyleyebileceksin.

> **TYT'de yeri:** Üç kalıp gelir: (1) sürtünme, dokunma ve etki ile yüklenme üzerine "hangileri doğrudur?" (I-II-III) soruları, (2) dokunan kürelerin son yükü ya da elektron geçişinin yönü, (3) elektroskoba cisim yaklaştırılınca ya da dokundurulunca yaprakların ne yapacağı.

## Önce hatırla

<details><summary>Geçen dersten: Perçinli K–L şeridinde $\lambda_K > \lambda_L$'dir. Şerit ısıtılınca hangi metal bükülmenin dış tarafında kalır?</summary>
Isıtınca K daha çok uzar; daha uzun kalan metal yayın <b>dış</b> tarafına geçer. Soğutunca K daha çok kısalır ve <b>iç</b> tarafa geçer. Bugün de "hangisi daha çok?" sorusunu soracaksın, ama bu kez uzama değil, <b>elektron</b> sayısı için.
</details>

<details><summary>Geçen dersten: Isıtılan bir cismin kütlesi ve özkütlesi nasıl değişir?</summary>
Kütle <b>değişmez</b>, hacim artar, özkütle <b>azalır</b>. Genleşmede madde eklenmez; tanecikler yalnızca birbirinden uzaklaşır. Bugünkü derste de benzer bir korunum göreceksin: elektriklenmede yük yoktan var olmaz, yalnızca bir cisimden ötekine geçer; <b>toplam yük korunur</b>.
</details>

## 1. Elektrik yükü nereden gelir?

Kazağını çıkarırken çıtırtı duyarsın, karanlıkta küçük kıvılcımlar görürsün. Kazakla gömleğin arasında **elektron** el değiştirmiştir. Durgun (hareketsiz) yüklerin ve aralarındaki kuvvetlerin incelendiği bu alana **elektrostatik** denir.

Her atomda üç temel tanecik vardır:

| Tanecik | Yeri | Yükü | Hareket edebilir mi? |
|---|---|---|---|
| Proton | Çekirdek | $+e$ | Hayır, çekirdeğe bağlıdır |
| Nötron | Çekirdek | $0$ (yüksüz) | Hayır |
| Elektron | Çekirdeğin çevresi | $-e$ | Evet, cisimden cisme geçebilir |

Proton elektrondan yaklaşık 1800 kat ağırdır, ama yüklerinin **büyüklüğü eşittir**, işaretleri zıttır. Bilinen en küçük yük bir elektronun yüküdür; buna **elemanter yük** denir:

$$e = 1{,}6 \cdot 10^{-19}\ \text{C}$$

Yükün birimi **coulomb** (C)'dur. Nötr bir cisimde proton ve elektron sayısı eşittir. Cisim elektron **kaybederse pozitif**, elektron **kazanırsa negatif** yüklenir.

**Örnek 1.** Nötr bir cisim $2{,}5 \cdot 10^{13}$ tane elektron kaybediyor. Cismin yükü kaç coulomb olur?

**Çözüm.**

1. Elektron kaybeden cisimde proton fazlalığı oluşur, yük **pozitiftir**.
2. $q = N \cdot e = 2{,}5 \cdot 10^{13} \cdot 1{,}6 \cdot 10^{-19} = 4 \cdot 10^{-6}$ C.
3. Cismin yükü $+4 \cdot 10^{-6}$ C'dur.

**Kural.** Her cismin yükü elemanter yükün **tam sayı katıdır**:

$$q = N \cdot e$$

- $q$: cismin net yükü (C), $N$: fazla ya da eksik elektron sayısı (tam sayı), $e$: elemanter yük ($1{,}6 \cdot 10^{-19}$ C)
- Bu yüzden $2{,}4 \cdot 10^{-19}$ C gibi bir yük olamaz: $1{,}5$ elektron diye bir şey yoktur.

> **Tuzak:** "Pozitif yüklenen cisim proton kazanmıştır" demek. Protonlar çekirdekte kalır. Pozitif yüklenmek, **elektron kaybetmek** demektir.

## 2. Yükler birbirini nasıl etkiler?

Saçına sürttüğün iki balonu iplerle yan yana asarsan birbirinden uzaklaşırlar. Balonlardan birini saçına yaklaştırırsan saç telleri balona doğru uzanır.

![Beş satır küre çifti. İki negatif küre birbirini iter, iki pozitif küre birbirini iter, pozitif ile negatif küre birbirini çeker, pozitif küre ile nötr küre birbirini çeker, iki nötr küre arasında etki yoktur.](gorsel/tyt-fizik/06-01-etkilesim.svg "Aynı işaret iter, zıt işaret çeker. Yüklü cisim nötr cismi de çeker, ama iki nötr cisim birbirini etkilemez.")

| Cisimler | Etkileşim |
|---|---|
| Aynı işaretli iki yüklü cisim | İter |
| Zıt işaretli iki yüklü cisim | Çeker |
| Yüklü cisim ile nötr cisim | Çeker (nedenini 5. bölümde göreceksin) |
| İki nötr cisim | Elektriksel etki yok |

> **Tuzak:** "Çekiyorsa kesinlikle zıt yüklüdür" demek. Çekme, cisimlerden birinin **nötr** olmasıyla da olur. Ama **itme** yalnızca iki cisim de aynı işaretle yüklüyse olur; bu yüzden yük işaretini kesin olarak itme gösterir.

## 3. Elektriklenme ve yükün korunumu

Bir cismin elektron alıp vermesiyle yük dengesinin bozulmasına **elektriklenme** denir. Bütün elektriklenme olaylarında iki kural geçerlidir:

- **Hareket eden yalnızca elektronlardır.** Protonlar yer değiştirmez.
- **Toplam yük korunur.** Bir cismin kazandığı elektronu bir başka cisim kaybetmiştir; sistemdeki toplam yük değişmez.

Şimdi üç elektriklenme yolunu sırayla göreceksin.

## 4. Sürtünme ile elektriklenme

Ebonit (sert kauçuk) bir çubuğu yün kumaşa sürtersin. Başlangıçta ikisi de nötrdür. Sürtünme sırasında yünden ebonite elektron geçer: **ebonit negatif, yün pozitif** yüklenir. Cam çubuğu ipek kumaşa sürttüğünde ise elektronlar camdan ipeğe geçer: **cam pozitif, ipek negatif** yüklenir.

| Sürtünen cisimler | Elektron nereden nereye? | Sonuç |
|---|---|---|
| Ebonit – yün | Yünden ebonite | Ebonit $-$, yün $+$ |
| Cam – ipek | Camdan ipeğe | Cam $+$, ipek $-$ |
| Plastik tarak – saç | Saçtan tarağa | Tarak $-$, saç $+$ |

**Kural.** Başlangıçta nötr olan iki cisim birbirine sürtülünce:

- **zıt işaretli** ve **eşit miktarda** yükle yüklenir (toplam yük önce 0 idi, yine 0'dır),
- hangisinin elektron alacağını maddelerin **cinsi** belirler,
- cisimlerin büyüklüğü sonucu değiştirmez: küçük bir çubuk büyük bir kumaşa sürtülse de yük miktarları eşittir.

Sürtünmeyle en kolay yalıtkanlar yüklenir (yük, sürtülen yerde kalır). Metal bir çubuk ancak yalıtkan bir saptan tutulursa yüklü kalabilir; elle tutulursa yük vücut üzerinden kaçar.

> **Tuzak:** "Kumaş çubuktan büyük olduğu için daha çok yük alır" demek. Kaç elektron geçtiyse, biri o kadar kazanır, öteki o kadar kaybeder: miktarlar daima eşittir.

## 5. Dokunma ile elektriklenme

İki iletken küre birbirine dokunduğunda elektronlar iletkenler arasında serbestçe dolaşır. Dokunmadan önceki **toplam yük**, dokunma sırasında iki küreye paylaştırılır.

**Örnek 2.** Özdeş K ve L kürelerinin yükleri $+8q$ ve $-4q$'dur. Küreler birbirine dokundurulup ayrılıyor. Son yükler ne olur, elektronlar hangi yöne geçer?

**Çözüm.**

1. Toplam yük: $+8q + (-4q) = +4q$. Bu miktar korunur.
2. Küreler özdeş olduğu için yükü eşit paylaşır: $q'_K = q'_L = \frac{+4q}{2} = +2q$.
3. L'nin yükü $-4q$'dan $+2q$'ya çıktı: L elektron **kaybetti**. K'nin yükü $+8q$'dan $+2q$'ya indi: K elektron **kazandı**. Elektronlar **L'den K'ye** geçti; pozitif yük hareket etmedi.

**Örnek 3.** Yarıçapı $r$ olan K küresinin yükü $-6q$, yarıçapı $2r$ olan L küresinin yükü $+12q$'dur. Küreler dokundurulup ayrılıyor. Son yükler nedir?

**Çözüm.**

1. Toplam yük: $-6q + 12q = +6q$. Toplam yarıçap: $r + 2r = 3r$.
2. Yarıçap başına düşen yük: $\frac{6q}{3r} = \frac{2q}{r}$.
3. $q'_K = \frac{2q}{r} \cdot r = +2q$, $\quad q'_L = \frac{2q}{r} \cdot 2r = +4q$. Kontrol: $2q + 4q = 6q$.

![İki küre, yalıtkan ayaklar üzerinde. Önce K (yarıçap r) −6q, L (yarıçap 2r) +12q. Dokunup ayrıldıktan sonra K +2q, L +4q.](gorsel/tyt-fizik/06-01-dokunma.svg "Toplam +6q korundu ve yarıçapla orantılı paylaşıldı: büyük küre iki kat yük aldı. İkisi de toplamın işaretini taşıyor.")

**Kural.**

$$q_{toplam} = q_1 + q_2 + \dots \qquad q'_1 = \frac{q_{toplam}}{r_{toplam}} \cdot r_1$$

- $q'_1$: 1. kürenin son yükü, $r_1$: 1. kürenin yarıçapı, $r_{toplam}$: dokunan bütün kürelerin yarıçapları toplamı.
- Küreler özdeşse toplam yük **eşit** paylaşılır. Üç ya da daha çok küre aynı anda dokunursa da aynı yol izlenir.
- Dokunmadan sonra bütün küreler **toplam yükün işaretiyle** yüklenir. Toplam yük sıfırsa hepsi **nötr** olur.

| Dokunmada son yük neye bağlıdır? | Neye bağlı değildir? |
|---|---|
| Dokunan kürelerin toplam yüküne | Toplamın kürelere ilk başta nasıl dağıldığına |
| Kürelerin yarıçaplarına (büyüklüğüne) | Kürelerin hangi metalden yapıldığına |

> **Tuzak:** Farklı büyüklükteki küreler için toplam yükü ikiye bölmek. Eşit paylaşım yalnızca **özdeş** kürelerde olur; büyük küre daha çok yük alır.

## 6. Etki ile elektriklenme

Pozitif yüklü bir küreyi, yalıtkan ayak üzerindeki nötr bir metal çubuğa **dokundurmadan** yaklaştırırsın. Çubuktaki serbest elektronlar pozitif küreye çekilir ve yakın uçta toplanır. Elektron eksilen uzak uç pozitif kalır.

![Üstte pozitif yüklü küre, nötr iletken çubuğa yaklaştırılmış: yakın uçta eksi, uzak uçta artı yükler. Altta negatif yüklü çubuk birbirine değen X ve Y kürelerine yaklaştırılmış: yakın X kürede artı, uzak Y kürede eksi yükler. Küreler ayrılırsa X artı, Y eksi yüklü kalır ve miktarlar eşittir.](gorsel/tyt-fizik/06-01-etki.svg "Yakın uçta zıt, uzak uçta aynı işaretli yük toplanır. Dokunan iki küre çubuk yanındayken ayrılırsa eşit ve zıt yüklenir; kürelerin büyüklüğü fark etmez.")

**Kural.**

- Yüklü cisme **yakın uçta zıt**, **uzak uçta aynı** işaretli yük toplanır. İki uçtaki yük miktarları **eşittir**; cismin toplam yükü **sıfır** kalır.
- Yüklü cisim uzaklaştırılırsa elektronlar eski yerlerine döner, cisim yeniden düzgün nötr olur.
- Birbirine değen iki nötr iletken küre, yüklü çubuk **yanındayken ayrılırsa** küreler **eşit miktarda ve zıt işaretli** yüklenir. Kürelerin yarıçapı farklı olsa da miktarlar eşittir. Çubuk kürelere dokunmadığı için çubuğun yükü değişmez.

**Yalıtkanlarda kutuplanma.** Yalıtkanda serbest elektron yoktur, ama yüklü bir cisim yaklaşınca atom ve moleküllerin artı ve eksi kısımları hafifçe yön değiştirir: yüzey **kutuplanır**. Saçına sürttüğün tarak negatiftir; nötr kâğıt parçalarına yaklaşınca kâğıdın tarağa yakın yüzünde artı, uzak yüzünde eksi kısım oluşur. Yakın taraftaki çekim, uzak taraftaki itmeden **daha güçlüdür** (yük daha yakındır); kâğıt tarağa doğru gelir. Saçına sürttüğün balon da duvarı aynı yolla kutuplar ve duvara yapışır.

Bu yüzden yüklü bir cisim nötr bir cismi **çeker**, ama nötr cisim yük kazanmış değildir; toplam yükü hâlâ sıfırdır.

| | Sürtünme | Dokunma | Etki |
|---|---|---|---|
| Temas var mı? | Var (sürtme) | Var (değme) | **Yok** |
| Hangi cisimler? | Genelde yalıtkanlar | İletkenler | İletken ve yalıtkan |
| Son yük işaretleri | Birbirine **zıt** | Hepsi **aynı** (ya da nötr) | Yakın uç zıt, uzak uç aynı |
| Yük miktarları | Eşit | Yarıçapla orantılı | Yakın ve uzak uçta eşit |
| Cisimlerin toplam yükü değişir mi? | Değişir | Değişir | **Değişmez** |

> **Tuzak:** "Duvar balonu çektiğine göre duvar yüklüdür" demek. Duvar kutuplanmıştır, ama **net yükü sıfırdır**.

## 7. Elektroskop

Bir cismin yüklü olup olmadığını, yüklüyse işaretini anlamak ve yük miktarlarını karşılaştırmak için **elektroskop** kullanılır. Metal topuz, metal çubuk ve ucundaki iki ince metal yaprak birbirine bağlıdır; çubuk, cam kaptan yalıtkan bir tıpayla ayrılır.

![Elektroskobun parçaları: metal topuz, yalıtkan tıpa, koruyucu cam, metal çubuk ve iletken yapraklar. Solda nötr elektroskobun yaprakları kapalı, sağda yüklü elektroskobun yaprakları α açısıyla açık.](gorsel/tyt-fizik/06-01-elektroskop.svg "Yapraklar aynı işaretle yüklenince birbirini iter ve açılır. Yük miktarı arttıkça α açısı büyür.")

**Nötr elektroskop.**

- Topuza yüklü bir cisim **dokundurulursa** elektroskop o cisimle aynı işarette yüklenir, yapraklar açılır. Bu, cismin yüklü olduğunu gösterir ama işaretini söylemez.
- Topuza pozitif bir çubuk **yaklaştırılırsa** yapraklardaki elektronlar topuza çekilir: topuz $-$, yapraklar $+$ olur, yapraklar açılır. Negatif çubuk yaklaştırılırsa elektronlar yapraklara itilir: topuz $+$, yapraklar $-$ olur, yapraklar yine açılır. Çubuk uzaklaşınca elektroskop yine nötrdür, yapraklar kapanır.

**Yüklü elektroskoba dokundurma.** Çubuk ile elektroskobun yük alabilme kapasiteleri eşit olsun; dokunmadan sonra toplam yük ikisine eşit paylaşılır ($q_{ç}$: çubuğun yükü, $q_E$: elektroskobun yükü).

| Yük işaretleri | Yük miktarları | Yapraklar |
|---|---|---|
| Aynı | $q_{ç} = q_E$ | Değişmez |
| Aynı | $q_{ç} > q_E$ | Daha çok açılır |
| Aynı | $q_{ç} < q_E$ | Biraz kapanır |
| Zıt | $q_{ç} < q_E$ | Biraz kapanır |
| Zıt | $q_{ç} = q_E$ | Tamamen kapanır |
| Zıt | $q_{ç} > q_E$ | Önce tamamen kapanır, sonra açılır |

Nötr bir iletken dokundurulursa da elektroskobun yükü paylaşılır ve yapraklar biraz kapanır.

**Yüklü elektroskoba yaklaştırma** (dokunma yok, elektroskobun toplam yükü değişmez):

- Cisim elektroskopla **aynı** işaretliyse yapraklar **daha çok açılır**. Yapraklar açılıyorsa cismin işareti kesin olarak bellidir.
- Cisim **zıt** işaretliyse yapraklar kapanır; cismin yükü büyükse yapraklar tamamen kapanıp yeniden **açılabilir** (bu kez yapraklarda zıt işaretli yük vardır).
- **Nötr** bir cisim yaklaştırılırsa da yapraklar biraz kapanabilir.

> **Tuzak:** "Yapraklar biraz kapandı, demek ki cisim zıt yüklüdür" demek. Zıt yüklü bir cisim, nötr bir cisim, hatta dokunmada daha az yüklü aynı işaretli bir cisim de yaprakları biraz kapatır. Kesin bilgiyi **daha çok açılma** ya da **kapanıp yeniden açılma** verir.

## ÖSYM tuzakları

> **Protonu hareket ettirmek.** Bütün elektriklenme olaylarında yalnızca elektronlar yer değiştirir. "Pozitif yük geçti" cümlesi yanlıştır.

> **Sürtünmede büyüklüğe bakmak.** Sürtünen nötr cisimler her zaman eşit miktarda, zıt işaretli yüklenir.

> **Farklı yarıçaplı kürelerde yükü eşit bölmek.** Toplam yük yarıçapla orantılı paylaşılır; eşit paylaşım yalnızca özdeş kürelerde olur.

> **Dokunmadan sonra zıt işaret beklemek.** Dokunan iletkenlerin hepsi toplamın işaretini alır ya da nötr olur.

> **Etki ile cismin yük kazandığını sanmak.** Etkide temas yoktur; cismin toplam yükü sıfır kalır. Ancak dokunan iki cisim çubuk yanındayken ayrılırsa her biri eşit ve zıt yük taşır.

> **Çekmeyi zıt yük kanıtı saymak.** Yüklü cisim nötr cismi de çeker. Kesin kanıt itmedir.

## Kendini dene

### Soru 1
Elektrik yükü ve atomu oluşturan taneciklerle ilgili aşağıdaki ifadelerden hangisi **yanlıştır**?

A) Bir proton ile bir elektronun yük büyüklükleri birbirine eşittir.
B) Pozitif yüklü bir cisim, nötr hâline göre proton kazanmıştır.
C) Nötr bir cisimde proton sayısı elektron sayısına eşittir.
D) Nötron, atom çekirdeğinde bulunan yüksüz bir taneciktir.
E) Cisimler arasında yük aktarımı elektron hareketiyle gerçekleşir.

**Cevap:** B
**Çözüm:** Protonlar atom çekirdeğine bağlıdır ve cisimler arasında hareket etmez; bir cismin pozitif yüklenmesi proton kazanması değil, **elektron kaybetmesi** demektir. Proton ve elektronun yük büyüklükleri eşittir ($e = 1{,}6 \cdot 10^{-19}\text{ C}$), nötr cisimde sayıları eşittir, nötron yüksüzdür ve yük alışverişi elektronlarla olur (A, C, D ve E doğru).

### Soru 2
Saçına sürttüğün plastik bir tarağı masadaki küçük, nötr kâğıt parçalarına yaklaştırınca kâğıtlar tarağa doğru sıçrıyor. Buna göre,

I. Tarak, saçla sürtünme sonucu yüklenmiştir.
II. Kâğıt parçaları taraktan elektron alarak yüklenmiştir.
III. Kâğıdın tarağa yakın yüzünde, tarağın yüküyle zıt işaretli yük toplanmıştır.

yargılarından hangileri doğrudur?

A) Yalnız I
B) Yalnız II
C) I ve II
D) I ve III
E) II ve III

**Cevap:** D
**Çözüm:** Tarak saçla sürtünerek yüklenmiştir (I doğru). Tarak kâğıda dokunmadan çekiyor: bu etki ile kutuplanmadır. Kâğıdın tarağa yakın yüzünde zıt işaretli kısım toplanır ve yakın taraftaki çekim, uzak taraftaki itmeden güçlü olduğu için kâğıt gelir (III doğru). Temas olmadığından yük alışverişi yoktur; kâğıdın net yükü sıfırdır (II yanlış). II'yi içeren seçenekler, çekmenin ancak yük aktarılınca olacağını sanmaktan gelir.

### Soru 3
Bir öğrenci, nötr bir elektroskobun topuzuna yükünün işareti bilinmeyen iletken bir çubuğu dokundurup ayırıyor ve elektroskobun yapraklarının açıldığını gözlemliyor.

Öğrenci yalnızca bu gözleme dayanarak,

I. Çubuk başlangıçta elektrikle yüklüdür.
II. Elektroskop, çubukla aynı işaretli yükle yüklenmiştir.
III. Çubuk başlangıçta pozitif yüklüdür.

yargılarından hangilerine **kesinlikle** ulaşabilir?

A) Yalnız I
B) Yalnız II
C) I ve II
D) II ve III
E) I, II ve III

**Cevap:** C
**Çözüm:** Nötr elektroskobun yapraklarının açılması için çubuğun başlangıçta yüklü olması gerekir (I kesin). Dokunma ile elektriklenmede toplam yük paylaşılır ve elektroskop çubukla aynı işarette yüklenir (II kesin). Ancak çubuk pozitif de negatif de olsa yapraklar aynı şekilde açılacağından çubuğun yük işareti bu deneyle belirlenemez (III kesin değil). E'yi seçen, nötr elektroskobun yük işaretini de gösterdiğini sanmıştır.

## Özet kartı

- Yük, elektron alışverişiyle oluşur: elektron kaybeden $+$, kazanan $-$ yüklenir. Protonlar hareket etmez. $q = N \cdot e$, $e = 1{,}6 \cdot 10^{-19}$ C.
- Aynı işaret iter, zıt işaret çeker; yüklü cisim nötr cismi de çeker. İki nötr cisim etkileşmez.
- Bütün elektriklenmelerde toplam yük korunur.
- Sürtünme: nötr cisimler eşit miktarda, zıt işaretli yüklenir (ebonit $-$/yün $+$, cam $+$/ipek $-$).
- Dokunma: toplam yük yarıçapla orantılı paylaşılır (özdeşse eşit); hepsi toplamın işaretini alır ya da nötr olur.
- Etki: temas yok, yakın uç zıt, uzak uç aynı. Elektroskopta kesin bilgiyi "daha çok açılma" ya da "kapanıp yeniden açılma" verir.

## Sonraki adım

Alıştırmaya geç (aşağıdaki düğme). Önce bölüm 5'teki dokunma hesaplarını kâğıt üzerinde yeniden yap; sonra elektroskop tablosunu kapatıp altı satırı kendin söyle. Sonraki ders: **İletken ve Yalıtkanlarda Yük Dağılımı**. Orada yükün bir iletkenin neresinde toplandığını ve yalıtkanda neden yerinde kaldığını göreceksin.
