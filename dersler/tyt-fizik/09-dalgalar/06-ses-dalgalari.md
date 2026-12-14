---
baslik: Ses Dalgaları
ders: tyt-fizik
sure: 25 dk
kaynak: "MEBİ Konu Özeti 6c0b3846d2"
guncelleme: 2026-12-13
---
# Ses Dalgaları

<div class="giris" dir="rtl" lang="ar">

**الدرس ده عن إيه؟** عن موجات الصوت (ses dalgaları): بتتكوّن إزاي، وبتمشي في الهوا والمية والحديد بسرعات مختلفة ليه، وليه مفيش صوت في الفراغ.

- هتعرف الفرق بين حدّة الصوت (sesin yüksekliği) اللي بيحددها التردد (frekans)، وشدة الصوت (sesin şiddeti) اللي بتحددها السعة (genlik).
- هتفهم نوع الصوت (tını) اللي بيخليك تفرق الكمان عن البيانو، والرنين (rezonans).
- هتحسب المسافة من الصدى (yankı) زي ما جهاز السونار (sonar) بيعمل.

**ليه مهم؟** في TYT بييجي سؤال جمل "صح ولا غلط" عن الحاجات دي، أو حساب بسيط للصدى؛ والغلطة المشهورة إنك تخلط بين الصوت العالي والصوت الحاد.

الدرس ٢٥ دقيقة، وهتلاقي إن الصوت حواليك في كل حتة.

</div>

**Bu dersin sonunda:** bir sesin hızını, yüksekliğini ve şiddetini neyin belirlediğini söyleyebilecek ve yankı süresinden bir engelin uzaklığını hesaplayabileceksin.

> **TYT'de yeri:** Üç kalıp gelir: (1) "Sesin süratini / frekansını / şiddetini hangileri değiştirir?" diye soran I-II-III yargıları, (2) osiloskop görüntüsü, telli çalgı ya da su dolu şişe gibi bir durumdan sesin ince-kalın ya da şiddetli-zayıf oluşunu karşılaştırma, (3) yankı veya sonar süresinden uzaklık hesabı.

## Önce hatırla

<details><summary>Geçen dersten: Bir dalga leğeninde sabit frekanslı dalgalar derin bölgeden sığ bölgeye geçiyor. Hız, dalga boyu ve frekans nasıl değişir?</summary>
Hız <b>azalır</b>, dalga boyu <b>küçülür</b>, frekans <b>değişmez</b>. Frekansı kaynak belirler; hızı ortam (su dalgasında derinlik) belirler; $\lambda = v/f$ olduğu için hızla birlikte dalga boyu da küçülür. Bugün aynı kuralı ses için göreceksin: ses havadan suya geçince frekansı aynı kalır, hızı ve dalga boyu değişir.
</details>

<details><summary>Geçen dersten: Su dalgası derin bölgeden sığ bölgeye eğik geçerken normale yaklaşır mı, uzaklaşır mı?</summary>
Sığ bölgede yavaşladığı için <b>normale yaklaşır</b> ($r < i$). Sınıra dik gelirse yönü değişmez, ama hızı ve dalga boyu yine küçülür.
</details>

## 1. Ses nasıl oluşur, nasıl yayılır?

Bir davula vurduğunda davulun derisi hızla ileri geri titreşir. Deri öne gelince önündeki havayı iter, hava tanecikleri birbirine yaklaşır; geri çekilince taneciklerin arası açılır. Her tanecik yanındakine çarpıp ona enerji aktarır ve bu itme zincir gibi kulağına kadar ulaşır. Kulağına hava gelmez, **enerji** gelir: tanecikler yalnızca bulundukları yerde ileri geri titreşir.

![Üstte soldan sağa sıralanmış mavi düşey çizgiler hava taneciklerini gösteriyor; çizgiler bazı yerlerde sık (sıkışma), bazı yerlerde seyrek (seyrelme). İki sıkışma arası λ. Altta yeşil bir eğri sıkışmaların altında tepe (yüksek basınç), seyrelmelerin altında çukur (alçak basınç) yapıyor. En üstte dalganın yayılma yönü sağa, taneciklerin titreşimi ise aynı doğrultuda iki yönlü bir okla gösterilmiş.](gorsel/tyt-fizik/09-06-sikisma-seyrelme.svg "Tanecikler, dalganın ilerlediği doğrultuda ileri geri titreşir. Ardışık iki sıkışma arası bir dalga boyudur.")

