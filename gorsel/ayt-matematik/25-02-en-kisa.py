import sys; sys.path.insert(0, "tools")
from cizim import *

# r = 5, |OP| = 3. P'den geçen en uzun kiriş çap (10), en kısa kiriş OP'ye dik olan (8). Bir de ara kiriş çizilir.
O = np.array([0.0, 0.0]); P = np.array([3.0, 0.0]); L_ = lambda X, Y: np.linalg.norm(X - Y)
def kesisim(P, aci):
    u = np.array([np.cos(np.radians(aci)), np.sin(np.radians(aci))])
    b = P @ u; c = P @ P - 25; t1 = -b - np.sqrt(b * b - c); t2 = -b + np.sqrt(b * b - c)
    return P + t1 * u, P + t2 * u
E1, F1 = kesisim(P, 0); E2, F2 = kesisim(P, 90); E3, F3 = kesisim(P, 55)
print("çap", L_(E1, F1), "en kısa", L_(E2, F2), "ara", L_(E3, F3))

fig, ax = sekil(4.6, 4.6)
ax.set_aspect("equal"); ax.axis("off")
ax.add_patch(patches.Circle(O, 5, fill=False, color=YAZI, lw=2))
ax.plot(*zip(E1, F1), color=MAVI)
ax.plot(*zip(E2, F2), color=KIRMIZI)
ax.plot(*zip(E3, F3), color=SOLUK, ls="--", lw=1.6)
k = 0.38
ax.plot([3 - k, 3 - k, 3], [0, k, k], color=YAZI, lw=1.3)
nokta(ax, *O, "O", dx=-0.25, dy=-0.7)
nokta(ax, *P, "P", dx=0.2, dy=-0.6, renk=KIRMIZI)
ax.text(1.5, 0.3, "3", fontsize=15, ha="center", color=YAZI)
ax.text(-3.0, 0.35, "en uzun: çap", color=MAVI, fontsize=12, ha="center")
ax.text(3.3, 4.25, "en kısa", color=KIRMIZI, fontsize=12, ha="left")
ax.set_xlim(-5.4, 6.4); ax.set_ylim(-5.4, 5.4)
kaydet(fig, __file__)
