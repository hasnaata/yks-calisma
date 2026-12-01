import sys; sys.path.insert(0, "tools")
from cizim import *

# U borusu: altta Z; sol kolda Z üzerinde 3h X; sağ kolda Z, sol ayrılma yüzeyinden h yukarı çıkar, üstünde 2h Y. Yüzeyler aynı seviyede.
fig, ax = sekil(5.0, 4.0); ax.set_aspect("equal"); ax.axis("off")
u = 4.0                       # h'nin çizim boyu
a, b, c, d = 0, 5, 13, 18
ic, y0 = 5, 10
ust = y0 + 3 * u + 4
ZR = "#d9d4ec"
ax.add_patch(patches.Polygon([(a, 0), (d, 0), (d, y0 + u), (c, y0 + u), (c, ic), (b, ic), (b, y0), (a, y0)], facecolor=ZR, edgecolor="none"))
ax.add_patch(patches.Rectangle((a, y0), b - a, 3 * u, facecolor=SARI_ACIK, edgecolor="none"))
ax.add_patch(patches.Rectangle((c, y0 + u), d - c, 2 * u, facecolor=YESIL_ACIK, edgecolor="none"))
ax.plot([a, a, d, d], [ust, 0, 0, ust], color=YAZI, lw=2.2)
ax.plot([b, b, c, c], [ust, ic, ic, ust], color=YAZI, lw=2.2)
ax.plot([a, b], [y0, y0], color=SOLUK, lw=1.2); ax.plot([c, d], [y0 + u, y0 + u], color=SOLUK, lw=1.2)
ax.plot([a, b], [y0 + 3 * u] * 2, color=SARI, lw=1.6); ax.plot([c, d], [y0 + 3 * u] * 2, color=YESIL, lw=1.6)
ax.text(b / 2, y0 + 1.5 * u, "X", ha="center", va="center", fontsize=14, fontweight="bold")
ax.text((c + d) / 2, y0 + 2 * u, "Y", ha="center", va="center", fontsize=14, fontweight="bold")
ax.text(9, 2.4, "Z", ha="center", va="center", fontsize=14, fontweight="bold")
for y in range(4):
    ax.plot([d + 0.6, d + 2.2], [y0 + y * u] * 2, color=SOLUK, lw=1)
for y in range(3):
    ax.text(d + 1.4, y0 + (y + 0.5) * u, "h", ha="center", va="center", fontsize=12)
for y in range(4):
    ax.plot([a - 2.2, a - 0.6], [y0 + y * u] * 2, color=SOLUK, lw=1)
for y in range(3):
    ax.text(a - 1.4, y0 + (y + 0.5) * u, "h", ha="center", va="center", fontsize=12)
ax.set_xlim(-3.5, 21.5); ax.set_ylim(-1, ust + 1)
kaydet(fig, __file__)
