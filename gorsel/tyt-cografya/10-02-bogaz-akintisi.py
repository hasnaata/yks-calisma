import sys; sys.path.insert(0, "tools")
from cizim import *

# İstanbul Boğazı'nda iki katlı akıntı (şematik boyuna kesit).
fig, ax = sekil(6.4, 3.0)
ax.add_patch(patches.Rectangle((0, 0), 10, 4, fc=MAVI_ACIK, ec="none"))
ax.add_patch(patches.Rectangle((0, 2.2), 10, 1.8, fc="#d3e3fa", ec="none"))
ax.add_patch(patches.Polygon([(0, 0), (10, 0), (10, 0.3), (6.5, 0.9), (4.5, 0.9), (0, 0.4)], fc=SARI_ACIK, ec=SARI, lw=1))
ax.plot([0, 10], [4, 4], color=MAVI, lw=1.5)
ax.annotate("", xy=(8.6, 3.2), xytext=(1.4, 3.2), arrowprops=dict(arrowstyle="-|>", color=MAVI, lw=2.6, mutation_scale=20))
ax.text(5, 3.45, "Üst akıntı: az tuzlu, hafif su", ha="center", va="bottom", fontsize=11, color=MAVI)
ax.annotate("", xy=(1.4, 1.5), xytext=(8.6, 1.5), arrowprops=dict(arrowstyle="-|>", color=KIRMIZI, lw=2.6, mutation_scale=20))
ax.text(5, 1.75, "Alt akıntı: çok tuzlu, yoğun su", ha="center", va="bottom", fontsize=11, color=KIRMIZI)
ax.text(0.1, 4.25, "Karadeniz (‰18)", ha="left", va="bottom", fontsize=12, weight="bold")
ax.text(9.9, 4.25, "Marmara (‰22)", ha="right", va="bottom", fontsize=12, weight="bold")
ax.text(5, 0.45, "Boğaz tabanı", ha="center", va="center", fontsize=10, color=SARI)
ax.set_xlim(0, 10); ax.set_ylim(0, 4.9); ax.axis("off")
kaydet(fig, __file__)
