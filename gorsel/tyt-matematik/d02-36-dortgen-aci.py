import sys; sys.path.insert(0, "tools")
from cizim import *

# Deneme 2, Soru 36: |BA| = |BC| = |BD|, m(ABC) = 100°; m(ADC) = 130°.
r = np.radians; R = 5.0
B = np.array([0.0, 0.0])
A = R * np.array([np.cos(r(145)), np.sin(r(145))])
C = R * np.array([np.cos(r(45)), np.sin(r(45))])
D = R * np.array([np.cos(r(78)), np.sin(r(78))])
def acı_olc(k, p, q):
    u, w = p - k, q - k; return np.degrees(np.arccos(np.dot(u, w) / np.linalg.norm(u) / np.linalg.norm(w)))
print("ABC", acı_olc(B, A, C), "ADC", acı_olc(D, A, C))
uz = lambda P, Q: float(np.linalg.norm(P - Q))
def cent(P, Q, n=1):
    M = (P + Q) / 2; t = (Q - P) / uz(P, Q); nn = np.array([-t[1], t[0]]) * 0.25
    for k in range(n):
        o = t * 0.16 * (k - (n - 1) / 2)
        ax.plot(*zip(M + o - nn, M + o + nn), color=YAZI, lw=1.6)
fig, ax = sekil(5.0, 4.0)
ax.set_aspect("equal"); ax.axis("off")
ax.add_patch(patches.Polygon([A, B, C, D], closed=True, facecolor=YESIL_ACIK, edgecolor="none", zorder=0))
ax.plot(*zip(A, B, C, D, A), color=YAZI)
ax.plot(*zip(B, D), color=MAVI, lw=1.8)
for P in (A, B, C, D): nokta(ax, *P)
cent(B, A); cent(B, C); cent(B, D)
ax.text(A[0] - 0.3, A[1], "A", ha="right", va="center")
ax.text(B[0], B[1] - 0.3, "B", ha="center", va="top")
ax.text(C[0] + 0.3, C[1], "C", ha="left", va="center")
ax.text(D[0], D[1] + 0.3, "D", ha="center", va="bottom")
aci(ax, B, C, A, r=0.7, renk=MAVI)
ax.text(-0.35, 1.25, "100°", ha="center", va="center", color=MAVI, fontsize=12)
aci(ax, D, A, C, r=0.7, renk=KIRMIZI)
ax.text(D[0] - 0.75, D[1] - 0.85, "?", ha="center", va="center", color=KIRMIZI, fontsize=14)
ax.set_xlim(A[0] - 0.9, C[0] + 0.9); ax.set_ylim(-0.8, D[1] + 0.8)
kaydet(fig, __file__)
