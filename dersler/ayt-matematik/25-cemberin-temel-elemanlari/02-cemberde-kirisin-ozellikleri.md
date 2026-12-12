---
baslik: Çemberde Kirişin Özellikleri
ders: ayt-matematik
sure: 20 dk
kaynak: MEBİ Konu Özeti 5cd0eda3c7
guncelleme: 2026-12-12
---
# Çemberde Kirişin Özellikleri

<div class="giris" dir="rtl" lang="ar">

**الدرس ده عن إيه؟** عن الوتر (kiriş) في الدايرة (çember)، يعني الخط اللي بيوصل بين نقطتين على الدايرة، وعلاقته بالمركز (merkez).

- هتعرف إن العمود (dikme) اللي نازل من المركز على الوتر بيقسمه نصين متساويين بالظبط.
- هتتعلم تعمل مثلث قايم (dik üçgen) من نص الوتر وبُعده عن المركز ونصف القطر (yarıçap)، وتحسب أي طول فيهم بفيثاغورس (Pisagor).
- هتعرف إن الأوتار المتساوية بتبقى على نفس البُعد من المركز، وإن الوتر الأطول بيبقى أقرب للمركز.

**ليه مهم؟** أغلب أسئلة الدايرة في AYT بتبدأ بالخطوة دي: تنزّل عمود من المركز على الوتر وتكمّل الحل بالمثلث القايم.

الدرس قصير وكل قاعدة معاها رسمة ومثال محلول، فخد وقتك وارسم معانا.

</div>

**Bu dersin sonunda:** merkezden kirişe dikme indirip yarıçap, kiriş uzunluğu ve kirişin merkeze uzaklığından bilinmeyeni bulabilecek, kirişlerin uzunluklarını merkeze uzaklıklarıyla karşılaştırabileceksin.

> **AYT'de yeri:** Çember sorularının çoğu "merkezden kirişe dikme indir, dik üçgen kur" adımıyla başlar. Bu dersten doğrudan gelen kalıplar: "yarıçapı ve kirişin merkeze uzaklığı verilen kirişin uzunluğu", "paralel iki kiriş arasındaki uzaklık", "eşit kirişlerin merkeze uzaklıkları eşit olduğuna göre $x$ kaçtır?" ve "çember içindeki bir noktadan geçen en kısa kiriş".

## Önce hatırla

<details><summary>Çemberin temel elemanlarından: Yarıçapı 6 cm olan bir çemberin merkezine 4 cm uzaklıktaki bir doğru çemberi kaç noktada keser?</summary>
Doğrunun merkeze uzaklığı $h = 4$, yarıçap $r = 6$. $h < r$ olduğu için doğru çemberi **iki noktada** keser. $h = r$ olsaydı teğet olurdu (bir ortak nokta), $h > r$ olsaydı hiç kesmezdi.
</details>

<details><summary>Çemberin temel elemanlarından: Çap nedir, uzunluğu kaçtır ve çember çapla nasıl bölünür?</summary>
Merkezden geçen kirişe **çap** denir; uzunluğu $2r$'dir. Çap, çemberi ölçüleri $180^\circ$ olan iki eş yaya ayırır, çünkü bütün çember $360^\circ$'dir.
</details>

## Merkezden kirişe dikme kirişi ortalar

Hatırla: **kiriş**, çember üzerindeki iki noktayı birleştiren doğru parçasıdır. Bu derste kirişin merkezle ilişkisine bakacağız.

**Örnek.** O merkezli, yarıçapı $5$ cm olan çemberde $[AB]$ kirişinin merkeze uzaklığı $3$ cm'dir. $|AB|$ kaç cm'dir?

Merkezden kirişe dikme indir, ayağına $H$ de. $O$'yu kirişin ucu $B$'ye birleştir: $|OB| = r = 5$. $OHB$ bir dik üçgendir:

$$|HB|^2 = |OB|^2 - |OH|^2 = 25 - 9 = 16 \quad\Rightarrow\quad |HB| = 4$$

Dikme kirişi iki eş parçaya böldüğü için $|AH| = |HB| = 4$, yani $|AB| = 8$ cm.

