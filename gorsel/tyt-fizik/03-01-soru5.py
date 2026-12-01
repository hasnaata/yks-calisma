import sys; sys.path.insert(0, "tools")
from cizim import *

# Kenarı 50 m olan kare pist ABCD; koşucu A'dan B üzerinden C'ye gider.
fig, ax = sekil(3.6, 3.4)
ax.set_aspect("equal"); ax.axis("off")
A, B, C, D = (0, 0), (5, 0), (5, 5), (0, 5)
ax.plot([0, 5, 5, 0, 0], [0, 0, 5, 5, 0], color=CIZGI, lw=6, solid_capstyle="round", zorder=1)
ax.annotate("", xy=(4.3, 0), xytext=(0.3, 0), arrowprops=dict(arrowstyle="-|>", color=MAVI, lw=2.2, mutation_scale=16), zorder=3)
ax.annotate("", xy=(5, 4.3), xytext=(5, 0.3), arrowprops=dict(arrowstyle="-|>", color=MAVI, lw=2.2, mutation_scale=16), zorder=3)
for p, ad, dx, dy in ((A, "A", -0.45, -0.45), (B, "B", 0.25, -0.45), (C, "C", 0.25, 0.2), (D, "D", -0.45, 0.2)):
    nokta(ax, *p, ""); ax.text(p[0] + dx, p[1] + dy, ad, fontsize=13)
ax.text(2.5, -0.45, "50 m", ha="center", va="top", fontsize=12)
ax.text(5.35, 2.5, "50 m", ha="left", va="center", fontsize=12)
ax.text(2.5, 2.5, "Başlangıç: A\nVarış: C", ha="center", va="center", fontsize=11, color=SOLUK)
ax.set_xlim(-0.8, 6.9); ax.set_ylim(-1.2, 5.8)
kaydet(fig, __file__)
