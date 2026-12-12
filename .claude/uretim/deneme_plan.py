#!/usr/bin/env python3
"""Deneme sınavlarının konu planı (yönetmen ve alt ajanlar kullanır). Her dersin 10 denemesi vardır.
  deneme_plan.py <ders-id>          10 denemenin konu dağılımı (özet tablo)
  deneme_plan.py <ders-id> <NN>     NN numaralı denemenin görev bloğu: dosya, ön madde, her sorunun konu etiketi ve dersleri
  deneme_plan.py ozet <yol>         bir dersin özeti: kazanım, özet kartı ve dersteki soruların kökleri (tekrar etmemek için)
  deneme_plan.py kokler <ders-id>   yazılmış denemelerin soru kökleri, konu etiketine göre gruplu (denemeler arası tekrar denetimi)
  deneme_plan.py denetle [ders-id]  yazılmış denemeleri planla karşılaştırır: ön madde (test, soru, sure) ve soru başlıkları birebir aynı olmalı;
                                    ayrıca aynı soruyu arar: bir deneme sorusu aynı ya da başka bir denemedeki, dersteki ya da alıştırmadaki soruyla neredeyse aynı metinse yazar
                                    (bir parçaya bağlı ikili sorular, "26. ve 27. soruları aşağıdaki parçaya göre…", birbirinin tekrarı sayılmaz)
  deneme_plan.py kartlar <ders-id>  dersin yazılmış bütün alt konularının özet kartları (dersler arası çelişki denetimi için)
  deneme_plan.py iz <ders-id> [NN]  soruların izi: her sorunun öğrencinin gördüğü kısmının (kök, seçenekler, şekil) ve cevap harfinin özeti; çıktı bir dosyaya yazılır
  deneme_plan.py iz <yol>           bir dersin sorularının izi: dersteki "Kendini dene" soruları (K1, K2, K3) ve alıştırma soruları (Soru 1, …)
  deneme_plan.py degisen <iz dosyası>  o izden beri kökü, seçeneği, şekli ya da cevabı değişen sorular: bunlar yeniden kör çözülür
                                    ("DEĞİŞEN SORULAR: D03 Soru 7, …"; ders izinde "DEĞİŞEN SORULAR (<yol>): K2, Soru 7")

Plan: her soru bir "yuva"dır. Yuva, sırayla dönen konu seçeneklerinden oluşur; N. deneme (N-1). seçeneği alır.
Böylece soru sayısı ve konu dağılımı gerçek sınavdaki gibi kalır, 10 deneme birlikte bütün konuları kapsar.
Seçenek: konu no (aynı dersin konusu) ya da (ders-id, konu no) (AYT Matematik, TYT müfredatındaki ortak konuları da sorar).
Planı burada olmayan derslerin (TYT Türkçe, Matematik, Fizik, Kimya, Biyoloji) denemeleri bu araçtan önce yazıldı: görev bloğu yerine mevcut başlıklar yazdırılır."""
import json, re, sys, hashlib, pathlib, collections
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
AYNI = 0.6   # kök + seçenek metninin üçlü sözcük dizilerindeki örtüşme (Jaccard); aynı kalıbın başka sayılarla sorulması 0,5'i geçmez
def diziler(yol):
    """[(soru adı, kök ve seçeneklerin üçlü sözcük dizileri, ikili soru başlığı)]: görsel satırları ve çözüm sayılmaz.
    İkili soru başlığı: "26. ve 27. soruları aşağıdaki parçaya göre" (yoksa None); aynı başlığı taşıyan iki soru bir parçayı paylaşır."""
    son = []
    for b in re.split(r"^### ", govde(yol), flags=re.M)[1:]:
        ad, _, metin = b.split("**Cevap:**")[0].partition("\n")
        w = re.findall(r"[0-9a-zçğıöşüâîû]+", re.sub(r"!\[[^\]]*\]\([^)]*\)", " ", metin).replace("İ", "i").replace("I", "ı").lower())
        ikili = re.search(r"\d+\. ve \d+\. soruları aşağıdaki parçaya göre", metin)
        son.append((ad.split(" · ")[0], {" ".join(w[i:i + 3]) for i in range(len(w) - 2)}, ikili.group(0) if ikili else None))
    return son
def ayni_sorular(ders):
    """Dersin denemelerindeki her soruyu aynı denemenin ve öteki denemelerin sorularıyla, bir de dersin (planın başvurduğu derslerin)
    ders + alıştırma sorularıyla karşılaştırır. Bir parçaya bağlı ikili sorular birbirinin tekrarı sayılmaz."""
    den = [(str(f.relative_to(K)), ad, d, c) for f in sorted((K / "denemeler" / ders).glob("*.md")) for ad, d, c in diziler(f.relative_to(K))]
    kaynak = {ders} | {y[0] for yuva in PLAN.get(ders, {}).get("yuva", []) for y in yuva if isinstance(y, tuple)}
    havuz = [(str(f.relative_to(K)), ad, d, None) for k in sorted(kaynak) for f in sorted((K / "dersler" / k).rglob("*.md")) for ad, d, _ in diziler(f.relative_to(K))]
    for i, (f, ad, d, c) in enumerate(den):
        for f2, ad2, d2, c2 in den[:i] + havuz:
            if not (f == f2 and c and c == c2) and d and d2 and len(d & d2) / len(d | d2) >= AYNI:
                yield f"{f} {ad}: {f2} içindeki {ad2} ile neredeyse aynı (örtüşme %{round(100 * len(d & d2) / len(d | d2))}); biri yeniden yazılmalı"
