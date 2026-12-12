---
baslik: Bileşik Olayların Olasılığı
ders: ayt-matematik
sure: 25 dk
kaynak: MEBİ Konu Özeti f0e7a0be9a
guncelleme: 2026-12-12
---
# Bileşik Olayların Olasılığı

<div class="giris" dir="rtl" lang="ar">

**الدرس ده عن إيه؟** عن الأحداث المركّبة (bileşik olaylar): لما حاجتين أو أكتر يحصلوا مع بعض أو ورا بعض، زي إنك ترمي الزهر مرتين، أو تسحب كورة من كيس وعلى حسب لونها تسحب من كيس تاني.

- هتتعلم ترسم شجرة الاحتمالات (ağaç diyagramı) وتكتب الاحتمال على كل فرع.
- هتعرف إنك بتضرب على طول الطريق الواحد، وبعدين تجمع الطرق اللي بتوصّل للنتيجة المطلوبة.
- هتحل أسئلة نقل كورة من كيس لكيس، وأسئلة «طالما النتيجة كانت كده، إيه احتمال إن البداية كانت كده؟».

**ليه مهم؟** أسئلة الأكياس والمراحل من أشهر أسئلة الاحتمالات في AYT، والشجرة بتخلّيها خطوات سهلة ومنظّمة.

ارسم الشجرة بإيدك في كل سؤال، وهتلاقي الحل بيطلع لوحده.

</div>

**Bu dersin sonunda:** birden çok aşamalı bir olayın olasılığını ağaç diyagramı kurarak, dallardaki olasılıkları çarpıp yolları toplayarak hesaplayabileceksin.

> **AYT'de yeri:** "Birinci torbadan çekilen topun rengine göre ikinci torbadan top çekiliyor", "bir torbadan diğerine top atılıp sonra çekiliyor", "zar 1 ya da 2 gelirse şu kutudan, aksi hâlde bu kutudan" gibi aşamalı sorular sık gelir. Bazen sonuç verilir ve "buna göre ilk çekilen topun kırmızı olma olasılığı" sorulur.

## Önce hatırla

<details><summary>Bağımsız olaylardan: $A$ ile $B$ bağımsız, $P(A) = 0{,}3$ ve $P(B) = 0{,}5$ ise $A$ ile $B$'nin birlikte gerçekleşme olasılığı kaçtır?</summary>
Bağımsız olaylarda $P(A \cap B) = P(A) \cdot P(B) = 0{,}3 \cdot 0{,}5 = 0{,}15$. Toplamak ($0{,}8$) "en az biri" sorusunda bile yanlıştır; orada ortak kısım çıkarılır: $0{,}8 - 0{,}15 = 0{,}65$.
</details>

<details><summary>Bağımlı olaylardan: 2 kırmızı ve 3 mavi top bulunan bir torbadan iadesiz art arda iki top çekiliyor. İkisinin de mavi olma olasılığı kaçtır?</summary>
Birinci mavi $\frac{3}{5}$; geriye 2 mavi, 4 top kalır: $\frac{2}{4}$. Çarpım $\frac{3}{5} \cdot \frac{2}{4} = \frac{3}{10}$. İkinci dalın olasılığı birinci sonuca bağlıdır; bu derste bu fikri daha uzun ağaçlara taşıyacaksın.
</details>

## Bileşik olay nedir?

**Örnek 1.** Bir zar arka arkaya iki kez atılıyor. Birinci atışta asal sayı, ikinci atışta çift sayı gelme olasılığı kaçtır?

Bu olay iki basit olaydan oluşur: "birincide asal" ($\{2, 3, 5\}$, olasılık $\frac{3}{6}$) ve "ikincide çift" ($\{2, 4, 6\}$, olasılık $\frac{3}{6}$). Atışlar birbirini etkilemez:

$$P = \frac{3}{6} \cdot \frac{3}{6} = \frac{1}{4}$$

