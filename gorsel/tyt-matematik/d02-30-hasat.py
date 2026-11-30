import sys; sys.path.insert(0, "tools")
from cizim import *

urunler = ["Buğday", "Arpa", "Mısır", "Ayçiçeği", "Nohut"]
ton = [42, 30, 24, 18, 6]

fig, ax = sekil(6, 3.8)
cubuk = ax.bar(urunler, ton, color=MAVI, width=0.6, zorder=3)
for c, t in zip(cubuk, ton):
    ax.text(c.get_x() + c.get_width() / 2, t + 0.8, str(t), ha="center", va="bottom", color=YAZI, fontsize=12)
ax.set_ylim(0, 48)
ax.set_yticks(range(0, 49, 6))
ax.set_ylabel("Üretim (ton)")
ax.grid(True, axis="y", color=CIZGI, linewidth=0.6, alpha=0.7, zorder=0)
for s in ("top", "right"):
    ax.spines[s].set_visible(False)
kaydet(fig, __file__)
