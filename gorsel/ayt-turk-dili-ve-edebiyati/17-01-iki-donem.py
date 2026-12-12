import sys; sys.path.insert(0, "tools")
from cizim import *

# Cumhuriyet Dönemi hikâyesi, 1923-1960: iki bölüm (ölçekli zaman şeridi)
fig, ax = sekil(6.4, 2.9)
ax.set_xlim(1919, 1964); ax.set_ylim(-2.7, 2.3); ax.axis("off")
ax.add_patch(patches.Rectangle((1923, -0.15), 17, 0.3, color=MAVI, lw=0))
ax.add_patch(patches.Rectangle((1940, -0.15), 20, 0.3, color=YESIL, lw=0))
ax.text(1931.5, 0.35, "İlk hikâyeciler", ha="center", va="bottom", fontsize=11, color=MAVI, fontweight="bold")
ax.text(1931.5, 1.05, "olay hikâyesi gelişir,\ndurum hikâyesi başlar", ha="center", va="bottom", fontsize=9.5, color=SOLUK)
ax.text(1950, 0.35, "Dört eğilim", ha="center", va="bottom", fontsize=11, color=YESIL, fontweight="bold")
ax.text(1950, 1.05, "iç dünya, toplumcu,\nmillî-dinî, modernist", ha="center", va="bottom", fontsize=9.5, color=SOLUK)
for yil in (1923, 1940, 1960):
    ax.plot([yil, yil], [-0.15, -1.3], color=CIZGI, lw=1, zorder=0)
    ax.text(yil, -1.4, str(yil), ha="center", va="top", fontsize=10.5, fontweight="bold")
kaydet(fig, __file__)
