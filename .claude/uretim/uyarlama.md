# Uyarlama görevi: TYT dersinden AYT dersi

Bu dosya, AYT Tarih'in TYT Tarih ile **aynı MEBİ özetini paylaşan** derslerini yazan alt ajanın iş tanımıdır (73 dersin 54'ü). Bu derslerde anlatım sıfırdan yazılmaz: denetimden geçmiş TYT dersi temel alınır, sorular AYT düzeyinde **yeniden** yazılır. Genel kurallar `CLAUDE.md` ve `.claude/uretim/yazar.md` içindedir; ikisini de oku: sınırlar, soru kalitesi, kendi denetimin ve rapor biçimi aynen geçerlidir.

## Sana verilen

`python3 .claude/uretim/gorev.py ayt-tarih <bas> <son>` çıktısı. Her dersin altında `tyt karşılığı:` satırı vardır: temel alacağın TYT dersi. Satırı olmayan ders sana ait değildir (atla, raporda belirt).

## Her ders için iş sırası

1. **TYT dersini ve alıştırmasını oku:** `<tyt karşılığı>.md` ve `.alistirma.md`. TYT dersi yoksa o dersi yazma; raporda `EKSİK TYT: <KK.AA>` de.
2. **Kaynağı oku:** `raw/mebi/metin/<pdf>.txt`. AYT'nin sorduğu ayrıntılar (ad, tarih, antlaşma maddesi, kurum, eser, sıralama) TYT dersinde var mı, bak.
3. **AYT'deki önceki dersi oku:** görev çıktısındaki ÖNCEKİ DERS (dosyası yoksa kaynağı). AYT'de ders sırası TYT'den farklıdır; "Önce hatırla" AYT sırasına dayanır.
4. **`<yol>.md` dosyasını yaz:**
   - Ön madde: `baslik` (AYT'deki başlık), `ders: ayt-tarih`, `sure`, `kaynak: MEBİ Konu Özeti <AYT pdf kodu>`, `guncelleme`.
   - Konu anlatımı, tablolar, görseller ve "ÖSYM tuzakları" TYT dersinden alınır. Görseller yeniden üretilmez ve kopyalanmaz: aynı dosyalara aynı yolla başvurulur (`gorsel/tyt-tarih/...`), alt metin ve alt yazı korunur.
   - AYT için değişenler:
     - Sınav kutusu `> **AYT'de yeri:** …` diye başlar: AYT bu konudan ne sorar. Kutunun son cümlesi konunun TYT'de de bulunduğunu ve anlatımın ortak olduğunu söyler; TYT'de çalışmış öğrenci anlatımı hızlı geçip sorulara yoğunlaşabilsin.
     - "Bu dersin sonunda" kazanımı AYT düzeyine göre.
     - "Önce hatırla": AYT'deki önceki derse göre.
     - Kaynakta olup TYT dersinde kısa geçilmiş ayrıntıları (kronoloji, kavram, kişi–olay, eser–yazar eşleşmesi) anlatıma ekle; gerekiyorsa bir tuzak ekle.
     - "Kendini dene": 3 **yeni** soru.
     - "Sonraki adım": AYT'deki sonraki derse göre.
   - Arapça giriş kutusu: TYT'dekini temel al, sınav adını AYT yap, eklediğin bilgi varsa yansıt.
5. **`<yol>.alistirma.md` dosyasını yaz:** 10 **yeni** soru (3 Kolay, 3 Orta, 4 ÖSYM tarzı), `yazar.md`'deki "AYT Tarih" tarzında: kavram ve dönem bilgisi, olaylar arası bağlantı, kronolojik sıralama, kişi–olay ve eser eşleşmesi, yorum.
6. **Kendi denetimin:** `yazar.md`'deki adımlar (denetle, isleme, kor --anahtar, öğrenci gözüyle okuma).

## Soru tekrarı yok

TYT dersindeki ve TYT alıştırmasındaki hiçbir soru AYT dosyalarında tekrar edilmez: aynı kök, aynı öncül ya da aynı seçenek kümesi kullanılmaz. Aynı bilgi başka bir açıdan, AYT düzeyinde sorulabilir.

## Rapor

`yazar.md`'deki biçimle. Ayrıca her ders için TYT dersine göre ne eklediğini bir satırda yaz. TYT dersinde hata gördüysen o dosyaya dokunma; raporda `TYT'DE HATA: <KK.AA> …` diye belirt.
