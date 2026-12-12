# İspat şekli: ABC üçgeninde B'den AC'ye BH dikmesi. |AH| = x, |HC| = b − x, |BH| = h.
import sys; sys.path.insert(0, "tools")
from cizim import *

P = lambda x, y: np.array([float(x), float(y)])
fig, ax = sekil(6, 3.6)
ax.set_aspect("equal"); ax.axis("off")
A, C = P(0, 0), P(9, 0)
B = 6 * P(np.cos(np.radians(55)), np.sin(np.radians(55))); H = P(B[0], 0)
ax.add_patch(patches.Polygon([A, B, H], closed=True, facecolor=SARI_ACIK, edgecolor="none"))
ax.add_patch(patches.Polygon([H, B, C], closed=True, facecolor=YESIL_ACIK, edgecolor="none"))
ax.plot(*zip(A, B, C, A), color=YAZI)
ax.plot(*zip(B, H), color=KIRMIZI, ls="--", lw=1.8)
r = 0.3; ax.plot([H[0], H[0] + r, H[0] + r], [r, r, 0], color=SOLUK, lw=1.3)
for X, ad, dx, dy, renk in ((A, "A", -0.35, -0.3, YAZI), (B, "B", 0, 0.42, YAZI), (C, "C", 0.35, -0.3, YAZI), (H, "H", 0, -0.42, KIRMIZI)):
    nokta(ax, *X, renk=renk); ax.text(X[0] + dx, X[1] + dy, ad, ha="center", va="center", fontsize=14, color=renk)
aci(ax, A, C, B, r=0.8); ax.text(1.25, 0.5, "A", color=MAVI, fontsize=11, ha="center", va="center")
ax.text(1.0, 3.0, "c", fontsize=15, ha="center", va="center", style="italic")
ax.text(6.9, 2.9, "a", fontsize=15, ha="center", va="center", style="italic")
ax.text(B[0] - 0.3, 2.3, "h", color=KIRMIZI, fontsize=15, ha="center", va="center", style="italic")
# alt ölçüler: x ve b − x
for X1, X2, yazi in ((A, H, "x"), (H, C, "b − x")):
    y0 = -0.95
    ax.annotate("", xy=(X2[0], y0), xytext=(X1[0], y0), arrowprops=dict(arrowstyle="<->", color=SOLUK, lw=1.2, shrinkA=0, shrinkB=0))
    ax.text((X1[0] + X2[0]) / 2, y0 - 0.38, yazi, ha="center", va="center", fontsize=14, style="italic")
for X in (A, H, C): ax.plot([X[0], X[0]], [-0.75, -1.15], color=SOLUK, lw=1)
ax.set_xlim(-0.8, 9.8); ax.set_ylim(-1.6, 5.5)
kaydet(fig, __file__)
