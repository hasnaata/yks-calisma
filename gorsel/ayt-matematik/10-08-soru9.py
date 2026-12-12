# Soru 9: A ve B gözlem noktaları arası 20 m; kulenin tepesi T, A'dan 30°, B'den 60° yükseklik açısıyla görülüyor. |TK| = 10√3.
import sys; sys.path.insert(0, "tools")
from cizim import *

P = lambda x, y: np.array([float(x), float(y)])
fig, ax = sekil(6, 3.2)
ax.set_aspect("equal"); ax.axis("off")
A, B = P(0, 0), P(20, 0); T = P(30, 10 * np.sqrt(3)); K = P(30, 0)
print("açı A", round(float(np.degrees(np.arctan2(T[1], T[0]))), 4), "yükseklik", round(T[1], 4))
ax.plot([-2, 34], [0, 0], color=SOLUK, lw=1.5)
ax.add_patch(patches.Rectangle((29.2, 0), 1.6, T[1], facecolor=SARI_ACIK, edgecolor=SARI, lw=1.5))
ax.plot(*zip(A, T), color=MAVI, ls="--", lw=1.6); ax.plot(*zip(B, T), color=MAVI, ls="--", lw=1.6)
for X, ad, dx, dy in ((A, "A", 0, -1.4), (B, "B", 0, -1.4), (T, "T", 0, 1.3), (K, "K", 1.5, -1.2)):
    nokta(ax, *X); ax.text(X[0] + dx, X[1] + dy, ad, ha="center", va="center", fontsize=14)
aci(ax, A, B, T, r=4.5); ax.text(6.2, 1.6, "30°", color=MAVI, fontsize=12, ha="center", va="center")
aci(ax, B, K, T, r=2.8); ax.text(23.6, 2.2, "60°", color=MAVI, fontsize=12, ha="center", va="center")
ax.text(10, -1.4, "20 m", fontsize=13, ha="center", va="center")
ax.set_xlim(-2, 34); ax.set_ylim(-2.6, 20)
kaydet(fig, __file__)
