---
baslik: Gaz Basıncı, Atmosfer Basıncı ve Basınç Ölçen Aletler
ders: tyt-fizik
sure: 25 dk
kaynak: "MEBİ Konu Özeti db9e8fba55"
guncelleme: 2026-12-13
---
# Gaz Basıncı, Atmosfer Basıncı ve Basınç Ölçen Aletler

<div class="giris" dir="rtl" lang="ar">

**الدرس ده عن إيه؟** عن ضغط الغاز (gaz basıncı)، وضغط الهوا اللي حوالينا، اسمه الضغط الجوي (açık hava basıncı)، وعن الأجهزة اللي بتقيس الضغط.

- هتعرف ليه الضغط الجوي بيقل كل ما تطلع لفوق، وإزاي تجربة تورشيللي (Torricelli deneyi) قاسته بعمود زئبق.
- هتفهم ضغط الغاز في وعاء مقفول، وفي وعاء بمكبس (piston)، وفي بالونة مرنة، وإيه اللي بيغيّره في كل حالة.
- هتفرّق بين البارومتر (barometre) والمانومتر (manometre) والألتيمتر (altimetre) والباتيمتر (batimetre).

**ليه مهم؟** في TYT بييجي سؤال فيه مانومتر لازم تقرا منه ضغط الغاز، أو جمل I-II-III عن الضغط الجوي وغليان الميّه؛ ده فهم أكتر من حسابات.

الدرس ٢٥ دقيقة، وأمثلته من حياتك: حلّة الضغط والبالونة ونفخ كاوتش العربية.

</div>

**Bu dersin sonunda:** Torricelli deneyini, kapalı kaptaki, pistonlu kaptaki ve balondaki gazın basıncını yorumlayabilecek, bir manometreden gaz basıncını okuyabileceksin.

> **TYT'de yeri:** Dört kalıp gelir: (1) açık ya da kapalı uçlu manometrede gaz basıncını bulma, (2) Torricelli deneyinde cıva yüksekliğinin neye bağlı olduğunu soran I-II-III yargıları, (3) pistonlu kap ya da balon ısıtılınca, yükseğe çıkarılınca "basınç ve hacim nasıl değişir?" yorumu, (4) yükseklik, kaynama ve erime sıcaklığı ilişkisi.

## Önce hatırla

<details><summary>Geçen dersten: Su dolu bir kapta 20 cm ve 40 cm derinlikteki iki noktadaki sıvı basınçlarının oranı nedir? Kabın biçimi bu oranı değiştirir mi?</summary>
Sıvı basıncı $P = h \cdot d \cdot g$'dir, derinlikle doğru orantılıdır: oran $\frac{1}{2}$. Kabın biçimine ve sıvının miktarına <b>bağlı değildir</b>. Bugün Torricelli deneyinde cıva sütununun basıncını yine bu bağıntıyla yazacaksın.
</details>

<details><summary>Geçen dersten: Bir su cenderesinde küçük pistonun alanı 10 cm², büyüğünki 200 cm²'dir. Küçük pistona 30 N kuvvet uygulanırsa büyük piston kaç N kuvvet uygular?</summary>
Pascal prensibine göre kapalı kaptaki sıvı, basıncı her yöne aynen iletir: $\frac{F_1}{S_1} = \frac{F_2}{S_2}$, $F_2 = 30 \cdot \frac{200}{10} = 600$ N. Bugün de bir pistonun gaza yaptığı basıncı $\frac{G}{S}$ olarak yazacaksın.
</details>

## 1. Gaz basıncı nereden gelir?

Bir bisiklet lastiğini şişirdiğinde lastik sertleşir. İçerideki hava molekülleri durmadan hareket eder ve lastiğin iç yüzeyine çarpar. Her çarpma küçük bir itmedir; milyarlarcası birlikte yüzeye bir kuvvet uygular. **Gaz basıncı**, bu çarpmaların birim yüzeye uyguladığı kuvvettir.

Bir saniyede birim yüzeye çarpan molekül sayısı ya da çarpmaların şiddeti artarsa basınç artar.

