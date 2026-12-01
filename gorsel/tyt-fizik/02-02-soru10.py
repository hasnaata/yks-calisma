import sys; sys.path.insert(0, "tools")
from cizim import *

# K(10,30), L(20,40), M(30,90), N(40,80)
fig, ax = sekil(4.8, 4.0)
for s in ("top", "right"): ax.spines[s].set_visible(False)
ax.set_xlim(0, 50); ax.set_ylim(0, 105)
ax.set_xticks(range(0, 51, 10)); ax.set_yticks(range(0, 101, 10))
ax.tick_params(axis="y", labelsize=11)
ax.grid(True, color=CIZGI, linewidth=0.6, alpha=0.7); ax.set_axisbelow(True)
ax.set_xlabel("Hacim (cm³)"); ax.set_ylabel("Kütle (g)")
for (x, y, ad) in ((10, 30, "K"), (20, 40, "L"), (30, 90, "M"), (40, 80, "N")):
    ax.plot(x, y, "o", color=MAVI, markersize=8, zorder=5)
    ax.text(x + 1.2, y + 3, ad, color=MAVI, fontsize=14, fontweight="bold")
kaydet(fig, __file__)
