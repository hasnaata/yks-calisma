import sys; sys.path.insert(0, "tools")
from cizim import *

def toprak(ax, x, y):
    for i, w in enumerate((0.45, 0.3, 0.15)):
        ax.plot([x - w, x + w], [y - 0.13 * i, y - 0.13 * i], color=YAZI, lw=2)

def panel(ax, x, isaret, renk, dolgu, ok_asagi, yazi):
    r = 0.7; cy = 2.6
    ax.add_patch(patches.Circle((x, cy), r, facecolor=dolgu, edgecolor=renk, lw=2))
    for t in np.radians(np.linspace(-45, 225, 8)):
        ax.text(x + (r + 0.2) * np.cos(t), cy + (r + 0.2) * np.sin(t), isaret, ha="center", va="center", color=renk, fontsize=12, fontweight="bold")
    # tel: kürenin altından toprağa
    ax.plot([x, x], [cy - r, 0.35], color=YAZI, lw=1.6)
    toprak(ax, x, 0.35)
    # elektron oku telin yanında
    y1, y2 = (1.6, 0.75) if ok_asagi else (0.75, 1.6)
    ax.annotate("", xy=(x + 0.4, y2), xytext=(x + 0.4, y1), arrowprops=dict(arrowstyle="-|>", color=MAVI, lw=2, mutation_scale=15))
    ax.text(x + 0.62, 1.18, "e⁻", fontsize=13, color=MAVI, va="center")
    ax.text(x, -0.25, yazi, ha="center", va="top", fontsize=11.5)

fig, ax = sekil(6.0, 3.8)
ax.axis("off"); ax.set_aspect("equal")
panel(ax, 1.3, "−", MAVI, MAVI_ACIK, True, "Negatif cisim:\nelektronlar\ntoprağa gider")
panel(ax, 4.7, "+", KIRMIZI, KIRMIZI_ACIK, False, "Pozitif cisim:\ntopraktan\nelektron gelir")
ax.set_xlim(0.0, 6.1); ax.set_ylim(-1.5, 3.4)
kaydet(fig, __file__)
