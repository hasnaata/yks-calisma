import sys; sys.path.insert(0, "tools")
from cizim import *

# Kareli zeminde beş vektör: a ve b eşit, e = −a, c aynı büyüklükte ama farklı yönde, d = −2a.
V = [  # (başlangıç, bitiş, ad, renk, etiket konumu)
    ((1, 4), (3, 4), r"$\vec{a}$", MAVI, (2, 4.35)),
    ((5, 4), (7, 4), r"$\vec{b}$", MAVI, (6, 4.35)),
    ((9.5, 2), (9.5, 4), r"$\vec{c}$", YESIL, (9.9, 3)),
    ((3, 2), (1, 2), r"$\vec{e}$", KIRMIZI, (2, 2.35)),
    ((8, 1), (4, 1), r"$\vec{d}$", SARI, (6, 1.35)),
]
fig, ax = sekil(6, 3.3)
ax.set_aspect("equal")
for x in range(0, 12): ax.plot([x, x], [0, 5], color=CIZGI, lw=0.7, zorder=0)
for y in range(0, 6): ax.plot([0, 11], [y, y], color=CIZGI, lw=0.7, zorder=0)
for (p, q, ad, renk, (tx, ty)) in V:
    ax.annotate("", xy=q, xytext=p, arrowprops=dict(arrowstyle="-|>", color=renk, lw=2.4, mutation_scale=18))
    ax.text(tx, ty, ad, color=renk, fontsize=15, ha="center", va="bottom" if tx != 9.9 else "center")
ax.text(11, -0.2, "1 kare = 1 br", ha="right", va="top", color=SOLUK, fontsize=11)
ax.set_xlim(-0.2, 11.2); ax.set_ylim(-0.8, 5.2); ax.axis("off")
kaydet(fig, __file__)
