import sys; sys.path.insert(0, "tools")
from cizim import *

# Üç özdeş tuğla: önce yan yana yatık, sonra üst üste.
fig, ax = sekil(6, 2.6)
ax.set_aspect("equal"); ax.axis("off")
def zemin(x0, x1):
    ax.plot([x0, x1], [0, 0], color=SOLUK, lw=1.6)
    for x in np.arange(x0 + 0.03, x1, 0.06): ax.plot([x, x - 0.04], [0, -0.04], color=CIZGI, lw=1)
def tugla(x, y):
    ax.add_patch(patches.Rectangle((x, y), 0.3, 0.1, facecolor=SARI_ACIK, edgecolor=SARI, lw=1.6))
zemin(-0.05, 1.15)
for i in range(3): tugla(0.04 * (i + 1) + 0.32 * i - 0.02, 0)
ax.text(0.55, -0.13, "Durum 1", ha="center", fontsize=11)
ax.annotate("", xy=(1.55, 0.18), xytext=(1.25, 0.18), arrowprops=dict(arrowstyle="-|>", color=SOLUK, lw=1.6, mutation_scale=14))
zemin(1.65, 2.45)
for i in range(3): tugla(1.9, 0.1 * i)
ax.plot([2.27, 2.27], [0, 0.1], color=YAZI, lw=1.4); ax.plot([2.24, 2.30], [0.1, 0.1], color=YAZI, lw=1.4); ax.plot([2.24, 2.30], [0.0, 0.0], color=YAZI, lw=1.4)
ax.text(2.33, 0.05, "0,1 m", va="center", fontsize=10)
ax.text(2.05, -0.13, "Durum 2", ha="center", fontsize=11)
ax.set_xlim(-0.1, 2.6); ax.set_ylim(-0.2, 0.36)
kaydet(fig, __file__)
