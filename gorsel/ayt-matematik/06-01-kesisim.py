import sys; sys.path.insert(0, "tools")
from cizim import *

# x² + x − 6 > 0  ->  x < −3 ya da x > 2
# x² − 5x − 14 ≤ 0  ->  −2 ≤ x ≤ 7
# Kesişim: (2, 7]
fig, ax = sekil(6.0, 3.4)
ax.set_xlim(-6.2, 10.4); ax.set_ylim(-0.6, 3.3); ax.axis("off")
satirlar = [(2.6, "1. eşitsizlik", MAVI), (1.5, "2. eşitsizlik", YESIL), (0.4, "Kesişim", KIRMIZI)]
for y, ad, renk in satirlar:
    ax.annotate("", xy=(9.6, y), xytext=(-5.6, y), arrowprops=dict(arrowstyle="<->", color=SOLUK, lw=1.2))
    for t in (-3, -2, 2, 7):
        ax.plot([t, t], [y - 0.07, y + 0.07], color=SOLUK, lw=1.1)
        ax.text(t, y - 0.16, str(t).replace("-", "−"), ha="center", va="top", fontsize=11, color=YAZI)
    ax.text(-6.1, y + 0.32, ad, ha="left", va="center", fontsize=11, color=renk, fontweight="bold")
def parca(y, a, b, renk, acik_a=None, acik_b=None):
    ax.plot([a, b], [y, y], color=renk, lw=5, solid_capstyle="butt", zorder=3)
    if acik_a is not None: ax.plot(a, y, "o", ms=9, color=renk, mfc="white" if acik_a else renk, zorder=4)
    if acik_b is not None: ax.plot(b, y, "o", ms=9, color=renk, mfc="white" if acik_b else renk, zorder=4)
parca(2.6, -5.5, -3, MAVI, acik_b=True); parca(2.6, 2, 9.5, MAVI, acik_a=True)
parca(1.5, -2, 7, YESIL, acik_a=False, acik_b=False)
parca(0.4, 2, 7, KIRMIZI, acik_a=True, acik_b=False)
for t in (2, 7): ax.plot([t, t], [0.4, 2.6], ":", color=SOLUK, lw=1)
kaydet(fig, __file__)
