---
baslik: Küme Problemleri
ders: tyt-matematik
sure: 20 dk
kaynak: MEBİ Konu Özeti 828737039b
guncelleme: 2026-12-14
---
# Küme Problemleri

<div class="giris" dir="rtl" lang="ar">

**الدرس ده عن إيه؟** عن مسائل المجموعات (küme problemleri): إزاي تحوّل مسألة من الحياة اليومية لشكل فِن (Venn şeması) أو جدول وتطلّع منه الرقم المطلوب.

- هتعرف إن الشكل فيه ٤ مناطق، وتملاهم بالترتيب: الجزء المشترك الأول، بعدين اللي بيعمل حاجة واحدة بس (yalnız)، وفي الآخر اللي برّه.
- هتفرّق بين "على الأقل واحد" (en az biri) و"على الأكثر واحد" (en çok biri) و"ولا واحد" (hiçbiri)، وكل واحدة بتاخد أنهي مناطق.
- هتتعلم طريقة الجدول (tablo yöntemi) لما الناس تتقسم لمجموعتين زي بنات وولاد، وإزاي تحسب "أقل عدد" ممكن يعمل الحاجتين مع بعض.

**ليه مهم؟** كل سنة بييجي سؤال واحد على الأقل من مسائل المجموعات في TYT، والغلطة المشهورة إنك تعدّ الجزء المشترك مرتين.

الدرس ٢٠ دقيقة بس، ولو فهمت المناطق الأربعة كويس هتحل أي مسألة منهم بسهولة.

</div>

**Bu dersin sonunda:** bir günlük hayat problemini Venn şemasına ya da tabloya döküp "en az biri", "en çok biri", "yalnız biri", "hiçbiri" gibi ifadelerin hangi bölgeleri anlattığını bilerek istenen sayıyı bulabileceksin.

> **TYT'de yeri:** Her yıl en az bir küme problemi gelir. Kalıplar: "iki etkinlikten hiçbirine katılmayan kaç kişi?", bölgelerin bilinmeyenle verildiği Venn şeması, "en az kaç kişi ikisini birden yapar?" ve kız/erkek gibi iki gruplu bir tablodan "veya" ile sorulan sayı.

## Önce hatırla

<details><summary>Fark işleminden: $s(A) = 12$ ve $s(A \cap B) = 5$ ise $s(A \setminus B)$ kaçtır?</summary>
$A \setminus B$, $A$'da olup $B$'de olmayanlardır; yani $A$'dan ortak bölge çıkar: $12 - 5 = $ <b>7</b>.
</details>