- Taneciklerin sıklaştığı bölgeye **sıkışma** denir; burada basınç yüksektir.
- Taneciklerin seyreldiği bölgeye **seyrelme** denir; burada basınç alçaktır.
- Ardışık iki sıkışma (ya da iki seyrelme) arası **dalga boyudur** ($\lambda$).
- Titreşim doğrultusu yayılma doğrultusuna **paralel** olduğu için ses **boyuna dalgadır**.
- Ses, taneciklerin birbirine çarpmasıyla ilerlediği için **mekanik dalgadır** ve bir **ortam** ister. Ses kaynaktan **her yöne** yayılır.

**Fanus deneyi.** Çalan bir çalar saati cam bir fanusa koy, fanusun havasını tulumbayla boşaltmaya başla. Hava azaldıkça dışarıdan duyduğun ses gittikçe zayıflar; hava tamamen boşaltılınca hiç ses duyulmaz. Saat çalmaya devam eder ama titreşimi taşıyacak tanecik kalmamıştır: **ses boşlukta yayılmaz.** Uzayda astronotların telsizle konuşması bu yüzdendir; telsiz sesi değil, boşlukta yayılabilen elektromanyetik dalgaları kullanır.

> **Tuzak:** "Ses dalgasında hava tanecikleri kaynaktan kulağa taşınır" demek. Dalga enerjiyi taşır; tanecikler denge konumları çevresinde ileri geri titreşir, yer değiştirip kulağa gitmez.

## 2. Sesin sürati neye bağlıdır?

Raylara kulağını dayarsan, uzaktaki trenin sesini havadan duymadan çok önce raydan duyarsın. Demir, sesi havadan çok daha hızlı iletir. Ses, tanecikler birbirine çarparak ilerlediği için tanecikleri birbirine **yakın ve sıkı bağlı** olan ortamlarda daha hızlıdır.

![Yatay çubuk grafik: sesin sürati hava 0 °C'de 331, hava 20 °C'de 343, su 25 °C'de 1493, deniz suyu 25 °C'de 1533, demirde 5000 m/s. Hava çubukları mavi (gaz), su çubukları yeşil (sıvı), demir çubuğu sarı (katı).](gorsel/tyt-fizik/09-06-ses-hizlari.svg "Ses genellikle katıda sıvıdan, sıvıda gazdan hızlıdır. Havanın sıcaklığı ve suyun tuzluluğu da sürati artırır.")

Grafikten üç sonuç çıkar:

1. Genel olarak: $v_{\text{katı}} > v_{\text{sıvı}} > v_{\text{gaz}}$.
2. Aynı ortamda **sıcaklık artarsa** ses hızlanır (hava 0 °C'de 331 m/s, 20 °C'de 343 m/s). Sıcakta tanecikler daha hızlı hareket eder ve titreşimi daha çabuk aktarır.
3. Suyun içindeki **tuz miktarı artarsa** ses hızlanır (deniz suyu, tatlı sudan hızlıdır).

| Sesin sürati neye bağlıdır? | Neye bağlı değildir? |
|---|---|
| Ortamın cinsine (katı, sıvı, gaz) | Sesin frekansına (ince ya da kalın oluşuna) |
| Ortamın sıcaklığına | Sesin genliğine ve şiddetine |
| Ortamın tuzluluk gibi diğer özelliklerine | Kaynağın cinsine (davul, keman, insan sesi) |

Yani aynı odada bir aslanın kükremesi ile bir kanaryanın ötüşü kulağına **aynı süratle** gelir. Bu, bütün dalgalar için geçerli olan kuralın ses için hâlidir: **dalganın hızını ortam belirler, kaynak belirlemez.**

**Örnek 1.** Bir diyapazon 500 Hz frekanslı ses çıkarıyor. Ses havada 340 m/s, suda 1500 m/s süratle yayılıyor. Sesin havadaki ve sudaki dalga boyu nedir?

**Çözüm.**

1. Frekans kaynağa bağlıdır; ses havadan suya geçince değişmez: $f = 500$ Hz.
2. Havada: $\lambda = \dfrac{v}{f} = \dfrac{340}{500} = 0{,}68$ m.
3. Suda: $\lambda = \dfrac{1500}{500} = 3$ m.

