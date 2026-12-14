#!/usr/bin/env python3
"""Ders görselleri için yardımcı araç.

  python3 tools/gorsel.py ara "glucose 3D model"        Wikimedia Commons'ta ara (yalnızca özgür lisanslılar listelenir)
  python3 tools/gorsel.py indir "File:Ad.jpg" gorsel/tyt-biyoloji/03-01-glikoz.jpg
                                                         900 px genişlikte indir, gorsel/ATIF.md'ye atıf satırı ekle
  python3 tools/gorsel.py sil gorsel/.../ad.jpg           İndirdiğin görselden vazgeçtiysen: dosyayı ve ATIF.md satırını siler
  python3 tools/gorsel.py renk gorsel/.../sema.svg ...   Pele'nin ürettiği şemayı site renklerine çevir
  python3 tools/gorsel.py bak gorsel/.../dosya.svg       Görseli telefondaki boyutunda PNG'ye çevir (yolu yazar); sonra o PNG'ye bak

Yalnızca özgür lisanslı (kamu malı, CC0, CC BY, CC BY-SA) görseller indirilir; başka kaynaktan görsel alma."""
import fcntl, hashlib, json, os, re, subprocess, sys, time, pathlib, tempfile, urllib.error, urllib.parse, urllib.request, html
K = pathlib.Path(__file__).resolve().parent.parent
API = "https://commons.wikimedia.org/w/api.php"
UA = {"User-Agent": "yks-calisma-gorsel/1.0 (https://hasnaata.github.io/yks-calisma/; educational, non-commercial)"}
# Wikimedia API sınırı (2026, mediawiki.org/wiki/Wikimedia_APIs/Rate_limits): User-Agent'ında iletişim bilgisi (URL ya da e-posta)
# olmayan istemci dakikada 10 istek, olan 200 istek yapabilir. Resim dosyaları (thumb/upload) bu sınıra girmez.
ARALIK = {"api": 0.4 if re.search(r"https?://|@", UA["User-Agent"]) else 6.5, "medya": 0.2}   # iki istek arası en az süre (sn)
GECICI = pathlib.Path(tempfile.gettempdir())
ATIF = K / "gorsel/ATIF.md"
OZGUR = re.compile(r"^(cc0|public domain|pd\b|cc[ -]by([ -]sa)?[ -]\d)", re.I)

def sira(sinif, ertele=0):
    """Bütün süreçlerin paylaştığı sıra (sınıf başına bir kilit dosyası; içinde bir sonraki isteğin gidebileceği zaman).
    Sırası gelen süreç izinli zamana kadar bekler ve bir sonraki zamanı yazar. ertele: 429 sonrası herkesi o kadar saniye bekletir."""
    with open(GECICI / f"yks-wikimedia-{sinif}.kilit", "a+") as k:
        fcntl.flock(k, fcntl.LOCK_EX); k.seek(0)
        try: t = float(k.read())
        except ValueError: t = 0
        if ertele: t = max(t, time.time() + ertele)
        else:
            time.sleep(max(0, min(t - time.time(), 300)))
            t = time.time() + ARALIK[sinif]
        k.seek(0); k.truncate(); k.write(str(t))

