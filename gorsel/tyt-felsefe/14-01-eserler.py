import sys; sys.path.insert(0, "tools")
from cizim import *

# 18-19. yüzyılda felsefi içerikli edebî eserler ve Fransız İhtilali
fig, ax = sekil(6.5, 4.4)
ax.set_xlim(1690, 1905); ax.set_ylim(-1.2, 8.6); ax.axis("off")

ax.add_patch(patches.Rectangle((1700, -0.05), 100, 0.2, facecolor=MAVI_ACIK, edgecolor="none"))
ax.add_patch(patches.Rectangle((1800, -0.05), 100, 0.2, facecolor=YESIL_ACIK, edgecolor="none"))
ax.annotate("", xy=(1903, 0.05), xytext=(1692, 0.05), arrowprops=dict(arrowstyle="-|>", color=SOLUK, lw=1.2))
for t in range(1700, 1901, 25):
    ax.plot([t, t], [-0.02, 0.12], color=SOLUK, lw=1)
    ax.text(t, -0.12, str(t), ha="center", va="top", fontsize=8.5, color=SOLUK)
ax.text(1750, -0.75, "18. yüzyıl", ha="center", va="top", fontsize=10, fontweight="bold", color=MAVI)
ax.text(1850, -0.75, "19. yüzyıl", ha="center", va="top", fontsize=10, fontweight="bold", color=YESIL)

# Yukarıdan aşağı: 18. yüzyıl eserleri yazısı sağda, 19. yüzyıl eserleri yazısı solda
eserler = (
    (1719, "Robinson Crusoe, Defoe (1719)", 8.0, MAVI, "sag"),
    (1726, "Gulliver'in Gezileri, Swift (1726)", 7.1, MAVI, "sag"),
    (1759, "Candide, Voltaire (1759)", 6.2, MAVI, "sag"),
    (1762, "Emile, Rousseau (1762)", 5.3, MAVI, "sag"),
    (1774, "Genç Werther'in Acıları, Goethe (1774)", 4.4, MAVI, "sag"),
    (1789, "Fransız İhtilali (1789)", 3.5, KIRMIZI, "sag"),
    (1880, "Karamazov Kardeşler,\nDostoyevski (1880)", 2.3, YESIL, "sol"),
    (1877, "Anna Karenina,\nTolstoy (1877)", 1.0, YESIL, "sol"),
)
for x, ad, h, renk, yon in eserler:
    ax.plot([x, x], [0.15, h], color=renk, lw=1, alpha=0.7)
    ax.plot(x, h, "o", color=renk, markersize=5)
    if yon == "sag":
        ax.text(x + 2.5, h, ad, ha="left", va="center", fontsize=9, color=renk)
    else:
        ax.text(x - 2.5, h, ad, ha="right", va="center", fontsize=9, color=renk)
kaydet(fig, __file__)