def soru_izi(b):
    sekil = "".join(hashlib.sha1((K / g).read_bytes()).hexdigest() if (K / g).exists() else "yok" for g in re.findall(r"\]\((gorsel/[^) \"]+)", b))
    return hashlib.sha1((" ".join(b.split("**Çözüm:**")[0].split()) + sekil).encode("utf8")).hexdigest()[:12]
def izler(ders, nolar=()):
    """{"D03 Soru 7": iz}. İz, kör çözenin gördüğü her şeyi (başlık, kök, seçenekler, şekil dosyasının içeriği) ve cevap harfini kapsar; çözüm metnini kapsamaz."""
    son = {}
    for f in sorted((K / "denemeler" / ders).glob("*.md")):
        if nolar and int(f.stem) not in nolar: continue
        for i, b in enumerate(re.split(r"^### ", govde(f.relative_to(K)), flags=re.M)[1:], 1): son[f"D{f.stem} Soru {i}"] = soru_izi(b)
    return son
def ders_izleri(yol):
    """{"K1": iz, …, "Soru 7": iz}: dersteki "Kendini dene" soruları (tools/kor.py'deki adlarıyla K1, K2, K3) ve alıştırma soruları; iz, deneme izleriyle aynı kapsamdadır."""
    m = re.search(r"^## Kendini dene[^\n]*\n(.*?)(?=^## |\Z)", govde(yol + ".md"), flags=re.S | re.M)
    return {f"{on}{i}": soru_izi(b) for on, metin in (("K", m.group(1) if m else ""), ("Soru ", govde(yol + ".alistirma.md")))
            for i, b in enumerate(re.split(r"^### ", metin, flags=re.M)[1:], 1)}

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
elif sys.argv[1] == "iz":
    hedef = sys.argv[2].removesuffix(".md")
    print(hedef)
    for ad, iz in (ders_izleri(hedef) if hedef.startswith("dersler/") else izler(hedef, [int(x) for x in sys.argv[3:]])).items(): print(ad, iz)
elif sys.argv[1] == "degisen":
    ders, *satirlar = pathlib.Path(sys.argv[2]).read_text(encoding="utf8").split("\n")
    eski = dict(x.rsplit(" ", 1) for x in satirlar if x.strip())
    if ders.startswith("dersler/"):   # ders izi: K soruları önce, sonra alıştırma soruları numara sırasıyla
        yeni = ders_izleri(ders)
        sirali = sorted(set(eski) | set(yeni), key=lambda a: (a[0] != "K", int(re.sub(r"\D", "", a))))
        print(f"DEĞİŞEN SORULAR ({ders}): " + (", ".join(a for a in sirali if eski.get(a) != yeni.get(a)) or "yok"))
    else:
        yeni = izler(ders, {int(a[1:3]) for a in eski})
        print("DEĞİŞEN SORULAR: " + (", ".join(a for a in sorted(set(eski) | set(yeni)) if eski.get(a) != yeni.get(a)) or "yok"))
elif sys.argv[1] == "denetle":
    sorun = []
    for ders in sys.argv[2:] or sorted(x.name for x in (K / "denemeler").iterdir() if x.is_dir()):
        sorun += ayni_sorular(ders)
        for f in sorted((K / "denemeler" / ders).glob("*.md")) if ders in PLAN else []:
            p, s, m, ad = PLAN[ders], deneme(ders, int(f.stem)), f.read_text(encoding="utf8"), f.relative_to(K)
            on = dict(re.findall(r"^(\w+): *(.*?) *$", m.split("---\n", 2)[1], flags=re.M))
            for alan, beklenen in (("baslik", f"Deneme {int(f.stem)}"), ("ders", ders), ("test", p["test"]), ("soru", str(len(s))), ("sure", str(p["sure"]))):
                if on.get(alan, "").strip('"') != beklenen: sorun.append(f"{ad}: ön maddede {alan} \"{on.get(alan)}\", planda \"{beklenen}\"")
            var, olmali = re.findall(r"^### (.*?) *$", m, flags=re.M), [f"Soru {i} · {e[0]}" for i, e in enumerate(s, 1)]
            if len(var) != len(olmali): sorun.append(f"{ad}: {len(var)} soru başlığı var, planda {len(olmali)}")
            sorun += [f"{ad}: başlık \"### {v}\", planda \"### {o}\"" for v, o in zip(var, olmali) if v != o]
    print("\n".join(sorun) or "Deneme planı: sorun yok"); sys.exit(1 if sorun else 0)
elif sys.argv[1] not in PLAN:
    ders, n = sys.argv[1], int(sys.argv[2]) if len(sys.argv) > 2 else None
    print(f"{ders}: bu dersin deneme planı bu dosyada tanımlı değil (denemeleri plan aracından önce yazıldı).")
    print(f"Soru başlıkları (### Soru N · <konu>) dosyadaki gibi kalır. Sorunun dersleri, başlıktaki konunun dersleridir: index.md ya da dersler/{ders}/ içinde ara.")
    for f in sorted((K / "denemeler" / ders).glob("*.md")):
        if n in (None, int(f.stem)): print(f"\n{f.relative_to(K)}\n" + "\n".join(re.findall(r"^### .*", f.read_text(encoding="utf8"), flags=re.M)))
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
