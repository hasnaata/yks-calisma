import sys; sys.path.insert(0, "tools")
from cizim import *

# Üç kap: I demir katısı (Fe atomları düzenli), II helyum gazı (He atomları dağınık), III sodyum klorür katısı (Na+ ve Cl- düzenli).
fig, axs = plt.subplots(1, 3, figsize=(6.4, 2.9))
for ax, ad in zip(axs, ("I", "II", "III")):
    ax.set_xlim(0, 4); ax.set_ylim(-1.1, 4.4); ax.set_aspect("equal"); ax.axis("off")
    ax.add_patch(patches.Rectangle((0.1, 0.1), 3.8, 3.8, facecolor="none", edgecolor=SOLUK, lw=1.4))
    ax.text(2, -0.6, ad, ha="center", va="center", fontsize=15, fontweight="bold")
def tane(ax, x, y, r, yazi, dolgu, kenar, fs=9):
    ax.add_patch(patches.Circle((x, y), r, facecolor=dolgu, edgecolor=kenar, lw=1.2))
    ax.text(x, y, yazi, ha="center", va="center", fontsize=fs, color=kenar, fontweight="bold")
for i in range(4):
    for j in range(4):
        tane(axs[0], 0.55 + 0.97 * i, 0.55 + 0.97 * j, 0.42, "Fe", MAVI_ACIK, MAVI)
for x, y in [(0.8, 3.0), (2.6, 3.3), (1.7, 1.9), (3.2, 1.6), (0.9, 0.8), (2.6, 0.6)]:
    tane(axs[1], x, y, 0.36, "He", SARI_ACIK, SARI)
for i in range(4):
    for j in range(4):
        na = (i + j) % 2 == 0
        tane(axs[2], 0.55 + 0.97 * i, 0.55 + 0.97 * j, 0.3 if na else 0.45, "Na⁺" if na else "Cl⁻",
             SARI_ACIK if na else YESIL_ACIK, SARI if na else YESIL, 8 if na else 9)
fig.tight_layout(w_pad=0.6)
kaydet(fig, __file__)