Dünyayı saran hava da bir gaz karışımıdır ve **ağırlığı** vardır. Bu havanın, yeryüzündeki ve içindeki her cisme uyguladığı basınca **açık hava basıncı** (atmosfer basıncı) denir ve $P_0$ ile gösterilir.

**Yükseğe çıktıkça neden azalır?** Yükseldikçe üstünde kalan hava katmanı incelir ve hava seyrekleşir (yoğunluğu azalır). Üstündeki havanın ağırlığı azaldığı için açık hava basıncı da **azalır**.

![Yatay eksen deniz seviyesinden yükseklik, 0 ile 5000 metre arası; düşey eksen açık hava basıncı, cm-Hg. Mavi eğri 76'dan başlayıp yükseldikçe azalıyor. Yeşil nokta deniz seviyesi 76, sarı nokta 2000 metre yaklaşık 60, kırmızı nokta 4000 metre yaklaşık 47.](gorsel/tyt-fizik/08-03-yukseklik.svg "Yükseldikçe açık hava basıncı azalır ama doğrusal değil: hava yukarıda seyreldiği için eğri giderek yatıklaşır. Değerler yaklaşıktır.")

**Uçan balon deneyi.** Yerden bırakılan esnek bir balon yükseldikçe şişer. Çevresindeki açık hava basıncı azalır; esnek balonun içindeki gazın basıncı da dışarıdakine uyar ve azalır. Basıncı azalan gazın hacmi büyür.

> **Tuzak:** "Yükseğe çıkınca hava basıncı artar, çünkü güneşe yaklaşırız" ya da "yükseklik değişse de basınç aynıdır" demek. Yükseldikçe üstteki hava azalır, $P_0$ **azalır**.

## 2. Torricelli deneyi: açık hava basıncını ölçmek

Torricelli, bir ucu kapalı, 1 m kadar uzunlukta bir cam tüpü tamamen cıvayla doldurdu, ağzını kapatıp tüpü ters çevirdi ve cıva dolu bir kaba daldırdı. Tüpteki cıva bir miktar indi ve kaptaki cıva yüzeyinden **76 cm** yükseklikte durdu. Tüpün üst kısmında **boşluk** kaldı.

**Cıva neden tamamen boşalmıyor?** Açık hava, kaptaki cıvanın yüzeyine $P_0$ basıncını uygular; cıva bu basıncı tüpün içine iletir. Tüpün tepesinde hava olmadığı için sütunun üstünden bastıran bir şey yoktur. Denge, cıva sütununun yaptığı basınç $P_0$'a eşit olduğunda kurulur:

$$P_0 = h \cdot d_{cıva} \cdot g$$

Burada $h$ cıva sütununun kaptaki yüzeyden **düşey** yüksekliği, $d_{cıva}$ cıvanın özkütlesidir ($13{,}6 \text{ g/cm}^3$). Deniz seviyesinde ve 0 °C'de:

$$1 \text{ atm} = 76 \text{ cm-Hg} = 760 \text{ mm-Hg} \approx 1{,}01 \cdot 10^5 \text{ Pa}$$

Bu düzeneğe **barometre** denir. Basıncı "cm-Hg" ile söylemek, "o basıncı kaç cm'lik cıva sütunu dengeler?" demektir.

![Cıva dolu bir leğen. İçine iki tüp daldırılmış: sağdaki düşey, soldaki eğik. İkisinin üst kısmında boşluk var. Mavi kesikli çizgiler, iki tüpteki cıvanın aynı düşey yükseklikte, kaptaki yüzeyden 76 cm yukarıda bittiğini gösteriyor. Kaptaki cıva yüzeyine kırmızı P0 okları bastırıyor.](gorsel/tyt-fizik/08-03-torricelli.svg "İki tüpte cıva aynı yatay çizgiye kadar çıkar: eğik tüpte cıva sütunu daha uzundur ama düşey yüksekliği yine 76 cm'dir.")

**Örnek 1.** Torricelli deneyi deniz seviyesinde cıva yerine su ile yapılsaydı tüpteki su kaç metre yükselirdi? ($d_{su} = 1 \text{ g/cm}^3$)

**Çözüm.**

1. İki sütun aynı $P_0$'ı dengeler: $h_{su} \cdot d_{su} \cdot g = h_{cıva} \cdot d_{cıva} \cdot g$.
2. $g$ sadeleşir: $h_{su} = 76 \cdot \frac{13{,}6}{1} = 1033{,}6$ cm, yani yaklaşık **10,3 m**.
3. Bu yüzden barometrede cıva kullanılır: özkütlesi büyük olduğu için sütun kısa kalır. Özkütlesi küçük sıvı, sütunu uzatır.

| Cıva yüksekliği $h$ neye bağlıdır? | Neye bağlı değildir? |
|---|---|
| Açık hava basıncına: deniz seviyesinden yükseklik, hava durumu | Tüpün kesit alanına (ince ya da kalın) |
| Kullanılan sıvının özkütlesine (sıvının cinsine) | Tüpün biçimine ve eğik ya da düşey tutulmasına |
| Sıcaklığa (sıcaklık sıvının özkütlesini değiştirir) | Tüpün uzunluğuna (76 cm'den uzun olduğu sürece) |
| | Kaptaki cıvanın miktarına |

> **Tuzak:** "Tüp eğilirse $h$ değişir" demek. Eğik tüpte cıvanın **tüp içindeki uzunluğu** artar, **düşey yüksekliği** değişmez. Bir başka tuzak: tüpün üstündeki boşluğa hava kaçarsa bu hava cıvaya yukarıdan bastırır ve $h$ **azalır**.

## 3. Kapalı kaptaki gaz: üç etken

Hacmi değişmeyen kapalı bir kaptaki gazın (ideal gaz) basıncı üç şeye bağlıdır. Hepsinin nedeni aynıdır: birim zamanda birim yüzeye ne kadar sık ve ne kadar şiddetli çarpılıyor?

| Değişiklik (diğerleri sabit) | Ne olur? | Basınç |
|---|---|---|
| Mutlak sıcaklık (Kelvin) 2 katına çıkar | Moleküller hızlanır, daha sık ve sert çarpar | **2 katına** çıkar: sıcaklıkla doğru orantılı |
| Molekül sayısı 2 katına çıkar (pompayla gaz eklenir) | Aynı yüzeye çarpan molekül sayısı artar | **2 katına** çıkar: molekül sayısıyla doğru orantılı |
| Gaz 2 kat hacimli boş bir kaba aktarılır | Moleküller seyrekleşir, birim yüzeye daha az çarpar | **Yarıya** iner: hacimle ters orantılı |

Gazın ağırlığı çok küçük olduğundan kapalı kaptaki gazın basıncı kabın **her noktasında aynı** kabul edilir. Kapalı kaptaki gazın basıncı **manometre** ile ölçülür (5. bölüm).

**Örnek 2.** Sabit hacimli kapalı bir çelik tüpte 7 °C'deki gazın basıncı 1,5 atm'dir. Tüp 287 °C'ye kadar ısıtılırsa gazın basıncı kaç atm olur?

**Çözüm.**

1. Sıcaklıkları Kelvin'e çevir: $T_1 = 7 + 273 = 280$ K, $T_2 = 287 + 273 = 560$ K.
2. Mutlak sıcaklık $\frac{560}{280} = 2$ katına çıktı; basınç da 2 katına çıkar.
3. $P_2 = 2 \cdot 1{,}5 = 3$ atm.

> **Tuzak:** Celsius değerleriyle oran kurmak. $\frac{287}{7} = 41$ olur ve basınç 41 katına çıkıyormuş gibi görünür. Gaz basıncı **Kelvin** cinsinden sıcaklıkla orantılıdır: $T(\text{K}) = t(°\text{C}) + 273$.

## 4. Pistonlu kap ve esnek balon: basıncı dışarısı belirler

Hacim serbestçe değişebiliyorsa gazın basıncını içerisi değil, **dışarıdan bastıran** belirler. Gaz, dışarıdaki basınca eşit olana kadar genişler ya da sıkışır.

![Üç kap yan yana. Birincisi sabit hacimli kapalı kap, altında P'nin n, T ve V'ye bağlı olduğu yazıyor. İkincisi üstü açık bir silindir; gazın üstünde gri bir piston var, pistona yukarıdan kırmızı P0 oku bastırıyor; altında P gaz eşittir P0 artı G bölü S. Üçüncüsü bir balon; dört bir yandan kırmızı oklar bastırıyor; altında P gaz eşittir P0.](gorsel/tyt-fizik/08-03-gaz-kaplari.svg "Sabit hacimli kapta basıncı gazın kendisi belirler. Pistonlu kapta ve esnek balonda ise gaz basıncı, dışarıdan bastıran basınca eşitlenir.")

**Sürtünmesiz, hareketli pistonla kapatılmış kap.** Piston dengedeyse gaz, pistonu yukarı iten basınçla hem pistonun ağırlığını hem açık havayı taşır:

$$P_{gaz} = P_0 + \frac{G_{piston}}{S}$$

Burada $G_{piston}$ pistonun (ve üzerindeki yükün) ağırlığı (N), $S$ pistonun alanıdır (m²).

**Örnek 3.** Kütlesi 5 kg, alanı 50 cm² olan sürtünmesiz bir piston bir gazı kapatıyor. Açık hava basıncı $10^5$ Pa'dır. Gazın basıncı kaç Pa'dır? ($g = 10 \text{ m/s}^2$)

**Çözüm.**

1. Pistonun ağırlığı: $G = 5 \cdot 10 = 50$ N. Alan: $50 \text{ cm}^2 = 0{,}005 \text{ m}^2$.
2. Pistonun basıncı: $\frac{50}{0{,}005} = 10\,000$ Pa.
3. $P_{gaz} = 100\,000 + 10\,000 = 110\,000$ Pa.

Bu kap ısıtılırsa ya da musluktan gaz eklenirse gaz bir an için pistonu daha çok iter, piston **yukarı kayar**, hacim büyür ve basınç yeniden $P_0 + \frac{G}{S}$'ye döner. Basıncı ancak dıştaki etkenler değiştirir: pistonun üstüne ağırlık konursa ya da $P_0$ artarsa piston aşağı iner, gaz sıkışır, basıncı artar.

**Esnek balon.** Balonun lastiğinin direnci önemsenmezse içerideki gaz yalnızca açık havayla dengelenir:

$$P_{gaz} = P_0$$

Balona gaz eklenirse ya da balon ısıtılırsa balon **şişer**, basıncı değişmez. Balonun içindeki basıncın değişmesi için **dışarıdaki** basıncın değişmesi gerekir; balon yükseğe çıkarsa $P_0$ azalır, iç basınç da azalır ve balon büyür. Aynı fikir, bir kabı esnek bir zarla iki bölmeye ayırınca da geçerlidir: zar, iki yandaki basınçlar eşitlenene kadar esner ($P_X = P_Y$).

| Gaz ısıtılırsa ya da gaz eklenirse | Basınç | Hacim |
|---|---|---|
| Sabit hacimli kapalı kap | **Artar** | Değişmez |
| Sürtünmesiz pistonlu kap | Değişmez | **Artar** (piston yükselir) |
| Esnek balon | Değişmez | **Artar** (balon şişer) |

> **Tuzak:** "Isınan gazın basıncı her zaman artar" demek. Bu yalnızca hacim sabitse doğrudur. Piston ya da esnek balon varsa ısınan gaz genişler, basıncı **dışarıdaki basınca eşit kalır**.

## 5. Basınç ölçen aletler

**Manometre**, kapalı bir kaptaki gazın basıncını ölçer. U biçimli bir borunun içine cıva konur; bir kol gaz kabına bağlanır. Cıva hangi tarafta aşağıdaysa **o taraftan daha büyük basınç** bastırıyordur.

![Üç U borulu manometre. Birincisi kapalı uçlu: sağ kolun üstü kapalı ve boşluk var; cıva sağ kolda h kadar yukarıda; altında P gaz eşittir h. İkincisi açık uçlu: sağ kol açık, P0 bastırıyor; cıva sağ kolda h kadar yukarıda; altında P gaz eşittir P0 artı h. Üçüncüsü açık uçlu: cıva gaz tarafındaki kolda h kadar yukarıda; altında P gaz eşittir P0 eksi h.](gorsel/tyt-fizik/08-03-manometreler.svg "Alttaki kesikli çizgi boyunca iki kolda basınç eşittir. Kapalı uçta cıvanın üstü boşluktur; açık uçta cıvaya P0 bastırır.")

Hepsinde yöntem aynıdır: **alttaki cıva seviyesinden yatay bir çizgi çek**; bu çizgide iki koldaki basınçlar eşittir.

- **Kapalı uçlu:** Öbür kolun tepesi boşluktur. Gazı yalnızca $h$ yüksekliğindeki cıva dengeler: $P_{gaz} = h$ cm-Hg.
- **Açık uçlu, cıva gazdan uzak kolda yukarıda:** Gaz, hem $P_0$'ı hem $h$ cıvasını dengeler: $P_{gaz} = P_0 + h$.
- **Açık uçlu, cıva gaz tarafında yukarıda:** Gaz ile $h$ cıvası birlikte $P_0$'ı dengeler: $P_{gaz} = P_0 - h$.

**Örnek 4.** Açık hava basıncının 74 cm-Hg olduğu bir yerde açık uçlu bir manometrede cıva, gaz tarafındaki kolda öbür koldan 10 cm **aşağıdadır**. Gazın basıncı kaç cm-Hg'dir? Cıva gaz tarafında 10 cm yukarıda olsaydı ne olurdu?

**Çözüm.**

1. Cıvayı gaz itip aşağı indirmiş: gaz basıncı büyüktür. $P_{gaz} = 74 + 10 = 84$ cm-Hg.
2. Cıva gaz tarafında yukarıdaysa açık hava daha güçlü bastırıyordur: $P_{gaz} = 74 - 10 = 64$ cm-Hg.
3. Aynı 84 cm-Hg'lik gaz kapalı uçlu bir manometreye bağlansaydı iki kol arasındaki fark 84 cm olurdu.

| Alet | Neyi ölçer? | Nerede kullanılır? |
|---|---|---|
| Barometre | Açık hava basıncını | Hava durumu tahmini, Torricelli deneyi |
| Manometre | Kapalı kaptaki gazın basıncını | Araç lastiği, tüp, kompresör |
| Altimetre | Açık hava basıncından deniz seviyesine göre yüksekliği | Uçak, dağcı saati |
| Batimetre | Su basıncından derinliği | Denizaltı, dalgıç saati |

Altimetre aslında bir barometredir: bulunduğu yerin açık hava basıncını deniz seviyesindekiyle karşılaştırır ve farkı yüksekliğe çevirir. Batimetre de sıvı basıncının derinlikle artmasından yararlanır.

> **Tuzak:** "Manometre açık hava basıncını ölçer" demek. Açık hava basıncını **barometre**, kapalı kaptaki gazı **manometre** ölçer. Açık uçlu manometrede işareti ters koymak da sık hatadır: cıvanın hangi kolda **aşağıda** olduğuna bak; o taraftaki basınç büyüktür.

## 6. Basınç, kaynama ve erime

**Kaynama.** Bir sıvı, buharının basıncı üzerindeki basınca ulaşınca kaynar. Üstteki basınç azalırsa sıvı daha düşük sıcaklıkta kaynar.

- Dağın tepesinde açık hava basıncı düşüktür; su 100 °C'nin **altında** kaynar. Su daha çabuk kaynar ama yemek daha geç pişer, çünkü su daha soğuktur.
- **Düdüklü tencere** buharı içeride tutar, suyun üstündeki basıncı artırır; su ancak yaklaşık 120 °C'de kaynar. Daha sıcak su yemeği çabuk pişirir.

![Ocağın üstünde, kapağı sıkıca kapatılmış metal bir düdüklü tencere. Kapağın üstünde küçük bir buhar ağırlığı (supap) var.](gorsel/tyt-fizik/08-03-duduklu-tencere.jpg "Kapağın üstündeki supap buharı içeride tutar; içerideki basınç artınca suyun kaynama sıcaklığı 100 °C'nin üstüne çıkar. Görsel: Hustvedt, CC BY-SA 3.0.")

**Erime.** Basıncın erimeye etkisi, maddenin erirken hacminin büyüyüp küçülmesine bağlıdır.

| Madde türü | Örnek | Basınç artınca erime sıcaklığı |
|---|---|---|
| Erirken hacmi **küçülenler** | Buz, bizmut, antimon | **Düşer**: buz 0 °C'nin altında da eriyebilir |
| Erirken hacmi **büyüyenler** | Demir, bakır, gümüş | **Yükselir**: erimesi zorlaşır |

Kar topunu avucunda sıkıca bastırınca karın bir kısmı erir ve top yapışır; kar üzerinde basılan yerler daha çabuk erir. Yüksek dağlarda ise açık hava basıncı düşük olduğu için kar baharda bile erimeden kalabilir.

**Vurgun.** Derinde basınç yüksektir ve dalgıcın kanında azot gazı daha çok çözünür. Dalgıç hızla yüzeye çıkarsa basınç birden düşer, azot gaz hâline geçip damarlarda kabarcık oluşturur; buna **vurgun** denir. Dalgıçlar bu yüzden yavaş çıkar ve belirli derinliklerde bekler.

> **Tuzak:** "Basınç artınca bütün katıların erime sıcaklığı yükselir" demek. Buz gibi erirken hacmi küçülen maddelerde tersi olur: erime sıcaklığı **düşer**.

## ÖSYM tuzakları

> **Eğik tüpte $h$'nin değiştiğini sanmak.** Torricelli deneyinde tüpün eğimi, kalınlığı, biçimi cıvanın düşey yüksekliğini değiştirmez; yalnızca açık hava basıncı ve sıvının özkütlesi değiştirir.

> **Isınan gazın basıncının hep arttığını sanmak.** Sabit hacimli kapta artar; sürtünmesiz pistonlu kapta ve esnek balonda gaz genişler, basınç dıştaki basınca eşit kalır.

> **Celsius ile oran kurmak.** Gaz basıncı mutlak sıcaklıkla orantılıdır; 20 °C'den 40 °C'ye çıkmak sıcaklığı 2 katına çıkarmaz ($293 \to 313$ K).

> **Manometrede işareti ters koymak.** Cıva gaz tarafında aşağıdaysa $P_{gaz} = P_0 + h$, yukarıdaysa $P_0 - h$. Kapalı uçluda $P_0$ hiç yoktur: $P_{gaz} = h$.

> **Aletleri karıştırmak.** Barometre açık hava basıncını, manometre kapalı kaptaki gaz basıncını, altimetre yüksekliği, batimetre derinliği ölçer.

> **Yükseklik ile kaynama ilişkisini ters kurmak.** Yükseldikçe açık hava basıncı azalır, suyun kaynama sıcaklığı da **düşer**.

## Kendini dene

### Soru 1
Sabit sıcaklıkta, hacmi $6\text{ L}$ olan kapalı bir tüpteki gazın basıncı $2\text{ atm}$'dir. Bu gazın tamamı, sıcaklığı değiştirilmeden hacmi $1{,}5\text{ L}$ olan havası boşaltılmış başka bir kapalı tüpe aktarılıyor.

Yeni tüpteki gazın basıncı kaç atm olur?

A) 0,5
B) 2
C) 4
D) 8
E) 12

