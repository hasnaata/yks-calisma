#!/usr/bin/env python3
"""Yönetmen aracı: denetimden geçmiş dersleri yayına hazırlar (aynı klasörde başka ajanlar yazmaya devam ederken de çalışır).

  yayinla.py "<commit iletisi>" <hedef> [...]
  hedef:  <ders-id>:<bas>-<son>   sıra numaraları gorev.py'deki gibi (1 tabanlı, dahil)
          <ders-id>               dersin bütün alt konuları
          deneme:<ders-id>        o dersin denemeleri

1. Hedef derslerin dosyalarını ve görsellerini, ayrıca izlenen dosyalardaki değişiklikleri sahneye alır.
2. Sahnedeki ağacı geçici klasöre çıkarır ve kataloğu (data/mufredat.json, index.md) orada üretir:
   yalnızca yayımlanan dersler "hazır" görünür, yazımı süren dersler görünmez.
3. Aynı ağaçta biçim (tools/denetle.py) ve işleme (isleme.cjs) denetimini çalıştırır.
4. Temizse commit atar. Push ayrı yapılır."""
import json, os, re, shutil, subprocess, sys, tempfile, pathlib
K = pathlib.Path(__file__).resolve().parent.parent.parent
def git(*a): return subprocess.run(["git", "-C", str(K), *a], check=True, text=True, capture_output=True).stdout
def gorseller(md):
    """Bir .md dosyasının kullandığı görseller ve kaynakları (.py, .mmd)."""
    for g in re.findall(r"!\[[^\]]*\]\(([^ )]+)", (K / md).read_text(encoding="utf8")):
        yield from (str(q.relative_to(K)) for q in (K / g).parent.glob(pathlib.Path(g).stem + ".*"))
mesaj, hedefler = sys.argv[1], sys.argv[2:]
M = {x["id"]: x for x in json.loads((K / "data/mufredat.json").read_text(encoding="utf8"))}
ekle, ders_sayisi = set(), 0
for h in hedefler:
    if h.startswith("deneme:"):
        ders = h[7:]
        ekle.update(str(q.relative_to(K)) for q in (K / "denemeler" / ders).glob("*.md"))
        ekle.update(str(q.relative_to(K)) for q in (K / "gorsel" / ders).glob("d[0-9][0-9]-*"))
        continue
    ders, _, aralik = h.partition(":")
    L = [(k["no"], a["no"], a["yol"]) for k in M[ders]["konular"] for a in k["altkonular"]]
    b, s = map(int, aralik.split("-")) if aralik else (1, len(L))
    for kn, an, yol in L[b - 1:s]:
        for uz in (".md", ".alistirma.md"):
            if not (K / (yol + uz)).exists(): sys.exit(f"Eksik dosya: {yol}{uz}")
            ekle.add(yol + uz)
        ekle.update(str(q.relative_to(K)) for q in (K / "gorsel" / ders).glob(f"{kn:02d}-{an:02d}-*"))
        ders_sayisi += 1
degisen = [f for f in git("diff", "--name-only").splitlines() if f.endswith(".md") and (K / f).exists()]
for md in [f for f in ekle if f.endswith(".md")] + degisen: ekle.update(gorseller(md))
git("add", "-u")                                                   # araçlar, ATIF.md, log.md, eski derslerdeki düzeltmeler
git("add", "--", ".claude/uretim", ".gitignore", "tools", *sorted(ekle))
with tempfile.TemporaryDirectory() as t:
    T = pathlib.Path(t)
    git("checkout-index", "-a", f"--prefix={t}/")
    subprocess.run([sys.executable, str(T / "tools/mufredat.py")], check=True)
    for f in ("data/mufredat.json", "index.md"): shutil.copy(T / f, K / f)
    git("add", "data/mufredat.json", "index.md")
    d = subprocess.run([sys.executable, str(T / "tools/denetle.py")], text=True, capture_output=True).stdout.splitlines()
    # Yazımı süren derslerin resimleri ATIF.md'de satır olarak durur ama henüz yayımlanmaz: ara yayınlarda hata sayılmaz.
    sorun = [l for l in d[1:] if l != "Biçim denetimi: sorun yok" and not l.startswith("ATIF.md: dosya yok")]
    i = subprocess.run(["node", str(T / ".claude/uretim/isleme.cjs")], text=True, capture_output=True,
                       env={**os.environ, "NODE_PATH": str(K / ".venv/node/node_modules")})
    if i.returncode: sorun += (i.stdout + i.stderr).splitlines()
    p = subprocess.run([sys.executable, str(T / ".claude/uretim/deneme_plan.py"), "denetle"], text=True, capture_output=True)   # deneme başlıkları ve ön madde planla aynı mı
    if p.returncode: sorun += (p.stdout + p.stderr).splitlines()
    print(d[0]); print((i.stdout.splitlines() or ["işleme denetimi çalışmadı"])[-1])
if sorun:
    print("\n".join(sorun)); sys.exit("Yayın durduruldu: yukarıdaki sorunları düzelt (sahne olduğu gibi bırakıldı).")
git("commit", "-q", "-m", mesaj + "\n\nCo-Authored-By: Claude Fable 5.2 <noreply@anthropic.com>")
print(f"{ders_sayisi} ders, {len(ekle)} dosya:", git("log", "--oneline", "-1").strip())