<details><summary>Tümlemeden: $s(E) = 30$ ve $s(A') = 12$ ise $s(A)$ kaçtır?</summary>
$A$ ile $A'$ ayrıktır ve birleşimleri $E$'dir: $s(A) + s(A') = s(E)$. Buradan $s(A) = 30 - 12 = $ <b>18</b>.
</details>

## Dört bölge, dört sayı

**Örnek.** 40 kişilik bir sınıfta 22 öğrenci futbol, 15 öğrenci voleybol oynuyor; 7 öğrenci ikisini de oynuyor.

Önce **ortak bölgeyi** yaz: $b = 7$. Sonra "yalnız" bölgeleri çıkararak doldur:

- Yalnız futbol: $a = 22 - 7 = 15$
- Yalnız voleybol: $c = 15 - 7 = 8$
- En az birini oynayan: $a + b + c = 15 + 7 + 8 = 30$
- Hiçbirini oynamayan: $d = 40 - 30 = 10$

![Dikdörtgen içinde kesişen iki elips. Sol elipsin yalnız kısmında a, ortak kısımda b, sağ elipsin yalnız kısmında c, dikdörtgenin elips dışı köşesinde d yazıyor.](gorsel/tyt-matematik/08-03-bolgeler.svg "Bütün grup E dikdörtgenidir. Her kişi bu dört bölgeden tam birindedir: a + b + c + d = s(E).")

Bu dört sayıyla her soru cevaplanır. Sınıf örneğiyle:

| Soruda geçen ifade | Bölgeler | Sınıf örneği |
|---|---|---|
| Futbol oynayan | $a + b$ | $22$ |
| Yalnız futbol oynayan | $a$ | $15$ |
| İkisini de oynayan | $b$ | $7$ |
| Yalnız birini oynayan | $a + c$ | $23$ |
| En az birini oynayan | $a + b + c$ | $30$ |
| Hiçbirini oynamayan | $d$ | $10$ |
| En çok birini oynayan | $a + c + d$ | $33$ |
| Futbol oynamayan | $c + d$ | $18$ |
| Voleybol oynamayan | $a + d$ | $25$ |

**Kural.** Önce ortak bölge, sonra yalnız bölgeler, en son dışarıdaki bölge. Toplam her zaman $a + b + c + d$'dir. "Futbol oynamayan" bir **tümleyendir**: futbolun dışındaki iki bölge, $c + d$.

## "En az biri" ile "en çok biri"

İki ifade birbirine benzer ama farklı bölgeleri anlatır:

- **En az biri** = 1 ya da 2 sporu yapan = $a + b + c$ = toplam − hiçbiri.
- **En çok biri** = 0 ya da 1 sporu yapan = $a + c + d$ = toplam − ikisi de.

![Yan yana iki Venn şeması. Solda, başlığı en az biri olan şemada iki elipsin tamamı boyalı, altında a artı b artı c. Sağda, başlığı en çok biri olan şemada ortak bölge dışındaki her yer boyalı, altında a artı c artı d.](gorsel/tyt-matematik/08-03-en-az-en-cok.svg "En az biri: iki elipsin tamamı. En çok biri: ortak bölge hariç her yer, dışarıdaki d dahil.")

**Kural.** "En çok biri" sorulduğunda hiçbirini yapmayanları (d) da say. En kısa yol: en çok biri $=$ toplam $-$ ikisini birden yapanlar. Sınıfta $40 - 7 = 33$.

## Bölgelerde bilinmeyen

**Örnek.** Bir grupta İngilizce bilenlerin sayısı Almanca bilenlerin sayısının 2 katıdır. İki dili de bilen 6, yalnız İngilizce bilen 20 kişi vardır. Yalnız Almanca bilen kaç kişidir?

1. İngilizce bilen: $20 + 6 = 26$.
2. "2 katı" bilgisi **toplamlar** için verildi: Almanca bilen $26 : 2 = 13$.
3. Yalnız Almanca: $13 - 6 = 7$.

Kontrol: en az bir dili bilen $20 + 6 + 7 = 33$ kişi.

**Kural.** Bilinmeyeni çoğu zaman ortak bölgeye ya da en küçük bölgeye ver, diğer bölgeleri onunla yaz, sonra toplamı eşitle. Oran ya da kat bilgisinin bütün kümeye mi, yalnız bölgeye mi ait olduğunu kökten oku.

## En az kaç kişi ikisini birden yapar?

**Örnek.** 30 kişilik bir sınıfta 18 kişi çay, 20 kişi kahve seviyor. İkisini de seven en az kaç, en çok kaç kişidir?

İkisini de sevenler $b$ olsun. En az birini sevenler $18 + 20 - b = 38 - b$ kişidir ve bu sayı sınıfı aşamaz:

$$38 - b \le 30 \quad \Rightarrow \quad b \ge 8$$

En çok durumda çay sevenlerin hepsi kahve de sever: $b \le 18$. Yani $8 \le b \le 18$.

Hiçbirini sevmeyenler $d = 30 - (38 - b) = b - 8$ olur. $b$ en küçükken $d = 0$, $b$ en büyükken $d = 10$.

**Kural.** $s(A) + s(B) > s(E)$ ise iki kümede birden en az $s(A) + s(B) - s(E)$ eleman vardır. Ortak eleman en çok küçük kümenin eleman sayısı kadardır. Ortak bölge büyüdükçe dışarıda kalanlar da artar.

## Tablo yöntemi

Bazı problemlerde kişiler iki ayrı yoldan gruplanır ve her gruplamada **tam bir** seçenektedir: herkes ya kız ya erkektir, ya sabah ya akşam grubundadır. "Kız" ile "erkek" kümelerinin kesişimi boştur. Bu durumda Venn şeması yerine **tablo** kurulur.

![Akış şeması: Problemi oku, sonra ortak eleman olabilir mi sorusu. Evet ise Venn şeması çiz, ortak bölgeden başla, bölgeleri doldur ve toplamı eşitle. Hayır ise tablo çiz, satır ve sütun toplamlarını kullan.](gorsel/tyt-matematik/08-03-yontem.svg "Bir kişi iki özelliğe birden sahip olabiliyorsa Venn, iki seçenekten yalnız birinde olabiliyorsa tablo.")

**Örnek.** Bir kursta 48 kursiyer var; her biri ya sabah ya akşam grubunda. Kursiyerlerin 26'sı kızdır. Sabah grubunda 9 erkek vardır. Akşam grubundaki kız sayısı, sabah grubundaki kız sayısının 2 katından 1 eksiktir. Akşam grubunda kaç kursiyer vardır?

1. Sabah grubundaki kızlar $x$ olsun; akşam grubundaki kızlar $2x - 1$.
2. Kız satırı: $x + 2x - 1 = 26$, yani $3x = 27$, $x = 9$. Akşam kız: $17$.
3. Erkek satırı: $48 - 26 = 22$ erkek; akşam erkek $22 - 9 = 13$.
4. Akşam sütunu: $17 + 13 = $ **30**.

![İki satır iki sütunlu tablo ve toplamları. Kız satırı sabah 9, akşam 17, toplam 26. Erkek satırı sabah 9, akşam 13, toplam 22. Toplam satırı 18, 30, 48. Akşam erkek hücresi kırmızı, diğer üç iç hücre yeşil.](gorsel/tyt-matematik/08-03-tablo.svg "Kız veya sabah grubunda olanlar yeşil hücrelerdir. Dışarıda kalan tek hücre akşam grubundaki erkekler (kırmızı).")

Aynı tabloda "kız **veya** sabah grubunda olan" kaç kişi? Kızlar (26) ile sabah grubunu (18) toplayınca sabah grubundaki 9 kız iki kez sayılır: $26 + 18 - 9 = 35$. Daha kısası, koşula uymayan tek hücreyi toplamdan çıkar: $48 - 13 = 35$.

**Kural.** Tabloda her satır ve her sütun bir toplam verir; bilinmeyeni bir hücreye ver, eksik hücreleri satır ve sütun toplamlarından bul. "Veya" sorulursa koşulu sağlamayan hücreyi toplamdan çıkar; "ve" sorulursa tek hücreyi oku.

## ÖSYM tuzakları

> **"En çok biri"nde hiçbiri bölgesini unutmak:** En çok bir sporu yapanlar $a + c$ değil $a + c + d$'dir. Sıfır spor da "en çok bir"dir.

> **Ortak bölgeyi iki kez saymak:** "Futbol oynayan 22, voleybol oynayan 15" ise en az birini oynayan $37$ değildir; ikisini birden oynayanlar çıkarılır.

> **Katı yanlış bölgeye uygulamak:** "İngilizce bilenler Almanca bilenlerin 2 katı" bütün kümeler içindir; yalnız bölgeler arasında kurulmaz.

> **"Yapmayan" ile "hiçbirini yapmayan"ı karıştırmak:** Futbol oynamayanlar $c + d$'dir; içinde yalnız voleybol oynayanlar da var. Hiçbirini oynamayanlar yalnızca $d$'dir.

> **Tabloda "veya"yı toplamak:** Kızlar ile sabah grubunu doğrudan toplamak sabah grubundaki kızları iki kez sayar.

## Kendini dene

### Soru 1
42 kişilik bir grupta 20 kişi sinemaya, 17 kişi tiyatroya gidiyor; 6 kişi ikisine de gidiyor. Bu grupta sinema ve tiyatrodan **yalnız birine** giden kaç kişi vardır?

A) 11
B) 14
C) 25
D) 31
E) 36

