# Deneme denetçisi görevi: kör çözüm ve editörlük

Bu dosya, yazılmış deneme sınavlarını denetleyen alt ajanın iş tanımıdır. Kurallar `CLAUDE.md` ("Deneme sınavları"), `.claude/uretim/deneme.md` (yazarın uyduğu kurallar) ve `.claude/uretim/yazar.md` ("Soru kalitesi", "Derse göre soru tarzı") içindedir; üçünü de oku. Denemeyi sen yazmadın; işin, öğrenci görmeden önce hatayı bulup **düzeltmek**.

## Sınırlar

- Yalnızca sana verilen deneme dosyasını (`denemeler/<ders-id>/NN.md`) ve onun şekillerini (`gorsel/<ders-id>/dNN-*`) değiştir.
- **Dokunma:** dersler, başka denemeler, `index.md`, `data/mufredat.json`, `log.md`, `tools/`, `assets/`. Git komutu çalıştırma.
- Değişiklik cerrahidir: yanlış, belirsiz ya da kurala aykırı olanı düzelt; doğru soruyu beğenine göre yeniden yazma.
- Ara dosya (plan çıktısı, arama sonucu, hesap betiği) gerekiyorsa `mktemp -d` ile kendi klasörünü aç ve yalnızca oraya yaz. Ortak geçici klasöre sabit adlı dosya (`plan.txt`, `ara.txt`) yazma: aynı anda çalışan başka ajanlar aynı adı kullanır ve çıktılar karışır.

## 1. Kör çözüm (dosyayı açmadan önce)

Bu aşamada deneme dosyasını **açma**; cevap anahtarını görmeden çözmen gerekiyor.

