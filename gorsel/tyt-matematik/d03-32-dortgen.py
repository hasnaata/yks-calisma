import sys; sys.path.insert(0, "tools")
from cizim import *

# Deneme 3, Soru 32: ABCD dörtgeni, köşegen BD. AB = 7, AD = 9, BC = 4, CD = 10. Çizimde BD = 9 alınmıştır (A dar açı).
def ucuncu(P, Q, rp, rq, ust=True):
    d = np.linalg.norm(Q - P); a = (rp**2 - rq**2 + d**2) / (2 * d); h = np.sqrt(rp**2 - a**2)
    u = (Q - P) / d; n = np.array([-u[1], u[0]])
    return P + a * u + (h if ust else -h) * n
B = np.array([0.0, 0.0]); D = np.array([9.0, 0.0])
A = ucuncu(B, D, 7, 9, True); C = ucuncu(B, D, 4, 10, False)
uz = lambda P, Q: float(np.linalg.norm(P - Q))
print("AB", uz(A, B), "AD", uz(A, D), "BC", uz(B, C), "CD", uz(C, D),
      "A açısı", np.degrees(np.arccos(np.dot(B - A, D - A) / uz(A, B) / uz(A, D))))
fig, ax = sekil(5.2, 4.6)
ax.set_aspect("equal"); ax.axis("off")
ax.plot(*zip(A, B, C, D, A), color=YAZI)
ax.plot(*zip(B, D), color=KIRMIZI, lw=1.8, ls="--")
for P in (A, B, C, D): nokta(ax, *P)
ax.text(A[0], A[1] + 0.4, "A", ha="center", va="bottom")
ax.text(B[0] - 0.4, B[1], "B", ha="right", va="center")
ax.text(C[0], C[1] - 0.4, "C", ha="center", va="top")
ax.text(D[0] + 0.4, D[1], "D", ha="left", va="center")
aci(ax, A, B, D, r=0.9)
def kenar(P, Q, s, d=0.45, ic=None):
    M = (P + Q) / 2; u = (Q - P) / uz(P, Q); n = np.array([-u[1], u[0]])
    if ic is not None and np.dot(n, ic - M) > 0: n = -n
    ax.text(*(M + d * n), s, ha="center", va="center")
merkez = (A + B + C + D) / 4
kenar(A, B, "7", ic=merkez); kenar(A, D, "9", ic=merkez); kenar(B, C, "4", ic=merkez); kenar(C, D, "10", ic=merkez)
ax.text(4.5, 0.35, "x", ha="center", va="bottom", color=KIRMIZI, fontsize=14)
ax.set_xlim(-1.2, 10.3); ax.set_ylim(C[1] - 1.1, A[1] + 1.1)
kaydet(fig, __file__)
