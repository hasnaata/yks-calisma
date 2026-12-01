import sys; sys.path.insert(0, "tools")
from cizim import *

# Soru 7: ayırma hunisinde iki katman, üstte K, altta L.
fig, ax = sekil(3.2, 4.0)
ax.axis("off"); ax.set_aspect("equal"); ax.set_xlim(-2.6, 2.6); ax.set_ylim(-0.2, 6.2)
K = dict(color=SOLUK, lw=2, zorder=3, solid_capstyle="round")
fx, cy = 0.0, 4.3
t = np.linspace(0, 2 * np.pi, 300)
xs = fx + 1.3 * np.sin(t); ys = cy + np.cos(t) * np.where(np.cos(t) < 0, 2.0, 1.3)
ax.add_patch(patches.Polygon(np.c_[xs, ys], closed=True, fc="white", ec="none", zorder=1))
sinir = cy - 0.5
alt = ys < sinir
ax.add_patch(patches.Polygon(np.c_[xs[alt], ys[alt]][np.argsort(np.arctan2(ys[alt] - cy, xs[alt] - fx))], closed=True, fc=MAVI_ACIK, ec="none", zorder=2))
xx = np.linspace(-1.29, 1.29, 80)
ytop = np.minimum(cy + 0.75, cy + 1.3 * np.sqrt(np.clip(1 - (xx / 1.3) ** 2, 0, 1)))
ylow = np.maximum(sinir, cy - 2.0 * np.sqrt(np.clip(1 - (xx / 1.3) ** 2, 0, 1)))
ax.fill_between(fx + xx, ylow, ytop, where=ytop > ylow, color=YESIL_ACIK, zorder=2)
ax.plot([fx - 1.18, fx + 1.18], [sinir, sinir], color=SOLUK, lw=1.4, zorder=2.6)
ax.add_patch(patches.Polygon(np.c_[xs, ys], closed=True, fc="none", ec=SOLUK, lw=2, zorder=3))
ax.add_patch(patches.Rectangle((fx - 0.2, cy + 1.25), 0.4, 0.45, fc=SOLUK, ec="none", zorder=4))
ax.plot([fx, fx], [cy - 2.0, 0.6], **K)
ax.add_patch(patches.Rectangle((fx - 0.45, 1.35), 0.9, 0.22, fc=SOLUK, ec="none", zorder=4))
ax.plot([fx - 1.0, fx - 1.0, fx + 1.0, fx + 1.0], [0.9, 0, 0, 0.9], **K)
ax.text(fx, cy + 0.15, "K", ha="center", va="center", fontsize=15, fontweight="bold", color=YESIL, zorder=5)
ax.text(fx, cy - 1.15, "L", ha="center", va="center", fontsize=15, fontweight="bold", color=MAVI, zorder=5)
ax.text(fx + 0.6, 1.45, "musluk", ha="left", va="center", fontsize=10.5, color=SOLUK)
kaydet(fig, __file__)
