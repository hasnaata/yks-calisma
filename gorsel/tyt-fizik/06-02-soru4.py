import sys; sys.path.insert(0, "tools")
from cizim import *

fig, ax = sekil(5.0, 2.8)
ax.axis("off"); ax.set_aspect("equal")
bx, by, r, ux = 0.0, 0.0, 1.0, 3.2
d = ux - bx; a = np.arccos(r / d)
t = np.linspace(a, 2 * np.pi - a, 160)
xs = np.concatenate([bx + r * np.cos(t), [ux]]); ys = np.concatenate([by + r * np.sin(t), [by]])
ax.add_patch(patches.Polygon(np.c_[xs, ys], closed=True, facecolor=MAVI_ACIK, edgecolor=MAVI, lw=2))
ax.add_patch(patches.Rectangle((-0.12, -2.0), 0.24, 1.0, facecolor=CIZGI, edgecolor=SOLUK, lw=1))
ax.text(0.32, -1.7, "yalıtkan ayak", fontsize=11, color=SOLUK, va="center")
nokta(ax, ux, by, "K", dx=0.12, dy=0.12)
nokta(ax, -r, 0, "L", dx=-0.42, dy=0.1)
lx, ly = r * np.cos(np.radians(110)), r * np.sin(np.radians(110))
nokta(ax, lx, ly, "M", dx=-0.2, dy=0.14)
nokta(ax, 0.6, 0.0, "N", dx=0.12, dy=0.12)
ax.set_xlim(-1.7, 3.9); ax.set_ylim(-2.1, 1.5)
kaydet(fig, __file__)