**Cevap:** D
**Çözüm:** Sıcaklık ve molekül sayısı sabitken kapalı kaptaki gazın basıncı hacimle ters orantılıdır. Hacim $\frac{6}{1{,}5} = 4$ kat küçüldüğü için basınç 4 katına çıkar: $2 \cdot 4 = 8\text{ atm}$. $0{,}5$ basıncı hacimle doğru orantılı almak, $4$ hacim oranını basınç sanmak, $12$ ise $2 \cdot 6$ çarpımını $1{,}5$'e bölmeyi unutmaktır.

### Soru 2
Basıncın katıların erime sıcaklığına etkisiyle ilgili,

I. Erirken hacmi küçülen buzun üzerindeki basınç artırılırsa erime sıcaklığı $0\text{ °C}$'nin altına düşer.
II. Basınç artırıldığında bütün katıların erime sıcaklığı yükselir.
III. Erirken hacmi büyüyen demirin üzerindeki basınç artırılırsa erime sıcaklığı düşer.

yargılarından hangileri doğrudur?

A) Yalnız I
B) Yalnız II
C) Yalnız III
D) I ve II
E) I, II ve III

**Cevap:** A
**Çözüm:** Buz gibi erirken hacmi küçülen maddelerde basınç artışı erimeyi kolaylaştırır ve erime sıcaklığını düşürür (I doğru). Bu durum her katı için aynı değildir (II yanlış); demir gibi erirken hacmi büyüyen katılarda basınç artışı erime sıcaklığını **yükseltir** (III yanlış). D'yi seçenler buzun istisna olduğunu gözden kaçırır.

