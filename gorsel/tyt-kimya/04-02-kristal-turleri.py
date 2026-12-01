import sys; sys.path.insert(0, "tools")
from cizim import *

# Dört kristal türü, tanecik düzeyinde
fig, axs = plt.subplots(1, 4, figsize=(6.5, 2.75))

def daire(ax, x, y, r, renk, kenar, metin="", fs=10, z=3):
    ax.add_patch(patches.Circle((x, y), r, facecolor=renk, edgecolor=kenar, lw=1.1, zorder=z))
    if metin: ax.text(x, y, metin, ha="center", va="center", fontsize=fs, color=kenar, zorder=z + 1, fontweight="bold")

xs, ys = [0.5, 1.25, 2.0, 2.75], [0.5, 1.25, 2.0, 2.75]
# 1) İyonik: + ve − sırayla
ax = axs[0]
for i, x in enumerate(xs):
    for j, y in enumerate(ys):
        if (i + j) % 2 == 0: daire(ax, x, y, 0.22, MAVI_ACIK, MAVI, "+")
        else: daire(ax, x, y, 0.3, KIRMIZI_ACIK, KIRMIZI, "−")
# 2) Kovalent: atomlar birbirine bağlarla (ağ)
ax = axs[1]
for i, x in enumerate(xs):
    for j, y in enumerate(ys):
        if i < 3: ax.plot([x, x + 0.75], [y, y], color=SOLUK, lw=2, zorder=2)
        if j < 3: ax.plot([x, x], [y, y + 0.75], color=SOLUK, lw=2, zorder=2)
        daire(ax, x, y, 0.2, "#e6e6e6", YAZI)
# 3) Moleküler: düzenli dizilmiş iki atomlu moleküller, aralarında boşluk
ax = axs[2]
for i, x in enumerate([0.65, 1.6, 2.55]):
    for j, y in enumerate([0.55, 1.35, 2.15, 2.95]):
        daire(ax, x - 0.17, y, 0.19, YESIL_ACIK, YESIL)
        daire(ax, x + 0.17, y, 0.19, YESIL_ACIK, YESIL)
# 4) Metalik: + iyonlar ve aralarında serbest elektronlar
ax = axs[3]
for i, x in enumerate(xs):
    for j, y in enumerate(ys):
        daire(ax, x, y, 0.25, SARI_ACIK, SARI, "+")
for i in range(3):
    for j in range(3):
        if (i + j) % 2 == 0 or (i, j) == (1, 0):
            ax.text((xs[i] + xs[i + 1]) / 2, (ys[j] + ys[j + 1]) / 2, "e⁻", ha="center", va="center", fontsize=9, color=MAVI, zorder=5)

basliklar = ["İyonik", "Kovalent", "Moleküler", "Metalik"]
for ax, b in zip(axs, basliklar):
    ax.set_xlim(0, 3.25); ax.set_ylim(0, 3.75); ax.set_aspect("equal"); ax.axis("off")
    ax.text(1.62, 3.45, b, ha="center", fontsize=12, fontweight="bold")
fig.tight_layout(w_pad=0.2)
kaydet(fig, __file__)
