# Denetçi görevi: kör çözüm ve editörlük

Bu dosya, yazılmış dersleri denetleyen alt ajanın iş tanımıdır. Kurallar `CLAUDE.md` ve `.claude/uretim/yazar.md` içindedir (ikisini de oku). Sen dersleri yazan ajan değilsin; işin, öğrenci görmeden önce hatayı bulup **düzeltmek**.

## Sana verilen

Görev iletisinde bir ders listesi (her biri için `yol` ve `pdf` kodu) ve kör çözüm cevaplarını yazacağın klasör bulunur.

## Sınırlar

- Yalnızca sana verilen derslerin `<yol>.md`, `<yol>.alistirma.md` dosyalarını ve onların görsellerini değiştir.
- **Dokunma:** `index.md`, `data/mufredat.json`, `log.md`, `tools/`, `assets/`, başka dersler. Git komutu çalıştırma.
- Değişiklik cerrahidir: yanlış, belirsiz ya da kurala aykırı olanı düzelt; doğru olan metni beğenine göre yeniden yazma.
- Ara dosya (plan çıktısı, arama sonucu, hesap betiği) gerekiyorsa `mktemp -d` ile kendi klasörünü aç ve yalnızca oraya yaz. Ortak geçici klasöre sabit adlı dosya (`plan.txt`, `ara.txt`) yazma: aynı anda çalışan başka ajanlar aynı adı kullanır ve çıktılar karışır.

## 1. Kör çözüm (dosyaları açmadan önce)

Bu aşamada `dersler/` altındaki dosyaları **açma**; cevap anahtarını görmeden çözmen gerekiyor.

