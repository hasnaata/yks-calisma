import sys; sys.path.insert(0, "tools")
from cizim import *

# Deneme 6, Soru 40: tepe aşağıda koni biçimli kap, ağzına kadar su dolu; derinlik 15, ağız yarıçapı 8 (çevre 16π).
H, R, e = 15.0, 8.0, 0.28  # elips basıklığı
fig, ax = sekil(4.4, 4.8)
ax.set_aspect("equal"); ax.axis("off")
T = np.array([0.0, 0.0])
# su (kap dolu)
ax.add_patch(patches.Polygon([T, (R, H), (-R, H)], closed=True, facecolor=MAVI_ACIK, edgecolor="none"))
ax.add_patch(patches.Ellipse((0, H), 2 * R, 2 * R * e, facecolor="#d3e2f8", edgecolor=MAVI, lw=1.4))
# kap
ax.plot([-R, 0, R], [H, 0, H], color=YAZI)
ax.add_patch(patches.Ellipse((0, H), 2 * R, 2 * R * e, fill=False, edgecolor=YAZI, lw=1.8))
# yükseklik
ax.plot([0, 0], [0, H], color=SOLUK, lw=1.2, ls="--")
ax.annotate("", xy=(-R - 1.2, H), xytext=(-R - 1.2, 0), arrowprops=dict(arrowstyle="<->", color=SOLUK, lw=1.2))
ax.text(-R - 1.7, H / 2, "15", ha="right", va="center")
# delik ve damla
nokta(ax, *T); ax.text(0.6, -0.3, "T", ha="left", va="top")
ax.plot([0, 0], [-0.9, -1.6], color=MAVI, lw=2)
ax.text(1.0, H * 0.6, "su", color=MAVI, ha="left", va="center", fontsize=12)
ax.set_xlim(-R - 3.6, R + 1.5); ax.set_ylim(-2.2, H + 2.6)
kaydet(fig, __file__)
