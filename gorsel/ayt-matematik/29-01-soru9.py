import sys; sys.path.insert(0, "tools")
from cizim import *

# Silindir biçimli direk: taban çevresi 16 dm, yükseklik 6 dm. A alt tabanda, B üst tabanda; [AB] çapa göre tam karşı noktalar.
R, E, H = 1.2, 0.38, 2.9
fig, ax = sekil(3.6, 4.2); ax.set_aspect("equal"); ax.axis("off")
ax.add_patch(patches.Ellipse((0, H), 2 * R, 2 * E, facecolor=MAVI_ACIK, edgecolor=YAZI, lw=1.6))
ax.add_patch(patches.Arc((0, 0), 2 * R, 2 * E, theta1=180, theta2=360, color=YAZI, lw=1.6))
ax.add_patch(patches.Arc((0, 0), 2 * R, 2 * E, theta1=0, theta2=180, color=SOLUK, lw=1.1, ls="--"))
ax.plot([-R, -R], [0, H], color=YAZI, lw=1.6); ax.plot([R, R], [0, H], color=YAZI, lw=1.6)
nokta(ax, 0, -E, "A", dx=-0.08, dy=-0.45); nokta(ax, 0, H + E, "B", dx=-0.1, dy=0.15)
ax.annotate("", xy=(R + 0.35, H), xytext=(R + 0.35, 0), arrowprops=dict(arrowstyle="<->", color=YAZI, lw=1.2))
ax.text(R + 0.5, H / 2, "6 dm", ha="left", va="center", fontsize=12)
ax.set_xlim(-R - 0.3, R + 1.6); ax.set_ylim(-1.0, H + 0.9)
kaydet(fig, __file__)
