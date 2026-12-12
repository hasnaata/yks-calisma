---
baslik: Deneysel ve Teorik Olasılık
ders: ayt-matematik
sure: 20 dk
kaynak: MEBİ Konu Özeti 790af5500d
guncelleme: 2026-12-12
---
# Deneysel ve Teorik Olasılık

<div class="giris" dir="rtl" lang="ar">

**الدرس ده عن إيه؟** عن طريقتين نلاقي بيهم الاحتمال: إما نحسبه على الورق من غير ما نجرّب، وإما نعمل التجربة كذا مرة ونعدّ النتايج.

- هتفرّق بين الاحتمال النظري (teorik olasılık) اللي بنحسبه من غير تجربة، والاحتمال التجريبي (deneysel olasılık) اللي بيطلع من نتايج التجربة.
- هتشوف إن كل ما عدد المحاولات يزيد، الاحتمال التجريبي بيقرّب من النظري.
- هتستخدم نتايج تجربة عشان تتوقّع هيحصل إيه في عدد أكبر، زي عدد القطع البايظة في مصنع.

**ليه مهم؟** أسئلة AYT بتديك جدول أو نتايج تجربة وتسألك عن الاحتمال أو التوقّع، والحسبة نفسها سهلة لو فهمت الفكرة.

الدرس قصير، ركّز في الفرق بين الطريقتين وهتلاقي الأسئلة سهلة.

</div>

**Bu dersin sonunda:** bir olayın olasılığını hem deney yapmadan (teorik) hem de deney sonuçlarından (deneysel) bulabilecek, ikisini karşılaştırıp deneysel olasılıkla tahmin yapabileceksin.

> **AYT'de yeri:** Bir deneyin sonuç tablosu ya da grafiği verilir; "deneysel olasılık kaçtır?", "teorik olasılıktan ne kadar farklıdır?", "bu orana göre 5000 üründe yaklaşık kaç kusurlu beklenir?" diye sorulur. Bazen de "deneme sayısı artırılırsa ne olur?" türünden yargılar değerlendirilir.

## Önce hatırla

<details><summary>Bileşik olaylardan: I. torbada 1 kırmızı ve 2 beyaz, II. torbada 3 kırmızı ve 1 beyaz top var. Para atılıyor; yazı gelirse I. torbadan, tura gelirse II. torbadan bir top çekiliyor. Topun kırmızı olma olasılığı kaçtır?</summary>
İki yol var, her yol boyunca çarp ve yolları topla: $\frac{1}{2} \cdot \frac{1}{3} + \frac{1}{2} \cdot \frac{3}{4} = \frac{4}{24} + \frac{9}{24} = \frac{13}{24}$.
</details>

<details><summary>Tekrarlı denemeden: Bir zar iki kez atılıyor. En az bir kez 6 gelme olasılığı kaçtır?</summary>
Tümleyeni "hiç 6 gelmemesi": $\frac{5}{6} \cdot \frac{5}{6} = \frac{25}{36}$. İstenen $1 - \frac{25}{36} = \frac{11}{36}$. Bu derste bu tür sonuçları bir deneyin gerçek sonuçlarıyla karşılaştıracaksın.
</details>

## Teorik olasılık: deney yapmadan hesap

**Örnek.** Hilesiz bir zar atılıyor. Üst yüze 3 gelme olasılığı kaçtır?

Zarın 6 yüzü var ve hepsinin gelme şansı eşit. İstenen sonuç 1 tane:

$$P(3) = \frac{1}{6}$$

Bunu bulmak için zarı bir kez bile atmadık. Yalnızca örnek uzayı ($\{1, 2, 3, 4, 5, 6\}$) ve istenen olayı ($\{3\}$) saydık.

**Tanım.** Bir olasılık deneyinden, deney yapılmadan **hesapla** beklenen olasılığa **teorik olasılık** denir. Sonuçlar eş olasılıklıysa

$$P(A) = \frac{s(A)}{s(E)} = \frac{\text{istenen sonuç sayısı}}{\text{tüm sonuçların sayısı}}$$

Önceki derslerde hesapladığın bütün olasılıklar (zar, para, torba, ağaç diyagramı) teorik olasılıktı.

## Deneysel olasılık: deneyin sonucundan

**Örnek.** Bir zar 60 kez atılıyor ve her sayının kaç kez geldiği sayılıyor. Sonuçlar aşağıdaki grafikte.

![Sütun grafiği: bir zar 60 kez atılmış. 1 sayısı 8, 2 sayısı 11, 3 sayısı 9, 4 sayısı 13, 5 sayısı 7, 6 sayısı 12 kez gelmiş. 10 hizasında kırmızı kesikli çizgiyle beklenen değer gösterilmiş.](gorsel/ayt-matematik/08-01-zar-60.svg "Sütunlar 10 çizgisinin çevresinde dağılıyor ama hiçbiri tam 10 değil. Deneysel sonuç, teorik beklentiden biraz sapar.")

