import sys; sys.path.insert(0, "tools")
from cizim import *

# Birbirine karışmayan üç sıvı: bal (altta), su, zeytinyağı (üstte)
fig, ax = sekil(4.6, 4.2)
ax.set_aspect("equal"); ax.axis("off")
x0, en = 0.5, 2.2
katmanlar = [(0, 1.1, "#e9b44c", "Bal"), (1.1, 2.4, MAVI_ACIK, "Su"), (2.4, 3.3, "#eadf8a", "Zeytinyağı")]
for (a, b, renk, ad) in katmanlar:
    ax.add_patch(patches.Rectangle((x0, a), en, b - a, facecolor=renk, edgecolor="none"))
    ax.plot([x0, x0 + en], [b, b], color=SOLUK, lw=1)
    ax.annotate(ad, xy=(x0 + en - 0.1, (a + b) / 2), xytext=(x0 + en + 0.6, (a + b) / 2), va="center", fontsize=13,
                arrowprops=dict(arrowstyle="-", color=SOLUK, lw=1))
ax.plot([x0, x0, x0 + en, x0 + en], [4.0, 0, 0, 4.0], color=SOLUK, lw=2)
ax.annotate("", xy=(-0.2, 0.2), xytext=(-0.2, 3.2), arrowprops=dict(arrowstyle="-|>", color=KIRMIZI, lw=1.6))
ax.text(-0.35, 1.7, "özkütle artar", rotation=90, ha="right", va="center", color=KIRMIZI, fontsize=12)
ax.set_xlim(-0.9, 5.2); ax.set_ylim(-0.2, 4.2)
kaydet(fig, __file__)
