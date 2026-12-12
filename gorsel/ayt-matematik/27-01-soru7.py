import sys; sys.path.insert(0, "tools")
from cizim import *

# Kenarlarına teğet çember çizilmiş ABCD dörtgeni: |AB| = 7, |BC| = 9, |CD| = 8, |DA| = 6.
# Teğet parçaları A: 3, B: 4, C: 5, D: 3. r, yarım açıların toplamı 180° olacak biçimde bulunur.
x = {"A": 3.0, "B": 4.0, "C": 5.0, "D": 3.0}
f = lambda r: sum(np.arctan(r / v) for v in x.values()) - np.pi
lo, hi = 0.01, 10.0
for _ in range(100):
    m = (lo + hi) / 2
    if f(m) > 0: hi = m
    else: lo = m
r = (lo + hi) / 2
fig, ax = sekil(5.0, 4.4)
ax.axis("off"); ax.set_aspect("equal")
t = np.linspace(0, 2 * np.pi, 400)
ax.plot(r * np.cos(t), r * np.sin(t), color=SOLUK, lw=1.5)
aci0 = np.radians(200.0)  # DA kenarındaki değme noktası
koseler = {}
for ad in ("A", "B", "C", "D"):
    yarim = np.arctan(x[ad] / r)       # köşenin gördüğü merkez açının yarısı
    yon = aci0 + yarim
    koseler[ad] = np.hypot(r, x[ad]) * np.array([np.cos(yon), np.sin(yon)])
    aci0 += 2 * yarim
sira = ["A", "B", "C", "D", "A"]
ax.plot([koseler[k][0] for k in sira], [koseler[k][1] for k in sira], color=YAZI, lw=2)
merkez = sum(koseler.values()) / 4
for k, p in koseler.items():
    d = (p - merkez) / np.linalg.norm(p - merkez)
    ax.plot(*p, "o", color=YAZI, markersize=6); ax.text(*(p + 0.45 * d), k, fontsize=13, ha="center", va="center")
for P, Q, metin in (("A", "B", "7"), ("B", "C", "9"), ("C", "D", "8"), ("D", "A", "x")):
    M = (koseler[P] + koseler[Q]) / 2; e = koseler[Q] - koseler[P]; d = np.array([e[1], -e[0]]) / np.linalg.norm(e)
    if np.dot(d, M) < 0: d = -d
    ax.text(*(M + 0.75 * d), metin, fontsize=13, ha="center", va="center", color=KIRMIZI if metin == "x" else MAVI)
for P, Q in (("A", "B"), ("B", "C"), ("C", "D"), ("D", "A")):
    print(P + Q, round(np.linalg.norm(koseler[P] - koseler[Q]), 6))
xs = [p[0] for p in koseler.values()]; ys = [p[1] for p in koseler.values()]
ax.set_xlim(min(xs) - 0.9, max(xs) + 0.9); ax.set_ylim(min(ys) - 0.9, max(ys) + 0.9)
kaydet(fig, __file__)
