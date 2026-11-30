import sys; sys.path.insert(0, "tools")
from cizim import *

# Deneme 8, Soru 40: küp ABCDEFGH, kenar 4. ACF üçgeni (yüz köşegenleri, kenar 4√2) eşkenar; alan 8√3.
k = 0.55 * np.array([np.cos(np.radians(35)), np.sin(np.radians(35))])
P = lambda x, y, z: np.array([x, z]) + y * k
a = 4.0
A, B, C, D = P(0, 0, 0), P(a, 0, 0), P(a, a, 0), P(0, a, 0)
E, F, G, H = P(0, 0, a), P(a, 0, a), P(a, a, a), P(0, a, a)
fig, ax = sekil(4.6, 4.4)
ax.set_aspect("equal"); ax.axis("off")
ax.add_patch(patches.Polygon([A, C, F], closed=True, facecolor=SARI_ACIK, edgecolor="none", alpha=0.9, zorder=1))   # kenarlar ayrı çizilir; AC (alt yüzde, görünmez) kesikli
g = lambda X, Y, **kw: ax.plot(*zip(X, Y), **({"color": YAZI, "lw": 2.0, "zorder": 2} | kw))
for X, Y in ((A, B), (B, F), (F, E), (E, A), (B, C), (C, G), (G, F), (E, H), (H, G)): g(X, Y)
for X, Y in ((A, D), (D, C), (D, H)): g(X, Y, color=SOLUK, lw=1.2, ls=(0, (4, 3)))
g(A, C, color=KIRMIZI, lw=1.8, ls=(0, (5, 3)), zorder=3)
g(A, F, color=KIRMIZI, lw=2.0, zorder=3); g(C, F, color=KIRMIZI, lw=2.0, zorder=3)
off = {"A": (-0.3, -0.25), "B": (0.15, -0.35), "C": (0.35, -0.1), "D": (0.4, -0.27), "E": (-0.3, 0.2), "F": (0.0, 0.35), "G": (0.3, 0.25), "H": (-0.1, 0.35)}
for s, Q in zip("ABCDEFGH", (A, B, C, D, E, F, G, H)):
    ax.text(Q[0] + off[s][0], Q[1] + off[s][1], s, ha="center", va="center", fontsize=14)
ax.text(a / 2, -0.35, "4", ha="center", va="center")
ax.set_xlim(-0.7, a + a * k[0] + 0.7); ax.set_ylim(-0.7, a + a * k[1] + 0.6)
kaydet(fig, __file__)
