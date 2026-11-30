import sys; sys.path.insert(0, "tools")
from cizim import *

# Deneme 6, Soru 34: AB = 12, AC = 8, A = 60 (çizim için). AD = 4, AE = 6, EC = 2, ADE = ACB. DB = 8.
A = np.array([0.0, 0.0])
dB = np.array([np.cos(np.radians(-120)), np.sin(np.radians(-120))]); dC = np.array([np.cos(np.radians(-60)), np.sin(np.radians(-60))])
B = A + 12 * dB; C = A + 8 * dC; D = A + 4 * dB; E = A + 6 * dC
def olc(K, P, Q):
    u, v = P - K, Q - K
    return np.degrees(np.arccos(np.dot(u, v) / np.linalg.norm(u) / np.linalg.norm(v)))
print("ADE", olc(D, A, E), "ACB", olc(C, A, B))
sh = np.array([0, 12.0]); A, B, C, D, E = (P + sh for P in (A, B, C, D, E))
fig, ax = sekil(4.8, 4.8)
ax.set_aspect("equal"); ax.axis("off")
ax.plot(*zip(A, B, C, A), color=YAZI)
ax.plot(*zip(D, E), color=MAVI)
for P in (A, B, C, D, E): nokta(ax, *P)
ax.text(A[0], A[1] + 0.35, "A", ha="center", va="bottom")
ax.text(B[0] - 0.35, B[1], "B", ha="right", va="center")
ax.text(C[0] + 0.35, C[1], "C", ha="left", va="center")
ax.text(D[0] - 0.35, D[1], "D", ha="right", va="center")
ax.text(E[0] + 0.35, E[1], "E", ha="left", va="center")
aci(ax, D, A, E, r=0.8, ad="α", renk=KIRMIZI)
aci(ax, C, A, B, r=0.9, ad="α", renk=KIRMIZI)
n = lambda P, Q, s, d=0.55: (lambda m, v: ax.text(m[0] + d * v[0], m[1] + d * v[1], s, ha="center", va="center"))((P + Q) / 2, np.array([-(Q - P)[1], (Q - P)[0]]) / np.linalg.norm(Q - P))
n(D, A, "4"); n(B, D, "?"); n(A, E, "6"); n(E, C, "2")
ax.set_xlim(B[0] - 1.2, C[0] + 1.2); ax.set_ylim(B[1] - 0.8, A[1] + 1.0)
kaydet(fig, __file__)
