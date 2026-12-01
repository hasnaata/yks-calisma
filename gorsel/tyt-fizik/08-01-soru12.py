import sys; sys.path.insert(0, "tools")
from cizim import *

# Türdeş dikdörtgen prizma (önden): taban 3a, yükseklik 30 cm; kesikli çizgi soldan a uzaklıkta.
# Sağda: soldaki a genişlikli parça, 2a genişlikli parçanın üzerine konmuş.
fig, ax = sekil(6.2, 3.0)
ax.set_aspect("equal"); ax.axis("off")
ax.add_patch(patches.Rectangle((-0.6, -0.25), 15.2, 0.25, facecolor="#e6e1d6", edgecolor="none"))
a, h = 1.5, 3.0
ax.add_patch(patches.Rectangle((0, 0), 3 * a, h, facecolor=SARI_ACIK, edgecolor=SARI, lw=1.6))
ax.plot([a, a], [0, h], color=SARI, lw=1.6, ls="--")
ax.text(a / 2, -0.45, "a", ha="center", va="top", fontsize=12); ax.text(2 * a, -0.45, "2a", ha="center", va="top", fontsize=12)
ax.annotate("", xy=(-0.3, 0), xytext=(-0.3, h), arrowprops=dict(arrowstyle="<->", color=SOLUK, lw=1.2))
ax.text(-0.45, h / 2, "30 cm", ha="right", va="center", fontsize=12, color=SOLUK)
ax.text(1.5 * a, h + 0.2, "Önce", ha="center", va="bottom", fontsize=12, color=SOLUK)
ax.annotate("", xy=(7.0, 1.5), xytext=(5.5, 1.5), arrowprops=dict(arrowstyle="-|>", color=MAVI, lw=1.8))
x0 = 8.6
ax.add_patch(patches.Rectangle((x0, 0), 2 * a, h, facecolor=SARI_ACIK, edgecolor=SARI, lw=1.6))
ax.add_patch(patches.Rectangle((x0 + a / 2, h), a, h, facecolor=SARI_ACIK, edgecolor=SARI, lw=1.6))
ax.text(x0 + a, -0.45, "2a", ha="center", va="top", fontsize=12); ax.text(x0 + a, h * 1.5, "a", ha="center", va="center", fontsize=12)
ax.text(x0 + 2 * a + 0.3, 2 * h, "Sonra", ha="left", va="center", fontsize=12, color=SOLUK)
ax.set_xlim(-2.6, 14.6); ax.set_ylim(-1.1, 6.4)
kaydet(fig, __file__)
