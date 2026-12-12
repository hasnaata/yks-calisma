import sys; sys.path.insert(0, "tools")
from cizim import *

# Seci (düzyazıda iç kafiye): derse özel yazılmış iki cümle, kafiyeli sözcükler renkli
satirlar = [
    [("Gönül bağı ilim ile ", YAZI), ("bağlanır", MAVI), (",", YAZI)],
    [("cehalet ile ", YAZI), ("yağmalanır", MAVI), (";", YAZI)],
    [("edep ile kişinin kadri ", YAZI), ("artar", KIRMIZI), (",", YAZI)],
    [("kibir ile kıymeti ", YAZI), ("batar", KIRMIZI), (".", YAZI)],
]
fig, ax = sekil(6.0, 2.9)
ax.axis("off"); ax.set_xlim(0, 10); ax.set_ylim(1.8, 9.9)
ax.add_patch(patches.FancyBboxPatch((0.1, 2.0), 9.8, 7.7, boxstyle="round,pad=0.03,rounding_size=0.3", fc="#f7f5f0", ec=CIZGI))
fig.canvas.draw()
r = fig.canvas.get_renderer()
for i, parcalar in enumerate(satirlar):
    y = 8.3 - i * 1.75
    x = 0.6
    for metin, renk in parcalar:
        t = ax.text(x, y, metin, ha="left", va="center", fontsize=14, color=renk,
                    fontweight="bold" if renk != YAZI else "normal")
        bb = t.get_window_extent(renderer=r).transformed(ax.transData.inverted())
        x = bb.x1 + (0.18 if metin.endswith(' ') else 0)
ax.text(8.75, 7.45, "seci", ha="left", va="center", fontsize=11, color=MAVI)
ax.text(8.75, 3.95, "seci", ha="left", va="center", fontsize=11, color=KIRMIZI)
ax.plot([8.55, 8.55], [6.6, 8.3], color=MAVI, lw=1.5)
ax.plot([8.55, 8.55], [3.1, 4.8], color=KIRMIZI, lw=1.5)
kaydet(fig, __file__)
