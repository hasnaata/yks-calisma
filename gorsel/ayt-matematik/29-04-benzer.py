import sys; sys.path.insert(0, "tools")
from cizim import *

# Tepesi aşağıda koni biçimli kap: yarıçap r, yükseklik h. Su yüksekliğin yarısına kadar: su konisi r/2, h/2.
R, H, E = 2.2, 4.4, 0.45
fig, ax = sekil(5.2, 4.8); ax.set_aspect("equal"); ax.axis("off")
# su
r2, h2, e2 = R / 2, H / 2, E / 2
ax.fill([-r2, 0, r2], [h2, 0, h2], color=MAVI_ACIK, zorder=1)
ax.add_patch(patches.Ellipse((0, h2), 2 * r2, 2 * e2, facecolor="#c9dbf5", edgecolor=MAVI, lw=1.4, zorder=2))
# kap
ax.add_patch(patches.Ellipse((0, H), 2 * R, 2 * E, facecolor="none", edgecolor=YAZI, lw=1.7, zorder=3))
ax.plot([-R, 0, R], [H, 0, H], color=YAZI, lw=1.7, zorder=3)
ax.plot([0, 0], [0, H], color=SOLUK, lw=1.0, ls="--", zorder=2)
ax.plot([0, R], [H, H], color=KIRMIZI, lw=1.8, zorder=4); ax.text(R / 2 + 0.3, H + E + 0.02, "$r$", color=KIRMIZI, ha="center", va="bottom", fontsize=14)
ax.plot([0, r2], [h2, h2], color=KIRMIZI, lw=1.8, zorder=4); ax.text(0.42, h2 - 0.12, "$r/2$", color=KIRMIZI, ha="center", va="top", fontsize=12.5, zorder=5)
ax.annotate("", xy=(R + 0.45, H), xytext=(R + 0.45, 0), arrowprops=dict(arrowstyle="<->", color=YAZI, lw=1.2))
ax.text(R + 0.6, H * 0.75, "$h$", ha="left", va="center", fontsize=14)
ax.annotate("", xy=(-R - 0.3, h2), xytext=(-R - 0.3, 0), arrowprops=dict(arrowstyle="<->", color=MAVI, lw=1.2))
ax.plot([-R - 0.45, -r2], [h2, h2], color=MAVI, lw=0.9, ls=":")
ax.plot([-R - 0.45, 0], [0, 0], color=MAVI, lw=0.9, ls=":")
ax.text(-R - 0.45, h2 / 2, "$h/2$", ha="right", va="center", fontsize=13, color=MAVI)
ax.text(r2 + 0.2, h2 * 0.45, "su", ha="left", va="center", fontsize=12.5, color=MAVI)
ax.set_xlim(-R - 1.6, R + 1.2); ax.set_ylim(-0.3, H + 1.0)
kaydet(fig, __file__)
