import sys; sys.path.insert(0, "tools")
from cizim import *

# Soru 8: lazer demeti K, L, M kaplarından geçer. K: yol görünmez. L: yol görünür. M: yol görünür, dipte tortu (bekletildikten sonra)
fig, ax = sekil(6.4, 3.0)
ax.axis("off"); ax.set_aspect("equal"); ax.set_xlim(-0.2, 17.2); ax.set_ylim(-1.6, 4.6)
ax.add_patch(patches.FancyBboxPatch((0, 1.75), 1.6, 0.5, boxstyle="round,pad=0.05", fc=SOLUK, ec=YAZI, lw=1.2))
ax.text(0.8, 2.75, "lazer", ha="center", fontsize=11, color=SOLUK)
y = 2.0
ax.plot([1.65, 16.9], [y, y], color=KIRMIZI, lw=1.0, ls=(0, (3, 3)))
rng = np.random.default_rng(3)
for x0, ad, demet, tortu in ((2.6, "K", False, False), (7.4, "L", True, False), (12.2, "M", True, True)):
    ax.add_patch(patches.Rectangle((x0, 0), 3.6, 3.4, fc="#f4f1ea", ec="none"))
    ax.plot([x0, x0, x0 + 3.6, x0 + 3.6], [4.0, 0, 0, 4.0], color=SOLUK, lw=2)
    if demet:
        ax.add_patch(patches.Rectangle((x0, y - 0.13), 3.6, 0.26, fc="#f28b82", ec=KIRMIZI, lw=0.8))
    if tortu:
        for _ in range(45):
            ax.add_patch(patches.Circle((x0 + 0.2 + rng.random() * 3.2, 0.1 + rng.random() * 0.4), 0.11, fc=SARI, ec="none"))
    ax.text(x0 + 1.8, -0.5, ad, ha="center", va="top", fontsize=14, fontweight="bold")
kaydet(fig, __file__)
