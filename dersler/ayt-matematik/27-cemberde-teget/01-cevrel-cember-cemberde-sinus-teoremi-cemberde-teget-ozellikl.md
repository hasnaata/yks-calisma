---
baslik: Çevrel Çember, Çemberde Sinüs Teoremi, Çemberde Teğet Özellikleri, Üçgenin İç Teğet ve Dış Teğet Çemberleri
ders: ayt-matematik
sure: 25 dk
kaynak: MEBİ Konu Özeti 76d5c86724
guncelleme: 2026-12-12
---
# Çevrel Çember, Çemberde Sinüs Teoremi, Çemberde Teğet Özellikleri, Üçgenin İç Teğet ve Dış Teğet Çemberleri

<div class="giris" dir="rtl" lang="ar">

**الدرس ده عن إيه؟** عن الدواير اللي ليها علاقة بالمثلث: الدايرة اللي بتعدّي على رؤوسه (çevrel çember)، والدايرة اللي بتلمس أضلاعه من جوه (iç teğet çember)، والدايرة اللي بتلمس ضلع وامتداد الضلعين التانيين (dış teğet çember).

- هتعرف إن المماسين (teğet) اللي طالعين من نقطة بره الدايرة طولهم واحد، ودي أهم خاصية في الدرس.
- هتتعلم قانون الجيب (sinüs teoremi): كل ضلع على جيب الزاوية اللي قصاده = ضعف نصف قطر الدايرة المحيطة.
- هتعرف مركز كل دايرة فين: نقطة تقاطع المحاور العمودية للأضلاع (kenar orta dikme) أو منصّفات الزوايا (açıortay).

**ليه مهم؟** أسئلة المثلث والدايرة في AYT بتتحل كلها تقريبًا بخاصية أطوال المماسات دي، ومع قانون الجيب بتاخد نقط سهلة.

الدرس فيه قواعد كتير؛ ركّز في الأمثلة المحلولة وهتلاقيها سهلة.

</div>

**Bu dersin sonunda:** bir üçgenin çevrel, iç teğet ve dış teğet çemberinin merkezini bulabilecek; sinüs teoremiyle çevrel çemberin yarıçapını, teğet parçalarının eşitliğiyle de kenar uzunluklarını hesaplayabileceksin.

> **AYT'de yeri:** Şekilli uzunluk soruları gelir: "iç teğet çember kenarlara D, E, F'de değiyor, |AD| kaçtır?", "dörtgenin kenarlarına teğet çember var, x kaçtır?", "çevrel çemberin yarıçapı kaçtır?". Hemen hepsinde anahtar, **bir noktadan çizilen iki teğet parçasının eşit olmasıdır**.

## Önce hatırla

<details><summary>Teğet-kiriş ve iç-dış açıdan: Çemberin dışındaki bir noktadan çizilen iki teğet arasındaki açı 64° ise değme noktaları arasındaki küçük yay kaç derecedir?</summary>
İki teğette dış açı ile küçük yay bütünlerdir: $180^\circ - 64^\circ = 116^\circ$. Kontrol: büyük yay $244^\circ$, $\frac{244^\circ - 116^\circ}{2} = 64^\circ$.
</details>

<details><summary>Teğet-kiriş ve iç-dış açıdan: Teğet, değme noktasında yarıçapla kaç derecelik açı yapar?</summary>
$90^\circ$. Merkezden değme noktasına çizilen yarıçap teğete diktir. Bu derste her teğet sorusunda bu dik açıyı kullanacaksın.
</details>

## Üçgen ve üç çember

Bir üçgenle ilişkili üç çeşit çember var. Her birinin merkezi, üçgenin farklı yardımcı elemanlarının kesiştiği noktadır.

![Akış şeması: Üçgen ve çember. Çevrel çember, kenar orta dikmelerin kesiştiği yerdedir. İç teğet çember, iç açıortayların kesiştiği yerdedir. Dış teğet çember, bir iç ve iki dış açıortayın kesiştiği yerdedir.](gorsel/ayt-matematik/27-01-merkezler.svg "Köşelerden geçen çemberin merkezi köşelere, kenarlara değen çemberin merkezi kenarlara eşit uzaklıktadır.")

## Çevrel çember

**Örnek.** Dik kenarları $6$ ve $8$ olan dik üçgenin üç köşesinden geçen çemberin yarıçapı kaçtır?

Hipotenüs $\sqrt{6^2 + 8^2} = 10$. Dik açı çevre açıdır; $90^\circ$'lik çevre açı $180^\circ$'lik yayı, yani çapı görür. Hipotenüs çaptır: $2R = 10$, $R = 5$.

