import sys; sys.path.insert(0, "tools")
from cizim import *

# Deneme 5, Soru 36: ABCDE düzgün beşgen, ABF eşkenar üçgen (beşgenin içinde). Gerçek: m(FCD) = 42°.
K = [np.array([np.cos(np.radians(-126 + 72 * k)), np.sin(np.radians(-126 + 72 * k))]) * 4 for k in range(5)]
A, B, C, D, E = K
F = A + np.array([[0.5, -np.sqrt(3) / 2], [np.sqrt(3) / 2, 0.5]]) @ (B - A)
def olc(Q, P, S):
    u, v = P - Q, S - Q
    return np.degrees(np.arccos(np.dot(u, v) / np.linalg.norm(u) / np.linalg.norm(v)))
print("ABF", olc(A, B, F), "FCD", olc(C, F, D), "AF", np.linalg.norm(F - A), "AB", np.linalg.norm(B - A))
fig, ax = sekil(4.4, 4.4)
ax.set_aspect("equal"); ax.axis("off")
ax.add_patch(patches.Polygon([A, B, F], closed=True, facecolor=MAVI_ACIK, edgecolor="none"))
ax.plot(*zip(A, B, C, D, E, A), color=YAZI)
ax.plot(*zip(A, F, B), color=MAVI, lw=1.8)
ax.plot(*zip(F, C), color=KIRMIZI, lw=1.8)
for P in K + [F]: nokta(ax, *P)
for P, s in zip(K, "ABCDE"):
    d = P / np.linalg.norm(P) * 0.45
    ax.text(P[0] + d[0], P[1] + d[1], s, ha="center", va="center")
ax.text(F[0], F[1] + 0.35, "F", ha="center", va="bottom", color=MAVI)
aci(ax, C, F, D, r=0.8, ad="x", renk=KIRMIZI)
ax.set_xlim(-4.8, 4.8); ax.set_ylim(-4.2, 4.8)
kaydet(fig, __file__)
