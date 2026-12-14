---
baslik: Sürtünme Kuvveti
ders: tyt-fizik
sure: 20 dk
kaynak: MEBİ Konu Özeti 91c3da4d28
guncelleme: 2026-12-13
---
# Sürtünme Kuvveti

<div class="giris" dir="rtl" lang="ar">

**الدرس ده عن إيه؟** عن قوة الاحتكاك (sürtünme kuvveti): القوة اللي بتصعّب على الجسم إنه يتحرك أو يكمّل حركته على سطح.

- هتعرف الاحتكاك بيعتمد على إيه وما بيعتمدش على إيه، زي نوع السطح ومساحة التلامس.
- هتفرّق بين الاحتكاك السكوني (statik sürtünme) والاحتكاك الحركي (kinetik sürtünme)، وتقرا الرسم البياني بتاعهم.
- هتحسب التسارع (ivme) لجسم بيتسحب على سطح فيه احتكاك.

**ليه مهم؟** في TYT أسئلة الاحتكاك بتيجي كتير، وأغلبها فكرة مش حساب: الجسم اتحرك ولا لأ، والاحتكاك في أنهي اتجاه.

الدرس ٢٠ دقيقة، ولو فهمت الفرق بين السكوني والحركي هتحل أغلب الأسئلة بسهولة.

</div>

**Bu dersin sonunda:** yatay bir yüzeydeki cismin harekete geçip geçmeyeceğini söyleyebilecek, ona etki eden sürtünme kuvvetini ve ivmesini $F_s = k \cdot N$ ile hesaplayabileceksin.

> **TYT'de yeri:** Sık gelen kalıplar: "sürtünme kuvveti neye bağlıdır?" I-II-III yargıları, tuğlanın farklı yüzleri üzerinde çekilmesi deneyi, sürtünme kuvveti–uygulanan kuvvet grafiğinin okunması, sürtünmeli yüzeyde $F_{net} = m \cdot a$ ile ivme hesabı ve yürürken ya da tekerlek dönerken sürtünmenin yönü.

## Önce hatırla

<details><summary>Geçen dersten: Sürtünmesiz yatay düzlemde duran 4 kg kütleli bir cisme yatay 12 N'lik bir kuvvet uygulanıyor. Cismin ivmesi kaç m/s²'dir?</summary>
Newton'ın II. yasası: $a = \frac{F_{net}}{m} = \frac{12}{4} = 3$ m/s². Bu derste yüzey sürtünmeli olacak; net kuvvet bulunurken uygulanan kuvvetten sürtünme çıkarılacak.
</details>

<details><summary>Geçen dersten: Masadaki kitap masaya aşağı doğru bir kuvvet uygular. Masa da kitaba bir kuvvet uygular mı?</summary>
Evet. Newton'ın III. yasasına (etki–tepki) göre masa kitaba eşit büyüklükte, yukarı doğru bir kuvvet uygular. Bu kuvvete <b>tepki kuvveti</b> ($N$) denir. Sürtünme kuvveti tam olarak bu tepki kuvvetine bağlıdır.
</details>

## Sürtünme kuvveti nedir?

Odandaki ağır dolabı itmeye başlıyorsun; hafif ittiğinde kıpırdamıyor. Koridorda kaydırdığın bir kutu, sen bıraktıktan sonra biraz gidip duruyor. İki durumda da kutunun altında, zemin ile kutu arasında bir kuvvet vardır: duran cismin harekete geçmesini engellemeye, hareket eden cismin hareketini zorlaştırmaya çalışan bu kuvvete **sürtünme kuvveti** denir. $\vec{F}_s$ ile gösterilir.

![Sürtünmeli yatay zeminde sağa kayan m kütleli kutu. Sağa doğru F, sola doğru Fs, yukarı doğru N tepki kuvveti ve aşağı doğru G ağırlığı okları.](gorsel/tyt-fizik/03-05-kuvvet-diyagrami.svg "Kutu sağa kayarken sürtünme kuvveti sola, yani kayma yönüne zıt yöndedir. Düşey doğrultuda N ile G birbirini dengeler.")

