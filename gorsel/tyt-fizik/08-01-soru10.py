import sys; sys.path.insert(0, "tools")
from cizim import *

# Aynı maddeden dik silindirler: K (r, 3h), L (2r, 2h), M (3r, h). Ölçekli: r = 0,5 birim, h = 1 birim.
fig, ax = sekil(6.0, 3.8)
ax.set_aspect("equal"); ax.axis("off")
ax.add_patch(patches.Rectangle((-0.4, -0.3), 10.4, 0.3, facecolor="#e6e1d6", edgecolor="none"))
e = 0.35  # elips oranı
for x, r, h, ad, rt, ht in ((0.3, 0.5, 3, "K", "r", "3h"), (2.6, 1.0, 2, "L", "2r", "2h"), (5.8, 1.5, 1, "M", "3r", "h")):
    cx = x + r
    ax.add_patch(patches.Rectangle((x, 0), 2 * r, h, facecolor=MAVI_ACIK, edgecolor="none"))
    ax.plot([x, x], [0, h], color=MAVI, lw=1.6); ax.plot([x + 2 * r, x + 2 * r], [0, h], color=MAVI, lw=1.6)
    ax.add_patch(patches.Arc((cx, 0), 2 * r, 2 * r * e, theta1=180, theta2=360, color=MAVI, lw=1.6))
    ax.add_patch(patches.Ellipse((cx, h), 2 * r, 2 * r * e, facecolor="#f4f8fe", edgecolor=MAVI, lw=1.6))
    ax.plot([cx, x + 2 * r], [h, h], color=SOLUK, lw=1.2); ax.plot(cx, h, "o", color=SOLUK, markersize=3)
    ax.text(cx + r / 2, h + r * e + 0.05, rt, ha="center", va="bottom", fontsize=12, color=YAZI)
    ax.annotate("", xy=(x + 2 * r + 0.2, 0), xytext=(x + 2 * r + 0.2, h), arrowprops=dict(arrowstyle="<->", color=SOLUK, lw=1.2))
    ax.text(x + 2 * r + 0.3, h / 2, ht, va="center", fontsize=12, color=SOLUK)
    ax.text(cx, -0.55, ad, ha="center", va="top", fontsize=14, fontweight="bold")
ax.set_xlim(-0.5, 10); ax.set_ylim(-1.3, 3.8)
kaydet(fig, __file__)
