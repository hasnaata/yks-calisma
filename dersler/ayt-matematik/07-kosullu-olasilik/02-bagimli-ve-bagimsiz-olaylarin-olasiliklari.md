---
baslik: Bağımlı ve Bağımsız Olayların Olasılıkları
ders: ayt-matematik
sure: 25 dk
kaynak: MEBİ Konu Özeti 3415a414a4
guncelleme: 2026-12-12
---
# Bağımlı ve Bağımsız Olayların Olasılıkları

<div class="giris" dir="rtl" lang="ar">

**الدرس ده عن إيه؟** عن حدثين: هل واحد فيهم بيأثّر على التاني ولا لأ؟ لو مش بيأثّر يبقوا أحداث مستقلة (bağımsız olaylar)، ولو بيأثّر يبقوا أحداث تابعة (bağımlı olaylar).

- هتعرف إن في الأحداث المستقلة احتمال إنهم يحصلوا مع بعض بيساوي حاصل ضرب الاحتمالين.
- هتتعلم تحسب «الاتنين» (ikisi de)، «واحد على الأقل» (en az biri)، و«واحد بس» (yalnız biri) من غير ما تلخبط بينهم.
- هتفرّق بين السحب مع الإرجاع (iadeli) والسحب من غير إرجاع (iadesiz)، وتستخدم التوافيق (kombinasyon) في الحساب.

**ليه مهم؟** أسئلة الاحتمالات في AYT كتير منها مبنية على السحب من كيس أو رمي زهر وعملة، والفرق بين المستقل والتابع هو مفتاح الحل.

الحسابات هنا بسيطة، المهم تفهم الموقف الأول وبعدين تختار القاعدة.

</div>

**Bu dersin sonunda:** iki olayın bağımlı mı bağımsız mı olduğuna karar verebilecek, bağımsız olaylarda "ikisi de", "en az biri" ve "yalnız biri" olasılıklarını, bağımlı olaylarda iadesiz çekiliş olasılıklarını hesaplayabileceksin.

> **AYT'de yeri:** Olasılık sorularının çoğu iki ya da daha çok olayın birlikte gerçekleşmesini sorar: "iki atıcıdan en az birinin hedefi vurma olasılığı", "torbadan iadesiz çekilen iki topun farklı renkte olma olasılığı", "bu iki olay bağımsız olduğuna göre $x$ kaçtır?" gibi. Hangi formülün kullanılacağına olayların bağımlı mı bağımsız mı olduğu karar verir.

## Önce hatırla

<details><summary>Koşullu olasılıktan: Bir sınıftaki 30 öğrencinin 10'u gözlüklüdür; gözlüklülerin 4'ü kızdır. Seçilen öğrencinin gözlüklü olduğu bilindiğine göre kız olma olasılığı kaçtır?</summary>
Koşul, örnek uzayı gözlüklülere daraltır: $s(B) = 10$, bunların kız olanları $s(A \cap B) = 4$. $P(A \mid B) = \frac{s(A \cap B)}{s(B)} = \frac{4}{10} = \frac{2}{5}$. Sınıfın 30 kişi olması bu soruda kullanılmaz.
</details>

<details><summary>Çarpma kuralından: $P(B) = 0{,}4$ ve $P(A \mid B) = 0{,}5$ ise $P(A \cap B)$ kaçtır?</summary>
Çarpma kuralı $P(A \cap B) = P(B) \cdot P(A \mid B)$: $0{,}4 \cdot 0{,}5 = 0{,}2$. Bu derste bu kuralın iki özel hâlini göreceksin.
</details>

## Bağımsız olaylar

**Örnek.** Bir madenî para ve bir zar birlikte atılıyor. $A$: paranın yazı gelmesi, $B$: zarın 6 gelmesi. Paranın nasıl düştüğü zarı hiç etkilemez.

Örnek uzayda $2 \cdot 6 = 12$ eş olası sonuç var; $A \cap B = \{(\text{Y}, 6)\}$ tek sonuçtur:

$$P(A \cap B) = \frac{1}{12} = \frac{1}{2} \cdot \frac{1}{6} = P(A) \cdot P(B)$$

**Kural.** $E$ örnek uzayının iki olayı $A$ ve $B$ olsun. Birinin gerçekleşmesi diğerinin gerçekleşme olasılığını **etkilemiyorsa** $A$ ile $B$'ye **bağımsız olaylar** denir. Bu durumda $B$'nin gerçekleştiğini bilmek $A$'nın olasılığını değiştirmez: $P(A \mid B) = P(A)$. Koşullu olasılık formülüne koyarsan

$$P(A \mid B) = \frac{P(A \cap B)}{P(B)} \;\Rightarrow\; P(A) = \frac{P(A \cap B)}{P(B)} \;\Rightarrow\; P(A \cap B) = P(A) \cdot P(B)$$

