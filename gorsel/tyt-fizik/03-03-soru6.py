import sys; sys.path.insert(0, "tools")
from cizim import *

# Kutuya doğuya 10 N ve 4 N, batıya 6 N. Ölçek 1 N = 0,2 birim.
k = 0.2
def ok(p, q, renk):
    ax.annotate("", xy=q, xytext=p, arrowprops=dict(arrowstyle="-|>", color=renk, lw=2.6, mutation_scale=16), zorder=6)
fig, ax = sekil(6, 2.8)
ax.set_aspect("equal"); ax.axis("off")
ax.add_patch(patches.Rectangle((-0.6, -0.5), 1.2, 1.0, facecolor=SARI_ACIK, edgecolor=SARI, lw=1.8, zorder=3))
ax.plot([-3.2, 3.4], [-0.5, -0.5], color=SOLUK, lw=1.2)
ok((0.6, 0.2), (0.6 + 10 * k, 0.2), MAVI); ax.text(0.6 + 10 * k + 0.1, 0.2, "10 N", color=MAVI, va="center", fontsize=12)
ok((0.6, -0.2), (0.6 + 4 * k, -0.2), MAVI); ax.text(0.6 + 4 * k + 0.1, -0.2, "4 N", color=MAVI, va="center", fontsize=12)
ok((-0.6, 0), (-0.6 - 6 * k, 0), MAVI); ax.text(-0.6 - 6 * k - 0.1, 0, "6 N", color=MAVI, ha="right", va="center", fontsize=12)
ax.annotate("", xy=(3.4, 1.15), xytext=(2.4, 1.15), arrowprops=dict(arrowstyle="<->", color=SOLUK, lw=1.3))
ax.text(3.5, 1.15, "Doğu", color=SOLUK, va="center", fontsize=11)
ax.text(2.3, 1.15, "Batı", color=SOLUK, ha="right", va="center", fontsize=11)
ax.set_xlim(-3.4, 4.4); ax.set_ylim(-0.9, 1.5)
kaydet(fig, __file__)
