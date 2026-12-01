import sys; sys.path.insert(0, "tools")
from cizim import *

# Üç kimyasal tür: atom (He), molekül (H2O), iyonlar (Na+, Cl-). Şematik, ölçekli değil.
fig, axs = plt.subplots(1, 3, figsize=(6.4, 2.9))
for ax in axs:
    ax.set_xlim(-1.6, 1.6); ax.set_ylim(-1.9, 1.5); ax.set_aspect("equal"); ax.axis("off")

def kure(ax, x, y, r, dolgu, kenar, yazi="", fs=12):
    ax.add_patch(patches.Circle((x, y), r, facecolor=dolgu, edgecolor=kenar, lw=1.5, zorder=4))
    if yazi: ax.text(x, y, yazi, ha="center", va="center", fontsize=fs, color=kenar, fontweight="bold", zorder=5)

# Atom: He çekirdeği + 2 elektron
a = axs[0]
a.add_patch(patches.Circle((0, 0), 1.0, facecolor="none", edgecolor=SOLUK, lw=1, ls="--"))
kure(a, 0, 0, 0.32, KIRMIZI_ACIK, KIRMIZI, "2+", 10)
for t in (0, np.pi):
    kure(a, np.cos(t), np.sin(t), 0.11, MAVI, MAVI)
a.text(0, -1.45, "Atom: He", ha="center", fontsize=13, fontweight="bold")

# Molekül: H2O (açı 104,5°)
m = axs[1]
O = np.array([0, 0.25]); bag = 0.95
for s in (+1, -1):
    t = np.radians(-90 + s * 52.25)
    H = O + bag * np.array([np.cos(t), np.sin(t)])
    m.plot([O[0], H[0]], [O[1], H[1]], color=YAZI, lw=3, zorder=3)
    kure(m, H[0], H[1], 0.28, MAVI_ACIK, MAVI, "H")
kure(m, O[0], O[1], 0.45, KIRMIZI_ACIK, KIRMIZI, "O", 14)
m.text(0, -1.45, "Molekül: H₂O", ha="center", fontsize=13, fontweight="bold")

# İyonlar: Na+ küçük, Cl- büyük
i = axs[2]
kure(i, -0.75, 0, 0.42, SARI_ACIK, SARI, "Na⁺", 12)
kure(i, 0.62, 0, 0.75, YESIL_ACIK, YESIL, "Cl⁻", 14)
i.text(0, -1.45, "İyon: Na⁺, Cl⁻", ha="center", fontsize=13, fontweight="bold")
fig.tight_layout(w_pad=0.5)
kaydet(fig, __file__)