Tersi de doğrudur: $P(A \cap B) = P(A) \cdot P(B)$ eşitliği sağlanıyorsa $A$ ile $B$ bağımsızdır. Bu eşitlik bağımsızlığın **sınavıdır**.

![6'ya 6 kareli tablo, yatayda birinci zar, dikeyde ikinci zar. Birinci zarın 2, 4, 6 olduğu sütunlar mavi, ikinci zarın 5 ve 6 olduğu satırlar sarı. Mavi ile sarının kesiştiği 6 kare yeşil ve işaretli.](gorsel/ayt-matematik/07-02-zar-tablosu.svg "36 sonucun 18'i mavi, 12'si sarı, 6'sı yeşil. 6/36 = 18/36 · 12/36, yani P(A∩B) = P(A) · P(B).")

İki zar atıldığında $A$: birinci zarın çift gelmesi, $B$: ikinci zarın 5 ya da 6 gelmesi. Şekilde $P(A) = \frac{18}{36} = \frac{1}{2}$, $P(B) = \frac{12}{36} = \frac{1}{3}$, $P(A \cap B) = \frac{6}{36} = \frac{1}{6} = \frac{1}{2} \cdot \frac{1}{3}$. Farklı zarlar birbirini etkilemediği için beklenen sonuç budur.

### Aynı deneyde bağımsızlık: hesapla, tahmin etme

**Örnek.** Bir zar atılıyor. $A = \{2, 4, 6\}$ (çift gelmesi), $B = \{1, 2, 3, 4\}$ (5'ten küçük gelmesi), $C = \{1, 2, 3\}$.

- $A$ ile $B$: $A \cap B = \{2, 4\}$, $P(A \cap B) = \frac{2}{6} = \frac{1}{3}$. $P(A) \cdot P(B) = \frac{1}{2} \cdot \frac{4}{6} = \frac{1}{3}$. Eşit: **bağımsız**.
- $A$ ile $C$: $A \cap C = \{2\}$, $P(A \cap C) = \frac{1}{6}$. $P(A) \cdot P(C) = \frac{1}{2} \cdot \frac{1}{2} = \frac{1}{4}$. Eşit değil: **bağımlı**.

Aynı zarın iki olayı da bağımsız çıkabilir. "Aynı deneyden geliyor, demek ki bağımlı" diye karar verme; eşitliği kontrol et.

**Kural.** Olasılıkları sıfır olmayan iki **ayrık** olay ($A \cap B = \emptyset$) bağımsız olamaz: $P(A \cap B) = 0$ ama $P(A) \cdot P(B) > 0$. Birinin gerçekleşmesi diğerinin gerçekleşmesini imkânsız kılar; bu en güçlü etkidir.

## Bağımsız olaylarda üç soru: ikisi de, en az biri, yalnız biri

**Örnek.** İki okçu bir hedefe birbirinden bağımsız atış yapıyor. Birincinin vurma olasılığı $P(A) = \frac{2}{3}$, ikincininki $P(B) = \frac{3}{4}$. Vuramama olasılıkları $P(A') = \frac{1}{3}$, $P(B') = \frac{1}{4}$.

1. **İkisinin de vurması** ($A$ ve $B$): $P(A \cap B) = \frac{2}{3} \cdot \frac{3}{4} = \frac{1}{2}$.
2. **En az birinin vurması** ($A$ veya $B$): $P(A \cup B) = \frac{2}{3} + \frac{3}{4} - \frac{1}{2} = \frac{8 + 9 - 6}{12} = \frac{11}{12}$.
3. **Yalnız birinin vurması**: birinci vurur ikinci vuramaz ya da birinci vuramaz ikinci vurur. $P(A \cap B') + P(B \cap A') = \frac{2}{3} \cdot \frac{1}{4} + \frac{3}{4} \cdot \frac{1}{3} = \frac{2}{12} + \frac{3}{12} = \frac{5}{12}$.

Kontrol: "en az biri" = "yalnız biri" + "ikisi de": $\frac{5}{12} + \frac{6}{12} = \frac{11}{12}$.

**Kural.** $A$ ile $B$ bağımsız ise:

| İstenen | Formül |
|---|---|
| $A$ ve $B$ (ikisi de) | $P(A \cap B) = P(A) \cdot P(B)$ |
| $A$ veya $B$ (en az biri) | $P(A \cup B) = P(A) + P(B) - P(A) \cdot P(B)$ |
| Yalnız biri | $P(A \cap B') + P(B \cap A') = P(A) \cdot P(B') + P(B) \cdot P(A')$ |
| Hiçbiri | $P(A' \cap B') = P(A') \cdot P(B')$ |

$A$ ile $B$ bağımsızsa $A$ ile $B'$, $A'$ ile $B$ ve $A'$ ile $B'$ de bağımsızdır; tablodaki çarpımlar bu yüzden geçerlidir.

**"En az biri" için kısa yol.** "En az biri" olayının tümleyeni "hiçbiri"dir:

$$P(A \cup B) = 1 - P(A') \cdot P(B') = 1 - \frac{1}{3} \cdot \frac{1}{4} = \frac{11}{12}$$

Olay sayısı arttıkça bu yol çok daha hızlıdır: üç bağımsız olayda "en az biri" $= 1 - P(A') \cdot P(B') \cdot P(C')$.

Dikkat: MEB kaynağı "yalnız biri" durumunu "$A$ ya da $B$" diye adlandırır. Soru metninde "en az biri" ile "yalnız biri / yalnızca biri" ifadesini ayırarak oku.

## Bağımlı olaylar

**Örnek.** Bir torbada renkleri dışında özdeş 5 kırmızı (K) ve 3 mavi (M) top var. Torbadan **geri atmadan** art arda iki top çekiliyor. İkisinin de kırmızı olma olasılığı kaçtır?

Birinci top kırmızıysa torbada 4 kırmızı, 3 mavi, toplam 7 top kalır. İkinci çekilişin olasılıkları birincinin sonucuna bağlıdır: olaylar **bağımlıdır**.

$$P(\text{K, K}) = \frac{5}{8} \cdot \frac{4}{7} = \frac{20}{56} = \frac{5}{14}$$

![Ağaç diyagramı. Başlangıçtan K dalı 5/8, M dalı 3/8. K'den sonra K 4/7, M 3/7; M'den sonra K 5/7, M 2/7. Uçlarda çarpımlar: 20/56, 15/56, 15/56, 6/56.](gorsel/ayt-matematik/07-02-iadesiz-agac.svg "İkinci çekilişin dalları birinci çekilişe göre değişiyor: bu bağımlılıktır. Dört uç toplamı 56/56 = 1.")

**Kural.** $E$ örnek uzayının iki olayı $A$ ve $B$ olsun. Birinin gerçekleşmesi diğerinin gerçekleşme olasılığını **etkiliyorsa** bunlara **bağımlı olaylar** denir. Bağımlı olaylarda çarpma kuralı koşullu olasılıkla yazılır:

$$P(A \cap B) = P(A) \cdot P(B \mid A)$$

$P(B \mid A)$, "$A$ olduktan sonra" $B$'nin olasılığıdır; ağaçta ikinci daldaki sayıdır.

![Karar şeması: iki olay A ve B; A'nın olması B'yi etkiliyor mu? Hayırsa bağımsız, P(A∩B) = P(A)·P(B). Evetse bağımlı, P(A∩B) = P(A)·P(B|A).](gorsel/ayt-matematik/07-02-karar.svg "İki formül aynı çarpma kuralıdır; bağımsızlıkta P(B|A) yerine P(B) yazılır.")

### Farklı renk: yolları topla

Aynı torbadan iadesiz iki topun **farklı renkte** olması iki yoldan olur: önce K sonra M ya da önce M sonra K. Ağaçtaki iki ucu topla:

$$\frac{15}{56} + \frac{15}{56} = \frac{30}{56} = \frac{15}{28}$$

### Kombinasyonla aynı sonuç

İki top **aynı anda** çekilseydi sonuç değişmezdi; çünkü aynı anda çekmek, iadesiz art arda çekmekle aynı olasılıkları verir. Bu durumda sayma ile çözülür.

**Hatırlatma.** $n, r \in \mathbb{N}$ ve $n \ge r$ olmak üzere $n$ elemanlı bir kümenin $r$'li kombinasyonlarının sayısı

$$C(n, r) = \binom{n}{r} = \frac{n!}{(n - r)! \cdot r!}$$

- İkisi de kırmızı: $\dfrac{C(5, 2)}{C(8, 2)} = \dfrac{10}{28} = \dfrac{5}{14}$
- Farklı renk: $\dfrac{C(5, 1) \cdot C(3, 1)}{C(8, 2)} = \dfrac{15}{28}$

İki yol da aynı sonucu verir. Sıranın önemli olduğu sorularda (önce şu, sonra bu) ağaç; sıranın önemsiz olduğu sorularda kombinasyon daha hızlıdır.

### İadeli mi, iadesiz mi?

| Çekiliş | Olaylar | İkisi de kırmızı (5 K, 3 M) |
|---|---|---|
| İadeli (top geri atılır) | Bağımsız | $\frac{5}{8} \cdot \frac{5}{8} = \frac{25}{64}$ |
| İadesiz (top geri atılmaz) | Bağımlı | $\frac{5}{8} \cdot \frac{4}{7} = \frac{5}{14}$ |

## ÖSYM tuzakları

> **Ayrık ile bağımsızı karıştırmak:** "Ortak elemanı yok, demek ki bağımsız" yanlıştır. Olasılıkları sıfırdan büyük ayrık iki olay her zaman **bağımlıdır**.

> **Olasılıkları doğrudan toplamak:** $\frac{2}{3} + \frac{3}{4} = \frac{17}{12} > 1$. "En az biri" için ortak kısmı çıkar ya da $1 - P(A') \cdot P(B')$ kullan.

> **"Yalnız biri" ile "en az biri"yi karıştırmak:** "En az biri" ikisinin birlikte olduğu durumu da içerir; "yalnız biri" içermez. Fark tam olarak $P(A \cap B)$ kadardır.

> **İadesiz çekilişi iadeli hesaplamak:** İkinci çekilişte paydanın ve istenen topun sayısının bir azaldığını unutma: $\frac{5}{8} \cdot \frac{4}{7}$, $\frac{5}{8} \cdot \frac{5}{8}$ değil.

> **Sıralı ve sırasız sonucu karıştırmak:** "Farklı renk" iki sıradan (KM ve MK) gelir; tek yolu hesaplayıp bırakırsan sonucu yarıya düşürürsün.

## Kendini dene

### Soru 1
$A$ ve $B$ bağımsız iki olaydır. $P(A) = 0{,}4$ ve $P(B) = 0{,}5$ olduğuna göre $P(A \cup B)$ kaçtır?

A) $0{,}2$
B) $0{,}5$
C) $0{,}7$
D) $0{,}8$
E) $0{,}9$

