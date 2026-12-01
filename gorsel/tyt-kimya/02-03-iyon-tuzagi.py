import sys; sys.path.insert(0, "tools")
from cizim import *

# İyon tuzağı: Mg2+ iyonunun dizilişi Ne'ye benzer; yer nötr atomdan bulunur.
fig, axs = plt.subplots(1, 2, figsize=(6.0, 3.4))
R = (0.55, 0.95, 1.35)
cizimler = [("Mg atomu", (2, 8, 2), "2 8 2", "3. periyot, 2A", YESIL, "doğru yer"),
            ("Mg$^{2+}$ iyonu", (2, 8), "2 8", "2. periyot, 8A değil!", KIRMIZI, "yanlış okuma")]

for ax, (ad, dizilis, yazi, sonuc, renk, etiket) in zip(axs, cizimler):
    ax.set_xlim(-2.1, 2.1); ax.set_ylim(-3.15, 2.25); ax.set_aspect("equal"); ax.axis("off")
    for i, n in enumerate(dizilis):
        r = R[i]
        ax.add_patch(patches.Circle((0, 0), r, facecolor="none", edgecolor=SOLUK, lw=1.0))
        for k in range(n):
            a = np.pi / 2 + 2 * np.pi * k / n + (0.3 if i % 2 else 0)
            ax.plot(r * np.cos(a), r * np.sin(a), "o", markersize=4.5, color=MAVI, zorder=5)
    ax.add_patch(patches.Circle((0, 0), 0.32, facecolor=KIRMIZI, edgecolor=KIRMIZI, zorder=4))
    ax.text(0, 0, "12+", ha="center", va="center", fontsize=8, color="white", fontweight="bold", zorder=6)
    ax.text(0, 1.6, ad, ha="center", va="bottom", fontsize=12.5, fontweight="bold")
    ax.text(0, -1.6, yazi, ha="center", va="top", fontsize=12)
    ax.text(0, -2.2, sonuc, ha="center", va="top", fontsize=11, color=renk, fontweight="bold")
    ax.text(0, -2.7, etiket, ha="center", va="top", fontsize=9.5, color=SOLUK)

# İyonun 2 elektron kaybettiğini gösteren ok
fig.text(0.5, 0.62, "2 e⁻ verir", ha="center", va="center", fontsize=10, color=SOLUK)
fig.patches.append(patches.FancyArrowPatch((0.43, 0.56), (0.57, 0.56), transform=fig.transFigure,
                                           arrowstyle="-|>", mutation_scale=14, color=SOLUK, lw=1.4))
kaydet(fig, __file__)
