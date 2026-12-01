import sys; sys.path.insert(0, "tools")
from cizim import *

# Aynı tuğla (20 cm x 10 cm x 5 cm) üç konumda; taban yüzeyi koyu renkli. Ölçekli, eğik izdüşüm.
K = 0.5 * np.cos(np.radians(40)), 0.5 * np.sin(np.radians(40))

def kutu(ax, x, w, d, h, etiket=None):
    dx, dy = d * K[0], d * K[1]
    on = [(x, 0), (x + w, 0), (x + w, h), (x, h)]
    ust = [(x, h), (x + w, h), (x + w + dx, h + dy), (x + dx, h + dy)]
    yan = [(x + w, 0), (x + w + dx, dy), (x + w + dx, h + dy), (x + w, h)]
    for p, r in ((on, "#c98a6b"), (ust, "#e4b59c"), (yan, "#a96a4f")):
        ax.add_patch(patches.Polygon(p, closed=True, facecolor=r, edgecolor=YAZI, lw=1.2))
    taban = [(x, 0), (x + w, 0), (x + w + dx, dy), (x + dx, dy)]
    ax.add_patch(patches.Polygon(taban, closed=True, facecolor="none", edgecolor=MAVI, lw=2.4, ls="--"))
    if etiket:
        a, b, c = etiket
        ax.text(x + w / 2, -1.6, a, ha="center", va="top", fontsize=12, color=YAZI)
        ax.text(x - 0.6, h / 2, b, ha="right", va="center", fontsize=12, color=YAZI)
        ax.text(x + w + dx / 2 + 1.5, h + dy / 2 + 0.5, c, ha="left", va="center", fontsize=12, color=YAZI)

fig, ax = sekil(6.4, 3.6)
ax.set_aspect("equal"); ax.axis("off")
ax.add_patch(patches.Rectangle((-2, -1.0), 80, 1.0, facecolor="#e6e1d6", edgecolor="none"))
kutu(ax, 0, 20, 10, 5, ("20", "5", "10"))
kutu(ax, 31, 20, 5, 10, ("20", "10", "5"))
kutu(ax, 62, 10, 5, 20, ("10", "20", "5"))
for x, ad, s in ((10, "I", "S = 200 cm²"), (41, "II", "S = 100 cm²"), (67, "III", "S = 50 cm²")):
    ax.text(x, -4.4, ad, ha="center", va="top", fontsize=14, fontweight="bold")
    ax.text(x, -7.0, s, ha="center", va="top", fontsize=12, color=MAVI)
ax.set_xlim(-3, 78); ax.set_ylim(-9.5, 23)
kaydet(fig, __file__)
