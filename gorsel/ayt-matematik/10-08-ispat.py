# İspat: A'dan BC'ye AH = h yüksekliği. ABH dik üçgeninde sin B = h / c.
import sys; sys.path.insert(0, "tools")
from cizim import *

P = lambda x, y: np.array([float(x), float(y)])
fig, ax = sekil(6, 3.4)
ax.set_aspect("equal"); ax.axis("off")
B, C = P(0, 0), P(9, 0)
A = 5.5 * P(np.cos(np.radians(62)), np.sin(np.radians(62))); H = P(A[0], 0)
ax.add_patch(patches.Polygon([A, B, H], closed=True, facecolor=SARI_ACIK, edgecolor="none"))
ax.plot(*zip(A, B, C, A), color=YAZI)
ax.plot(*zip(A, H), color=KIRMIZI, ls="--", lw=1.8)
r = 0.3; ax.plot([H[0], H[0] + r, H[0] + r], [r, r, 0], color=SOLUK, lw=1.3)
for X, ad, dx, dy, renk in ((A, "A", 0, 0.42, YAZI), (B, "B", -0.38, -0.3, YAZI), (C, "C", 0.38, -0.3, YAZI), (H, "H", 0, -0.42, KIRMIZI)):
    nokta(ax, *X, renk=renk); ax.text(X[0] + dx, X[1] + dy, ad, ha="center", va="center", fontsize=14, color=renk)
aci(ax, B, C, A, r=0.7); ax.text(1.05, 0.38, "B", color=MAVI, fontsize=11, ha="center", va="center")
ax.text(0.9, 2.75, "c", fontsize=15, ha="center", va="center", style="italic")
ax.text(6.3, 2.75, "b", fontsize=15, ha="center", va="center", style="italic")
ax.text(5.6, -0.45, "a", fontsize=15, ha="center", va="center", style="italic")
ax.text(A[0] + 0.3, 2.2, "h", color=KIRMIZI, fontsize=15, ha="center", va="center", style="italic")
ax.set_xlim(-0.8, 9.8); ax.set_ylim(-0.9, 5.6)
kaydet(fig, __file__)
