import sys; sys.path.insert(0, "tools")
from cizim import *

# Taban yarıçapı r, yüksekliği 2r olan koni ve silindir; yarıçapı r olan küre. Hacimler 1 : 2 : 3.
R, E = 1.5, 0.35; H = 2 * R
fig, ax = sekil(6.4, 3.8); ax.set_aspect("equal"); ax.axis("off")
def taban(cx, y, on=True):
    ax.add_patch(patches.Arc((cx, y), 2 * R, 2 * E, theta1=180, theta2=360, color=MAVI, lw=1.8))
    ax.add_patch(patches.Arc((cx, y), 2 * R, 2 * E, theta1=0, theta2=180, color=MAVI, lw=1.3, ls="--" if on else "-"))
# koni
c1 = 0
ax.add_patch(patches.Polygon([(c1 - R, 0), (c1, H), (c1 + R, 0)], closed=True, facecolor=MAVI_ACIK, edgecolor="none"))
ax.plot([c1 - R, c1, c1 + R], [0, H, 0], color=MAVI, lw=1.8); taban(c1, 0)
# küre
c2 = 4.2
ax.add_patch(patches.Circle((c2, R), R, facecolor=MAVI_ACIK, edgecolor=MAVI, lw=1.8))
taban(c2, R)
# silindir
c3 = 8.4
ax.add_patch(patches.Rectangle((c3 - R, 0), 2 * R, H, facecolor=MAVI_ACIK, edgecolor="none"))
ax.plot([c3 - R, c3 - R], [0, H], color=MAVI, lw=1.8); ax.plot([c3 + R, c3 + R], [0, H], color=MAVI, lw=1.8)
taban(c3, 0); ax.add_patch(patches.Ellipse((c3, H), 2 * R, 2 * E, facecolor=MAVI_ACIK, edgecolor=MAVI, lw=1.8))
# ölçüler
for cx in (c1, c3):
    ax.plot([cx, cx + R], [0, 0], color=KIRMIZI, lw=1.6); ax.text(cx + R + 0.12, 0, "r", color=KIRMIZI, ha="left", va="center", fontsize=13)
    ax.annotate("", xy=(cx - R - 0.3, H), xytext=(cx - R - 0.3, 0), arrowprops=dict(arrowstyle="<->", color=SOLUK, lw=1.1))
    ax.text(cx - R - 0.4, H / 2, "2r", ha="right", va="center", fontsize=13, color=SOLUK)
ax.plot([c2, c2], [R, 2 * R], color=KIRMIZI, lw=1.6); ax.plot(c2, R, "o", color=KIRMIZI, markersize=4); ax.text(c2 - 0.12, 1.5 * R, "r", color=KIRMIZI, ha="right", va="center", fontsize=13)
for cx, ad, v in ((c1, "koni", "1"), (c2, "küre", "2"), (c3, "silindir", "3")):
    ax.text(cx, -0.75, ad, ha="center", va="top", fontsize=13)
    ax.text(cx, -1.35, "hacim payı: " + v, ha="center", va="top", fontsize=12, color=YESIL)
ax.set_xlim(-R - 1.3, c3 + R + 0.3); ax.set_ylim(-2.0, H + 0.5)
kaydet(fig, __file__)
