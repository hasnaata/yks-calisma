import sys; sys.path.insert(0, "tools")
from cizim import *

# Deneme 7, Soru 37: ABCD dikdörtgen, AB = 16, AD = 10; A ve B açıortayları DC'yi E ve F'de keser, P'de kesişir. A(PEF) = 4.
A, B, C, D = map(np.array, ([0, 0.], [16, 0.], [16, 10.], [0, 10.]))
E, F, P = np.array([10, 10.]), np.array([6, 10.]), np.array([8, 8.])
fig, ax = sekil(6, 4.2)
ax.add_patch(patches.Polygon([A, B, C, D], closed=True, facecolor="none", edgecolor=YAZI, lw=2.2, zorder=2))
ax.add_patch(patches.Polygon([P, E, F], closed=True, facecolor=KIRMIZI_ACIK, edgecolor="none", zorder=1))
ax.plot([A[0], E[0]], [A[1], E[1]], color=MAVI, lw=2.2, zorder=3)
ax.plot([B[0], F[0]], [B[1], F[1]], color=MAVI, lw=2.2, zorder=3)
for Q in (E, F, P): nokta(ax, *Q)
for Q, s, dx, dy in [(A, "A", -0.6, -0.4), (B, "B", 0.6, -0.4), (C, "C", 0.6, 0.4), (D, "D", -0.6, 0.4), (E, "E", 0.1, 0.6), (F, "F", -0.1, 0.6), (P, "P", 0, -0.75)]:
    ax.text(Q[0] + dx, Q[1] + dy, s, ha="center", va="center", fontsize=14)
aci(ax, A, B, E, r=1.6, renk=YESIL); aci(ax, A, E, D, r=1.8, renk=YESIL)
aci(ax, B, F, A, r=1.6, renk=YESIL); aci(ax, B, C, F, r=1.8, renk=YESIL)
ax.text(8, -0.7, "16", ha="center", va="center", fontsize=13)
ax.text(-0.7, 5, "10", ha="center", va="center", fontsize=13)
ax.text(8, 9.35, "?", ha="center", va="center", fontsize=13, color=KIRMIZI, fontweight="bold")
ax.set_aspect("equal"); ax.axis("off"); ax.set_xlim(-1.4, 17.4); ax.set_ylim(-1.3, 11.2)
kaydet(fig, __file__)
