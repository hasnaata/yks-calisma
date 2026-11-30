import sys; sys.path.insert(0, "tools")
from cizim import *

# Deneme 4, Soru 40: bütün ayrıtları 6 olan kare dik piramit. Yükseklik 3√2, hacim 36√2.
# Eğik izdüşüm: derinlik ayrıtı yarı boyda, 35° eğik (taban önü ve yükseklik gerçek ölçekte).
a = 6.0; h = np.sqrt(a**2 - 2 * (a / 2)**2)
print("yükseklik", h, "hacim", a * a * h / 3)
k = 0.5 * a * np.array([np.cos(np.radians(35)), np.sin(np.radians(35))])
P = lambda x, y, z: np.array([x, z]) + y / a * k
A, B, C, D = P(0, 0, 0), P(a, 0, 0), P(a, a, 0), P(0, a, 0)
O = P(a / 2, a / 2, 0); T = P(a / 2, a / 2, h)
fig, ax = sekil(4.6, 4.2)
ax.set_aspect("equal"); ax.axis("off")
ax.add_patch(patches.Polygon([A, B, T], closed=True, facecolor=SARI_ACIK, edgecolor="none", zorder=0))
ax.add_patch(patches.Polygon([B, C, T], closed=True, facecolor=SARI_ACIK, edgecolor="none", zorder=0, alpha=0.6))
cizgi = lambda X, Y, **kw: ax.plot(*zip(X, Y), **({"color": YAZI} | kw))
for X, Y in ((A, B), (B, C), (T, A), (T, B), (T, C)): cizgi(X, Y)
for X, Y in ((A, D), (D, C), (T, D)): cizgi(X, Y, ls="--", lw=1.3, color=SOLUK)
cizgi(T, O, color=KIRMIZI, lw=1.6, ls="--")
for X in (A, B, C, D, T): nokta(ax, *X)
nokta(ax, *O, renk=KIRMIZI)
ax.text(T[0], T[1] + 0.25, "T", ha="center", va="bottom")
ax.text(A[0] - 0.25, A[1] - 0.15, "A", ha="right", va="top"); ax.text(B[0] + 0.25, B[1] - 0.15, "B", ha="left", va="top")
ax.text(C[0] + 0.25, C[1], "C", ha="left", va="center"); ax.text(D[0] + 0.2, D[1] - 0.12, "D", ha="left", va="top")
ax.text(O[0] + 0.2, O[1] - 0.1, "O", ha="left", va="top", color=KIRMIZI)
ax.text(a / 2, -0.3, "6", ha="center", va="top")
M = (T + A) / 2; ax.text(M[0] - 0.3, M[1], "6", ha="right", va="center")
ax.set_xlim(-1.2, a + k[0] + 1.2); ax.set_ylim(-1.0, T[1] + 0.9)
kaydet(fig, __file__)