$$v = \lambda \cdot f$$

Burada $v$ sesin sürati (m/s), $\lambda$ dalga boyu (m), $f$ frekans (Hz, saniyedeki titreşim sayısı). Ses yeni bir ortama geçince **frekans aynı kalır**; hız artarsa dalga boyu da aynı oranda artar.

**Örnek 2.** Şimşeğin ışığını gördükten 4 s sonra gök gürültüsünü duyuyorsun. Sesin havadaki sürati 340 m/s ise şimşek kaç metre uzakta çakmıştır? (Işığın sana ulaşma süresi ihmal edilecek kadar kısadır.)

**Çözüm.** $x = v \cdot t = 340 \cdot 4 = 1360$ m.

> **Tuzak:** "Tiz (ince) ses daha hızlı gider" ya da "şiddetli ses daha hızlı gider" demek. Aynı ortamdaki bütün seslerin sürati aynıdır; frekans artarsa yalnızca dalga boyu kısalır.

## 3. Sesin yüksekliği: ince mi, kalın mı?

Davulun sesi kalın, zurnanın sesi incedir; aslanın sesi kalın, kanaryanın sesi incedir. İnce sesi kalın sesten ayıran özelliğe **sesin yüksekliği** denir ve onu **frekans** belirler.

- Frekansı büyük ses **ince**dir: **tiz** ses.
- Frekansı küçük ses **kalın**dır: **pes** ses.

İnsan kulağı yaklaşık **20 Hz ile 20 000 Hz** arasındaki sesleri duyar. 20 000 Hz'den büyük frekanslı seslere **ultrasonik ses** denir; ultrasonografi cihazı ve yunuslar, yarasalar bu sesleri kullanır.

Frekans **kaynağa** bağlıdır. Ortamı değiştirmek frekansı değiştirmez; sesin yüksekliğini değiştirmek istiyorsan kaynağı değiştirmelisin. Gitar ya da bağlama gibi telli çalgılarda telden çıkan sesin frekansı şunlara bağlıdır:

| Telde yapılan değişiklik (öbür özellikler aynı) | Frekans | Ses |
|---|---|---|
| Teli geren kuvveti artırmak (akort burgusunu sıkmak) | Artar | İncelir |
| Telin titreşen boyunu kısaltmak (parmakla perdeye basmak) | Artar | İncelir |
| Daha kalın (kesit alanı büyük) tel kullanmak | Azalır | Kalınlaşır |
| Telin yapıldığı maddeyi değiştirmek | Değişir | Değişir |

Müzisyen akort yaparken burguyu çevirip teli geren kuvveti ayarlar; böylece telin sesini istediği kadar inceltir ya da kalınlaştırır.

**Su dolu şişeler.** Özdeş şişelere farklı miktarda su koy.

- Şişelere metal bir çubukla **vurursan** şişe ile içindeki su birlikte titreşir. Su arttıkça titreşen kütle artar, titreşim yavaşlar: **su arttıkça ses kalınlaşır**, en ince sesi boş şişe verir.
- Şişelerin ağzına **üflersen** yalnızca suyun üstündeki hava sütunu titreşir. Su arttıkça hava sütunu kısalır: **su arttıkça ses incelir**, en kalın sesi boş şişe verir.

> **Tuzak:** Günlük dildeki "sesi yükselt" sözü. Televizyonun sesini açınca sesin **şiddeti** artar; fizikte "yüksek ses" **ince (tiz) ses** demektir. Sorudaki "yüksek" kelimesini frekansla eşleştir.

## 4. Sesin şiddeti: güçlü mü, zayıf mı?

Aynı gitar telini hafifçe ve sertçe çekersen, iki seste de aynı nota çıkar, ama ikincisi daha gür duyulur. Sert çekişte tel daha büyük **genlikle** titreşir ve sese daha çok **enerji** verir. Sesin güçlü ya da zayıf duyulmasını sağlayan özelliğe **sesin şiddeti** denir.

