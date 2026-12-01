import sys; sys.path.insert(0, "tools")
from cizim import *

# Soru 8: kareli düzlemde kalın kenarlı mercek; O = (0,0), F = (±3, 0), 2F = (±6, 0).
# Asal eksene paralel ışın y = 1 yüksekliğinde merceğe gelir; kırılan ışın çizilmez.
fig, ax = sekil(6.2, 3.6)
for x in range(-7, 8): ax.plot([x, x], [-2, 6], color=CIZGI, lw=0.6, zorder=0)
for y in range(-2, 7): ax.plot([-7, 7], [y, y], color=CIZGI, lw=0.6, zorder=0)
H = 2.0; yy = np.linspace(-H, H, 80); w = 0.06 + 0.32 * (yy / H) ** 2
ax.fill(np.r_[w, -w[::-1]], np.r_[yy, yy[::-1]], color=MAVI_ACIK, ec=MAVI, lw=1.8, zorder=2)
ax.plot([-7, 7], [0, 0], color=SOLUK, lw=1.2, ls=(0, (4, 3)), zorder=1)
ax.plot([-7, 0], [1, 1], color=SARI, lw=2, zorder=3)
ax.annotate("", xy=(-4.6, 1), xytext=(-5.2, 1), arrowprops=dict(arrowstyle="-|>", color=SARI, lw=2, mutation_scale=15), zorder=4)
for x, ad in ((-6, "2F"), (-3, "F"), (3, "F"), (6, "2F")):
    ax.plot(x, 0, "o", color=YAZI, markersize=5, zorder=5)
    ax.text(x + (0.1 if x < 6 else -0.1), -0.15, ad, ha="left" if x < 6 else "right", va="top", fontsize=11,
            bbox=dict(facecolor="white", edgecolor="none", pad=0.1), zorder=6)
ax.text(0.45, -0.15, "O", ha="left", va="top", fontsize=11, color=MAVI, bbox=dict(facecolor="white", edgecolor="none", pad=0.1), zorder=6)
for (px, py), ad in (((6, 5), "R"), ((6, 3), "K"), ((6, 2), "L"), ((6, 1), "N"), ((6, -1), "P")):
    ax.plot(px, py, "o", color=KIRMIZI, markersize=6, zorder=5)
    ax.text(px + 0.15, py + 0.1, ad, color=KIRMIZI, fontsize=12, va="bottom", zorder=6, bbox=dict(facecolor="white", edgecolor="none", pad=0.1))
ax.set_xlim(-7.2, 7.4); ax.set_ylim(-2.2, 6.2); ax.set_aspect("equal"); ax.axis("off")
kaydet(fig, __file__)