**Kural.** Bir üçgenin üç köşesinden geçen çembere üçgenin **çevrel çemberi** denir. Merkezi $O$, köşelere eşit uzaklıktadır: $|OA| = |OB| = |OC| = R$.

- Bir kenarın orta dikmesi, o kenarın uçlarına eşit uzaklıktaki noktalardan oluşur. Bu yüzden üç **kenar orta dikmesi** çevrel çemberin merkezinde kesişir.
- Dar açılı üçgende $O$ üçgenin içinde, dik üçgende **hipotenüsün orta noktasında** ($R = \frac{\text{hipotenüs}}{2}$), geniş açılı üçgende dışındadır.

![ABC üçgeni ve köşelerinden geçen çember. Üç kenarın orta noktasından çıkan mavi kesikli dikmeler O noktasında kesişiyor; orta noktalarda dik açı işaretleri var. O'dan A, B ve C'ye kırmızı, R etiketli doğru parçaları.](gorsel/ayt-matematik/27-01-cevrel.svg "Üç mavi orta dikme aynı noktada, O'da kesişir. Üç kırmızı parça eşittir: R.")

## Çemberde sinüs teoremi

**Örnek.** Bir $ABC$ üçgeninin çevrel çemberinin yarıçapı $4$ ve $m(\widehat{B}) = 45^\circ$ ise $|AC|$ kaçtır?

$B$ açısının karşısındaki kenar $b = |AC|$:

$$\frac{b}{\sin B} = 2R \quad\Rightarrow\quad b = 2 \cdot 4 \cdot \sin 45^\circ = 8 \cdot \frac{\sqrt{2}}{2} = 4\sqrt{2}$$

**Kural.** $R$ yarıçaplı çevrel çemberi olan $ABC$ üçgeninde kenarlar $a = |BC|$, $b = |AC|$, $c = |AB|$ ise

$$\frac{a}{\sin A} = \frac{b}{\sin B} = \frac{c}{\sin C} = 2R$$

Neden: $B$'den geçen çapın öbür ucu $D$ olsun. $\widehat{BDC}$ ile $\widehat{A}$ aynı $BC$ yayını gören çevre açılardır, eşittir. Çapı gören $\widehat{BCD}$ dik açıdır. $BCD$ dik üçgeninde $\sin A = \frac{a}{2R}$.

**Örnek 2.** $|BC| = 6$ ve $m(\widehat{A}) = 60^\circ$ ise $2R = \frac{6}{\sqrt{3}/2} = \frac{12}{\sqrt{3}} = 4\sqrt{3}$, yani $R = 2\sqrt{3}$.

## Teğet parçaları eşittir

**Örnek.** $O$ merkezli, yarıçapı $5$ olan çembere $|OA| = 13$ uzaklıktaki $A$ noktasından teğetler çiziliyor; değme noktaları $B$ ve $C$. $|AB|$ kaçtır?

$OB \perp AB$ olduğundan $OBA$ dik üçgendir: $|AB| = \sqrt{13^2 - 5^2} = \sqrt{144} = 12$. Aynı hesap $C$ için de geçerli: $|AC| = 12$.

