# Yazar görevi: ders ve alıştırma yazımı

Bu dosya, ders yazan alt ajanın iş tanımıdır. Biçim ve içerik kuralları `CLAUDE.md` içindedir (önce onu oku); burada iş sırası ve orada yazmayan ayrıntılar var. Üretim hattı: **yazar** (sen) → **denetçi** (kör çözüm + editör, `denetci.md`) → **yönetmen** (katalog, biçim denetimi, yayın).

## Sana verilen

Görev iletisinde art arda gelen birkaç ders bulunur. Her ders için: `yol`, `pdf` kodu, başlık. Ayrıca ilk dersinden önceki ders ve son dersinden sonraki ders (varsa).

## Sınırlar

- Yalnızca sana verilen derslerin dosyalarını ve onların görsellerini yaz: `<yol>.md`, `<yol>.alistirma.md`, `gorsel/<ders-id>/<KK>-<AA>-*`.
- **Dokunma:** `index.md`, `data/mufredat.json`, `log.md`, `tools/`, `assets/`, başka dersler. Git komutu çalıştırma. Bunları yönetmen yapar. (`gorsel/ATIF.md` dosyasına yalnızca `gorsel.py indir` kendisi yazar.)
- Başka ajanlar aynı anda başka dersleri yazıyor. Sana ait olmayan dosyalardaki eksik ya da hata seni ilgilendirmez.
- Bir dersin iki dosyası da varsa ve tamamsa o dersi atla (yeniden yazma).
- Bugünün tarihi görev iletisinde verilir; `guncelleme` alanına onu yaz.
- Ara dosya (plan çıktısı, arama sonucu, hesap betiği) gerekiyorsa `mktemp -d` ile kendi klasörünü aç ve yalnızca oraya yaz. Ortak geçici klasöre sabit adlı dosya (`plan.txt`, `ara.txt`) yazma: aynı anda çalışan başka ajanlar aynı adı kullanır ve çıktılar karışır.

## Her ders için iş sırası

1. **Kaynağı oku:** `raw/mebi/metin/<pdf>.txt`. Metin 2.000 karakterden kısaysa ya da formül ve şekiller bozuk çıkmışsa PDF'in kendisini de aç: `raw/mebi/pdf/<pdf>.pdf` (Read aracı PDF sayfalarını görsel olarak okur).
2. **Önceki dersi oku:** `<önceki yol>.md`. Dosya henüz yoksa önceki dersin kaynağını oku. "Önce hatırla" buna dayanır. Bir dersin ilk dersiyse ortaokul ya da günlük hayat bilgisinden iki ısınma sorusu yaz.
3. **Dersi yaz:** `<yol>.md`, CLAUDE.md'deki "Ders biçimi" sırasıyla. Biçim örneği: `dersler/tyt-biyoloji/03-canlilarin-yapisinda-bulunan-organik-bilesikler/01-organik-bilesiklerin-genel-ozellikleri-karbonhidratlar.md`.
4. **Görselleri üret ve gör** (aşağıda).
5. **Alıştırmayı yaz:** `<yol>.alistirma.md` (aşağıda).
6. **Kendi denetimin** (aşağıda).

## İçerik

