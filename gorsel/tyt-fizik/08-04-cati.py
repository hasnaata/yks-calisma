import sys; sys.path.insert(0, "tools")
from cizim import *

# Fırtınada çatı: üstten hızlı rüzgâr -> dış basınç düşük; çatı arasındaki durgun havanın basıncı büyük.
fig, ax = sekil(6.0, 3.8); ax.set_aspect("equal"); ax.axis("off")
# ev gövdesi
ax.add_patch(patches.Rectangle((1.0, 0), 4.0, 2.0, facecolor="#f6f1e7", edgecolor=YAZI, lw=1.8))
ax.add_patch(patches.Rectangle((2.6, 0), 0.8, 1.2, facecolor="white", edgecolor=YAZI, lw=1.4))
# çatı
cati = patches.Polygon([(0.6, 2.0), (3.0, 3.3), (5.4, 2.0)], closed=True, facecolor=KIRMIZI_ACIK, edgecolor=KIRMIZI, lw=2)
ax.add_patch(cati)
# rüzgâr akım çizgileri (çatının üstünden kıvrılarak)
xx = np.linspace(-0.6, 6.6, 200)
for k, ofs in enumerate((0.7, 1.1, 1.5)):
    yy = 2.0 + ofs + (1.3 * (1 - ofs / 2.2)) * np.exp(-((xx - 3.0) / 1.5) ** 2)
    ax.plot(xx, yy, color=MAVI, lw=1.4)
    ax.annotate("", xy=(6.6, yy[-1]), xytext=(6.3, yy[-1]), arrowprops=dict(arrowstyle="-|>", color=MAVI, lw=1.4))
ax.text(-0.6, 3.95, "Hızlı rüzgâr", fontsize=11, color=MAVI)
# basınç okları
ax.annotate("", xy=(3.0, 3.25), xytext=(3.0, 2.45), arrowprops=dict(arrowstyle="-|>", color=YESIL, lw=3))
ax.text(3.15, 2.45, "$P_{iç}$", fontsize=13, color=YESIL, va="bottom")
ax.annotate("", xy=(4.3, 2.6), xytext=(4.3, 2.98), arrowprops=dict(arrowstyle="-|>", color=KIRMIZI, lw=1.4))
ax.text(4.5, 2.5, "$P_{dış}$", fontsize=13, color=KIRMIZI, va="bottom")
ax.text(3.0, -0.25, "$P_{iç} > P_{dış}$ : çatı yukarı itilir", ha="center", va="top", fontsize=12)
ax.plot([-0.6, 6.6], [0, 0], color=SOLUK, lw=1.2)
ax.set_xlim(-0.7, 7.0); ax.set_ylim(-0.9, 4.4)
kaydet(fig, __file__)