![O merkezli çember ve dışındaki A noktası. A'dan çizilen iki mavi teğet çembere B ve C'de değiyor, ikisi de x etiketli. O'dan B ve C'ye kırmızı r yarıçapları, B ve C'de dik açı işaretleri. O ile A kesikli doğruyla birleştirilmiş; A'daki açı ve O'daki açı bu doğruyla iki eşit parçaya bölünmüş.](gorsel/ayt-matematik/27-01-teget-parca.svg "OBA ve OCA dik üçgenleri eş: yarıçaplar eşit, OA ortak. Bu yüzden teğet parçaları eşit, OA da iki açıyı ortadan böler.")

**Kural.** Bir çembere dışındaki bir $A$ noktasından çizilen iki teğet parçasının uzunlukları eşittir:

$$|AB| = |AC|, \qquad m(\widehat{BAO}) = m(\widehat{CAO}), \qquad m(\widehat{AOB}) = m(\widehat{AOC})$$

Yani $[AO]$ hem $A$ açısının hem $\widehat{BOC}$ merkez açısının açıortayıdır.

**Örnek 2.** Teğetler arasındaki açı $90^\circ$ ve yarıçap $4$ ise $ABOC$ dörtgeninin dört açısı da $90^\circ$ olur ve $|OB| = |OC|$: dörtgen karedir. $|AB| = |AC| = 4$.

**Örnek 3 (teğetler dörtgeni).** $ABCD$ dörtgeninin dört kenarı da bir çembere teğettir. Her köşeden çizilen iki teğet parçası eşit olduğundan, karşılıklı kenarların toplamı eşittir:

$$|AB| + |CD| = |BC| + |DA|$$

$|AB| = 5$, $|BC| = 8$, $|CD| = 7$ ise $5 + 7 = 8 + |DA|$, $|DA| = 4$.

## Üçgenin iç teğet çemberi

Üçgenin üç kenarına da teğet olan çembere **iç teğet çember** denir. Merkezi $I$ üç kenara eşit uzaklıktadır; bu uzaklık yarıçap $r$'dir. Açıortay üzerindeki her nokta açının kollarına eşit uzaklıkta olduğu için $I$, **iç açıortayların kesim noktasıdır**.

![ABC üçgeni ve içine çizilmiş çember; çember AB'ye D'de, AC'ye E'de, BC'ye F'de değiyor. Köşelerden I merkezine kesikli açıortaylar. AD ve AE kırmızı ve x, BD ve BF yeşil ve y, CF ve CE mavi ve z etiketli. I'dan F'ye r yarıçapı.](gorsel/ayt-matematik/27-01-ic-teget.svg "Aynı renkteki iki parça aynı köşeden çizilen teğet parçalarıdır, eşittir: x, y, z.")

Her köşeden çizilen iki teğet parçası eşittir: $|AD| = |AE| = x$, $|BD| = |BF| = y$, $|CE| = |CF| = z$. Ayrıca $|ID| = |IE| = |IF| = r$.

**Örnek.** $|AB| = 7$, $|BC| = 8$, $|AC| = 9$ ise $x$, $y$, $z$ kaçtır?

$$x + y = 7, \qquad y + z = 8, \qquad x + z = 9$$

Üçünü topla: $2(x + y + z) = 24$, $x + y + z = 12$. Bu, çevrenin yarısıdır; $u$ ile gösterilir. Sonra:

$$x = 12 - 8 = 4, \qquad y = 12 - 9 = 3, \qquad z = 12 - 7 = 5$$

**Kural.** $u = \frac{a + b + c}{2}$ olmak üzere bir köşeden iç teğet çembere çizilen teğet parçası, $u$ eksi **o köşenin karşısındaki kenardır**: $|AD| = |AE| = u - a$, $|BD| = |BF| = u - b$, $|CE| = |CF| = u - c$.

İki ek bilgi daha:

- **Alan $= r \cdot u$.** $I$'yı köşelere bağla; üçgen, yükseklikleri $r$ olan üç üçgene ayrılır: $\frac{a \cdot r}{2} + \frac{b \cdot r}{2} + \frac{c \cdot r}{2} = r \cdot u$. Dik kenarları $6$ ve $8$ olan dik üçgende alan $24$, $u = 12$, $r = 2$. Dik üçgende kısa yol: $r = \frac{\text{dik kenarlar toplamı} - \text{hipotenüs}}{2} = \frac{6 + 8 - 10}{2} = 2$.
- **$m(\widehat{BIC}) = 90^\circ + \frac{m(\widehat{A})}{2}$.** $IBC$ üçgeninde $I$'daki açı $180^\circ - \frac{B + C}{2} = 180^\circ - \frac{180^\circ - A}{2}$. Örneğin $m(\widehat{A}) = 50^\circ$ ise $m(\widehat{BIC}) = 115^\circ$.

## Üçgenin dış teğet çemberi

Üçgenin bir kenarına ve öbür iki kenarın **uzantılarına** teğet olan çembere **dış teğet çember** denir. Her üçgenin üç dış teğet çemberi vardır; her kenar için bir tane.

$[BC]$'ye teğet olan dış teğet çemberin merkezi, **$A$ açısının iç açıortayı** ile **$B$ ve $C$ açılarının dış açıortaylarının** kesim noktasıdır. Üç açıortay bu noktada kesişir.

![ABC üçgeni; A sol altta. A'dan B'ye ve C'ye giden ışınlar uzatılmış. Çember BC kenarına T'de, AB uzantısına K'de, AC uzantısına L'de değiyor. AK ve AL kırmızı ve u etiketli. A'dan O merkezine mavi kesikli iç açıortay, B'den ve C'den O'ya yeşil kesikli dış açıortaylar.](gorsel/ayt-matematik/27-01-dis-teget.svg "A'dan dış teğet çembere çizilen teğet parçaları AK ve AL, çevrenin yarısına (u) eşittir.")

**Kural.** $A$'dan bu çembere çizilen teğet parçası **çevrenin yarısına** eşittir: $|AK| = |AL| = u$.

Neden: $|BK| = |BT|$ ve $|CL| = |CT|$ (aynı köşeden teğetler). O hâlde

$$|AK| + |AL| = (c + |BT|) + (b + |CT|) = b + c + a = 2u$$

ve $|AK| = |AL|$ olduğu için ikisi de $u$'dur. Buradan $|BT| = |BK| = u - c$ ve $|CT| = |CL| = u - b$ çıkar.

**Örnek.** $|AB| = 5$, $|AC| = 6$, $|BC| = 7$ ise $u = 9$: $|AK| = |AL| = 9$, $|BT| = 9 - 5 = 4$, $|CT| = 9 - 6 = 3$. Kontrol: $4 + 3 = 7 = |BC|$.

## ÖSYM tuzakları

> **$2R$ ile $R$'yi karıştırmak:** Sinüs teoreminde ortak oran çaptır. $\frac{a}{\sin A} = 12$ ise $R = 6$'dır.

> **Teğet parçasını yanlış kenardan çıkarmak:** İç teğet çemberde $A$'dan çizilen parça $u - a$'dır; $a$, $A$'nın **karşısındaki** kenar $|BC|$'dir. Komşu kenarı çıkaran yanlış bulur.

> **İç teğet ile dış teğet parçasını karıştırmak:** $A$'dan iç teğet çembere parça $u - a$, $A$'nın karşısındaki dış teğet çembere parça $u$'dur.

> **Çevrel ve iç teğet merkezini karıştırmak:** Kenar orta dikmelerin kesişimi köşelere (çevrel), açıortayların kesişimi kenarlara (iç teğet) eşit uzaklıktadır.

> **Teğetler dörtgeninde komşu kenarları toplamak:** Eşitlik **karşılıklı** kenarlar içindir: $|AB| + |CD| = |BC| + |DA|$.

## Kendini dene

### Soru 1
$ABC$ üçgeninde $|BC| = 10$ ve $m(\widehat{A}) = 150^\circ$'dir. Üçgenin çevrel çemberinin yarıçapı kaçtır?

A) $5$
B) $5\sqrt{3}$
C) $10$
D) $10\sqrt{3}$
E) $20$

