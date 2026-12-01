import sys; sys.path.insert(0, "tools")
from cizim import *

# X2 + 3Y2 -> 2XY3: X2 4 -> 2, Y2 6 -> 0, XY3 0 -> 4 (mol-zaman)
fig, ax = sekil(5.8, 3.9)
t = [0, 1, 2.2]
ax.plot(t, [4, 2, 2], color=MAVI); ax.plot(t, [6, 0, 0], color=KIRMIZI); ax.plot(t, [0, 4, 4], color=YESIL, ls="--")
ax.set_xlim(0, 2.3); ax.set_ylim(0, 6.6)
ax.set_xticks([0, 1]); ax.set_xticklabels(["0", "t"]); ax.set_yticks(range(0, 7))
for s in ("top", "right"): ax.spines[s].set_visible(False)
ax.grid(True, axis="y", color=CIZGI, lw=0.6)
ax.set_xlabel("Zaman"); ax.set_ylabel("Mol sayısı")
ax.text(1.4, 4.2, "XY$_3$", color=YESIL, fontsize=13, fontweight="bold")
ax.text(1.4, 2.2, "X$_2$", color=MAVI, fontsize=13, fontweight="bold")
ax.text(1.4, 0.2, "Y$_2$", color=KIRMIZI, fontsize=13, fontweight="bold")
kaydet(fig, __file__)