- Sürtünme, iki yüzeyin **temas** ettiği yerde oluşur; temas gerektiren bir kuvvettir.
- Kayan bir cisme etki eden sürtünme kuvveti cismin **kayma yönüne zıttır**.
- Yatay düzlemde, düşey doğrultuda başka kuvvet yoksa tepki kuvveti ağırlığa eşittir: $N = G = m \cdot g$.

> **Tuzak:** Sürtünme kuvveti cisim duruyorsa ve onu iten kimse yoksa **sıfırdır**. Masada duran kitaba sürtünme etki etmez; sürtünme ancak cismi kaydırmaya çalışan bir etki varsa ortaya çıkar.

## Sürtünme kuvveti neye bağlıdır?

**Örnek.** 4 kg kütleli bir kutu, sürtünme katsayısı $k = 0{,}3$ olan yatay bir zeminde kayıyor ($g = 10$ m/s²). Kutuya etki eden sürtünme kuvveti kaç N'dir?

1. Tepki kuvveti: $N = m \cdot g = 4 \cdot 10 = 40$ N.
2. Sürtünme kuvveti: $F_s = k \cdot N = 0{,}3 \cdot 40 = 12$ N, kayma yönüne zıt.

**Kural:**

$$F_s = k \cdot N$$

($F_s$: sürtünme kuvveti, N; $k$: sürtünme katsayısı, birimsiz, yüzeylerin cinsine bağlıdır; $N$: yüzeyin cisme uyguladığı tepki kuvveti, N)

Kutuyu buzun üstünde kaydırmak kolaydır, halının üstünde zordur: $k$ değişmiştir. Kutunun içine kitap doldurursan itmek zorlaşır: $N$ artmıştır. Peki kutuyu yan yatırırsan ne olur?

![Aynı tuğla solda geniş yüzü, sağda dar yüzü üzerinde aynı zeminde çekiliyor. İki durumda da sürtünme okları aynı uzunlukta.](gorsel/tyt-fizik/03-05-yuzey-alani.svg "Tuğlayı yan yatırmak temas alanını değiştirir ama ağırlığı ve yüzeylerin cinsini değiştirmez. Bu yüzden sürtünme kuvveti değişmez.")

