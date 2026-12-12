#!/usr/bin/env python3
"""Üretim hattı için görev blokları (yönetmen ve alt ajanlar kullanır).
  gorev.py <ders-id>                 alt konuları sıra numarasıyla listeler (D = ders ve alıştırma var)
  gorev.py <ders-id> <bas> <son>     sıra numarası [bas, son] aralığı (1 tabanlı, dahil) için görev bloğu
  gorev.py <ders-id> --parcalar N    yazılmamış dersleri art arda en çok N'lik parçalara böler (JSON: [[bas, son], ...])"""
import json, sys, pathlib
K = pathlib.Path(__file__).resolve().parent.parent.parent
d = {x["id"]: x for x in json.loads((K / "data/mufredat.json").read_text(encoding="utf8"))}[sys.argv[1]]
L = [(k["no"], a["no"], a["ad"], a["yol"], a["pdf"]) for k in d["konular"] for a in k["altkonular"]]
def var(y): return (K / (y + ".md")).exists() and (K / (y + ".alistirma.md")).exists()
# AYT Tarih'in 54 dersi TYT Tarih ile aynı MEBİ özetini paylaşır: ayt-tarih-ortak.json {AYT sıra no: TYT sıra no}
ORTAK = {}
if d["id"] == "ayt-tarih":
    T = [a["yol"] for x in json.loads((K / "data/mufredat.json").read_text(encoding="utf8")) if x["id"] == "tyt-tarih" for k in x["konular"] for a in k["altkonular"]]
    ORTAK = {L[int(a) - 1][3]: T[t - 1] for a, t in json.loads((K / ".claude/uretim/ayt-tarih-ortak.json").read_text()).items()}
def satir(x): return (f"- {x[0]}.{x[1]} {x[2]}{'  [YAZILMIŞ]' if var(x[3]) else ''}\n  yol: {x[3]}\n  pdf: {x[4]}"
                      + (f"\n  tyt karşılığı: {ORTAK[x[3]]}" if x[3] in ORTAK else ""))
if len(sys.argv) == 2:
    for i, x in enumerate(L, 1): print(f"{i:3} {'D' if var(x[3]) else '.'} {x[0]}.{x[1]} {x[2]}")
elif sys.argv[2] == "--parcalar":
    n, p = int(sys.argv[3]), []
    for i, x in enumerate(L, 1):
        if var(x[3]): continue
        if p and p[-1][1] == i - 1 and i - p[-1][0] < n: p[-1][1] = i
        else: p.append([i, i])
    print(json.dumps(p))
else:
    b, s = int(sys.argv[2]), int(sys.argv[3])
    print(f"Ders: {d['sinav']} {d['ad']} (ders-id: {d['id']}). Görsel adı ön eki: gorsel/{d['id']}/<KK>-<AA>-")
    print("ÖNCEKİ DERS:" if b > 1 else "ÖNCEKİ DERS: yok (bu, dersin ilk konusu)")
    if b > 1: print(satir(L[b - 2]))
    print("SENİN DERSLERİN:")
    for x in L[b - 1:s]: print(satir(x))
    print("SONRAKİ DERS:" if s < len(L) else "SONRAKİ DERS: yok (bu, dersin son konusu; 'Sonraki adım' deneme sınavlarına yönlendirir)")
    if s < len(L): print(satir(L[s]))
