import sys; sys.path.insert(0, "tools")
from cizim import *

# 2, 5, 8, 11, 14, 17 (n = 6): a1 + a6 = a2 + a5 = a3 + a4 = 19
fig, ax = sekil(6, 2.9)
ax.axis("off"); ax.set_aspect("equal")
terim = [2, 5, 8, 11, 14, 17]
renk = [MAVI, YESIL, KIRMIZI, KIRMIZI, YESIL, MAVI]
for i, t in enumerate(terim):
    x = 1.4 * i
    ax.add_patch(patches.FancyBboxPatch((x - 0.5, -0.45), 1.0, 0.9, boxstyle="round,pad=0.02", facecolor="white", edgecolor=renk[i], lw=1.8))
    ax.text(x, 0, str(t), ha="center", va="center", fontsize=15, color=YAZI)
    ax.text(x, -0.8, f"a{'₁₂₃₄₅₆'[i]}", ha="center", va="center", fontsize=13, color=SOLUK)
for k, (i, j) in enumerate([(0, 5), (1, 4), (2, 3)]):
    x1, x2 = 1.4 * i, 1.4 * j
    h = 1.9 - 0.55 * k
    ax.plot([x1, x1, x2, x2], [0.5, h, h, 0.5], color=renk[i], lw=1.6)
    ax.text((x1 + x2) / 2, h + 0.08, "toplam 19", ha="center", va="bottom", fontsize=12, color=renk[i])
ax.set_xlim(-0.7, 7.7); ax.set_ylim(-1.1, 2.4)
kaydet(fig, __file__)
