import sys; sys.path.insert(0, "tools")
from cizim import *

# Silindirin açınımı: yanal yüz 2πr x h dikdörtgen, iki eş daire taban.
r, W, H = 0.8, 2 * np.pi * 0.8, 2.6
fig, ax = sekil(5.6, 5.2); ax.set_aspect("equal"); ax.axis("off")
ax.add_patch(patches.Rectangle((0, 0), W, H, facecolor=MAVI_ACIK, edgecolor=MAVI, lw=2))
for yc in (H + r, -r):
    ax.add_patch(patches.Circle((W / 2, yc), r, facecolor=YESIL_ACIK, edgecolor=YESIL, lw=2))
    ax.plot([W / 2, W / 2 + r], [yc, yc], color=YESIL, lw=1.6); ax.plot(W / 2, yc, "o", color=YESIL, ms=4)
    ax.text(W / 2 + r / 2, yc + 0.05, "r", ha="center", va="bottom", fontsize=13, color=YESIL)
ax.text(W / 2, H / 2 + 0.25, "yanal yüz", ha="center", va="center", fontsize=13, color=MAVI)
ax.text(W / 2, H / 2 - 0.3, "alanı 2πr · h", ha="center", va="center", fontsize=13, color=MAVI)
ax.annotate("", xy=(W, -0.25 - 2 * r - 0.1), xytext=(0, -0.25 - 2 * r - 0.1), arrowprops=dict(arrowstyle="<->", color=YAZI, lw=1.2))
ax.text(W / 2, -2 * r - 0.5, "2πr (taban çevresi)", ha="center", va="top", fontsize=12.5)
ax.annotate("", xy=(W + 0.3, H), xytext=(W + 0.3, 0), arrowprops=dict(arrowstyle="<->", color=YAZI, lw=1.2))
ax.text(W + 0.45, H / 2, "h", ha="left", va="center", fontsize=14)
ax.set_xlim(-0.3, W + 1.0); ax.set_ylim(-2 * r - 1.0, H + 2 * r + 0.2)
kaydet(fig, __file__)