def istek(url, zaman=60):
    """Wikimedia'dan veri alır. İstekler ortak sıradan geçer (API: dakikadaki istek sınırına göre aralıklı); istek kilit dışında gider.
    429 ya da 5xx yanıtında bütün süreçler bekler ve istek yeniden denenir (komut bu yüzden uzun sürebilir)."""
    sinif = "api" if "/w/api.php" in url else "medya"
    if sinif == "api" and ARALIK["api"] > 1:   # yavaş kip: sıra uzunsa çağırana hemen haber ver (zaman aşımında da bu satır görünür)
        ps = subprocess.run(["ps", "-axo", "ucomm=,args="], capture_output=True, text=True).stdout.splitlines()
        n = sum(1 for l in ps if l.lower().startswith("python") and re.search(r"gorsel\.py (ara|indir)", l))
        if n * ARALIK["api"] > 45:
            print(f"Wikimedia sırası: bekleyen {n} istek var, tahmini bekleme {max(1, round(n * ARALIK['api'] / 60))} dk (Wikimedia dakikada 10 isteğe izin "
                  "veriyor; bütün ajanlar aynı sırada). Komut zaman aşımına uğrarsa aynısını Bash timeout=600000 ile ya da arka planda yeniden çalıştır; "
                  "sonuç önbelleğe alınır. Fotoğraf şart değilse bekleme: grafik, zaman şeridi ya da harita üret.", file=sys.stderr, flush=True)
    for deneme in range(8):
        sira(sinif)
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=zaman) as r: return r.read()
        except urllib.error.HTTPError as e:
            if e.code not in (429, 500, 502, 503, 504): raise
            ra = e.headers.get("Retry-After") or ""   # API sınırı dakikalıktır: Retry-After kısa gelse de pencerenin boşalmasını bekle
            son, bekle = e, max(int(ra) if ra.isdigit() else 0, 20 * (deneme + 1) if sinif == "api" else 5 * 2 ** deneme)
        except (urllib.error.URLError, TimeoutError) as e: son, bekle = e, 5 * 2 ** deneme
        sira(sinif, min(bekle, 120))
    sys.exit(f"Wikimedia yanıt vermiyor ({son}). Birkaç dakika sonra yeniden dene ya da başka bir görsel seç.")
def onbellek(anahtar, deger=None):
    """Arama sonuçları ve dosya bilgileri geçici klasörde saklanır: aynı arama ve aranmış dosyanın indirilmesi yeni API isteği harcamaz."""
    f = GECICI / "yks-wikimedia-onbellek" / (hashlib.sha1(anahtar.encode()).hexdigest() + ".json")
    if deger is None: return json.loads(f.read_text(encoding="utf8")) if f.exists() else None
    f.parent.mkdir(exist_ok=True); g = f.with_suffix(f".{os.getpid()}"); g.write_text(json.dumps(deger), encoding="utf8"); g.replace(f)
    return deger
def api(**p):
    """API yanıtı HTTP 200 ile de hata taşıyabilir (örn. cirrussearch-too-busy-error): geçici hatada bekleyip yeniden dener, hata yanıtını döndürmez."""
    p.update(format="json")
    for deneme in range(20):   # "too busy" yanıtı sık ve kısa sürelidir (ölçüm: isteklerin yarısı): kısa aralıkla, çok kez dene
        r = json.loads(istek(API + "?" + urllib.parse.urlencode(p), 30))
        if "error" not in r: return r
        kod = r["error"].get("code", "")
        if not re.search(r"busy|ratelimit|maxlag|readonly|internal|timeout", kod): break
        sira("api", min(2 + deneme, 10))
    sys.exit(f"Wikimedia API hatası ({kod}: {r['error'].get('info', '')}). Birkaç dakika sonra yeniden dene ya da görseli kendin üret.")
def temiz(s): return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", "", s or ""))).strip()
def bilgi(sayfalar):
    for s in sayfalar:
        ii = (s.get("imageinfo") or [{}])[0]; m = ii.get("extmetadata", {})
        yield {"ad": s["title"], "lisans": temiz(m.get("LicenseShortName", {}).get("value")),
               "yazar": re.sub(r"^(.{6,}?)\1$", r"\1", temiz(m.get("Artist", {}).get("value")))[:80], "aciklama": temiz(m.get("ImageDescription", {}).get("value"))[:140],
               "en": ii.get("width"), "boy": ii.get("height"), "kucuk": ii.get("thumburl"), "sayfa": ii.get("descriptionurl")}
ORTAK = dict(action="query", prop="imageinfo", iiprop="url|size|extmetadata", iiurlwidth=900)

