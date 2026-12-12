import sys; sys.path.insert(0, "tools")
from cizim import *

# Soru 8: lamba L(0, 8) direğin tepesinde, çubuğun ucu T(4, 6). Işın T'den geçip yere S'de değer (S gösterilmez, yalnızca yön).
fig, ax = sekil(5.8, 3.6)
eksenler(ax, x=(-1.0, 18.0), y=(-0.8, 9.6), izgara=True)
ax.set_aspect("equal")
ax.set_xticks([4]); ax.set_xticklabels(["4"])
ax.set_yticks([6, 8]); ax.set_yticklabels(["6", "8"])
kutu = dict(facecolor="white", edgecolor="none", pad=1.2, alpha=0.9)
ax.plot([0, 0], [0, 8], color=SOLUK, lw=5)
ax.plot([4, 4], [0, 6], color=YESIL, lw=4)
ax.plot([0, 9], [8, 3.5], "--", color=SARI, lw=1.6)
ax.annotate("", xy=(9.6, 3.2), xytext=(9.0, 3.5), arrowprops=dict(arrowstyle="->", color=SARI, lw=1.6))
nokta(ax, 0, 8, renk=SARI); nokta(ax, 4, 6, renk=YESIL)
ax.text(0.5, 8.3, "L(0, 8) lamba", color=SARI, fontsize=12, ha="left", bbox=kutu)
ax.text(4.3, 6.3, "T(4, 6)", color=YESIL, fontsize=12, ha="left", bbox=kutu)
ax.text(4.4, 2.0, "çubuk", color=YESIL, fontsize=12, ha="left", bbox=kutu)
kaydet(fig, __file__)
