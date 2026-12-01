import sys; sys.path.insert(0, "tools")
from cizim import *

# İki bölmeli kap: alt bölme kesit alanı 2S, yükseklik h; üst bölme kesit alanı S, yükseklik h. Kap boş; musluk sabit debili.
fig, ax = sekil(4.0, 3.6); ax.set_aspect("equal"); ax.axis("off")
w2, w1, h = 4.0, 2.0, 2.0
x1 = (w2 - w1) / 2
ax.plot([x1, x1, 0, 0, w2, w2, x1 + w1, x1 + w1], [2 * h, h, h, 0, 0, h, h, 2 * h], color=YAZI, lw=2.2)
ax.plot([x1, x1 + w1], [2 * h, 2 * h], ls=":", color=SOLUK, lw=1)
# musluk
ax.plot([w2 / 2 - 1.6, w2 / 2 + 0.25, w2 / 2 + 0.25], [2 * h + 1.0, 2 * h + 1.0, 2 * h + 0.75], color=YAZI, lw=4, solid_capstyle="butt")
ax.plot([w2 / 2 + 0.25, w2 / 2 + 0.25], [2 * h + 0.7, h * 0 + 0.05], color=MAVI, lw=2, ls=(0, (4, 3)))
ax.text(w2 - 0.3, h / 2, "2S", ha="right", va="center", fontsize=12)
ax.text(x1 + w1 - 0.2, 1.5 * h, "S", ha="right", va="center", fontsize=12)
for y0, y1 in ((0, h), (h, 2 * h)):
    ax.annotate("", xy=(w2 + 0.4, y0), xytext=(w2 + 0.4, y1), arrowprops=dict(arrowstyle="<->", color=SOLUK, lw=1.2))
    ax.text(w2 + 0.6, (y0 + y1) / 2, "h", ha="left", va="center", fontsize=13)
ax.plot([w2 + 0.2, w2 + 0.6], [h, h], color=SOLUK, lw=1)
ax.set_xlim(-0.3, w2 + 1.2); ax.set_ylim(-0.3, 2 * h + 1.3)
kaydet(fig, __file__)
