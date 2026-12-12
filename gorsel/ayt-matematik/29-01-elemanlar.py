import sys; sys.path.insert(0, "tools")
from cizim import *

# Dik dairesel silindirin elemanları: tabanlar, eksen, yükseklik, yarıçap, ana doğru.
R, E, H = 1.7, 0.5, 3.6

def silindir(ax, cx, r, e, h, dolgu=MAVI_ACIK):
    ax.add_patch(patches.Ellipse((cx, h), 2 * r, 2 * e, facecolor=dolgu, edgecolor=YAZI, lw=1.8, zorder=2))
    ax.add_patch(patches.Arc((cx, 0), 2 * r, 2 * e, theta1=180, theta2=360, color=YAZI, lw=1.8))
    ax.add_patch(patches.Arc((cx, 0), 2 * r, 2 * e, theta1=0, theta2=180, color=SOLUK, lw=1.3, ls="--"))
    ax.plot([cx - r, cx - r], [0, h], color=YAZI, lw=1.8); ax.plot([cx + r, cx + r], [0, h], color=YAZI, lw=1.8)

fig, ax = sekil(5.6, 4.6); ax.set_aspect("equal"); ax.axis("off")
silindir(ax, 0, R, E, H)
# eksen
ax.plot([0, 0], [-0.0, H], color=MAVI, lw=1.4, ls="--", zorder=3)
ax.plot([0, 0], [H, H + 0.7], color=MAVI, lw=1.4, ls="--"); ax.plot([0, 0], [-0.7, 0], color=MAVI, lw=1.4, ls="--")
nokta(ax, 0, 0, "", renk=YAZI); nokta(ax, 0, H, "", renk=YAZI)
ax.text(-0.12, -0.05, "O₁", ha="right", va="top", fontsize=13)
ax.text(-0.12, H + 0.05, "O₂", ha="right", va="bottom", fontsize=13)
ax.text(0.1, H + 0.75, "eksen", color=MAVI, fontsize=12, va="center")
# yarıçap
ax.plot([0, R], [H, H], color=KIRMIZI, lw=2, zorder=4); ax.text(R / 2, H + 0.08, "r", color=KIRMIZI, ha="center", va="bottom", fontsize=14)
# yükseklik
ax.annotate("", xy=(-R - 0.45, H), xytext=(-R - 0.45, 0), arrowprops=dict(arrowstyle="<->", color=YAZI, lw=1.3))
ax.text(-R - 0.6, H / 2, "h", ha="right", va="center", fontsize=14)
# ana doğru (ön yüzde)
t = np.radians(300); x0 = R * np.cos(t); y0 = E * np.sin(t)
ax.plot([x0, x0], [y0, y0 + H], color=YESIL, lw=2.4, zorder=4)
ax.annotate("ana doğru", xy=(x0, y0 + H * 0.45), xytext=(R + 0.5, H * 0.45), color=YESIL, fontsize=12, va="center",
            arrowprops=dict(arrowstyle="-", color=YESIL, lw=1))
ax.text(R + 0.5, H + 0.05, "üst taban", fontsize=12, va="center", color=SOLUK)
ax.text(R + 0.5, -0.05, "alt taban", fontsize=12, va="center", color=SOLUK)
ax.set_xlim(-R - 1.2, R + 2.6); ax.set_ylim(-0.9, H + 1.1)
kaydet(fig, __file__)
