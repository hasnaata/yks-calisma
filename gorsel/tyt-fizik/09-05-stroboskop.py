import sys; sys.path.insert(0, "tools")
from cizim import *

# 8 ve 4 yarıklı stroboskop (üstten görünüm)
fig, ax = sekil(5.2, 2.6); ax.set_aspect("equal"); ax.axis("off")
for cx, n in ((0, 8), (3.2, 4)):
    ax.add_patch(patches.Circle((cx, 0), 1.25, color=YAZI))
    for k in range(n):
        a = 2 * np.pi * k / n
        ax.add_patch(patches.Polygon([(cx + 0.25 * np.cos(a - 0.09), 0.25 * np.sin(a - 0.09)), (cx + 1.18 * np.cos(a - 0.05), 1.18 * np.sin(a - 0.05)),
                                       (cx + 1.18 * np.cos(a + 0.05), 1.18 * np.sin(a + 0.05)), (cx + 0.25 * np.cos(a + 0.09), 0.25 * np.sin(a + 0.09))], color="white"))
    ax.add_patch(patches.Circle((cx, 0), 0.12, color="white"))
    ax.text(cx, -1.6, f"{n} yarıklı", ha="center", va="top", fontsize=13)
ax.annotate("", xy=(0.95, 1.42), xytext=(-0.95, 1.42), arrowprops=dict(arrowstyle="-|>", color=MAVI, lw=1.6, connectionstyle="arc3,rad=-0.35"))
ax.text(0, 1.95, "döner", ha="center", fontsize=11, color=MAVI)
ax.set_xlim(-1.5, 4.7); ax.set_ylim(-2.1, 2.3)
kaydet(fig, __file__)
