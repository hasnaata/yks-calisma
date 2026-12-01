import sys; sys.path.insert(0, "tools")
from cizim import *

# Eğik bölümler sürtünmesiz, yatay KL bölümü sürtünmeli. Cisim 4,5 m yükseklikten bırakılıyor.
fig, ax = sekil(6, 3.0)
ax.set_aspect("equal"); ax.axis("off")
xs = np.linspace(0, 2.5, 100); ys = 4.5 * (1 - xs / 2.5) ** 2
ax.plot(xs, ys, color=YAZI, lw=2.2)
xr = np.linspace(6.5, 9, 100); yr = 4.5 * ((xr - 6.5) / 2.5) ** 2
ax.plot(xr, yr, color=YAZI, lw=2.2)
ax.plot([2.5, 6.5], [0, 0], color=KIRMIZI, lw=3)
ax.plot([-1.0, 2.5], [0, 0], color=SOLUK, lw=1.4); ax.plot([6.5, 9.6], [0, 0], color=SOLUK, lw=1.4)
for xx in np.arange(2.6, 6.5, 0.25): ax.plot([xx, xx - 0.15], [-0.05, -0.25], color=KIRMIZI, lw=1)
ax.text(2.5, -0.8, "K", ha="center", fontsize=13); ax.text(6.5, -0.8, "L", ha="center", fontsize=13)
ax.text(4.5, 0.25, "sürtünmeli", ha="center", fontsize=10, color=KIRMIZI)
ax.add_patch(patches.Rectangle((-0.2, 4.5), 0.4, 0.35, facecolor=SARI_ACIK, edgecolor=SARI, lw=1.4, zorder=5))
ax.text(0.35, 4.95, "$v_0 = 0$", fontsize=10)
ax.annotate("", xy=(-0.6, 4.5), xytext=(-0.6, 0), arrowprops=dict(arrowstyle="<->", color=MAVI, lw=1.3))
ax.text(-0.7, 2.25, "4,5 m", ha="right", va="center", color=MAVI, fontsize=11)
ax.set_xlim(-1.8, 9.7); ax.set_ylim(-1.15, 5.4)
kaydet(fig, __file__)
