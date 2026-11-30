import sys; sys.path.insert(0, "tools")
from cizim import *

# Deneme 1, Soru 40: kare dik piramit, taban ayrıtı 12, yükseklik 8. Yan yüz yüksekliği 10, tüm alan 384.
# Eğik izdüşüm: derinlik ayrıtı yarı boyda, 35° eğik (taban önü 12 ve yükseklik 8 gerçek ölçekte).
a, h = 12.0, 8.0
k = 0.5 * a * np.array([np.cos(np.radians(35)), np.sin(np.radians(35))])
P = lambda x, y, z: np.array([x, z]) + y / a * k
A, B, C, D = P(0, 0, 0), P(a, 0, 0), P(a, a, 0), P(0, a, 0)
O = P(a / 2, a / 2, 0); T = P(a / 2, a / 2, h)
fig, ax = sekil(5.0, 4.4)
ax.set_aspect("equal"); ax.axis("off")
cizgi = lambda X, Y, **kw: ax.plot(*zip(X, Y), **({"color": YAZI} | kw))
for X, Y in ((A, B), (B, C), (T, A), (T, B), (T, C)): cizgi(X, Y)
for X, Y in ((A, D), (D, C), (T, D)): cizgi(X, Y, ls="--", lw=1.3, color=SOLUK)
cizgi(T, O, color=KIRMIZI, lw=1.6, ls="--")
for X in (A, B, C, D, T): nokta(ax, *X)
nokta(ax, *O, renk=KIRMIZI)
ax.text(T[0], T[1] + 0.4, "T", ha="center", va="bottom")
ax.text(A[0] - 0.4, A[1] - 0.2, "A", ha="right", va="top"); ax.text(B[0] + 0.4, B[1] - 0.2, "B", ha="left", va="top")
ax.text(C[0] + 0.4, C[1], "C", ha="left", va="center"); ax.text(D[0] - 0.4, D[1] + 0.1, "D", ha="right", va="bottom")
ax.text(O[0] + 0.35, O[1] - 0.15, "O", ha="left", va="top", color=KIRMIZI)
ax.text(O[0] - 0.3, O[1] + h * 0.55, "8", ha="right", va="center", color=KIRMIZI)
ax.text(a / 2, -0.45, "12", ha="center", va="top")
ax.set_xlim(-1.8, a + k[0] + 1.8); ax.set_ylim(-1.4, T[1] + 1.2)
kaydet(fig, __file__)