**Örnek 2.** Özdeş topların bulunduğu iki torba var. Birinci torbadan bir top çekilip ikinci torbaya atılıyor, sonra ikinci torbadan bir top çekiliyor. İkinci çekilişin olasılıkları, birinci torbadan hangi rengin geldiğine bağlıdır.

**Tanım.** Birden fazla basit olaydan oluşan olaylara **bileşik olaylar** denir. Bileşik olaylarda iki ya da daha çok olay **birlikte** ya da **birbiri ardınca** gerçekleşir.

## Ağaç diyagramı

**Örnek.** Renkleri dışında özdeş toplar bulunan üç torba var:

| Torba | Yeşil | Mavi | Toplam |
|---|---|---|---|
| A | 4 | 5 | 9 |
| B | 6 | 3 | 9 |
| C | 2 | 4 | 6 |

A torbasından rastgele bir top çekiliyor. Çekilen top yeşilse B torbasından, maviyse C torbasından bir top çekiliyor. Son çekilen topun yeşil olma olasılığı kaçtır?

![Ağaç diyagramı. A torbasından Y dalı 4/9, M dalı 5/9. Y'den sonra B torbası: Y 6/9, M 3/9. M'den sonra C torbası: Y 2/6, M 4/6. Uçlarda çarpımlar: 8/27, 4/27, 5/27, 10/27. Yeşil biten iki uç yeşil renkte.](gorsel/ayt-matematik/07-03-torba-agac.svg "Yeşille biten iki yol var: üstteki 8/27 ve alttan ikinci 5/27. Dört ucun toplamı 27/27 = 1.")

**Çözüm adımları.**

1. Birinci aşama A torbası: yeşil $\frac{4}{9}$, mavi $\frac{5}{9}$.
2. İkinci aşamada torba değişir. Yeşil gelmişse B'den yeşil $\frac{6}{9}$; mavi gelmişse C'den yeşil $\frac{2}{6}$.
3. Her yol boyunca çarp: yeşil–yeşil $\frac{4}{9} \cdot \frac{6}{9} = \frac{8}{27}$; mavi–yeşil $\frac{5}{9} \cdot \frac{2}{6} = \frac{5}{27}$.
4. Sonu yeşil olan yolları topla:

$$P(\text{son top yeşil}) = \frac{4}{9} \cdot \frac{6}{9} + \frac{5}{9} \cdot \frac{2}{6} = \frac{8}{27} + \frac{5}{27} = \frac{13}{27}$$

**Kural.** Ağaç diyagramında:

- Her dalın üstüne, **o noktaya kadar olanlar bilindiğine göre** o dalın olasılığı yazılır. Bu bir koşullu olasılıktır.
- Bir noktadan çıkan dalların olasılıkları toplamı $1$'dir.
- Bir yolun olasılığı, yol üzerindeki dal olasılıklarının **çarpımıdır** (çarpma kuralı).
- İstenen sonuca giden farklı yolların olasılıkları **toplanır** (yollar ayrık olaylardır).

![Akış şeması: bileşik olay; 1. aşamaları sırala; 2. dalları çiz, olasılıkları yaz; 3. yol boyunca çarp; 4. istenen yolları topla. Koşul verilmiş mi? Evetse istenen yol bölü koşulun toplamı, hayırsa sonuç.](gorsel/ayt-matematik/07-03-adimlar.svg "Ağacın kendisi her soruda aynı biçimde kurulur. Değişen tek şey, sonunda hangi yolları topladığındır.")

## Torbadan torbaya top aktarma

**Örnek.** I. torbada 3 kırmızı (K) ve 2 beyaz (B), II. torbada 4 kırmızı ve 4 beyaz top var. I. torbadan rastgele bir top çekilip bakılmadan II. torbaya atılıyor. Sonra II. torbadan bir top çekiliyor. Bu topun kırmızı olma olasılığı kaçtır?

Aktarmadan sonra II. torbada artık **9** top vardır; içeriği atılan topun rengine bağlıdır:

- Kırmızı atıldıysa ($\frac{3}{5}$): II. torba 5 K, 4 B. Kırmızı çekme $\frac{5}{9}$.
- Beyaz atıldıysa ($\frac{2}{5}$): II. torba 4 K, 5 B. Kırmızı çekme $\frac{4}{9}$.