- Şiddet, sesin taşıdığı **enerjiyle** doğru orantılıdır: birim zamanda birim yüzeyden geçen ses enerjisi arttıkça şiddet artar.
- Şiddet **genliğe** bağlıdır: genlik büyüdükçe şiddet artar. Genlik aynıyken frekansın artması da şiddeti artırır.
- Ses yayıldıkça enerjisi daha geniş bir alana dağılır: **kaynaktan uzaklaştıkça şiddet azalır.**
- Ses şiddeti düzeyi **desibel (dB)** ile ölçülür. İnsan kulağı 0 dB ile 120 dB arasındaki sesleri algılar; 120 dB'den şiddetli sesler işitme kaybına yol açabilir. Fısıltı düşük, trafik orta, jet motoru çok yüksek şiddetli sese örnektir.

Osiloskop, sesi ekranda dalga biçiminde gösteren bir cihazdır. Ekranda **tepe sayısı** frekansı, **tepenin yüksekliği** genliği gösterir.

![Aynı ayarlı üç osiloskop ekranı. K: genliği 1 kare, ekranda 2 tam dalga. L: genliği 1 kare, ekranda 4 tam dalga. M: genliği 2 kare, ekranda 2 tam dalga.](gorsel/tyt-fizik/09-06-osiloskop.svg "K ile L'nin genliği aynı, L'nin frekansı iki kat: L daha incedir. K ile M'nin frekansı aynı, M'nin genliği iki kat: M daha şiddetlidir.")

| | Sesin yüksekliği | Sesin şiddeti |
|---|---|---|
| Ne anlatır? | İnce mi kalın mı? | Güçlü mü zayıf mı? |
| Neye bağlıdır? | Frekansa | Genliğe (ve enerjiye) |
| Ekranda | Tepe sayısı (sıklık) | Tepe yüksekliği |
| Kaynaktan uzaklaşınca | Değişmez | Azalır |
| Sözcükler | Tiz – pes | Şiddetli – zayıf (gür – hafif) |

> **Tuzak:** Aslan sesi hem kalın hem güçlüdür; bu iki özelliği birbirine bağlama. Aslan sesinin genliğinin büyük olması onun **şiddetli** olduğunu gösterir, frekansının büyük olduğunu değil. Frekansı küçük olduğu için **pes**tir.

## 5. Tını: sesin kimliği

Gözün kapalıyken aynı notayı aynı şiddetle çalan bir keman ile bir piyanoyu ayırt edebilirsin. Frekansları ve şiddetleri aynı olduğu hâlde sesleri farklıdır. Ses kaynağını tanımamızı sağlayan bu özelliğe **tını** (sesin rengi) denir. Telefondaki bir arkadaşının sesini tanıman da tını sayesindedir.

| Sesin özelliği | Ayırt ettiği şey | Belirleyen |
|---|---|---|
| Yükseklik | İnce – kalın | Frekans |
| Şiddet | Güçlü – zayıf | Genlik, enerji |
| Tını | Hangi kaynak? | Kaynağın yapısı |

## 6. Rezonans

Yan yana duran özdeş iki diyapazondan birine plastik çekiçle vurursan, kısa bir süre sonra ikinci diyapazon da kendiliğinden titreşip ses çıkarmaya başlar. Birinciden gelen ses dalgaları, ikinciyi kendi doğal frekansında itmektedir. Salıncağı tam doğru anlarda itince giderek yükselmesi de aynı fikirdir.

Bir kaynağın, frekansı kendi frekansına **eşit** olan başka bir cismi **büyük genlikle** titreştirmesine **rezonans** denir. Diyapazonların frekansı farklıysa rezonans olmaz.

- Müzik aletlerinin gövdeleri rezonansla sesi güçlendirecek biçimde yapılır.
- MR (manyetik rezonans) cihazında radyo dalgaları vücuttaki hidrojen atomlarını rezonansa getirir.
- Rezonansa giren bir yapı çok büyük genlikle titreştiği için zarar görebilir: hafif ama uygun frekanslı bir rüzgarın bir köprüyü sallayarak yıkması buna örnektir.

> **Tuzak:** Rezonansı "şiddetli sesin her cismi titreştirmesi" sanmak. Belirleyici olan şiddet değil, **frekansların eşit olmasıdır**.

## 7. Yankı ve sesin kullanıldığı yerler

Bir vadide bağırınca sesini bir süre sonra geri duyarsın. Sesin sert bir yüzeye çarpıp kaynağa geri dönmesine **yankı** denir. Sen sesi duyana kadar ses engele **gidip geri gelmiştir**; toplam yol, engele olan uzaklığın iki katıdır.

