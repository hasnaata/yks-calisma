import sys; sys.path.insert(0, "tools")
from cizim import *

# Soru 6: paralel yüzlü K, L, M ortamları. Işının normalle yaptığı açılar: K'de 50°, L'de 30°, M'de 40°.
fig, ax = sekil(5.4, 4.4)
ax.set_aspect("equal"); ax.axis("off")
H = 1.3; ust, y1, y2, alt = 1.3, 0.0, -1.3, -2.6
ax.fill_between([-2.6, 2.6], y2, y1, color=MAVI_ACIK)
ax.fill_between([-2.6, 2.6], alt, y2, color=YESIL_ACIK)
for y in (y1, y2): ax.plot([-2.6, 2.6], [y, y], color=SOLUK, lw=1.2)
a = [np.radians(50), np.radians(30), np.radians(40)]
P0 = np.array([-1.6, ust]); P1 = P0 + np.array([H * np.tan(a[0]), -H])
P2 = P1 + np.array([H * np.tan(a[1]), -H]); P3 = P2 + np.array([0.95 * H * np.tan(a[2]), -0.95 * H])
for A_, B_ in ((P0, P1), (P1, P2), (P2, P3)):
    ax.annotate("", xy=B_, xytext=A_, arrowprops=dict(arrowstyle="-|>", color=SARI, lw=2.2, mutation_scale=15))
for P in (P1, P2):
    ax.plot([P[0], P[0]], [P[1] - 0.9, P[1] + 0.9], color=KIRMIZI, lw=1, ls="--")
aci(ax, tuple(P1), (P1[0], P1[1] + 1), tuple(P0), r=0.5, renk=KIRMIZI)
ax.text(P1[0] - 0.3, P1[1] + 0.75, "50°", ha="right", va="center", fontsize=12, color=KIRMIZI)
aci(ax, tuple(P1), (P1[0], P1[1] - 1), tuple(P2), r=0.5, renk=KIRMIZI)
ax.text(P1[0] - 0.08, P1[1] - 0.7, "30°", ha="right", va="center", fontsize=12, color=KIRMIZI)
aci(ax, tuple(P2), (P2[0], P2[1] - 1), tuple(P3), r=0.5, renk=KIRMIZI)
ax.text(P2[0] - 0.08, P2[1] - 0.7, "40°", ha="right", va="center", fontsize=12, color=KIRMIZI)
ax.text(2.45, 0.65, "K", ha="right", va="center", fontsize=14)
ax.text(2.45, -0.65, "L", ha="right", va="center", fontsize=14)
ax.text(2.45, -1.95, "M", ha="right", va="center", fontsize=14)
ax.set_xlim(-2.65, 2.65); ax.set_ylim(-2.7, 1.4)
kaydet(fig, __file__)
