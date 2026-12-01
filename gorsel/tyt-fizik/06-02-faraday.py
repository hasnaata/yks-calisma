import sys; sys.path.insert(0, "tools")
from cizim import *

fig, ax = sekil(6.2, 3.4)
ax.axis("off"); ax.set_aspect("equal")
x0, x1, y0, y1 = 1.6, 4.6, 0.0, 2.6
ax.add_patch(patches.Rectangle((x0, y0), x1 - x0, y1 - y0, facecolor="none", edgecolor=SOLUK, lw=3, linestyle=(0, (2, 1.2))))
# dış alan okları: soldan gelir, sol duvarda biter; sağ duvardan çıkar
for y in (0.45, 1.3, 2.15):
    ax.annotate("", xy=(x0 - 0.12, y), xytext=(0.0, y), arrowprops=dict(arrowstyle="-|>", color=KIRMIZI, lw=1.8, mutation_scale=14))
    ax.annotate("", xy=(6.1, y), xytext=(x1 + 0.12, y), arrowprops=dict(arrowstyle="-|>", color=KIRMIZI, lw=1.8, mutation_scale=14))
for y in np.linspace(0.2, 2.4, 6):
    ax.text(x0 + 0.2, y, "−", ha="center", va="center", color=MAVI, fontsize=13, fontweight="bold")
    ax.text(x1 - 0.2, y, "+", ha="center", va="center", color=KIRMIZI, fontsize=13, fontweight="bold")
ax.text(0.8, 2.85, "Dış elektrik alan", ha="center", fontsize=11.5, color=KIRMIZI)
ax.text(5.4, 2.85, "Dış elektrik alan", ha="center", fontsize=11.5, color=KIRMIZI)
ax.text((x0 + x1) / 2, 1.55, "İçeride", ha="center", va="center", fontsize=12.5)
ax.text((x0 + x1) / 2, 1.05, "alan sıfır", ha="center", va="center", fontsize=12.5, color=YESIL, fontweight="bold")
ax.text((x0 + x1) / 2, -0.4, "Metal kafes", ha="center", va="top", fontsize=12, color=SOLUK)
ax.set_xlim(-0.1, 6.2); ax.set_ylim(-0.9, 3.2)
kaydet(fig, __file__)
