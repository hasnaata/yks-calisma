import sys; sys.path.insert(0, "tools")
from cizim import *

# Yatay düzlemde duran kutu, iki dinamometreyle zıt yönlerde çekiliyor: sağ 15 N, sol 9 N.
fig, ax = sekil(6.2, 2.6)
ax.set_aspect("equal"); ax.axis("off")
ax.add_patch(patches.Rectangle((-0.7, 0), 1.4, 1.1, facecolor=SARI_ACIK, edgecolor=SARI, lw=1.8, zorder=3))
ax.text(0, 0.55, "K", ha="center", va="center", fontsize=14)
ax.plot([-5, 5], [0, 0], color=SOLUK, lw=1.4)
for i in range(-50, 50, 3): ax.plot([i / 10, i / 10 - 0.2], [0, -0.2], color=CIZGI, lw=0.8)
def dinamometre(x0, yon, deger):
    # gövde
    x1 = x0 + yon * 1.6
    ax.plot([x0, x0 + yon * 0.4], [0.55, 0.55], color=YAZI, lw=1.6)
    lo, hi = sorted([x0 + yon * 0.4, x1])
    ax.add_patch(patches.FancyBboxPatch((lo, 0.35), hi - lo, 0.4, boxstyle="round,pad=0.02", facecolor=MAVI_ACIK, edgecolor=MAVI, lw=1.6))
    for j in range(1, 6): ax.plot([lo + j * (hi - lo) / 6] * 2, [0.42, 0.52], color=MAVI, lw=0.9)
    ax.annotate("", xy=(x1 + yon * 1.0, 0.55), xytext=(x1, 0.55), arrowprops=dict(arrowstyle="-|>", color=YAZI, lw=1.6, mutation_scale=14))
    ax.text((lo + hi) / 2, 0.95, f"{deger} N", ha="center", va="bottom", fontsize=12, color=MAVI)
dinamometre(0.7, 1, 15)
dinamometre(-0.7, -1, 9)
ax.set_xlim(-4.6, 4.6); ax.set_ylim(-0.4, 1.6)
kaydet(fig, __file__)