$$2d = v \cdot t \quad\Rightarrow\quad d = \frac{v \cdot t}{2}$$

Burada $d$ engelin uzaklığı (m), $v$ sesin sürati (m/s), $t$ sesin çıkışından yankının duyulmasına kadar geçen süredir (s).

**Örnek 3.** Bir duvarın önünde el çırpıyorsun; ses havada 340 m/s ile yayılıyor ve duvar 85 m uzakta. Yankıyı kaç saniye sonra duyarsın?

**Çözüm.** Ses $2 \cdot 85 = 170$ m yol alır: $t = \dfrac{170}{340} = 0{,}5$ s.

Gemilerdeki **sonar** cihazı aynı yöntemle çalışır: ses gönderir, deniz tabanından ya da bir balık sürüsünden yansıyan sesi bekler, aradaki süreden uzaklığı hesaplar.

![Su yüzeyinde sonar cihazı olan bir gemi. Gemiden deniz tabanına inen kırmızı bir ok (giden ses) ve tabandan gemiye çıkan kesikli yeşil bir ok (yansıyan ses). Yanda yüzey ile taban arası d.](gorsel/tyt-fizik/09-06-sonar.svg "Ses d yolunu gidip d yolunu döner. Ölçülen süre toplam 2d yolunun süresidir.")

**Örnek 4.** Sonar cihazının gönderdiği ses deniz tabanından yansıyıp 0,6 s sonra cihaza dönüyor. Sesin deniz suyundaki sürati 1500 m/s ise deniz kaç metre derindir?

**Çözüm.** $d = \dfrac{v \cdot t}{2} = \dfrac{1500 \cdot 0{,}6}{2} = 450$ m.

Sesin başka kullanım alanları:

- **Tıp:** Ultrasonografi, ultrasonik sesle iç organları, anne karnındaki bebeği, kalp kapakçıklarının hareketini görüntüler.
- **Sanat ve mimari:** Tiyatro ve konser salonlarında sesin her yere temiz ulaşması için **akustik** düzenleme yapılır. Mimar Sinan'ın Selimiye Camisi iyi akustiğiyle tanınır.
- **Gürültü:** İstenmeyen pek çok sesin kulağa yoğun olarak gelmesi **gürültüdür**; ses kirliliği sağlığa zarar verir.

> **Tuzak:** Yankı sorusunda $d = v \cdot t$ yazmak. Süre gidiş ve dönüşün toplamıdır; uzaklık $\dfrac{v \cdot t}{2}$'dir.

## ÖSYM tuzakları

> **Sesin süratini kaynağa bağlamak.** Aynı ortamdaki ince-kalın, şiddetli-zayıf bütün sesler aynı süratle ilerler. Sürati ortamın cinsi ve sıcaklığı belirler.

> **Ortam değişince frekansın değiştiğini sanmak.** Ses havadan suya geçince frekansı (yüksekliği) aynı kalır; hızı ve dalga boyu artar.

> **"Yüksek ses" ile "şiddetli ses"i karıştırmak.** Yükseklik frekanstır (ince-kalın); şiddet genlik ve enerjidir (güçlü-zayıf).

> **Şişe deneyinde vurmayı ve üflemeyi karıştırmak.** Vurunca su arttıkça ses kalınlaşır; üfleyince su arttıkça ses incelir.

> **Kaynaktan uzaklaşınca sesin inceldiğini ya da yavaşladığını sanmak.** Uzaklaştıkça yalnızca şiddet azalır; frekans ve sürat değişmez.

> **Yankıda yolu bir kez saymak.** Ölçülen süre gidiş-dönüş süresidir: $d = \dfrac{v \cdot t}{2}$.

## Kendini dene

### Soru 1
Bir öğrenci aynı gitar telini önce hafifçe, sonra daha sert çekiyor. Teli geren kuvvet ve telin titreşen boyu değişmiyor.

İkinci seste birinciye göre hangisi değişir?

A) Sesin frekansı artar.
B) Sesin havadaki sürati artar.
C) Sesin dalga boyu kısalır.
D) Sesin şiddeti artar.
E) Sesin tınısı değişir.

