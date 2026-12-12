import sys; sys.path.insert(0, "tools")
from cizim import *

# Cumhuriyet Dönemi romanında iki anlayışın etkili olduğu yıllar (ölçekli zaman şeridi)
fig, ax = sekil(6.4, 3.0)
ax.set_xlim(1922, 2003); ax.set_ylim(-2.4, 3.0); ax.axis("off")
ax.add_patch(patches.Rectangle((1930, 1.2), 50, 0.45, color=YESIL, lw=0))
ax.text(1955, 1.85, "Toplumcu gerçekçi roman", ha="center", va="bottom", fontsize=11.5, color=YESIL, fontweight="bold")
ax.add_patch(patches.Rectangle((1970, -0.35), 27, 0.45, color=MAVI, lw=0))
ax.annotate("", xy=(2002, -0.125), xytext=(1996, -0.125), arrowprops=dict(arrowstyle="-|>", color=MAVI, lw=2.2))
ax.text(1982, 0.3, "Modernist ve\npostmodernist roman", ha="left", va="bottom", fontsize=11.5, color=MAVI, fontweight="bold")
for yil in (1930, 1970, 1980):
    ax.plot([yil, yil], [1.65 if yil != 1970 else 0.1, -1.3], color=CIZGI, lw=1, zorder=0)
    ax.text(yil, -1.4, str(yil), ha="center", va="top", fontsize=10.5, fontweight="bold")
kaydet(fig, __file__)
