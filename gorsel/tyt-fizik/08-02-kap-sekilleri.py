import sys; sys.path.insert(0, "tools")
from cizim import *

# Aynı taban alanı, aynı sıvı, aynı yükseklik h; üç farklı kap biçimi.
fig, ax = sekil(6.4, 3.6); ax.set_aspect("equal"); ax.axis("off")
b, h, H = 1.6, 2.0, 2.6   # taban genişliği, sıvı yüksekliği, kap yüksekliği
def kap(x0, egim, baslik, alt):
    # egim: üstte her yana açılma (birim yükseklik başına)
    sol = lambda y: x0 - egim * y; sag = lambda y: x0 + b + egim * y
    ax.add_patch(patches.Polygon([(sol(0), 0), (sag(0), 0), (sag(h), h), (sol(h), h)], facecolor=MAVI_ACIK, edgecolor="none"))
    ax.plot([sol(H), sol(0), sag(0), sag(H)], [H, 0, 0, H], color=YAZI, lw=2.2)
    ax.plot([sol(h), sag(h)], [h, h], color=MAVI, lw=1.6)
    ax.annotate("", xy=(x0 + b / 2, 0.05), xytext=(x0 + b / 2, h), arrowprops=dict(arrowstyle="-|>", color=KIRMIZI, lw=2))
    ax.text(x0 + b / 2 + 0.1, 0.45, "P", color=KIRMIZI, fontsize=13, fontweight="bold")
    ax.text(x0 + b / 2, H + 0.35, baslik, ha="center", fontsize=11.5)
    ax.text(x0 + b / 2, -0.35, alt, ha="center", va="top", fontsize=12.5, color=SARI, fontweight="bold")
kap(0.0, 0.0, "Düz", "F = G")
kap(3.4, 0.45, "Yukarı genişleyen", "F < G")
kap(6.8, -0.22, "Yukarı daralan", "F > G")
ax.annotate("", xy=(-0.45, 0), xytext=(-0.45, h), arrowprops=dict(arrowstyle="<->", color=SOLUK, lw=1.2))
ax.text(-0.6, h / 2, "h", ha="right", va="center", fontsize=13)
ax.add_patch(patches.Rectangle((-1.2, -0.12), 10.8, 0.12, facecolor="#e6e1d6", edgecolor="none"))
ax.set_xlim(-1.3, 9.6); ax.set_ylim(-1.0, 3.3)
kaydet(fig, __file__)
