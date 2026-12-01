import sys; sys.path.insert(0, "tools")
from cizim import *

# Aynı tuğla geniş ve dar yüzü üzerinde: sürtünme kuvveti aynıdır.
def ok(p, q, renk, lw=2.4):
    ax.annotate("", xy=q, xytext=p, arrowprops=dict(arrowstyle="-|>", color=renk, lw=lw, mutation_scale=16), zorder=6)
fig, ax = sekil(6.2, 3.4)
ax.set_aspect("equal"); ax.axis("off")
for x0 in (-4.2, 0.9):
    ax.plot([x0 - 0.3, x0 + 3.9], [0, 0], color=SOLUK, lw=1.5)
# geniş yüz: 3 x 1
ax.add_patch(patches.Rectangle((-3.6, 0), 2.4, 0.8, facecolor=KIRMIZI_ACIK, edgecolor=KIRMIZI, lw=1.8))
ok((-1.2, 0.4), (0.0, 0.4), MAVI); ax.text(0.05, 0.65, "F", color=MAVI, fontsize=13)
ok((-3.6, 0.12), (-4.3, 0.12), KIRMIZI); ax.text(-4.0, 0.45, "Fs", color=KIRMIZI, fontsize=13, ha="center")
ax.text(-2.4, -0.55, "Geniş yüzü üstünde", ha="center", fontsize=12)
# dar yüz: 1 x 2.4 dik
ax.add_patch(patches.Rectangle((2.4, 0), 0.8, 2.4, facecolor=KIRMIZI_ACIK, edgecolor=KIRMIZI, lw=1.8))
ok((3.2, 1.2), (4.4, 1.2), MAVI); ax.text(4.45, 1.45, "F", color=MAVI, fontsize=13)
ok((2.4, 0.12), (1.7, 0.12), KIRMIZI); ax.text(2.0, 0.45, "Fs", color=KIRMIZI, fontsize=13, ha="center")
ax.text(2.8, -0.55, "Dar yüzü üstünde", ha="center", fontsize=12)
ax.text(0.2, 3.1, "Aynı tuğla, aynı zemin: Fs aynı", ha="center", fontsize=13, color=YESIL, weight="bold")
ax.set_xlim(-4.6, 5.0); ax.set_ylim(-0.9, 3.5)
kaydet(fig, __file__)