| Sürtünme kuvveti neye bağlıdır? | Neye bağlı değildir? |
|---|---|
| Sürtünen yüzeylerin cinsine ($k$): pürüzlü yüzeyde büyük, cilalı yüzeyde küçük | Temas eden yüzeylerin **büyüklüğüne (alanına)** |
| Tepki kuvvetine ($N$): yatayda cismin ağırlığına | Kayan cismin hızına (TYT düzeyinde) |
| Cismin üstüne bastıran ek kuvvetlere (bunlar $N$'yi artırır) | Cismin hacmine, şekline, rengine |

> **Tuzak:** "Dar yüzü üzerinde basınç büyüktür, sürtünme de büyüktür" ya da "geniş yüzde daha çok yer değer, sürtünme büyüktür" demek yanlıştır. Sürtünme temas alanına bağlı değildir; tuğla hangi yüzü üzerinde çekilirse çekilsin sürtünme aynıdır.

## Statik ve kinetik sürtünme

**Örnek.** 5 kg kütleli bir dolap yatay zeminde duruyor. Statik sürtünme katsayısı $k_s = 0{,}4$, kinetik sürtünme katsayısı $k_k = 0{,}3$ ($g = 10$ m/s²).

- Dolabın en çok tutabileceği sürtünme: $F_{s,max} = k_s \cdot N = 0{,}4 \cdot 50 = 20$ N.
- Dolabı 12 N ile itersen dolap kıpırdamaz. Net kuvvet sıfır olmalı, öyleyse sürtünme de **12 N**'dir; 20 N değil.
- Kuvveti 20 N'nin üstüne çıkarınca dolap kaymaya başlar. Artık sürtünme $F_k = k_k \cdot N = 0{,}3 \cdot 50 = 15$ N'dir.
- 25 N ile itmeye devam edersen: $a = \frac{25 - 15}{5} = 2$ m/s².

![Sürtünme kuvveti–uygulanan kuvvet grafiği. 0 ile 20 N arasında sürtünme uygulanan kuvvete eşit artarak 20 N'ye çıkıyor; sonra 15 N'ye düşüp sabit kalıyor.](gorsel/tyt-fizik/03-05-surtunme-grafigi.svg "Mavi bölgede cisim durur ve sürtünme uygulanan kuvvete eşittir. 20 N aşılınca cisim kayar, sürtünme 15 N'ye düşer ve sonra uygulanan kuvvet artsa da değişmez.")

**Kural:** Duran cisme etki eden sürtünmeye **statik sürtünme** denir. Uygulanan kuvvetle birlikte artar ve her an ona eşittir; en büyük değeri $F_{s,max} = k_s \cdot N$'dir. Uygulanan kuvvet bu değeri aştığı anda cisim kaymaya başlar. Kayan cisme etki eden sürtünmeye **kinetik sürtünme** denir: $F_k = k_k \cdot N$. Kinetik sürtünme statik sürtünmenin en büyük değerinden **küçüktür**. Ağır bir dolabı yerinden oynatmak zordur; kaymaya başlayınca itmek kolaylaşır.

| | Statik sürtünme | Kinetik sürtünme |
|---|---|---|
| Cisim | Duruyor (ya da kaymadan yuvarlanıyor) | Yüzeyde kayıyor |
| Büyüklüğü | Uygulanan kuvvete eşit, en çok $k_s \cdot N$ | Sabit: $k_k \cdot N$ |
| Uygulanan kuvvet artınca | O da artar | Değişmez |
| Karşılaştırma | $F_{s,max}$ daha büyüktür | $F_k < F_{s,max}$ |

> **Tuzak:** Duran cisme etki eden sürtünmeyi her zaman $k \cdot N$ ile hesaplamak. $k \cdot N$ statik sürtünmenin yalnızca **en büyük** değeridir. Cisim kıpırdamıyorsa sürtünme uygulanan kuvvete eşittir.

## Sürtünmeli yüzeyde ivme

Sorularda çoğu zaman tek bir sürtünme katsayısı $k$ verilir. O zaman cismin harekete geçme sınırı da kayarken etki eden sürtünme de $k \cdot N$ alınır.

**Örnek.** 2 kg kütleli bir cisim, $k = 0{,}5$ olan yatay zeminde duruyor. Cisme yatay 16 N'lik kuvvet uygulanıyor.

1. $F_s = k \cdot m \cdot g = 0{,}5 \cdot 2 \cdot 10 = 10$ N. Uygulanan 16 N bunu aştığı için cisim hareket eder.
2. $F_{net} = F - F_s = 16 - 10 = 6$ N.
3. $a = \frac{F_{net}}{m} = \frac{6}{2} = 3$ m/s².

$$a = \frac{F - F_s}{m}$$

![İvme–uygulanan kuvvet grafiği. 0 ile 10 N arasında ivme sıfır; 10 N'den sonra ivme doğrusal artıyor, 16 N'de 3 m/s².](gorsel/tyt-fizik/03-05-ivme-grafigi.svg "Grafik yatay eksende sürtünme kuvveti kadar (10 N) kaymıştır. Eğik kısmın eğimi 1/m'dir: kuvvet 6 N artınca ivme 3 m/s² artar.")

- $F < F_s$ ise cisim durur, ivme sıfırdır.
- $F = F_s$ ise kayan cisim **sabit hızla** gider. Sabit hızla çekilen kutuyu gösteren dinamometre, doğrudan sürtünme kuvvetini ölçer.
- Uygulanan kuvvet kalkarsa kayan cisme yalnızca sürtünme etki eder ve cisim yavaşlar: $a = \frac{k \cdot m \cdot g}{m} = k \cdot g$.

**Örnek.** Buz pistinde 6 m/s hızla kaymaya bırakılan bir hokey diski için $k = 0{,}2$. Yavaşlama ivmesi $a = k \cdot g = 0{,}2 \cdot 10 = 2$ m/s², disk $\frac{6}{2} = 3$ s sonra durur. Kütle formülden sadeleşti: aynı hızla bırakılan ağır ve hafif diskler aynı sürede durur.

> **Tuzak:** "Ağır cisme daha büyük sürtünme etki eder, o yüzden daha çabuk durur." Ağır cisme etki eden sürtünme gerçekten daha büyüktür ama onu durdurmak da o kadar zordur. Yavaşlama ivmesi $k \cdot g$'dir, kütleye bağlı değildir.

## Sürtünme her zaman hareketin tersine mi?

Kayan bir cisimde evet. Ama yürürken ya da tekerlek kaymadan dönerken etkili olan **statik sürtünmedir** ve hareketle **aynı yönde** de olabilir. Yürürken ayağın yeri geriye doğru iter; ayak kaymadığı için yer de ayağa **ileri doğru** sürtünme kuvveti uygular. Seni ileri götüren kuvvet budur. Buz üzerinde yürümek bu yüzden zordur.

![İki tekerlek. Solda hızlanan aracın tekerleğine zemin ileri yönde, sağda fren yapan aracın tekerleğine geri yönde statik sürtünme uyguluyor. İkisi de sağa gidiyor.](gorsel/tyt-fizik/03-05-tekerlek.svg "İki araç da sağa gidiyor. Hızlanırken tekerleğe etki eden sürtünme ileri, fren yaparken geri yöndedir.")

| Durum | Sürtünme türü | Sürtünmenin yönü |
|---|---|---|
| Kutu yüzeyde kayıyor | Kinetik | Kayma yönüne zıt |
| Adım atarak yürümeye başlamak, hızlanan aracın tekerleği | Statik | Hareket yönünde |
| Adım atarak durmak, kaymadan fren yapan aracın tekerleği | Statik | Hareket yönüne zıt |

Sürtünme hem işe yarar hem de zarar verir:

| Sürtünme olmasaydı ya da yararları | Zararları | Azaltmak için | Artırmak için |
|---|---|---|---|
| Yürüyemez, araçları durduramaz, kalemle yazamazdık | Isınma, aşınma, enerji kaybı | Yağlama, rulman, cilalı yüzey | Buzlu yola kum ya da tuz serpmek, kar zinciri, tırtıklı ayakkabı tabanı |

> **Tuzak:** "Sürtünme her zaman hareketi engeller, yönü her zaman harekete zıttır." Yürüyen insanı ve hızlanan aracı ileri götüren kuvvet sürtünmedir.

## ÖSYM tuzakları

> **Temas alanı sürtünmeyi değiştirmez.** Aynı tuğla geniş, dar ya da yan yüzü üzerinde çekilse de sürtünme aynıdır. Değişen yalnızca basınçtır.

> **Duran cisimde sürtünme = uygulanan kuvvet.** $k \cdot N$ yalnızca statik sürtünmenin en büyük değeridir. 30 N'yi tutabilen zemindeki kutuya 10 N uygulanırsa sürtünme 10 N'dir.

> **Kinetik sürtünme statik sürtünmenin en büyük değerinden küçüktür.** Harekete geçirmek, harekette tutmaktan zordur.

> **Sabit hız = sürtünme kadar kuvvet.** Kutu sabit hızla çekiliyorsa çekme kuvveti sürtünmeye eşittir; "kuvvet sürtünmeden büyük olmalı" düşüncesi yanlıştır.

> **Yavaşlama ivmesi kütleye bağlı değildir.** Aynı yüzeyde aynı hızla kaymaya bırakılan farklı kütleli cisimler aynı sürede, aynı yolu alarak durur.

## Kendini dene

### Soru 1
Kütlesi $4 \text{ kg}$ olan bir taş, sürtünme katsayısı $k = 0{,}5$ olan yatay beton zeminde hareketsiz durmaktadır. Taşa yatay doğrultuda herhangi bir kuvvet uygulanmamaktadır. ($g = 10 \text{ m/s}^2$)

Bu durumda zeminin taşa uyguladığı sürtünme kuvvetinin büyüklüğü kaç N'dir?

A) 0
B) 2
C) 4
D) 20
E) 40

