import sys; sys.path.insert(0, "tools")
from cizim import *

# Soru 8: aynı X maddesinin üç farklı hâli (K sıvı, L katı, M gaz) tanecik modeliyle
rng = np.random.default_rng(11)
fig, axs = plt.subplots(1, 3, figsize=(5.6, 2.7))
R = 0.17
def kap(ax, ad):
    ax.set_xlim(0, 3); ax.set_ylim(0, 3.7); ax.set_aspect("equal"); ax.axis("off")
    ax.add_patch(patches.Rectangle((0.1, 0.1), 2.8, 3.0, facecolor="white", edgecolor=SOLUK, lw=1.4))
    ax.text(1.5, 3.3, ad, ha="center", fontsize=13, fontweight="bold")
def top(ax, x, y):
    ax.add_patch(patches.Circle((x, y), R, facecolor=MAVI_ACIK, edgecolor=MAVI, lw=1.1))
# K: sıvı
ax = axs[0]; kap(ax, "K")
for j in range(4):
    for i in range(6):
        if (i + 2 * j) % 5 == 1: continue
        x = 0.45 + i * 0.42 + (0.12 if j % 2 else 0) + rng.uniform(-0.06, 0.06)
        if x < 2.72: top(ax, x, 0.32 + j * 0.37 + rng.uniform(-0.04, 0.04))
# L: katı
ax = axs[1]; kap(ax, "L")
for i in range(6):
    for j in range(4):
        top(ax, 0.6 + i * 0.36, 0.32 + j * 0.36)
# M: gaz
ax = axs[2]; kap(ax, "M")
for x, y in [(0.5, 2.7), (1.5, 2.4), (2.5, 2.8), (0.9, 1.6), (2.2, 1.5), (0.5, 0.5), (1.6, 0.8), (2.6, 0.4)]:
    top(ax, x, y)
fig.subplots_adjust(wspace=0.08)
kaydet(fig, __file__)
