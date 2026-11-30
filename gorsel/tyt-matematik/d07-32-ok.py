import sys; sys.path.insert(0, "tools")
from cizim import *

# Deneme 7, Soru 32: A = 48, dış açı ACE = 112 (B = 64, C = 68); DBC = 36, ACD = 30 (DCB = 38); BDC = 106.
B = np.array([0, 0.]); C = np.array([8, 0.])
def kes(p, a1, q, a2):
    u = np.array([np.cos(np.radians(a1)), np.sin(np.radians(a1))]); w = np.array([np.cos(np.radians(a2)), np.sin(np.radians(a2))])
    t = np.linalg.solve(np.array([u, -w]).T, q - p); return p + t[0] * u
A = kes(B, 64, C, 180 - 68)
D = kes(B, 36, C, 180 - 38)
E = np.array([10.6, 0.])
def acı(P, Q, R):
    u, w = Q - P, R - P; return np.degrees(np.arccos(np.dot(u, w) / np.linalg.norm(u) / np.linalg.norm(w)))
print("A", acı(A, B, C), "B", acı(B, A, C), "BDC", acı(D, B, C), "ACD", acı(C, A, D), "ACE", acı(C, A, E))
fig, ax = sekil(6, 4)
ax.add_patch(patches.Polygon([A, B, C], closed=True, facecolor=MAVI_ACIK, edgecolor=YAZI, lw=2.2, zorder=1))
ax.plot([C[0], E[0]], [0, 0], color=YAZI, lw=2.2)
ax.plot([B[0], D[0], C[0]], [B[1], D[1], C[1]], color=MAVI, lw=2.2, zorder=3)
nokta(ax, *D, "")
for P, s, dx, dy in [(A, "A", 0, 0.42), (B, "B", -0.4, -0.15), (C, "C", 0, -0.45), (E, "E", 0.3, -0.15), (D, "D", 0, 0.42)]:
    ax.text(P[0] + dx, P[1] + dy, s, ha="center", va="center", fontsize=14)
aci(ax, A, B, C, r=1.0, ad="48°", renk=YAZI)
aci(ax, C, E, A, r=0.6, ad="112°", renk=KIRMIZI)
aci(ax, B, C, D, r=1.4, ad="36°", renk=MAVI)
aci(ax, C, A, D, r=1.45, ad="30°", renk=YESIL)
aci(ax, D, B, C, r=0.45, ad="?", renk=KIRMIZI)
ax.set_aspect("equal"); ax.axis("off"); ax.set_xlim(-0.8, 11.2); ax.set_ylim(-0.9, A[1] + 0.8)
kaydet(fig, __file__)
