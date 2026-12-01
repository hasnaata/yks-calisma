import sys; sys.path.insert(0, "tools")
from cizim import *

fig, ax = sekil(6, 3.4)
ax.axis("off"); ax.set_aspect("equal")

def yuk(x, y, isaret, ad):
    renk, acik = (KIRMIZI, KIRMIZI_ACIK) if isaret == "+" else (MAVI, MAVI_ACIK)
    ax.add_patch(patches.Circle((x, y), 0.34, facecolor=acik, edgecolor=renk, lw=2, zorder=3))
    ax.text(x, y, ad, ha="center", va="center", color=renk, fontsize=13, fontweight="bold", zorder=4)

def ok(x0, x1, y, renk=YESIL):
    ax.annotate("", xy=(x1, y), xytext=(x0, y), arrowprops=dict(arrowstyle="-|>", color=renk, lw=2.4, mutation_scale=15), zorder=2)

L = 1.6  # E'nin ok boyu
for y, isaret, ad in ((2.2, "+", "+q"), (0.0, "−", "−q")):
    yuk(0, y, isaret, ad)
    for x, boy, et in ((2.0, L, "E"), (4.0, L / 4, "E/4")):
        ax.plot(x, y, "o", color=YAZI, markersize=5, zorder=5)
        if isaret == "+":
            ok(x, x + boy, y); ax.text(x + boy / 2, y + 0.22, et, ha="center", fontsize=12.5, color=YESIL, fontweight="bold")
        else:
            ok(x, x - boy, y); ax.text(x - boy / 2, y + 0.2, et, ha="center", fontsize=12.5, color=YESIL, fontweight="bold")
    ax.plot([0, 2.0], [y - 0.5, y - 0.5], color=CIZGI, lw=1); ax.text(1.0, y - 0.55, "d", ha="center", va="top", color=SOLUK, fontsize=12)
    ax.plot([0, 4.0], [y - 0.95, y - 0.95], color=CIZGI, lw=1); ax.text(2.0, y - 1.0, "2d", ha="center", va="top", color=SOLUK, fontsize=12)
ax.text(6.2, 2.2, "Yükten dışarı", va="center", fontsize=12.5)
ax.text(6.2, 0.0, "Yüke doğru", va="center", fontsize=12.5)
ax.set_xlim(-0.5, 8.3); ax.set_ylim(-1.4, 2.7)
kaydet(fig, __file__)
