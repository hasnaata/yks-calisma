import sys; sys.path.insert(0, "tools")
from cizim import *

# Soru 9: kareli düzlemde çukur ayna, T = (0,0), F = (4,0), M = (8,0), r = 8 birim.
# S = (8,−2) noktasından F'ye doğru gönderilen ışın aynaya kadar çizilir; yansıyan ışın çizilmez.
r, f = 8.0, 4.0
fig, ax = sekil(6.0, 3.6)
for x in range(-1, 10): ax.plot([x, x], [-3, 5], color=CIZGI, lw=0.6, zorder=0)
for y in range(-3, 6): ax.plot([-1, 9], [y, y], color=CIZGI, lw=0.6, zorder=0)
t = np.linspace(-0.42, 0.42, 100)
x = r - r * np.cos(t); y = r * np.sin(t)
ax.plot(x - 0.12, y, color=MAVI_ACIK, lw=6, solid_capstyle="butt")
ax.plot(x, y, color=MAVI, lw=3)
ax.plot([-1, 9], [0, 0], color=SOLUK, lw=1.2, ls=(0, (4, 3)))
ax.text(9.05, 0, "asal eksen", va="center", fontsize=10, color=SOLUK)

S = np.array([8.0, -2.0]); Fn = np.array([f, 0.0])
d = (Fn - S) / np.linalg.norm(Fn - S); w = S - np.array([r, 0.0]); b = np.dot(w, d); k = np.dot(w, w) - r * r
H = S + (-b + np.sqrt(b * b - k)) * d
ax.plot([S[0], H[0]], [S[1], H[1]], color=SARI, lw=2)
ax.annotate("", xy=S + 0.35 * (H - S), xytext=S + 0.25 * (H - S), arrowprops=dict(arrowstyle="-|>", color=SARI, lw=2, mutation_scale=15))
ax.plot(*S, "o", color=SARI, markersize=6); ax.text(S[0] + 0.15, S[1] - 0.15, "S", color=SARI, va="top", fontsize=12)

for xx, ad in ((0, "T"), (f, "F"), (r, "M")):
    nokta(ax, xx, 0, "")
    ax.text(xx + (-0.45 if ad == "T" else 0.15), -0.18, ad, ha="center" if ad == "T" else "left", va="top", fontsize=12,
            bbox=dict(facecolor="white", edgecolor="none", pad=0.2))
for (px, py), ad in (((8, 2), "K"), ((8, 4), "L"), ((6, 4), "N"), ((6, -2), "P"), ((2, -3), "R")):
    ax.plot(px, py, "o", color=KIRMIZI, markersize=6, zorder=5)
    ax.text(px + 0.15, py + 0.12, ad, color=KIRMIZI, fontsize=12, va="bottom", zorder=6,
            bbox=dict(facecolor="white", edgecolor="none", pad=0.2))
ax.set_xlim(-1.1, 10.6); ax.set_ylim(-3.3, 5.0); ax.set_aspect("equal"); ax.axis("off")
kaydet(fig, __file__)
