---
baslik: Yay Dalgalarının Hızı ve Yansıması
ders: tyt-fizik
sure: 20 dk
kaynak: "MEBİ Konu Özeti 715230e0a1"
guncelleme: 2026-12-13
---
# Yay Dalgalarının Hızı ve Yansıması

<div class="giris" dir="rtl" lang="ar">

**الدرس ده عن إيه؟** عن الموجة اللي بتعملها في سوستة مشدودة: النبضة (atma)، وسرعتها (hız) بتعتمد على إيه، وبيحصل لها إيه لما توصل لآخر السوستة وترتد (yansıma).

- هتعرف الفرق بين النبضة العالية (tepe atma) والنبضة الواطية (çukur atma)، ونقط السوستة بتتحرك إزاي وقت ما النبضة بتعدّي.
- هتفهم ليه السرعة بتعتمد على قد إيه السوستة مشدودة وتقيلة قد إيه، ومش على إيدك بتهزها بسرعة ولا لأ.
- هتفرّق بين الارتداد من طرف مربوط (sabit uç) والارتداد من طرف حر (serbest uç).

**ليه مهم؟** في TYT بييجي سؤال فيه سوستة أو حبل وجملة "صح ولا غلط"، أو رسمة نبضة رايحة لحيطة؛ ده فهم أكتر من حسابات.

الدرس ٢٠ دقيقة، ولو فهمت الفكرة دي كويس، الدرس الجاي هيبقى سهل عليك.

</div>

**Bu dersin sonunda:** bir yay dalgasının hızını hangi büyüklüklerin değiştirdiğini söyleyebilecek, $v = \sqrt{F/\mu}$ ile hız hesaplayabilecek ve sabit ya da serbest uçtan yansıyan bir atmanın biçimini çizebileceksin.

> **TYT'de yeri:** Üç kalıp gelir: (1) "Atmanın hızını hangileri artırır?" diye sorulan I-II-III yargıları (kuvvet, yayın kütlesi, genlik, frekans karışık verilir), (2) sabit ya da serbest uca giden bir atmanın belli bir süre sonraki görünümü, (3) atma üzerindeki noktaların o anki hareket yönleri.

## Önce hatırla

<details><summary>Geçen dersten: Aynı ortamda bir dalga kaynağının frekansı 2 katına çıkarılırsa dalganın hızı ve dalga boyu nasıl değişir?</summary>
Hızı yalnızca ortam belirler; hız <b>değişmez</b>. $v = \lambda \cdot f$ olduğundan dalga boyu <b>yarıya iner</b>. Bugün "ortam" kelimesinin bir yay için neye karşılık geldiğini göreceksin.
</details>

<details><summary>Geçen dersten: Su yüzeyinde dalga ilerlerken su molekülleri dalgayla birlikte kıyıya taşınır mı?</summary>
Hayır. Ortamın tanecikleri bulundukları yerde titreşir; ilerleyen, <b>enerji</b> ve şekil değişikliğidir. Bugün yay üzerindeki noktaların bu titreşimde hangi yöne gittiğini inceleyeceksin.
</details>

## 1. Atma: tek bir dalga parçası

Bir ucu duvara bağlı uzun bir sarmal yayı (ya da ipi) gerip öbür ucunu tutuyorsun. Elini bir kez hızlıca yukarı kaldırıp indiriyorsun: yayda bir tümsek oluşur ve duvara doğru koşar. Bu tek dalga parçasına **atma** denir.

- El önce **yukarı** sonra aşağı giderse **tepe (baş yukarı) atma** oluşur.
- El önce **aşağı** sonra yukarı giderse **çukur (baş aşağı) atma** oluşur.
- Elini eşit zaman aralıklarıyla sürekli aşağı yukarı sallarsan, genlikleri ve dalga boyları eşit atmalar art arda gelir: buna **periyodik dalga** denir.

![İki dalga biçimi yan yana. Solda yatay ip üzerinde yukarı doğru bir tümsek: tepe atma; sağda aşağı doğru bir çukur: çukur atma. Her birinde tümseğin başından sonuna yeşil çift yönlü ok x (genişlik), denge çizgisinden en uç noktaya kırmızı çift yönlü ok A (genlik) yazıyor. İki atmanın yanında sağa bakan v okları var.](gorsel/tyt-fizik/09-02-atma.svg "Noktalı çizgi denge konumudur. Genişlik x yatayda, genlik A düşeyde ölçülür.")

