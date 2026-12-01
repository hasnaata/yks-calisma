import sys; sys.path.insert(0, "tools")
from cizim import *

# Kutuya etki eden aynı doğrultulu kuvvetler. Ok uzunlukları ölçekli: 1 N = 0,25 birim.
k = 0.25
def ok(p, q, renk, lw=2.6):
    ax.annotate("", xy=q, xytext=p, arrowprops=dict(arrowstyle="-|>", color=renk, lw=lw, mutation_scale=16), zorder=6)
def kutu(x, y):
    ax.add_patch(patches.Rectangle((x - 0.6, y - 0.5), 1.2, 1.0, facecolor=SARI_ACIK, edgecolor=SARI, lw=1.8, zorder=3))
    ax.plot([x - 3.4, x + 3.6], [y - 0.5, y - 0.5], color=SOLUK, lw=1.2)
fig, ax = sekil(6.2, 5.2)
ax.set_aspect("equal"); ax.axis("off")
# Aynı yön: 3 N + 5 N
ax.text(-3.4, 4.2, "Aynı yönde", fontsize=13, weight="bold")
kutu(0, 3)
ok((0.6, 3.2), (0.6 + 3 * k, 3.2), MAVI); ax.text(0.6 + 3 * k + 0.1, 3.2, "3 N", color=MAVI, va="center", fontsize=12)
ok((0.6, 2.8), (0.6 + 5 * k, 2.8), YESIL); ax.text(0.6 + 5 * k + 0.1, 2.8, "5 N", color=YESIL, va="center", fontsize=12)
ax.text(0, 2.0, "R = 3 + 5 = 8 N, kuvvetlerle aynı yönde →", color=KIRMIZI, ha="center", va="center", fontsize=12)
ax.plot([-3.4, 3.6], [1.45, 1.45], color=CIZGI, lw=1)
# Zıt yön: 8 N sağa, 3 N sola
ax.text(-3.4, 0.9, "Zıt yönde", fontsize=13, weight="bold")
kutu(0, -0.3)
ok((0.6, -0.3), (0.6 + 8 * k, -0.3), MAVI); ax.text(0.6 + 8 * k + 0.1, -0.3, "8 N", color=MAVI, va="center", fontsize=12)
ok((-0.6, -0.3), (-0.6 - 3 * k, -0.3), YESIL); ax.text(-0.6 - 3 * k - 0.1, -0.3, "3 N", color=YESIL, ha="right", va="center", fontsize=12)
ax.text(0, -1.3, "R = 8 − 3 = 5 N, büyük kuvvet yönünde →", color=KIRMIZI, ha="center", va="center", fontsize=12)
ax.set_xlim(-3.6, 3.9); ax.set_ylim(-1.7, 4.7)
kaydet(fig, __file__)
