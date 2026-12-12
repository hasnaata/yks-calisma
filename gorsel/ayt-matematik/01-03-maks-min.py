import sys; sys.path.insert(0, "tools")
from cizim import *

# f: [−2, 6] → R. Uğrak noktaları (−2, 1), (1, 5), (4, −2), (6, 3); aralarda tekdüze (kosinüs geçişi).
# Artan: (−2, 1) ve (4, 6). Azalan: (1, 4). Maksimum 5 (x = 1), minimum −2 (x = 4). Görüntü kümesi [−2, 5].
P = [(-2, 1), (1, 5), (4, -2), (6, 3)]
def parca(p, q, n=120):
    t = np.linspace(0, 1, n); return p[0] + (q[0] - p[0]) * t, p[1] + (q[1] - p[1]) * (1 - np.cos(np.pi * t)) / 2
fig, ax = sekil(6.0, 4.4)
eksenler(ax, x=(-3.2, 7.4), y=(-3.2, 6.4), izgara=False)
ax.set_xticks([]); ax.set_yticks([])
for p, q in zip(P, P[1:]):
    xs, ys = parca(p, q); ax.plot(xs, ys, color=MAVI if q[1] > p[1] else KIRMIZI)
kutu = dict(facecolor="white", edgecolor="none", pad=1.0, alpha=0.9)
for x0, y0 in P:
    ax.plot([x0, x0], [0, y0], ":", color=SOLUK, lw=1.2); ax.plot([0, x0], [y0, y0], ":", color=SOLUK, lw=1.2)
for x0, y0 in (P[0], P[3]): nokta(ax, x0, y0, renk=YAZI)
nokta(ax, 1, 5, renk=YESIL); nokta(ax, 4, -2, renk=SARI)
for x0, s, yy in ((-2, "−2", -0.25), (1, "1", -0.25), (4, "4", 0.25), (6, "6", -0.25)):
    ax.text(x0, yy, s, ha="center", va="top" if yy < 0 else "bottom", fontsize=13, bbox=kutu)
ax.text(0.15, 3.1, "3", ha="left", va="bottom", fontsize=13, bbox=kutu)
for y0, s in ((5, "5"), (1, "1"), (-2, "−2")):
    ax.text(-0.2, y0, s, ha="right", va="center", fontsize=13, bbox=kutu)
ax.text(1, 5.5, "maksimum", ha="center", color=YESIL, fontsize=12, fontweight="bold")
ax.text(4, -2.75, "minimum", ha="center", color=SARI, fontsize=12, fontweight="bold")
ax.text(-1.55, 3.6, "artan", color=MAVI, fontsize=12, rotation=52)
ax.text(2.55, 2.1, "azalan", color=KIRMIZI, fontsize=12, rotation=-62)
ax.text(5.3, -0.3, "artan", color=MAVI, fontsize=12, rotation=55, ha="center", va="top")
ax.text(6.2, 3.6, "y = f(x)", color=YAZI, fontsize=13)
kaydet(fig, __file__)
