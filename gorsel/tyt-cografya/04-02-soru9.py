import sys; sys.path.insert(0, "tools")
from cizim import *

# Soru 9: çizgi ölçek, her bölüm 2 cm = 20 km (1/1.000.000). 1 birim = 1 cm.
fig, ax = sekil(5.6, 1.6)
ax.set_aspect("equal"); ax.axis("off")
degerler = [20, 0, 20, 40, 60]
for i in range(4):
    ax.add_patch(plt.Rectangle((i * 2, 0), 2, 0.25, fc=YAZI if i % 2 == 0 else "white", ec=YAZI, lw=1))
for i, d in enumerate(degerler):
    ax.text(i * 2, 0.4, str(d), ha="center", va="bottom", fontsize=12)
ax.text(8.25, 0.12, "km", ha="left", va="center", fontsize=12)
ax.annotate("", xy=(4, -0.3), xytext=(2, -0.3), arrowprops=dict(arrowstyle="<->", color=MAVI, lw=1.4))
ax.text(3, -0.42, "2 cm", ha="center", va="top", color=MAVI, fontsize=12)
ax.set_xlim(-0.6, 9.2); ax.set_ylim(-1.0, 1.0)
kaydet(fig, __file__)