| Kavram | Tanım | Neye bağlıdır? |
|---|---|---|
| **Genişlik** ($x$) | Atmanın başlangıç ve bitiş noktaları arasındaki uzaklık | Atmanın oluşturulma süresine ve atmanın hızına: $x = v \cdot t$ |
| **Genlik** ($A$) | Denge konumundan en büyük uzaklaşma | Elin ne kadar yukarı (ya da aşağı) götürüldüğüne |

**Örnek 1.** Bir yayda atmalar 3 m/s hızla ilerliyor. Elini 0,2 s içinde kaldırıp indirerek bir atma oluşturuyorsun. Atmanın genişliği kaç m olur? Aynı hareketi 0,1 s'de yaparsan ne değişir?

**Çözüm.**

1. El hareketi sürerken atmanın ön ucu yol alır; el hareketini bitirdiğinde ön uç $x = v \cdot t = 3 \cdot 0{,}2 = 0{,}6$ m ilerlemiş olur. Genişlik **0,6 m**.
2. Hareket 0,1 s'de yapılırsa genişlik $3 \cdot 0{,}1 = 0{,}3$ m olur: atma **daralır**, ama hızı yine 3 m/s'dir.

Yay doğrultusuna dik titreştirmek tek yol değildir. Yayı kendi doğrultusunda sıkıştırıp bırakırsan sık ve seyrek bölgeler ilerler:

| | Enine dalga | Boyuna dalga |
|---|---|---|
| Kaynak nasıl titreşir? | Yaya **dik** (aşağı yukarı) | Yay **doğrultusunda** (ileri geri) |
| Yayda ne görürsün? | Tepeler ve çukurlar | Sıkışmalar ve seyrelmeler |

İdeal (sürtünmesiz) bir yayda atma ilerlerken genliği ve genişliği değişmez. Gerçek yaylarda sürtünme yüzünden genlik yavaş yavaş küçülür; bu atmalara **sönümlü atma** denir.

> **Tuzak:** "Elimi daha çabuk hareket ettirirsem atma daha hızlı gider" demek. Elin çabukluğu atmanın **genişliğini** küçültür; hızını değiştirmez.

## 2. Atma geçerken yaydaki noktalar

Yayın bir noktasına küçük bir kurdele bağladığını düşün. Atma geçerken kurdele duvara doğru gitmez; yalnızca yukarı çıkıp geri iner. Peki atmanın üzerindeki noktalar **o anda** hangi yöne gidiyor?

![Sağa ilerleyen bir tepe atma. Tümseğin sağ (ön) yamacındaki üç yeşil noktada yukarı oklar, sol (arka) yamacındaki üç kırmızı noktada aşağı oklar var. Tepedeki siyah nokta okusuz. Altta solda arka taraf: dengeye yaklaşır, sağda ön taraf: dengeden uzaklaşır yazıyor.](gorsel/tyt-fizik/09-02-titresim-yonu.svg "Ön yamaç henüz yükseliyor, arka yamaç geri iniyor. Tepe noktası o an bir an için durur.")

**Kural:** Atmanın **ön** tarafındaki noktalar denge konumundan **uzaklaşır**, **arka** tarafındaki noktalar denge konumuna **yaklaşır**.

Neden? Atma biçimini koruyarak ilerliyor. Biraz sonra ön yamaçtaki bir noktanın yerine atmanın daha yüksek bir kısmı gelecek; o nokta yükselmek zorunda. Arka yamaçtaki noktanın yerine ise atmanın daha alçak kısmı gelecek; o nokta iniyor.

| Atma | İlerleme yönü | Ön taraftaki noktalar | Arka taraftaki noktalar |
|---|---|---|---|
| Tepe | Sağa | Yukarı | Aşağı |
| Çukur | Sağa | Aşağı | Yukarı |

> **Tuzak:** "Ön taraf hep yukarı gider" diye ezberlemek. Çukur atmada ön taraf **aşağı** gider; kural "yukarı" değil, "**denge konumundan uzaklaşır**" der.

## 3. Yaydaki dalganın hızı neye bağlıdır?

Aynı yayı önce gevşek, sonra iyice gerip atma gönder: gergin yayda atma çok daha hızlı koşar. Aynı kuvvetle gerilmiş ince ve kalın iki yayda ise atma, ince (hafif) yayda daha hızlıdır. İkisini birleştiren bağıntı:

