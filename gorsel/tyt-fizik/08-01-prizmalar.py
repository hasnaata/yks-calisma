import sys; sys.path.insert(0, "tools")
from cizim import *

# Aynı maddeden düzgün prizmalar (önden görünüş): basınç yalnızca yüksekliğe bağlı.
fig, ax = sekil(6.0, 3.4)
ax.set_aspect("equal"); ax.axis("off")
ax.add_patch(patches.Rectangle((-0.5, -0.35), 12.2, 0.35, facecolor="#e6e1d6", edgecolor="none"))
for x, w, h, ad, p in ((0.4, 1.2, 1.5, "K", "P"), (3.2, 1.2, 3.0, "L", "2P"), (6.0, 5.0, 3.0, "M", "2P")):
    ax.add_patch(patches.Rectangle((x, 0), w, h, facecolor=MAVI_ACIK, edgecolor=MAVI, lw=1.6))
    ax.text(x + w / 2, h + 0.3, ad, ha="center", va="bottom", fontsize=14, fontweight="bold")
    ax.text(x + w / 2, -0.55, p, ha="center", va="top", fontsize=13, color=KIRMIZI)
    ax.annotate("", xy=(x + w + 0.25, 0), xytext=(x + w + 0.25, h), arrowprops=dict(arrowstyle="<->", color=SOLUK, lw=1.2))
    ax.text(x + w + 0.4, h / 2, "h" if h < 2 else "2h", va="center", fontsize=12, color=SOLUK)
ax.set_xlim(-0.6, 12); ax.set_ylim(-1.5, 4.0)
kaydet(fig, __file__)