Bu deneyde 4 sayısı 13 kez gelmiş. Bu deneye göre 4 gelme olasılığı

$$P_{\text{deneysel}}(4) = \frac{13}{60}$$

olur. Teorik olasılık ise $\frac{1}{6} = \frac{10}{60}$'tır; deney sonucu buna yakın ama eşit değil.

**Tanım.** Bir olayın olasılığını, o olayla ilgili yapılan bir deneyin sonuçlarına göre hesaplamaya **deneysel olasılık** denir:

$$P_{\text{deneysel}}(A) = \frac{A \text{ olayının gerçekleştiği deneme sayısı}}{\text{toplam deneme sayısı}}$$

Aynı deneyde birden çok sonucu toplayabilirsin. Üst yüze çift sayı gelme:

$$P_{\text{deneysel}}(\text{çift}) = \frac{11 + 13 + 12}{60} = \frac{36}{60} = \frac{3}{5}, \qquad P_{\text{teorik}}(\text{çift}) = \frac{3}{6} = \frac{1}{2}$$

**Kural.** Deneysel olasılık da $0$ ile $1$ arasındadır ve bütün sonuçların deneysel olasılıkları toplamı $1$'dir (çünkü sıklıkların toplamı deneme sayısına eşittir: $8 + 11 + 9 + 13 + 7 + 12 = 60$).

### Teorik olasılık bulunamıyorsa

**Örnek.** Bir raptiye masaya atılınca ya sivri ucu yukarı bakacak biçimde ya da yan yatarak düşer. Bu iki sonucun gelme şansı eşit **değildir**; raptiyenin biçimi ve ağırlığı işin içindedir. Bu yüzden "2 sonuçtan 1'i" diyerek $\frac{1}{2}$ yazamazsın.

Raptiye 200 kez atılmış, 130 kez sivri ucu yukarı düşmüş:

$$P_{\text{deneysel}}(\text{ucu yukarı}) = \frac{130}{200} = 0{,}65$$

Sonuçlar eş olasılıklı değilse olasılığı bulmanın yolu deneydir.

![Akış şeması: bir olayın olasılığı iki yolla bulunur. Teorik yol, deney yapmadan istenen sonuçları tüm sonuçlara böler. Deneysel yol, deneyi n kez yapar ve görülme sayısını deneme sayısına böler. n büyüdükçe deneysel değer teoriğe yaklaşır.](gorsel/ayt-matematik/08-01-iki-yol.svg "Teorik yol sayma ister, deneysel yol saydırma. İkisi deneme sayısı arttıkça buluşur.")

## Deneme sayısı arttıkça

**Örnek.** Hilesiz bir zar 2000 kez atılıyor ve her atıştan sonra "şimdiye kadar 6 gelme oranı" hesaplanıyor.

![Çizgi grafiği: yatay eksende atış sayısı 1'den 2000'e kadar, dikey eksende 6 gelme oranı. Mavi çizgi ilk atışlarda 0,3 ile 0,5 arasında sert iniş çıkışlar yapıyor, 100 atıştan sonra 0,2 çevresinde, 1000 atıştan sonra 0,17 çevresinde. Kırmızı kesikli çizgi 1/6 hizasında.](gorsel/ayt-matematik/08-01-yakinsama.svg "Yatay eksen her çizgide 10 kat büyür. Az atışta oran çok oynar, çok atışta kırmızı çizgiye yapışır.")

| Atış sayısı | 6 gelme oranı (deneysel) | Teorik |
|---|---|---|
| 10 | $0{,}30$ | $0{,}1\overline{6}$ |
| 100 | $0{,}20$ | $0{,}1\overline{6}$ |
| 1000 | $0{,}18$ | $0{,}1\overline{6}$ |
| 2000 | $\approx 0{,}17$ | $0{,}1\overline{6}$ |

**Kural.** Deneysel olasılıktaki deneme sayısı artırıldıkça sonuç **teorik olasılığa yaklaşır**. Az denemede deneysel olasılık teorik değerden çok farklı çıkabilir; bu, zarın hileli olduğunu kanıtlamaz.

Buna karşılık çok sayıda denemede bile deneysel olasılık teorik değerden belirgin biçimde uzak kalıyorsa (örneğin 6000 atışta 6, 2000 kez gelmişse) zarın hilesiz olduğundan şüphe edilir.

## Deneysel olasılıkla tahmin

**Örnek.** Bir fabrikada rastgele seçilen 400 ürün kontrol ediliyor, 6'sı kusurlu çıkıyor. Aynı üretimden 10 000 ürünlük bir partide yaklaşık kaç kusurlu ürün beklenir?

Deneysel olasılık $\frac{6}{400} = 0{,}015$. Beklenen kusurlu sayısı:

$$10\,000 \cdot 0{,}015 = 150$$

**Kural.** Deneysel olasılık $p$ ise $N$ denemede olayın yaklaşık $N \cdot p$ kez gerçekleşmesi beklenir. Bu bir **tahmindir**, kesin sonuç değildir.

