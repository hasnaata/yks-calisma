#!/usr/bin/env python3
"""Deneme sınavlarının konu planı (yönetmen ve alt ajanlar kullanır). Her dersin 10 denemesi vardır.
  deneme_plan.py <ders-id>          10 denemenin konu dağılımı (özet tablo)
  deneme_plan.py <ders-id> <NN>     NN numaralı denemenin görev bloğu: dosya, ön madde, her sorunun konu etiketi ve dersleri
  deneme_plan.py ozet <yol>         bir dersin özeti: kazanım, özet kartı ve dersteki soruların kökleri (tekrar etmemek için)
  deneme_plan.py kokler <ders-id>   yazılmış denemelerin soru kökleri, konu etiketine göre gruplu (denemeler arası tekrar denetimi)
  deneme_plan.py denetle [ders-id]  yazılmış denemeleri planla karşılaştırır: ön madde (test, soru, sure) ve soru başlıkları birebir aynı olmalı
  deneme_plan.py kartlar <ders-id>  dersin yazılmış bütün alt konularının özet kartları (dersler arası çelişki denetimi için)

Plan: her soru bir "yuva"dır. Yuva, sırayla dönen konu seçeneklerinden oluşur; N. deneme (N-1). seçeneği alır.
Böylece soru sayısı ve konu dağılımı gerçek sınavdaki gibi kalır, 10 deneme birlikte bütün konuları kapsar.
Seçenek: konu no (aynı dersin konusu) ya da (ders-id, konu no) (AYT Matematik, TYT müfredatındaki ortak konuları da sorar)."""
import json, re, sys, pathlib, collections
K = pathlib.Path(__file__).resolve().parent.parent.parent
M = {x["id"]: x for x in json.loads((K / "data/mufredat.json").read_text(encoding="utf8"))}
T = "tyt-matematik"
EDS = "Türk Dili ve Edebiyatı-Sosyal Bilimler-1 Testi · "
PLAN = {
    "tyt-tarih": dict(test="Sosyal Bilimler Testi · Tarih", sure=6, yuva=[
        [1, 2, 3, 4], [5, 6, 9, 8, 11, 7, 10], [12, 13, 14, 15, 16], [17, 18], [19, 19, 18]]),
    "tyt-cografya": dict(test="Sosyal Bilimler Testi · Coğrafya", sure=6, yuva=[
        [4, 2, 3, 1], [5], [9, 10], [11, 6, 11], [13, 7, 8, 12]]),
    "tyt-felsefe": dict(test="Sosyal Bilimler Testi · Felsefe", sure=6, yuva=[
        [1, 2, 10], [4, 3], [6, 5], [8, 7, 9], [11, 12, 13, 14, 15]]),
    "tyt-din-kulturu-ve-ahlak-bilgisi": dict(test="Sosyal Bilimler Testi · Din Kültürü ve Ahlak Bilgisi", sure=6, yuva=[
        [1, 6], [3, 2], [4, 9], [7, 5], [8, 10]]),
    "ayt-tarih": dict(test=EDS + "Tarih-1", sure=15, yuva=[
        [1, 2, 3], [4, 5, 6], [7, 8, 10, 9], [11, 12, 13], [14, 15], [16, 17, 18], [19], [20], [21, 22], [23, 24, 25, 26]]),
    "ayt-cografya": dict(test=EDS + "Coğrafya-1", sure=10, yuva=[
        [1, 8], [2, 9], [4, 3], [10, 11, 4], [12, 6, 5], [7, 13, 7]]),
    "ayt-turk-dili-ve-edebiyati": dict(test=EDS + "Türk Dili ve Edebiyatı", sure=40, yuva=[
        [1, 30], [30, 1], [2], [2], [3], [3, 13, 18, 24], [4, 5, 29], [6], [14, 25, 28], [7], [7], [31, 7],
        [8, 19], [15, 26], [9, 10], [20, 15], [11, 16], [21, 16], [12], [12], [17], [22], [27, 25, 27, 24], [32, 23]]),
    "ayt-matematik": dict(test="Matematik Testi", sure=100, yuva=[
        [(T, 1)], [(T, 2), (T, 3)], [(T, 4), (T, 14)], [(T, 6), (T, 8), (T, 7)], [(T, 11), (T, 12)], [1], [(T, 13)], [(T, 15)], [2],
        [5, 6, 4, 3], [(T, 9)], [7, 7, 8], [10, 9, 10], [10], [11], [12], [14, 13, 14], [15], [16], [17], [17],
        [18], [18], [19], [19], [19], [20], [21], [21], [21],
        [(T, 18), (T, 20)], [(T, 19), (T, 21)], [(T, 22), (T, 25), (T, 23), (T, 25), (T, 24)], [25, 26], [27, 28],
        [22], [22, 24], [23], [29], [24, 29]]),
}
def konu(ders, sec):
    """(ders-id, konu sözlüğü, etiket): başka dersin konusuysa etikete sınav adı eklenir (öğrenci hangi listede arayacağını bilsin)."""
    d, no = sec if isinstance(sec, tuple) else (ders, sec)
    k = next(k for k in M[d]["konular"] if k["no"] == no)
    return d, k, k["ad"] + (f" ({M[d]['sinav']})" if d != ders else "")
