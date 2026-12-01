import sys; sys.path.insert(0, "tools")
from cizim import *

# Soru 6: kareli düzlemde ince kenarlı mercek; O = (0,0), F = (±2, 0), 2F = (±4, 0).
# S = (−4, −1) noktasından F(−2, 0) üzerinden geçen ışın merceğe (0, 1) noktasında ulaşır; kırılan ışın çizilmez.
fig, ax = sekil(6.0, 3.4)
for x in range(-5, 6): ax.plot([x, x], [-2, 4], color=CIZGI, lw=0.6, zorder=0)
for y in range(-2, 5): ax.plot([-5, 5], [y, y], color=CIZGI, lw=0.6, zorder=0)
H = 2.0; yy = np.linspace(-H, H, 80); w = 0.3 * (1 - (yy / H) ** 2) + 0.03
ax.fill(np.r_[w, -w[::-1]], np.r_[yy, yy[::-1]], color=MAVI_ACIK, ec=MAVI, lw=1.8, zorder=2)
ax.plot([-5, 5], [0, 0], color=SOLUK, lw=1.2, ls=(0, (4, 3)), zorder=1)
S = np.array([-4.0, -1.0]); Hn = np.array([0.0, 1.0])
ax.plot([S[0], Hn[0]], [S[1], Hn[1]], color=SARI, lw=2, zorder=3)
ax.annotate("", xy=S + 0.35 * (Hn - S), xytext=S + 0.25 * (Hn - S), arrowprops=dict(arrowstyle="-|>", color=SARI, lw=2, mutation_scale=15), zorder=4)
ax.plot(*S, "o", color=SARI, markersize=6, zorder=5); ax.text(S[0] - 0.15, S[1] - 0.12, "S", color=SARI, ha="right", va="top", fontsize=12)
for x, ad in ((-4, "2F"), (-2, "F"), (2, "F"), (4, "2F")):
    ax.plot(x, 0, "o", color=YAZI, markersize=5, zorder=5)
    ax.text(x + (0.1 if x < 4 else -0.1), -0.15, ad, ha="left" if x < 4 else "right", va="top", fontsize=11, bbox=dict(facecolor="white", edgecolor="none", pad=0.1), zorder=6)
ax.text(0.4, -0.15, "O", ha="left", va="top", fontsize=11, color=MAVI, bbox=dict(facecolor="white", edgecolor="none", pad=0.1), zorder=6)
for (px, py), ad in (((4, 3), "K"), ((4, 2), "L"), ((4, 1), "N"), ((4, -1), "R"), ((4, -2), "P")):
    ax.plot(px, py, "o", color=KIRMIZI, markersize=6, zorder=5)
    ax.text(px + 0.15, py + 0.1, ad, color=KIRMIZI, fontsize=12, va="bottom", zorder=6, bbox=dict(facecolor="white", edgecolor="none", pad=0.1))
ax.set_xlim(-5.2, 5.4); ax.set_ylim(-2.2, 4.2); ax.set_aspect("equal"); ax.axis("off")
kaydet(fig, __file__)
