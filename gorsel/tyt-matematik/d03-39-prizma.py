import sys; sys.path.insert(0, "tools")
from cizim import *

# Deneme 3, Soru 39: tabanı kenarları 5, 5, 6 olan ikizkenar üçgen, hacmi 120 olan dik üçgen prizma. Gerçek yükseklik 10.
# Eğik izdüşüm: derinlik (taban yüksekliği 4) 35° eğik, yarı boy; genişlik ve prizma yüksekliği gerçek ölçekte.
h = 10.0; k = 0.5 * np.array([np.cos(np.radians(35)), np.sin(np.radians(35))])
P = lambda x, y, z: np.array([x, z]) + y * k
A, B, C = P(0, 0, 0), P(6, 0, 0), P(3, 4, 0)
D, E, F = P(0, 0, h), P(6, 0, h), P(3, 4, h)
fig, ax = sekil(3.6, 5)
ax.set_aspect("equal"); ax.axis("off")
ax.add_patch(patches.Polygon([D, E, F], closed=True, facecolor=MAVI_ACIK, edgecolor="none"))
cizgi = lambda X, Y, **kw: ax.plot(*zip(X, Y), **({"color": YAZI} | kw))
for X, Y in ((A, B), (D, E), (E, F), (F, D), (A, D), (B, E)): cizgi(X, Y)
for X, Y in ((A, C), (C, B), (C, F)): cizgi(X, Y, ls="--", lw=1.3, color=SOLUK)
ax.text(3, -0.4, "6", ha="center", va="top")
ax.text((D[0] + F[0]) / 2 - 0.25, (D[1] + F[1]) / 2 + 0.2, "5", ha="right", va="bottom")
ax.text((E[0] + F[0]) / 2 + 0.25, (E[1] + F[1]) / 2 + 0.2, "5", ha="left", va="bottom")
ax.set_xlim(-1.2, 7.4); ax.set_ylim(-1.2, h + 2.3)
kaydet(fig, __file__)
