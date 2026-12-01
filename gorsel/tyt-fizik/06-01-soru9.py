import sys; sys.path.insert(0, "tools")
from cizim import *

def sarkac(ax, xa, aci, ad):
    a = np.radians(aci); L = 2.2
    x, y = xa + L * np.sin(a), 3.0 - L * np.cos(a)
    ax.plot([xa, x], [3.0, y], color=SOLUK, lw=1.4)
    ax.add_patch(patches.Circle((x, y), 0.22, facecolor=SARI_ACIK, edgecolor=SARI, lw=2))
    ax.text(x, y - 0.5, ad, ha="center", fontsize=13, fontweight="bold")

fig, ax = sekil(5.6, 2.8)
ax.axis("off"); ax.set_aspect("equal")
for x0, x1 in [(0, 2.6), (4.0, 6.6)]:
    ax.plot([x0, x1], [3.0, 3.0], color=YAZI, lw=3)
sarkac(ax, 0.3, 10, "X"); sarkac(ax, 2.3, -10, "Y")
sarkac(ax, 4.6, -10, "Y"); sarkac(ax, 6.0, 10, "Z")
ax.text(1.3, -0.2, "1. deney", ha="center", fontsize=12, color=SOLUK)
ax.text(5.3, -0.2, "2. deney", ha="center", fontsize=12, color=SOLUK)
ax.set_xlim(-0.2, 6.8); ax.set_ylim(-0.5, 3.2)
kaydet(fig, __file__)
