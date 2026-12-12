import sys; sys.path.insert(0, "tools")
from cizim import *

# Önden görünüş: r = 10, düzlem merkezden d = 6 uzakta, kesit yarıçapı r' = 8 (ölçekli).
R, D = 10.0, 6.0; RK = np.sqrt(R**2 - D**2); E = 1.0
fig, ax = sekil(5.6, 5.0); ax.set_aspect("equal"); ax.axis("off")
ax.add_patch(patches.Circle((0, 0), R, facecolor=MAVI_ACIK, edgecolor=MAVI, lw=2.2))
# kesit çemberi (elips olarak), içi sarı
ek = E * RK / R
ax.add_patch(patches.Ellipse((0, D), 2 * RK, 2 * ek, facecolor=SARI_ACIK, edgecolor=SARI, lw=2))
# kesen düzlem (paralelkenar)
w = 13.5
ax.add_patch(patches.Polygon([(-w, D - 2.0), (w - 3, D - 2.0), (w, D + 3.2), (-w + 3, D + 3.2)], closed=True,
             facecolor="none", edgecolor=SOLUK, lw=1.2, ls="--"))
# dik üçgen O-H-P
ax.plot([0, 0], [0, D], color=YAZI, lw=2)
ax.plot([0, RK], [D, D], color=SARI, lw=2.2)
ax.plot([0, RK], [0, D], color=KIRMIZI, lw=2.2)
ax.plot([0, 0.8, 0.8], [D - 0.8, D - 0.8, D], color=YAZI, lw=1.2)
nokta(ax, 0, 0); nokta(ax, 0, D); nokta(ax, RK, D)
ax.text(-0.5, -0.4, "O", ha="right", va="top", fontsize=14)
ax.text(-0.3, D + 0.95, "H", ha="center", va="bottom", fontsize=14)
ax.text(RK + 0.4, D + 0.3, "P", ha="left", va="bottom", fontsize=14)
ax.text(-0.5, D / 2, "d", ha="right", va="center", fontsize=15)
ax.text(RK * 0.5, D + 0.95, "r'", ha="center", va="bottom", fontsize=15, color=SARI)
ax.text(RK / 2 + 0.6, D / 2 - 0.6, "r", ha="left", va="top", fontsize=15, color=KIRMIZI)
ax.set_xlim(-w - 0.5, w + 0.5); ax.set_ylim(-R - 0.5, R + 0.5)
kaydet(fig, __file__)
