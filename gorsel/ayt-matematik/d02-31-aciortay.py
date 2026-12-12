import sys; sys.path.insert(0, "tools")
from cizim import *

def kesis(p, u, q, v):
    t = np.linalg.solve(np.array([u, -v]).T, q - p)
    return p + t[0] * u

r = np.radians
B, C = np.array([0.0, 0.0]), np.array([6.0, 0.0])
# A = 70, B = 60, C = 50 derece
A = kesis(B, np.array([np.cos(r(60)), np.sin(r(60))]), C, np.array([-np.cos(r(50)), np.sin(r(50))]))
uB = np.array([np.cos(r(30)), np.sin(r(30))])            # B iç açıortayı
uCi = np.array([-np.cos(r(25)), np.sin(r(25))])          # C iç açıortayı
D = kesis(B, uB, C, uCi)
uCd = np.array([np.cos(r(65)), np.sin(r(65))])           # C dış açıortayı (BC uzantısı ile CA arası)
E = kesis(B, uB, C, uCd)
uzanti = C + np.array([2.2, 0])

fig, ax = sekil(6, 4.6)
ax.axis("off"); ax.set_aspect("equal")
ax.plot([A[0], B[0], C[0], A[0]], [A[1], B[1], C[1], A[1]], color=YAZI)
ax.plot([C[0], uzanti[0]], [C[1], uzanti[1]], color=SOLUK, ls="--", lw=1.4)
ax.plot([B[0], E[0]], [B[1], E[1]], color=MAVI)
ax.plot([C[0], D[0]], [C[1], D[1]], color=MAVI)
ax.plot([C[0], E[0]], [C[1], E[1]], color=YESIL)
aci(ax, B, C, uB, r=0.9, renk=MAVI); aci(ax, B, uB, A, r=1.05, renk=MAVI)
aci(ax, D, B, C, r=0.45, ad="125°", renk=KIRMIZI)
aci(ax, E, B, C, r=0.8, ad="?", renk=KIRMIZI)
nokta(ax, *A, "A", dx=-0.15, dy=0.2)
nokta(ax, *B, "B", dx=-0.45, dy=-0.35)
nokta(ax, *C, "C", dx=-0.1, dy=-0.5)
nokta(ax, *D, "D", dx=-0.2, dy=0.25)
nokta(ax, *E, "E", dx=0.2, dy=0.05)
ax.set_xlim(-0.8, max(E[0], uzanti[0]) + 0.8); ax.set_ylim(-0.8, max(A[1], E[1]) + 0.6)
kaydet(fig, __file__)
