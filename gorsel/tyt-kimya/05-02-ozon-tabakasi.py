import sys; sys.path.insert(0, "tools")
from cizim import *

# Ozon tabakası (şematik): Güneş'ten gelen UV ışınlarının bir kısmını tutar; CFC ve benzeri gazlar tabakayı inceltir
fig, ax = sekil(6.2, 4.8)
ax.set_xlim(0, 10); ax.set_ylim(0, 7.8); ax.axis("off"); ax.set_aspect("equal")
ax.add_patch(patches.Rectangle((0, 0), 10, 1.0, facecolor=YESIL_ACIK, edgecolor="none"))
ax.plot([0, 10], [1.0, 1.0], color=YESIL, lw=1.4)
ax.text(0.2, 0.35, "Yeryüzü", fontsize=11, color=YESIL)
# ozon tabakası: sağda incelmiş bölge
x = np.linspace(0, 10, 300)
alt = np.full_like(x, 5.0); ust = np.full_like(x, 5.9)
ince = np.exp(-((x - 7.4) / 0.9) ** 2)
alt = alt + 0.35 * ince; ust = ust - 0.35 * ince
ax.fill_between(x, alt, ust, color=MAVI_ACIK, lw=0)
ax.plot(x, alt, color=MAVI, lw=1.2); ax.plot(x, ust, color=MAVI, lw=1.2)
ax.text(0.2, 5.45, "Ozon tabakası ($\\mathrm{O_3}$)", va="center", fontsize=11, color=MAVI)
ax.text(7.6, 6.15, "İncelen bölge", ha="left", fontsize=10.5, color=KIRMIZI)
# UV ışınları: üç tanesi tabakada durur, incelen yerden biri geçer
for xu in (1.4, 3.0, 4.6):
    ax.annotate("", xy=(xu, 5.95), xytext=(xu, 7.6), arrowprops=dict(arrowstyle="-|>", color=SARI, lw=2.2))
ax.text(3.0, 7.65, "Güneş'ten gelen UV ışınları", ha="center", va="bottom", fontsize=10.5, color=SARI)
ax.annotate("", xy=(7.4, 1.05), xytext=(7.4, 7.6), arrowprops=dict(arrowstyle="-|>", color=KIRMIZI, lw=2.2))
ax.text(7.6, 1.5, "Daha çok UV\nyere ulaşır", fontsize=10.5, color=KIRMIZI)
# kirleticiler yukarı çıkar
ax.add_patch(patches.FancyBboxPatch((1.0, 1.3), 3.6, 1.5, boxstyle="round,pad=0.08,rounding_size=0.2", facecolor=KIRMIZI_ACIK, edgecolor=KIRMIZI, lw=1.2))
ax.text(2.8, 2.05, "CFC (buzdolabı, klima)\nSprey itici gazları\nAzot oksitler", ha="center", va="center", fontsize=10, color=YAZI, linespacing=1.4)
ax.annotate("", xy=(5.9, 4.95), xytext=(4.2, 2.9), arrowprops=dict(arrowstyle="-|>", color=KIRMIZI, lw=1.8, ls="--"))
ax.text(4.0, 3.75, "tabakayı\ninceltir", ha="right", fontsize=10.5, color=KIRMIZI)
kaydet(fig, __file__)
