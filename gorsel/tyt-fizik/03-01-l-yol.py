import sys; sys.path.insert(0, "tools")
from cizim import *

# 120 m doğuya (40 s), sonra 160 m kuzeye (60 s). Ölçek: 1 birim = 40 m.
fig, ax = sekil(5, 4.2)
ax.set_aspect("equal"); ax.axis("off")
A, B, C = (0, 0), (3, 0), (3, 4)
ax.annotate("", xy=B, xytext=A, arrowprops=dict(arrowstyle="-|>", color=MAVI, lw=2.4, mutation_scale=16))
ax.annotate("", xy=C, xytext=B, arrowprops=dict(arrowstyle="-|>", color=MAVI, lw=2.4, mutation_scale=16))
ax.annotate("", xy=C, xytext=A, arrowprops=dict(arrowstyle="-|>", color=KIRMIZI, lw=2.4, ls="--", mutation_scale=16))
for p, ad, dx in ((A, "A", -0.35), (B, "B", 0.25), (C, "C", 0.25)):
    nokta(ax, *p, ""); ax.text(p[0] + dx, p[1] - 0.05, ad, fontsize=13, va="center")
ax.text(1.5, -0.35, "120 m · 40 s", ha="center", va="top", color=MAVI, fontsize=12)
ax.text(3.3, 2.0, "160 m\n60 s", ha="left", va="center", color=MAVI, fontsize=12)
ax.text(1.05, 2.35, "200 m", ha="right", color=KIRMIZI, fontsize=12, rotation=53)
ax.plot([2.75, 2.75, 3], [0, 0.25, 0.25], color=SOLUK, lw=1)
# yön oku
ax.annotate("", xy=(-0.6, 4.3), xytext=(-0.6, 3.4), arrowprops=dict(arrowstyle="-|>", color=SOLUK, lw=1.4))
ax.text(-0.6, 4.4, "K", ha="center", va="bottom", color=SOLUK, fontsize=12)
ax.set_xlim(-1.1, 4.6); ax.set_ylim(-0.9, 4.9)
kaydet(fig, __file__)
