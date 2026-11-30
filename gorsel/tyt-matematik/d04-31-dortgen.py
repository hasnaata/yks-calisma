import sys; sys.path.insert(0, "tools")
from cizim import *

# Deneme 4, Soru 31: ABCD dörtgeni, köşegen AC = x. AB = 6, BC = 9 (B geniş açı), AD = 7, DC = 6.
# Çizimde x = 11,5 alınmıştır (cevaptaki 11 ile 12 arasında); B açısı geniş, D açısı ACD'nin en büyük açısı.
def ucuncu(P, Q, rp, rq, ust=True):
    d = np.linalg.norm(Q - P); a = (rp**2 - rq**2 + d**2) / (2 * d); h = np.sqrt(rp**2 - a**2)
    u = (Q - P) / d; n = np.array([-u[1], u[0]])
    return P + a * u + (h if ust else -h) * n
uz = lambda P, Q: float(np.linalg.norm(P - Q))
def acisi(K, P, Q): return np.degrees(np.arccos(np.dot(P - K, Q - K) / uz(K, P) / uz(K, Q)))
A = np.array([0.0, 0.0]); C = np.array([11.5, 0.0])
D = ucuncu(A, C, 7, 6, True); B = ucuncu(A, C, 6, 9, False)
print("B açısı", acisi(B, A, C), "D açısı", acisi(D, A, C), "A", acisi(A, C, D), "C", acisi(C, A, D))
fig, ax = sekil(5.4, 4.4)
ax.set_aspect("equal"); ax.axis("off")
ax.add_patch(patches.Polygon([A, B, C, D], closed=True, facecolor=YESIL_ACIK, edgecolor="none", zorder=0))
ax.plot(*zip(A, B, C, D, A), color=YAZI)
ax.plot(*zip(A, C), color=KIRMIZI, lw=1.8, ls="--")
for P in (A, B, C, D): nokta(ax, *P)
ax.text(A[0] - 0.4, A[1], "A", ha="right", va="center")
ax.text(B[0], B[1] - 0.4, "B", ha="center", va="top")
ax.text(C[0] + 0.4, C[1], "C", ha="left", va="center")
ax.text(D[0], D[1] + 0.4, "D", ha="center", va="bottom")
def kenar(P, Q, s, d=0.5, ic=None, renk=YAZI):
    M = (P + Q) / 2; u = (Q - P) / uz(P, Q); n = np.array([-u[1], u[0]])
    if ic is not None and np.dot(n, ic - M) > 0: n = -n
    ax.text(*(M + d * n), s, ha="center", va="center", color=renk)
merkez = (A + B + C + D) / 4
kenar(A, B, "6", ic=merkez); kenar(B, C, "9", ic=merkez); kenar(A, D, "7", ic=merkez); kenar(D, C, "6", ic=merkez)
ax.text(7.6, 0.25, "x", ha="center", va="bottom", color=KIRMIZI, fontsize=14)
ax.set_xlim(-1.3, 12.8); ax.set_ylim(B[1] - 1.2, D[1] + 1.2)
kaydet(fig, __file__)
