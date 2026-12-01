import sys; sys.path.insert(0, "tools")
from cizim import *

# Sürtünmeli yatay yolda yatay kuvvetle sabit hızla çekilen kutu: F, Fs, N, G.
def ok(p, q, renk, lw=2.6):
    ax.annotate("", xy=q, xytext=p, arrowprops=dict(arrowstyle="-|>", color=renk, lw=lw, mutation_scale=18), zorder=6)
fig, ax = sekil(5.6, 4.4)
ax.set_aspect("equal"); ax.axis("off")
ax.plot([-3.4, 3.6], [0, 0], color=SOLUK, lw=1.6)
for x in np.arange(-3.3, 3.6, 0.35):
    ax.plot([x, x - 0.25], [0, -0.25], color=CIZGI, lw=1)
ax.add_patch(patches.Rectangle((-1, 0), 2, 1.5, facecolor=SARI_ACIK, edgecolor=SARI, lw=1.8, zorder=3))
ok((1, 0.75), (2.8, 0.75), MAVI); ax.text(2.9, 1.0, "F", color=MAVI, fontsize=14, weight="bold")
ok((-1, 0.12), (-2.6, 0.12), KIRMIZI); ax.text(-2.65, 0.35, "Fs", color=KIRMIZI, fontsize=14, weight="bold", ha="right")
ok((0, 1.5), (0, 3.05), YESIL); ax.text(0.2, 2.75, "N", color=YESIL, fontsize=14, weight="bold")
ok((0, 0.75), (0, -0.8), YAZI); ax.text(-0.2, -0.85, "G", color=YAZI, fontsize=14, weight="bold", ha="right")
ax.annotate("", xy=(1.0, 3.6), xytext=(-1.0, 3.6), arrowprops=dict(arrowstyle="-|>", color=SOLUK, lw=1.6, mutation_scale=14))
ax.text(0, 3.85, "sabit hız", ha="center", color=SOLUK, fontsize=12)
ax.set_xlim(-3.6, 3.8); ax.set_ylim(-1.6, 4.2)
kaydet(fig, __file__)