$$v = \sqrt{\frac{F}{\mu}} \qquad \mu = \frac{m}{L}$$

Burada $v$ atmanın hızı (m/s), $F$ yayı geren kuvvet (N), $\mu$ yayın **boyca yoğunluğu**, yani 1 metresinin kütlesidir (kg/m); $m$ yayın kütlesi (kg), $L$ yayın boyudur (m).

**Örnek 2.** Kütlesi 0,5 kg, boyu 5 m olan bir yay 40 N'luk kuvvetle geriliyor. Atmanın hızı kaç m/s'dir? Atma yayın bir ucundan öbür ucuna kaç saniyede gider? Germe kuvveti 160 N yapılırsa hız ne olur?

**Çözüm.**

1. $\mu = \dfrac{0{,}5}{5} = 0{,}1$ kg/m.
2. $v = \sqrt{\dfrac{40}{0{,}1}} = \sqrt{400} = 20$ m/s.
3. Süre: $t = \dfrac{L}{v} = \dfrac{5}{20} = 0{,}25$ s.
4. $F$ 4 katına çıkınca karekök yüzünden hız **2 katına** çıkar: $\sqrt{\dfrac{160}{0{,}1}} = 40$ m/s.

![Yatay eksende yayı geren kuvvet F (N), düşey eksende atmanın hızı v (m/s). Mavi eğri hafif yay (μ = 0,1 kg/m), kırmızı eğri ağır yay (μ = 0,4 kg/m). F = 40 N'da mavi eğri 20 m/s, kırmızı eğri 10 m/s değerinde işaretli.](gorsel/tyt-fizik/09-02-hiz-grafik.svg "Aynı kuvvetle gerilen iki yay: boyca yoğunluğu 4 kat olan yayda atma 2 kat yavaştır. Eğriler düz çizgi değil, çünkü hız kuvvetin kareköküyle artar.")

Bir ucu duvara bağlı yayın öbür ucu, masa kenarındaki makaradan geçen bir iple su dolu bir kovaya bağlıysa yayı geren kuvvet kovanın ağırlığıdır. Kovaya su eklersen $F$ büyür ve atma **hızlanır**; su boşaltırsan yavaşlar.

| Yay dalgasının hızı neye bağlıdır? | Neye bağlı değildir? |
|---|---|
| Yayı geren kuvvete ($F$ büyürse $v$ artar) | Atmanın genliğine |
| Yayın boyca yoğunluğuna ($\mu$ büyürse $v$ azalır) | Atmanın genişliğine, tepe ya da çukur oluşuna |
| Yani yalnızca **ortamın** (yayın ve gerginliğinin) özelliklerine | Kaynağın frekansına ve periyoduna |

**Örnek 3.** Örnek 2'deki yay (40 N ile gergin, $v = 20$ m/s) önce 4 Hz, sonra 8 Hz frekansla sürekli titreştiriliyor. Dalga boyları kaç m olur?

**Çözüm.** Hız ortamın özelliğidir, frekansla değişmez: iki durumda da $v = 20$ m/s. $\lambda = \dfrac{v}{f}$: 4 Hz'de $\lambda = 5$ m, 8 Hz'de $\lambda = 2{,}5$ m. Frekans 2 katına çıktı, hız aynı kaldı, **dalga boyu yarıya indi**.

İki "hız" sık karıştırılır:

| | Dalganın (atmanın) yayılma hızı | Yaydaki bir noktanın titreşim hızı |
|---|---|---|
| Yönü | Yay boyunca (yatay) | Yaya dik (aşağı yukarı) |
| Neye bağlı? | $F$ ve $\mu$: ortamın özellikleri | Kaynağın ne kadar hızlı ve geniş titreştiğine |
| Atma boyunca | Her yerde aynı | Noktadan noktaya değişir; tepede sıfırdır |

> **Tuzak:** "Elimi daha sık sallarsam (frekansı artırırsam) dalga daha hızlı gider" demek. Frekans artınca hız değil, dalga boyu değişir: $v$ sabit, $\lambda$ küçülür.

## 4. Atmaların yansıması

Atma yayın sonuna ulaşınca geri döner: buna **yansıma** denir. Nasıl döneceği, yayın sonunun bağlanış biçimine bağlıdır.

- **Sabit uç:** Yayın ucu duvara sıkıca bağlıdır, hareket edemez. Tepe atma uca gelince yayı yukarı çeker; duvar da yayı eşit büyüklükte **aşağı** çeker. Bu yüzden atma **ters dönerek** yansır: tepe gelen atma çukur olarak döner.
- **Serbest uç:** Yayın ucu düşey bir çubuk üzerinde serbestçe kayabilen hafif bir halkaya bağlıdır. Atma gelince halka yukarı kalkıp geri iner; yayı ters yöne çeken bir şey yoktur. Atma **ters dönmeden** yansır: tepe gelen atma tepe olarak döner.

![İki sütun. Solda sabit uç: duvara bağlı ipte üstte sağa giden bir tepe atma, altta sola dönen bir çukur atma. Sağda serbest uç: ucunda düşey çubuğa takılı bir halka bulunan ipte üstte sağa giden tepe atma, altta sola dönen yine bir tepe atma. Satırların yanında gelen ve yansıyan yazıyor.](gorsel/tyt-fizik/09-02-yansima.svg "Sabit uçta biçim ters döner, serbest uçta korunur. İki durumda da atmanın boyutları değişmez, yalnızca hızın yönü tersine döner.")

| | Sabit uçtan yansıma | Serbest uçtan yansıma |
|---|---|---|
| Biçim | **Ters döner** (tepe → çukur, çukur → tepe) | **Ters dönmez** (tepe → tepe) |
| Hızın yönü | Tersine döner | Tersine döner |
| Hızın büyüklüğü | Değişmez | Değişmez |
| Genlik ve genişlik | Değişmez (ideal yay) | Değişmez (ideal yay) |

Hızın büyüklüğü değişmez, çünkü atma yansıdıktan sonra yine **aynı yayda**, aynı gerginlikle ilerler; ortam değişmedi.

**Örnek 4.** 6 m uzunluğundaki bir yayın bir ucu duvara sabitlenmiştir. Öbür ucundaki el, 3 m/s hızla ilerleyen bir tepe atma oluşturuyor. Atma kaç saniye sonra ele geri döner ve döndüğünde nasıl görünür?

**Çözüm.**

1. Atma duvara gidip gelir: alınan yol $2 \cdot 6 = 12$ m.
2. Yansıyan atmanın hızı da 3 m/s'dir: $t = \dfrac{12}{3} = 4$ s.
3. Duvar sabit uç olduğu için atma ele **çukur** olarak döner.

> **Tuzak:** "Atma duvara çarptı, enerji kaybetti, yavaşlar ve küçülür" demek. Soru sürtünmeyi ihmal ettiyse yansıyan atmanın hızı, genliği ve genişliği **aynıdır**; değişen yalnızca yön (ve sabit uçta biçim).

## ÖSYM tuzakları

> **Kaynağa bağlı olanla ortama bağlı olanı karıştırmak.** Genlik, frekans ve atmanın oluşturulma süresi kaynağa (ele) bağlıdır; hız yalnızca yaya ve gerginliğine bağlıdır. Elinle yaptığın hiçbir değişiklik hızı değiştirmez.

> **Kütleyi değil, boyca yoğunluğu düşünmek gerekir.** "Daha ağır yay" derken 1 metresinin daha ağır olduğu ($\mu$ büyük) kastedilir. Aynı yaydan kesilen kısa bir parça daha hafiftir ama $\mu$'sü aynıdır; aynı kuvvetle gerilirse atma aynı hızla gider.

> **Karekökü unutmak.** Germe kuvveti 4 katına çıkarsa hız 4 değil **2 katına** çıkar; $\mu$ 4 katına çıkarsa hız yarıya iner.

> **Sabit ve serbest ucu karıştırmak.** Ters dönen sabit uçtur ("duvar yayı ters yöne çeker"). Serbest uçta biçim korunur.

> **Yansımada hızın azaldığını sanmak.** Yansıyan atma aynı ortamda ilerler; hız büyüklüğü değişmez, yalnızca yönü tersine döner.

> **Noktaların atmayla ilerlediğini sanmak.** Yaydaki noktalar yalnızca yaya dik doğrultuda titreşir; ön taraf dengeden uzaklaşır, arka taraf dengeye yaklaşır.

## Kendini dene

### Soru 1
Boyca yoğunluğu 0,2 kg/m olan bir yay 20 N'luk kuvvetle geriliyor ve ucu 5 Hz frekansla sürekli titreştiriliyor.

Yayda oluşan dalgaların dalga boyu kaç m'dir?

A) 0,4
B) 0,5
C) 2
D) 4
E) 20

