import sys; sys.path.insert(0, "tools")
from cizim import *

# Basınç-derinlik grafiği: K: 0,25 m'de 3 kPa (d = 1200), L: 0,25 m'de 2 kPa (d = 800). g = 10.
fig, ax = sekil(4.8, 3.6)
hs = np.array([0, 0.3])
ax.plot(hs, 12 * hs, color=KIRMIZI); ax.plot(hs, 8 * hs, color=MAVI)
ax.plot([0.25, 0.25], [2, 3], "o", color=YAZI, markersize=5, zorder=5)
ax.text(0.302, 3.6, "K", color=KIRMIZI, fontsize=13, fontweight="bold", va="center")
ax.text(0.302, 2.4, "L", color=MAVI, fontsize=13, fontweight="bold", va="center")
ax.set_xlim(0, 0.32); ax.set_ylim(0, 4)
ax.set_xticks([0, 0.05, 0.10, 0.15, 0.20, 0.25, 0.30]); ax.set_xticklabels(["0", "", "0,10", "", "0,20", "", "0,30"])
ax.set_yticks([0, 1, 2, 3, 4]); ax.set_yticklabels(["0", "1", "2", "3", "4"])
ax.grid(True, color=CIZGI, lw=0.6, alpha=0.8); ax.set_axisbelow(True)
for s in ("top", "right"): ax.spines[s].set_visible(False)
ax.set_xlabel("Derinlik (m)"); ax.set_ylabel("Sıvı basıncı (kPa)")
kaydet(fig, __file__)
