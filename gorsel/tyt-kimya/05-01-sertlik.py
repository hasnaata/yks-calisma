import sys; sys.path.insert(0, "tools")
from cizim import *

# Yumuşak su ve sert su: çözünmüş iyonlar ve sabun köpüğü
rng = np.random.default_rng(5)
fig, axs = plt.subplots(1, 2, figsize=(6.2, 3.9))

def kap(ax, iyonlar, kopuk, baslik, alt):
    ax.add_patch(patches.Rectangle((0.5, 0.4), 3.0, 2.6, facecolor=MAVI_ACIK, edgecolor="none", zorder=1))
    ax.plot([0.4, 0.4, 3.6, 3.6], [3.9, 0.3, 0.3, 3.9], color=SOLUK, lw=2, zorder=4)
    # köpük
    for _ in range(kopuk):
        x, y = rng.uniform(0.7, 3.3), rng.uniform(3.05, 3.5)
        ax.add_patch(patches.Circle((x, y), rng.uniform(0.09, 0.16), facecolor="white", edgecolor=SOLUK, lw=0.8, zorder=3))
    # iyonlar
    # iyonlar: karışık ızgara konumları (üst üste binmez)
    konum = [(0.95 + 0.72 * i + (0.3 if j % 2 else 0), 0.75 + 0.62 * j) for j in range(4) for i in range(3)]
    sec = rng.permutation(len(konum))[:len(iyonlar)]
    for (ad, renk), k in zip(iyonlar, sec):
        x, y = konum[k]
        ax.text(x, y, ad, ha="center", va="center", fontsize=11.5, color=renk, fontweight="bold", zorder=5)
    ax.text(2.0, 4.25, baslik, ha="center", fontsize=13, fontweight="bold")
    ax.text(2.0, 0.05, alt, ha="center", va="top", fontsize=10.5, color=SOLUK)
    ax.set_xlim(0, 4); ax.set_ylim(-0.75, 4.6); ax.set_aspect("equal"); ax.axis("off")

CA, MG, NA = ("Ca²⁺", KIRMIZI), ("Mg²⁺", SARI), ("Na⁺", MAVI)
kap(axs[0], [CA, NA, NA], 26, "Yumuşak su", "Ca²⁺, Mg²⁺ az → bol köpük")
kap(axs[1], [CA, CA, CA, CA, MG, MG, MG, NA, CA, MG], 4, "Sert su", "Ca²⁺, Mg²⁺ çok → az köpük")
fig.tight_layout(w_pad=1.0)
kaydet(fig, __file__)