**Cevap:** C
**Çözüm:** Bağımsız olduklarından $P(A \cap B) = 0{,}4 \cdot 0{,}5 = 0{,}2$. $P(A \cup B) = 0{,}4 + 0{,}5 - 0{,}2 = 0{,}7$. Ortak kısmı çıkarmayan $0{,}9$, yalnızca kesişimi bulan $0{,}2$ seçer.

### Soru 2
Bir torbada renkleri dışında özdeş 4 beyaz ve 2 siyah top vardır. Torbadan geri atılmamak üzere art arda iki top çekiliyor.

Çekilen iki topun farklı renkte olma olasılığı kaçtır?

A) $\frac{4}{15}$
B) $\frac{2}{5}$
C) $\frac{4}{9}$
D) $\frac{8}{15}$
E) $\frac{2}{3}$

**Cevap:** D
**Çözüm:** Beyaz–siyah: $\frac{4}{6} \cdot \frac{2}{5} = \frac{8}{30}$; siyah–beyaz: $\frac{2}{6} \cdot \frac{4}{5} = \frac{8}{30}$. Toplam $\frac{16}{30} = \frac{8}{15}$. Tek sırayı hesaplayan $\frac{4}{15}$, iadeli hesaplayan $2 \cdot \frac{4}{6} \cdot \frac{2}{6} = \frac{4}{9}$ bulur.

