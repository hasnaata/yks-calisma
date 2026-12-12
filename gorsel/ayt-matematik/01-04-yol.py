import sys; sys.path.insert(0, "tools")
from cizim import *

# Bisikletli: (0, 0), (1, 12), (2, 20), (3, 36). Saatlik ortalama hızlar 12, 8, 16 km/sa; [0, 3] için 12 km/sa.
P = [(0, 0), (1, 12), (2, 20), (3, 36)]
fig, ax = sekil(5.4, 4.2)
eksenler(ax, x=(0, 3.7), y=(0, 42))
ax.set_xticks([1, 2, 3]); ax.set_xticklabels(["1", "2", "3"])
ax.set_yticks([12, 20, 36]); ax.set_yticklabels(["12", "20", "36"])
xs, ys = zip(*P); ax.plot(xs, ys, color=MAVI)
ax.plot([0, 3], [0, 36], "--", color=KIRMIZI, lw=1.6)
for x0, y0 in P[1:]:
    ax.plot([x0, x0], [0, y0], ":", color=SOLUK, lw=1.2); ax.plot([0, x0], [y0, y0], ":", color=SOLUK, lw=1.2)
for x0, y0 in P: nokta(ax, x0, y0, renk=MAVI)
kutu = dict(facecolor="white", edgecolor="none", pad=1.0, alpha=0.9)
ax.text(0.5, 8.5, "12 km/sa", color=MAVI, fontsize=11, ha="right", bbox=kutu)
ax.text(1.5, 13.0, "8 km/sa", color=MAVI, fontsize=11, ha="left", va="top", bbox=kutu)
ax.text(2.62, 24.5, "16 km/sa", color=MAVI, fontsize=11, ha="left", bbox=kutu)
ax.text(1.55, 25.5, "ortalama\n12 km/sa", color=KIRMIZI, fontsize=11, ha="right", bbox=kutu)
ax.text(3.65, 1.5, "saat", ha="right", fontsize=12, color=SOLUK)
ax.text(0.08, 40, "yol (km)", fontsize=12, color=SOLUK)
kaydet(fig, __file__)
