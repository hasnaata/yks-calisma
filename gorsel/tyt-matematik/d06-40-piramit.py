import sys; sys.path.insert(0, "tools")
from cizim import *

# Deneme 6, Soru 40: kare dik piramit, taban ayrıtı 10, yanal alan 260. Yan yüz yüksekliği 13, yükseklik 12, hacim 400.
a = 10.0; h = 12.0
k = 0.5 * a * np.array([np.cos(np.radians(35)), np.sin(np.radians(35))])
P = lambda x, y, z: np.array([x, z]) + y / a * k
A, B, C, D = P(0, 0, 0), P(a, 0, 0), P(a, a, 0), P(0, a, 0)
O = P(a / 2, a / 2, 0); T = P(a / 2, a / 2, h)
fig, ax = sekil(4.2, 4.8)
ax.set_aspect("equal"); ax.axis("off")
ax.add_patch(patches.Polygon([A, B, T], closed=True, facecolor=SARI_ACIK, edgecolor="none", zorder=0))
ax.add_patch(patches.Polygon([B, C, T], closed=True, facecolor=SARI_ACIK, edgecolor="none", zorder=0, alpha=0.6))
c = lambda X, Y, **kw: ax.plot(*zip(X, Y), **({"color": YAZI} | kw))
for X, Y in ((A, B), (B, C), (T, A), (T, B), (T, C)): c(X, Y)
for X, Y in ((A, D), (D, C), (T, D)): c(X, Y, ls="--", lw=1.3, color=SOLUK)
c(T, O, color=KIRMIZI, lw=1.6, ls="--")
for X in (A, B, C, D, T): nokta(ax, *X)
nokta(ax, *O, renk=KIRMIZI)
ax.text(T[0], T[1] + 0.4, "T", ha="center", va="bottom")
ax.text(A[0] - 0.4, A[1] - 0.2, "A", ha="right", va="top"); ax.text(B[0] + 0.4, B[1] - 0.2, "B", ha="left", va="top")
ax.text(C[0] + 0.4, C[1], "C", ha="left", va="center"); ax.text(D[0] - 0.3, D[1] + 0.3, "D", ha="right", va="bottom")
ax.text(O[0] + 0.3, O[1] - 0.2, "O", ha="left", va="top", color=KIRMIZI)
ax.text(a / 2, -0.5, "10", ha="center", va="top")
ax.set_xlim(-1.5, a + k[0] + 1.5); ax.set_ylim(-1.6, T[1] + 1.4)
kaydet(fig, __file__)