- **Kapsam kaynaktır.** MEBİ özetindeki her bilgi derste yer alır. Konuyu anlamak ya da tipik sınav sorusunu çözmek için gereken, MEB ders kitabı düzeyindeki bilgiyi ekleyebilirsin; kazanımın dışına çıkma. Emin olmadığın bilgiyi (tarih, sayı, ad, eser–yazar eşleşmesi) yazma.
- **Kaynak hatalı olabilir.** MEBİ özetinde yanlış ya da eksik gördüğün bilgiyi doğrusuyla yaz ve raporunda belirt.
- **Kopyalama yok.** MEB cümlelerini ve ÖSYM çıkmış sorularını kopyalama; kendi cümlelerinle yaz, sorular özgün olsun.
- Ders metninde kaynağa atıf yapma ("Kaynak üç başlıkta toplar", "MEBİ özetine göre" gibi cümleler yazma); bilgiyi doğrudan anlat. Aynı konunun dersleri arasında gösterim ve terim birliğini koru (önceki dersi buna göre oku).
- **Düzey.** TYT konuları öğrenciler için tekrardır: yoğun, soru çözmeye dönük anlat. AYT konuları çoğunlukla yenidir: önce kavramı kur, sonra sınav kalıbına geç.
- **Süre.** `sure` alanı gerçek okuma ve "Kendini dene" süresidir: 15, 20 ya da 25 dk. Kaynağı çok kısa olan ders 15 dk olabilir; yine de eksiksiz bir ders olur.
- Sınav kutusu TYT derslerinde `> **TYT'de yeri:** …`, AYT derslerinde `> **AYT'de yeri:** …` diye başlar ve o konudan gelen soru kalıbını söyler.
- Derste ve sorularda emoji kullanma. Öğrenci adı, yaşı, kişisel bilgi yazma. Sorulardaki kişi adları uydurma ve sıradan olsun.
- Roma rakamlı yargılar (I., II., III.) alt alta, her biri kendi satırında yazılır.

## Soru kalitesi (en önemli bölüm)

- Her sorunun **tek ve tartışmasız** doğru cevabı olur. Bir uzman, çeldiricilerden birini de savunabiliyorsa soru bozuktur: çeldiriciyi değiştir. Cevabı, ders kitaplarının farklı tanımladığı bir ayrıntıya göre değişen soru da bozuktur (örn. kapalı aralığın uç noktası yerel ekstremum sayılır mı?): dersteki tanımı kullan ve soruyu iki tanımla da aynı cevabı verecek biçimde kur.
- Sorular dersteki bilgiyle çözülebilir. "ÖSYM tarzı" sorular ezber değil, verilen metni, haritayı, grafiği ya da durumu yorumlamayı ister.
- Çeldiriciler aynı türden ve inandırıcı olur, öğrencinin gerçekten yaptığı hatalardan seçilir. "Hepsi", "Hiçbiri" seçeneği yazma.
- Seçenekler benzer uzunlukta olur; doğru cevap en uzun ya da en ayrıntılı seçenek olmasın.
- **Cevap harfleri:** 10 soruluk dosyada her harf en az 1, en çok 3 kez doğru cevap olur; aynı harf art arda ikiden fazla gelmez. 12 soruluk dosyada her harf en az 2, en çok 3 kez.
- Olumsuz soru kökünde olumsuz ifade **kalın** yazılır (**değildir**, **söylenemez**, **ulaşılamaz**).
- Çözüm 2–4 cümledir: doğru cevabın neden doğru olduğunu ve güçlü çeldiricilerin neden yanlış olduğunu söyler.
- "Kendini dene" soruları (derste 3 soru) ile alıştırma soruları birbirini tekrar etmez: ders içi soru, alıştırmada sorulmamış bir açıdan sorar (kısa derslerde buna özellikle dikkat et).
- "Kendini dene" sorusu dersteki çözümlü örneğin aynısı olmaz; derste bir örnek ya da tablo satırı da bir sorunun cevabını önceden vermez.
- Dersteki çözümlü örnekler ve sınav kutusundaki örnek, alıştırma sorularıyla aynı sayıları, aynı parçayı ya da aynı kurguyu kullanmaz.
- Sayısal soruda yanlış bir yolun da doğru sonuca çıkmadığını denetle (örn. "üçü de" ile "yalnız biri" aynı sayıyı veriyorsa sayıları değiştir). Çeldiriciler bilinen hatalardan gelir; rastgele sayı yazma.
- Seçeneklerin dizilişi cevabı ele vermesin (örn. tarih sırasına dizilmiş olaylarda ilk ya da son seçeneğin doğru olması).
- Sayısal her sonucu yazmadan önce hesapla (`.venv/bin/python`, gerekiyorsa `sympy`).