![O merkezli çemberde yatay AB kirişi. O'dan kirişe kırmızı dikme iniyor, ayağı H, uzunluğu d. O'dan B'ye yeşil yarıçap r. H'de dik açı işareti, AH ve HB üzerinde eşitlik çentikleri var.](gorsel/ayt-matematik/25-02-dikme.svg "OHB dik üçgeninde dik kenarlar d ve yarım kiriş, hipotenüs yarıçaptır. Çentikler AH ile HB'nin eşit olduğunu gösterir.")

**Neden?** $|OA| = |OB| = r$ olduğundan $OAB$ ikizkenar üçgendir. İkizkenar üçgende tepeden tabana inen yükseklik aynı zamanda kenarortaydır; bu yüzden $H$, $[AB]$'nin orta noktasıdır.

**Kural.** O merkezli çemberde $[AB]$ bir kiriş, $[OH] \perp [AB]$ olsun.

- Merkezden kirişe indirilen dikme kirişi **iki eş parçaya** böler: $|AH| = |HB|$.
- Tersi de doğrudur: merkez ile kirişin **orta noktasını** birleştiren doğru kirişe **diktir**.
- Bu yüzden bir kirişin orta dikmesi her zaman çemberin merkezinden geçer.
- Kirişin merkeze uzaklığı $d$, yarıçap $r$ ise:

$$r^2 = d^2 + \left(\frac{|AB|}{2}\right)^2$$

**Örnek 2.** Uzunluğu $18$ cm olan bir kirişin merkeze uzaklığı $12$ cm ise yarıçap: yarım kiriş $9$, $r^2 = 12^2 + 9^2 = 144 + 81 = 225$, $r = 15$ cm.

![Akış şeması: Kiriş sorusu; merkezden kirişe dikme indir; kiriş iki eş parçaya bölünür; merkezi kirişin ucuna birleştir; dik üçgen kur: r kare eşittir d kare artı yarı kiriş kare.](gorsel/ayt-matematik/25-02-adimlar.svg "Kiriş sorularında ilk iş hep aynıdır: dikmeyi ve yarıçapı çiz, dik üçgeni gör.")

> **Tuzak:** Pisagor'a **kirişin tamamını** yazmak. Dik üçgenin kenarı kirişin yarısıdır. $|AB| = 18$ ise üçgende $9$ kullanılır, $18$ değil.

## Eşit kirişler merkeze eşit uzaklıktadır

**Örnek.** Yarıçapı $10$ cm olan bir çemberde $[AB]$ ve $[CD]$ kirişlerinin ikisinin de uzunluğu $12$ cm'dir. Merkezden kirişlere indirilen dikmelerin ayakları $L$ ve $K$ ise $|OL|$ ve $|OK|$ kaçtır?

Her kiriş için aynı dik üçgen kurulur: yarım kiriş $6$, hipotenüs $10$. $|OL|^2 = 100 - 36 = 64$, $|OL| = 8$. Aynı hesap $[CD]$ için de yapılır: $|OK| = 8$. Kirişler eşit olunca dik üçgenler de eş olur.

