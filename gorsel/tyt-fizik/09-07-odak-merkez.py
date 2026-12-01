import sys; sys.path.insert(0, "tools")
from cizim import *

# Yer kabuğunun kesiti: odak noktası, merkez üssü, odak derinliği, fay ve yayılan dalgalar.
fig, ax = sekil(6, 4.4)
ax.set_aspect("equal"); ax.axis("off")
ax.add_patch(patches.Rectangle((-5, -4.6), 10, 4.6, color=SARI_ACIK, zorder=0))
ax.add_patch(patches.Rectangle((-5, 0), 10, 1.4, color=MAVI_ACIK, zorder=0))
ax.plot([-5, 5], [0, 0], color=YAZI, lw=2, zorder=3)
ax.text(-4.85, 0.12, "Yeryüzü", fontsize=12, va="bottom")
O = (0, -3.0)
# fay: eğik kırık
ax.plot([-0.92, 1.75], [-4.6, 0], color=KIRMIZI, lw=2.4, zorder=2)
ax.text(1.85, -0.55, "Fay", color=KIRMIZI, fontsize=12, ha="left")
# dalga cepheleri
for r in (0.8, 1.6, 2.4):
    ax.add_patch(patches.Circle(O, r, fill=False, ec=MAVI, lw=1.5, ls="-", alpha=0.85, zorder=2))
ax.plot(*O, "*", color=KIRMIZI, markersize=18, zorder=5)
ax.plot(0, 0, "o", color=KIRMIZI, markersize=9, zorder=5)
# odak derinliği
ax.annotate("", xy=(0, -0.12), xytext=(0, -2.85), arrowprops=dict(arrowstyle="<->", color=YAZI, lw=1.4, ls="--"), zorder=4)
ax.text(-0.15, -1.55, "Odak\nderinliği", ha="right", va="center", fontsize=11,
        bbox=dict(boxstyle="round,pad=0.15", fc=SARI_ACIK, ec="none"), zorder=6)
ax.annotate("Merkez üssü", xy=(0, 0.1), xytext=(-2.6, 0.75), fontsize=12, va="center",
            arrowprops=dict(arrowstyle="-|>", color=YAZI, lw=1.2), zorder=6)
ax.annotate("Odak noktası", xy=(0.2, -3.05), xytext=(2.2, -3.9), fontsize=12, va="center",
            arrowprops=dict(arrowstyle="-|>", color=YAZI, lw=1.2), zorder=6,
            bbox=dict(boxstyle="round,pad=0.15", fc=SARI_ACIK, ec="none"))
# uzak bir nokta
K = (4.0, 0)
ax.plot([O[0], K[0]], [O[1], K[1]], color=SOLUK, lw=1.3, ls=":", zorder=3)
ax.plot(*K, "s", color=YESIL, markersize=9, zorder=5)
ax.text(4.0, 0.25, "K", color=YESIL, fontsize=13, ha="center", fontweight="bold")
ax.set_xlim(-5, 5); ax.set_ylim(-4.6, 1.4)
kaydet(fig, __file__)
