import sys; sys.path.insert(0, "tools")
from cizim import *

# Deneme 8, Soru 39: yamuk dik prizma su teknesi. Üst 80 cm, alt 40 cm, derinlik 30 cm, uzunluk 200 cm.
# Su 15 cm yükseklikte: su yüzeyi genişliği 60 cm. Hacim = (40 + 60) / 2 · 15 · 200 = 150 000 cm³ = 150 L.
# Eğik izdüşüm: ön yüz gerçek ölçekte (birim: dm), derinlik 30°, ölçek 0,5.
k = 0.5 * np.array([np.cos(np.radians(30)), np.sin(np.radians(30))])
P = lambda x, y, z: np.array([x, z]) + y * k
L = 20.0
on = [P(2, 0, 0), P(6, 0, 0), P(8, 0, 3), P(0, 0, 3)]
ar = [P(2, L, 0), P(6, L, 0), P(8, L, 3), P(0, L, 3)]
su_on = [P(2, 0, 0), P(6, 0, 0), P(7, 0, 1.5), P(1, 0, 1.5)]
su_ust = [P(1, 0, 1.5), P(7, 0, 1.5), P(7, L, 1.5), P(1, L, 1.5)]
fig, ax = sekil(6, 3.6)
ax.set_aspect("equal"); ax.axis("off")
ax.add_patch(patches.Polygon([on[1], ar[1], ar[2], on[2]], closed=True, facecolor="#eef1f5", edgecolor="none", zorder=0))
ax.add_patch(patches.Polygon(su_ust, closed=True, facecolor=MAVI_ACIK, edgecolor=MAVI, lw=1.2, zorder=1))
ax.add_patch(patches.Polygon(on, closed=True, facecolor="#f4f4f4", edgecolor="none", zorder=2))
ax.add_patch(patches.Polygon(su_on, closed=True, facecolor="#cfe0f7", edgecolor="none", zorder=2))
g = lambda X, Y, **kw: ax.plot(*zip(X, Y), **({"color": YAZI, "lw": 2.0, "zorder": 3} | kw))
for i in range(4): g(on[i], on[(i + 1) % 4])
g(on[3], ar[3]); g(on[2], ar[2]); g(on[1], ar[1]); g(ar[3], ar[2]); g(ar[1], ar[2])
g(ar[0], ar[1], color=SOLUK, lw=1.2, ls=(0, (4, 3)), zorder=1); g(ar[0], ar[3], color=SOLUK, lw=1.2, ls=(0, (4, 3)), zorder=1); g(on[0], ar[0], color=SOLUK, lw=1.2, ls=(0, (4, 3)), zorder=1)
g(su_on[3], su_on[2], color=MAVI, lw=1.6)
ax.text(4, 2.85, "80 cm", ha="center", va="top", fontsize=12)
ax.text(4, -0.15, "40 cm", ha="center", va="top", fontsize=12)
ax.annotate("", xy=(-0.55, 3), xytext=(-0.55, 0), arrowprops=dict(arrowstyle="<->", color=SOLUK, lw=1.2))
ax.text(-0.7, 1.5, "30 cm", ha="right", va="center", fontsize=12)
ax.annotate("", xy=(4, 1.5), xytext=(4, 0), arrowprops=dict(arrowstyle="<->", color=MAVI, lw=1.2), zorder=4)
ax.text(4.15, 0.75, "15 cm", ha="left", va="center", fontsize=11, color=MAVI, zorder=4)
m = (on[1] + ar[1]) / 2; ax.text(m[0] + 0.3, m[1] - 0.15, "2 m", ha="left", va="top", fontsize=12)
ax.set_xlim(-2.6, 8 + L * k[0] + 0.5); ax.set_ylim(-0.8, 3 + L * k[1] + 0.3)
kaydet(fig, __file__)
