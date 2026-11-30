import sys; sys.path.insert(0, "tools")
from cizim import *

# Deneme 9, Soru 40: kare dik piramit, taban ayrıtı 6, yan yüz yüksekliği |TH| = 5  =>  yükseklik 4, hacim 48.
a, h = 6.0, 4.0
k = 0.5 * a * np.array([np.cos(np.radians(35)), np.sin(np.radians(35))])
P = lambda x, y, z: np.array([x, z]) + y / a * k
A, B, C, D = P(0, 0, 0), P(a, 0, 0), P(a, a, 0), P(0, a, 0)
O = P(a / 2, a / 2, 0); T = P(a / 2, a / 2, h); H = P(a / 2, 0, 0)
print("TH", np.sqrt(h ** 2 + (a / 2) ** 2))
fig, ax = sekil(4.4, 4.0)
ax.set_aspect("equal"); ax.axis("off")
cizgi = lambda X, Y, **kw: ax.plot(*zip(X, Y), **({"color": YAZI} | kw))
for X, Y in ((A, B), (B, C), (T, A), (T, B), (T, C)): cizgi(X, Y)
for X, Y in ((A, D), (D, C), (T, D)): cizgi(X, Y, ls="--", lw=1.3, color=SOLUK)
cizgi(T, H, color=KIRMIZI, lw=1.8)
cizgi(T, O, color=SOLUK, lw=1.2, ls=":")
for X in (A, B, C, D, T): nokta(ax, *X)
nokta(ax, *H, renk=KIRMIZI)
ax.text(T[0], T[1] + 0.3, "T", ha="center", va="bottom")
ax.text(A[0] - 0.3, A[1] - 0.15, "A", ha="right", va="top"); ax.text(B[0] + 0.3, B[1] - 0.15, "B", ha="left", va="top")
ax.text(C[0] + 0.3, C[1], "C", ha="left", va="center"); ax.text(D[0] - 0.3, D[1] + 0.1, "D", ha="right", va="bottom")
ax.text(H[0], H[1] - 0.3, "H", ha="center", va="top", color=KIRMIZI)
M = (T + H) / 2; ax.text(M[0] + 0.12, M[1] - 0.2, "5", ha="left", va="center", color=KIRMIZI)
ax.annotate("", xy=(a, -1.1), xytext=(0, -1.1), arrowprops=dict(arrowstyle="<->", color=SOLUK, lw=1.2))
ax.text(a / 2, -1.15, "6", ha="center", va="top")
ax.set_xlim(-1.2, a + k[0] + 1.2); ax.set_ylim(-2.0, T[1] + 1.0)
kaydet(fig, __file__)