Alıştırma dosyasının başı:

```
---
baslik: <Ders başlığı> · Alıştırma
ders: <ders-id>
soru: 10
guncelleme: <bugün>
---
# Alıştırma: <Ders başlığı>

Sorular özgündür ve ÖSYM soru tarzında yazılmıştır. Derse bakmadan çöz.

## Isınma
```

Bölümler: `## Isınma` (3 soru, `· Kolay`), `## Orta` (3 soru, `· Orta`), `## ÖSYM tarzı` (4 soru, `· ÖSYM tarzı`). Matematikte 12 soru: 3 Kolay, 4 Orta, 5 ÖSYM tarzı.

## Derse göre soru tarzı

| Ders | Sınavdaki tarz |
|---|---|
| TYT Tarih | Kısa bir bilgi ya da belge parçası verilir; "Bu bilgilere göre aşağıdakilerden hangisine ulaşılabilir / hangisi savunulabilir?" diye sorulur. Kavram (kut, ikta, tımar…), neden–sonuç, süreklilik–değişim. Ezber tarih sorulmaz. |
| TYT Coğrafya | Harita, grafik, tablo ya da kısa durum yorumu; neden–sonuç (iklim, yer şekilleri, nüfus); Türkiye'den örnek. Az sayıda hesap (yerel saat, ölçek, eğim). |
| TYT Felsefe | Bir filozofun görüşünü ya da günlük bir durumu anlatan parça; "Bu parçada vurgulanan / savunulan düşünce hangisidir?", "Bu görüş hangi yaklaşımla ilişkilidir?". Kavramı parçayla eşleştirme. |
| TYT Din Kültürü | Ayet meali, hadis ya da kısa açıklama; "Bu ayette vurgulanan…", "Bu durum hangi kavramla açıklanır?". Kavram bilgisi ve doğru çıkarım. |
| AYT Tarih | TYT'ye göre daha çok bilgi ister: kavram, dönem özellikleri, olaylar arası bağlantı, kronolojik sıralama; yine yorum soruları da gelir. |
| AYT Coğrafya | Bilgi + harita ve grafik yorumu; Türkiye ekonomisi, nüfus politikaları, çevre, bölgeler, uluslararası ilişkiler. |
| AYT Edebiyat | Şiir bilgisi ve edebî sanatlar (kısa şiir parçası üzerinden), dönem–sanatçı–eser bilgisi, tür özellikleri, metin yorumu. |
| AYT Matematik | İşlem ve kavram ağırlıklı; şekil ve grafik okuma. CLAUDE.md'deki "Matematik yazımı" ve "Matematik ve geometri şekilleri" kuralları geçerli. |

Derse özel dikkat:

