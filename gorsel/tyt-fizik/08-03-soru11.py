import sys; sys.path.insert(0, "tools")
from cizim import *

# Sürtünmesiz, hareketli pistonla kapatılmış silindirde gaz.
rng = np.random.default_rng(5)
fig, ax = sekil(3.0, 3.4)
ax.set_aspect("equal"); ax.axis("off")
ax.plot([0, 0, 3, 3], [4.2, 0, 0, 4.2], color=YAZI, lw=2)
ax.add_patch(patches.Rectangle((0, 0), 3, 2.4, facecolor=MAVI_ACIK, edgecolor="none"))
ax.add_patch(patches.Rectangle((0.04, 2.4), 2.92, 0.4, facecolor="#8f959e", edgecolor=YAZI, lw=1.2))
mx, my = rng.uniform(0.2, 2.8, 30), rng.uniform(0.2, 2.2, 30)
uzak = (abs(mx - 1.5) > 0.6) | (abs(my - 1.15) > 0.35)
ax.plot(mx[uzak], my[uzak], "o", color=MAVI, markersize=3.2)
ax.annotate("", xy=(1.5, 2.85), xytext=(1.5, 4.0), arrowprops=dict(arrowstyle="-|>", color=KIRMIZI, lw=1.8))
ax.text(1.7, 3.4, "$P_0$", color=KIRMIZI, fontsize=13)
ax.text(3.15, 2.6, "piston", va="center", fontsize=11, color=SOLUK)
ax.text(1.5, 1.0, "gaz", ha="center", fontsize=12)
ax.set_xlim(-0.2, 4.6); ax.set_ylim(-0.2, 4.4)
kaydet(fig, __file__)
