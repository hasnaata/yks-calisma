import sys; sys.path.insert(0, "tools")
from cizim import *

# Duvara bağlı yatay yay, masa kenarındaki makaradan geçen iple asılı kovaya bağlı; yay üzerinde bir atma.
fig, ax = sekil(6.0, 3.4)
ax.set_aspect("equal"); ax.axis("off")
# duvar
ax.add_patch(patches.Rectangle((-0.6, -3.2), 0.6, 6.2, facecolor="#e6e1d6", edgecolor=SOLUK, hatch="///", lw=0.8))
# masa
ax.add_patch(patches.Rectangle((0, -3.2), 11, 2.2, facecolor="#efe9dc", edgecolor=SOLUK, lw=1))
# yay: sarmal görünüm, üzerinde bir tepe atma
x = np.linspace(0, 8, 1200)
zarf = np.where((x > 2.5) & (x < 4.5), 1.0 * np.sin(np.pi * (x - 2.5) / 2), 0)
y = 0.18 * np.sin(2 * np.pi * x / 0.18) + zarf
ax.plot(x, y, color=MAVI, lw=1.2)
# ip ve makara
ax.plot([8, 10.6], [0, 0], color=YAZI, lw=1.4)
ax.add_patch(patches.Circle((10.6, -0.5), 0.5, facecolor="white", edgecolor=YAZI, lw=1.6, zorder=4))
ax.plot([10.6, 11.1], [-0.5, -0.5], color=YAZI, lw=1.2, zorder=5)
ax.plot([11.1, 11.1], [-0.5, -2.6], color=YAZI, lw=1.4)
# kova
ax.add_patch(patches.Polygon([(10.4, -2.6), (11.8, -2.6), (11.6, -4.0), (10.6, -4.0)], closed=True,
                             facecolor=MAVI_ACIK, edgecolor=YAZI, lw=1.4))
ax.add_patch(patches.Polygon([(10.46, -3.0), (11.74, -3.0), (11.6, -4.0), (10.6, -4.0)], closed=True,
                             facecolor="#9cc0ec", edgecolor="none"))
ax.text(12.1, -3.3, "kova", va="center", fontsize=12)
ax.text(5.5, 0.55, "yay", ha="center", va="bottom", fontsize=12)
ax.annotate("", xy=(4.6, 1.6), xytext=(2.6, 1.6), arrowprops=dict(arrowstyle="-|>", color=YAZI, lw=1.6))
ax.text(3.6, 1.8, "atma", ha="center", va="bottom", fontsize=12)
ax.set_xlim(-0.8, 13.4); ax.set_ylim(-4.3, 2.6)
kaydet(fig, __file__)
