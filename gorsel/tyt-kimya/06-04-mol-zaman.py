import sys; sys.path.insert(0, "tools")
from cizim import *

# Aynı tepkime: 2H2 + O2 -> 2H2O, 4 mol H2 ve 3 mol O2 ile; mol-zaman grafiği
fig, ax = sekil(5.8, 3.8)
t = [0, 1, 2.2]
ax.plot(t, [4, 0, 0], color=MAVI); ax.plot(t, [3, 1, 1], color=KIRMIZI); ax.plot(t, [0, 4, 4], color=YESIL, ls="--")
ax.set_xlim(0, 2.3); ax.set_ylim(0, 4.6)
ax.set_xticks([0, 1]); ax.set_xticklabels(["0", "t"])
ax.set_yticks([0, 1, 2, 3, 4])
for s in ("top", "right"): ax.spines[s].set_visible(False)
ax.grid(True, axis="y", color=CIZGI, lw=0.6)
ax.set_xlabel("Zaman"); ax.set_ylabel("Mol sayısı")
ax.text(1.3, 4.15, "H$_2$O", color=YESIL, fontsize=12.5, fontweight="bold")
ax.text(1.3, 1.15, "O$_2$ (1 mol artar)", color=KIRMIZI, fontsize=12.5, fontweight="bold")
ax.text(1.3, 0.15, "H$_2$ (tükenir)", color=MAVI, fontsize=12.5, fontweight="bold")
kaydet(fig, __file__)
