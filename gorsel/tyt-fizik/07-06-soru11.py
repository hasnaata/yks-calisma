import sys; sys.path.insert(0, "tools")
from cizim import *

# Soru 11: masadaki pusula (üstten), üstünden kuzey-güney doğrultusunda gerilmiş tel, akım güneyden kuzeye
fig, ax = sekil(4.4, 4.4); ax.axis("off"); ax.set_aspect("equal")
ax.add_patch(patches.Circle((0, 0), 1.25, facecolor="white", edgecolor=SOLUK, lw=1.6, zorder=1))
L, w = 1.0, 0.16
ax.add_patch(patches.Polygon([(0, L), (w, 0), (-w, 0)], color=KIRMIZI, zorder=2))
ax.add_patch(patches.Polygon([(0, -L), (w, 0), (-w, 0)], color=MAVI, zorder=2))
ax.text(-0.42, 0.7, "N", fontsize=11, color=KIRMIZI, zorder=3)
ax.plot([0.55, 0.55], [-2.3, 2.3], color=YAZI, lw=3.5, solid_capstyle="round", zorder=4)
ax.annotate("", xy=(0.55, 2.0), xytext=(0.55, 1.2), arrowprops=dict(arrowstyle="-|>", color=YAZI, lw=2.5, mutation_scale=20), zorder=5)
ax.text(0.8, 1.55, "i", fontsize=15, style="italic")
ax.text(0.8, -2.1, "tel (pusulanın\nhemen üstünde)", fontsize=11, color=YAZI, va="bottom")
# yönler
cx, cy = -2.4, 1.6
for dx, dy, s in ((0, 1, "Kuzey"), (0, -1, "Güney"), (1, 0, "Doğu"), (-1, 0, "Batı")):
    ax.annotate("", xy=(cx + 0.55 * dx, cy + 0.55 * dy), xytext=(cx, cy), arrowprops=dict(arrowstyle="-|>", color=SOLUK, lw=1.3, mutation_scale=11))
    ax.text(cx + 0.95 * dx, cy + 0.8 * dy, s, ha="center", va="center", fontsize=10.5, color=SOLUK)
ax.set_xlim(-3.7, 2.6); ax.set_ylim(-2.5, 2.6)
kaydet(fig, __file__)