def deneme(ders, n):
    """N. denemenin soruları: [(etiket, ders-id, konu, öncelikli alt konu)]. Öncelikli alt konu, konunun her çıkışında sıradaki derse geçer."""
    sayac, son = collections.Counter(), []
    for i in range(1, n + 1):
        son = []
        for y in PLAN[ders]["yuva"]:
            d, k, etiket = konu(ders, y[(i - 1) % len(y)])
            son.append((etiket, d, k, k["altkonular"][sayac[d, k["no"]] % len(k["altkonular"])]))
            sayac[d, k["no"]] += 1
    return son
def govde(yol):
    m = (K / yol).read_text(encoding="utf8")
    return m.split("---\n", 2)[2] if m.startswith("---\n") else m
def kokler(metin):
    """[(başlık, kök)]: her sorunun başlığı ve seçeneklere kadar olan kökü tek satırda."""
    return [(b.strip(), " ".join(k.split())) for b, k in re.findall(r"^### (Soru[^\n]*)\n(.*?)(?=^A\) )", metin, flags=re.S | re.M)]

if sys.argv[1] == "ozet":
    yol = sys.argv[2].removesuffix(".md")
    if not (K / (yol + ".md")).exists():
        pdf = next((a["pdf"] for d in M.values() for k in d["konular"] for a in k["altkonular"] if a["yol"] == yol), "?")
        sys.exit(f"DERS DOSYASI YOK: {yol}.md (henüz yazılmamış). Soruyu kaynaktan yaz: raw/mebi/metin/{pdf}.txt; raporda EKSİK DERS diye belirt.")
    m = govde(yol + ".md")
    print(re.search(r"^# .*", m, flags=re.M).group(0))
    for b in (r"\*\*Bu dersin sonunda:?\*\*[^\n]*", r"^## Özet kartı\n.*?(?=^## )"):
        if (x := re.search(b, m, flags=re.S | re.M)): print(x.group(0).strip())
    print("DERSTEKİ SORULAR (deneme sorusu bunları tekrar etmez):")
    for ad, dosya in (("ders", yol + ".md"), ("alıştırma", yol + ".alistirma.md")):
        for b, k in kokler(govde(dosya)) if (K / dosya).exists() else []: print(f"- [{ad}] {k[:230]}")
elif sys.argv[1] == "kokler":
    ders, grup = sys.argv[2], collections.defaultdict(list)
    for f in sorted((K / "denemeler" / ders).glob("*.md")):
        for b, k in kokler(govde(f.relative_to(K))):
            no, _, etiket = b.partition(" · ")
            grup[etiket].append(f"  D{f.stem} {no}: {k[:330]}")
    for etiket, satirlar in grup.items(): print(f"\n## {etiket} ({len(satirlar)} soru)\n" + "\n".join(satirlar))
elif sys.argv[1] == "kartlar":
    for k in M[sys.argv[2]]["konular"]:
        for a in k["altkonular"]:
            if not (K / (a["yol"] + ".md")).exists(): continue
            x = re.search(r"^## Özet kartı\n(.*?)(?=^## |\Z)", govde(a["yol"] + ".md"), flags=re.S | re.M)
            print(f"\n### {k['no']}.{a['no']} {a['ad']}  [{a['yol']}]\n" + (x.group(1).strip() if x else "(özet kartı yok)"))
