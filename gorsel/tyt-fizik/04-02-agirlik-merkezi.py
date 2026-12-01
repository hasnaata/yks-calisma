import sys; sys.path.insert(0, "tools")
from cizim import *

# Aynı homojen silindir (4 kg, boy 0,6 m, çap 0,2 m): solda dik, sağda yatık.
fig, ax = sekil(5.4, 3.6)
ax.set_aspect("equal"); ax.axis("off")
ax.plot([-0.25, 1.75], [0, 0], color=SOLUK, lw=1.6)
for x in np.arange(-0.22, 1.75, 0.08):
    ax.plot([x, x - 0.05], [0, -0.05], color=CIZGI, lw=1)
# dik silindir (yan görünüş)
ax.add_patch(patches.Rectangle((0.1, 0), 0.2, 0.6, facecolor=MAVI_ACIK, edgecolor=MAVI, lw=1.8))
nokta(ax, 0.2, 0.3, "O", dx=-0.085, dy=0.06, renk=MAVI)
ax.annotate("", xy=(0.0, 0.3), xytext=(0.0, 0), arrowprops=dict(arrowstyle="<->", color=MAVI, lw=1.4))
ax.text(-0.03, 0.15, "0,3 m", ha="right", va="center", color=MAVI, fontsize=11)
ax.annotate("", xy=(0.42, 0.6), xytext=(0.42, 0), arrowprops=dict(arrowstyle="<->", color=SOLUK, lw=1.2))
ax.text(0.45, 0.45, "0,6 m", color=SOLUK, fontsize=10)
ax.text(0.2, -0.13, "dik", ha="center", color=YAZI, fontsize=11)
# yatık silindir
ax.add_patch(patches.Rectangle((0.95, 0), 0.6, 0.2, facecolor=YESIL_ACIK, edgecolor=YESIL, lw=1.8))
nokta(ax, 1.25, 0.1, "O", dx=0.03, dy=0.02, renk=YESIL)
ax.plot([1.65, 1.65], [0, 0.1], color=YESIL, lw=1.6); ax.plot([1.62, 1.68], [0.1, 0.1], color=YESIL, lw=1.6); ax.plot([1.25, 1.62], [0.1, 0.1], ls=":", color=YESIL, lw=1)
ax.text(1.69, 0.06, "0,1 m", va="center", color=YESIL, fontsize=11)
ax.text(1.25, -0.13, "yatık", ha="center", color=YAZI, fontsize=11)
ax.set_xlim(-0.3, 1.95); ax.set_ylim(-0.2, 0.68)
kaydet(fig, __file__)
