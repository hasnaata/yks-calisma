import sys; sys.path.insert(0, "tools")
from cizim import *

# Deneme 7, Soru 31: A = 25, B = 105, C = 50 derece; D, [AC] üzerinde, |AD| = |BD| = |BC|.
k = 10
a, b, c = (k*np.sin(np.radians(t)) for t in (25, 105, 50))
A = np.array([0.0, 0.0]); C = np.array([b, 0.0]); B = c*np.array([np.cos(np.radians(25)), np.sin(np.radians(25))])
D = np.array([a, 0.0])
uz = lambda X, Y: float(np.linalg.norm(X - Y))
print("AD", uz(A, D), "BD", uz(B, D), "BC", uz(B, C))
fig, ax = sekil(6, 3.2)
ax.set_aspect("equal"); ax.axis("off")
ax.plot(*zip(A, B, C, A), color=YAZI); ax.plot(*zip(B, D), color=YAZI)
for X in (A, B, C, D): nokta(ax, *X)
def centik(P, Q, n=1):
    M = (P + Q)/2; u = (Q - P)/uz(P, Q); v = np.array([-u[1], u[0]])
    for i in range(n):
        o = M + u*0.12*(i - (n - 1)/2)
        ax.plot(*zip(o - v*0.17, o + v*0.17), color=KIRMIZI, lw=1.6)
centik(A, D); centik(B, D); centik(B, C)
aci(ax, A, C, B, r=1.3, ad="25°", renk=MAVI)
aci(ax, B, A, C, r=0.8, ad="x", renk=KIRMIZI)
ax.text(A[0]-0.2, A[1]-0.1, "A", ha="right", va="top"); ax.text(C[0]+0.2, C[1]-0.1, "C", ha="left", va="top")
ax.text(B[0], B[1]+0.25, "B", ha="center", va="bottom"); ax.text(D[0], D[1]-0.25, "D", ha="center", va="top")
ax.set_xlim(-0.8, b + 0.8); ax.set_ylim(-0.9, B[1] + 0.9)
kaydet(fig, __file__)
