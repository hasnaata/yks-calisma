import sys; sys.path.insert(0, "tools")
from cizim import *

# Kapalı kapta N2 + 3H2 -> 2NH3: N2 2->1, H2 3->0, NH3 0->2
fig, ax = sekil(5.4, 3.7)
t = [0, 4, 6]
ax.plot(t, [3, 0, 0], color=MAVI)
ax.plot(t, [2, 1, 1], color=YESIL, ls="--")
ax.plot(t, [0, 2, 2], color=KIRMIZI, ls=":", lw=2.6)
ax.text(6.15, 0, "H₂", va="center", color=MAVI, fontsize=12, fontweight="bold")
ax.text(6.15, 1.0, "N₂", va="center", color=YESIL, fontsize=12, fontweight="bold")
ax.text(6.15, 2.0, "NH₃", va="center", color=KIRMIZI, fontsize=12, fontweight="bold")
ax.set_xlim(0, 6); ax.set_ylim(0, 3.5)
ax.set_xticks([0, 4]); ax.set_xticklabels(["0", "t"])
ax.set_yticks([0, 1, 2, 3])
ax.grid(True, axis="y", color=CIZGI, lw=0.6)
ax.set_xlabel("Zaman"); ax.set_ylabel("Mol sayısı")
for s in ("top", "right"): ax.spines[s].set_visible(False)
kaydet(fig, __file__)