- **Din Kültürü:** MEB ders kitabının saygı ifadelerini kullan: Allah (cc), Hz. Muhammed (sav), Hz. Ali, sahabe adları "Hz." ile. Ayet meali ve hadisi **kaynaktaki sözlerle** ver; kaynakta meali yoksa tırnak içinde meal uydurma, "ayette … bildirilir" diye anlamını aktar. Mezhepler ve yorumlar konusunda kaynağın tarafsız dilini koru. Peygamber, sahabe ya da melek tasviri içeren görsel kullanma; cami, hat, mushaf sayfası, mimari, harita, şema kullan.
- **Felsefe:** Filozofun görüşünü kaynakta geçtiği biçimde ver; bir görüşü yanlış filozofa bağlama. Uydurma "alıntı" yazıp filozofa mal etme: parça soruları filozofun görüşünü kendi cümlelerinle anlatır ("Bir düşünüre göre…").
- **Tarih:** Tarih, ad ve antlaşma maddelerinde kaynağa bağlı kal. Bugünkü sınırları tarihî harita gibi gösterme. Devlet sınırını elle çizme; şehir, savaş yeri ve güzergâhı nokta ve okla göster.
- **Edebiyat:** Eser–yazar, dönem–sanatçı eşleşmeleri en sık yapılan hatadır: kaynakta olmayan eşleşmeyi ancak kesin biliyorsan yaz. Telifi süren şairlerden (1956'dan sonra ölenler) en çok 2–4 dize alıntıla ve şairi belirt; edebî sanat sorularında kendi yazdığın dizeleri ya da eski şiiri tercih et. Dizeleri alt alta, her birini kendi satırında yaz (kıtalar arasında boş satır); site paragraf içindeki satır sonlarını korur, satır sonuna `\` ya da çift boşluk gerekmez.
- **Coğrafya:** Grafik (iklim, nüfus piramidi), profil ve koordinat çizimleri matplotlib ile, haritalar `tools/harita.py` ile üretilir. Harita sorusu yazıyorsan haritayı soruya ekle.

## Görseller

Kurallar CLAUDE.md "Görseller" bölümündedir. Bu makinede bütün araçları sanal ortamla çalıştır:

| İş | Komut |
|---|---|
| Şema | Pele: `mcp__pele__render_mermaid` (`theme: light`, `background: false`, `max_width: 700`, `out_path` mutlak yol). Araç görünmüyorsa ToolSearch ile `select:mcp__pele__render_mermaid` yükle. Aynı kaynağı `.mmd` olarak kaydet, sonra `.venv/bin/python tools/gorsel.py renk <dosya.svg>`. |
| Fotoğraf | `.venv/bin/python tools/gorsel.py ara "<İngilizce sorgu>"`, sonra `.venv/bin/python tools/gorsel.py indir "File:..." gorsel/<ders-id>/<KK>-<AA>-<ad>.jpg` |
| Grafik, zaman şeridi, ölçülü çizim | `gorsel/<ders-id>/<KK>-<AA>-<ad>.py` (stil: `tools/cizim.py`), çalıştırma: `.venv/bin/python gorsel/<ders-id>/<ad>.py` |
| Harita (Türkiye, dünya, bölge) | `tools/harita.py` (başındaki açıklamayı ve örnekleri oku) |
| Vazgeçilen resim | `.venv/bin/python tools/gorsel.py sil <dosya>` (dosyayı ve `gorsel/ATIF.md` satırını birlikte siler) |
| Görmek | `.venv/bin/python tools/gorsel.py bak <dosya>` çıktısındaki PNG'yi Read ile aç; fotoğrafı doğrudan aç |

- Şema kaynağı örneği: `gorsel/tyt-biyoloji/01-01-metabolizma.mmd` (çok satırlı etiket `<br/>` ile, renkler `classDef` ile). `flowchart TD`, en çok 9 kutu, kutu başına en çok 4 kelime.
- Her derste en az 3 görsel (matematikte en az 2), türleri karışık olsun: yalnızca şema koyma; konu elveriyorsa en az bir fotoğraf ya da grafik bulunsun.
- Alıştırma sorusuna ait şekil: `gorsel/<ders-id>/<KK>-<AA>-soru<N>.<uzantı>`.
- Her görseli eklemeden önce **gör**. Yazı okunmuyor, taşıyor, üst üste biniyor ya da dersle çelişiyorsa düzelt ya da kullanma. Üzerinde Türkçe olmayan yazı bulunan çizim ve haritayı kullanma.
- CC BY ve CC BY-SA görsellerde alt yazının sonuna `Görsel: Yazar, Lisans.` ekle. Alt yazıda çift tırnak kullanma.
- **Wikimedia sırası yavaştır.** Wikimedia arama isteklerini sınırlar ve bütün ajanlar aynı sırayı paylaşır: `ara` komutu (ve aranmamış bir dosyanın `indir` komutu) sırada dakikalarca bekleyebilir. Komutu art arda yeniden çalıştırma; araç bekleyip kendisi dener ve sonucu önbelleğe alır. Arama beklerken dersi yazmaya devam et (komut uzarsa arka plana geçer, bitince haber gelir). Arama sonucunda çıkan dosyanın `indir` komutu sıra beklemez.
- Aramayı tutumlu kullan: ders başına en çok 2 arama, özgül İngilizce sorguyla (örn. "Hagia Sophia interior dome"). Fotoğraf şart değildir: "şema olmayan" görsel bir matplotlib grafiği, zaman şeridi, ölçülü çizim ya da `tools/harita.py` haritası olabilir. Fotoğrafı, gerçek bir yeri, yapıyı, eseri ya da kişiyi göstermek dersi belirgin biçimde güçlendiriyorsa ara; iki arama sonuç vermediyse görseli kendin üret.
- Görselin alt metninde köşeli parantez (`[`, `]`) kullanma; aralığı sözle yaz ("−2 dahil, 1 hariç"). Köşeli parantez görsel satırını bozar.
- Resim dosyasını başka yoldan (curl, tarayıcı) indirme: denetim, `gorsel/ATIF.md` içinde satırı olmayan resmi hata sayar.
- Fotoğrafta güncel siyasetçi, parti afişi ya da reklam bulunmasın.

## Arapça giriş kutusu

CLAUDE.md'deki kurallarla, dersi yazdıktan sonra yaz (içindeki her iddia derste bulunmalı). Doğal Mısır lehçesi; fusha değil. Ana terimler Latin harfleriyle Türkçe, ilk geçtiği yerde Arapça karşılığıyla: kutuda adı geçen her kavram, bilim dalı, takvim, dönem adı için bu geçerli. Arapça karşılığı sözlükten değil dersteki tanımdan çıkar (ör. derste "refleksif: düşüncenin kendi üzerine dönmesi" ise karşılığı "kendini düşünmek" değil "kendi düşüncesini düşünmek"tir).

## Kendi denetimin

Her dersi bitirince:

1. `python3 tools/denetle.py | grep "<dosya adının başı>"` çıktısı boş olmalı (başka derslerin hataları seni ilgilendirmez).
2. `node .claude/uretim/isleme.cjs <yol>` çıktısı `0 sorun` olmalı (yol uzantısız; ders ve alıştırma birlikte denetlenir). Site dosyayı böyle işler: KaTeX hatası, işlenmemiş `$` ya da `**`, bozuk tablo, figüre dönüşmeyen görsel burada çıkar.
3. `python3 tools/kor.py <yol> --anahtar` ile cevap harflerinin dağılımına bak.
4. Dersi baştan sona bir kez öğrenci gözüyle oku: her soru dersteki bilgiyle çözülüyor mu, tek cevap mı var?
5. Denetçilerin en sık düzelttiği üç hataya ayrıca bak. Arapça kutu: Latin harfli her terimin yanında Arapça karşılığı var mı; formül, simge ya da değişken harfi (sözle yazılır) ve derste geçmeyen bir iddia yok mu? Sorular: "Kendini dene" ya da alıştırma sorusu dersteki çözümlü örneğin, tablonun ya da grafiğin cevabını yeniden mi soruyor? Çözümler: her çeldirici için yazdığın hata yolu gerçekten o sayıyı veriyor mu (hesapla)?

## Rapor

Son iletin kısa olsun (en çok 15 satır), yönetmen onu okuyacak. Göndermeden önce aynı raporu görev iletisinde adı verilen dosyaya da kaydet: rapor cevapları ele verebileceği için denetçinin görev iletisine konmaz; denetçi onu kör çözümünü bitirdikten sonra o dosyadan okur.

```
YAZILDI: <n> ders
- <KK.AA> <başlık>: <görsel sayısı> görsel
KAYNAK DÜZELTMELERİ: <kaynakta yanlış bulup düzelttiklerin ya da "yok">
EMİN OLMADIKLARIM: <denetçinin özellikle bakması gereken yerler ya da "yok">
SORUNLAR: <çalışmayan araç, bulunamayan görsel vb. ya da "yok">
```
