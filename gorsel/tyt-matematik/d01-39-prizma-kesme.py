import sys; sys.path.insert(0, "tools")
from cizim import *

# Deneme 1, Soru 39: 8 × 6 × 5 dikdörtgenler prizması, taban köşegeninden geçen dik düzlemle iki eş parçaya kesilir.
# Eğik izdüşüm: derinlik ayrıtı yarı boyda, 35° eğik çizilir (genişlik 8 ve yükseklik 5 gerçek ölçekte).
a, b, h = 8.0, 6.0, 5.0
k = 0.5 * b * np.array([np.cos(np.radians(35)), np.sin(np.radians(35))])
P = lambda x, y, z: np.array([x, z]) + y / b * k
A, B, C, D = P(0, 0, 0), P(a, 0, 0), P(a, b, 0), P(0, b, 0)
E, F, G, H_ = P(0, 0, h), P(a, 0, h), P(a, b, h), P(0, b, h)
fig, ax = sekil(5.2, 4.2)
ax.set_aspect("equal"); ax.axis("off")
cizgi = lambda X, Y, **kw: ax.plot(*zip(X, Y), **({"color": YAZI} | kw))
for X, Y in ((A, B), (B, C), (E, F), (F, G), (G, H_), (H_, E), (A, E), (B, F), (C, G)): cizgi(X, Y)
for X, Y in ((A, D), (D, C), (D, H_)): cizgi(X, Y, ls="--", lw=1.3, color=SOLUK)
ax.add_patch(patches.Polygon([A, C, G, E], closed=True, facecolor=KIRMIZI_ACIK, edgecolor="none", alpha=0.8, zorder=0))
cizgi(A, C, color=KIRMIZI, lw=1.8, ls="--"); cizgi(E, G, color=KIRMIZI, lw=1.8)
ax.text((A[0] + B[0]) / 2, -0.35, "8 cm", ha="center", va="top")
ax.text((B[0] + C[0]) / 2 + 0.3, (B[1] + C[1]) / 2 - 0.1, "6 cm", ha="left", va="center")
ax.text(-0.25, h / 2, "5 cm", ha="right", va="center")
ax.set_xlim(-1.8, a + k[0] + 1.6); ax.set_ylim(-1.0, h + k[1] + 0.5)
kaydet(fig, __file__)
