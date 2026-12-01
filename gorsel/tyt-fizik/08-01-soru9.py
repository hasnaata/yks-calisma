import sys; sys.path.insert(0, "tools")
from cizim import *

# Zemindeki X kutusunun üzerine Y kutusu üç farklı yüzeyi üzerine konuyor. Eğik izdüşüm.
K = 0.5 * np.cos(np.radians(40)), 0.5 * np.sin(np.radians(40))

def kutu(ax, x, y, w, d, h, renk, ad):
    dx, dy = d * K[0], d * K[1]
    on = [(x, y), (x + w, y), (x + w, y + h), (x, y + h)]
    ust = [(x, y + h), (x + w, y + h), (x + w + dx, y + h + dy), (x + dx, y + h + dy)]
    yan = [(x + w, y), (x + w + dx, y + dy), (x + w + dx, y + h + dy), (x + w, y + h)]
    a, b, c = renk
    for p, r in ((on, a), (ust, b), (yan, c)):
        ax.add_patch(patches.Polygon(p, closed=True, facecolor=r, edgecolor=YAZI, lw=1.2))
    ax.text(x + w / 2, y + h / 2, ad, ha="center", va="center", fontsize=14, fontweight="bold")

XR = (YESIL_ACIK, "#f3fbf6", "#bfe3cc"); YR = (KIRMIZI_ACIK, "#fdf5f4", "#f2c9c4")
fig, ax = sekil(6.2, 3.4)
ax.set_aspect("equal"); ax.axis("off")
ax.add_patch(patches.Rectangle((-1, -0.8), 41, 0.8, facecolor="#e6e1d6", edgecolor="none"))
for i, x in enumerate((0, 13.5, 27)):
    kutu(ax, x, 0, 9, 6, 4, XR, "X")
    if i == 0: kutu(ax, x + 2.5, 4, 4, 2, 7, YR, "Y")
    if i == 1: kutu(ax, x + 0.5, 4, 7, 4, 2, YR, "Y")
    if i == 2: kutu(ax, x + 0.5, 4, 7, 2, 4, YR, "Y")
    ax.text(x + 4.5, -1.6, ["I", "II", "III"][i], ha="center", va="top", fontsize=14, fontweight="bold")
ax.set_xlim(-1.5, 40); ax.set_ylim(-3.6, 13)
kaydet(fig, __file__)
