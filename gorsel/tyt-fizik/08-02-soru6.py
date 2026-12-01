import sys; sys.path.insert(0, "tools")
from cizim import *

# U borusu: solda 20 cm yağ (d = 800), altta su (d = 1000). Sağ koldaki su yüzeyi ayrılma seviyesinden 16 cm yukarıda (ölçekli).
fig, ax = sekil(5.0, 4.0); ax.set_aspect("equal"); ax.axis("off")
a, b, c, d = 0, 5, 13, 18
ic, y0, ust = 5, 12, 38
ax.add_patch(patches.Polygon([(a, 0), (d, 0), (d, y0 + 16), (c, y0 + 16), (c, ic), (b, ic), (b, y0), (a, y0)], facecolor=MAVI_ACIK, edgecolor="none"))
ax.add_patch(patches.Rectangle((a, y0), b - a, 20, facecolor=SARI_ACIK, edgecolor="none"))
ax.plot([a, a, d, d], [ust, 0, 0, ust], color=YAZI, lw=2.2)
ax.plot([b, b, c, c], [ust, ic, ic, ust], color=YAZI, lw=2.2)
ax.plot([a, b], [y0 + 20, y0 + 20], color=SARI, lw=1.6); ax.plot([c, d], [y0 + 16, y0 + 16], color=MAVI, lw=1.6)
ax.plot([a - 1, d + 1], [y0, y0], ls="--", color=SOLUK, lw=1.2)
ax.text(b / 2, y0 + 10, "yağ", ha="center", va="center", fontsize=12, color=SARI)
ax.text(9, 2.4, "su", ha="center", va="center", fontsize=12, color=MAVI)
ax.annotate("", xy=(a - 1.8, y0), xytext=(a - 1.8, y0 + 20), arrowprops=dict(arrowstyle="<->", color=SOLUK, lw=1.2))
ax.text(a - 2.3, y0 + 10, "20 cm", ha="right", va="center", fontsize=11.5)
ax.annotate("", xy=(d + 1.8, y0), xytext=(d + 1.8, y0 + 16), arrowprops=dict(arrowstyle="<->", color=SOLUK, lw=1.2))
ax.text(d + 2.3, y0 + 8, "x", ha="left", va="center", fontsize=13, style="italic")
ax.set_xlim(-11, 24); ax.set_ylim(-1, 39)
kaydet(fig, __file__)
