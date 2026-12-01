import sys; sys.path.insert(0, "tools")
from cizim import *

# Bir taneciğin gösterimi: kütle numarası, atom numarası, iyon yükü (örnek: 27/13 Al 3+)
fig, ax = sekil(6.2, 3.6)
ax.set_xlim(0, 10); ax.set_ylim(0, 6); ax.axis("off")
ax.text(5.0, 3.0, "Al", fontsize=60, ha="center", va="center", color=YAZI)
ax.text(3.85, 4.1, "27", fontsize=26, ha="right", va="center", color=MAVI, fontweight="bold")
ax.text(3.85, 1.85, "13", fontsize=26, ha="right", va="center", color=YESIL, fontweight="bold")
ax.text(6.15, 4.1, "3+", fontsize=26, ha="left", va="center", color=KIRMIZI, fontweight="bold")
ax.annotate("Kütle numarası (A)\nA = p + n", xy=(3.0, 4.4), xytext=(0.0, 5.5), fontsize=12, color=MAVI, va="center",
            arrowprops=dict(arrowstyle="-", color=MAVI, lw=1.2))
ax.annotate("Atom numarası (Z)\nZ = p", xy=(3.0, 1.5), xytext=(0.0, 0.4), fontsize=12, color=YESIL, va="center",
            arrowprops=dict(arrowstyle="-", color=YESIL, lw=1.2))
ax.annotate("İyon yükü\ne = Z − yük", xy=(7.0, 4.4), xytext=(7.3, 5.5), fontsize=12, color=KIRMIZI, va="center",
            arrowprops=dict(arrowstyle="-", color=KIRMIZI, lw=1.2))
ax.text(10, 1.6, "p = 13\nn = 27 − 13 = 14\ne = 13 − 3 = 10", fontsize=12, ha="right", va="center", color=YAZI,
        bbox=dict(boxstyle="round,pad=0.4", facecolor=SARI_ACIK, edgecolor=SARI))
kaydet(fig, __file__)
