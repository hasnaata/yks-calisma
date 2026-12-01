import sys; sys.path.insert(0, "tools")
from cizim import *

# Örnek: X'te akım sayfadan dışarı, Y'de sayfaya doğru; O orta noktada iki alan aynı yönde
def tel_simge(ax, x, y, disari=True, r=0.3):
    ax.add_patch(patches.Circle((x, y), r, facecolor="white", edgecolor=YAZI, lw=2, zorder=5))
    if disari: ax.plot(x, y, "o", color=YAZI, markersize=5, zorder=6)
    else:
        d = r / np.sqrt(2)
        ax.plot([x - d, x + d], [y - d, y + d], color=YAZI, lw=2, zorder=6); ax.plot([x - d, x + d], [y + d, y - d], color=YAZI, lw=2, zorder=6)

fig, ax = sekil(5.6, 3.2); ax.axis("off"); ax.set_aspect("equal")
tel_simge(ax, 0, 0, True); tel_simge(ax, 6, 0, False)
ax.text(0, -0.75, "X", ha="center", fontsize=14); ax.text(0, 0.55, "i", ha="center", fontsize=14, style="italic")
ax.text(6, -0.75, "Y", ha="center", fontsize=14); ax.text(6, 0.55, "i", ha="center", fontsize=14, style="italic")
nokta(ax, 3, 0, "")
ax.text(3.0, -0.6, "O", ha="center", fontsize=14)
for x0, x1, yy in ((0.35, 2.9, -0.25), (3.1, 5.65, -0.25)):
    ax.annotate("", xy=(x1, yy - 0.9), xytext=(x0, yy - 0.9), arrowprops=dict(arrowstyle="<->", color=SOLUK, lw=1.2))
    ax.text((x0 + x1) / 2, yy - 1.3, "d", ha="center", fontsize=13, color=SOLUK)
ax.annotate("", xy=(2.75, 1.6), xytext=(2.75, 0.05), arrowprops=dict(arrowstyle="-|>", color=MAVI, lw=2.2, mutation_scale=16))
ax.annotate("", xy=(3.25, 1.6), xytext=(3.25, 0.05), arrowprops=dict(arrowstyle="-|>", color=YESIL, lw=2.2, mutation_scale=16))
ax.text(2.6, 1.25, r"$B_X$", ha="right", fontsize=13, color=MAVI)
ax.text(3.4, 1.25, r"$B_Y$", ha="left", fontsize=13, color=YESIL)
ax.set_xlim(-0.8, 6.8); ax.set_ylim(-1.8, 2.0)
kaydet(fig, __file__)
