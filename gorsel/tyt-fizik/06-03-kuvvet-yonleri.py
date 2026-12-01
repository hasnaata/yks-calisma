import sys; sys.path.insert(0, "tools")
from cizim import *

fig, ax = sekil(6, 4.2)
ax.axis("off"); ax.set_aspect("equal")

def yuk(x, y, isaret):
    renk, acik = (KIRMIZI, KIRMIZI_ACIK) if isaret == "+" else (MAVI, MAVI_ACIK)
    ax.add_patch(patches.Circle((x, y), 0.32, facecolor=acik, edgecolor=renk, lw=2, zorder=3))
    ax.text(x, y, "+" if isaret == "+" else "−", ha="center", va="center", color=renk, fontsize=18, fontweight="bold", zorder=4)

def ok(x0, x1, y):
    ax.annotate("", xy=(x1, y), xytext=(x0, y), arrowprops=dict(arrowstyle="-|>", color=YESIL, lw=2.4, mutation_scale=16), zorder=2)

satirlar = [("+", "+", "Aynı işaret: iter", 3.0), ("−", "−", "Aynı işaret: iter", 1.5), ("+", "−", "Zıt işaret: çeker", 0.0)]
xa, xb = 1.6, 4.4
for s1, s2, yazi, y in satirlar:
    yuk(xa, y, s1); yuk(xb, y, s2)
    ax.plot([xa, xb], [y - 0.45, y - 0.45], color=CIZGI, lw=1)
    ax.text((xa + xb) / 2, y - 0.5, "d", ha="center", va="top", fontsize=12, color=SOLUK)
    if "iter" in yazi:
        ok(xa - 0.34, xa - 1.3, y); ok(xb + 0.34, xb + 1.3, y)
        ax.text(xa - 0.85, y + 0.22, "F", ha="center", fontsize=13, color=YESIL, fontweight="bold")
        ax.text(xb + 0.85, y + 0.22, "F", ha="center", fontsize=13, color=YESIL, fontweight="bold")
    else:
        ok(xa + 0.34, xa + 1.2, y); ok(xb - 0.34, xb - 1.2, y)
        ax.text(xa + 0.8, y + 0.22, "F", ha="center", fontsize=13, color=YESIL, fontweight="bold")
        ax.text(xb - 0.8, y + 0.22, "F", ha="center", fontsize=13, color=YESIL, fontweight="bold")
    ax.text(6.0, y, yazi, ha="left", va="center", fontsize=12.5)
ax.set_xlim(0.1, 8.6); ax.set_ylim(-0.9, 3.6)
kaydet(fig, __file__)
