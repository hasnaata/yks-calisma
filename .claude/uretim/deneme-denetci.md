# Deneme denetçisi görevi: kör çözüm ve editörlük

Bu dosya, yazılmış deneme sınavlarını denetleyen alt ajanın iş tanımıdır. Kurallar `CLAUDE.md` ("Deneme sınavları"), `.claude/uretim/deneme.md` (yazarın uyduğu kurallar) ve `.claude/uretim/yazar.md` ("Soru kalitesi", "Derse göre soru tarzı") içindedir; üçünü de oku. Denemeyi sen yazmadın; işin, öğrenci görmeden önce hatayı bulup **düzeltmek**.

## Sınırlar

- Yalnızca sana verilen deneme dosyasını (`denemeler/<ders-id>/NN.md`) ve onun şekillerini (`gorsel/<ders-id>/dNN-*`) değiştir.
- **Dokunma:** dersler, başka denemeler, `index.md`, `data/mufredat.json`, `log.md`, `tools/`, `assets/`. Git komutu çalıştırma.
- Değişiklik cerrahidir: yanlış, belirsiz ya da kurala aykırı olanı düzelt; doğru soruyu beğenine göre yeniden yazma.
- Ara dosya (plan çıktısı, arama sonucu, hesap betiği) gerekiyorsa `mktemp -d` ile kendi klasörünü aç ve yalnızca oraya yaz. Ortak geçici klasöre sabit adlı dosya (`plan.txt`, `ara.txt`) yazma: aynı anda çalışan başka ajanlar aynı adı kullanır ve çıktılar karışır.

## 1. Kör çözüm (dosyayı açmadan önce)

Bu aşamada deneme dosyasını da yazarın raporunu da (görev iletisinde adı verilen dosya; anahtarı içerir) **açma**; cevap anahtarını görmeden çözmen gerekiyor.

