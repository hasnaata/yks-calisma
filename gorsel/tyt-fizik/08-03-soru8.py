import sys; sys.path.insert(0, "tools")
from cizim import *

# Açık hava basıncı–yükseklik grafiği; K, L, M noktaları.
fig, ax = sekil(5.6, 3.8)
h = np.linspace(0, 4500, 200)
ax.plot(h, 76 * np.exp(-h / 8400), color=MAVI)
ax.set_xlim(0, 4700); ax.set_ylim(0, 85)
for s in ("top", "right"): ax.spines[s].set_visible(False)
ax.set_xlabel("Yükseklik (m)"); ax.set_ylabel("Açık hava basıncı (cm-Hg)")
ax.set_xticks([0, 1000, 2000, 3000, 4000]); ax.set_xticklabels(["0", "1000", "2000", "3000", "4000"])
ax.grid(True, color=CIZGI, linewidth=0.6, alpha=0.7); ax.set_axisbelow(True)
for x, ad in ((0, "K"), (1500, "L"), (3500, "M")):
    y = 76 * np.exp(-x / 8400)
    ax.plot(x, y, "o", color=KIRMIZI, markersize=8, zorder=5, clip_on=False)
    ax.text(x + 90, y + 3, ad, color=KIRMIZI, fontsize=14, fontweight="bold")
kaydet(fig, __file__)
