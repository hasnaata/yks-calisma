import sys; sys.path.insert(0, "tools")
from cizim import *

# Deneme 4, Soru 35: ABC üçgeni, A = 70°, dış açı ACE = 130° (B = 60°, C = 50°).
# D içte: ABD = 25°, [CD] C açısının açıortayı (ACD = DCB = 25°). x = m(BDC) = 120°.
def yon(t): return np.array([np.cos(np.radians(t)), np.sin(np.radians(t))])
B = np.array([0.0, 0.0]); a = 10.0; C = np.array([a, 0.0])
c = a * np.sin(np.radians(50)) / np.sin(np.radians(70)); A = B + c * yon(60)
# BD: yatayla 35°, CD: yatayla 180 - 25 = 155°
t = a * np.sin(np.radians(25)) / np.sin(np.radians(120)); D = B + t * yon(35)
E = np.array([a + 2.8, 0.0])
ac = lambda K, P, Q: np.degrees(np.arccos(np.dot(P - K, Q - K) / np.linalg.norm(P - K) / np.linalg.norm(Q - K)))
print("A", ac(A, B, C), "ABD", ac(B, A, D), "ACD", ac(C, A, D), "DCB", ac(C, D, B), "BDC", ac(D, B, C), "ACE", ac(C, A, E))
fig, ax = sekil(5.8, 4.2)
ax.set_aspect("equal"); ax.axis("off")
ax.add_patch(patches.Polygon([A, B, D, C], closed=True, facecolor=SARI_ACIK, edgecolor="none", zorder=0))
ax.plot(*zip(A, B, E), color=YAZI); ax.plot(*zip(A, C), color=YAZI)
ax.plot(*zip(B, D, C), color=MAVI)
for P in (A, B, C, D, E): nokta(ax, *P)
ax.text(A[0], A[1] + 0.3, "A", ha="center", va="bottom")
ax.text(B[0] - 0.3, B[1], "B", ha="right", va="center")
ax.text(C[0], C[1] - 0.35, "C", ha="center", va="top")
ax.text(E[0], E[1] - 0.35, "E", ha="center", va="top")
ax.text(D[0] + 0.05, D[1] + 0.35, "D", ha="center", va="bottom")
aci(ax, A, B, C, r=0.8); ax.text(A[0], A[1] - 1.25, "70°", ha="center", va="center", color=MAVI, fontsize=12)
aci(ax, B, D, A, r=1.3); ax.text(*(B + 1.95 * yon(47.5)), "25°", ha="center", va="center", color=MAVI, fontsize=12)
aci(ax, C, E, A, r=0.75); ax.text(*(C + 1.3 * yon(65)), "130°", ha="center", va="center", color=MAVI, fontsize=12)
aci(ax, C, A, D, r=1.55, renk=YESIL); aci(ax, C, D, B, r=1.55, renk=YESIL)
for t in (180 - 12.5, 180 - 37.5):
    ax.plot(*zip(C + 1.3 * yon(t), C + 1.85 * yon(t)), color=YESIL, lw=1.4)
aci(ax, D, B, C, r=0.55, renk=KIRMIZI); ax.text(D[0], D[1] - 0.95, "x", ha="center", va="center", color=KIRMIZI, fontsize=14)
ax.set_xlim(-0.9, E[0] + 0.6); ax.set_ylim(-0.9, A[1] + 0.9)
kaydet(fig, __file__)
