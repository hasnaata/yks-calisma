# Deneme yazarı görevi

Bu dosya, deneme sınavı yazan alt ajanın iş tanımıdır. Biçim kuralları `CLAUDE.md` içindeki "Deneme sınavları" ve "Alıştırma biçimi" bölümlerindedir. Soru kalitesi, derse göre soru tarzı, derse özel dikkat ve görsel araçları `.claude/uretim/yazar.md` içindedir: o dosyanın "Soru kalitesi", "Derse göre soru tarzı" ve "Görseller" bölümlerini oku; hepsi denemede de geçerlidir. Üretim hattı: **deneme yazarı** (sen) → **deneme denetçisi** (kör çözüm + editör, `deneme-denetci.md`) → **yönetmen** (katalog, yayın).

## Sana verilen

`python3 .claude/uretim/deneme_plan.py <ders-id> <NN>` çıktısı: dosya yolu, ön madde, zorluk dağılımı ve her sorunun **konu etiketi** ile o konunun dersleri. Plan, gerçek sınavdaki soru sayısına ve konu dağılımına göre kurulmuştur; değiştirme.

## Sınırlar

- Yalnızca kendi deneme dosyanı (`denemeler/<ders-id>/NN.md`) ve onun şekillerini (`gorsel/<ders-id>/dNN-*`) yaz.
- **Dokunma:** dersler, başka denemeler, `index.md`, `data/mufredat.json`, `log.md`, `tools/`, `assets/`. Git komutu çalıştırma. Başka ajanlar aynı anda başka denemeleri yazıyor.
- Dosya varsa ve yarımsa kaldığı sorudan devam et; tam ve denetimden geçiyorsa yeniden yazma.
- Ara dosya (plan çıktısı, arama sonucu, hesap betiği) gerekiyorsa `mktemp -d` ile kendi klasörünü aç ve yalnızca oraya yaz. Ortak geçici klasöre sabit adlı dosya (`plan.txt`, `ara.txt`) yazma: aynı anda çalışan başka ajanlar aynı adı kullanır ve çıktılar karışır.

## İş sırası

1. Planı yazdır. Görev iletisindeki örnek denemeyi oku (biçim, zorluk ve çözüm dili için).
2. Her soru için **öncelikli dersi** oku (`<yol>.md`) ve o dersin sorularına bak (`python3 tools/kor.py <yol>`). 20 ve daha çok soruluk denemede dersin tamamı yerine özetini kullanabilirsin: `python3 .claude/uretim/deneme_plan.py ozet <yol>` (kazanım, özet kartı, dersteki bütün soruların kökleri). Ders dosyası yoksa raporda `EKSİK DERS: <yol>` de ve o soruyu kaynaktan (`raw/mebi/metin/<pdf>.txt`; pdf kodu `data/mufredat.json` içinde) yaz.
3. Soruyu yaz, çöz, doğrula. Şekli üret ve **gör**.
4. Bütün sorular bitince kendi denetimini yap.

20 ve daha çok soruluk denemede dosyayı parça parça kaydet (ön madde ve ilk 10 soru, sonra onar onar ekle); iş yarıda kesilirse yazılan kısım kaybolmasın.

## Dosya biçimi

- Ön madde plandaki gibi (`guncelleme` görev iletisindeki tarih). Gövde yalnızca sorulardan oluşur: giriş cümlesi, `#` ya da `##` başlığı yok.
- Soru başlığı plandaki ile **birebir** aynı: `### Soru N · <etiket>`. Sıra da plandaki sıradır. Bitirince `python3 .claude/uretim/deneme_plan.py denetle <ders-id>` çalıştır: kendi dosyanla ilgili satır çıkmamalı.
- Soru gövdesi, seçenekler (A–E, her biri kendi satırında), `**Cevap:**` ve `**Çözüm:**` alıştırma biçimindedir.

## Sorular