### Soru 3
Bir zar bir kez atılıyor.

I. $A$: çift sayı gelmesi, $B$: asal sayı gelmesi
II. $A$: 3'ün katı gelmesi, $B$: çift sayı gelmesi
III. $A$: 1 gelmesi, $B$: 6 gelmesi

Bu olay çiftlerinden hangileri bağımsızdır?

A) Yalnız I
B) Yalnız II
C) Yalnız III
D) I ve II
E) II ve III

**Cevap:** B
**Çözüm:** I: $A \cap B = \{2\}$, $\frac{1}{6} \ne \frac{1}{2} \cdot \frac{1}{2}$; bağımlı. II: $A \cap B = \{6\}$, $\frac{1}{6} = \frac{1}{3} \cdot \frac{1}{2}$; bağımsız. III: olaylar ayrık, $0 \ne \frac{1}{36}$; bağımlı.

## Özet kartı

- Bağımsız: biri diğerini etkilemez, $P(A \mid B) = P(A)$ ve $P(A \cap B) = P(A) \cdot P(B)$.
- Bağımsızlığı eşitlikle sına; ayrık (ve olasılığı sıfır olmayan) olaylar bağımlıdır.
- En az biri: $P(A) + P(B) - P(A) \cdot P(B)$ ya da $1 - P(A') \cdot P(B')$.
- Yalnız biri: $P(A) \cdot P(B') + P(B) \cdot P(A')$.
- Bağımlı: $P(A \cap B) = P(A) \cdot P(B \mid A)$; iadesiz çekiliş tipik örnektir.
- Sırasız iadesiz çekilişte kombinasyon: $\frac{C(5,2)}{C(8,2)}$ gibi.

## Sonraki adım

Alıştırmaya geç (aşağıdaki düğme). Sonraki ders **Bileşik Olayların Olasılığı**: burada iki adımda kullandığın ağaç diyagramını, birinci adımın sonucuna göre farklı torbadan çekilen ya da torbalar arasında top aktarılan durumlara genişleteceksin.
