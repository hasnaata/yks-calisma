import sys; sys.path.insert(0, "tools")
from cizim import *

# log_(1/2)(2x − 4) ≥ −2: tanım şartı x > 2, eşitsizlikten x ≤ 4, kesişim 2 < x ≤ 4.
fig, ax = sekil(5.8, 2.6)
ax.set_xlim(-0.6, 6.6); ax.set_ylim(-0.9, 3.2); ax.axis("off")
satirlar = [(2.4, "tanım şartı: x > 2", MAVI, 2, 6.4, False, None), (1.4, "eşitsizlik: x ≤ 4", YESIL, -0.4, 4, None, True),
            (0.4, "çözüm: 2 < x ≤ 4", KIRMIZI, 2, 4, False, True)]
for y, ad, renk, a, b, sol, sag in satirlar:
    ax.annotate("", xy=(6.5, y), xytext=(-0.5, y), arrowprops=dict(arrowstyle="<->", color=CIZGI, lw=1.2))
    ax.plot([a, b], [y, y], color=renk, lw=4, solid_capstyle="butt", zorder=3)
    if sol is not None: ax.plot(a, y, "o", color=renk, markerfacecolor="white", markersize=9, zorder=5)
    if sag is not None: ax.plot(b, y, "o", color=renk, markerfacecolor=renk, markersize=9, zorder=5)
    ax.text(-0.5, y + 0.3, ad, color=renk, fontsize=12)
for t in range(0, 7):
    ax.plot([t, t], [-0.05, 0.05], color=SOLUK, lw=1); ax.text(t, -0.35, str(t), ha="center", va="top", color=YAZI)
ax.plot([2, 2], [-0.1, 2.5], ":", color=SOLUK, lw=1); ax.plot([4, 4], [-0.1, 1.5], ":", color=SOLUK, lw=1)
kaydet(fig, __file__)