def ara(sorgu):
    r = onbellek("ara:" + sorgu) or onbellek("ara:" + sorgu, api(generator="search", gsrsearch=sorgu + " filetype:bitmap|drawing", gsrnamespace=6, gsrlimit=25, **ORTAK))
    sayfalar = sorted(r.get("query", {}).get("pages", {}).values(), key=lambda x: x.get("index", 0))
    for s in sayfalar: onbellek("dosya:" + s["title"], s)
    n = 0
    for b in bilgi(sayfalar):
        if OZGUR.match(b["lisans"]):
            n += 1; print(f"{b['ad']}\n   {b['lisans']} · {b['yazar']} · {b['en']}x{b['boy']}\n   {b['aciklama']}")
    if not n: print(f"Özgür lisanslı sonuç yok ({len(sayfalar)} dosya bulundu). Başka bir İngilizce sorgu dene.", file=sys.stderr)

def indir(ad, hedef):
    s = onbellek("dosya:" + ad.replace("_", " ")) or next(iter(api(titles=ad, **ORTAK)["query"]["pages"].values()))
    b = next(bilgi([onbellek("dosya:" + s["title"], s)]))
    if not b["kucuk"]: sys.exit("Dosya bulunamadı: " + ad)
    if not OZGUR.match(b["lisans"]): sys.exit(f"Lisans özgür değil ({b['lisans']}); indirilmedi.")
    hedef = pathlib.Path(hedef)
    uz = pathlib.Path(urllib.parse.urlparse(b["kucuk"]).path).suffix.lower()   # svg küçük resimleri .png gelir
    if hedef.suffix.lower() != uz: hedef = hedef.with_suffix(uz)
    hedef.parent.mkdir(parents=True, exist_ok=True)
    hedef.write_bytes(istek(b["kucuk"]))
    hedef = kucult(hedef)
    atif(hedef, f"| [{b['ad'][5:]}]({b['sayfa']}) | {b['yazar'].replace('|', '/')} | {b['lisans']} |\n")
    print(f"{hedef}  ({b['lisans']}; {b['yazar']})")

def atif(dosya, kalan=""):
    """ATIF.md'de bu dosyanın eski satırını siler; kalan verilmişse yeni satırını sona ekler. Kilitli: aynı anda birkaç süreç yazabilir."""
    yol = pathlib.Path(dosya).resolve().relative_to(K)
    with ATIF.open("a+", encoding="utf8") as f:
        fcntl.flock(f, fcntl.LOCK_EX); f.seek(0)
        eski = f.read() or "# Görsel Atıfları\n\nBu sitedeki fotoğraf ve çizimler Wikimedia Commons'tan alınmıştır. Şemalar (.svg) bu site için üretilmiştir.\n\n| Dosya | Eser | Yazar | Lisans |\n|---|---|---|---|\n"
        f.seek(0); f.truncate()
        f.write("".join(l for l in eski.splitlines(keepends=True) if not l.startswith(f"| `{yol}` |")) + (f"| `{yol}` {kalan}" if kalan else ""))
    return yol

def sil(dosya):
    """Vazgeçilen görseli ve ATIF.md'deki satırını siler."""
    pathlib.Path(dosya).unlink(missing_ok=True); print("silindi:", atif(dosya))

def kucult(yol):
    """Saydam olmayan büyük PNG'leri JPEG'e çevirir, hepsini en çok 900 px genişliğe indirir."""
    try: from PIL import Image
    except ImportError: return yol
    g = Image.open(yol); g.load()
    if g.width > 900: g = g.resize((900, round(g.height * 900 / g.width)))
    saydam = g.mode in ("RGBA", "LA", "P") and g.convert("RGBA").getextrema()[3][0] < 250
    if yol.suffix.lower() == ".png" and saydam: g.save(yol, optimize=True); return yol
    yeni = yol.with_suffix(".jpg"); g.convert("RGB").save(yeni, quality=82, optimize=True, progressive=True)
    if yeni != yol: yol.unlink()
    return yeni

