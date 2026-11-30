import sys; sys.path.insert(0, "tools")
from cizim import *

# Deneme 4, Soru 33: ABC üçgeni, B = 48°, C = 36°, D ∈ [BC], m(ADB) = 2·m(DAC).
# Çözüm: m(DAC) = 36°, m(ADB) = 72°, m(BAD) = 60° (çizim bu açılarla).
B = np.array([0.0, 0.0]); a = 10.0; C = np.array([a, 0.0])
Aa = 96; c = a * np.sin(np.radians(36)) / np.sin(np.radians(Aa))
A = B + c * np.array([np.cos(np.radians(48)), np.sin(np.radians(48))])
# D: A'dan BC'ye, ADB = 72°
D = np.array([A[0] + A[1] / np.tan(np.radians(72)), 0.0])
ac = lambda K, P, Q: np.degrees(np.arccos(np.dot(P - K, Q - K) / np.linalg.norm(P - K) / np.linalg.norm(Q - K)))
print("A", ac(A, B, C), "BAD", ac(A, B, D), "DAC", ac(A, D, C), "ADB", ac(D, A, B))
fig, ax = sekil(5.6, 3.8)
ax.set_aspect("equal"); ax.axis("off")
ax.add_patch(patches.Polygon([A, B, C], closed=True, facecolor=MAVI_ACIK, edgecolor="none", zorder=0))
ax.plot(*zip(A, B, C, A), color=YAZI)
ax.plot(*zip(A, D), color=MAVI)
for P in (A, B, C, D): nokta(ax, *P)
ax.text(A[0], A[1] + 0.3, "A", ha="center", va="bottom")
ax.text(B[0] - 0.3, B[1], "B", ha="right", va="center")
ax.text(C[0] + 0.3, C[1], "C", ha="left", va="center")
ax.text(D[0], D[1] - 0.3, "D", ha="center", va="top")
aci(ax, B, C, A, r=0.9); ax.text(B[0] + 1.45, 0.55, "48°", ha="center", va="center", color=MAVI, fontsize=12)
aci(ax, C, A, B, r=1.1); ax.text(C[0] - 1.75, 0.5, "36°", ha="center", va="center", color=MAVI, fontsize=12)
aci(ax, A, B, D, r=0.9, renk=KIRMIZI, ad="x")
ax.set_xlim(-0.9, a + 0.9); ax.set_ylim(-0.9, A[1] + 0.9)
kaydet(fig, __file__)
