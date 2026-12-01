import sys; sys.path.insert(0, "tools")
from cizim import *

# Katman elektron dizilişi: katman sayısı = periyot, son katmandaki elektron = A grubu numarası
fig, axs = plt.subplots(1, 3, figsize=(6.4, 3.3))
R = (0.55, 0.95, 1.35, 1.75)
atomlar = [("$_{11}$Na", (2, 8, 1), "3. periyot", "1A"),
           ("$_{16}$S", (2, 8, 6), "3. periyot", "6A"),
           ("$_{20}$Ca", (2, 8, 8, 2), "4. periyot", "2A")]

for ax, (ad, dizilis, periyot, grup) in zip(axs, atomlar):
    ax.set_xlim(-2.0, 2.0); ax.set_ylim(-3.3, 2.35); ax.set_aspect("equal"); ax.axis("off")
    son = len(dizilis) - 1
    for i, n in enumerate(dizilis):
        r = R[i]
        ax.add_patch(patches.Circle((0, 0), r, facecolor="none", edgecolor=YESIL if i == son else SOLUK,
                                    lw=1.6 if i == son else 0.9))
        for k in range(n):
            a = np.pi / 2 + 2 * np.pi * k / n + (0.3 if i % 2 else 0)
            ax.plot(r * np.cos(a), r * np.sin(a), "o", markersize=4.2,
                    color=YESIL if i == son else MAVI, zorder=5)
    ax.add_patch(patches.Circle((0, 0), 0.3, facecolor=KIRMIZI, edgecolor=KIRMIZI, zorder=4))
    ax.text(0, 0, "+", ha="center", va="center", fontsize=10, color="white", fontweight="bold", zorder=6)
    ax.text(0, 1.95, ad, ha="center", va="bottom", fontsize=13, fontweight="bold")
    ax.text(0, -2.0, " ".join(str(n) for n in dizilis), ha="center", va="top", fontsize=11.5)
    ax.text(0, -2.55, f"{len(dizilis)} katman → {periyot}", ha="center", va="top", fontsize=9.5, color=SOLUK)
    ax.text(0, -3.0, f"son katman {dizilis[-1]} e → {grup}", ha="center", va="top", fontsize=9.5, color=YESIL)

fig.tight_layout(w_pad=0.2)
kaydet(fig, __file__)
