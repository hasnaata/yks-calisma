import sys; sys.path.insert(0, "tools")
from cizim import *

# Taban alanları eşit üç kap, aynı sıvı, aynı yükseklik h.
fig, ax = sekil(6.0, 3.2); ax.set_aspect("equal"); ax.axis("off")
b, h, H = 1.6, 2.0, 2.6
def kap(x0, egim, ad):
    sol = lambda y: x0 - egim * y; sag = lambda y: x0 + b + egim * y
    ax.add_patch(patches.Polygon([(sol(0), 0), (sag(0), 0), (sag(h), h), (sol(h), h)], facecolor=MAVI_ACIK, edgecolor="none"))
    ax.plot([sol(H), sol(0), sag(0), sag(H)], [H, 0, 0, H], color=YAZI, lw=2.2)
    ax.plot([sol(h), sag(h)], [h, h], color=MAVI, lw=1.6)
    ax.text(x0 + b / 2, -0.35, ad, ha="center", va="top", fontsize=14, fontweight="bold")
    ax.text(x0 + b / 2, 0.25, "S", ha="center", fontsize=12)
kap(0.0, 0.0, "K"); kap(3.4, 0.45, "L"); kap(6.8, -0.22, "M")
ax.annotate("", xy=(-0.45, 0), xytext=(-0.45, h), arrowprops=dict(arrowstyle="<->", color=SOLUK, lw=1.2))
ax.text(-0.6, h / 2, "h", ha="right", va="center", fontsize=13)
ax.add_patch(patches.Rectangle((-1.2, -0.12), 10.8, 0.12, facecolor="#e6e1d6", edgecolor="none"))
ax.set_xlim(-1.3, 9.6); ax.set_ylim(-1.0, 2.8)
kaydet(fig, __file__)
