import sys; sys.path.insert(0, "tools")
from cizim import *

# Deneme 4, Soru 36: ABCDEF düzgün altıgeni, içinde ABGH karesi. m(GCD) = x = 45°.
def yon(t): return np.array([np.cos(np.radians(t)), np.sin(np.radians(t))])
s = 4.0
K = [np.array([0.0, 0.0])]
for k in range(5): K.append(K[-1] + s * yon(60 * k))
A, B, C, D, E, F = K
G = B + np.array([0, s]); H = A + np.array([0, s])
ac = lambda K_, P, Q: np.degrees(np.arccos(np.dot(P - K_, Q - K_) / np.linalg.norm(P - K_) / np.linalg.norm(Q - K_)))
print("GCD", ac(C, G, D), "BCG", ac(C, B, G))
fig, ax = sekil(4.6, 4.4)
ax.set_aspect("equal"); ax.axis("off")
ax.add_patch(patches.Polygon(K, closed=True, facecolor=YESIL_ACIK, edgecolor="none", zorder=0))
ax.add_patch(patches.Polygon([A, B, G, H], closed=True, facecolor=MAVI_ACIK, edgecolor="none", zorder=0))
ax.plot(*zip(*(K + [A])), color=YAZI)
ax.plot(*zip(B, G, H, A), color=MAVI)
ax.plot(*zip(G, C), color=KIRMIZI, lw=1.8)
def dik(K_, P, Q, r=0.35):
    u = (P - K_) / np.linalg.norm(P - K_) * r; w = (Q - K_) / np.linalg.norm(Q - K_) * r
    ax.plot(*zip(K_ + u, K_ + u + w, K_ + w), color=MAVI, lw=1.2)
for k_, p, q in ((A, B, H), (B, A, G), (G, B, H), (H, G, A)): dik(k_, p, q)
for P in K + [G, H]: nokta(ax, *P)
mer = (A + D) / 2
for P, ad in zip(K + [G, H], "ABCDEFGH"):
    if ad in "GH":
        ax.text(P[0] + (0.3 if ad == "G" else -0.3), P[1] + 0.3, ad, ha="center", va="center", color=MAVI)
    else:
        u = (P - mer) / np.linalg.norm(P - mer); ax.text(*(P + 0.45 * u), ad, ha="center", va="center")
aci(ax, C, G, D, r=0.8, renk=KIRMIZI); ax.text(*(C + 1.25 * yon(142)), "x", ha="center", va="center", color=KIRMIZI, fontsize=14)
ax.set_xlim(-2.9, 6.9); ax.set_ylim(-0.9, 7.8)
kaydet(fig, __file__)