$$P(\text{K}) = \frac{3}{5} \cdot \frac{5}{9} + \frac{2}{5} \cdot \frac{4}{9} = \frac{15}{45} + \frac{8}{45} = \frac{23}{45}$$

![Ağaç diyagramı. I. torbadan K dalı 3/5, II. torba 5 K, 4 B olur; B dalı 2/5, II. torba 4 K, 5 B olur. İkinci aşamada K'den sonra K 5/9, B 4/9; B'den sonra K 4/9, B 5/9. Uçlarda 15/45, 12/45, 8/45, 10/45.](gorsel/ayt-matematik/07-03-aktarma-agac.svg "Kırmızı biten iki yolu topla: 15/45 + 8/45 = 23/45. Paydada 8 değil 9 var, çünkü torbaya bir top eklendi.")

## Sonuç biliniyorsa: ağaçtan koşullu olasılık

**Örnek.** İlk örnekte (A, B, C torbaları) son çekilen topun **yeşil olduğu biliniyor**. A torbasından çekilen topun da yeşil olma olasılığı kaçtır?

Koşul, örnek uzayı "son top yeşil" yollarına daraltır. Bu yolların toplamı $\frac{13}{27}$, bunlardan A'dan yeşil ile başlayanı $\frac{8}{27}$:

$$P(\text{A'dan yeşil} \mid \text{son yeşil}) = \frac{\frac{8}{27}}{\frac{13}{27}} = \frac{8}{13}$$

**Kural.** "Sonuç şu olduğuna göre başlangıcın şu olma olasılığı" sorulursa:

$$\frac{\text{koşulu sağlayan ve istenen yolun olasılığı}}{\text{koşulu sağlayan bütün yolların olasılıkları toplamı}}$$

Bu, koşullu olasılık dersindeki $P(A \mid B) = \frac{P(A \cap B)}{P(B)}$ formülünün ağaçtaki okunuşudur.

## Aynı deneyi tekrarlamak

**Örnek.** Bir zar üç kez atılıyor.

- **En az bir kez 6 gelme olasılığı:** Tümleyeni "hiç 6 gelmemesi"dir; her atışta $\frac{5}{6}$, atışlar bağımsız: $1 - \left(\frac{5}{6}\right)^3 = 1 - \frac{125}{216} = \frac{91}{216}$.
- **İlk 6'nın üçüncü atışta gelme olasılığı:** İlk iki atış 6 değil, üçüncü 6. Ağaçta tek yol: $\frac{5}{6} \cdot \frac{5}{6} \cdot \frac{1}{6} = \frac{25}{216}$.

**Kural.** Aşama sayısı arttığında bütün ağacı çizmek zorunda değilsin. "En az bir" için tümleyeni kullan; belli bir sıra isteniyorsa yalnız o yolu çarp.

## ÖSYM tuzakları

> **Yolları çarpmak, dalları toplamak:** Tersi doğrudur. Bir yol boyunca **çarp**, farklı yolları **topla**. $\frac{4}{9} + \frac{6}{9}$ gibi bir toplam anlamsızdır.

> **İkinci aşamada torbayı değiştirmemek:** Yeşil gelince B'ye, mavi gelince C'ye geçilir. Her iki dalda aynı torbanın olasılığını yazmak en sık hatadır.

> **Aktarmadan sonra paydayı güncellememek:** I. torbadan atılan top II. torbanın top sayısını bir artırır. $\frac{5}{9}$ yerine $\frac{4}{8}$ yazma.

> **Koşullu soruda koşulu unutmak:** "Son top yeşil olduğuna göre" denmişse cevap $\frac{8}{27}$ değil, $\frac{8}{27} \div \frac{13}{27} = \frac{8}{13}$'tür.

> **Torba seçimini eş olasılıklı sanmak:** Torba bir zarla ("1 ya da 2 gelirse I. torba") seçiliyorsa torbaların olasılığı $\frac{1}{2}$ değil, $\frac{2}{6}$ ve $\frac{4}{6}$'dır.

## Kendini dene

### Soru 1
Bir zar arka arkaya iki kez atılıyor.

Birinci atışta 5'ten küçük bir sayı, ikinci atışta 6 gelme olasılığı kaçtır?

A) $\frac{1}{36}$
B) $\frac{1}{18}$
C) $\frac{1}{12}$
D) $\frac{1}{9}$
E) $\frac{1}{6}$

