import sys; sys.path.insert(0, "tools")
from cizim import *

# Na -> Na+ (çap küçülür), Cl -> Cl- (çap büyür). Katman şeması, ölçekli değil; yalnızca büyüklük yönü doğru.
fig, axs = plt.subplots(2, 2, figsize=(6.2, 6.2))

def tanecik(ax, ad, p, katman, rdis, alt):
    ax.set_xlim(-2.2, 2.2); ax.set_ylim(-2.75, 2.45); ax.set_aspect("equal"); ax.axis("off")
    rs = [0.55, 1.0, 1.45][:len(katman)]
    rs[-1] = rdis
    for r, k in zip(rs, katman):
        ax.add_patch(patches.Circle((0, 0), r, facecolor="none", edgecolor=SOLUK, lw=1.0, ls="--"))
        for i in range(k):
            a = np.pi / 2 + 2 * np.pi * i / k
            ax.add_patch(patches.Circle((r * np.cos(a), r * np.sin(a)), 0.09, facecolor=MAVI, edgecolor=MAVI, zorder=5))
    ax.add_patch(patches.Circle((0, 0), 0.32, facecolor=KIRMIZI_ACIK, edgecolor=KIRMIZI, lw=1.2, zorder=4))
    ax.text(0, 0, f"{p}+", ha="center", va="center", fontsize=10, color=KIRMIZI, fontweight="bold", zorder=6)
    ax.text(0, 2.05, ad, ha="center", fontsize=14, fontweight="bold")
    ax.text(0, -2.05, alt, ha="center", va="top", fontsize=11, color=SOLUK)

tanecik(axs[0, 0], "Na atomu", 11, [2, 8, 1], 1.75, "11 p, 11 e⁻")
tanecik(axs[0, 1], "Na⁺ iyonu", 11, [2, 8], 1.0, "11 p, 10 e⁻ → çap küçülür")
tanecik(axs[1, 0], "Cl atomu", 17, [2, 8, 7], 1.45, "17 p, 17 e⁻")
tanecik(axs[1, 1], "Cl⁻ iyonu", 17, [2, 8, 8], 1.75, "17 p, 18 e⁻ → çap büyür")
for satir, yazi, renk in ((0, "1 e⁻ verir", KIRMIZI), (1, "1 e⁻ alır", YESIL)):
    y = 0.73 if satir == 0 else 0.255
    fig.text(0.5, y + 0.03, yazi, ha="center", fontsize=11, color=renk, fontweight="bold")
    fig.patches.append(patches.FancyArrowPatch((0.44, y), (0.56, y), transform=fig.transFigure, arrowstyle="-|>",
                                               mutation_scale=16, color=renk, lw=2))
fig.tight_layout(h_pad=0.2, w_pad=2.5)
kaydet(fig, __file__)