RENK = {"--pele-bg": "transparent", "--pele-fg": "#1d1f24", "--pele-muted": "#636a76", "--pele-line": "#636a76",
        "--pele-surface": "#e8f0fc", "--pele-surface-alt": "#dbe7fa", "--pele-border": "#1f5fbf", "--pele-accent": "#1f5fbf"}
def renk(dosyalar):
    for d in dosyalar:
        p = pathlib.Path(d); s = p.read_text(encoding="utf8")
        if 'class="pele' not in s: print("Pele şeması değil, atlandı:", d); continue
        for k, v in RENK.items(): s = re.sub(re.escape(k) + r":[^;\"]+", f"{k}:{v}", s, count=1)
        s = s.replace("font:16px sans-serif", "font:16px system-ui,-apple-system,'Segoe UI',sans-serif")
        p.write_text(s, encoding="utf8"); print("renklendi:", d)

def tarayici():
    """Chrome ya da Chromium'un yolunu bulur (Linux'ta PATH, macOS'ta uygulama klasörü)."""
    import shutil
    for ad in ("google-chrome", "chromium", "chromium-browser",
               "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome", "/Applications/Chromium.app/Contents/MacOS/Chromium"):
        if shutil.which(ad): return shutil.which(ad)
    sys.exit("Chrome bulunamadı: google-chrome ya da chromium kurulu olmalı.")

def bak(dosya):
    """Görselin telefonda (340 px genişlik) nasıl göründüğünü PNG olarak üretir (uzun şemalar da tam çıkar; alttaki boşluk kesilir)."""
    import subprocess, tempfile, hashlib
    d = pathlib.Path(dosya).resolve(); t = pathlib.Path(tempfile.gettempdir()) / ("onizleme-" + hashlib.md5(str(d).encode()).hexdigest()[:10])
    t.mkdir(exist_ok=True); h = t / "s.html"; png = t / (d.stem + ".png")
    h.write_text(f'<body style="margin:0;background:#fff"><img src="file://{d}" style="width:340px;display:block">', encoding="utf8")
    subprocess.run([tarayici(), "--headless=new", "--no-sandbox", "--disable-gpu", "--hide-scrollbars", "--force-device-scale-factor=2",
                    "--window-size=340,4000", f"--user-data-dir={t}/p", f"--screenshot={png}", f"file://{h}"], capture_output=True, timeout=90)
    # Alttaki boşluğu kes. Pillow yalnızca .venv içinde kurulu olabilir; hangi python ile çağrılırsa çağrılsın kırpılır.
    kirp = ("import sys; from PIL import Image, ImageChops; p = sys.argv[1]; g = Image.open(p).convert('RGB'); "
            "k = ImageChops.difference(g, Image.new('RGB', g.size, (255, 255, 255))).getbbox(); "
            "k and g.crop((0, 0, g.width, min(g.height, k[3] + 10))).save(p)")
    adaylar = [sys.executable, str(pathlib.Path(__file__).resolve().parent.parent / ".venv" / "bin" / "python")]
    if not any(pathlib.Path(a).exists() and subprocess.run([a, "-c", kirp, str(png)], capture_output=True).returncode == 0 for a in adaylar):
        print("Uyarı: önizleme kırpılamadı (Pillow yok); görsel sayfanın en üstünde, altı boş.", file=sys.stderr)
    print(png)

if __name__ == "__main__":
    k = sys.argv[1:] or [""]
    if k[0] == "ara" and len(k) == 2: ara(k[1])
    elif k[0] == "indir" and len(k) == 3: indir(k[1], k[2])
    elif k[0] == "sil" and len(k) == 2: sil(k[1])
    elif k[0] == "renk" and len(k) > 1: renk(k[1:])
    elif k[0] == "bak" and len(k) == 2: bak(k[1])
    else: print(__doc__)
