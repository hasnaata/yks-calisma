import sys; sys.path.insert(0, "tools")
from cizim import *

yukler = [(-1, 0, -2), (1, 0, 1)]   # X solda, Y sağda (işaretler şekilde yazılmaz)
def alan(p):
    E = np.zeros(2)
    for x, y, q in yukler:
        r = p - np.array([x, y]); E += q * r / np.linalg.norm(r) ** 3
    return E

fig, ax = sekil(5.4, 3.8)
ax.axis("off"); ax.set_aspect("equal")
n = 12
for a in np.linspace(0, 2 * np.pi, n, endpoint=False) + np.pi / n:
    p = np.array([-1 + 0.36 * np.cos(a), 0.36 * np.sin(a)]); yol = [p.copy()]
    for _ in range(20000):
        E = alan(p); p = p - 0.012 * E / np.linalg.norm(E); yol.append(p.copy())
        if abs(p[0]) > 12 or abs(p[1]) > 12 or np.hypot(p[0] - 1, p[1]) < 0.34: break
    yol = np.array(yol)[::-1]
    ax.plot(yol[:, 0], yol[:, 1], color=YAZI, lw=1.2)
    m = len(yol) // 2 if len(yol) < 400 else len(yol) - 100
    ax.annotate("", xy=yol[m + 1], xytext=yol[m - 1], arrowprops=dict(arrowstyle="-|>", color=YAZI, lw=1.2, mutation_scale=12))
for x, ad in ((-1, "X"), (1, "Y")):
    ax.add_patch(patches.Circle((x, 0), 0.36, facecolor=SARI_ACIK, edgecolor=SARI, lw=2, zorder=3))
    ax.text(x, 0, ad, ha="center", va="center", fontsize=13, fontweight="bold", color=SARI, zorder=4)
ax.set_xlim(-3.0, 2.8); ax.set_ylim(-2.3, 2.3)
kaydet(fig, __file__)
