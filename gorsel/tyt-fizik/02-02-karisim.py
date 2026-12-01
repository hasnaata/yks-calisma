import sys; sys.path.insert(0, "tools")
from cizim import *

# Karışımın özkütlesinin sayı doğrusu üzerindeki yeri: d2 = 0,8 < d1 = 1,2 (g/cm³), ölçekli.
def x(d): return (d - 0.8) / 0.4 * 10
fig, ax = sekil(6, 2.8)
ax.axis("off"); ax.set_xlim(-1.0, 11.0); ax.set_ylim(-2.1, 1.5)
ax.plot([0, 10], [0, 0], color=SOLUK, lw=2)
ax.add_patch(patches.Rectangle((0, 0.15), 5, 0.35, facecolor=YESIL_ACIK, edgecolor=YESIL))
ax.add_patch(patches.Rectangle((5, 0.15), 5, 0.35, facecolor=MAVI_ACIK, edgecolor=MAVI))
ax.text(2.5, 0.75, "$V_2 > V_1$ ise burada", ha="center", fontsize=12, color=YESIL)
ax.text(7.5, 0.75, "$V_1 > V_2$ ise burada", ha="center", fontsize=12, color=MAVI)
for d, ust in ((0.8, "$d_2$"), (1.0, ""), (1.2, "$d_1$")):
    ax.plot(x(d), 0, "o", color=YAZI, markersize=7, zorder=5)
    ax.text(x(d), -0.3, f"{d:.1f}".replace(".", ","), ha="center", va="top", fontsize=12)
ax.text(x(0.8), -0.85, "$d_2$", ha="center", va="top", fontsize=14)
ax.text(x(1.2), -0.85, "$d_1$", ha="center", va="top", fontsize=14)
ax.text(x(1.0), -0.85, "eşit hacim\n(ortalama)", ha="center", va="top", fontsize=11, color=YAZI)
ax.plot(x(0.96), 0, "o", color=KIRMIZI, markersize=7, zorder=6)
ax.annotate("eşit kütle: 0,96", xy=(x(0.96), -0.05), xytext=(1.6, -1.55), ha="center", va="center", fontsize=11,
            color=KIRMIZI, arrowprops=dict(arrowstyle="-", color=KIRMIZI, lw=1))
kaydet(fig, __file__)
