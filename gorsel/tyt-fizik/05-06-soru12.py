import sys; sys.path.insert(0, "tools")
from cizim import *

# ΔL–ΔT: X 2a, Y a, Z 3a (ΔT0'da)
fig, ax = sekil(4.8, 3.6)
for s in ("top", "right"): ax.spines[s].set_visible(False)
for ad, y, renk in [("X", 2, KIRMIZI), ("Y", 1, MAVI), ("Z", 3, YESIL)]:
    ax.plot([0, 1], [0, y], color=renk)
    ax.text(1.04, y, ad, color=renk, fontsize=14, va="center", fontweight="bold")
ax.set_xlim(0, 1.15); ax.set_ylim(0, 3.4)
ax.set_xticks([0, 1]); ax.set_xticklabels(["0", "$\\Delta T_0$"])
ax.set_yticks([0, 1, 2, 3]); ax.set_yticklabels(["0", "a", "2a", "3a"])
ax.grid(True, color=CIZGI, linewidth=0.6, alpha=0.7); ax.set_axisbelow(True)
ax.set_xlabel("Sıcaklık değişimi ΔT"); ax.set_ylabel("Boydaki uzama ΔL")
kaydet(fig, __file__)
