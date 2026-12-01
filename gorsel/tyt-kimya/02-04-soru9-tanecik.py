import sys; sys.path.insert(0, "tools")
from cizim import *

# Oda koşullarında üç elementin tanecik modeli (I, II, III). Bütün atomlar aynı renkte.
fig, axs = plt.subplots(1, 3, figsize=(6.4, 2.6))
R = 0.3
def atom(ax, x, y, r=R):
    ax.add_patch(patches.Circle((x, y), r, facecolor=MAVI_ACIK, edgecolor=MAVI, lw=1.3))
def kutu(ax, ad):
    ax.set_xlim(0, 4.4); ax.set_ylim(0, 4.6); ax.set_aspect("equal"); ax.axis("off")
    ax.add_patch(patches.Rectangle((0.1, 0.1), 4.2, 3.8, facecolor="white", edgecolor=SOLUK, lw=1.2))
    ax.text(2.2, 4.3, ad, ha="center", va="center", fontsize=13, fontweight="bold", color=YAZI)
a = axs[0]; kutu(a, "I")
for x, y in [(0.8, 3.2), (2.4, 2.4), (3.5, 3.3), (1.1, 1.0), (3.4, 0.9)]:
    atom(a, x, y)
a = axs[1]; kutu(a, "II")
for x, y, t in [(1.1, 3.1, 25), (3.2, 3.0, -40), (1.6, 1.1, 80), (3.4, 1.2, 0)]:
    dx, dy = 0.26 * np.cos(np.radians(t)), 0.26 * np.sin(np.radians(t))
    atom(a, x - dx, y - dy); atom(a, x + dx, y + dy)
a = axs[2]; kutu(a, "III")
for i in range(5):
    for j in range(4):
        atom(a, 0.6 + i * 0.8, 0.6 + j * 0.85, r=0.37)
fig.subplots_adjust(wspace=0.1)
kaydet(fig, __file__)