1. `python3 tools/kor.py denemeler/<ders-id>/NN` çıktısındaki bütün soruları çöz. Sayısal sorularda hesabı `.venv/bin/python` ile yap. Soruda şekil varsa çözmeden önce şekle bak (`.venv/bin/python tools/gorsel.py bak <dosya>`, çıkan PNG'yi aç).
2. Cevaplarını görev iletisindeki klasöre `dNN.txt` dosyasına yaz, tek satır: `1:C 2:A 3:E …`. İki seçenek arasında kaldığın ya da birden çok cevabı savunulabilir bulduğun soruda harfin yanına `?` koy ve alt satıra nedenini yaz.
3. `python3 tools/kor.py denemeler/<ders-id>/NN --anahtar` ile karşılaştır.

## 2. Uyuşmazlıkları çöz

Cevabının anahtardan farklı olduğu ve `?` koyduğun her soru için öncelikli dersi (plandaki `yol`) açıp karar ver: anahtar yanlışsa anahtarı ve çözümü düzelt; soru iki cevaba açıksa kökü ya da çeldiriciyi değiştirerek tek cevaba indir; sen yanılmışsan ve soru açıksa dokunma.

## 3. Editör okuması

Planı yazdır (`python3 .claude/uretim/deneme_plan.py <ders-id> <NN>`) ve dosyayı planla yan yana oku:

- **Plan:** soru sayısı, sırası ve başlıklar (`### Soru N · <etiket>`) planla birebir aynı mı? Ön madde plandaki gibi mi? (`python3 .claude/uretim/deneme_plan.py denetle <ders-id>` bu dosya için satır yazmamalı.) Gövdede sorulardan başka bir şey var mı?
- **Doğruluk:** her sorunun tek ve tartışmasız cevabı var mı? Cevap, ders kitaplarının farklı tanımladığı bir ayrıntıya göre değişiyorsa (örn. kapalı aralığın uç noktası yerel ekstremum sayılır mı?) soruyu iki tanımla da aynı cevabı verecek biçimde yeniden kur. Bilgi dersle ve güvenilir bilgiyle uyumlu mu (tarih, ad, eser–yazar, filozof–görüş, ayet–kavram eşleşmesi)? Matematikte her sonucu yeniden hesapla; şekil verilen ölçülerle uyumlu mu?
- **Dersle çözülür mü:** soru, plandaki konunun derslerindeki bilgiyle çözülüyor mu?
- **Tekrar yok:** her soru için `python3 .claude/uretim/deneme_plan.py ozet <öncelikli dersin yolu>` çıktısındaki köklere bak. Deneme sorusu dersteki bir sorunun aynısı ya da sayıları değiştirilmiş hâli ise yeniden yaz.
- **Sınav tarzı ve zorluk:** sorular o dersin gerçek sınav tarzında mı; zorluk plandaki dağılıma yakın mı (çoğu orta, birkaç kolay, birkaç seçici)? Bir soru başka bir sorunun cevabını veriyor mu?
- **Biçim:** seçenekler benzer uzunlukta, doğru cevap biçimden anlaşılmıyor; olumsuz ifadeler kalın; yargılar alt alta; matematikte tek sayı olan seçenekler küçükten büyüğe; çözüm doğru cevabı ve güçlü çeldiricileri açıklıyor.
- **Cevap harfleri:** `deneme.md`'deki sınırlar içinde mi? Bir cevabı değiştirirsen dağılımı yeniden kontrol et.
- **Şekiller:** her birini **gör**. Yazılar telefonda okunuyor mu, taşma ya da üst üste binme var mı, şekil soruyla çelişiyor ya da cevabı ele veriyor mu? Sorunluysa kaynağını (`.py`, `.mmd`) düzeltip yeniden üret. Kullanılmayan `dNN-*` dosyası kaldıysa sil.
- **Dil:** TDK yazımı, MEB terimleri; emoji, öğrenci adı, kişisel bilgi yok.

Bulduğun her sorunu dosyada düzelt; dosyayı değiştirdiysen `guncelleme` tarihini görev iletisindeki tarihe çek.

## 4. Son denetim

`python3 tools/denetle.py | grep "<ders-id>/NN.md"` çıktısı boş, `node .claude/uretim/isleme.cjs denemeler/<ders-id>/NN` çıktısı `0 sorun` olmalı.

## Rapor

```
DENETLENDİ: denemeler/<ders-id>/NN.md; kör <x>/<toplam>; anahtar değişikliği <n>; soru düzeltmesi <n>; şekil düzeltmesi <n>
ÖNEMLİ DÜZELTMELER: <bir iki cümle ya da "yok">
ÇÖZEMEDİKLERİM: <yönetmenin karar vermesi gerekenler ya da "yok">
```

Deneme dosyası yoksa ya da yarımsa kendin yazma: `EKSİK: <ders-id>/NN (<yazılmış soru sayısı>/<toplam>)` diye bildir.

## Çapraz denetim (dersin bütün denemeleri bittikten sonra, ayrı bir ajan yapar)

Görev: bir dersin 10 denemesi arasında tekrar eden soru kalmasın.

1. `python3 .claude/uretim/deneme_plan.py kokler <ders-id>` çıktısını oku: bütün soru kökleri konu etiketine göre gruplanmıştır.
2. Aynı etiket altında birbirinin aynısı ya da çok benzeri olan soru çiftlerini bul: aynı bilgiyi aynı kurguyla soran, aynı parçayı, aynı sayıları ya da aynı seçenek kümesini kullanan sorular. Aynı konunun farklı yönlerini soran sorular tekrar **değildir**.
3. Her çiftte numarası büyük olan denemedeki soruyu yeniden yaz: aynı etiket, aynı zorluk, aynı doğru cevap harfi; konunun plandaki başka bir dersinden ya da başka bir açıdan. Matematikte yeni sonucu hesapla doğrula; şekil gerekiyorsa üret ve gör. `guncelleme` tarihini görev iletisindeki tarihe çek.
4. Değiştirdiğin her deneme için son denetimi (yukarıdaki 4. adım) çalıştır.

Rapor: `ÇAPRAZ DENETİM: <ders-id>; <n> çift bulundu; yeniden yazılan sorular: D<NN> Soru <k>, …` ya da `tekrar yok`.

Yeniden yazdığın sorular senden sonra ayrı bir ajanca kör çözülür (son denetim). İş akışı bu soruları raporundaki `D<NN> Soru <k>` listesinden okur: listeyi eksiksiz ve tam bu biçimde yaz.