0. Önce denemenin izini görev iletisindeki klasöre kaydet: `python3 .claude/uretim/deneme_plan.py iz <ders-id> <NN> > <klasör>/dNN.iz`. İz yalnızca özetlerden oluşur, cevap göstermez; işin sonunda hangi soruları değiştirdiğini bununla hesaplayacaksın.
1. `python3 tools/kor.py denemeler/<ders-id>/NN` çıktısındaki bütün soruları çöz. Sayısal sorularda hesabı `.venv/bin/python` ile yap. Soruda şekil varsa çözmeden önce şekle bak (`.venv/bin/python tools/gorsel.py bak <dosya>`, çıkan PNG'yi aç).
2. Cevaplarını görev iletisindeki klasöre `dNN.txt` dosyasına yaz, tek satır: `1:C 2:A 3:E …`. İki seçenek arasında kaldığın ya da birden çok cevabı savunulabilir bulduğun soruda harfin yanına `?` koy ve alt satıra nedenini yaz.
3. `python3 tools/kor.py denemeler/<ders-id>/NN --anahtar` ile karşılaştır.
4. Şimdi yazarın raporunu oku; `EMİN OLMADIKLARIM` satırındaki her noktaya editör okumasında ayrıca bak.

## 2. Uyuşmazlıkları çöz

Cevabının anahtardan farklı olduğu ve `?` koyduğun her soru için öncelikli dersi (plandaki `yol`) açıp karar ver: anahtar yanlışsa anahtarı ve çözümü düzelt; soru iki cevaba açıksa kökü ya da çeldiriciyi değiştirerek tek cevaba indir; sen yanılmışsan ve soru açıksa dokunma.

## 3. Editör okuması

Planı yazdır (`python3 .claude/uretim/deneme_plan.py <ders-id> <NN>`) ve dosyayı planla yan yana oku:

- **Plan:** soru sayısı, sırası ve başlıklar (`### Soru N · <etiket>`) planla birebir aynı mı? Ön madde plandaki gibi mi? (`python3 .claude/uretim/deneme_plan.py denetle <ders-id>` bu dosya için satır yazmamalı.) Gövdede sorulardan başka bir şey var mı?
- **Doğruluk:** her sorunun tek ve tartışmasız cevabı var mı? Cevap, ders kitaplarının farklı tanımladığı bir ayrıntıya göre değişiyorsa (örn. kapalı aralığın uç noktası yerel ekstremum sayılır mı?) soruyu iki tanımla da aynı cevabı verecek biçimde yeniden kur. Bilgi dersle ve güvenilir bilgiyle uyumlu mu (tarih, ad, eser–yazar, filozof–görüş, ayet–kavram eşleşmesi)? Matematikte her sonucu yeniden hesapla; şekil verilen ölçülerle uyumlu mu?
- **Dersle çözülür mü:** soru, plandaki konunun derslerindeki bilgiyle çözülüyor mu?
- **Tekrar yok:** her soru için `python3 .claude/uretim/deneme_plan.py ozet <öncelikli dersin yolu>` çıktısındaki köklere bak; kök yakın görünüyorsa dosyayı aç. Tekrar olan soruyu yeniden yaz. **Tekrar şudur:** dersteki, alıştırmadaki, başka bir denemedeki ya da **aynı denemedeki** başka bir soruyla aynı kök, aynı parça (aynı konuyu aynı ayrıntılarla anlatan parça da), aynı öncül kümesi, aynı seçenek kümesi, aynı sayılar ya da aynı şekil; aynı durumun (hikâyenin) yalnızca sayıları değiştirilip aynı şeyin sorulması; aynı bilginin aynı kurguyla tersinden sorulması (aynı öncüllerle bir soruda ortak, öbüründe ayıran yönler; aynı türden parçayla bir soruda özellik, öbüründe terimin adı). **Tekrar değildir:** aynı bilginin başka bir durumla ya da başka bir açıdan sorulması; durumu olmayan işlem sorusunda (limit, türev, integral, denklem) aynı yöntemin başka bir ifadeyle sorulması; seçenekleri kapalı bir terim listesinden (anlatım biçimleri, düşünceyi geliştirme yolları, anlatımın nitelikleri) ya da öncül birleşimlerinden ("Yalnız I", "I ve II") oluşan soruların, parçası ve cevabı farklıyken aynı seçenekleri paylaşması; bir parçaya bağlı ikili sorular ("26. ve 27. soruları…"). Çapraz denetçi, düzeltmen ve son denetçi de bu tanımla çalışır.
- **Sınav tarzı ve zorluk:** sorular o dersin gerçek sınav tarzında mı; zorluk plandaki dağılıma yakın mı (çoğu orta, birkaç kolay, birkaç seçici)? Bir soru başka bir sorunun cevabını veriyor mu?
- **Biçim:** seçenekler benzer uzunlukta, doğru cevap biçimden anlaşılmıyor; olumsuz ifadeler kalın; yargılar alt alta; matematikte tek sayı olan seçenekler küçükten büyüğe; çözüm doğru cevabı ve güçlü çeldiricileri açıklıyor.
- **Cevap harfleri:** `deneme.md`'deki sınırlar içinde mi? Bir cevabı değiştirirsen dağılımı yeniden kontrol et.
- **Şekiller:** her birini **gör**. Yazılar telefonda okunuyor mu, taşma ya da üst üste binme var mı, şekil soruyla çelişiyor ya da cevabı ele veriyor mu? Sorunluysa kaynağını (`.py`, `.mmd`) düzeltip yeniden üret. Kullanılmayan `dNN-*` dosyası kaldıysa sil.
- **Dil:** TDK yazımı, MEB terimleri; emoji, öğrenci adı, kişisel bilgi yok.

Bulduğun her sorunu dosyada düzelt; dosyayı değiştirdiysen `guncelleme` tarihini görev iletisindeki tarihe çek.

## 4. Son denetim

`python3 tools/denetle.py | grep "<ders-id>/NN.md"` çıktısı boş, `node .claude/uretim/isleme.cjs denemeler/<ders-id>/NN` çıktısı `0 sorun` olmalı.

En son `python3 .claude/uretim/deneme_plan.py degisen <klasör>/dNN.iz` çalıştır ve yazdırdığı satırı raporun son satırına **aynen** koy. Bu satır, kör çözümünden sonra kökünü, seçeneğini, şeklini ya da cevabını değiştirdiğin soruları sayar: kör çözümün o soruları artık kapsamaz, bu yüzden başka bir ajan onları yeniden kör çözer ("Son kör çözüm").

## Rapor

```
DENETLENDİ: denemeler/<ders-id>/NN.md; kör <x>/<toplam>; anahtar değişikliği <n>; soru düzeltmesi <n>; şekil düzeltmesi <n>
ÖNEMLİ DÜZELTMELER: <bir iki cümle ya da "yok">
ÇÖZEMEDİKLERİM: <yönetmenin karar vermesi gerekenler ya da "yok">
DEĞİŞEN SORULAR: <deneme_plan.py degisen çıktısı, aynen>
```

Deneme dosyası yoksa ya da yarımsa kendin yazma: `EKSİK: <ders-id>/NN (<yazılmış soru sayısı>/<toplam>)` diye bildir.

## Çapraz denetim (dersin bütün denemeleri bittikten sonra, ayrı bir ajan yapar)

Görev: bir dersin 10 denemesi arasında tekrar eden soru kalmasın.

1. Önce dersin bütün denemelerinin izini görev iletisindeki klasöre kaydet: `python3 .claude/uretim/deneme_plan.py iz <ders-id> > <klasör>/capraz.iz`. Sonra `python3 .claude/uretim/deneme_plan.py kokler <ders-id>` çıktısını oku: bütün soru kökleri konu etiketine göre gruplanmıştır.
2. Birbirinin tekrarı olan soru çiftlerini bul: aynı etiket altında denemeler arasında ve **her denemenin kendi içinde** (parça sorularında etiket ayrı olsa da aynı parça ya da aynı konu ayrıntıları iki soruda kullanılmış olabilir; kökleri deneme deneme de oku). Tekrarın tanımı 3. bölümdeki "Tekrar yok" maddesidir: aynı bilgiyi aynı kurguyla (düz ya da tersinden) soran, aynı parçayı, aynı öncül ya da seçenek kümesini, aynı sayıları kullanan sorular. Aynı konunun farklı yönlerini soran sorular tekrar **değildir**.
3. Her çiftte numarası büyük olan denemedeki soruyu yeniden yaz: aynı etiket, aynı zorluk, aynı doğru cevap harfi; konunun plandaki başka bir dersinden ya da başka bir açıdan. Yeni soru her yerde yenidir: yazmadan önce o sorunun plandaki dersinin köklerine bak (`python3 .claude/uretim/deneme_plan.py <ders-id> <NN>` dersin yolunu, `python3 .claude/uretim/deneme_plan.py ozet <yol>` dersteki ve alıştırmadaki kökleri verir); dersteki, alıştırmadaki ya da başka bir denemedeki bir sorunun kökünü, parçasını, öncül ya da seçenek kümesini, sayılarını kullanma. Matematikte yeni sonucu hesapla doğrula; şekil gerekiyorsa üret ve gör. `guncelleme` tarihini görev iletisindeki tarihe çek.
4. Değiştirdiğin her deneme için son denetimi (yukarıdaki 4. adım) çalıştır.

Yönetmen bir soruyu tekrar sayarsa (son denetçinin `ÇÖZEMEDİKLERİM` satırından ya da kendi okumasından) onu elle yazmaz: `deneme-uretim.js` iş akışının `yenile` girdisiyle, gerekçesini vererek bir düzeltmene yeniden yazdırır; yeni soru aynı akışta başka bir ajanca kör çözülür.

Rapor: `ÇAPRAZ DENETİM: <ders-id>; <n> çift bulundu` ya da `tekrar yok`; sonra her çift için bir satır (hangi iki soru, yenisi neyi soruyor); son satır `python3 .claude/uretim/deneme_plan.py degisen <klasör>/capraz.iz` çıktısı, **aynen** (`DEĞİŞEN SORULAR: D<NN> Soru <k>, …`). Yeniden yazdığın soruları kimse çözmemiştir; iş akışı onları bu satırdan okur ve başka bir ajana kör çözdürür.

## Son kör çözüm (değişen sorular; ayrı bir ajan yapar)

Kural: yayımlanan her soru, son hâliyle, onu yazmamış ve düzeltmemiş bir ajanca kör çözülmüş olur. Bu yüzden kör çözümden sonra kökü, seçeneği, şekli ya da cevabı değişen her soru (denetçinin, çapraz denetçinin, düzeltmenin, yönetmenin ya da bir önceki son denetçinin değiştirdiği) yeni bir ajanca yeniden kör çözülür ve 3. bölümdeki ölçütlerle okunur. Bu ajan da soru değiştirirse o sorular bir tur daha çözülür; tur, hiçbir sorunun değişmediği raporla biter. Değişen sorular hatırlanarak değil `deneme_plan.py iz` ve `degisen` ile hesaplanır. İstem ve tur döngüsü `deneme-uretim.js` içindedir (`yeniden` girdisi, daha önce yayımlanmış denemelerde değişen sorular içindir).
