import sys; sys.path.insert(0, "tools")
from cizim import *

# Deneme 6, Soru 39: üçgen dik prizma çadır. Ön yüz: taban 1,6 m, yan kenarlar 1 m (yükseklik 0,6 m). Boy 2 m.
# Eğik izdüşüm: ön yüz gerçek ölçekte, derinlik 60° (sol eğik yüz ince şerit gibi görünmesin), yarı ölçek. Kumaş = 2 · 0,48 + 2 · 2 = 4,96 m².
k = 0.5 * np.array([np.cos(np.radians(60)), np.sin(np.radians(60))])
P = lambda x, y, z: np.array([x, z]) + y * k
L = 2.0
A, B, T = P(0, 0, 0), P(1.6, 0, 0), P(0.8, 0, 0.6)
A2, B2, T2 = P(0, L, 0), P(1.6, L, 0), P(0.8, L, 0.6)
print("yan", np.hypot(0.8, 0.6), "kumaş", 2 * 0.5 * 1.6 * 0.6 + 2 * 1 * L)
fig, ax = sekil(5.0, 3.6)
ax.set_aspect("equal"); ax.axis("off")
ax.add_patch(patches.Polygon([A, T, T2, A2], closed=True, facecolor=SARI_ACIK, edgecolor="none", zorder=0))
ax.add_patch(patches.Polygon([B, B2, T2, T], closed=True, facecolor=SARI_ACIK, edgecolor="none", zorder=0, alpha=0.7))
ax.add_patch(patches.Polygon([A, B, T], closed=True, facecolor="#f6e3b0", edgecolor="none", zorder=0))
g = lambda X, Y, **kw: ax.plot(*zip(X, Y), **({"color": YAZI, "lw": 2.0} | kw))
for X, Y in ((A, B), (B, T), (T, A), (B, B2), (T, T2), (T2, B2), (A, A2), (A2, T2)): g(X, Y)
g(A2, B2, color=SOLUK, lw=1.2, ls=(0, (4, 3)))
ax.text(0.8, -0.07, "1,6 m", ha="center", va="top")
ax.text(0.5, 0.2, "1 m", ha="center", va="center", fontsize=12)
ax.text(1.1, 0.2, "1 m", ha="center", va="center", fontsize=12)
m = (B + B2) / 2; ax.text(m[0] + 0.1, m[1] - 0.06, "2 m", ha="left", va="top")
ax.set_xlim(-0.2, 1.6 + L * k[0] + 0.5); ax.set_ylim(-0.3, 0.6 + L * k[1] + 0.1)
kaydet(fig, __file__)
