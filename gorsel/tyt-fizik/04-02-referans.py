import sys; sys.path.insert(0, "tools")
from cizim import *

# Rafta duran 2 kg'lık vazo: zemine göre 1,8 m, masa üstüne göre 1,0 m yüksekte.
fig, ax = sekil(5.6, 4.4)
ax.set_aspect("equal"); ax.axis("off")
# zemin
ax.plot([-0.4, 3.6], [0, 0], color=SOLUK, lw=1.6)
for x in np.arange(-0.35, 3.6, 0.15):
    ax.plot([x, x - 0.1], [0, -0.1], color=CIZGI, lw=1)
# duvar ve raf
ax.plot([3.4, 3.4], [0, 2.4], color=SOLUK, lw=1.6)
ax.add_patch(patches.Rectangle((2.5, 1.74), 0.9, 0.06, facecolor=CIZGI, edgecolor=SOLUK))
# vazo
ax.add_patch(patches.Rectangle((2.8, 1.8), 0.28, 0.36, facecolor=SARI_ACIK, edgecolor=SARI, lw=1.6, zorder=4))
ax.text(2.94, 1.98, "2 kg", ha="center", va="center", fontsize=9, color=SARI, zorder=5)
# masa
ax.add_patch(patches.Rectangle((0.2, 0.74), 1.5, 0.06, facecolor=CIZGI, edgecolor=SOLUK))
for x in (0.3, 1.6): ax.plot([x, x], [0, 0.74], color=SOLUK, lw=2)
# yükseklik okları (vazonun tabanına göre)
def olcu(x, y0, y1, yazi, renk):
    ax.annotate("", xy=(x, y1), xytext=(x, y0), arrowprops=dict(arrowstyle="<->", color=renk, lw=1.5))
    ax.text(x + 0.07, (y0 + y1) / 2, yazi, color=renk, fontsize=11, va="center")
ax.plot([0.2, 2.8], [1.8, 1.8], ls=":", color=SOLUK, lw=1)
ax.plot([1.7, 2.3], [0.8, 0.8], ls=":", color=SOLUK, lw=1)
olcu(2.3, 0, 1.8, "1,8 m", MAVI)
olcu(1.0, 0.8, 1.8, "1,0 m", YESIL)
ax.text(0.95, 0.55, "masa", ha="center", color=SOLUK, fontsize=10)
ax.text(-0.35, 0.12, "zemin", color=SOLUK, fontsize=10)
ax.set_xlim(-0.45, 3.7); ax.set_ylim(-0.2, 2.45)
kaydet(fig, __file__)