![O merkezli çemberde iki mavi kiriş: alttaki yatay CD, sağ üstteki eğik AB. O'dan iki kirişe kırmızı dikmeler iniyor, ayakları K ve L; iki dikmede de çift çentik var. Kirişlerin yarılarında tek çentikler var.](gorsel/ayt-matematik/25-02-esit-kirisler.svg "Çift çentikler OK ile OL'nin eşit olduğunu gösterir. Kirişler nerede durursa dursun, uzunlukları eşitse merkeze uzaklıkları da eşittir.")

**Kural.** Aynı çemberde:

- $|AB| = |CD|$ ise $|OK| = |OL|$ olur (eşit kirişler merkeze eşit uzaklıktadır).
- Tersi de doğrudur: merkeze eşit uzaklıktaki kirişlerin uzunlukları eşittir.

Sorularda genellikle $|OK|$ ve $|OL|$ cebirsel ifadeyle verilir; kirişler eşitse bu iki ifadeyi eşitleyip bilinmeyeni bulursun.

## Uzun kiriş merkeze daha yakındır

**Örnek.** Yarıçapı $5$ olan çemberde merkeze $3$ birim uzaklıktaki kirişin uzunluğu $8$, merkeze $4$ birim uzaklıktakinin uzunluğu $6$'dır (ikisi de $3$–$4$–$5$ üçgeninden).

![O merkezli çemberde iki kiriş. Alttaki mavi CD kirişinin uzunluğu 8, merkeze uzaklığı 3. Sağ üstteki yeşil AB kirişinin uzunluğu 6, merkeze uzaklığı 4. Uzaklıklar kesikli dikmelerle gösterilmiş.](gorsel/ayt-matematik/25-02-uzun-kisa.svg "Uzun kiriş (CD) merkeze daha yakın, kısa kiriş (AB) merkeze daha uzak.")

$r$ sabitken $d^2 + \left(\frac{|AB|}{2}\right)^2 = r^2$ eşitliğinde $d$ büyüdükçe yarım kiriş küçülür. Uzaklık ile uzunluk ters yönde değişir.

**Kural.** Aynı çemberde iki kirişten **uzun olanı merkeze daha yakındır**:

$$|AB| < |CD| \iff |OL| > |OK|$$

| Kirişin merkeze uzaklığı | Kiriş |
|---|---|
| $d = 0$ | Merkezden geçer: **çap**, en uzun kiriş ($2r$) |
| $0 < d < r$ | Uzaklık arttıkça kiriş kısalır |
| $d \to r$ | Kiriş çok kısalır; $d = r$ olduğunda doğru artık teğettir |

## Çember içindeki bir noktadan geçen kirişler

**Örnek.** Yarıçapı $5$ olan O merkezli çemberin içinde, merkeze uzaklığı $3$ olan bir $P$ noktası var. $P$'den geçen kirişlerin en uzunu ve en kısası kaçtır?

- **En uzun** kiriş, $P$'den geçen **çaptır**: $10$.
- **En kısa** kiriş, $[OP]$'ye $P$ noktasında **dik** olan kiriştir. Bu kirişin merkeze uzaklığı $|OP| = 3$'tür ve $P$ onun orta noktasıdır: yarım kiriş $\sqrt{25 - 9} = 4$, kiriş $8$.

![O merkezli çemberde O'dan 3 birim sağda P noktası. P'den geçen yatay mavi çap en uzun kiriş, P'de OP'ye dik kırmızı kiriş en kısa kiriş olarak yazılı. P'den geçen kesikli gri eğik bir kiriş de var.](gorsel/ayt-matematik/25-02-en-kisa.svg "P'den geçen her kirişin merkeze uzaklığı en çok OP kadardır. Uzaklık en büyük olunca kiriş en kısa olur.")

**Neden en kısa?** $P$'den geçen herhangi bir kirişin merkeze uzaklığı en çok $|OP|$ olabilir (merkezden kirişe dikme, $[OP]$'den uzun olamaz). Uzaklık en büyükken kiriş en kısadır.

**Tam sayı uzunluklu kirişleri saymak.** $P$'den geçen kirişlerin uzunlukları $8$ ile $10$ arasındaki bütün değerleri alır. $8$ (en kısa) ve $10$ (çap) birer tanedir. Aradaki her uzunluk için $[OP]$ doğrusuna göre simetrik **iki** kiriş vardır. Uzunluğu tam sayı olan kirişler: $8$ (1 tane), $9$ (2 tane), $10$ (1 tane), toplam **4** kiriş.

> **Tuzak:** Tam sayı uzunluklu kiriş sayısını sorarken uzunluk sayısını (burada 3) cevap vermek. En kısa ve en uzun dışındaki her uzunluk **iki** kirişle elde edilir.

## ÖSYM tuzakları

> **Yarım kiriş yerine kirişin tamamı:** $r^2 = d^2 + \left(\frac{\ell}{2}\right)^2$; kirişin yarısını kullan. Seçeneklerde bu hatanın sonucu mutlaka bulunur.

> **Çapı yarıçap sanmak:** "Çapı 26 olan çember" diyorsa $r = 13$'tür. Soruyu okurken çap mı yarıçap mı yazdığına bak.

> **Paralel kirişlerde tek durum düşünmek:** Merkeze uzaklıkları $d_1$ ve $d_2$ olan paralel iki kiriş arasındaki uzaklık, kirişler merkezin **aynı tarafındaysa** $|d_1 - d_2|$, **farklı taraflarındaysa** $d_1 + d_2$'dir. Soruda hangi durum verildiğine bak.

> **Kural yönünü ters çevirmek:** Uzun kiriş merkeze **yakındır**. "Uzun kiriş, uzak" diye düşünen sıralama sorusunda ters cevabı işaretler.

> **Kiriş sayısında simetriyi unutmak:** İç noktadan geçen ve aynı uzunlukta olan kirişler (çap ve en kısa kiriş hariç) ikişer tanedir.

## Kendini dene

### Soru 1
Yarıçapı $41$ cm olan bir çemberde uzunluğu $80$ cm olan bir kirişin merkeze uzaklığı kaç cm'dir?

A) $8$
B) $9$
C) $18$
D) $31$
E) $40$