**Cevap:** C
**Çözüm:** Önce hız: $v = \sqrt{\frac{20}{0{,}2}} = \sqrt{100} = 10$ m/s. Sonra $\lambda = \frac{v}{f} = \frac{10}{5} = 2$ m. E, karekökü unutur: $v = 100$ m/s, $\lambda = 20$ m. A, kuvvetle yoğunluğu çarpar: $v = \sqrt{20 \cdot 0{,}2} = 2$ m/s, $\lambda = 0{,}4$ m. B, $\lambda = \frac{f}{v}$ yazar. D, germe kuvvetini hız yerine koyar ($\frac{20}{5}$).

### Soru 2
Serbest ucu olan ideal bir yayda bu uca doğru ilerleyen bir **çukur** atma oluşturuluyor.

Yansıyan atma için ne söylenebilir?

A) Çukur olarak, aynı hız büyüklüğüyle döner.
B) Tepe olarak, aynı hız büyüklüğüyle döner.
C) Çukur olarak, daha küçük hızla döner.
D) Tepe olarak, daha küçük genlikle döner.
E) Çukur olarak, daha büyük genlikle döner.

**Cevap:** A
**Çözüm:** Serbest uçtan yansıyan atma ters dönmez: çukur gelen atma çukur döner. Ortam değişmediği için hız büyüklüğü ve ideal yayda genlik de değişmez. B, serbest ucu sabit uçla karıştırır. C, D ve E, yansımada hızın ya da genliğin değiştiğini sanır.