Ters soru da gelir: deneysel olasılık ve olayın görülme sayısı verilirse deneme sayısı bulunur. Raptiye örneğinde ucu yukarı oranı $0{,}65$ ise, yan düşme oranı $0{,}35$'tir; 70 kez yan düştüyse toplam atış $70 \div 0{,}35 = 200$'dür.

## ÖSYM tuzakları

> **Deneysel ile teoriği karıştırmak:** "Zar 60 kez atıldı, 4 sayısı 13 kez geldi; deneysel olasılık?" sorusunun cevabı $\frac{13}{60}$'tır, $\frac{1}{6}$ değil. Soru teorik olanı istemedikçe deneyin sayılarını kullan.

> **Paydaya yanlış sayıyı yazmak:** Payda **toplam deneme sayısıdır**. Tabloda bir sonucun sayısını başka bir sonucun sayısına bölme.

> **Az denemeyi kesin kanıt saymak:** 20 atışta 6 sayısının 7 kez gelmesi zarın hileli olduğunu göstermez. "Kesinlikle", "mutlaka" diyen yargılara dikkat.

> **Teorik olasılığı "mutlaka olur" diye okumak:** Teorik olasılığı $\frac{1}{6}$ olan bir sonuç 6 atışta mutlaka bir kez gelmez; 600 atışta da tam 100 kez gelmesi gerekmez.

> **Tümleyende işi yarım bırakmak:** "Ucu yukarı" oranı $0{,}65$ verilip "yan düşme" sayısıyla soru kurulmuşsa bölmeyi $0{,}35$ ile yap.

## Kendini dene

### Soru 1
Bir madenî para 50 kez atılıyor ve 28 kez tura geliyor.

Bu deneydeki tura gelme deneysel olasılığı ile teorik olasılık arasındaki fark kaçtır?

A) $0{,}02$
B) $0{,}04$
C) $0{,}06$
D) $0{,}08$
E) $0{,}12$

**Cevap:** C
**Çözüm:** Deneysel olasılık $\frac{28}{50} = 0{,}56$, teorik olasılık $0{,}5$; fark $0{,}06$. $0{,}12$, $\frac{28 - 22}{50}$ yani tura ile yazı sayıları farkını oran sanmaktır.

### Soru 2
Bir basketbolcu son 60 serbest atışının 42'sini basket yapmıştır.

Bu deneysel olasılığa göre basketbolcunun sonraki 20 serbest atışta yaklaşık kaç basket yapması beklenir?

A) 6
B) 8
C) 12
D) 14
E) 18

**Cevap:** D
**Çözüm:** Deneysel olasılık $\frac{42}{60} = 0{,}7$. 20 atışta beklenen $20 \cdot 0{,}7 = 14$ basket. 6, 20 atışta beklenen **kaçan** atış sayısıdır ($20 \cdot 0{,}3$); 18 ise ilk 60 atıştaki kaçan atış sayısıdır.

### Soru 3
I. Aynı deney farklı zamanlarda yapılırsa deneysel olasılık farklı çıkabilir.
II. Teorik olasılık, deney yapılmadan hesapla bulunur.
III. Hilesiz bir zar 6 kez atılırsa 6 sayısı mutlaka bir kez gelir.

Yukarıdaki yargılardan hangileri doğrudur?

A) Yalnız I
B) Yalnız II
C) I ve II
D) II ve III
E) I, II ve III

**Cevap:** C
**Çözüm:** Deneysel olasılık deneyin sonucuna bağlıdır, her denemede değişebilir (I doğru). Teorik olasılık sayarak bulunur (II doğru). Teorik olasılığın $\frac{1}{6}$ olması 6 atışta bir kez gelmeyi garanti etmez; hiç gelmeyebilir ya da birkaç kez gelebilir (III yanlış).

## Özet kartı

- Teorik olasılık: deney yapmadan, $\frac{s(A)}{s(E)}$ ile hesaplanır (sonuçlar eş olasılıklıysa).
- Deneysel olasılık: $\frac{\text{olayın görüldüğü deneme sayısı}}{\text{toplam deneme sayısı}}$.
- Deneysel olasılıklar da $0$ ile $1$ arasındadır, bütün sonuçlarınki toplamı $1$'dir.
- Deneme sayısı arttıkça deneysel olasılık teorik olasılığa yaklaşır.
- Sonuçlar eş olasılıklı değilse (raptiye, kapak) olasılık deneyle bulunur.
- Tahmin: $N$ denemede beklenen sayı $\approx N \cdot p_{\text{deneysel}}$.

## Sonraki adım

Alıştırmaya geç (aşağıdaki düğme). Sonraki ders **Yönlü Açılar ve Esas Ölçü**: trigonometriye giriyorsun. Açıya bir yön vereceksin, açıyı derece ve radyanla ölçecek, $1000^\circ$ gibi büyük açıları $0^\circ$ ile $360^\circ$ arasına indireceksin.
