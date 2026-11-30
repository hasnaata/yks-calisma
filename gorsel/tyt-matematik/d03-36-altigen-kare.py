import sys; sys.path.insert(0, "tools")
from cizim import *

# Deneme 3, Soru 36: düzgün altıgen ABCDEF ve dışına [AB] üzerine ABGH karesi; H ile F birleştirilir. m(AFH) = 15.
s = 3.0
A = np.array([0.0, 0.0]); B = np.array([s, 0.0])
# altıgen AB'nin üstünde: köşeler saat yönünün tersine A, B, C, D, E, F
P = [A, B]
for k in range(4):
    yon = np.radians(60 * (k + 1)); P.append(P[-1] + s * np.array([np.cos(yon), np.sin(yon)]))
A, B, C, D, E, F = P
G = B + np.array([0, -s]); H = A + np.array([0, -s])
uz = lambda P_, Q: float(np.linalg.norm(P_ - Q))
def acik(K, X, Y): return np.degrees(np.arccos(np.dot(X - K, Y - K) / uz(X, K) / uz(Y, K)))
print("FA", uz(F, A), "AH", uz(A, H), "HAF", 360 - acik(A, F, B) - 90, "AFH", acik(F, A, H))
fig, ax = sekil(4.6, 5)
ax.set_aspect("equal"); ax.axis("off")
ax.add_patch(patches.Polygon(P, closed=True, facecolor=MAVI_ACIK, edgecolor=YAZI, lw=2.2))
ax.add_patch(patches.Polygon([A, B, G, H], closed=True, facecolor=YESIL_ACIK, edgecolor=YAZI, lw=2.2))
ax.plot(*zip(F, H), color=KIRMIZI, lw=1.8)
for K, X, Y in ((A, B, H), (B, A, G), (G, B, H), (H, G, A)):
    u = (X - K) / uz(X, K) * 0.35; v = (Y - K) / uz(Y, K) * 0.35
    ax.plot(*zip(K + u, K + u + v, K + v), color=SOLUK, lw=1.2)
for Q in P + [G, H]: nokta(ax, *Q)
ofs = {"A": (-0.35, 0.15), "B": (0.3, 0.15), "C": (0.35, 0), "D": (0.3, 0.2), "E": (-0.3, 0.2), "F": (-0.35, 0), "G": (0.3, -0.25), "H": (-0.3, -0.25)}
for ad, Q in zip("ABCDEFGH", P + [G, H]):
    dx, dy = ofs[ad]; ax.text(Q[0] + dx, Q[1] + dy, ad, ha="center", va="center")
aci(ax, F, A, H, r=1.3, ad="?", renk=KIRMIZI)
ax.set_xlim(-2.6, s + 2.0); ax.set_ylim(-s - 0.7, 2 * s * np.sin(np.radians(60)) + 0.6)
kaydet(fig, __file__)
