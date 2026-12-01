import sys; sys.path.insert(0, "tools")
from cizim import *

# Akım makarası (bobin): içeride düzgün alan sola; dışarıda alan N'den S'ye. Ön sarımlarda akım yukarı.
fig, ax = sekil(6.0, 4.2); ax.axis("off"); ax.set_aspect("equal")
h, x0, p, n = 1.0, 1.0, 0.5, 9
ax.add_patch(patches.Rectangle((x0 - 0.1, -h * 0.82), n * p + 0.2, 1.64 * h, facecolor=SARI_ACIK, edgecolor="none", zorder=0))
for k in range(n):
    x = x0 + k * p
    ax.plot([x + p / 2, x + p], [h, -h], color=SOLUK, lw=1.4, ls=(0, (3, 2.5)), zorder=1)    # arka (kesikli)
    ax.plot([x, x + p / 2], [-h, h], color=YAZI, lw=2.2, zorder=4)                           # ön
    if k in (1, 4, 7):
        mx, my = x + p / 4, 0.55
        ax.annotate("", xy=(mx + p / 4 * 0.5, my + 0.45), xytext=(mx, my), arrowprops=dict(arrowstyle="-|>", color=KIRMIZI, lw=1.6, mutation_scale=12), zorder=6)
xs = x0 + n * p
# içeride düzgün alan (sola)
for y in (-0.45, 0.0, 0.45):
    ax.annotate("", xy=(x0 + 0.3, y), xytext=(xs - 0.3, y), arrowprops=dict(arrowstyle="-|>", color=MAVI, lw=1.8, mutation_scale=14), zorder=3)
ax.text((x0 + xs) / 2 - 0.05, 0.13, "B", color=MAVI, fontsize=13, ha="center", va="bottom", fontweight="bold", zorder=7,
        bbox=dict(facecolor=SARI_ACIK, edgecolor="none", pad=1))
# dışarıdaki alan çizgileri: soldan (N) çıkıp sağa (S) gider
t = np.linspace(0, np.pi, 120)
cx = (x0 + xs) / 2; rx = (xs - x0) / 2 + 0.7
for s in (1, -1):
    for y0, a in ((0.3, 1.8), (0.65, 2.6)):
        X = np.r_[x0 - 0.05, cx - rx * np.cos(t), xs + 0.05]; Y = s * np.r_[y0, y0 + (a - y0) * np.sin(t), y0]
        ax.plot(X, Y, color=MAVI, lw=1.3, alpha=0.9, zorder=2)
        j = 60
        ax.annotate("", xy=(X[j + 3], Y[j + 3]), xytext=(X[j], Y[j]), arrowprops=dict(arrowstyle="-|>", color=MAVI, lw=1.3, mutation_scale=12))
ax.text(x0 - 0.42, 0, "N", fontsize=16, ha="center", va="center", fontweight="bold")
ax.text(xs + 0.42, 0, "S", fontsize=16, ha="center", va="center", fontweight="bold")
ax.text(x0 + 1.2 * p, h + 0.22, "i", color=KIRMIZI, fontsize=14, style="italic")
ax.set_xlim(-0.2, xs + 1.2); ax.set_ylim(-2.8, 2.8)
kaydet(fig, __file__)
