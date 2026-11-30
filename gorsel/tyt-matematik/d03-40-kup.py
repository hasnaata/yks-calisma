import sys; sys.path.insert(0, "tools")
from cizim import *

# Deneme 3, Soru 40: ABCDEFGH küpü; B, E, G köşeleri birleştirilince yüz köşegenlerinden eşkenar üçgen oluşur.
# Alt yüz ABCD (A ön sol, B ön sağ, C arka sağ, D arka sol), üst yüz EFGH (E, A'nın üstünde).
a = 6.0; k = 0.55 * np.array([np.cos(np.radians(35)), np.sin(np.radians(35))])
P = lambda x, y, z: np.array([x, z]) + y * k
A, B, C, D = P(0, 0, 0), P(a, 0, 0), P(a, a, 0), P(0, a, 0)
E, F, G, H = P(0, 0, a), P(a, 0, a), P(a, a, a), P(0, a, a)
fig, ax = sekil(4.6, 4.4)
ax.set_aspect("equal"); ax.axis("off")
ax.add_patch(patches.Polygon([B, E, G], closed=True, facecolor=KIRMIZI_ACIK, edgecolor="none", alpha=0.9, zorder=0))
cizgi = lambda X, Y, **kw: ax.plot(*zip(X, Y), **({"color": YAZI} | kw))
for X, Y in ((A, B), (B, C), (C, G), (G, H), (H, E), (E, A), (E, F), (F, G), (B, F)): cizgi(X, Y)
for X, Y in ((A, D), (D, C), (D, H)): cizgi(X, Y, ls="--", lw=1.3, color=SOLUK)
cizgi(B, E, color=KIRMIZI, lw=1.8); cizgi(E, G, color=KIRMIZI, lw=1.8); cizgi(G, B, color=KIRMIZI, lw=1.8)
for ad, Q, (dx, dy) in zip("ABCDEFGH", (A, B, C, D, E, F, G, H),
                           ((-0.35, -0.3), (0.35, -0.3), (0.4, 0), (-0.45, 0.25), (-0.4, 0), (0.35, -0.35), (0.35, 0.3), (-0.35, 0.3))):
    ax.text(Q[0] + dx, Q[1] + dy, ad, ha="center", va="center")
ax.set_xlim(-1, a + k[0] * a + 1); ax.set_ylim(-0.9, a + k[1] * a + 0.8)
kaydet(fig, __file__)