**Cevap:** D
**Çözüm:** Birinci atışta $\{1, 2, 3, 4\}$: $\frac{4}{6}$. İkinci atışta 6: $\frac{1}{6}$. Atışlar bağımsız: $\frac{4}{6} \cdot \frac{1}{6} = \frac{4}{36} = \frac{1}{9}$. Yalnızca ikinci atışa bakan $\frac{1}{6}$, birinci atışta da tek bir sonuç isteniyormuş gibi hesaplayan $\frac{1}{36}$ bulur.

### Soru 2
I. torbada 2 kırmızı ve 3 beyaz, II. torbada 4 kırmızı ve 1 beyaz top vardır. Bir madenî para atılıyor; yazı gelirse I. torbadan, tura gelirse II. torbadan rastgele bir top çekiliyor.

Çekilen topun kırmızı olma olasılığı kaçtır?

A) $\frac{2}{5}$
B) $\frac{1}{2}$
C) $\frac{3}{5}$
D) $\frac{7}{10}$
E) $\frac{4}{5}$

**Cevap:** C
**Çözüm:** İki yol: yazı–kırmızı $\frac{1}{2} \cdot \frac{2}{5} = \frac{1}{5}$, tura–kırmızı $\frac{1}{2} \cdot \frac{4}{5} = \frac{2}{5}$. Toplam $\frac{3}{5}$. Yalnızca bir torbaya bakan $\frac{2}{5}$ ya da $\frac{4}{5}$ bulur; $\frac{2}{5}$ aynı zamanda beyaz çekme olasılığıdır.

### Soru 3
I. torbada 2 kırmızı ve 3 beyaz, II. torbada 4 kırmızı ve 1 beyaz top vardır. Bir madenî para atılıyor; yazı gelirse I. torbadan, tura gelirse II. torbadan rastgele bir top çekiliyor. Çekilen topun **kırmızı olduğu biliniyor**.

Bu topun I. torbadan çekilmiş olma olasılığı kaçtır?

A) $\frac{1}{5}$
B) $\frac{1}{3}$
C) $\frac{2}{5}$
D) $\frac{1}{2}$
E) $\frac{2}{3}$

**Cevap:** B
**Çözüm:** Kırmızı biten yolların toplamı $\frac{3}{5}$; bunlardan I. torbadan geleni $\frac{1}{5}$. $\frac{1}{5} \div \frac{3}{5} = \frac{1}{3}$. Koşulu kullanmayan $\frac{1}{5}$, paranın olasılığını yazan $\frac{1}{2}$, II. torbanın payını bulan $\frac{2}{3}$ seçer.

## Özet kartı

- Bileşik olay: birden çok basit olay birlikte ya da art arda gerçekleşir.
- Ağaçta her dal, o noktaya kadarki sonuç bilindiğine göre yazılan olasılıktır; bir noktadan çıkan dalların toplamı 1.
- Yol boyunca çarp, istenen sonuca giden yolları topla.
- Aktarmada ikinci torbanın içeriği ve top sayısı değişir.
- "Sonuç şu olduğuna göre" sorusu: istenen yol ÷ koşulu sağlayan yolların toplamı.
- Tekrarlı denemede "en az bir" $= 1 -$ "hiç".

## Sonraki adım

Alıştırmaya geç (aşağıdaki düğme). Sonraki ders **Deneysel ve Teorik Olasılık**: şimdiye kadar hesapladığın teorik olasılıkları, bir deneyi çok kez tekrarlayarak elde edilen deneysel sonuçlarla karşılaştıracaksın.
