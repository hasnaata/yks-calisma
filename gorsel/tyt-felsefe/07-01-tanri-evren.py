import sys; sys.path.insert(0, "tools")
from cizim import *

fig, axs = plt.subplots(2, 2, figsize=(6, 6.2))

def daire(ax, x, y, r, renk, dolgu, yazi, ys=0, fs=13):
    ax.add_patch(patches.Circle((x, y), r, facecolor=dolgu, edgecolor=renk, lw=2))
    if yazi:
        ax.text(x, y + ys, yazi, ha="center", va="center", fontsize=fs, color=renk, fontweight="bold")

def ok(ax, a, b, renk, kesik=False):
    ax.annotate("", xy=b, xytext=a, arrowprops=dict(arrowstyle="-|>", color=renk, lw=2,
                linestyle="--" if kesik else "-", mutation_scale=16))

for ax in axs.flat:
    ax.set_xlim(0, 10); ax.set_ylim(0, 10.4); ax.set_aspect("equal"); ax.axis("off")

# Teizm
ax = axs[0, 0]
ax.text(5, 10.2, "Teizm", ha="center", va="top", fontsize=15, fontweight="bold", color=MAVI)
daire(ax, 5, 7.3, 1.4, MAVI, MAVI_ACIK, "Tanrı")
daire(ax, 5, 2.3, 1.8, YESIL, YESIL_ACIK, "Evren")
ok(ax, (4.3, 5.8), (4.3, 4.2), MAVI)
ok(ax, (5.7, 5.8), (5.7, 4.2), MAVI)
ax.text(3.9, 5.0, "yaratır", ha="right", va="center", fontsize=11, color=SOLUK)
ax.text(6.1, 5.0, "yönetir", ha="left", va="center", fontsize=11, color=SOLUK)

# Deizm
ax = axs[0, 1]
ax.text(5, 10.2, "Deizm", ha="center", va="top", fontsize=15, fontweight="bold", color=SARI)
daire(ax, 5, 7.3, 1.4, SARI, SARI_ACIK, "Tanrı")
daire(ax, 5, 2.3, 1.8, YESIL, YESIL_ACIK, "Evren")
ok(ax, (4.3, 5.8), (4.3, 4.2), SARI)
ax.plot([5.7, 5.7], [5.8, 4.3], color=KIRMIZI, lw=2, ls="--")
ax.plot([5.35, 6.05], [4.7, 5.4], color=KIRMIZI, lw=2.4)
ax.plot([5.35, 6.05], [5.4, 4.7], color=KIRMIZI, lw=2.4)
ax.text(3.9, 5.0, "yaratır", ha="right", va="center", fontsize=11, color=SOLUK)
ax.text(6.3, 5.0, "karışmaz", ha="left", va="center", fontsize=11, color=KIRMIZI)

# Panteizm
ax = axs[1, 0]
ax.text(5, 10.2, "Panteizm", ha="center", va="top", fontsize=15, fontweight="bold", color=YESIL)
daire(ax, 5, 4.6, 3.2, YESIL, YESIL_ACIK, "Tanrı\n=\nEvren")
ax.text(5, 0.4, "bir ve özdeş", ha="center", va="center", fontsize=11, color=SOLUK)

# Panenteizm
ax = axs[1, 1]
ax.text(5, 10.2, "Panenteizm", ha="center", va="top", fontsize=15, fontweight="bold", color=MAVI)
daire(ax, 5, 4.6, 3.6, MAVI, MAVI_ACIK, "Tanrı", ys=2.45)
daire(ax, 5, 3.9, 1.9, YESIL, YESIL_ACIK, "Evren")
ax.text(5, 0.4, "hem içinde hem ötesinde", ha="center", va="center", fontsize=11, color=SOLUK)

fig.subplots_adjust(wspace=0.08, hspace=0.12)
kaydet(fig, __file__)
