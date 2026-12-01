import sys; sys.path.insert(0, "tools")
from cizim import *

# Soru 9: aynı katman dizilişine (2 8 8) sahip üç tanecik; çekirdek yükleri verilmez
fig, axs = plt.subplots(1, 3, figsize=(6.4, 2.9))
R = (0.55, 0.95, 1.35)
for ax, ad in zip(axs, ("X$^{2-}$ iyonu", "Y$^{+}$ iyonu", "Z atomu")):
    ax.set_xlim(-1.8, 1.8); ax.set_ylim(-2.3, 2.15); ax.set_aspect("equal"); ax.axis("off")
    for i, n in enumerate((2, 8, 8)):
        r = R[i]
        ax.add_patch(patches.Circle((0, 0), r, facecolor="none", edgecolor=SOLUK, lw=1.0))
        for k in range(n):
            a = np.pi / 2 + 2 * np.pi * k / n + (0.3 if i % 2 else 0)
            ax.plot(r * np.cos(a), r * np.sin(a), "o", markersize=4.2, color=MAVI, zorder=5)
    ax.add_patch(patches.Circle((0, 0), 0.3, facecolor=SOLUK, edgecolor=SOLUK, zorder=4))
    ax.text(0, 0, "?", ha="center", va="center", fontsize=10, color="white", fontweight="bold", zorder=6)
    ax.text(0, 1.55, ad, ha="center", va="bottom", fontsize=12, fontweight="bold")
    ax.text(0, -1.55, "2 8 8", ha="center", va="top", fontsize=11.5)
fig.tight_layout(w_pad=0.2)
kaydet(fig, __file__)
