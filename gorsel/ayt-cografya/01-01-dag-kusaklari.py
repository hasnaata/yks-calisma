import sys; sys.path.insert(0, "tools")
from cizim import *

fig, ax = sekil(6.4, 3.9)
x = np.linspace(0, 7.0, 400)
y = 9 * np.exp(-((x - 3.6) / 1.9) ** 2) + 0.4            # dağ profili
ax.fill_between(x, 0, y, color="#efede8", zorder=1)
kusaklar = [(0.4, 3.0, "#c9e4b8", "Yaprak döken orman"),
            (3.0, 5.6, "#8fc49a", "İğne yapraklı orman"),
            (5.6, 7.4, "#e6efc4", "Alpin çayırlar"),
            (7.4, 9.6, "white", "Sürekli kar ve buz")]
for alt, ust, renk, ad in kusaklar:
    ax.fill_between(x, np.clip(y, alt, ust), alt, where=y > alt, color=renk, zorder=2)
    ax.plot([6.6, 7.2], [(alt + min(ust, 9.3)) / 2] * 2, color=SOLUK, lw=0.8, zorder=3)
    ax.text(7.4, (alt + min(ust, 9.3)) / 2, ad, va="center", fontsize=12, zorder=4)
ax.plot(x, y, color=SOLUK, lw=1.4, zorder=3)
ax.annotate("", xy=(-0.2, 9.0), xytext=(-0.2, 0.6), arrowprops=dict(arrowstyle="-|>", color=MAVI, lw=2))
ax.text(-0.85, 4.8, "Yükselti artar\nsıcaklık azalır", rotation=90, ha="center", va="center", color=MAVI, fontsize=12)
ax.set_xlim(-1.4, 10.6); ax.set_ylim(0, 9.8); ax.axis("off")
kaydet(fig, __file__)
