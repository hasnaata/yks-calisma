import sys; sys.path.insert(0, "tools")
from cizim import *

# Alıştırma soru 8: X (9 p, 10 n, 2+8 e) ve Y (11 p, 12 n, 2+8 e) tanecikleri; yük yazılmaz
fig, axs = plt.subplots(1, 2, figsize=(6.2, 3.3))
def tanecik(ax, ad, p, n):
    ax.set_xlim(-1.6, 1.6); ax.set_ylim(-1.55, 1.95); ax.set_aspect("equal"); ax.axis("off")
    for r, k in ((0.62, 2), (1.15, 8)):
        ax.add_patch(patches.Circle((0, 0), r, facecolor="none", edgecolor=SOLUK, lw=1.0, ls="--"))
        for i in range(k):
            a = np.pi / 2 + 2 * np.pi * i / k
            ax.add_patch(patches.Circle((r * np.cos(a), r * np.sin(a)), 0.08, facecolor=MAVI, edgecolor=MAVI, zorder=5))
    ax.add_patch(patches.Circle((0, 0), 0.4, facecolor=KIRMIZI_ACIK, edgecolor=KIRMIZI, lw=1.2, zorder=4))
    ax.text(0, 0, f"{p} p\n{n} n", ha="center", va="center", fontsize=10, color=KIRMIZI, fontweight="bold", zorder=6, linespacing=1.1)
    ax.text(0, 1.5, ad, ha="center", fontsize=15, fontweight="bold")
tanecik(axs[0], "X", 9, 10); tanecik(axs[1], "Y", 11, 12)
fig.tight_layout(w_pad=2)
kaydet(fig, __file__)
