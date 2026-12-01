import sys; sys.path.insert(0, "tools")
from cizim import *

fig, axs = plt.subplots(1, 2, figsize=(6, 3.2))
for ax, isaret, baslik in ((axs[0], "+", "Pozitif yük"), (axs[1], "−", "Negatif yük")):
    ax.axis("off"); ax.set_aspect("equal"); ax.set_xlim(-2.2, 2.2); ax.set_ylim(-2.2, 2.4)
    renk, acik = (KIRMIZI, KIRMIZI_ACIK) if isaret == "+" else (MAVI, MAVI_ACIK)
    for a in np.radians(np.arange(0, 360, 45) + 22.5):
        c, s = np.cos(a), np.sin(a)
        ax.plot([0.4 * c, 2.0 * c], [0.4 * s, 2.0 * s], color=YAZI, lw=1.4)
        if isaret == "+": bas, uc = 1.05, 1.35
        else: bas, uc = 1.35, 1.05
        ax.annotate("", xy=(uc * c, uc * s), xytext=(bas * c, bas * s), arrowprops=dict(arrowstyle="-|>", color=YAZI, lw=1.4, mutation_scale=14))
    ax.add_patch(patches.Circle((0, 0), 0.38, facecolor=acik, edgecolor=renk, lw=2, zorder=3))
    ax.text(0, 0, isaret, ha="center", va="center", color=renk, fontsize=20, fontweight="bold", zorder=4)
    ax.text(0, 2.25, baslik, ha="center", fontsize=13)
fig.tight_layout()
kaydet(fig, __file__)