**Cevap:** A
**Çözüm:** Taş yatay zeminde durmakta ve onu kaydırmaya çalışan yatay bir kuvvet bulunmamaktadır. Bu nedenle taşa etki eden sürtünme kuvveti sıfırdır. $20 \text{ N}$, statik sürtünmenin en büyük değeridir ($k \cdot m \cdot g = 0{,}5 \cdot 4 \cdot 10$); cisim itilmediği hâlde bu kuvvetin etki ettiğini sanmak yanlıştır. $40 \text{ N}$ taşın ağırlığı ve tepki kuvveti, $2 \text{ N}$ ise $g$'yi unutup $k \cdot m$ hesaplamaktır.

### Soru 2
Kütlesi $4 \text{ kg}$ olan bir kutu, sürtünme katsayısı $k = 0{,}3$ olan yatay zeminde kayarak ilerlemektedir. Bu sırada kutunun üstüne düşey aşağı yönde $20 \text{ N}$'lik sabit bir kuvvetle bastırılmaktadır. ($g = 10 \text{ m/s}^2$)

Kutuya etki eden sürtünme kuvveti kaç N'dir?

A) 6
B) 12
C) 18
D) 32
E) 60

**Cevap:** C
**Çözüm:** Kutunun ağırlığı $G = 4 \cdot 10 = 40 \text{ N}$'dir. Üstten bastıran $20 \text{ N}$'lik kuvvet zeminin tepki kuvvetini artırır: $N = 40 + 20 = 60 \text{ N}$. Sürtünme kuvveti $F_s = k \cdot N = 0{,}3 \cdot 60 = 18 \text{ N}$ olur. $12 \text{ N}$ bastırma kuvvetini yok saymak, $6 \text{ N}$ tepki kuvvetini $40 - 20$ almak, $32 \text{ N}$ ise bastırma kuvvetini $k$ ile çarpmadan doğrudan $12$'ye eklemektir.

