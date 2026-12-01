import sys; sys.path.insert(0, "tools")
from cizim import *

# Soru 8: eşit hacimde üç su örneğindeki çözünmüş katyonlar (anyonlar gösterilmemiştir)
rng = np.random.default_rng(8)
fig, axs = plt.subplots(1, 3, figsize=(6.3, 3.0))

def kap(ax, iyonlar, baslik):
    ax.add_patch(patches.Rectangle((0.5, 0.4), 3.0, 2.6, facecolor=MAVI_ACIK, edgecolor="none", zorder=1))
    ax.plot([0.4, 0.4, 3.6, 3.6], [3.4, 0.3, 0.3, 3.4], color=SOLUK, lw=2, zorder=4)
    # iyonlar: karışık ızgara konumları (üst üste binmez)
    konum = [(1.25 + 1.5 * i + (0.25 if j % 2 else 0), 0.75 + 0.62 * j) for j in range(4) for i in range(2)]
    sec = rng.permutation(len(konum))[:len(iyonlar)]
    for (ad, renk), k in zip(iyonlar, sec):
        x, y = konum[k]
        ax.text(x, y, ad, ha="center", va="center", fontsize=11.5, color=renk, fontweight="bold", zorder=5)
    ax.text(2.0, 3.65, baslik, ha="center", fontsize=13, fontweight="bold")
    ax.set_xlim(0, 4); ax.set_ylim(0, 4.1); ax.set_aspect("equal"); ax.axis("off")

CA, MG, NA, K = ("Ca²⁺", KIRMIZI), ("Mg²⁺", SARI), ("Na⁺", MAVI), ("K⁺", YESIL)
kap(axs[0], [NA, NA, NA, K, K, NA], "I")
kap(axs[1], [CA, CA, MG, CA, MG, CA, MG, NA], "II")
kap(axs[2], [CA, MG, NA, NA, K, NA], "III")
fig.tight_layout(w_pad=0.6)
kaydet(fig, __file__)