**Cevap:** C
**Çözüm:** Yalnız sinemaya giden $20 - 6 = 14$, yalnız tiyatroya giden $17 - 6 = 11$ kişidir. Yalnız birine gidenler $14 + 11 = 25$ kişidir. 31 en az birine gidenlerdir ($20 + 17 - 6$); 36 en çok birine gidenlerdir ($42 - 6$, hiçbirine gitmeyen 11 kişiyi de katar).

### Soru 2
Bir yaz kampında yüzme ve okçuluk etkinliklerinden yalnız yüzmeye katılan 14, yalnız okçuluğa katılan 11 kişi vardır. Bu iki etkinlikten en çok birine katılan 32 kişi olup ikisine de katılanların sayısı, hiçbirine katılmayanların sayısının 2 katından 3 fazladır. Buna göre bu kampta toplam kaç kişi vardır?

A) 34
B) 39
C) 42
D) 46
E) 49

**Cevap:** E
**Çözüm:** En çok birine katılanlar yalnız yüzme, yalnız okçuluk ve hiçbirine katılmayanların toplamıdır ($a + c + d = 32$); buradan hiçbirine katılmayanlar $d = 32 - (14 + 11) = 7$ kişidir. İkisine de katılanlar $b = 2 \cdot 7 + 3 = 17$ kişi olduğundan kamptaki toplam kişi sayısı $32 + 17 = 49$ (ya da $14 + 17 + 11 + 7 = 49$) olur. 34, "en çok biri" yerine "en az biri" alınarak $b = 7$ ve $d = 2$ bulunmasından; 39, 32'ye ortak bölge yerine $d = 7$ eklenmesinden; 42, toplam yerine en az birine katılanların ($14 + 17 + 11$) hesaplanmasından; 46 ise $2 \cdot 7 + 3$ işleminde $+3$'ün unutulmasından gelir.

