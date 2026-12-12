import sys; sys.path.insert(0, "tools")
from cizim import *

# Deneme 9, Soru 31: D ∈ [BC], |AB| = |AD| = |DC|, B = 70.
# ADB = 70, BAD = 40, ADC = 110, DAC = DCA = 35; ABC'de A = 75, B = 70, C = 35. BC en uzun.
B = np.array([0.0, 0.0])
AB = 4.0
A = B + AB * np.array([np.cos(np.radians(70)), np.sin(np.radians(70))])
BD = 2 * AB * np.cos(np.radians(70)); D = np.array([BD, 0.0])
C = np.array([BD + AB, 0.0])
uz = lambda P, Q: float(np.linalg.norm(P - Q))
def acisi(K, P, Q):
    u, v = P - K, Q - K; return np.degrees(np.arccos(np.dot(u, v) / np.linalg.norm(u) / np.linalg.norm(v)))
print("AD", uz(A, D), "DC", uz(D, C), "BAC", acisi(A, B, C), "C", acisi(C, A, B), "AC", uz(A, C), "BC", uz(B, C))
fig, ax = sekil(5.4, 3.6)
ax.set_aspect("equal"); ax.axis("off")
ax.plot(*zip(A, B, C, A), color=YAZI); ax.plot(*zip(A, D), color=YAZI)
for P in (A, B, C, D): nokta(ax, *P)
ax.text(A[0], A[1] + 0.25, "A", ha="center", va="bottom")
ax.text(B[0] - 0.25, B[1] - 0.1, "B", ha="right", va="center")
ax.text(C[0] + 0.25, C[1] - 0.1, "C", ha="left", va="center")
ax.text(D[0], D[1] - 0.3, "D", ha="center", va="top")
aci(ax, B, C, A, r=0.7, ad="70°", renk=MAVI)
for P, Q in ((A, B), (A, D), (D, C)):
    M = (P + Q) / 2; t = (Q - P) / np.linalg.norm(Q - P); n = np.array([-t[1], t[0]])
    ax.plot(*zip(M - 0.15 * n, M + 0.15 * n), color=YAZI, lw=1.6)
ax.set_xlim(-0.9, C[0] + 0.9); ax.set_ylim(-0.8, A[1] + 0.8)
kaydet(fig, __file__)