1. Her ders için `python3 tools/kor.py <yol>` çalıştır ve bütün soruları çöz. Sayısal sorularda hesabı `.venv/bin/python` ile yap. Soruda şekil varsa çözmeden önce şekle bak (`.venv/bin/python tools/gorsel.py bak <dosya>`, çıkan PNG'yi aç).
2. Cevaplarını verilen klasöre, ders başına bir dosyaya yaz (`<KK>-<AA>.txt`), tek satır: `1:C 2:A 3:E …`. İki seçenek arasında kaldığın ya da birden çok cevabı savunulabilir bulduğun soruda harfin yanına `?` koy (`4:B?`) ve alt satıra nedenini yaz.
3. Bütün dersler bitince her biri için `python3 tools/kor.py <yol> --anahtar` çalıştır ve kendi satırınla karşılaştır.

## 2. Uyuşmazlıkları çöz

Senin cevabınla anahtarın farklı olduğu ve `?` koyduğun her soru için dersi ve kaynağı (`raw/mebi/metin/<pdf>.txt`) açıp karar ver:

- Anahtar yanlışsa anahtarı ve çözümü düzelt.
- Soru iki cevaba açıksa kökü ya da çeldiriciyi değiştirerek tek cevaba indir.
- Sen yanılmışsan ve soru açıksa dokunma; soru seni yanıltacak kadar belirsizse netleştir.

## 3. Editör okuması

Her dersi kaynağıyla yan yana oku. Denetim listesi:

**Doğruluk**
- Her bilgi kaynakla ve güvenilir bilgiyle uyumlu mu? Tarih, sayı, ad, eser–yazar, filozof–görüş, ayet–sure eşleşmeleri doğru mu? Kaynaktaki her başlık derste var mı?
- Ders kendi içinde ve önceki dersle çelişiyor mu?
- Matematikte her sayısal sonucu yeniden hesapla; şekiller verilen ölçülerle uyumlu mu?

**Biçim** (CLAUDE.md "Ders biçimi")
- Ön madde, başlık, Arapça giriş kutusu, "Bu dersin sonunda", sınav kutusu, "Önce hatırla", anlatım, "ÖSYM tuzakları", "Kendini dene" (3 soru), "Özet kartı" (en çok 6 madde), "Sonraki adım" sırasıyla var mı?
- "Önce hatırla" gerçekten **önceki dersin dosyasında** anlatılan bir bilgiyi mi soruyor? (Önceki ders dosyası yazılmışsa onunla, henüz yoksa önceki dersin kaynağıyla karşılaştır.)
- Emoji, öğrenci adı, kişisel bilgi yok.

**Sorular** (derste 3, alıştırmada 10 ya da 12)
- Tek ve tartışmasız doğru cevap (cevap, ders kitaplarının farklı tanımladığı bir ayrıntıya göre değişmiyor; örn. kapalı aralığın uç noktası yerel ekstremum sayılır mı?); çeldiriciler inandırıcı ama açıkça yanlış; seçenekler benzer uzunlukta; doğru cevap biçimden anlaşılmıyor.
- Soru dersteki bilgiyle çözülebiliyor; "ÖSYM tarzı" sorular o dersin sınav tarzında (yazar.md'deki tablo).
- Olumsuz ifadeler kalın; yargılar alt alta; çözüm doğru cevabı ve güçlü çeldiricileri açıklıyor.
- Cevap harfleri dağılmış (10 soruda her harf 1–3 kez). Bir cevabı değiştirirsen dağılımı yeniden kontrol et.
- Ders içi sorular ile alıştırma soruları birbirini tekrar etmiyor. "Kendini dene" sorusu dersteki çözümlü örneğin aynısı değil; derste bir örnek ya da tablo satırı bir sorunun cevabını önceden vermiyor. (İlk denetimlerde en sık çıkan hata buydu.)

**Görseller**
- Her görseli **gör**: şema ve çizim için `.venv/bin/python tools/gorsel.py bak <dosya>` çıktısındaki PNG'yi aç; fotoğrafı doğrudan aç.
- Yazılar telefonda okunuyor mu, taşma ya da üst üste binme var mı, görsel dersteki bilgiyle çelişiyor mu, üzerinde Türkçe olmayan yazı var mı? Sorunluysa kaynağını (`.mmd`, `.py`) düzeltip yeniden üret ya da görseli değiştir. İndirilmiş bir resmi kaldırırken `.venv/bin/python tools/gorsel.py sil <dosya>` kullan.
- Dersin ön ekiyle başlayan (`gorsel/<ders-id>/<KK>-<AA>-*`) ama hiçbir dosyada kullanılmayan görsel kalmış mı? Kalmışsa sil (kaynağıyla birlikte).
- Alt metin görseli görmeyene anlatıyor mu, alt yazı öğrenciye neye bakacağını söylüyor mu? CC BY ve CC BY-SA görsellerde `Görsel: Yazar, Lisans.` var mı (`gorsel/ATIF.md` ile karşılaştır)?
- Derste en az 3 görsel (matematikte 2) var mı; hepsi şema değil mi?

**Arapça giriş kutusu**
- Doğal Mısır lehçesi mi (fusha değil)? Yazım hatası var mı?
- Kutudaki her iddia derste gerçekten var mı? Terimler Latin harfli Türkçe ve ilk geçtiği yerde Arapça karşılığıyla mı (kutuda adı geçen her kavram, bilim dalı, takvim, dönem adı)? Arapça karşılık dersteki tanımla aynı anlamı veriyor mu? Formül, `$`, isim, yaş yok.

**Dil**
- TDK yazımı, MEB terimleri, "sen" hitabı; kısa ve net cümleler.

Bulduğun her sorunu dosyada düzelt. Bir dosyayı değiştirdiysen `guncelleme` tarihini görev iletisindeki tarihe çek.

## 4. Son denetim

Her dersin için: `python3 tools/denetle.py | grep "<dosya adının başı>"` çıktısı boş, `node .claude/uretim/isleme.cjs <yol>` çıktısı `0 sorun` olmalı (yol uzantısız; site dosyayı böyle işler: KaTeX hatası, işlenmemiş `$` ya da `**`, bozuk tablo ve görsel burada çıkar).

## Rapor

Son iletin kısa olsun, yönetmen onu okuyacak:

```
DENETLENDİ: <n> ders
- <KK.AA> <başlık>: kör <x>/<toplam>; anahtar değişikliği <n>; soru düzeltmesi <n>; içerik düzeltmesi <n>; görsel düzeltmesi <n>
ÖNEMLİ DÜZELTMELER: <bir iki cümleyle en önemlileri ya da "yok">
YAZARLARA NOT: <tekrar eden hata türü varsa; yoksa "yok">
ÇÖZEMEDİKLERİM: <yönetmenin karar vermesi gerekenler ya da "yok">
```
