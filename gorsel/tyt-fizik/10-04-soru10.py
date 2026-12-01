import sys; sys.path.insert(0, "tools")
from cizim import *

# Soru 10: kareli düzlemde tümsek ayna, T = (0,0), F = (−3,0), M = (−6,0), r = 6 birim.
# Asal eksene paralel ışın y = 1 doğrultusunda sağdan gelir; yansıyan ışın çizilmez.
r, f = 6.0, 3.0
fig, ax = sekil(6.0, 3.0)
for x in range(-7, 8): ax.plot([x, x], [-2, 4], color=CIZGI, lw=0.6, zorder=0)
for y in range(-2, 5): ax.plot([-7, 7], [y, y], color=CIZGI, lw=0.6, zorder=0)
t = np.linspace(-0.45, 0.45, 100)
x = -r + r * np.cos(t); y = r * np.sin(t)
ax.plot(x - 0.12, y, color=MAVI_ACIK, lw=6, solid_capstyle="butt")
ax.plot(x, y, color=MAVI, lw=3)
ax.plot([-7, 7], [0, 0], color=SOLUK, lw=1.2, ls=(0, (4, 3)))
xh = -r + np.sqrt(r * r - 1)
ax.plot([7, xh], [1, 1], color=SARI, lw=2)
ax.annotate("", xy=(5.0, 1), xytext=(5.6, 1), arrowprops=dict(arrowstyle="-|>", color=SARI, lw=2, mutation_scale=15))
for xx, ad in ((0, "T"), (-f, "F"), (-r, "M")):
    nokta(ax, xx, 0, "")
    ax.text(xx + 0.15, -0.18, ad, ha="left", va="top", fontsize=12, bbox=dict(facecolor="white", edgecolor="none", pad=0.2))
for (px, py), ad in (((3, 1), "K"), ((3, 3), "L"), ((6, 1), "N"), ((6, 2), "P"), ((6, 3), "R")):
    ax.plot(px, py, "o", color=KIRMIZI, markersize=6, zorder=5)
    ax.text(px + 0.15, py + 0.12, ad, color=KIRMIZI, fontsize=12, va="bottom", zorder=6,
            bbox=dict(facecolor="white", edgecolor="none", pad=0.2))
ax.set_xlim(-7.1, 7.1); ax.set_ylim(-2.2, 4.1); ax.set_aspect("equal"); ax.axis("off")
kaydet(fig, __file__)