### Soru 3
36 kişilik bir sınıfta 19 öğrenci gözlüklü, 22 öğrenci erkektir. Gözlüklü erkek öğrenci sayısı, gözlüksüz kız öğrenci sayısının 2 katı olduğuna göre bu sınıfta gözlüksüz erkek öğrenci sayısı kaçtır?

A) 5
B) 9
C) 10
D) 12
E) 17

**Cevap:** D
**Çözüm:** Tablo kur: kız öğrenci $36 - 22 = 14$, gözlüksüz öğrenci $36 - 19 = 17$'dir. Gözlüksüz kız sayısı $x$ olsun; gözlüklü erkek $2x$, gözlüklü kız $14 - x$ olur. Gözlüklü sütunundan $(14 - x) + 2x = 19$, yani $x = 5$ bulunur. Buradan gözlüklü erkek $2 \cdot 5 = 10$ ve gözlüksüz erkek $22 - 10 = 12$ olur. Kontrol: gözlüksüz sütunu $5 + 12 = 17$. 5 gözlüksüz kız, 9 gözlüklü kız, 10 gözlüklü erkek, 17 toplam gözlüksüz öğrenci sayısıdır.

## Özet kartı

- İki kümeli problemde dört bölge vardır: yalnız A ($a$), ikisi ($b$), yalnız B ($c$), hiçbiri ($d$); toplam $a + b + c + d$.
- Doldurma sırası: ortak bölge → yalnız bölgeler → dışarısı.
- En az biri $= a + b + c$ = toplam − hiçbiri. En çok biri $= a + c + d$ = toplam − ikisi de.
- İkisini birden yapan en az $s(A) + s(B) - s(E)$, en çok küçük kümenin sayısı kadardır.
- İki seçenekten yalnız birinde olunan gruplamalarda (kız/erkek, sabah/akşam) tablo kur.
- Tabloda "veya" = toplam − koşulu sağlamayan hücre.

## Sonraki adım

Alıştırmaya geç (aşağıdaki düğme). Bu dersle **Kümelerde İşlemler** konusu biter. Sonraki ders **Saymanın Temel İlkesi**; orada da "ve" ile "veya"nın farkı, seçenekleri çarpıp çarpmayacağını ya da toplayacağını belirleyecek.
