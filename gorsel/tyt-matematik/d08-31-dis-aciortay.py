import sys; sys.path.insert(0, "tools")
from cizim import *

# Deneme 8, Soru 31: B = 70, C = 42, A = 68. [BD iç açıortay, [CD dış açıortay (E, BC'nin C'den sonraki uzantısında). BDC = 34.
B = np.array([0, 0.]); C = np.array([6, 0.]); E = np.array([10.6, 0.])
def kes(p, a1, q, a2):
    u = np.array([np.cos(np.radians(a1)), np.sin(np.radians(a1))]); w = np.array([np.cos(np.radians(a2)), np.sin(np.radians(a2))])
    t = np.linalg.solve(np.array([u, -w]).T, q - p); return p + t[0] * u
A = kes(B, 70, C, 180 - 42)
D = kes(B, 35, C, 69)
def acı(P, Q, R):
    u, w = Q - P, R - P; return np.degrees(np.arccos(np.dot(u, w) / np.linalg.norm(u) / np.linalg.norm(w)))
print("A", acı(A, B, C), "BDC", acı(D, B, C), "ACD", acı(C, A, D), "DCE", acı(C, D, E))
fig, ax = sekil(6, 4)
ax.add_patch(patches.Polygon([A, B, C], closed=True, facecolor=MAVI_ACIK, edgecolor=YAZI, lw=2.2, zorder=1))
ax.plot([C[0], E[0]], [0, 0], color=YAZI, lw=2.2)
ax.plot([B[0], D[0], C[0]], [B[1], D[1], C[1]], color=MAVI, lw=2.0, zorder=3)
nokta(ax, *D, "")
for P, s, dx, dy in [(A, "A", 0, 0.42), (B, "B", -0.4, -0.15), (C, "C", 0, -0.45), (E, "E", 0.3, -0.15), (D, "D", 0.35, 0.3)]:
    ax.text(P[0] + dx, P[1] + dy, s, ha="center", va="center", fontsize=14)
# eş açı işaretleri: B'de iki eş yay, C'de dış açının iki eş parçası
# Her yarı ayrı yayla çizilir: açıortayın iki yanında boşluk bırakılır; tek yaylı yarılara bir çentik konur.
def yarim(K, P, Q, r, renk, cizgi=1, bosluk=4):
    a1 = np.degrees(np.arctan2(*(P - K)[::-1])); a2 = np.degrees(np.arctan2(*(Q - K)[::-1]))
    if (a2 - a1) % 360 > 180: a1, a2 = a2, a1
    b = a1 + (a2 - a1) % 360
    for rr in [r + 0.15 * i for i in range(cizgi)]:
        ax.add_patch(patches.Arc(K, 2 * rr, 2 * rr, theta1=a1 + bosluk, theta2=b - bosluk, color=renk, lw=1.6))
    if cizgi > 1: return
    o = np.radians((a1 + b) / 2); u = np.array([np.cos(o), np.sin(o)])
    ax.plot(*zip(K + (r - 0.18) * u, K + (r + 0.15 * (cizgi - 1) + 0.18) * u), color=renk, lw=1.6)
yarim(B, C, D, 1.4, SARI, 2); yarim(B, D, A, 1.4, SARI, 2)
yarim(C, A, D, 0.85, YESIL); yarim(C, D, E, 0.85, YESIL)
aci(ax, A, B, C, r=0.6, ad="?", renk=KIRMIZI)
aci(ax, D, B, C, r=1.6, ad="34°", renk=MAVI)
ax.set_aspect("equal"); ax.axis("off"); ax.set_xlim(-0.8, 11.2); ax.set_ylim(-0.9, max(A[1], D[1]) + 0.8)
kaydet(fig, __file__)