elif sys.argv[1] == "denetle":
    sorun = []
    for ders in sys.argv[2:] or list(PLAN):
        for f in sorted((K / "denemeler" / ders).glob("*.md")):
            p, s, m, ad = PLAN[ders], deneme(ders, int(f.stem)), f.read_text(encoding="utf8"), f.relative_to(K)
            on = dict(re.findall(r"^(\w+): *(.*?) *$", m.split("---\n", 2)[1], flags=re.M))
            for alan, beklenen in (("baslik", f"Deneme {int(f.stem)}"), ("ders", ders), ("test", p["test"]), ("soru", str(len(s))), ("sure", str(p["sure"]))):
                if on.get(alan, "").strip('"') != beklenen: sorun.append(f"{ad}: ön maddede {alan} \"{on.get(alan)}\", planda \"{beklenen}\"")
            var, olmali = re.findall(r"^### (.*?) *$", m, flags=re.M), [f"Soru {i} · {e[0]}" for i, e in enumerate(s, 1)]
            if len(var) != len(olmali): sorun.append(f"{ad}: {len(var)} soru başlığı var, planda {len(olmali)}")
            sorun += [f"{ad}: başlık \"### {v}\", planda \"### {o}\"" for v, o in zip(var, olmali) if v != o]
    print("\n".join(sorun) or "Deneme planı: sorun yok"); sys.exit(1 if sorun else 0)
elif len(sys.argv) == 2:
    ders = sys.argv[1]; sayim = collections.Counter()
    for n in range(1, 11):
        s = deneme(ders, n); sayim.update(f"{d} {k['no']}. {k['ad']} [{len(k['altkonular'])} ders]" for _, d, k, _ in s)
        print(f"Deneme {n:2}: " + " | ".join(f"{k['no']}.{a['no']}" + ("t" if d != ders else "") for _, d, k, a in s))
    print(f"\n{len(PLAN[ders]['yuva'])} soru, {PLAN[ders]['sure']} dk. 10 denemede konu başına soru sayısı:")
    for ad, c in sorted(sayim.items(), key=lambda x: (x[0].split()[0], int(x[0].split()[1].rstrip(".")))): print(f"  {c:3}  {ad}")
    eksik = [f"{k['no']}. {k['ad']}" for k in M[ders]["konular"] if not any(x.startswith(f"{ders} {k['no']}. ") for x in sayim)]
    print("Hiç sorulmayan konu:", ", ".join(eksik) or "yok")
else:
    ders, n = sys.argv[1], int(sys.argv[2]); p, s = PLAN[ders], deneme(ders, int(sys.argv[2])); q = len(s)
    kolay = secici = max(1, round(q * 0.2))
    print(f"Deneme dosyan: denemeler/{ders}/{n:02d}.md   ({M[ders]['sinav']} {M[ders]['ad']}, {q} soru)")
    print(f"Şekil adı ön eki: gorsel/{ders}/d{n:02d}-<soru no>-<kısa ad>   (örn. gorsel/{ders}/d{n:02d}-07-grafik.svg)")
    print(f"Ön madde:\n---\nbaslik: Deneme {n}\nders: {ders}\ntest: {p['test']}\nsoru: {q}\nsure: {p['sure']}\nguncelleme: <bugün>\n---")
    print(f"Zorluk: {kolay} kolay, {q - kolay - secici} orta, {secici} seçici; dosyada karışık sırada (kolaylar başta toplanmaz).")
    print("SORULAR (başlık birebir böyle yazılır; soru, 'öncelikli ders'teki bilgiyle çözülür):")
    for i, (etiket, d, k, a) in enumerate(s, 1):
        print(f"### Soru {i} · {etiket}")
        print(f"  öncelikli ders: {k['no']}.{a['no']} {a['ad']}\n    yol: {a['yol']}")
        diger = [x for x in k["altkonular"] if x is not a]
        if diger: print("  konunun diğer dersleri: " + "; ".join(f"{k['no']}.{x['no']} {x['ad']}" for x in diger))