### Soru 3
Yatay bir yolda tekerlekleri kaymadan dönerek ilerleyen bir otomobil ve makine parçalarıyla ilgili,

I. Otomobil hızlanırken tekerleklerine yolun uyguladığı sürtünme kuvveti hareket yönüne zıttır.
II. Otomobil tekerlekleri kaymadan fren yapıp yavaşlarken tekerleklere etki eden sürtünme kuvveti hareket yönüne zıttır.
III. Makine parçalarının yağlanması, sürtünmeyi azaltarak ısınma ve aşınmayı düşürür.

yargılarından hangileri doğrudur?

A) Yalnız I
B) Yalnız II
C) I ve II
D) I ve III
E) II ve III

**Cevap:** E
**Çözüm:** Hızlanan aracın kaymadan dönen tekerleğine yolun uyguladığı statik sürtünme kuvveti aracı ileri götürdüğü için hareket yönündedir (I yanlış). Kaymadan fren yapan aracın tekerleğine etki eden statik sürtünme ise hareket yönüne zıttır ve aracı yavaşlatır (II doğru). Yağlama sürtünmeyi azaltarak ısınma ve aşınmayı düşürür (III doğru). I'i doğru sayanlar sürtünmenin her zaman harekete zıt olduğunu sanır.

## Özet kartı

- Sürtünme, temas eden yüzeyler arasında hareketi engellemeye ya da zorlaştırmaya çalışan kuvvettir; kayan cisimde kayma yönüne zıttır.
- $F_s = k \cdot N$; yatayda $N = m \cdot g$. Yüzeylerin cinsine ve tepki kuvvetine bağlıdır, **temas alanına bağlı değildir**.
- Duran cisimde statik sürtünme uygulanan kuvvete eşittir; en büyük değeri $k_s \cdot N$'dir. Bu aşılınca cisim kayar.
- Kinetik sürtünme $k_k \cdot N$ ile sabittir ve statik sürtünmenin en büyük değerinden küçüktür.
- Sürtünmeli yüzeyde $a = \frac{F - F_s}{m}$; $F = F_s$ ise kayan cisim sabit hızla gider; kuvvet kalkarsa $a = k \cdot g$ ile yavaşlar.
- Yürürken ve kaymadan dönen tekerlekte statik sürtünme etkilidir ve hareket yönünde de olabilir.

## Sonraki adım

Alıştırmaya geç (aşağıdaki düğme). Sonraki ders: **İş, Enerji ve Güç Kavramı**. Orada kuvvetin yaptığı işi ve sürtünmenin hareket enerjisini neden ısıya dönüştürdüğünü göreceksin.
