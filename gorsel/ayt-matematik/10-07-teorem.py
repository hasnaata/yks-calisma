# Kosinüs teoreminin gösterimi: A, B, C köşeleri; karşılarındaki a, b, c kenarları. İkinci şekil: B'den AC'ye BH yüksekliği (ispat).
import sys; sys.path.insert(0, "tools")
from cizim import *

P = lambda x, y: np.array([float(x), float(y)])
uz = lambda X, Y: float(np.linalg.norm(X - Y))
fig, ax = sekil(6, 3.3)
ax.set_aspect("equal"); ax.axis("off")
A, C = P(0, 0), P(9, 0)
B = 6 * P(np.cos(np.radians(55)), np.sin(np.radians(55)))
print("a =", round(uz(B, C), 3))
ax.add_patch(patches.Polygon([A, B, C], closed=True, facecolor=MAVI_ACIK, edgecolor="none"))
ax.plot(*zip(A, B, C, A), color=YAZI)
for X, ad, dx, dy in ((A, "A", -0.35, -0.3), (B, "B", 0, 0.42), (C, "C", 0.35, -0.3)):
    nokta(ax, *X); ax.text(X[0] + dx, X[1] + dy, ad, ha="center", va="center", fontsize=14)
aci(ax, A, C, B, r=0.8); ax.text(1.25, 0.5, "A", color=MAVI, fontsize=11, ha="center", va="center")
ax.text(1.0, 3.0, "c", color=KIRMIZI, fontsize=16, ha="center", va="center", style="italic")
ax.text(6.9, 2.9, "a", color=KIRMIZI, fontsize=16, ha="center", va="center", style="italic")
ax.text(4.5, -0.45, "b", color=KIRMIZI, fontsize=16, ha="center", va="center", style="italic")
ax.set_xlim(-0.8, 9.8); ax.set_ylim(-0.9, 5.5)
kaydet(fig, __file__)