### Soru 3
Türdeş bir sarmal yaydan 2 m uzunluğunda K parçası ve 4 m uzunluğunda L parçası kesiliyor. İki parça da eşit büyüklükteki kuvvetle gerilerek birer uçlarında özdeş atmalar oluşturuluyor.

Buna göre,

I. K ve L parçalarının boyca yoğunlukları eşittir.
II. Atmanın bir uçtan öbür uca ulaşma süresi iki parçada da aynıdır.
III. K ve L parçalarında oluşturulan atmaların yayılma hızları eşittir.

yargılarından hangileri doğrudur?

A) Yalnız I
B) Yalnız II
C) I ve II
D) I ve III
E) I, II ve III

**Cevap:** D
**Çözüm:** İki parça aynı türdeş yaydan kesildiği için birim uzunluklarının kütlesi, yani boyca yoğunlukları ($\mu = m/L$) eşittir (I doğru). Germe kuvvetleri ve boyca yoğunlukları aynı olduğundan $v = \sqrt{F/\mu}$ bağıntısına göre atmaların yayılma hızları da eşittir (III doğru). Hızları eşit ama boyları farklı olduğu için atma 2 m'lik K parçasının ucuna daha kısa sürede ulaşır (II yanlış). E'yi seçenler hızlar eşit diye süreleri de eşit sanır; I ve III'ü eleyenler ise toplam kütlesi küçük olan K parçasında atmanın daha hızlı gideceği yanılgısına düşer.

## Özet kartı

- **Atma** tek dalga parçasıdır: el önce yukarı giderse tepe (baş yukarı), önce aşağı giderse çukur (baş aşağı) atma oluşur. Genişlik $x = v \cdot t$, genlik elin uzaklaşma miktarıdır.
- Atmanın **ön** tarafındaki noktalar dengeden **uzaklaşır**, **arka** tarafındakiler dengeye **yaklaşır**.
- Yay dalgasının hızı $v = \sqrt{F/\mu}$, $\mu = m/L$: germe kuvveti artarsa hız artar, boyca yoğunluk artarsa hız azalır.
- Hız **genliğe, genişliğe, frekansa, periyoda bağlı değildir**; frekans artarsa dalga boyu küçülür.
- **Sabit uçtan** yansıyan atma ters döner, **serbest uçtan** yansıyan atma ters dönmez.
- Yansımada hızın büyüklüğü, genlik ve genişlik değişmez; yalnızca hızın yönü tersine döner.

## Sonraki adım

Alıştırmaya geç (aşağıdaki düğme). 12 soruda hız hesabını, atma genişliğini, noktaların titreşim yönünü ve sabit uçtan yansıyan bir atmanın konumunu çalışacaksın. Bir sonraki derste atma **hafif bir yaydan ağır bir yaya geçerken** ne olduğunu göreceksin: bir kısmı geçecek, bir kısmı yansıyacak.
