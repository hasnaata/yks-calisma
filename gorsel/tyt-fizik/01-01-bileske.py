import sys; sys.path.insert(0, "tools")
from cizim import *

# Uç uca ekleme. Aynı doğrultudaki 3 br ve 5 br'lik vektörler: aynı yönde R = 8 br, zıt yönde R = 2 br. Ölçekli (1 kare = 1 br).
def ok(p, q, renk, lw=2.4):
    ax.annotate("", xy=q, xytext=p, arrowprops=dict(arrowstyle="-|>", color=renk, lw=lw, mutation_scale=16))
fig, ax = sekil(6, 4.2)
ax.set_aspect("equal")
for x in range(0, 11): ax.plot([x, x], [0, 8], color=CIZGI, lw=0.6, zorder=0)
for y in range(0, 9): ax.plot([0, 10], [y, y], color=CIZGI, lw=0.6, zorder=0)
ax.text(0.1, 8.25, "Aynı yönde", fontsize=13, va="bottom", color=YAZI, weight="bold")
ok((1, 7), (4, 7), MAVI); ax.text(2.5, 7.15, r"$\vec{a}$ = 3 br", color=MAVI, ha="center", va="bottom", fontsize=12)
ok((4, 7), (9, 7), YESIL); ax.text(6.5, 7.15, r"$\vec{b}$ = 5 br", color=YESIL, ha="center", va="bottom", fontsize=12)
ok((1, 5.5), (9, 5.5), KIRMIZI, 3); ax.text(5, 5.35, r"$\vec{R}$ = 8 br", color=KIRMIZI, ha="center", va="top", fontsize=12)
ax.plot([0, 10], [4.05, 4.05], color=SOLUK, lw=1)
ax.text(0.1, 3.3, "Zıt yönde", fontsize=13, va="bottom", color=YAZI, weight="bold")
ok((5, 2.5), (8, 2.5), MAVI); ax.text(6.5, 2.65, r"$\vec{a}$ = 3 br", color=MAVI, ha="center", va="bottom", fontsize=12)
ok((8, 1.5), (3, 1.5), YESIL); ax.text(5.5, 1.65, r"$\vec{b}$ = 5 br", color=YESIL, ha="center", va="bottom", fontsize=12)
ok((5, 0.5), (3, 0.5), KIRMIZI, 3); ax.text(5.4, 0.5, r"$\vec{R}$ = 2 br", color=KIRMIZI, ha="left", va="center", fontsize=12)
ax.set_xlim(-0.2, 10.2); ax.set_ylim(-0.2, 8.9); ax.axis("off")
kaydet(fig, __file__)