### Soru 3
Günlük hayatta gaz ve sıvı basıncının etkileriyle ilgili,

I. Düdüklü tencere buharı içeride tutarak suyun üzerindeki basıncı artırır ve suyun $100\text{ °C}$'nin üstünde kaynamasını sağlar.
II. Yerden bırakılan esnek bir uçan balon yükseldikçe dış basınç azaldığı için balonun iç basıncı azalır ve hacmi büyür.
III. Derine dalan bir dalgıç hızla yüzeye çıktığında basıncın artması sonucu kanındaki azot gazı daha çok çözünür ve vurgun oluşur.

yargılarından hangileri doğrudur?

A) Yalnız I
B) Yalnız II
C) I ve II
D) I ve III
E) II ve III

**Cevap:** C
**Çözüm:** Düdüklü tencere içindeki basıncı yükselterek suyun kaynama sıcaklığını $100\text{ °C}$'nin üstüne çıkarır (I doğru). Yükselen esnek balonda dış basınç ($P_0$) azaldıkça iç basınç da azalır ve balon şişer (II doğru). Dalgıç yüzeye hızla çıkarken basınç **artmaz, birden düşer** ve kanda çözünmüş azot gaz kabarcığına dönüşerek vurgun oluşturur (III yanlış).

## Özet kartı

