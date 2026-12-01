import sys; sys.path.insert(0, "tools")
from cizim import *

# U borusu: solda 10 cm zeytinyağı (d = 800 kg/m³), altta su. Ayrılma yüzeyi seviyesinde K ve L basınçları eşit.
# Birim: cm. Sağ koldaki su, ayrılma yüzeyinden 8 cm yukarıda.
fig, ax = sekil(5.0, 4.0); ax.set_aspect("equal"); ax.axis("off")
a, b, c, d = 0, 4, 12, 16     # sol kol [a,b], sağ kol [c,d]
taban, ic = 0, 4              # dış taban, iç taban (boru kalınlığı 4)
y0 = 10                       # ayrılma yüzeyi
ust = 26
# su: alt boru + sol kolda y0'a kadar + sağ kolda y0+8'e kadar
ax.add_patch(patches.Polygon([(a, taban), (d, taban), (d, y0 + 8), (c, y0 + 8), (c, ic), (b, ic), (b, y0), (a, y0)], facecolor=MAVI_ACIK, edgecolor="none"))
ax.add_patch(patches.Rectangle((a, y0), b - a, 10, facecolor=SARI_ACIK, edgecolor="none"))
ax.plot([a, a, d, d], [ust, taban, taban, ust], color=YAZI, lw=2.2)
ax.plot([b, b, c, c], [ust, ic, ic, ust], color=YAZI, lw=2.2)
ax.plot([a, b], [y0 + 10, y0 + 10], color=SARI, lw=1.6); ax.plot([c, d], [y0 + 8, y0 + 8], color=MAVI, lw=1.6)
ax.plot([a - 1, d + 1], [y0, y0], ls="--", color=SOLUK, lw=1.2)
for x, ad in ((b / 2, "K"), ((c + d) / 2, "L")):
    ax.plot(x, y0, "o", color=KIRMIZI, markersize=7, zorder=5)
    ax.text(x + 0.5, y0 - 0.4, ad, color=KIRMIZI, fontsize=13, fontweight="bold", va="top")
ax.text(b / 2, y0 + 5, "yağ", ha="center", va="center", fontsize=12, color=SARI)
ax.text(8, 2, "su", ha="center", va="center", fontsize=12, color=MAVI)
ax.annotate("", xy=(a - 1.6, y0), xytext=(a - 1.6, y0 + 10), arrowprops=dict(arrowstyle="<->", color=SOLUK, lw=1.2))
ax.text(a - 2.0, y0 + 5, "10 cm", ha="right", va="center", fontsize=11.5)
ax.annotate("", xy=(d + 1.6, y0), xytext=(d + 1.6, y0 + 8), arrowprops=dict(arrowstyle="<->", color=SOLUK, lw=1.2))
ax.text(d + 2.0, y0 + 4, "8 cm", ha="left", va="center", fontsize=11.5)
ax.set_xlim(-9, 24); ax.set_ylim(-1, 27)
kaydet(fig, __file__)