**Cevap:** B
**Çözüm:** Yarım kiriş $40$, hipotenüs $41$: $d^2 = 41^2 - 40^2 = 1681 - 1600 = 81$, $d = 9$. $40$ yarım kirişin kendisidir; $18$, $9$'u iki katına çıkarmaktır.

### Soru 2
O merkezli, yarıçapı $15$ cm olan çemberin içinde $|OP| = 9$ cm olacak biçimde bir $P$ noktası alınıyor.

Buna göre $P$ noktasından geçen kirişlerden en kısasının uzunluğu kaç cm'dir?

A) $9$
B) $12$
C) $18$
D) $24$
E) $30$

**Cevap:** D
**Çözüm:** En kısa kiriş $[OP]$'ye $P$'de diktir ve merkeze uzaklığı $9$'dur: yarım kiriş $\sqrt{225 - 81} = 12$, kiriş $24$. $12$ yarım kiriştir; $30$, $P$'den geçen en uzun kiriş olan çaptır.

### Soru 3
Yarıçapı $17$ cm olan bir çemberde uzunlukları $16$ cm ve $30$ cm olan iki kiriş birbirine paraleldir ve merkezin **farklı taraflarında** bulunur.

Buna göre bu iki kiriş arasındaki uzaklık kaç cm'dir?

A) $7$
B) $8$
C) $15$
D) $17$
E) $23$

**Cevap:** E
**Çözüm:** $16$ cm'lik kirişin merkeze uzaklığı $\sqrt{289 - 64} = 15$, $30$ cm'lik kirişinki $\sqrt{289 - 225} = 8$. Farklı taraflarda oldukları için uzaklık $15 + 8 = 23$ cm. $7$, aynı taraftaki durumun ($15 - 8$) cevabıdır.

## Özet kartı

- Merkezden kirişe dikme kirişi iki eş parçaya böler; merkez ile kirişin orta noktasını birleştiren doğru kirişe diktir.
- $r^2 = d^2 + \left(\frac{\ell}{2}\right)^2$: yarıçap, merkeze uzaklık ve **yarım** kiriş bir dik üçgen kurar.
- Eşit kirişler merkeze eşit uzaklıktadır; tersi de doğrudur.
- Uzun kiriş merkeze daha yakındır; en uzun kiriş çaptır.
- İç noktası $P$ olan kirişlerde en uzunu çap, en kısası $[OP]$'ye dik olan kiriştir.
- Paralel iki kiriş arası: aynı tarafta $|d_1 - d_2|$, farklı tarafta $d_1 + d_2$.

## Sonraki adım

Alıştırmaya geç (aşağıdaki düğme). Sonraki ders **Çemberde Merkez Açı ve Çevre Açı**: bugün merkezden kirişin uçlarına çizdiğin iki yarıçap arasındaki açı, bir merkez açıdır. Bu açının gördüğü yay ile ilişkisini öğreneceksin.
