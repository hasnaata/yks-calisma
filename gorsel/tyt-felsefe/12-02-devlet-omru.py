import sys; sys.path.insert(0, "tools")
from cizim import *

fig, ax = sekil(6.5, 3.4)
ax.set_xlim(0, 10); ax.set_ylim(-0.9, 4.4); ax.axis("off")

x = np.linspace(0.4, 9.6, 300)
y = 3.3 * np.exp(-((x - 5.0) / 2.3) ** 2)
ax.plot(x, y, color=MAVI, lw=2.6)
ax.fill_between(x, 0, y, color=MAVI_ACIK)
ax.annotate("", xy=(9.9, 0), xytext=(0.2, 0),
            arrowprops=dict(arrowstyle="-|>", color=SOLUK, lw=1.4, mutation_scale=14))
ax.text(9.9, -0.35, "zaman", ha="right", va="top", fontsize=11, color=SOLUK)

for xp, ad, renk in [(1.4, "doğar", YESIL), (3.4, "büyür", YESIL),
                     (5.0, "gelişir", MAVI), (6.9, "yaşlanır", SARI), (8.9, "ölür", KIRMIZI)]:
    yp = 3.3 * np.exp(-((xp - 5.0) / 2.3) ** 2)
    ax.plot([xp], [yp], "o", color=renk, markersize=10, zorder=3)
    ax.text(xp, yp + 0.3, ad, ha="center", va="bottom", fontsize=12, fontweight="bold", color=renk)

ax.text(0.2, 4.2, "Devletin gücü", ha="left", va="top", fontsize=11, color=SOLUK)
kaydet(fig, __file__)