**Cevap:** D
**Çözüm:** Tel sert çekilince daha büyük genlikle titreşir; sesin enerjisi ve şiddeti artar. Frekansı telin gerginliği, boyu, kalınlığı ve maddesi belirler; bunlar değişmediği için frekans aynıdır (A yanlış). Sürat ortama bağlıdır (B yanlış); sürat ve frekans aynı kaldığı için dalga boyu da aynıdır (C yanlış). Kaynak yine aynı gitar teli olduğu için tını değişmez (E yanlış).

### Soru 2
İnsan kulağının işitme aralığı ve ultrasonik seslerle ilgili,

I. İnsan kulağı yaklaşık 20 Hz ile 20 000 Hz arasındaki frekanslara sahip sesleri duyabilir.
II. Tıpta görüntüleme amacıyla kullanılan ultrasonik seslerin frekansı 20 000 Hz'den büyüktür.
III. Ultrasonik sesler çok yüksek frekanslı oldukları için boşlukta da yayılabilir.

yargılarından hangileri doğrudur?

A) Yalnız I
B) I ve II
C) I ve III
D) II ve III
E) I, II ve III

**Cevap:** B
**Çözüm:** İnsan kulağı yaklaşık 20 Hz ile 20 000 Hz arasındaki sesleri algılar (I doğru). 20 000 Hz'den büyük frekanslı seslere ultrasonik ses denir ve ultrasonografi cihazlarında iç organları görüntülemek için kullanılır (II doğru). Frekansı ne kadar büyük olursa olsun ultrasonik ses de mekanik bir dalgadır ve boşlukta yayılamaz (III yanlış). III'ü içeren seçenekler ultrasonik sesleri elektromanyetik dalgalarla karıştırmaktan gelir.

### Soru 3
Ses dalgalarıyla ilgili,

I. Aynı notayı aynı şiddetle çalan keman ve piyano, seslerinin tınısından ayırt edilir.
II. Bir diyapazon, yanındaki her diyapazonu rezonansa getirir.
III. Ses, kaynaktan uzaklaştıkça incelir.

yargılarından hangileri doğrudur?

A) Yalnız I
B) Yalnız II
C) I ve II
D) I ve III
E) II ve III

**Cevap:** A
**Çözüm:** Frekansı ve şiddeti aynı olan iki sesi ayırt etmemizi sağlayan özellik tınıdır (I doğru). Rezonans için diyapazonların frekansları eşit olmalıdır; farklı frekanslı diyapazon rezonansa girmez (II yanlış). Kaynaktan uzaklaştıkça şiddet azalır, frekans (incelik) değişmez (III yanlış). C, rezonansta frekans eşitliği şartını unutur; D ve E, şiddetin azalmasını sesin incelmesi sanar.

## Özet kartı

- Ses **boyuna, mekanik** bir dalgadır; sıkışma (yüksek basınç) ve seyrelmelerle ilerler, **boşlukta yayılmaz**.
- Sürat yalnızca **ortama** bağlıdır: genellikle $v_{\text{katı}} > v_{\text{sıvı}} > v_{\text{gaz}}$; sıcaklık ve tuzluluk artınca artar. $v = \lambda \cdot f$.
- **Yükseklik = frekans** (tiz – pes), kaynağa bağlıdır. Telde gerginlik artınca ya da boy kısalınca ses incelir, tel kalınlaşınca kalınlaşır.
- **Şiddet = genlik ve enerji** (güçlü – zayıf), dB ile ölçülür, kaynaktan uzaklaştıkça azalır; 120 dB üstü kulağa zarar verir.
- **Tını** kaynağı tanıtır; **rezonans** eşit frekanslı bir cismin büyük genlikle titreşmesidir.
- **Yankı / sonar:** $d = \dfrac{v \cdot t}{2}$; ultrasonografi, sonar ve akustik sesin kullanım alanlarıdır.

## Sonraki adım

Alıştırmaya geç (aşağıdaki düğme). 12 soruda sesin farklı ortamlardaki süratini, ortam değişince frekans ve dalga boyunu, osiloskop görüntüsünden yükseklik ve şiddet karşılaştırmayı, telli çalgıları, su dolu şişeleri ve yankı-sonar hesabını çalışacaksın. Bir sonraki derste **deprem dalgalarını** göreceksin: yer kabuğunda yayılan mekanik dalgalar ve onları ölçen sismograf.