- Gaz basıncı moleküllerin çarpmalarından doğar. **Açık hava basıncı** havanın ağırlığından doğar ve yükseldikçe **azalır**.
- **Torricelli:** $P_0 = h \cdot d \cdot g$; deniz seviyesinde, 0 °C'de 1 atm = 76 cm-Hg. $h$ tüpün kalınlığına, biçimine, eğimine bağlı değildir; $P_0$'a ve sıvının özkütlesine bağlıdır.
- Sabit hacimli kapta gaz basıncı **mutlak sıcaklık** ve molekül sayısıyla doğru, hacimle ters orantılıdır.
- Pistonlu kapta $P_{gaz} = P_0 + \frac{G}{S}$, esnek balonda $P_{gaz} = P_0$: ısıtma ya da gaz ekleme hacmi büyütür, basıncı değiştirmez.
- Manometre: kapalı uçluda $P_{gaz} = h$; açık uçluda $P_0 \pm h$ (cıva gaz tarafında aşağıdaysa +). Barometre açık hava basıncını, altimetre yüksekliği, batimetre derinliği ölçer.
- Basınç azalınca kaynama sıcaklığı düşer (dağ), artınca yükselir (düdüklü tencere). Basınç, buzun erime sıcaklığını düşürür, demirinkini yükseltir.

## Sonraki adım

Alıştırmaya geç (aşağıdaki düğme). 12 soruda manometreden gaz basıncı okumayı, Torricelli deneyinde neyin neyi değiştirdiğini, pistonlu kap ve balon yorumlarını ve yükseklik–kaynama ilişkisini çalışacaksın. Bir sonraki derste **akışkan basıncını (Bernoulli ilkesi)** göreceksin: hareket eden hava ya da su, hızlandığı yerde daha az basınç yapar.
