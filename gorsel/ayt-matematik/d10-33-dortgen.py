import sys; sys.path.insert(0, "tools")
from cizim import *

# Deneme 10, Soru 33: A = 100°, B = 110°, C = 74° (2x + 10), D = 76° (3x − 20), x = 32.
# A ve B açıortayları E'de kesişir; m(AEB) = 75°.
r = np.radians
A = np.array([0.0, 0.0]); B = np.array([7.0, 0.0])
dA = np.array([np.cos(r(100)), np.sin(r(100))]); dB = np.array([np.cos(r(70)), np.sin(r(70))])
def ic(P, Q, R):
    u, v = Q - P, R - P
    return np.degrees(np.arccos(np.dot(u, v) / np.linalg.norm(u) / np.linalg.norm(v)))
s = 7.0
def brentq(g, a, b):
    for _ in range(80):
        m = (a + b) / 2
        if g(a) * g(m) <= 0: b = m
        else: a = m
    return (a + b) / 2
t = brentq(lambda t: ic(s * dA, A, B + t * dB) - 76, 1, 12)
D = s * dA; C = B + t * dB
E_ = np.linalg.solve(np.array([[np.cos(r(50)), -np.cos(r(125))], [np.sin(r(50)), -np.sin(r(125))]]), B - A)
E = A + E_[0] * np.array([np.cos(r(50)), np.sin(r(50))])
print("A", ic(A, B, D), "B", ic(B, A, C), "C", ic(C, B, D), "D", ic(D, C, A), "E", ic(E, A, B))
fig, ax = sekil(5.6, 4.8)
ax.set_aspect("equal"); ax.axis("off")
ax.plot(*zip(A, B, C, D, A), color=YAZI)
ax.plot(*zip(A, E), color=YESIL, lw=1.8); ax.plot(*zip(B, E), color=YESIL, lw=1.8)
for P in (A, B, C, D): nokta(ax, *P)
nokta(ax, *E, renk=YESIL)
ax.text(A[0] - 0.25, A[1] - 0.25, "A", ha="right", va="top")
ax.text(B[0] + 0.25, B[1] - 0.25, "B", ha="left", va="top")
ax.text(C[0] + 0.25, C[1] + 0.15, "C", ha="left", va="bottom")
ax.text(D[0] - 0.25, D[1] + 0.15, "D", ha="right", va="bottom")
ax.text(E[0], E[1] + 0.3, "E", ha="center", va="bottom", color=YESIL)
# eş açı işaretleri
aci(ax, A, B, E, r=0.9, renk=YESIL); aci(ax, A, E, D, r=1.05, renk=YESIL)
aci(ax, B, E, A, r=0.75, renk=YESIL); aci(ax, B, C, E, r=0.75, renk=YESIL); aci(ax, B, C, E, r=0.9, renk=YESIL); aci(ax, B, E, A, r=0.9, renk=YESIL)
aci(ax, E, A, B, r=0.55, ad="75°", renk=KIRMIZI)
aci(ax, C, D, B, r=0.8); aci(ax, D, A, C, r=0.8)
ax.text(C[0] - 1.25, C[1] - 0.55, "2x + 10°", ha="right", va="center", color=MAVI, fontsize=12)
ax.text(D[0] + 1.1, D[1] - 0.55, "3x − 20°", ha="left", va="center", color=MAVI, fontsize=12)
ax.set_xlim(min(D[0], A[0]) - 1.0, max(C[0], B[0]) + 1.0); ax.set_ylim(-1.0, max(C[1], D[1]) + 1.0)
kaydet(fig, __file__)