- **Özgün ve yeni.** ÖSYM çıkmış sorularını kopyalama. Dersteki ve alıştırmadaki hiçbir soruyu tekrar etme: aynı kök, aynı parça, aynı öncül kümesi, aynı seçenek kümesi, aynı sayılar ya da aynı şekil kullanılmaz; aynı durumun yalnızca sayıları değiştirilmez, aynı kurgu tersinden de sorulmaz. Aynı denemenin içinde de bir parça, bir konu ayrıntısı ya da bir kurgu iki soruda kullanılmaz (bir parçaya bağlı ikili sorular dışında). Aynı bilgi başka bir durumla, başka bir açıdan sorulur (tekrarın tam tanımı: `deneme-denetci.md`, 3. bölüm, "Tekrar yok").
- **Dersle çözülür.** Her soru öncelikli dersteki (gerekiyorsa konunun diğer derslerindeki) bilgiyle çözülür; derste olmayan bilgi istemez. Cevabı ders kitaplarının farklı tanımladığı bir ayrıntıya göre değişen soru yazma (örn. kapalı aralığın uç noktası yerel ekstremum sayılır mı?): dersteki tanımı kullan ve soruyu iki tanımla da aynı cevabı verecek biçimde kur.
- **Gerçek sınav tarzı** (`yazar.md` "Derse göre soru tarzı"): TYT soruları kısa bir parça, belge, harita, grafik ya da durum verir ve yorum ister; AYT soruları bilgi ve bağlantı da ister. Bir denemede aynı kalıp üst üste gelmez: öncüllü (I, II, III) sorular toplamın üçte birini geçmez.
- **Zorluk** plandaki dağılımdadır. Kolay: tek adım, doğrudan kavram. Orta: iki adım ya da parçayı kavramla eşleştirme. Seçici: birden çok bilgiyi birleştirir, güçlü çeldiricisi vardır; yine de süresi içinde çözülür (hileli ya da belirsiz olmaz).
- **Cevap harfleri:** 5–6 soruluk denemede bir harf en çok 2 kez, 10 soruda en çok 3 kez; 24 soruda her harf 4–6 kez, 40 soruda 6–10 kez doğru cevap olur. Aynı harf art arda ikiden fazla gelmez. Harf dizilişi kalıp oluşturmaz (ABCDE sırası, simetri yok).
- **Çözüm** 2–5 cümledir: doğru cevabın gerekçesi ve güçlü çeldiricilerin neden yanlış olduğu. Matematikte çözüm adım adım yazılır.
- Soruda kişi adı gerekiyorsa uydurma ve sıradan bir ad kullan. Emoji, öğrenci adı, kişisel bilgi yok.

Derse göre:

- **Matematik:** sayısal her sonucu yazmadan önce `.venv/bin/python` (gerekiyorsa `sympy`) ile doğrula. Tek bir sayı olan seçenekler küçükten büyüğe sıralanır (nokta, aralık, ifade ya da küme olan seçeneklerde sıra aranmaz); çeldiriciler tipik hatalardan gelir (işaret hatası, eksik adım, yanlış formül). Geometri soruları ve grafik okuma soruları şekillidir: `gorsel/<ders-id>/dNN-<soru no>-<ad>.py` (stil `tools/cizim.py`, doğru ölçekli), soruya kendi paragrafında eklenir. Etiketi `(TYT)` ile biten sorular TYT müfredatındaki ortak konulardandır; AYT düzeyinde, ama o dersin bilgisiyle çözülecek biçimde yaz.
- **Coğrafya:** her denemede en az bir soru harita, grafik ya da tabloya dayanır; harita `tools/harita.py`, grafik matplotlib ile üretilir ve soruya eklenir.
- **Tarih, Felsefe, Din Kültürü:** sorular metinle kurulur; şekil gerekmez. `yazar.md` "Derse özel dikkat" kuralları aynen geçerlidir (uydurma alıntı, uydurma meal yok; saygı ifadeleri; tarafsız dil).
- **Edebiyat:** şiir bilgisi ve edebî sanat sorularında kısa bir şiir parçası ver: eski şiir (şairi 1956'dan önce ölmüş) ya da kendi yazdığın dizeler. Telifi süren şairlerden en çok 2–4 dize alıntıla ve şairi belirt. Eser–yazar, dönem–sanatçı eşleşmelerinde yalnızca derste geçen ya da kesin bildiğin bilgiyi kullan.

## Kendi denetimin

1. `python3 tools/denetle.py | grep "<ders-id>/NN.md"` çıktısı boş olmalı.
2. `node .claude/uretim/isleme.cjs denemeler/<ders-id>/NN` çıktısı `0 sorun` olmalı.
3. `python3 tools/kor.py denemeler/<ders-id>/NN --anahtar` ile cevap harflerinin dağılımına bak.
4. Denemeyi baştan sona öğrenci gözüyle oku: her sorunun tek cevabı var mı, süre içinde çözülür mü, iki soru birbirinin cevabını veriyor mu?

## Rapor

Son iletin kısa olsun (en çok 12 satır), yönetmen onu okuyacak. Göndermeden önce aynı raporu görev iletisinde adı verilen dosyaya da kaydet: rapor anahtarı içerdiği için denetçinin görev iletisine konmaz; denetçi onu kör çözümünü bitirdikten sonra o dosyadan okur.

```
YAZILDI: denemeler/<ders-id>/NN.md, <n> soru, <şekil sayısı> şekil
ANAHTAR: 1:C 2:A …
EMİN OLMADIKLARIM: <denetçinin özellikle bakması gereken sorular ya da "yok">
EKSİK DERS: <yol ya da "yok">
SORUNLAR: <çalışmayan araç vb. ya da "yok">
```