**Cevap:** C
**Çözüm:** $\sin 150^\circ = \sin 30^\circ = \frac{1}{2}$. $2R = \frac{10}{1/2} = 20$, $R = 10$. $20$ çaptır; $10\sqrt{3}$, $\sin 150^\circ$ yerine $\cos 30^\circ$ almaktan gelir.

### Soru 2
Bir üçgenin çevresi $24$ cm, alanı $36$ cm²'dir. Bu üçgenin iç teğet çemberinin yarıçapı kaç cm'dir?

A) $\frac{3}{2}$
B) $3$
C) $6$
D) $12$
E) $24$

**Cevap:** B
**Çözüm:** Alan $= r \cdot u$ ve $u = \frac{24}{2} = 12$: $36 = r \cdot 12$, $r = 3$. $\frac{3}{2}$, alanı çevrenin yarısı yerine tamamına bölmektir; $12$, $u$'nun kendisidir.

### Soru 3
Bir $ABC$ üçgeninin çevrel çemberinin merkezi $[BC]$ kenarının orta noktasıdır. Buna göre $m(\widehat{BAC})$ kaç derecedir?

A) $30$
B) $45$
C) $60$
D) $90$
E) $120$

**Cevap:** D
**Çözüm:** Merkez $[BC]$ üzerindeyse $[BC]$ çevrel çemberin çapıdır. $\widehat{BAC}$ çapı gören çevre açıdır: $\frac{180^\circ}{2} = 90^\circ$. Üçgen $A$ köşesinde dik açılıdır.

## Özet kartı

- Çevrel çember: merkezi kenar orta dikmelerin kesişimi; dik üçgende $R = \frac{\text{hipotenüs}}{2}$.
- Sinüs teoremi: $\frac{a}{\sin A} = \frac{b}{\sin B} = \frac{c}{\sin C} = 2R$.
- Dıştaki bir noktadan iki teğet parçası eşittir; $OA$ açıortaydır; teğetler dörtgeninde karşılıklı kenar toplamları eşittir.
- İç teğet çember: merkezi iç açıortayların kesişimi; $A$'dan teğet parçası $u - a$; alan $= r \cdot u$; $m(\widehat{BIC}) = 90^\circ + \frac{A}{2}$.
- Dış teğet çember: merkezi bir iç ve iki dış açıortayın kesişimi; $A$'dan teğet parçası $u$.
- Teğet gördüğün yerde yarıçapı çiz: dik açı ve eşit parçalar çıkar.

## Sonraki adım

Alıştırmaya geç (aşağıdaki düğme). Sonraki ders **Dairenin Çevresi ile Daire Diliminin Çevresi**: çemberin kendisinden çevre uzunluğuna geçeceksin; merkez açı ve yay bilgisi orada yay uzunluğunu hesaplamanın temeli olacak.
