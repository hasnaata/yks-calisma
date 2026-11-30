import sys; sys.path.insert(0, "tools")
from cizim import *

# Deneme 6, Soru 33: E, BA'nın A'dan uzantısında, EAC = 130 (A = 50). ABD = 20, ACD = x, BDC = 3x.
# Gerçek: x = 35, BDC = 105; DBC = 40, DCB = 35, B = 60, C = 70.
B = np.array([0.0, 0.0]); C = np.array([8.0, 0.0])
AB = 8 * np.sin(np.radians(70)) / np.sin(np.radians(50))
A = B + AB * np.array([np.cos(np.radians(60)), np.sin(np.radians(60))])
E = A + 0.35 * (A - B)
y1 = np.array([np.cos(np.radians(40)), np.sin(np.radians(40))]); y2 = np.array([-np.cos(np.radians(35)), np.sin(np.radians(35))])
t = np.linalg.solve(np.column_stack([y1, -y2]), C - B); D = B + t[0] * y1
def olc(K, P, Q):
    u, v = P - K, Q - K
    return np.degrees(np.arccos(np.dot(u, v) / np.linalg.norm(u) / np.linalg.norm(v)))
print("EAC", olc(A, E, C), "ABD", olc(B, A, D), "ACD", olc(C, A, D), "BDC", olc(D, B, C))
fig, ax = sekil(4.8, 5.6)
ax.set_aspect("equal"); ax.axis("off")
ax.plot(*zip(A, B, C, A), color=YAZI)
ax.plot(*zip(A, E), color=YAZI, lw=1.6)
ax.plot(*zip(B, D, C), color=MAVI, lw=1.8)
for P in (A, B, C, D, E): nokta(ax, *P)
ax.text(A[0] - 0.35, A[1], "A", ha="right", va="center")
ax.text(E[0] - 0.3, E[1], "E", ha="right", va="center")
ax.text(B[0] - 0.3, B[1], "B", ha="right", va="center")
ax.text(C[0] + 0.3, C[1], "C", ha="left", va="center")
ax.text(D[0], D[1] + 0.3, "D", ha="center", va="bottom")
aci(ax, A, E, C, r=0.7, ad="130°", renk=YAZI)
aci(ax, B, A, D, r=1.9, ad="20°", renk=MAVI)
aci(ax, C, A, D, r=1.6, ad="x", renk=YESIL)
aci(ax, D, B, C, r=0.45, ad="3x", renk=KIRMIZI)
ax.set_xlim(-1.0, 9.0); ax.set_ylim(-0.9, E[1] + 0.8)
kaydet(fig, __file__)
