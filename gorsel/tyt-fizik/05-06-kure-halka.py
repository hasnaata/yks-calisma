import sys; sys.path.insert(0, "tools")
from cizim import *

# Küre–halka deneyi (üstten görünüş). Küredeki genleşme görünür olsun diye abartılmıştır.
fig, ax = sekil(6.2, 2.6)
ax.axis("off"); ax.set_aspect("equal")
ic = 1.0  # halkanın iç yarıçapı
durum = [(0, 0.88, MAVI, MAVI_ACIK, "Oda sıcaklığı", "küre geçer"),
         (3.4, 1.1, KIRMIZI, KIRMIZI_ACIK, "Isıtılınca", "küre geçemez"),
         (6.8, 0.88, MAVI, MAVI_ACIK, "Soğuyunca", "yine geçer")]
for x, r, renk, acik, ust, alt in durum:
    ax.add_patch(patches.Circle((x, 0), ic + 0.22, color=SOLUK, zorder=1))
    ax.add_patch(patches.Circle((x, 0), ic, color="white", zorder=2))
    ax.add_patch(patches.Circle((x, 0), r, facecolor=acik, edgecolor=renk, lw=2.2, zorder=3, alpha=0.95))
    ax.text(x, 1.55, ust, ha="center", fontsize=12, color=YAZI)
    ax.text(x, -1.65, alt, ha="center", fontsize=12, color=renk)
ax.annotate("", xy=(2.0, 0), xytext=(1.45, 0), arrowprops=dict(arrowstyle="->", color=SOLUK, lw=1.5))
ax.annotate("", xy=(5.4, 0), xytext=(4.85, 0), arrowprops=dict(arrowstyle="->", color=SOLUK, lw=1.5))
ax.text(0, -2.2, "gri: halka", ha="center", fontsize=10, color=SOLUK)
ax.set_xlim(-1.5, 8.3); ax.set_ylim(-2.4, 1.9)
kaydet(fig, __file__)
